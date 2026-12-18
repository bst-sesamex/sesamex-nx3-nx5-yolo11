# YOLO11 · `yolov11n-cls-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11n-cls`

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
| Latency (median) | **1.996 ms** (rounds: 2.000, 1.996, 1.987 ms, 50 inferences per round) |
| Equivalent rate | **500.93 FPS** |
| Probe latency | 2.054 ms |
| NPU memory | 6.7 MiB (weights 2.8 MiB, internal 3.7 MiB, I/O 0.2 MiB) |
| Stability | 2474 inferences in 5.00 s, 0 failures |
| Model UID | `0xd1970202` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 64.0 / 85.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 67.0 / 85.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/yolov11n-cls-c1200/`, compiled from [`conversion/configs/c1200/yolov11n-cls-c1200/classify.yaml`](../../../conversion/configs/c1200/yolov11n-cls-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 2,959,552 | `206dbe84847897ec5befd56f7d77538e5925b50bf506a95c7f9d5a604f73e655` |
| `yolov11n-cls.ModelGraph.bin` | 676 | `9aea00e96c34a33e55087ea028f6638753032e1ed531b51d9e0af11db950838a` |
| `yolov11n-cls.ModelGraph.bin.txt` | 11,807 | `b9abec9dddb7fe803283380f5d2909f552ff275a762260565a5f0b1ce1d4f33c` |
| `yolov11n-cls.meta` | 1,547 | `761e8d3da0df9c76633a0131fa5f24b4ffdea30ac97f6cd81ec7018b863c2525` |
| `yolov11n-cls.sdag.bin` | 56,576 | `533173c0fa624aba8f153dba842d4ad9bcf1870caf471905f0868bb3ff36326e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11n-cls
sh tools/benchmark.sh yolov11n-cls --chip c1200
```
