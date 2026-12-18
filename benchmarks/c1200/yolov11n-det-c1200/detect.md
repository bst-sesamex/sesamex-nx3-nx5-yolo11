# YOLO11 · `yolov11n-det-c1200`

Object detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11n-det`

## Test environment

| Item | Value |
|---|---|
| Board | Aura · NX-5 (C1200) |
| System | BST OS `V2.1.1_20261210-224245_391612`, kernel `6.1.64-rt17` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.2.3`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **3.245 ms** (rounds: 3.225, 3.245, 3.247 ms, 50 inferences per round) |
| Equivalent rate | **308.20 FPS** |
| Probe latency | 3.252 ms |
| NPU memory | 12.7 MiB (weights 2.7 MiB, internal 7.3 MiB, I/O 2.7 MiB) |
| Stability | 1450 inferences in 5.00 s, 0 failures |
| Model UID | `0x05a1ad41` |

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

Directory `model/c1200/yolov11n-det-c1200/`, compiled from [`conversion/configs/c1200/yolov11n-det-c1200/detect.yaml`](../../../conversion/configs/c1200/yolov11n-det-c1200/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 2,861,568 | `d8c0f65a4584e7502523025a8eb29347edfc9df1f3a4cf772de31aba630468f5` |
| `yolov11n-det.ModelGraph.bin` | 140 | `98828b64e26f1677879e63be754de8134fa120864f0c28193cb62204e82f140c` |
| `yolov11n-det.ModelGraph.bin.txt` | 2,201 | `55eb6dbd992e66e2c09f8d9d815f65d0ec2ada5c977c51c46091b05db8901687` |
| `yolov11n-det.meta` | 8,852 | `f2da0379e577fd9956fa6123fcc07a09ba3413ee3c68cd9ec97365b9d6024117` |
| `yolov11n-det.sdag.bin` | 23,296 | `963e1ce1355efb2ac4a5aee41f21cca60fbaa3a25285a7eb404f6c815a884d2f` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11n-det
sh tools/benchmark.sh yolov11n-det --chip c1200
```
