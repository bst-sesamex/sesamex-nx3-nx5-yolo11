English | [简体中文](./README_cn.md)

# YOLO11 evaluation

This document describes how the performance and accuracy figures of this repository are produced.

## Prerequisites

- Board: NX-3000-D008-M or NX-5000-D016-M with libbsnnrt 0.13.0 and PyBSNN.
- Model packages under `model/<chip>/` checked with `sh tools/verify.sh --chip <chip>`.
- For accuracy: Python 3 with numpy and opencv-python on the board; onnxruntime (FP32 reference) and pycocotools (COCO scoring) on a host PC.

## NPU inference benchmark

2026-12-18 · libbsnnrt 0.13.0 · firmware master-v8.0.0 · automatic engine selection.

| Board | System | Kernel | bstnpu driver |
|---|---|---|---|
| NX-3000-D008-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D016-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds. For split models, each package contributes its independently measured latency once. This sum excludes inter-stage processing and repeated calls. It does not measure full task throughput.

An independent two-call probe sets N to 50 below 15 ms, 20 from 15 to under 80 ms, 8 from 80 to under 300 ms, or 3 at 300 ms and above. Single-package rates use unrounded latency. Split estimates add the reported millisecond values. A separate stability test runs for at least five seconds and counts calls by completion status. Numbered links lead to the reports. Timing does not verify accuracy.

| Model | Packages | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
|---|---:|---:|---:|
| `yolov11l-cls` | 1 | 9.351 / 106.94 ([1](../benchmarks/a1000/yolov11l-cls-a1000/classify.md)) | 5.547 / 180.27 ([1](../benchmarks/c1200/yolov11l-cls-c1200/classify.md)) |
| `yolov11l-det` | 2 | 82.736 / 12.09 ([1](../benchmarks/a1000/yolov11l-det-part1-a1000/detect.md) [2](../benchmarks/a1000/yolov11l-det-part2-a1000/detect.md)) | 45.796 / 21.84 ([1](../benchmarks/c1200/yolov11l-det-part1-c1200/detect.md) [2](../benchmarks/c1200/yolov11l-det-part2-c1200/detect.md)) |
| `yolov11l-pose` | 2 | 83.883 / 11.92 ([1](../benchmarks/a1000/yolov11l-pose-part1-a1000/pose.md) [2](../benchmarks/a1000/yolov11l-pose-part2-a1000/pose.md)) | 46.294 / 21.60 ([1](../benchmarks/c1200/yolov11l-pose-part1-c1200/pose.md) [2](../benchmarks/c1200/yolov11l-pose-part2-c1200/pose.md)) |
| `yolov11l-seg` | 2 | 90.705 / 11.02 ([1](../benchmarks/a1000/yolov11l-seg-part1-a1000/segment.md) [2](../benchmarks/a1000/yolov11l-seg-part2-a1000/segment.md)) | 49.617 / 20.15 ([1](../benchmarks/c1200/yolov11l-seg-part1-c1200/segment.md) [2](../benchmarks/c1200/yolov11l-seg-part2-c1200/segment.md)) |
| `yolov11m-cls` | 1 | 6.395 / 156.37 ([1](../benchmarks/a1000/yolov11m-cls-a1000/classify.md)) | 3.880 / 257.75 ([1](../benchmarks/c1200/yolov11m-cls-c1200/classify.md)) |
| `yolov11m-det` | 1 | 43.420 / 23.03 ([1](../benchmarks/a1000/yolov11m-det-a1000/detect.md)) | 24.562 / 40.71 ([1](../benchmarks/c1200/yolov11m-det-c1200/detect.md)) |
| `yolov11m-pose` | 1 | 44.611 / 22.42 ([1](../benchmarks/a1000/yolov11m-pose-a1000/pose.md)) | 25.118 / 39.81 ([1](../benchmarks/c1200/yolov11m-pose-c1200/pose.md)) |
| `yolov11m-seg` | 1 | 51.414 / 19.45 ([1](../benchmarks/a1000/yolov11m-seg-a1000/segment.md)) | 28.407 / 35.20 ([1](../benchmarks/c1200/yolov11m-seg-c1200/segment.md)) |
| `yolov11n-cls` | 1 | 3.457 / 289.23 ([1](../benchmarks/a1000/yolov11n-cls-a1000/classify.md)) | 1.996 / 500.93 ([1](../benchmarks/c1200/yolov11n-cls-c1200/classify.md)) |
| `yolov11n-det` | 1 | 5.908 / 169.26 ([1](../benchmarks/a1000/yolov11n-det-a1000/detect.md)) | 3.245 / 308.20 ([1](../benchmarks/c1200/yolov11n-det-c1200/detect.md)) |
| `yolov11n-pose` | 1 | 22.560 / 44.33 ([1](../benchmarks/a1000/yolov11n-pose-a1000/pose.md)) | 10.543 / 94.85 ([1](../benchmarks/c1200/yolov11n-pose-c1200/pose.md)) |
| `yolov11n-seg` | 1 | 24.305 / 41.14 ([1](../benchmarks/a1000/yolov11n-seg-a1000/segment.md)) | 11.359 / 88.04 ([1](../benchmarks/c1200/yolov11n-seg-c1200/segment.md)) |
| `yolov11s-cls` | 1 | 4.130 / 242.13 ([1](../benchmarks/a1000/yolov11s-cls-a1000/classify.md)) | 2.525 / 395.99 ([1](../benchmarks/c1200/yolov11s-cls-c1200/classify.md)) |
| `yolov11s-det` | 1 | 26.752 / 37.38 ([1](../benchmarks/a1000/yolov11s-det-a1000/detect.md)) | 14.916 / 67.04 ([1](../benchmarks/c1200/yolov11s-det-c1200/detect.md)) |
| `yolov11s-pose` | 1 | 27.851 / 35.91 ([1](../benchmarks/a1000/yolov11s-pose-a1000/pose.md)) | 15.372 / 65.05 ([1](../benchmarks/c1200/yolov11s-pose-c1200/pose.md)) |
| `yolov11s-seg` | 1 | 30.489 / 32.80 ([1](../benchmarks/a1000/yolov11s-seg-a1000/segment.md)) | 16.625 / 60.15 ([1](../benchmarks/c1200/yolov11s-seg-c1200/segment.md)) |
| `yolov11x-cls` | 1 | 13.438 / 74.42 ([1](../benchmarks/a1000/yolov11x-cls-a1000/classify.md)) | 8.599 / 116.29 ([1](../benchmarks/c1200/yolov11x-cls-c1200/classify.md)) |
| `yolov11x-det` | 2 | 116.078 / 8.61 ([1](../benchmarks/a1000/yolov11x-det-part1-a1000/detect.md) [2](../benchmarks/a1000/yolov11x-det-part2-a1000/detect.md)) | 71.910 / 13.91 ([1](../benchmarks/c1200/yolov11x-det-part1-c1200/detect.md) [2](../benchmarks/c1200/yolov11x-det-part2-c1200/detect.md)) |
| `yolov11x-pose` | 2 | 117.792 / 8.49 ([1](../benchmarks/a1000/yolov11x-pose-part1-a1000/pose.md) [2](../benchmarks/a1000/yolov11x-pose-part2-a1000/pose.md)) | 72.815 / 13.73 ([1](../benchmarks/c1200/yolov11x-pose-part1-c1200/pose.md) [2](../benchmarks/c1200/yolov11x-pose-part2-c1200/pose.md)) |
| `yolov11x-seg` | 2 | 131.449 / 7.61 ([1](../benchmarks/a1000/yolov11x-seg-part1-a1000/segment.md) [2](../benchmarks/a1000/yolov11x-seg-part2-a1000/segment.md)) | 79.181 / 12.63 ([1](../benchmarks/c1200/yolov11x-seg-part1-c1200/segment.md) [2](../benchmarks/c1200/yolov11x-seg-part2-c1200/segment.md)) |

