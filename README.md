English | [简体中文](./README_cn.md)

# YOLO11

Supported platforms: **NX-3000-D008-M** and **NX-5000-D016-M**.

Ultralytics YOLO11 (n, s, m, l, x) for object detection, instance segmentation, pose estimation and image classification. The models are compiled with BSTNNX 8.3.1 for both platforms. This repository provides the compiled packages, Python and C++ samples, conversion configs and test reports.

## Overview

- **Task**: Object detection / Instance segmentation / Pose estimation / Image classification
- **Upstream**: [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics)
- **Toolchain**: BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **Board runtime**: libbsnnrt 0.13.0
Training code is not part of this repository.

### Deployment notes

- Input: 640x640 letterbox, BGR planar uint8. The NPU input stage converts BGR to RGB and scales by 1/256, so the runtime must not convert colors.
- Output: raw per-stride heads; DFL decoding, sigmoid, mask / keypoint assembly and NMS run on the CPU.
- Classification models (`-cls`) take a 224x224 resize + center crop.
- Each graph supports up to 256 DAGs. The demos support one or two parts. For two-part models, pass the second package with `--m2`.

### Upstream pretrained weights

- Ultralytics official Release v8.3.0 (`yolo11{n,s,m,l,x}.pt`, `yolo11{n,s,m,l,x}-seg.pt`, `yolo11{n,s,m,l,x}-pose.pt`, `yolo11{n,s,m,l,x}-cls.pt`): https://github.com/ultralytics/assets/releases/tag/v8.3.0

## Supported models

