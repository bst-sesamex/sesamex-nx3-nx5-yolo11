English | [简体中文](./README_cn.md)

# YOLO11 model conversion

The packages under `model/` are compiled from the configs in `configs/` with the BSTNNX 8.3.1 toolchain (`bstnnx_run`, compiler version `8.3.1-de1720ad`). Training code is not part of this repository.

The n detection configuration uses the bundled `*-bst-relu6.onnx`. Direct compilation does not require a `.pt` file. When exporting an upstream checkpoint, reproduce the ReLU6 substitution and detection head output layout, then compare outputs with the bundled ONNX.

## Upstream pretrained weights

- Ultralytics official Release v8.3.0 (`yolo11{n,s,m,l,x}.pt`, `yolo11{n,s,m,l,x}-seg.pt`, `yolo11{n,s,m,l,x}-pose.pt`, `yolo11{n,s,m,l,x}-cls.pt`): https://github.com/ultralytics/assets/releases/tag/v8.3.0

## Steps

1. **Float model.** The float ONNX used for every released package is included under `assets/` and referenced by `model_path` in its config. The scripts below export it again from the upstream checkpoint if needed.
2. **Calibration data.** Calibration data is not included. Place the calibration data in the directory specified by `input_data_set_path` (column *Calibration input* below): images for `image_folder_data_reader`, `.npy` files for `npy_folder_data_reader`. Configs marked *random* use `random_data_reader` and need no data. For split models, the calibration data of a later part is the quantized output of the previous part on the same inputs.
3. **Compile**　Run the following commands from the repository root on a host with BSTNNX 8.3.1.

```bash
cd conversion
bstnnx_run --config configs/a1000/yolov11l-cls-a1000/classify.yaml
bstnnx_run --config configs/c1200/yolov11l-cls-c1200/classify.yaml
```

4. **Verify the output**　Test the new package in a separate directory. Keep the distributed files and checksums intact. When publishing a new version, update the packages, configs, checksum records and test reports together.

Paths in the scripts and configs are relative to `conversion/`; the export scripts expect the upstream code, checkpoints and intermediate files under `./work/`. Adjust them to your environment.

## Scripts

- [`calibration_list_coco.txt`](./calibration_list_coco.txt)
- [`calibration_list_imagenet.txt`](./calibration_list_imagenet.txt)
- [`export_onnx_yolo.py`](./export_onnx_yolo.py): Export an Ultralytics YOLO checkpoint (detect / segment / pose / classify) to ONNX.
- [`make_part2_calib.py`](./make_part2_calib.py): Make the part2 calibration set of a two-stage split model (fake-quantized part1 features).
- [`prep_calib_images.py`](./prep_calib_images.py): Build a calibration image folder that bstnnx_run reads without resizing.
- [`split_yolo_onnx.py`](./split_yolo_onnx.py): Split an Ultralytics YOLO ONNX (v10/v11/v12 det/seg/pose) into part1 & part2.

## Configs

