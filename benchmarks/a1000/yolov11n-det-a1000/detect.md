# YOLO11 · `yolov11n-det-a1000`

Object detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11n-det`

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
| Latency (median) | **5.908 ms** (rounds: 5.907, 5.909, 5.908 ms, 50 inferences per round) |
| Equivalent rate | **169.26 FPS** |
| Probe latency | 5.925 ms |
| NPU memory | 11.9 MiB (weights 2.7 MiB, internal 6.8 MiB, I/O 2.3 MiB) |
| Stability | 801 inferences in 5.01 s, 0 failures |
| Model UID | `0xba17430c` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.391 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.397 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/a1000/yolov11n-det-a1000/`, compiled from [`conversion/configs/a1000/yolov11n-det-a1000/detect.yaml`](../../../conversion/configs/a1000/yolov11n-det-a1000/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 2,861,568 | `d8f10006a03af24d022e22d2bc1541fdc4c6cf20b2587f9441fe763efe42b7d1` |
| `yolov11n-det.ModelGraph.bin` | 140 | `98828b64e26f1677879e63be754de8134fa120864f0c28193cb62204e82f140c` |
| `yolov11n-det.ModelGraph.bin.txt` | 2,201 | `55eb6dbd992e66e2c09f8d9d815f65d0ec2ada5c977c51c46091b05db8901687` |
| `yolov11n-det.meta` | 8,856 | `c74014b9c998ff44547da09bf619c3a5a1c2c48d69e4d2a189ae45cb6dca7863` |
| `yolov11n-det.sdag.bin` | 23,808 | `26f14cc500599eb0bb2962cb17694f419021112ae5ba9d6939686635d67abde8` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11n-det
sh tools/benchmark.sh yolov11n-det --chip a1000
```
