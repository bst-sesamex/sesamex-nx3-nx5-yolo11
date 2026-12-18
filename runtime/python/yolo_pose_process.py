# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""Pre/post-processing for YOLO pose estimation models with raw per-stride heads."""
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


def _split_pose_outputs(outputs_hwc):
    """Identify det_s8/16/32 (c=65) and kpt_s8/16/32 (c=51)."""
    dets, kpts = [], []
    for t in outputs_hwc:
        t = np.asarray(t, np.float32)
        if t.shape[-1] == 51:
            kpts.append(t)
        else:
            dets.append(t)
    dets.sort(key=lambda a: -a.shape[0])
    kpts.sort(key=lambda a: -a.shape[0])
    assert len(dets) == 3 and len(kpts) == 3, (
        f"unexpected pose outputs: {[np.asarray(x).shape for x in outputs_hwc]}"
    )
    return dets, kpts


def postprocess(outputs_hwc, orig_hw, conf_thr=0.25, iou_thr=0.45, max_det=300,
                max_nms=30000, nkpt=17):
    """Decode raw pose heads -> (boxes xyxy, scores, keypoints (N, 17, 3))."""
    dets, kpts_heads = _split_pose_outputs(outputs_hwc)
    boxes, scores, kpts = [], [], []
    for dt, kt in zip(dets, kpts_heads):
        h, w, c = dt.shape
        stride = INPUT_SIZE // w
        reg = c - 1
        dt = dt.reshape(-1, c)
        kt = kt.reshape(-1, nkpt, 3)
        conf = _sigmoid(dt[:, reg])
        m = conf > conf_thr
        if not m.any():
            continue
        idx = np.nonzero(m)[0]
        d = dt[idx, :reg].reshape(-1, 4, reg // 4)
        d = np.exp(d - d.max(2, keepdims=True))
        d = (d / d.sum(2, keepdims=True)) @ np.arange(reg // 4, dtype=np.float32)
        gx = (idx % w).astype(np.float32)
        gy = (idx // w).astype(np.float32)
        gx_c = gx + 0.5
        gy_c = gy + 0.5
        boxes.append(np.stack([gx_c - d[:, 0], gy_c - d[:, 1], gx_c + d[:, 2], gy_c + d[:, 3]], 1) * stride)
        scores.append(conf[idx])

        kp = kt[idx].copy()
        kp[:, :, 0] = (kp[:, :, 0] * 2.0 + gx[:, None]) * stride
        kp[:, :, 1] = (kp[:, :, 1] * 2.0 + gy[:, None]) * stride
        kp[:, :, 2] = _sigmoid(kp[:, :, 2])
        kpts.append(kp)

    if not boxes:
        return np.zeros((0, 4), np.float32), np.zeros(0, np.float32), np.zeros((0, nkpt, 3), np.float32)

    boxes = np.concatenate(boxes)
    scores = np.concatenate(scores)
    kpts = np.concatenate(kpts)
    if scores.size > max_nms:
        top = np.argsort(-scores, kind="stable")[:max_nms]
        boxes, scores, kpts = boxes[top], scores[top], kpts[top]

    keep = _nms(boxes, scores, iou_thr)[:max_det]
    boxes, scores, kpts = boxes[keep], scores[keep], kpts[keep]

    oh, ow = orig_hw
    r, _, (top, _, left, _) = letterbox_params(oh, ow)
    boxes = (boxes - np.array([left, top, left, top], np.float32)) / r
    boxes[:, [0, 2]] = boxes[:, [0, 2]].clip(0, ow)
    boxes[:, [1, 3]] = boxes[:, [1, 3]].clip(0, oh)
    kpts[:, :, 0] = ((kpts[:, :, 0] - left) / r).clip(0, ow)
    kpts[:, :, 1] = ((kpts[:, :, 1] - top) / r).clip(0, oh)
    return boxes, scores, kpts
