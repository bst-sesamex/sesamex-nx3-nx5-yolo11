[English](./README.md) | 简体中文

# YOLO11 模型转换

`model/` 下的模型包由 `configs/` 中的配置经 BSTNNX 8.3.1 工具链（`bstnnx_run`，编译器版本 `8.3.1-de1720ad`）编译得到。训练代码不包含在本仓库中。

n 规格检测配置使用随附的 `*-bst-relu6.onnx`。直接编译无需原始 `.pt`。从官方检查点重新导出时需复现 ReLU6 替换和检测头输出布局，并与随附 ONNX 对照验证。

## 上游预训练权重下载

- Ultralytics 官方 Release v8.3.0（`yolo11{n,s,m,l,x}.pt` / `-seg.pt` / `-pose.pt` / `-cls.pt`）：https://github.com/ultralytics/assets/releases/tag/v8.3.0

## 步骤

1. **浮点模型**：每个发布模型包所用的浮点 ONNX 都在 `assets/` 下，配置中的 `model_path` 指向它。需要时可用下列脚本从上游权重重新导出。
2. **校准数据**：校准数据不随仓库提供，请自行准备，放到配置中 `input_data_set_path` 指定的目录（见下表“校准输入”列）：`image_folder_data_reader` 用图像，`npy_folder_data_reader` 用 `.npy` 文件。标为“随机”的配置使用 `random_data_reader`，不需要数据。分段模型的后续段，校准数据是前一段对同一批输入的量化输出。
3. **编译**　在已安装 BSTNNX 8.3.1 的主机环境中，从仓库根目录执行以下命令。

```bash
cd conversion
bstnnx_run --config configs/a1000/yolov11l-cls-a1000/classify.yaml
bstnnx_run --config configs/c1200/yolov11l-cls-c1200/classify.yaml
```

4. **验证产物**　将新生成的模型包保存在独立目录中验证，保留发布包及原始校验值。维护者发布新版本时再一起更新模型、配置、校验清单和测试报告。

脚本与配置中的路径均相对于 `conversion/`；导出脚本默认上游代码、权重与中间文件位于 `./work/`，请按实际环境调整。

## 脚本

- [`calibration_list_coco.txt`](./calibration_list_coco.txt)
- [`calibration_list_imagenet.txt`](./calibration_list_imagenet.txt)
- [`export_onnx_yolo.py`](./export_onnx_yolo.py)：Export an Ultralytics YOLO checkpoint (detect / segment / pose / classify) to ONNX。
- [`make_part2_calib.py`](./make_part2_calib.py)：Make the part2 calibration set of a two-stage split model (fake-quantized part1 features)。
- [`prep_calib_images.py`](./prep_calib_images.py)：Build a calibration image folder that bstnnx_run reads without resizing。
- [`split_yolo_onnx.py`](./split_yolo_onnx.py)：Split an Ultralytics YOLO ONNX (v10/v11/v12 det/seg/pose) into part1 & part2。

## 编译配置

