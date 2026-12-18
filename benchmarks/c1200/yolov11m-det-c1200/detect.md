# YOLO11 · `yolov11m-det-c1200`

Object detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11m-det`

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
| Latency (median) | **24.562 ms** (rounds: 24.562, 24.572, 24.548 ms, 20 inferences per round) |
| Equivalent rate | **40.71 FPS** |
| Probe latency | 24.645 ms |
| NPU memory | 169.8 MiB (weights 19.8 MiB, internal 147.3 MiB, I/O 2.7 MiB) |
| Stability | 202 inferences in 5.01 s, 0 failures |
| Model UID | `0x2f519edb` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.510 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.536 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/c1200/yolov11m-det-c1200/`, compiled from [`conversion/configs/c1200/yolov11m-det-c1200/detect.yaml`](../../../conversion/configs/c1200/yolov11m-det-c1200/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 20,718,912 | `cf4bcee54be12095639bed2357f929ba72f6d66396b2e184d798bf62b0cc3c81` |
| `yolov11m-det.ModelGraph.bin` | 1,768 | `179c62c19eb120aaf0f50b192814159eda6ec890965c4d677b1ea496f58c53f2` |
| `yolov11m-det.ModelGraph.bin.txt` | 31,767 | `cda17677074c996efb941ff4fb6097bdb19b466adc1bf3abc41b3a37e5a0a9a3` |
| `yolov11m-det.meta` | 8,644 | `3ef35c242d435239d8f24f7d2d0a0de17129c20b3fa543812cfe10f557141d83` |
| `yolov11m-det.sdag.bin` | 149,760 | `8c6c5575d3b37953e361507166e9e65cf101c40687e797b8a1648fd83b581abd` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11m-det
sh tools/benchmark.sh yolov11m-det --chip c1200
```
