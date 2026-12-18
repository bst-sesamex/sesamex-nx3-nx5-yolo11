#!/usr/bin/env python3
# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""COCO val2017 mask & box mAP for YOLO instance segmentation models."""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# pre/post-processing is shared with the runtime demos
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runtime", "python"))
from eval_yolo_det_coco import COCO80_TO_91, make_runner  # noqa: E402
from yolo_seg_process import postprocess, preprocess  # noqa: E402


def score_seg(dets_path, ann_path, image_ids=None):
    from pycocotools.coco import COCO
    from pycocotools.cocoeval import COCOeval
    gt = COCO(ann_path)
    dt = gt.loadRes(str(dets_path))
    res = {}
    for iou_type in ("segm", "bbox"):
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
    ap.add_argument("--ann", help="instances_val2017.json (needed for scoring)")
    ap.add_argument("--dets", type=Path, default=Path("seg_dets.json"))
    ap.add_argument("--limit", type=int, default=0, help="first N images (sorted), 0 = all")
    ap.add_argument("--conf", type=float, default=0.001)
    ap.add_argument("--iou", type=float, default=0.7)
    ap.add_argument("--eval-only", action="store_true")
    ap.add_argument("--no-eval", action="store_true", help="inference only (e.g. on the board)")
    args = ap.parse_args()

    if not args.eval_only:
        import base64
        import zlib
        run = make_runner(args.backend, args.model, args.m2)
        files = sorted(args.images.glob("*.jpg"))
        if args.limit:
            files = files[:args.limit]
        dets, t0 = [], time.time()
        for n, f in enumerate(files, 1):
            bgr = cv2.imread(str(f), cv2.IMREAD_COLOR)
            outs = run(preprocess(bgr))
            boxes, scores, cls, masks = postprocess(outs, bgr.shape[:2], args.conf, args.iou)
            img_id = int(f.stem)
            h, w = bgr.shape[:2]
            for b, s, c, m in zip(boxes.tolist(), scores.tolist(), cls.tolist(), masks):
                packed = base64.b64encode(zlib.compress(np.packbits(m).tobytes(), level=1)).decode("ascii")
                dets.append({
                    "image_id": img_id,
                    "category_id": COCO80_TO_91[c],
                    "bbox": [round(b[0], 3), round(b[1], 3), round(b[2] - b[0], 3), round(b[3] - b[1], 3)],
                    "mask_pb": [h, w, packed],
                    "score": round(s, 5),
                })
            if n % 50 == 0 or n == len(files):
                print(f"[{n}/{len(files)}] {time.time() - t0:.0f}s", flush=True)
        args.dets.write_text(json.dumps({"images": [int(f.stem) for f in files], "dets": dets}))
        print(f"wrote {len(dets)} seg detections for {len(files)} images -> {args.dets}")
        if args.no_eval:
            return 0

    import base64
    import zlib
    from pycocotools import mask as mask_utils
    data = json.loads(args.dets.read_text())
    for d in data["dets"]:
        if "mask_pb" in d:
            h, w, packed = d.pop("mask_pb")
            bits = np.unpackbits(np.frombuffer(zlib.decompress(base64.b64decode(packed)), dtype=np.uint8))[:h * w]
            rle = mask_utils.encode(np.asfortranarray(bits.reshape(h, w)))
            rle["counts"] = rle["counts"].decode("utf-8")
            d["segmentation"] = rle
    tmp = args.dets.with_suffix(".coco.json")
    tmp.write_text(json.dumps(data["dets"]))
    res = score_seg(tmp, args.ann, data["images"])
    segm = res["segm"]
    bbox = res["bbox"]
    print(f"RESULT images={len(data['images'])} mAP50-95={segm['mAP50-95']:.4f} mAP50={segm['mAP50']:.4f} "
          f"box_mAP50-95={bbox['mAP50-95']:.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
