# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""PyBSNN demo for YOLO11 pose estimation models."""
import argparse
import os
import sys
import time

import cv2
from yolo_split import run_inference
from yolo_pose_process import postprocess, preprocess

SKELETON = [
    (15, 13), (13, 11), (16, 14), (14, 12), (11, 12), (5, 11), (6, 12), (5, 6),
    (5, 7), (6, 8), (7, 9), (8, 10), (1, 2), (0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 6),
]


def run_demo(model_dir, image_path, conf_thr=0.25, iou_thr=0.45, out_path="pybsnn_pose_result.jpg", model2_dir=None):
    img = cv2.imread(image_path, cv2.IMREAD_COLOR)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return 1

    chw = preprocess(img)
    raw_outputs, infer_ms = run_inference(model_dir, chw, model2_dir)
    print(f"-> bsnn model inference time : {infer_ms:.3f} ms")

    boxes, scores, kpts = postprocess(raw_outputs, img.shape[:2], conf_thr=conf_thr, iou_thr=iou_thr)
    print(f"Detected {len(boxes)} persons.")
    for box, score, kp in zip(boxes.tolist(), scores.tolist(), kpts):
        x1, y1, x2, y2 = [int(round(v)) for v in box]
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(img, f"person {score:.2f}", (x1, max(0, y1 - 8)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        for a, b in SKELETON:
            if kp[a, 2] > 0.5 and kp[b, 2] > 0.5:
                cv2.line(img, (int(kp[a, 0]), int(kp[a, 1])), (int(kp[b, 0]), int(kp[b, 1])), (255, 128, 0), 2)
        for x, y, v in kp:
            if v > 0.5:
                cv2.circle(img, (int(x), int(y)), 3, (0, 0, 255), -1)

    cv2.imwrite(out_path, img)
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
    ap.add_argument("--out", default="pybsnn_pose_result.jpg")
    args = ap.parse_args()

    model_dir = args.model or resolve_model_dir(base_dir, "yolov11s-pose")
    image_path = args.image or resolve_prebuild_asset(base_dir, "000000000139.jpg")
    return run_demo(model_dir, image_path, args.conf, args.iou, args.out, args.m2)


if __name__ == "__main__":
    sys.exit(main())
