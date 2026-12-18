# YOLO11 · `yolov11l-cls-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-cls`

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
| Latency (median) | **9.351 ms** (rounds: 9.351, 9.349, 9.353 ms, 50 inferences per round) |
| Equivalent rate | **106.94 FPS** |
| Probe latency | 9.365 ms |
| NPU memory | 29.2 MiB (weights 13.8 MiB, internal 15.2 MiB, I/O 0.2 MiB) |
| Stability | 532 inferences in 5.00 s, 0 failures |
| Model UID | `0xfcddd189` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 72.0 / 91.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 73.0 / 91.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/yolov11l-cls-a1000/`, compiled from [`conversion/configs/a1000/yolov11l-cls-a1000/classify.yaml`](../../../conversion/configs/a1000/yolov11l-cls-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 14,516,480 | `a759ff78ce7ceaeacea4c3d5e783ee4b6ab7b151e97fef67c6ab4966f8ad9559` |
| `yolov11l-cls.ModelGraph.bin` | 1,400 | `8a5908440aec68b08e701d163ca1115ee66531b7fe25628ada0c472c0094a8ab` |
| `yolov11l-cls.ModelGraph.bin.txt` | 25,035 | `2343cc1e5de512ec80ed83f7efaeaf69cacad5ee5b8a680c6d6f0dda106e07ca` |
| `yolov11l-cls.meta` | 1,553 | `8a045742e6a85a65f84bcc6df70e84bec160a0f3f559d962da22730d402cd778` |
| `yolov11l-cls.sdag.bin` | 124,672 | `1a75d6536f84dc1558d543bd09005c7e566dc37b62c33a6eb2e3e3e01e5ea69d` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11l-cls
sh tools/benchmark.sh yolov11l-cls --chip a1000
```