| 平台 | 包目录 | 配置 | 浮点模型（`model_path`） | 随附 | 校准输入 |
|-|-|-|-|-|-|
| NX-3000-D008-M | `yolov11l-cls-a1000` | [configs/a1000/yolov11l-cls-a1000/classify.yaml](configs/a1000/yolov11l-cls-a1000/classify.yaml) | `./assets/yolov11l-cls/yolov11l-cls.onnx` | 是 | 图像 `./calibration_images/yolov11l-cls` |
| NX-5000-D016-M | `yolov11l-cls-c1200` | [configs/c1200/yolov11l-cls-c1200/classify.yaml](configs/c1200/yolov11l-cls-c1200/classify.yaml) | `./assets/yolov11l-cls/yolov11l-cls.onnx` | 是 | 图像 `./calibration_images/yolov11l-cls` |
| NX-3000-D008-M | `yolov11l-det-part1-a1000` | [configs/a1000/yolov11l-det-part1-a1000/detect.yaml](configs/a1000/yolov11l-det-part1-a1000/detect.yaml) | `./assets/yolov11l-det-part1/yolov11l-det-part1.onnx` | 是 | 图像 `./calibration_images/yolov11l-det-part1` |
| NX-3000-D008-M | `yolov11l-det-part2-a1000` | [configs/a1000/yolov11l-det-part2-a1000/detect.yaml](configs/a1000/yolov11l-det-part2-a1000/detect.yaml) | `./assets/yolov11l-det-part2/yolov11l-det-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11l-det-part1-c1200` | [configs/c1200/yolov11l-det-part1-c1200/detect.yaml](configs/c1200/yolov11l-det-part1-c1200/detect.yaml) | `./assets/yolov11l-det-part1/yolov11l-det-part1.onnx` | 是 | 图像 `./calibration_images/yolov11l-det-part1` |
| NX-5000-D016-M | `yolov11l-det-part2-c1200` | [configs/c1200/yolov11l-det-part2-c1200/detect.yaml](configs/c1200/yolov11l-det-part2-c1200/detect.yaml) | `./assets/yolov11l-det-part2/yolov11l-det-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-3000-D008-M | `yolov11l-pose-part1-a1000` | [configs/a1000/yolov11l-pose-part1-a1000/pose.yaml](configs/a1000/yolov11l-pose-part1-a1000/pose.yaml) | `./assets/yolov11l-pose-part1/yolov11l-pose-part1.onnx` | 是 | 图像 `./calibration_images/yolov11l-pose-part1` |
| NX-3000-D008-M | `yolov11l-pose-part2-a1000` | [configs/a1000/yolov11l-pose-part2-a1000/pose.yaml](configs/a1000/yolov11l-pose-part2-a1000/pose.yaml) | `./assets/yolov11l-pose-part2/yolov11l-pose-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11l-pose-part1-c1200` | [configs/c1200/yolov11l-pose-part1-c1200/pose.yaml](configs/c1200/yolov11l-pose-part1-c1200/pose.yaml) | `./assets/yolov11l-pose-part1/yolov11l-pose-part1.onnx` | 是 | 图像 `./calibration_images/yolov11l-pose-part1` |
| NX-5000-D016-M | `yolov11l-pose-part2-c1200` | [configs/c1200/yolov11l-pose-part2-c1200/pose.yaml](configs/c1200/yolov11l-pose-part2-c1200/pose.yaml) | `./assets/yolov11l-pose-part2/yolov11l-pose-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-3000-D008-M | `yolov11l-seg-part1-a1000` | [configs/a1000/yolov11l-seg-part1-a1000/segment.yaml](configs/a1000/yolov11l-seg-part1-a1000/segment.yaml) | `./assets/yolov11l-seg-part1/yolov11l-seg-part1.onnx` | 是 | 图像 `./calibration_images/yolov11l-seg-part1` |
| NX-3000-D008-M | `yolov11l-seg-part2-a1000` | [configs/a1000/yolov11l-seg-part2-a1000/segment.yaml](configs/a1000/yolov11l-seg-part2-a1000/segment.yaml) | `./assets/yolov11l-seg-part2/yolov11l-seg-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11l-seg-part1-c1200` | [configs/c1200/yolov11l-seg-part1-c1200/segment.yaml](configs/c1200/yolov11l-seg-part1-c1200/segment.yaml) | `./assets/yolov11l-seg-part1/yolov11l-seg-part1.onnx` | 是 | 图像 `./calibration_images/yolov11l-seg-part1` |
| NX-5000-D016-M | `yolov11l-seg-part2-c1200` | [configs/c1200/yolov11l-seg-part2-c1200/segment.yaml](configs/c1200/yolov11l-seg-part2-c1200/segment.yaml) | `./assets/yolov11l-seg-part2/yolov11l-seg-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-3000-D008-M | `yolov11m-cls-a1000` | [configs/a1000/yolov11m-cls-a1000/classify.yaml](configs/a1000/yolov11m-cls-a1000/classify.yaml) | `./assets/yolov11m-cls/yolov11m-cls.onnx` | 是 | 图像 `./calibration_images/yolov11m-cls` |
| NX-5000-D016-M | `yolov11m-cls-c1200` | [configs/c1200/yolov11m-cls-c1200/classify.yaml](configs/c1200/yolov11m-cls-c1200/classify.yaml) | `./assets/yolov11m-cls/yolov11m-cls.onnx` | 是 | 图像 `./calibration_images/yolov11m-cls` |
| NX-3000-D008-M | `yolov11m-det-a1000` | [configs/a1000/yolov11m-det-a1000/detect.yaml](configs/a1000/yolov11m-det-a1000/detect.yaml) | `./assets/yolov11m-det/yolov11m-det.onnx` | 是 | 图像 `./calibration_images/yolov11m-det` |
| NX-5000-D016-M | `yolov11m-det-c1200` | [configs/c1200/yolov11m-det-c1200/detect.yaml](configs/c1200/yolov11m-det-c1200/detect.yaml) | `./assets/yolov11m-det/yolov11m-det.onnx` | 是 | 图像 `./calibration_images/yolov11m-det` |
| NX-3000-D008-M | `yolov11m-pose-a1000` | [configs/a1000/yolov11m-pose-a1000/pose.yaml](configs/a1000/yolov11m-pose-a1000/pose.yaml) | `./assets/yolov11m-pose/yolov11m-pose.onnx` | 是 | 图像 `./calibration_images/yolov11m-pose` |
| NX-5000-D016-M | `yolov11m-pose-c1200` | [configs/c1200/yolov11m-pose-c1200/pose.yaml](configs/c1200/yolov11m-pose-c1200/pose.yaml) | `./assets/yolov11m-pose/yolov11m-pose.onnx` | 是 | 图像 `./calibration_images/yolov11m-pose` |
| NX-3000-D008-M | `yolov11m-seg-a1000` | [configs/a1000/yolov11m-seg-a1000/segment.yaml](configs/a1000/yolov11m-seg-a1000/segment.yaml) | `./assets/yolov11m-seg/yolov11m-seg.onnx` | 是 | 图像 `./calibration_images/yolov11m-seg` |
| NX-5000-D016-M | `yolov11m-seg-c1200` | [configs/c1200/yolov11m-seg-c1200/segment.yaml](configs/c1200/yolov11m-seg-c1200/segment.yaml) | `./assets/yolov11m-seg/yolov11m-seg.onnx` | 是 | 图像 `./calibration_images/yolov11m-seg` |
| NX-3000-D008-M | `yolov11n-cls-a1000` | [configs/a1000/yolov11n-cls-a1000/classify.yaml](configs/a1000/yolov11n-cls-a1000/classify.yaml) | `./assets/yolov11n-cls/yolov11n-cls.onnx` | 是 | 图像 `./calibration_images/yolov11n-cls` |
| NX-5000-D016-M | `yolov11n-cls-c1200` | [configs/c1200/yolov11n-cls-c1200/classify.yaml](configs/c1200/yolov11n-cls-c1200/classify.yaml) | `./assets/yolov11n-cls/yolov11n-cls.onnx` | 是 | 图像 `./calibration_images/yolov11n-cls` |
| NX-3000-D008-M | `yolov11n-det-a1000` | [configs/a1000/yolov11n-det-a1000/detect.yaml](configs/a1000/yolov11n-det-a1000/detect.yaml) | `./assets/yolov11n-det/yolo11n-bst-relu6.onnx` | 是 | 图像 `./calibration_images/yolov11n-det` |
| NX-5000-D016-M | `yolov11n-det-c1200` | [configs/c1200/yolov11n-det-c1200/detect.yaml](configs/c1200/yolov11n-det-c1200/detect.yaml) | `./assets/yolov11n-det/yolo11n-bst-relu6.onnx` | 是 | 图像 `./calibration_images/yolov11n-det` |
| NX-3000-D008-M | `yolov11n-pose-a1000` | [configs/a1000/yolov11n-pose-a1000/pose.yaml](configs/a1000/yolov11n-pose-a1000/pose.yaml) | `./assets/yolov11n-pose/yolov11n-pose.onnx` | 是 | 图像 `./calibration_images/yolov11n-pose` |
| NX-5000-D016-M | `yolov11n-pose-c1200` | [configs/c1200/yolov11n-pose-c1200/pose.yaml](configs/c1200/yolov11n-pose-c1200/pose.yaml) | `./assets/yolov11n-pose/yolov11n-pose.onnx` | 是 | 图像 `./calibration_images/yolov11n-pose` |
| NX-3000-D008-M | `yolov11n-seg-a1000` | [configs/a1000/yolov11n-seg-a1000/segment.yaml](configs/a1000/yolov11n-seg-a1000/segment.yaml) | `./assets/yolov11n-seg/yolov11n-seg.onnx` | 是 | 图像 `./calibration_images/yolov11n-seg` |
| NX-5000-D016-M | `yolov11n-seg-c1200` | [configs/c1200/yolov11n-seg-c1200/segment.yaml](configs/c1200/yolov11n-seg-c1200/segment.yaml) | `./assets/yolov11n-seg/yolov11n-seg.onnx` | 是 | 图像 `./calibration_images/yolov11n-seg` |
| NX-3000-D008-M | `yolov11s-cls-a1000` | [configs/a1000/yolov11s-cls-a1000/classify.yaml](configs/a1000/yolov11s-cls-a1000/classify.yaml) | `./assets/yolov11s-cls/yolov11s-cls.onnx` | 是 | 图像 `./calibration_images/yolov11s-cls` |
| NX-5000-D016-M | `yolov11s-cls-c1200` | [configs/c1200/yolov11s-cls-c1200/classify.yaml](configs/c1200/yolov11s-cls-c1200/classify.yaml) | `./assets/yolov11s-cls/yolov11s-cls.onnx` | 是 | 图像 `./calibration_images/yolov11s-cls` |
| NX-3000-D008-M | `yolov11s-det-a1000` | [configs/a1000/yolov11s-det-a1000/detect.yaml](configs/a1000/yolov11s-det-a1000/detect.yaml) | `./assets/yolov11s-det/yolov11s-det.onnx` | 是 | 图像 `./calibration_images/yolov11s-det` |
| NX-5000-D016-M | `yolov11s-det-c1200` | [configs/c1200/yolov11s-det-c1200/detect.yaml](configs/c1200/yolov11s-det-c1200/detect.yaml) | `./assets/yolov11s-det/yolov11s-det.onnx` | 是 | 图像 `./calibration_images/yolov11s-det` |
| NX-3000-D008-M | `yolov11s-pose-a1000` | [configs/a1000/yolov11s-pose-a1000/pose.yaml](configs/a1000/yolov11s-pose-a1000/pose.yaml) | `./assets/yolov11s-pose/yolov11s-pose.onnx` | 是 | 图像 `./calibration_images/yolov11s-pose` |
| NX-5000-D016-M | `yolov11s-pose-c1200` | [configs/c1200/yolov11s-pose-c1200/pose.yaml](configs/c1200/yolov11s-pose-c1200/pose.yaml) | `./assets/yolov11s-pose/yolov11s-pose.onnx` | 是 | 图像 `./calibration_images/yolov11s-pose` |
| NX-3000-D008-M | `yolov11s-seg-a1000` | [configs/a1000/yolov11s-seg-a1000/segment.yaml](configs/a1000/yolov11s-seg-a1000/segment.yaml) | `./assets/yolov11s-seg/yolov11s-seg.onnx` | 是 | 图像 `./calibration_images/yolov11s-seg` |
| NX-5000-D016-M | `yolov11s-seg-c1200` | [configs/c1200/yolov11s-seg-c1200/segment.yaml](configs/c1200/yolov11s-seg-c1200/segment.yaml) | `./assets/yolov11s-seg/yolov11s-seg.onnx` | 是 | 图像 `./calibration_images/yolov11s-seg` |
| NX-3000-D008-M | `yolov11x-cls-a1000` | [configs/a1000/yolov11x-cls-a1000/classify.yaml](configs/a1000/yolov11x-cls-a1000/classify.yaml) | `./assets/yolov11x-cls/yolov11x-cls.onnx` | 是 | 图像 `./calibration_images/yolov11x-cls` |
| NX-5000-D016-M | `yolov11x-cls-c1200` | [configs/c1200/yolov11x-cls-c1200/classify.yaml](configs/c1200/yolov11x-cls-c1200/classify.yaml) | `./assets/yolov11x-cls/yolov11x-cls.onnx` | 是 | 图像 `./calibration_images/yolov11x-cls` |
| NX-3000-D008-M | `yolov11x-det-part1-a1000` | [configs/a1000/yolov11x-det-part1-a1000/detect.yaml](configs/a1000/yolov11x-det-part1-a1000/detect.yaml) | `./assets/yolov11x-det-part1/yolov11x-det-part1.onnx` | 是 | 图像 `./calibration_images/yolov11x-det-part1` |
| NX-3000-D008-M | `yolov11x-det-part2-a1000` | [configs/a1000/yolov11x-det-part2-a1000/detect.yaml](configs/a1000/yolov11x-det-part2-a1000/detect.yaml) | `./assets/yolov11x-det-part2/yolov11x-det-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11x-det-part1-c1200` | [configs/c1200/yolov11x-det-part1-c1200/detect.yaml](configs/c1200/yolov11x-det-part1-c1200/detect.yaml) | `./assets/yolov11x-det-part1/yolov11x-det-part1.onnx` | 是 | 图像 `./calibration_images/yolov11x-det-part1` |
| NX-5000-D016-M | `yolov11x-det-part2-c1200` | [configs/c1200/yolov11x-det-part2-c1200/detect.yaml](configs/c1200/yolov11x-det-part2-c1200/detect.yaml) | `./assets/yolov11x-det-part2/yolov11x-det-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-3000-D008-M | `yolov11x-pose-part1-a1000` | [configs/a1000/yolov11x-pose-part1-a1000/pose.yaml](configs/a1000/yolov11x-pose-part1-a1000/pose.yaml) | `./assets/yolov11x-pose-part1/yolov11x-pose-part1.onnx` | 是 | 图像 `./calibration_images/yolov11x-pose-part1` |
| NX-3000-D008-M | `yolov11x-pose-part2-a1000` | [configs/a1000/yolov11x-pose-part2-a1000/pose.yaml](configs/a1000/yolov11x-pose-part2-a1000/pose.yaml) | `./assets/yolov11x-pose-part2/yolov11x-pose-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11x-pose-part1-c1200` | [configs/c1200/yolov11x-pose-part1-c1200/pose.yaml](configs/c1200/yolov11x-pose-part1-c1200/pose.yaml) | `./assets/yolov11x-pose-part1/yolov11x-pose-part1.onnx` | 是 | 图像 `./calibration_images/yolov11x-pose-part1` |
| NX-5000-D016-M | `yolov11x-pose-part2-c1200` | [configs/c1200/yolov11x-pose-part2-c1200/pose.yaml](configs/c1200/yolov11x-pose-part2-c1200/pose.yaml) | `./assets/yolov11x-pose-part2/yolov11x-pose-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-3000-D008-M | `yolov11x-seg-part1-a1000` | [configs/a1000/yolov11x-seg-part1-a1000/segment.yaml](configs/a1000/yolov11x-seg-part1-a1000/segment.yaml) | `./assets/yolov11x-seg-part1/yolov11x-seg-part1.onnx` | 是 | 图像 `./calibration_images/yolov11x-seg-part1` |
| NX-3000-D008-M | `yolov11x-seg-part2-a1000` | [configs/a1000/yolov11x-seg-part2-a1000/segment.yaml](configs/a1000/yolov11x-seg-part2-a1000/segment.yaml) | `./assets/yolov11x-seg-part2/yolov11x-seg-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11x-seg-part1-c1200` | [configs/c1200/yolov11x-seg-part1-c1200/segment.yaml](configs/c1200/yolov11x-seg-part1-c1200/segment.yaml) | `./assets/yolov11x-seg-part1/yolov11x-seg-part1.onnx` | 是 | 图像 `./calibration_images/yolov11x-seg-part1` |
| NX-5000-D016-M | `yolov11x-seg-part2-c1200` | [configs/c1200/yolov11x-seg-part2-c1200/segment.yaml](configs/c1200/yolov11x-seg-part2-c1200/segment.yaml) | `./assets/yolov11x-seg-part2/yolov11x-seg-part2.onnx` | 是 | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |

## 输入格式

各配置中的 `Quant.inputs[].image_process_config` 定义了编译后模型在 NPU 上执行的颜色转换、均值与缩放。运行时按包内 `.meta` 描述送入原始的平面 uint8 图像，不能重复这些步骤。
