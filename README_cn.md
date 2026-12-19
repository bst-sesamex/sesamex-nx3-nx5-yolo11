[English](./README.md) | 简体中文

# YOLO11

适用平台为 **NX-3000-D008-M** 和 **NX-5000-D016-M**。

Ultralytics YOLO11（n / s / m / l / x），覆盖目标检测、实例分割、姿态估计与图像分类。模型由 BSTNNX 8.3.1 为这两个平台编译。本仓库提供编译后的模型包、Python 与 C++ 示例、转换配置和测试报告。

## 概述

- **任务**：目标检测 / 实例分割 / 姿态估计 / 图像分类
- **上游实现**：[ultralytics/ultralytics](https://github.com/ultralytics/ultralytics)
- **工具链**：BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **板端运行时**：libbsnnrt 0.13.0
训练代码不包含在本仓库中。

### 部署说明

- 输入：640x640 letterbox，BGR 平面排布 uint8。BGR→RGB 与 1/256 缩放由 NPU 输入级完成，运行时不能再做颜色转换。
- 输出：各 stride 的原始检测头；DFL 解码、sigmoid、mask / 关键点组装与 NMS 在 CPU 上完成。
- 分类模型（`-cls`）输入为 224x224 缩放 + 中心裁剪。
- 单图上限为 256 个 DAG。示例支持单段和两段推理，两段模型用 `--m2` 指定第二段。

### 上游预训练权重下载

- Ultralytics 官方 Release v8.3.0（`yolo11{n,s,m,l,x}.pt` / `-seg.pt` / `-pose.pt` / `-cls.pt`）：https://github.com/ultralytics/assets/releases/tag/v8.3.0

## 支持的模型

| 模型 | 任务 | 输入 | 段数 | NX-3000-D008-M (FPS) | NX-5000-D016-M (FPS) |
|-|-|-|-:|-:|-:|
| `yolov11l-cls` | 图像分类 | 1x3x224x224 | 1 | [106.94](benchmarks/a1000/yolov11l-cls-a1000/classify.md) | [180.27](benchmarks/c1200/yolov11l-cls-c1200/classify.md) |
| `yolov11l-det` | 目标检测 | 1x3x640x640 | 2 | 12.09 ([1](benchmarks/a1000/yolov11l-det-part1-a1000/detect.md) + [2](benchmarks/a1000/yolov11l-det-part2-a1000/detect.md)) | 21.84 ([1](benchmarks/c1200/yolov11l-det-part1-c1200/detect.md) + [2](benchmarks/c1200/yolov11l-det-part2-c1200/detect.md)) |
| `yolov11l-pose` | 姿态估计 | 1x3x640x640 | 2 | 11.92 ([1](benchmarks/a1000/yolov11l-pose-part1-a1000/pose.md) + [2](benchmarks/a1000/yolov11l-pose-part2-a1000/pose.md)) | 21.60 ([1](benchmarks/c1200/yolov11l-pose-part1-c1200/pose.md) + [2](benchmarks/c1200/yolov11l-pose-part2-c1200/pose.md)) |
| `yolov11l-seg` | 实例分割 | 1x3x640x640 | 2 | 11.02 ([1](benchmarks/a1000/yolov11l-seg-part1-a1000/segment.md) + [2](benchmarks/a1000/yolov11l-seg-part2-a1000/segment.md)) | 20.15 ([1](benchmarks/c1200/yolov11l-seg-part1-c1200/segment.md) + [2](benchmarks/c1200/yolov11l-seg-part2-c1200/segment.md)) |
| `yolov11m-cls` | 图像分类 | 1x3x224x224 | 1 | [156.37](benchmarks/a1000/yolov11m-cls-a1000/classify.md) | [257.75](benchmarks/c1200/yolov11m-cls-c1200/classify.md) |
| `yolov11m-det` | 目标检测 | 1x3x640x640 | 1 | [23.03](benchmarks/a1000/yolov11m-det-a1000/detect.md) | [40.71](benchmarks/c1200/yolov11m-det-c1200/detect.md) |
| `yolov11m-pose` | 姿态估计 | 1x3x640x640 | 1 | [22.42](benchmarks/a1000/yolov11m-pose-a1000/pose.md) | [39.81](benchmarks/c1200/yolov11m-pose-c1200/pose.md) |
| `yolov11m-seg` | 实例分割 | 1x3x640x640 | 1 | [19.45](benchmarks/a1000/yolov11m-seg-a1000/segment.md) | [35.20](benchmarks/c1200/yolov11m-seg-c1200/segment.md) |
| `yolov11n-cls` | 图像分类 | 1x3x224x224 | 1 | [289.23](benchmarks/a1000/yolov11n-cls-a1000/classify.md) | [500.93](benchmarks/c1200/yolov11n-cls-c1200/classify.md) |
| `yolov11n-det` | 目标检测 | 1x3x640x640 | 1 | [169.26](benchmarks/a1000/yolov11n-det-a1000/detect.md) | [308.20](benchmarks/c1200/yolov11n-det-c1200/detect.md) |
| `yolov11n-pose` | 姿态估计 | 1x3x640x640 | 1 | [44.33](benchmarks/a1000/yolov11n-pose-a1000/pose.md) | [94.85](benchmarks/c1200/yolov11n-pose-c1200/pose.md) |
| `yolov11n-seg` | 实例分割 | 1x3x640x640 | 1 | [41.14](benchmarks/a1000/yolov11n-seg-a1000/segment.md) | [88.04](benchmarks/c1200/yolov11n-seg-c1200/segment.md) |
| `yolov11s-cls` | 图像分类 | 1x3x224x224 | 1 | [242.13](benchmarks/a1000/yolov11s-cls-a1000/classify.md) | [395.99](benchmarks/c1200/yolov11s-cls-c1200/classify.md) |
| `yolov11s-det` | 目标检测 | 1x3x640x640 | 1 | [37.38](benchmarks/a1000/yolov11s-det-a1000/detect.md) | [67.04](benchmarks/c1200/yolov11s-det-c1200/detect.md) |
| `yolov11s-pose` | 姿态估计 | 1x3x640x640 | 1 | [35.91](benchmarks/a1000/yolov11s-pose-a1000/pose.md) | [65.05](benchmarks/c1200/yolov11s-pose-c1200/pose.md) |
| `yolov11s-seg` | 实例分割 | 1x3x640x640 | 1 | [32.80](benchmarks/a1000/yolov11s-seg-a1000/segment.md) | [60.15](benchmarks/c1200/yolov11s-seg-c1200/segment.md) |
| `yolov11x-cls` | 图像分类 | 1x3x224x224 | 1 | [74.42](benchmarks/a1000/yolov11x-cls-a1000/classify.md) | [116.29](benchmarks/c1200/yolov11x-cls-c1200/classify.md) |
| `yolov11x-det` | 目标检测 | 1x3x640x640 | 2 | 8.61 ([1](benchmarks/a1000/yolov11x-det-part1-a1000/detect.md) + [2](benchmarks/a1000/yolov11x-det-part2-a1000/detect.md)) | 13.91 ([1](benchmarks/c1200/yolov11x-det-part1-c1200/detect.md) + [2](benchmarks/c1200/yolov11x-det-part2-c1200/detect.md)) |
| `yolov11x-pose` | 姿态估计 | 1x3x640x640 | 2 | 8.49 ([1](benchmarks/a1000/yolov11x-pose-part1-a1000/pose.md) + [2](benchmarks/a1000/yolov11x-pose-part2-a1000/pose.md)) | 13.73 ([1](benchmarks/c1200/yolov11x-pose-part1-c1200/pose.md) + [2](benchmarks/c1200/yolov11x-pose-part2-c1200/pose.md)) |
| `yolov11x-seg` | 实例分割 | 1x3x640x640 | 2 | 7.61 ([1](benchmarks/a1000/yolov11x-seg-part1-a1000/segment.md) + [2](benchmarks/a1000/yolov11x-seg-part2-a1000/segment.md)) | 12.63 ([1](benchmarks/c1200/yolov11x-seg-part1-c1200/segment.md) + [2](benchmarks/c1200/yolov11x-seg-part2-c1200/segment.md)) |

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。单包速率采用工具未舍入的时延换算，分段合计采用报告中各段的毫秒值。稳定性测试独立计数。多段模型按每个包独立测得的时延各计一次后求和，未计入段间处理和重复调用。此值不能代表完整任务吞吐量。 [测试方法](./evaluator/README_cn.md)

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

INT8 结果为板端实测；FP32 参考为浮点 ONNX 模型在 ONNX Runtime 上对同一批图像的结果。评测集为子集时，数据用于比较 INT8 与 FP32，不能与上游发布的全量结果直接比较。图像列表与命令见 [evaluator/README_cn.md](./evaluator/README_cn.md)。

## 模型包

| 平台 | 模型 | 包目录（按执行顺序） | 大小 | 编译配置 | 测试报告 |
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

模型包在本仓库 `model/<芯片>/<包目录>/` 下，克隆后可直接在板端使用。执行 `sh tools/verify.sh --chip <芯片> <模型>` 按 `manifest.yaml` 校验每个文件的 SHA256。

## 目录结构

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT 许可
├── manifest.yaml                          # 模型索引与逐文件 SHA256
├── model/<chip>/<package>/                # 编译后的模型包
├── conversion/                            # 导出脚本与编译配置
├── benchmarks/<chip>/<package>/<task>.md  # 逐包测试报告
├── runtime/{common,cpp,python}/           # Python 与 C++ 示例、公共头文件
├── evaluator/                             # 性能与精度评测说明
├── test_data/                             # 示例输入与参考输出
├── tools/                                 # zoo.py、校验 / 运行 / 测速脚本、bsnn_bench
```

## 快速开始

板端需要：libbsnnrt 0.13.0 与 PyBSNN，Python 3 及 numpy、opencv-python、PyYAML，C++ 示例需要 g++ / CMake。

在板端执行 `python3 -c "import pybsnn"` 检查依赖。若未安装，请从目标板系统镜像配套的 SDK 发布包获取匹配 Python ABI 和 libbsnnrt 的 wheel，复制到板端后执行以下命令。仓库不含 wheel。

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# 板端，在仓库根目录执行（在 NX-3000-D008-M 平台上使用 --chip a1000）
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 yolov11l-cls
sh tools/run.sh yolov11l-cls --chip c1200
sh tools/benchmark.sh yolov11l-cls --chip c1200

# Python 示例（PyBSNN）
(cd runtime/python && python3 pybsnn_cls_demo.py)
(cd runtime/python && python3 pybsnn_demo.py)
(cd runtime/python && python3 pybsnn_pose_demo.py)
(cd runtime/python && python3 pybsnn_seg_demo.py)

# C++ 示例（板端原生编译）
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

自行转换与编译模型见 [conversion/README_cn.md](./conversion/README_cn.md)。

## 许可

本仓库的代码与文档采用 MIT 许可，见 [LICENSE](./LICENSE)。

模型源自下列第三方项目与数据集，使用、再分发编译后的模型时须同时遵守其许可：

| 组件 | 来源 | 许可 |
|-|-|-|
| 模型代码与权重 | [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | AGPL-3.0 |
| 训练数据 | [COCO (annotations CC BY 4.0; images remain with their owners); ImageNet-1k (classification)](https://cocodataset.org/#termsofuse) | CC BY 4.0 (annotations) |
