# YOLO11 · `yolov11m-pose-a1000`

Pose estimation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11m-pose`

## Test environment

| Item | Value |
|---|---|
| Board | Kalos · NX-3 (A1000) |
| System | BST OS `2.1.0_20261117-001338_371859`, kernel `5.10.59+2.0.0-rt52` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.1.5`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **44.611 ms** (rounds: 44.617, 44.611, 44.610 ms, 20 inferences per round) |
| Equivalent rate | **22.42 FPS** |
| Probe latency | 44.662 ms |
| NPU memory | 171.8 MiB (weights 20.5 MiB, internal 148.9 MiB, I/O 2.3 MiB) |
| Stability | 112 inferences in 5.04 s, 0 failures |
| Model UID | `0xc2f461cc` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.551 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | keypoint mAP50-95 0.635 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 6 tensors | | | |

## Package

Directory `model/a1000/yolov11m-pose-a1000/`, compiled from [`conversion/configs/a1000/yolov11m-pose-a1000/pose.yaml`](../../../conversion/configs/a1000/yolov11m-pose-a1000/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 21,532,608 | `2c606621d8501dd11c71cd1932564df263406ef6b7c89cb553ee5ccc24e7e4d8` |
| `yolov11m-pose.ModelGraph.bin` | 1,876 | `54e814f375a03d3a07213034ace381834cf4dbb4d3d4d120019cfdf20ddc1124` |
| `yolov11m-pose.ModelGraph.bin.txt` | 33,539 | `02726a89ba0fec36c02b16769038def716a8fdd008e4e75ca85f0adb43afdf36` |
| `yolov11m-pose.meta` | 9,641 | `bee8a4f82fac0c8aef3abf1335f8e58c451463c6b77433d1985dbd1eb5a68e9c` |
| `yolov11m-pose.sdag.bin` | 157,952 | `dc84fe1f433dedde47747898e3d051ff32ec7bf046e0568229b78e7d2b2e8cad` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11m-pose
sh tools/benchmark.sh yolov11m-pose --chip a1000
```