| Model | Task | Input | Parts | NX-3000-D008-M (FPS) | NX-5000-D016-M (FPS) |
|-|-|-|-:|-:|-:|
| `yolov11l-cls` | Image classification | 1x3x224x224 | 1 | [106.94](benchmarks/a1000/yolov11l-cls-a1000/classify.md) | [180.27](benchmarks/c1200/yolov11l-cls-c1200/classify.md) |
| `yolov11l-det` | Object detection | 1x3x640x640 | 2 | 12.09 ([1](benchmarks/a1000/yolov11l-det-part1-a1000/detect.md) + [2](benchmarks/a1000/yolov11l-det-part2-a1000/detect.md)) | 21.84 ([1](benchmarks/c1200/yolov11l-det-part1-c1200/detect.md) + [2](benchmarks/c1200/yolov11l-det-part2-c1200/detect.md)) |
| `yolov11l-pose` | Pose estimation | 1x3x640x640 | 2 | 11.92 ([1](benchmarks/a1000/yolov11l-pose-part1-a1000/pose.md) + [2](benchmarks/a1000/yolov11l-pose-part2-a1000/pose.md)) | 21.60 ([1](benchmarks/c1200/yolov11l-pose-part1-c1200/pose.md) + [2](benchmarks/c1200/yolov11l-pose-part2-c1200/pose.md)) |
| `yolov11l-seg` | Instance segmentation | 1x3x640x640 | 2 | 11.02 ([1](benchmarks/a1000/yolov11l-seg-part1-a1000/segment.md) + [2](benchmarks/a1000/yolov11l-seg-part2-a1000/segment.md)) | 20.15 ([1](benchmarks/c1200/yolov11l-seg-part1-c1200/segment.md) + [2](benchmarks/c1200/yolov11l-seg-part2-c1200/segment.md)) |
| `yolov11m-cls` | Image classification | 1x3x224x224 | 1 | [156.37](benchmarks/a1000/yolov11m-cls-a1000/classify.md) | [257.75](benchmarks/c1200/yolov11m-cls-c1200/classify.md) |
| `yolov11m-det` | Object detection | 1x3x640x640 | 1 | [23.03](benchmarks/a1000/yolov11m-det-a1000/detect.md) | [40.71](benchmarks/c1200/yolov11m-det-c1200/detect.md) |
| `yolov11m-pose` | Pose estimation | 1x3x640x640 | 1 | [22.42](benchmarks/a1000/yolov11m-pose-a1000/pose.md) | [39.81](benchmarks/c1200/yolov11m-pose-c1200/pose.md) |
| `yolov11m-seg` | Instance segmentation | 1x3x640x640 | 1 | [19.45](benchmarks/a1000/yolov11m-seg-a1000/segment.md) | [35.20](benchmarks/c1200/yolov11m-seg-c1200/segment.md) |
| `yolov11n-cls` | Image classification | 1x3x224x224 | 1 | [289.23](benchmarks/a1000/yolov11n-cls-a1000/classify.md) | [500.93](benchmarks/c1200/yolov11n-cls-c1200/classify.md) |
| `yolov11n-det` | Object detection | 1x3x640x640 | 1 | [169.26](benchmarks/a1000/yolov11n-det-a1000/detect.md) | [308.20](benchmarks/c1200/yolov11n-det-c1200/detect.md) |
| `yolov11n-pose` | Pose estimation | 1x3x640x640 | 1 | [44.33](benchmarks/a1000/yolov11n-pose-a1000/pose.md) | [94.85](benchmarks/c1200/yolov11n-pose-c1200/pose.md) |
| `yolov11n-seg` | Instance segmentation | 1x3x640x640 | 1 | [41.14](benchmarks/a1000/yolov11n-seg-a1000/segment.md) | [88.04](benchmarks/c1200/yolov11n-seg-c1200/segment.md) |
| `yolov11s-cls` | Image classification | 1x3x224x224 | 1 | [242.13](benchmarks/a1000/yolov11s-cls-a1000/classify.md) | [395.99](benchmarks/c1200/yolov11s-cls-c1200/classify.md) |
| `yolov11s-det` | Object detection | 1x3x640x640 | 1 | [37.38](benchmarks/a1000/yolov11s-det-a1000/detect.md) | [67.04](benchmarks/c1200/yolov11s-det-c1200/detect.md) |
| `yolov11s-pose` | Pose estimation | 1x3x640x640 | 1 | [35.91](benchmarks/a1000/yolov11s-pose-a1000/pose.md) | [65.05](benchmarks/c1200/yolov11s-pose-c1200/pose.md) |
| `yolov11s-seg` | Instance segmentation | 1x3x640x640 | 1 | [32.80](benchmarks/a1000/yolov11s-seg-a1000/segment.md) | [60.15](benchmarks/c1200/yolov11s-seg-c1200/segment.md) |
| `yolov11x-cls` | Image classification | 1x3x224x224 | 1 | [74.42](benchmarks/a1000/yolov11x-cls-a1000/classify.md) | [116.29](benchmarks/c1200/yolov11x-cls-c1200/classify.md) |
| `yolov11x-det` | Object detection | 1x3x640x640 | 2 | 8.61 ([1](benchmarks/a1000/yolov11x-det-part1-a1000/detect.md) + [2](benchmarks/a1000/yolov11x-det-part2-a1000/detect.md)) | 13.91 ([1](benchmarks/c1200/yolov11x-det-part1-c1200/detect.md) + [2](benchmarks/c1200/yolov11x-det-part2-c1200/detect.md)) |
| `yolov11x-pose` | Pose estimation | 1x3x640x640 | 2 | 8.49 ([1](benchmarks/a1000/yolov11x-pose-part1-a1000/pose.md) + [2](benchmarks/a1000/yolov11x-pose-part2-a1000/pose.md)) | 13.73 ([1](benchmarks/c1200/yolov11x-pose-part1-c1200/pose.md) + [2](benchmarks/c1200/yolov11x-pose-part2-c1200/pose.md)) |
| `yolov11x-seg` | Instance segmentation | 1x3x640x640 | 2 | 7.61 ([1](benchmarks/a1000/yolov11x-seg-part1-a1000/segment.md) + [2](benchmarks/a1000/yolov11x-seg-part2-a1000/segment.md)) | 12.63 ([1](benchmarks/c1200/yolov11x-seg-part1-c1200/segment.md) + [2](benchmarks/c1200/yolov11x-seg-part2-c1200/segment.md)) |

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds. Single-package rates use the unrounded latency. Split-model sums use the displayed millisecond values. Stability is measured separately. For split models, each package contributes its independently measured latency once. This sum excludes inter-stage processing and repeated calls. It does not measure full task throughput. [Method](./evaluator/README.md)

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

INT8 results are measured on the boards; the FP32 reference runs the float ONNX model in ONNX Runtime on the same images. Where the dataset column names a subset, the figures compare INT8 with FP32 and are not comparable with full-set results published upstream. Image lists and commands are in [evaluator/README.md](./evaluator/README.md).

