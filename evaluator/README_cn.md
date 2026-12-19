[English](./README.md) | 简体中文

# YOLO11 评测说明

本文说明本仓库性能与精度数据的测试方法。

## 准备

- 板卡：NX-3000-D008-M 或 NX-5000-D016-M，已安装 libbsnnrt 0.13.0 与 PyBSNN。
- `model/<芯片>/` 下的模型包已通过 `sh tools/verify.sh --chip <芯片>` 校验。
- 精度评测：板端 Python 3 及 numpy、opencv-python；主机端 onnxruntime（FP32 参考）与 pycocotools（COCO 计分）。

## NPU 推理基准

2026-12-18 · libbsnnrt 0.13.0 · 固件 master-v8.0.0 · 自动选核。

| 板卡 | 系统 | 内核 | bstnpu 驱动 |
|---|---|---|---|
| NX-3000-D008-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D016-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。多段模型按每个包独立测得的时延各计一次后求和，未计入段间处理和重复调用。此值不能代表完整任务吞吐量。

先独立探测两次调用的平均时延。低于 15 ms、15 至不足 80 ms、80 至不足 300 ms、300 ms 及以上分别使用 50、20、8、3 次。单包折算速率由工具使用未舍入时延计算。多包使用各段报告中的毫秒值相加。稳定性测试另行连续运行至少 5 秒，按执行状态统计调用次数。数字链接指向逐包报告。本次测试不验证精度。

| 模型 | 包数 | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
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

### 复测步骤

在目标板安装 g++（C++17）、libbsnnrt 和 libbsrpc 开发文件。从仓库根目录在 Bash 中执行，按板卡选择一个平台。

```bash
CHIP=c1200  # NX-5000-D016-M: c1200, NX-3000-D008-M: a1000
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" yolov11l-cls
sh tools/benchmark.sh yolov11l-cls --chip "$CHIP"
```

## 精度

| 模型 | 评测集 | 指标 | FP32（ONNX Runtime） | NX-3000-D008-M (INT8) | NX-5000-D016-M (INT8) |
|-|-|-|-:|-:|-:|
| `yolov11l-cls` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 73.0 / 91.0 | 72.0 / 91.0 | 72.0 / 92.0 |
| `yolov11l-det` | COCO val2017（前 200 张） | box mAP50-95 | 0.570 | 0.529 | 0.526 |
| `yolov11l-pose` | COCO val2017（前 200 张） | 关键点 mAP50-95 | - | 0.549 | 0.545 |
| `yolov11l-seg` | COCO val2017（前 200 张） | mask mAP50-95 | 0.462 | 0.424 | 0.423 |
| `yolov11m-cls` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 70.0 / 91.0 | 71.0 / 89.0 | 68.0 / 89.0 |
| `yolov11m-det` | COCO val2017（前 200 张） | box mAP50-95 | 0.536 | 0.507 | 0.510 |
| `yolov11m-pose` | COCO val2017（前 200 张） | 关键点 mAP50-95 | 0.635 | 0.551 | 0.547 |
| `yolov11m-seg` | COCO val2017（前 200 张） | mask mAP50-95 | 0.433 | 0.409 | 0.413 |
| `yolov11n-cls` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 67.0 / 85.0 | 62.0 / 85.0 | 64.0 / 85.0 |
| `yolov11n-det` | COCO val2017（前 200 张） | box mAP50-95 | 0.397 | 0.391 | 0.391 |
| `yolov11n-pose` | COCO val2017（前 200 张） | 关键点 mAP50-95 | 0.477 | 0.440 | 0.432 |
| `yolov11n-seg` | COCO val2017（前 200 张） | mask mAP50-95 | 0.337 | 0.313 | 0.313 |
| `yolov11s-cls` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 68.0 / 87.0 | 66.0 / 84.0 | 66.0 / 84.0 |
| `yolov11s-det` | COCO val2017（前 200 张） | box mAP50-95 | 0.503 | 0.463 | 0.464 |
| `yolov11s-pose` | COCO val2017（前 200 张） | 关键点 mAP50-95 | 0.568 | 0.465 | 0.466 |
| `yolov11s-seg` | COCO val2017（前 200 张） | mask mAP50-95 | 0.416 | 0.378 | 0.385 |
| `yolov11x-cls` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 72.0 / 94.0 | 72.0 / 93.0 | 73.0 / 93.0 |
| `yolov11x-det` | COCO val2017（前 200 张） | box mAP50-95 | 0.583 | 0.537 | 0.529 |
| `yolov11x-pose` | COCO val2017（前 200 张） | 关键点 mAP50-95 | - | 0.559 | 0.561 |
| `yolov11x-seg` | COCO val2017（前 200 张） | mask mAP50-95 | 0.468 | 0.422 | 0.421 |

### 评测集

- ImageNet-1k：[imagenet_val100.txt](./imagenet_val100.txt) 列出的 100 张验证集图像（文件名与类别号）。将其放在同一目录，文件名保留 synset 前缀。
- COCO：val2017 按文件名排序的前 200 张图像及官方标注。

数据集不随本仓库提供，请从官方渠道按其许可获取。

### 使用方法

```bash
read -r -p "IMAGES directory: " IMAGES
read -r -p "COCO directory: " COCO
python3 evaluator/eval_yolo_cls_imagenet.py --backend pybsnn --model model/c1200/yolov11l-cls-c1200 --images "$IMAGES" --classes runtime/common/imagenet_classes.txt --offset 0 --limit 0
python3 evaluator/eval_yolo_det_coco.py --backend pybsnn --model model/c1200/yolov11l-det-part1-c1200 --images "$COCO"/val2017 --ann "$COCO"/annotations/instances_val2017.json --limit 200 --m2 model/c1200/yolov11l-det-part2-c1200
python3 evaluator/eval_yolo_pose_coco.py --backend pybsnn --model model/c1200/yolov11l-pose-part1-c1200 --images "$COCO"/val2017 --ann "$COCO"/annotations/person_keypoints_val2017.json --limit 200 --m2 model/c1200/yolov11l-pose-part2-c1200
python3 evaluator/eval_yolo_seg_coco.py --backend pybsnn --model model/c1200/yolov11l-seg-part1-c1200 --images "$COCO"/val2017 --ann "$COCO"/annotations/instances_val2017.json --limit 200 --m2 model/c1200/yolov11l-seg-part2-c1200
```

在主机仓库根目录用相同数据运行以下 FP32 示例。ONNX 后端需要完整浮点图。分段规格应使用拆分前的导出模型，并核对输出布局，不能只加载第一段。

```bash
read -r -p "COCO directory: " COCO
python3 evaluator/eval_yolo_det_coco.py --backend onnx --model conversion/assets/yolov11s-det/yolov11s-det.onnx --images "$COCO"/val2017 --ann "$COCO"/annotations/instances_val2017.json --limit 200
```

## 文件

- [`eval_yolo_cls_imagenet.py`](./eval_yolo_cls_imagenet.py)：ImageNet Top-1/Top-5 accuracy for YOLO classification models
- [`eval_yolo_det_coco.py`](./eval_yolo_det_coco.py)：COCO val2017 mAP for YOLO detection models with raw per-stride heads
- [`eval_yolo_pose_coco.py`](./eval_yolo_pose_coco.py)：COCO val2017 keypoint & box mAP for YOLO pose estimation models
- [`eval_yolo_seg_coco.py`](./eval_yolo_seg_coco.py)：COCO val2017 mask & box mAP for YOLO instance segmentation models
