# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""Pre/post-processing for YOLO instance segmentation models with raw per-stride heads."""
import math
import cv2
import numpy as np

from yolo_det_process import (
    INPUT_SIZE,
    _nms,
    _sigmoid,
    letterbox_params,
    nchw_to_hwc,
    preprocess,
    to_float_input,
)


def _split_seg_outputs(outputs_hwc, out_info=None):
    """Identify det_s8/16/32, mc_s8/16/32, and proto by shape."""
    dets, mcs, protos = [], [], []
    infos = out_info if out_info is not None else [None] * len(outputs_hwc)
    for t, info in zip(outputs_hwc, infos):
        arr = np.asarray(t) if info is not None else np.asarray(t, np.float32)
        h, w, c = arr.shape
        if h == 160 and w == 160 and c == 32:
            protos.append((arr, info))
        elif c == 32:
            mcs.append((arr, info))
        else:
            dets.append((arr, info))
    dets.sort(key=lambda pair: -pair[0].shape[0])
    mcs.sort(key=lambda pair: -pair[0].shape[0])
    assert len(dets) == 3 and len(mcs) == 3 and len(protos) == 1, (
        f"unexpected seg outputs: {[np.asarray(x).shape for x in outputs_hwc]}"
    )
    return dets, mcs, protos[0]


def _dequant_tensor(arr, info):
    """Dequantize an HWC raw tensor to float32 using out_info metadata."""
    f = arr.astype(np.float32, copy=False)
    if info is None or not np.issubdtype(arr.dtype, np.integer):
        return f
    if info["per_channel"]:
        sc = np.asarray(info["scales"], dtype=np.float32).reshape(1, 1, -1)
        return f * sc[:, :, : arr.shape[2]]
    return f * float(info["scale"])


def _assemble_cropped_masks(proto_arr, proto_scale, boxes_orig, coeffs, oh, ow):
    """Assemble instance masks directly inside each bounding box using affine-aligned proto crops."""
    n_det = len(boxes_orig)
    masks_out = np.zeros((n_det, oh, ow), dtype=np.uint8)
    if n_det == 0:
        return masks_out

    _, _, (top, bottom, left, right) = letterbox_params(oh, ow)
    pt, pb = top // 4, 160 - bottom // 4
    pl, pr = left // 4, 160 - right // 4
    ax = (pr - pl) / float(ow)
    ay = (pb - pt) / float(oh)
    bx = pl + 0.5 * ax - 0.5
    by = pt + 0.5 * ay - 0.5

    for i in range(n_det):
        x1, y1, x2, y2 = boxes_orig[i].astype(np.int32)
        if x2 <= x1 or y2 <= y1:
            continue
        px1 = max(0, int(math.floor(x1 * ax + bx)) - 1)
        py1 = max(0, int(math.floor(y1 * ay + by)) - 1)
        px2 = min(160, int(math.ceil((x2 - 1) * ax + bx)) + 2)
        py2 = min(160, int(math.ceil((y2 - 1) * ay + by)) + 2)
        if px2 <= px1 or py2 <= py1:
            continue
        coeff = coeffs[i] * proto_scale
        crop_f = proto_arr[py1:py2, px1:px2].astype(np.float32, copy=False) @ coeff
        M_inv = np.array(
            [[ax, 0.0, x1 * ax + bx - px1],
             [0.0, ay, y1 * ay + by - py1]],
            dtype=np.float32,
        )
        m_roi = cv2.warpAffine(
            crop_f, M_inv, (x2 - x1, y2 - y1),
            flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
            borderMode=cv2.BORDER_REPLICATE,
        )
        masks_out[i, y1:y2, x1:x2] = (m_roi > 0.0).astype(np.uint8)
    return masks_out