### Reproduce on the board

Install g++ with C++17 support and the libbsnnrt and libbsrpc development files on the board. Start Bash at the repository root and select the target platform.

```bash
CHIP=c1200  # NX-5000-D016-M: c1200, NX-3000-D008-M: a1000
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" yolov11l-cls
sh tools/benchmark.sh yolov11l-cls --chip "$CHIP"
```

## Accuracy

| Model | Dataset | Metric | FP32 (ONNX Runtime) | NX-3000-D008-M (INT8) | NX-5000-D016-M (INT8) |
|-|-|-|-:|-:|-:|
| `yolov11l-cls` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 73.0 / 91.0 | 72.0 / 91.0 | 72.0 / 92.0 |
| `yolov11l-det` | COCO val2017 (first 200 images) | box mAP50-95 | 0.570 | 0.529 | 0.526 |
| `yolov11l-pose` | COCO val2017 (first 200 images) | keypoint mAP50-95 | - | 0.549 | 0.545 |
| `yolov11l-seg` | COCO val2017 (first 200 images) | mask mAP50-95 | 0.462 | 0.424 | 0.423 |
| `yolov11m-cls` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 70.0 / 91.0 | 71.0 / 89.0 | 68.0 / 89.0 |
| `yolov11m-det` | COCO val2017 (first 200 images) | box mAP50-95 | 0.536 | 0.507 | 0.510 |
| `yolov11m-pose` | COCO val2017 (first 200 images) | keypoint mAP50-95 | 0.635 | 0.551 | 0.547 |
| `yolov11m-seg` | COCO val2017 (first 200 images) | mask mAP50-95 | 0.433 | 0.409 | 0.413 |
| `yolov11n-cls` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 67.0 / 85.0 | 62.0 / 85.0 | 64.0 / 85.0 |
| `yolov11n-det` | COCO val2017 (first 200 images) | box mAP50-95 | 0.397 | 0.391 | 0.391 |
| `yolov11n-pose` | COCO val2017 (first 200 images) | keypoint mAP50-95 | 0.477 | 0.440 | 0.432 |
| `yolov11n-seg` | COCO val2017 (first 200 images) | mask mAP50-95 | 0.337 | 0.313 | 0.313 |
| `yolov11s-cls` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 68.0 / 87.0 | 66.0 / 84.0 | 66.0 / 84.0 |
| `yolov11s-det` | COCO val2017 (first 200 images) | box mAP50-95 | 0.503 | 0.463 | 0.464 |
| `yolov11s-pose` | COCO val2017 (first 200 images) | keypoint mAP50-95 | 0.568 | 0.465 | 0.466 |
| `yolov11s-seg` | COCO val2017 (first 200 images) | mask mAP50-95 | 0.416 | 0.378 | 0.385 |
| `yolov11x-cls` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 72.0 / 94.0 | 72.0 / 93.0 | 73.0 / 93.0 |
| `yolov11x-det` | COCO val2017 (first 200 images) | box mAP50-95 | 0.583 | 0.537 | 0.529 |
| `yolov11x-pose` | COCO val2017 (first 200 images) | keypoint mAP50-95 | - | 0.559 | 0.561 |
| `yolov11x-seg` | COCO val2017 (first 200 images) | mask mAP50-95 | 0.468 | 0.422 | 0.421 |

