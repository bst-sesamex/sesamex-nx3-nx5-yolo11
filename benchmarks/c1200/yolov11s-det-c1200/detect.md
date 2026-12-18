# YOLO11 · `yolov11s-det-c1200`

Object detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11s-det`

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
| Latency (median) | **14.916 ms** (rounds: 14.919, 14.916, 14.911 ms, 20 inferences per round) |
| Equivalent rate | **67.04 FPS** |
| Probe latency | 15.024 ms |
| NPU memory | 82.6 MiB (weights 9.4 MiB, internal 70.4 MiB, I/O 2.7 MiB) |
| Stability | 331 inferences in 5.01 s, 0 failures |
| Model UID | `0xd1c2dfd0` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.464 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.503 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/c1200/yolov11s-det-c1200/`, compiled from [`conversion/configs/c1200/yolov11s-det-c1200/detect.yaml`](../../../conversion/configs/c1200/yolov11s-det-c1200/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 9,883,072 | `e2f215af92ce6f7028230d62f720b471567827b3beaa93b4b024c6ce33a45818` |
| `yolov11s-det.ModelGraph.bin` | 1,368 | `e157328b222efec1eac85bb2a08f19cb04cb78eefc60ca416da2bcc6ca1054ee` |
| `yolov11s-det.ModelGraph.bin.txt` | 24,370 | `bb14b0395c5c710b678b94ea0c6eab43864c1925149ae2c9a7f3a804eb21ebb4` |
| `yolov11s-det.meta` | 8,643 | `bbac3e5caf890481292ede3908d44a793244b8f3032a673ecd4d06ff49f4b53a` |
| `yolov11s-det.sdag.bin` | 115,968 | `8a011200c3fbf81946042e4dc7fa328d160272cc8d0d2be8c30730f3032294e3` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11s-det
sh tools/benchmark.sh yolov11s-det --chip c1200
```
