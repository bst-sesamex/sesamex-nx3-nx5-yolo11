#!/usr/bin/env python3
# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""COCO val2017 keypoint & box mAP for YOLO pose estimation models."""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# pre/post-processing is shared with the runtime demos
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runtime", "python"))
from eval_yolo_det_coco import make_runner  # noqa: E402
from yolo_pose_process import postprocess, preprocess  # noqa: E402


def score_pose(dets_path, ann_path, image_ids=None):
    from pycocotools.coco import COCO
    from pycocotools.cocoeval import COCOeval
    gt = COCO(ann_path)
    dt = gt.loadRes(str(dets_path))
    res = {}
    for iou_type in ("keypoints", "bbox"):
        ev = COCOeval(gt, dt, iou_type)
        if image_ids is not None:
            ev.params.imgIds = sorted(image_ids)
        ev.evaluate()
        ev.accumulate()
        ev.summarize()
        res[iou_type] = {"mAP50-95": float(ev.stats[0]), "mAP50": float(ev.stats[1])}
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--backend", choices=("onnx", "pybsnn"))
    ap.add_argument("--model")
    ap.add_argument("--m2", help="part2 package of a two-stage split model (--backend pybsnn; --model is part1)")
    ap.add_argument("--images", type=Path, help="val2017 image directory")
    ap.add_argument("--ann", help="person_keypoints_val2017.json (needed for scoring)")
    ap.add_argument("--dets", type=Path, default=Path("pose_dets.json"))
    ap.add_argument("--limit", type=int, default=0, help="first N images (sorted), 0 = all")
    ap.add_argument("--conf", type=float, default=0.001)
    ap.add_argument("--iou", type=float, default=0.7)
    ap.add_argument("--eval-only", action="store_true")
    ap.add_argument("--no-eval", action="store_true", help="inference only (e.g. on the board)")
    args = ap.parse_args()

    if not args.eval_only:
        run = make_runner(args.backend, args.model, args.m2)
        files = sorted(args.images.glob("*.jpg"))
        if args.limit:
            files = files[:args.limit]
        dets, t0 = [], time.time()
        for n, f in enumerate(files, 1):
            bgr = cv2.imread(str(f), cv2.IMREAD_COLOR)
            outs = run(preprocess(bgr))
            boxes, scores, kpts = postprocess(outs, bgr.shape[:2], args.conf, args.iou)
            img_id = int(f.stem)
            for b, s, kp in zip(boxes.tolist(), scores.tolist(), kpts):
                kp_flat = []
                for x, y, v in kp.tolist():
                    kp_flat.extend([round(x, 2), round(y, 2), round(v, 4)])
                dets.append({
                    "image_id": img_id,
                    "category_id": 1,
                    "bbox": [round(b[0], 3), round(b[1], 3), round(b[2] - b[0], 3), round(b[3] - b[1], 3)],
                    "keypoints": kp_flat,
                    "score": round(s, 5),
                })
            if n % 50 == 0 or n == len(files):
                print(f"[{n}/{len(files)}] {time.time() - t0:.0f}s", flush=True)
        args.dets.write_text(json.dumps({"images": [int(f.stem) for f in files], "dets": dets}))
        print(f"wrote {len(dets)} pose detections for {len(files)} images -> {args.dets}")
        if args.no_eval:
            return 0

    data = json.loads(args.dets.read_text())
    tmp = args.dets.with_suffix(".coco.json")
    tmp.write_text(json.dumps(data["dets"]))
    res = score_pose(tmp, args.ann, data["images"])
    kpt = res["keypoints"]
    bbox = res["bbox"]
    print(f"RESULT images={len(data['images'])} mAP50-95={kpt['mAP50-95']:.4f} mAP50={kpt['mAP50']:.4f} "
          f"box_mAP50-95={bbox['mAP50-95']:.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