## Model packages

| Platform | Model | Package directories (execution order) | Size | Config | Report |
|-|-|-|-:|-|-|
| NX-3000-D008-M | `yolov11l-cls` | `yolov11l-cls-a1000` | 14.0 MiB | [1](conversion/configs/a1000/yolov11l-cls-a1000/classify.yaml) | [1](benchmarks/a1000/yolov11l-cls-a1000/classify.md) |
| NX-5000-D016-M | `yolov11l-cls` | `yolov11l-cls-c1200` | 14.0 MiB | [1](conversion/configs/c1200/yolov11l-cls-c1200/classify.yaml) | [1](benchmarks/c1200/yolov11l-cls-c1200/classify.md) |
| NX-3000-D008-M | `yolov11l-det` | `yolov11l-det-part1-a1000` → `yolov11l-det-part2-a1000` | 25.5 MiB | [1](conversion/configs/a1000/yolov11l-det-part1-a1000/detect.yaml) [2](conversion/configs/a1000/yolov11l-det-part2-a1000/detect.yaml) | [1](benchmarks/a1000/yolov11l-det-part1-a1000/detect.md) [2](benchmarks/a1000/yolov11l-det-part2-a1000/detect.md) |
| NX-5000-D016-M | `yolov11l-det` | `yolov11l-det-part1-c1200` → `yolov11l-det-part2-c1200` | 25.2 MiB | [1](conversion/configs/c1200/yolov11l-det-part1-c1200/detect.yaml) [2](conversion/configs/c1200/yolov11l-det-part2-c1200/detect.yaml) | [1](benchmarks/c1200/yolov11l-det-part1-c1200/detect.md) [2](benchmarks/c1200/yolov11l-det-part2-c1200/detect.md) |
| NX-3000-D008-M | `yolov11l-pose` | `yolov11l-pose-part1-a1000` → `yolov11l-pose-part2-a1000` | 26.3 MiB | [1](conversion/configs/a1000/yolov11l-pose-part1-a1000/pose.yaml) [2](conversion/configs/a1000/yolov11l-pose-part2-a1000/pose.yaml) | [1](benchmarks/a1000/yolov11l-pose-part1-a1000/pose.md) [2](benchmarks/a1000/yolov11l-pose-part2-a1000/pose.md) |
| NX-5000-D016-M | `yolov11l-pose` | `yolov11l-pose-part1-c1200` → `yolov11l-pose-part2-c1200` | 26.0 MiB | [1](conversion/configs/c1200/yolov11l-pose-part1-c1200/pose.yaml) [2](conversion/configs/c1200/yolov11l-pose-part2-c1200/pose.yaml) | [1](benchmarks/c1200/yolov11l-pose-part1-c1200/pose.md) [2](benchmarks/c1200/yolov11l-pose-part2-c1200/pose.md) |
| NX-3000-D008-M | `yolov11l-seg` | `yolov11l-seg-part1-a1000` → `yolov11l-seg-part2-a1000` | 27.7 MiB | [1](conversion/configs/a1000/yolov11l-seg-part1-a1000/segment.yaml) [2](conversion/configs/a1000/yolov11l-seg-part2-a1000/segment.yaml) | [1](benchmarks/a1000/yolov11l-seg-part1-a1000/segment.md) [2](benchmarks/a1000/yolov11l-seg-part2-a1000/segment.md) |
| NX-5000-D016-M | `yolov11l-seg` | `yolov11l-seg-part1-c1200` → `yolov11l-seg-part2-c1200` | 27.4 MiB | [1](conversion/configs/c1200/yolov11l-seg-part1-c1200/segment.yaml) [2](conversion/configs/c1200/yolov11l-seg-part2-c1200/segment.yaml) | [1](benchmarks/c1200/yolov11l-seg-part1-c1200/segment.md) [2](benchmarks/c1200/yolov11l-seg-part2-c1200/segment.md) |
| NX-3000-D008-M | `yolov11m-cls` | `yolov11m-cls-a1000` | 11.4 MiB | [1](conversion/configs/a1000/yolov11m-cls-a1000/classify.yaml) | [1](benchmarks/a1000/yolov11m-cls-a1000/classify.md) |
| NX-5000-D016-M | `yolov11m-cls` | `yolov11m-cls-c1200` | 11.4 MiB | [1](conversion/configs/c1200/yolov11m-cls-c1200/classify.yaml) | [1](benchmarks/c1200/yolov11m-cls-c1200/classify.md) |
| NX-3000-D008-M | `yolov11m-det` | `yolov11m-det-a1000` | 19.9 MiB | [1](conversion/configs/a1000/yolov11m-det-a1000/detect.yaml) | [1](benchmarks/a1000/yolov11m-det-a1000/detect.md) |
| NX-5000-D016-M | `yolov11m-det` | `yolov11m-det-c1200` | 19.9 MiB | [1](conversion/configs/c1200/yolov11m-det-c1200/detect.yaml) | [1](benchmarks/c1200/yolov11m-det-c1200/detect.md) |
| NX-3000-D008-M | `yolov11m-pose` | `yolov11m-pose-a1000` | 20.7 MiB | [1](conversion/configs/a1000/yolov11m-pose-a1000/pose.yaml) | [1](benchmarks/a1000/yolov11m-pose-a1000/pose.md) |
| NX-5000-D016-M | `yolov11m-pose` | `yolov11m-pose-c1200` | 20.7 MiB | [1](conversion/configs/c1200/yolov11m-pose-c1200/pose.yaml) | [1](benchmarks/c1200/yolov11m-pose-c1200/pose.md) |
| NX-3000-D008-M | `yolov11m-seg` | `yolov11m-seg-a1000` | 22.2 MiB | [1](conversion/configs/a1000/yolov11m-seg-a1000/segment.yaml) | [1](benchmarks/a1000/yolov11m-seg-a1000/segment.md) |
| NX-5000-D016-M | `yolov11m-seg` | `yolov11m-seg-c1200` | 22.2 MiB | [1](conversion/configs/c1200/yolov11m-seg-c1200/segment.yaml) | [1](benchmarks/c1200/yolov11m-seg-c1200/segment.md) |
| NX-3000-D008-M | `yolov11n-cls` | `yolov11n-cls-a1000` | 2.9 MiB | [1](conversion/configs/a1000/yolov11n-cls-a1000/classify.yaml) | [1](benchmarks/a1000/yolov11n-cls-a1000/classify.md) |
| NX-5000-D016-M | `yolov11n-cls` | `yolov11n-cls-c1200` | 2.9 MiB | [1](conversion/configs/c1200/yolov11n-cls-c1200/classify.yaml) | [1](benchmarks/c1200/yolov11n-cls-c1200/classify.md) |
| NX-3000-D008-M | `yolov11n-det` | `yolov11n-det-a1000` | 2.8 MiB | [1](conversion/configs/a1000/yolov11n-det-a1000/detect.yaml) | [1](benchmarks/a1000/yolov11n-det-a1000/detect.md) |
| NX-5000-D016-M | `yolov11n-det` | `yolov11n-det-c1200` | 2.8 MiB | [1](conversion/configs/c1200/yolov11n-det-c1200/detect.yaml) | [1](benchmarks/c1200/yolov11n-det-c1200/detect.md) |
| NX-3000-D008-M | `yolov11n-pose` | `yolov11n-pose-a1000` | 3.2 MiB | [1](conversion/configs/a1000/yolov11n-pose-a1000/pose.yaml) | [1](benchmarks/a1000/yolov11n-pose-a1000/pose.md) |
| NX-5000-D016-M | `yolov11n-pose` | `yolov11n-pose-c1200` | 3.2 MiB | [1](conversion/configs/c1200/yolov11n-pose-c1200/pose.yaml) | [1](benchmarks/c1200/yolov11n-pose-c1200/pose.md) |
| NX-3000-D008-M | `yolov11n-seg` | `yolov11n-seg-a1000` | 3.2 MiB | [1](conversion/configs/a1000/yolov11n-seg-a1000/segment.yaml) | [1](benchmarks/a1000/yolov11n-seg-a1000/segment.md) |
| NX-5000-D016-M | `yolov11n-seg` | `yolov11n-seg-c1200` | 3.2 MiB | [1](conversion/configs/c1200/yolov11n-seg-c1200/segment.yaml) | [1](benchmarks/c1200/yolov11n-seg-c1200/segment.md) |
| NX-3000-D008-M | `yolov11s-cls` | `yolov11s-cls-a1000` | 6.7 MiB | [1](conversion/configs/a1000/yolov11s-cls-a1000/classify.yaml) | [1](benchmarks/a1000/yolov11s-cls-a1000/classify.md) |
| NX-5000-D016-M | `yolov11s-cls` | `yolov11s-cls-c1200` | 6.7 MiB | [1](conversion/configs/c1200/yolov11s-cls-c1200/classify.yaml) | [1](benchmarks/c1200/yolov11s-cls-c1200/classify.md) |
| NX-3000-D008-M | `yolov11s-det` | `yolov11s-det-a1000` | 9.6 MiB | [1](conversion/configs/a1000/yolov11s-det-a1000/detect.yaml) | [1](benchmarks/a1000/yolov11s-det-a1000/detect.md) |
| NX-5000-D016-M | `yolov11s-det` | `yolov11s-det-c1200` | 9.6 MiB | [1](conversion/configs/c1200/yolov11s-det-c1200/detect.yaml) | [1](benchmarks/c1200/yolov11s-det-c1200/detect.md) |
| NX-3000-D008-M | `yolov11s-pose` | `yolov11s-pose-a1000` | 10.2 MiB | [1](conversion/configs/a1000/yolov11s-pose-a1000/pose.yaml) | [1](benchmarks/a1000/yolov11s-pose-a1000/pose.md) |
| NX-5000-D016-M | `yolov11s-pose` | `yolov11s-pose-c1200` | 10.2 MiB | [1](conversion/configs/c1200/yolov11s-pose-c1200/pose.yaml) | [1](benchmarks/c1200/yolov11s-pose-c1200/pose.md) |
| NX-3000-D008-M | `yolov11s-seg` | `yolov11s-seg-a1000` | 10.2 MiB | [1](conversion/configs/a1000/yolov11s-seg-a1000/segment.yaml) | [1](benchmarks/a1000/yolov11s-seg-a1000/segment.md) |
| NX-5000-D016-M | `yolov11s-seg` | `yolov11s-seg-c1200` | 10.2 MiB | [1](conversion/configs/c1200/yolov11s-seg-c1200/segment.yaml) | [1](benchmarks/c1200/yolov11s-seg-c1200/segment.md) |
| NX-3000-D008-M | `yolov11x-cls` | `yolov11x-cls-a1000` | 28.9 MiB | [1](conversion/configs/a1000/yolov11x-cls-a1000/classify.yaml) | [1](benchmarks/a1000/yolov11x-cls-a1000/classify.md) |
| NX-5000-D016-M | `yolov11x-cls` | `yolov11x-cls-c1200` | 28.9 MiB | [1](conversion/configs/c1200/yolov11x-cls-c1200/classify.yaml) | [1](benchmarks/c1200/yolov11x-cls-c1200/classify.md) |
| NX-3000-D008-M | `yolov11x-det` | `yolov11x-det-part1-a1000` → `yolov11x-det-part2-a1000` | 55.9 MiB | [1](conversion/configs/a1000/yolov11x-det-part1-a1000/detect.yaml) [2](conversion/configs/a1000/yolov11x-det-part2-a1000/detect.yaml) | [1](benchmarks/a1000/yolov11x-det-part1-a1000/detect.md) [2](benchmarks/a1000/yolov11x-det-part2-a1000/detect.md) |
| NX-5000-D016-M | `yolov11x-det` | `yolov11x-det-part1-c1200` → `yolov11x-det-part2-c1200` | 55.6 MiB | [1](conversion/configs/c1200/yolov11x-det-part1-c1200/detect.yaml) [2](conversion/configs/c1200/yolov11x-det-part2-c1200/detect.yaml) | [1](benchmarks/c1200/yolov11x-det-part1-c1200/detect.md) [2](benchmarks/c1200/yolov11x-det-part2-c1200/detect.md) |
| NX-3000-D008-M | `yolov11x-pose` | `yolov11x-pose-part1-a1000` → `yolov11x-pose-part2-a1000` | 57.7 MiB | [1](conversion/configs/a1000/yolov11x-pose-part1-a1000/pose.yaml) [2](conversion/configs/a1000/yolov11x-pose-part2-a1000/pose.yaml) | [1](benchmarks/a1000/yolov11x-pose-part1-a1000/pose.md) [2](benchmarks/a1000/yolov11x-pose-part2-a1000/pose.md) |
| NX-5000-D016-M | `yolov11x-pose` | `yolov11x-pose-part1-c1200` → `yolov11x-pose-part2-c1200` | 57.4 MiB | [1](conversion/configs/c1200/yolov11x-pose-part1-c1200/pose.yaml) [2](conversion/configs/c1200/yolov11x-pose-part2-c1200/pose.yaml) | [1](benchmarks/c1200/yolov11x-pose-part1-c1200/pose.md) [2](benchmarks/c1200/yolov11x-pose-part2-c1200/pose.md) |
| NX-3000-D008-M | `yolov11x-seg` | `yolov11x-seg-part1-a1000` → `yolov11x-seg-part2-a1000` | 60.9 MiB | [1](conversion/configs/a1000/yolov11x-seg-part1-a1000/segment.yaml) [2](conversion/configs/a1000/yolov11x-seg-part2-a1000/segment.yaml) | [1](benchmarks/a1000/yolov11x-seg-part1-a1000/segment.md) [2](benchmarks/a1000/yolov11x-seg-part2-a1000/segment.md) |
| NX-5000-D016-M | `yolov11x-seg` | `yolov11x-seg-part1-c1200` → `yolov11x-seg-part2-c1200` | 60.6 MiB | [1](conversion/configs/c1200/yolov11x-seg-part1-c1200/segment.yaml) [2](conversion/configs/c1200/yolov11x-seg-part2-c1200/segment.yaml) | [1](benchmarks/c1200/yolov11x-seg-part1-c1200/segment.md) [2](benchmarks/c1200/yolov11x-seg-part2-c1200/segment.md) |

