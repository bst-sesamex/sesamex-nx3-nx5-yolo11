# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""PyBSNN demo for YOLO11 instance segmentation models."""
import argparse
import os
import sys
import time

import cv2
import numpy as np
from yolo_split import run_inference
from yolo_det_process import COCO_CLASSES
from yolo_seg_process import postprocess, postprocess_raw, preprocess


def run_demo(model_dir, image_path, conf_thr=0.25, iou_thr=0.45, out_path="pybsnn_seg_result.jpg", model2_dir=None):
    img = cv2.imread(image_path, cv2.IMREAD_COLOR)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return 1

    chw = preprocess(img)
    raw_outputs, infer_ms, out_info = run_inference(model_dir, chw, model2_dir, return_info=True)
    print(f"-> bsnn model inference time : {infer_ms:.3f} ms")

    if out_info is not None:
        boxes, scores, cls, masks = postprocess_raw(
            raw_outputs, out_info, img.shape[:2], conf_thr=conf_thr, iou_thr=iou_thr
        )
    else:
        boxes, scores, cls, masks = postprocess(
            raw_outputs, img.shape[:2], conf_thr=conf_thr, iou_thr=iou_thr
        )
    print(f"Detected {len(boxes)} instances.")
    vis = img.copy()
    oh, ow = vis.shape[:2]
    rng = np.random.default_rng(42)
    for box, score, cid, mask in zip(boxes.tolist(), scores.tolist(), cls.tolist(), masks):
        color = np.array([int(c) for c in rng.integers(64, 256, size=3)], dtype=np.float32)
        x1, y1, x2, y2 = [int(round(v)) for v in box]
        rx1, ry1 = max(0, x1), max(0, y1)
        rx2, ry2 = min(ow, x2), min(oh, y2)
        if rx2 > rx1 and ry2 > ry1:
            m_roi = mask[ry1:ry2, rx1:rx2] > 0
            vis_roi = vis[ry1:ry2, rx1:rx2]
            vis_roi[m_roi] = (vis_roi[m_roi] * 0.5 + color * 0.5).astype(np.uint8)
        c_tup = (int(color[0]), int(color[1]), int(color[2]))
        cv2.rectangle(vis, (x1, y1), (x2, y2), c_tup, 2)
        cv2.putText(vis, f"{COCO_CLASSES[cid]} {score:.2f}", (x1, max(0, y1 - 8)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, c_tup, 2)

    cv2.imwrite(out_path, vis)
    print(f"Saved result to {out_path}")
    return 0


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.normpath(os.path.join(base_dir, "../common")))
    from pybsnn_paths import resolve_model_dir, resolve_prebuild_asset

    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=None)
    ap.add_argument("--m2", default=None, help="optional part2 model directory for split models")
    ap.add_argument("--image", default=None)
    ap.add_argument("--conf", type=float, default=0.25)
    ap.add_argument("--iou", type=float, default=0.45)
    ap.add_argument("--out", default="pybsnn_seg_result.jpg")
    args = ap.parse_args()

    model_dir = args.model or resolve_model_dir(base_dir, "yolov11s-seg")
    image_path = args.image or resolve_prebuild_asset(base_dir, "000000000139.jpg")
    return run_demo(model_dir, image_path, args.conf, args.iou, args.out, args.m2)


if __name__ == "__main__":
    sys.exit(main())