| Platform | Package | Config | Float model (`model_path`) | Shipped | Calibration input |
|-|-|-|-|-|-|
| NX-3000-D008-M | `yolov11l-cls-a1000` | [configs/a1000/yolov11l-cls-a1000/classify.yaml](configs/a1000/yolov11l-cls-a1000/classify.yaml) | `./assets/yolov11l-cls/yolov11l-cls.onnx` | yes | images `./calibration_images/yolov11l-cls` |
| NX-5000-D016-M | `yolov11l-cls-c1200` | [configs/c1200/yolov11l-cls-c1200/classify.yaml](configs/c1200/yolov11l-cls-c1200/classify.yaml) | `./assets/yolov11l-cls/yolov11l-cls.onnx` | yes | images `./calibration_images/yolov11l-cls` |
| NX-3000-D008-M | `yolov11l-det-part1-a1000` | [configs/a1000/yolov11l-det-part1-a1000/detect.yaml](configs/a1000/yolov11l-det-part1-a1000/detect.yaml) | `./assets/yolov11l-det-part1/yolov11l-det-part1.onnx` | yes | images `./calibration_images/yolov11l-det-part1` |
| NX-3000-D008-M | `yolov11l-det-part2-a1000` | [configs/a1000/yolov11l-det-part2-a1000/detect.yaml](configs/a1000/yolov11l-det-part2-a1000/detect.yaml) | `./assets/yolov11l-det-part2/yolov11l-det-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11l-det-part1-c1200` | [configs/c1200/yolov11l-det-part1-c1200/detect.yaml](configs/c1200/yolov11l-det-part1-c1200/detect.yaml) | `./assets/yolov11l-det-part1/yolov11l-det-part1.onnx` | yes | images `./calibration_images/yolov11l-det-part1` |
| NX-5000-D016-M | `yolov11l-det-part2-c1200` | [configs/c1200/yolov11l-det-part2-c1200/detect.yaml](configs/c1200/yolov11l-det-part2-c1200/detect.yaml) | `./assets/yolov11l-det-part2/yolov11l-det-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-3000-D008-M | `yolov11l-pose-part1-a1000` | [configs/a1000/yolov11l-pose-part1-a1000/pose.yaml](configs/a1000/yolov11l-pose-part1-a1000/pose.yaml) | `./assets/yolov11l-pose-part1/yolov11l-pose-part1.onnx` | yes | images `./calibration_images/yolov11l-pose-part1` |
| NX-3000-D008-M | `yolov11l-pose-part2-a1000` | [configs/a1000/yolov11l-pose-part2-a1000/pose.yaml](configs/a1000/yolov11l-pose-part2-a1000/pose.yaml) | `./assets/yolov11l-pose-part2/yolov11l-pose-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11l-pose-part1-c1200` | [configs/c1200/yolov11l-pose-part1-c1200/pose.yaml](configs/c1200/yolov11l-pose-part1-c1200/pose.yaml) | `./assets/yolov11l-pose-part1/yolov11l-pose-part1.onnx` | yes | images `./calibration_images/yolov11l-pose-part1` |
| NX-5000-D016-M | `yolov11l-pose-part2-c1200` | [configs/c1200/yolov11l-pose-part2-c1200/pose.yaml](configs/c1200/yolov11l-pose-part2-c1200/pose.yaml) | `./assets/yolov11l-pose-part2/yolov11l-pose-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-3000-D008-M | `yolov11l-seg-part1-a1000` | [configs/a1000/yolov11l-seg-part1-a1000/segment.yaml](configs/a1000/yolov11l-seg-part1-a1000/segment.yaml) | `./assets/yolov11l-seg-part1/yolov11l-seg-part1.onnx` | yes | images `./calibration_images/yolov11l-seg-part1` |
| NX-3000-D008-M | `yolov11l-seg-part2-a1000` | [configs/a1000/yolov11l-seg-part2-a1000/segment.yaml](configs/a1000/yolov11l-seg-part2-a1000/segment.yaml) | `./assets/yolov11l-seg-part2/yolov11l-seg-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11l-seg-part1-c1200` | [configs/c1200/yolov11l-seg-part1-c1200/segment.yaml](configs/c1200/yolov11l-seg-part1-c1200/segment.yaml) | `./assets/yolov11l-seg-part1/yolov11l-seg-part1.onnx` | yes | images `./calibration_images/yolov11l-seg-part1` |
| NX-5000-D016-M | `yolov11l-seg-part2-c1200` | [configs/c1200/yolov11l-seg-part2-c1200/segment.yaml](configs/c1200/yolov11l-seg-part2-c1200/segment.yaml) | `./assets/yolov11l-seg-part2/yolov11l-seg-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-3000-D008-M | `yolov11m-cls-a1000` | [configs/a1000/yolov11m-cls-a1000/classify.yaml](configs/a1000/yolov11m-cls-a1000/classify.yaml) | `./assets/yolov11m-cls/yolov11m-cls.onnx` | yes | images `./calibration_images/yolov11m-cls` |
| NX-5000-D016-M | `yolov11m-cls-c1200` | [configs/c1200/yolov11m-cls-c1200/classify.yaml](configs/c1200/yolov11m-cls-c1200/classify.yaml) | `./assets/yolov11m-cls/yolov11m-cls.onnx` | yes | images `./calibration_images/yolov11m-cls` |
| NX-3000-D008-M | `yolov11m-det-a1000` | [configs/a1000/yolov11m-det-a1000/detect.yaml](configs/a1000/yolov11m-det-a1000/detect.yaml) | `./assets/yolov11m-det/yolov11m-det.onnx` | yes | images `./calibration_images/yolov11m-det` |
| NX-5000-D016-M | `yolov11m-det-c1200` | [configs/c1200/yolov11m-det-c1200/detect.yaml](configs/c1200/yolov11m-det-c1200/detect.yaml) | `./assets/yolov11m-det/yolov11m-det.onnx` | yes | images `./calibration_images/yolov11m-det` |
| NX-3000-D008-M | `yolov11m-pose-a1000` | [configs/a1000/yolov11m-pose-a1000/pose.yaml](configs/a1000/yolov11m-pose-a1000/pose.yaml) | `./assets/yolov11m-pose/yolov11m-pose.onnx` | yes | images `./calibration_images/yolov11m-pose` |
| NX-5000-D016-M | `yolov11m-pose-c1200` | [configs/c1200/yolov11m-pose-c1200/pose.yaml](configs/c1200/yolov11m-pose-c1200/pose.yaml) | `./assets/yolov11m-pose/yolov11m-pose.onnx` | yes | images `./calibration_images/yolov11m-pose` |
| NX-3000-D008-M | `yolov11m-seg-a1000` | [configs/a1000/yolov11m-seg-a1000/segment.yaml](configs/a1000/yolov11m-seg-a1000/segment.yaml) | `./assets/yolov11m-seg/yolov11m-seg.onnx` | yes | images `./calibration_images/yolov11m-seg` |
| NX-5000-D016-M | `yolov11m-seg-c1200` | [configs/c1200/yolov11m-seg-c1200/segment.yaml](configs/c1200/yolov11m-seg-c1200/segment.yaml) | `./assets/yolov11m-seg/yolov11m-seg.onnx` | yes | images `./calibration_images/yolov11m-seg` |
| NX-3000-D008-M | `yolov11n-cls-a1000` | [configs/a1000/yolov11n-cls-a1000/classify.yaml](configs/a1000/yolov11n-cls-a1000/classify.yaml) | `./assets/yolov11n-cls/yolov11n-cls.onnx` | yes | images `./calibration_images/yolov11n-cls` |
| NX-5000-D016-M | `yolov11n-cls-c1200` | [configs/c1200/yolov11n-cls-c1200/classify.yaml](configs/c1200/yolov11n-cls-c1200/classify.yaml) | `./assets/yolov11n-cls/yolov11n-cls.onnx` | yes | images `./calibration_images/yolov11n-cls` |
| NX-3000-D008-M | `yolov11n-det-a1000` | [configs/a1000/yolov11n-det-a1000/detect.yaml](configs/a1000/yolov11n-det-a1000/detect.yaml) | `./assets/yolov11n-det/yolo11n-bst-relu6.onnx` | yes | images `./calibration_images/yolov11n-det` |
| NX-5000-D016-M | `yolov11n-det-c1200` | [configs/c1200/yolov11n-det-c1200/detect.yaml](configs/c1200/yolov11n-det-c1200/detect.yaml) | `./assets/yolov11n-det/yolo11n-bst-relu6.onnx` | yes | images `./calibration_images/yolov11n-det` |
| NX-3000-D008-M | `yolov11n-pose-a1000` | [configs/a1000/yolov11n-pose-a1000/pose.yaml](configs/a1000/yolov11n-pose-a1000/pose.yaml) | `./assets/yolov11n-pose/yolov11n-pose.onnx` | yes | images `./calibration_images/yolov11n-pose` |
| NX-5000-D016-M | `yolov11n-pose-c1200` | [configs/c1200/yolov11n-pose-c1200/pose.yaml](configs/c1200/yolov11n-pose-c1200/pose.yaml) | `./assets/yolov11n-pose/yolov11n-pose.onnx` | yes | images `./calibration_images/yolov11n-pose` |
| NX-3000-D008-M | `yolov11n-seg-a1000` | [configs/a1000/yolov11n-seg-a1000/segment.yaml](configs/a1000/yolov11n-seg-a1000/segment.yaml) | `./assets/yolov11n-seg/yolov11n-seg.onnx` | yes | images `./calibration_images/yolov11n-seg` |
| NX-5000-D016-M | `yolov11n-seg-c1200` | [configs/c1200/yolov11n-seg-c1200/segment.yaml](configs/c1200/yolov11n-seg-c1200/segment.yaml) | `./assets/yolov11n-seg/yolov11n-seg.onnx` | yes | images `./calibration_images/yolov11n-seg` |
| NX-3000-D008-M | `yolov11s-cls-a1000` | [configs/a1000/yolov11s-cls-a1000/classify.yaml](configs/a1000/yolov11s-cls-a1000/classify.yaml) | `./assets/yolov11s-cls/yolov11s-cls.onnx` | yes | images `./calibration_images/yolov11s-cls` |
| NX-5000-D016-M | `yolov11s-cls-c1200` | [configs/c1200/yolov11s-cls-c1200/classify.yaml](configs/c1200/yolov11s-cls-c1200/classify.yaml) | `./assets/yolov11s-cls/yolov11s-cls.onnx` | yes | images `./calibration_images/yolov11s-cls` |
| NX-3000-D008-M | `yolov11s-det-a1000` | [configs/a1000/yolov11s-det-a1000/detect.yaml](configs/a1000/yolov11s-det-a1000/detect.yaml) | `./assets/yolov11s-det/yolov11s-det.onnx` | yes | images `./calibration_images/yolov11s-det` |
| NX-5000-D016-M | `yolov11s-det-c1200` | [configs/c1200/yolov11s-det-c1200/detect.yaml](configs/c1200/yolov11s-det-c1200/detect.yaml) | `./assets/yolov11s-det/yolov11s-det.onnx` | yes | images `./calibration_images/yolov11s-det` |
| NX-3000-D008-M | `yolov11s-pose-a1000` | [configs/a1000/yolov11s-pose-a1000/pose.yaml](configs/a1000/yolov11s-pose-a1000/pose.yaml) | `./assets/yolov11s-pose/yolov11s-pose.onnx` | yes | images `./calibration_images/yolov11s-pose` |
| NX-5000-D016-M | `yolov11s-pose-c1200` | [configs/c1200/yolov11s-pose-c1200/pose.yaml](configs/c1200/yolov11s-pose-c1200/pose.yaml) | `./assets/yolov11s-pose/yolov11s-pose.onnx` | yes | images `./calibration_images/yolov11s-pose` |
| NX-3000-D008-M | `yolov11s-seg-a1000` | [configs/a1000/yolov11s-seg-a1000/segment.yaml](configs/a1000/yolov11s-seg-a1000/segment.yaml) | `./assets/yolov11s-seg/yolov11s-seg.onnx` | yes | images `./calibration_images/yolov11s-seg` |
| NX-5000-D016-M | `yolov11s-seg-c1200` | [configs/c1200/yolov11s-seg-c1200/segment.yaml](configs/c1200/yolov11s-seg-c1200/segment.yaml) | `./assets/yolov11s-seg/yolov11s-seg.onnx` | yes | images `./calibration_images/yolov11s-seg` |
| NX-3000-D008-M | `yolov11x-cls-a1000` | [configs/a1000/yolov11x-cls-a1000/classify.yaml](configs/a1000/yolov11x-cls-a1000/classify.yaml) | `./assets/yolov11x-cls/yolov11x-cls.onnx` | yes | images `./calibration_images/yolov11x-cls` |
| NX-5000-D016-M | `yolov11x-cls-c1200` | [configs/c1200/yolov11x-cls-c1200/classify.yaml](configs/c1200/yolov11x-cls-c1200/classify.yaml) | `./assets/yolov11x-cls/yolov11x-cls.onnx` | yes | images `./calibration_images/yolov11x-cls` |
| NX-3000-D008-M | `yolov11x-det-part1-a1000` | [configs/a1000/yolov11x-det-part1-a1000/detect.yaml](configs/a1000/yolov11x-det-part1-a1000/detect.yaml) | `./assets/yolov11x-det-part1/yolov11x-det-part1.onnx` | yes | images `./calibration_images/yolov11x-det-part1` |
| NX-3000-D008-M | `yolov11x-det-part2-a1000` | [configs/a1000/yolov11x-det-part2-a1000/detect.yaml](configs/a1000/yolov11x-det-part2-a1000/detect.yaml) | `./assets/yolov11x-det-part2/yolov11x-det-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11x-det-part1-c1200` | [configs/c1200/yolov11x-det-part1-c1200/detect.yaml](configs/c1200/yolov11x-det-part1-c1200/detect.yaml) | `./assets/yolov11x-det-part1/yolov11x-det-part1.onnx` | yes | images `./calibration_images/yolov11x-det-part1` |
| NX-5000-D016-M | `yolov11x-det-part2-c1200` | [configs/c1200/yolov11x-det-part2-c1200/detect.yaml](configs/c1200/yolov11x-det-part2-c1200/detect.yaml) | `./assets/yolov11x-det-part2/yolov11x-det-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-3000-D008-M | `yolov11x-pose-part1-a1000` | [configs/a1000/yolov11x-pose-part1-a1000/pose.yaml](configs/a1000/yolov11x-pose-part1-a1000/pose.yaml) | `./assets/yolov11x-pose-part1/yolov11x-pose-part1.onnx` | yes | images `./calibration_images/yolov11x-pose-part1` |
| NX-3000-D008-M | `yolov11x-pose-part2-a1000` | [configs/a1000/yolov11x-pose-part2-a1000/pose.yaml](configs/a1000/yolov11x-pose-part2-a1000/pose.yaml) | `./assets/yolov11x-pose-part2/yolov11x-pose-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11x-pose-part1-c1200` | [configs/c1200/yolov11x-pose-part1-c1200/pose.yaml](configs/c1200/yolov11x-pose-part1-c1200/pose.yaml) | `./assets/yolov11x-pose-part1/yolov11x-pose-part1.onnx` | yes | images `./calibration_images/yolov11x-pose-part1` |
| NX-5000-D016-M | `yolov11x-pose-part2-c1200` | [configs/c1200/yolov11x-pose-part2-c1200/pose.yaml](configs/c1200/yolov11x-pose-part2-c1200/pose.yaml) | `./assets/yolov11x-pose-part2/yolov11x-pose-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-3000-D008-M | `yolov11x-seg-part1-a1000` | [configs/a1000/yolov11x-seg-part1-a1000/segment.yaml](configs/a1000/yolov11x-seg-part1-a1000/segment.yaml) | `./assets/yolov11x-seg-part1/yolov11x-seg-part1.onnx` | yes | images `./calibration_images/yolov11x-seg-part1` |
| NX-3000-D008-M | `yolov11x-seg-part2-a1000` | [configs/a1000/yolov11x-seg-part2-a1000/segment.yaml](configs/a1000/yolov11x-seg-part2-a1000/segment.yaml) | `./assets/yolov11x-seg-part2/yolov11x-seg-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |
| NX-5000-D016-M | `yolov11x-seg-part1-c1200` | [configs/c1200/yolov11x-seg-part1-c1200/segment.yaml](configs/c1200/yolov11x-seg-part1-c1200/segment.yaml) | `./assets/yolov11x-seg-part1/yolov11x-seg-part1.onnx` | yes | images `./calibration_images/yolov11x-seg-part1` |
| NX-5000-D016-M | `yolov11x-seg-part2-c1200` | [configs/c1200/yolov11x-seg-part2-c1200/segment.yaml](configs/c1200/yolov11x-seg-part2-c1200/segment.yaml) | `./assets/yolov11x-seg-part2/yolov11x-seg-part2.onnx` | yes | .npy `./calib_in/p5`<br>.npy `./calib_in/p4`<br>.npy `./calib_in/p3` |

## Input format

`Quant.inputs[].image_process_config` in each config defines the color conversion, mean and scale that the compiled model applies on the NPU. The runtimes feed the raw planar uint8 image described by the package `.meta`; they must not repeat these steps.