The model packages are stored in this repository under `model/<chip>/<package>/` and can be used on the board right after cloning. Run `sh tools/verify.sh --chip <chip> <model>` to check every file against the SHA256 in `manifest.yaml`.

## Layout

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT
├── manifest.yaml                          # model index and per-file SHA256
├── model/<chip>/<package>/                # compiled model packages
├── conversion/                            # export scripts and compile configs
├── benchmarks/<chip>/<package>/<task>.md  # per-package test report
├── runtime/{common,cpp,python}/           # Python and C++ samples, shared headers
├── evaluator/                             # benchmark and accuracy instructions
├── test_data/                             # sample inputs and reference outputs
├── tools/                                 # zoo.py, verify / run / benchmark scripts, bsnn_bench
```

## Quick start

Requirements on the board: libbsnnrt 0.13.0 with PyBSNN, Python 3 with numpy, opencv-python and PyYAML, and g++ / CMake for the C++ sample.

Check the board installation with `python3 -c "import pybsnn"`. To install PyBSNN, obtain a wheel matching the board image, Python ABI and libbsnnrt from the corresponding SDK release. Copy it to the board. The repository does not include a wheel.

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# On the board, from the repository root (use --chip a1000 on NX-3000-D008-M)
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 yolov11l-cls
sh tools/run.sh yolov11l-cls --chip c1200
sh tools/benchmark.sh yolov11l-cls --chip c1200

# Python sample (PyBSNN)
(cd runtime/python && python3 pybsnn_cls_demo.py)
(cd runtime/python && python3 pybsnn_demo.py)
(cd runtime/python && python3 pybsnn_pose_demo.py)
(cd runtime/python && python3 pybsnn_seg_demo.py)

# C++ sample (native build on the board)
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

To compile the models yourself, see [conversion/README.md](./conversion/README.md).

## License

The code and documentation in this repository are licensed under the MIT License, see [LICENSE](./LICENSE).

The models are derived from the third-party projects and datasets below. Use and redistribution of the compiled models must also follow their licenses:

| Component | Source | License |
|-|-|-|
| Model code and weights | [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | AGPL-3.0 |
| Training data | [COCO (annotations CC BY 4.0; images remain with their owners); ImageNet-1k (classification)](https://cocodataset.org/#termsofuse) | CC BY 4.0 (annotations) |