def _postprocess_impl(outputs_hwc, out_info, orig_hw, conf_thr=0.25, iou_thr=0.45,
                      max_det=300, max_nms=30000, nc=80):
    dets, mcs, (proto_arr, proto_info) = _split_seg_outputs(outputs_hwc, out_info)
    logit_thr = math.log(conf_thr / (1.0 - conf_thr)) if (0.0 < conf_thr < 1.0) else -1e9
    boxes, scores, cls, coeffs = [], [], [], []
    dfl_bins = None

    for (dt, dt_info), (mt, mt_info) in zip(dets, mcs):
        h, w, c = dt.shape
        stride = INPUT_SIZE // w
        reg = c - nc
        dt_2d = dt.reshape(-1, c)
        mt_2d = mt.reshape(-1, mt.shape[-1])

        can_raw_dt = (
            dt_info is not None
            and not dt_info["per_channel"]
            and dt_info["dtype"] in ("INT8", "UINT8", "INT16", "INT32")
            and float(dt_info["scale"]) > 0.0
        )
        if can_raw_dt:
            sc_dt = float(dt_info["scale"])
            logits_raw = dt_2d[:, reg:]
            max_raw = logits_raw.max(axis=1)
            if 0.0 < conf_thr < 1.0:
                raw_thr = math.floor(logit_thr / sc_dt)
                cand = np.flatnonzero(max_raw >= raw_thr)
            else:
                cand = np.arange(max_raw.shape[0])
            if cand.size == 0:
                continue
            logits_c = logits_raw[cand].astype(np.float32) * sc_dt
            cid_c = logits_c.argmax(1)
            conf_c = _sigmoid(logits_c[np.arange(len(cid_c)), cid_c])
            m_c = conf_c > conf_thr
            if not m_c.any():
                continue
            idx = cand[m_c]
            d = dt_2d[idx, :reg].astype(np.float32) * sc_dt
            conf_idx = conf_c[m_c]
            cid_idx = cid_c[m_c]
            if mt_info is not None and np.issubdtype(mt_2d.dtype, np.integer):
                mt_sub = mt_2d[idx].astype(np.float32)
                if mt_info["per_channel"]:
                    mt_sub *= np.asarray(mt_info["scales"], dtype=np.float32)[: mt_2d.shape[-1]]
                else:
                    mt_sub *= float(mt_info["scale"])
            else:
                mt_sub = mt_2d[idx].astype(np.float32, copy=False)
        else:
            dt_f = _dequant_tensor(dt, dt_info).reshape(-1, c) if dt_info is not None else dt_2d
            mt_f = _dequant_tensor(mt, mt_info).reshape(-1, mt.shape[-1]) if mt_info is not None else mt_2d
            logits = dt_f[:, reg:]
            best = logits.max(axis=1)
            cand = np.flatnonzero(best > logit_thr) if (0.0 < conf_thr < 1.0) else np.arange(best.shape[0])
            if cand.size == 0:
                continue
            logits_c = logits[cand]
            cid_c = logits_c.argmax(1)
            conf_c = _sigmoid(logits_c[np.arange(len(cid_c)), cid_c])
            m_c = conf_c > conf_thr
            if not m_c.any():
                continue
            idx = cand[m_c]
            d = dt_f[idx, :reg]
            conf_idx = conf_c[m_c]
            cid_idx = cid_c[m_c]
            mt_sub = mt_f[idx]

        bins = reg // 4
        if dfl_bins is None or dfl_bins.shape[0] != bins:
            dfl_bins = np.arange(bins, dtype=np.float32)
        d = d.reshape(-1, 4, bins)
        d = np.exp(d - d.max(2, keepdims=True))
        d = (d / d.sum(2, keepdims=True)) @ dfl_bins
        gx = (idx % w).astype(np.float32) + 0.5
        gy = (idx // w).astype(np.float32) + 0.5
        boxes.append(np.stack([gx - d[:, 0], gy - d[:, 1], gx + d[:, 2], gy + d[:, 3]], 1) * stride)
        scores.append(conf_idx)
        cls.append(cid_idx)
        coeffs.append(mt_sub)

    oh, ow = orig_hw
    if not boxes:
        return (np.zeros((0, 4), np.float32), np.zeros(0, np.float32),
                np.zeros(0, np.int64), np.zeros((0, oh, ow), np.uint8))

    boxes = np.concatenate(boxes)
    scores = np.concatenate(scores)
    cls = np.concatenate(cls)
    coeffs = np.concatenate(coeffs)
    if scores.size > max_nms:
        top = np.argsort(-scores, kind="stable")[:max_nms]
        boxes, scores, cls, coeffs = boxes[top], scores[top], cls[top], coeffs[top]

    keep = _nms(boxes + cls[:, None] * 7680.0, scores, iou_thr)[:max_det]
    boxes, scores, cls, coeffs = boxes[keep], scores[keep], cls[keep], coeffs[keep]

    r, _, (top, _, left, _) = letterbox_params(oh, ow)
    boxes_orig = (boxes - np.array([left, top, left, top], np.float32)) / r
    boxes_orig[:, [0, 2]] = boxes_orig[:, [0, 2]].clip(0, ow)
    boxes_orig[:, [1, 3]] = boxes_orig[:, [1, 3]].clip(0, oh)

    if proto_info is not None and np.issubdtype(proto_arr.dtype, np.integer):
        if proto_info["per_channel"]:
            proto_arr = _dequant_tensor(proto_arr, proto_info)
            proto_scale = 1.0
        else:
            proto_scale = float(proto_info["scale"])
    else:
        proto_scale = 1.0

    masks_out = _assemble_cropped_masks(proto_arr, proto_scale, boxes_orig, coeffs, oh, ow)
    return boxes_orig, scores, cls, masks_out


def postprocess(outputs_hwc, orig_hw, conf_thr=0.25, iou_thr=0.45, max_det=300,
                max_nms=30000, nc=80):
    """Decode raw seg heads -> (boxes xyxy, scores, class_ids, masks_uint8_hw)."""
    return _postprocess_impl(outputs_hwc, None, orig_hw, conf_thr, iou_thr, max_det, max_nms, nc)


def postprocess_raw(outputs_raw, out_info, orig_hw, conf_thr=0.25, iou_thr=0.45,
                    max_det=300, max_nms=30000, nc=80):
    """Zero-waste raw-int8 decode for seg heads using BSNNLite.get_output_info()."""
    return _postprocess_impl(outputs_raw, out_info, orig_hw, conf_thr, iou_thr, max_det, max_nms, nc)