### Datasets

- ImageNet-1k: the 100 validation images listed in [imagenet_val100.txt](./imagenet_val100.txt) (file name and class index). Put them in one directory and keep the synset prefix of the file names.
- COCO: the first 200 images of val2017 sorted by file name, with the official annotations.

Datasets are not included in this repository; obtain them from their official sources under their licenses.

### Usage

```bash
read -r -p "IMAGES directory: " IMAGES
read -r -p "COCO directory: " COCO
python3 evaluator/eval_yolo_cls_imagenet.py --backend pybsnn --model model/c1200/yolov11l-cls-c1200 --images "$IMAGES" --classes runtime/common/imagenet_classes.txt --offset 0 --limit 0
python3 evaluator/eval_yolo_det_coco.py --backend pybsnn --model model/c1200/yolov11l-det-part1-c1200 --images "$COCO"/val2017 --ann "$COCO"/annotations/instances_val2017.json --limit 200 --m2 model/c1200/yolov11l-det-part2-c1200
python3 evaluator/eval_yolo_pose_coco.py --backend pybsnn --model model/c1200/yolov11l-pose-part1-c1200 --images "$COCO"/val2017 --ann "$COCO"/annotations/person_keypoints_val2017.json --limit 200 --m2 model/c1200/yolov11l-pose-part2-c1200
python3 evaluator/eval_yolo_seg_coco.py --backend pybsnn --model model/c1200/yolov11l-seg-part1-c1200 --images "$COCO"/val2017 --ann "$COCO"/annotations/instances_val2017.json --limit 200 --m2 model/c1200/yolov11l-seg-part2-c1200
```

Run this FP32 example on the host from the repository root using the same data. The ONNX backend requires an unsplit float graph. For a split variant, use the export before partitioning and check the output layout. The first part alone is insufficient.

```bash
read -r -p "COCO directory: " COCO
python3 evaluator/eval_yolo_det_coco.py --backend onnx --model conversion/assets/yolov11s-det/yolov11s-det.onnx --images "$COCO"/val2017 --ann "$COCO"/annotations/instances_val2017.json --limit 200
```

## Files

- [`eval_yolo_cls_imagenet.py`](./eval_yolo_cls_imagenet.py): ImageNet Top-1/Top-5 accuracy for YOLO classification models.
- [`eval_yolo_det_coco.py`](./eval_yolo_det_coco.py): COCO val2017 mAP for YOLO detection models with raw per-stride heads.
- [`eval_yolo_pose_coco.py`](./eval_yolo_pose_coco.py): COCO val2017 keypoint & box mAP for YOLO pose estimation models.
- [`eval_yolo_seg_coco.py`](./eval_yolo_seg_coco.py): COCO val2017 mask & box mAP for YOLO instance segmentation models.
