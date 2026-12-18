# YOLO11 · `yolov11x-cls-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11x-cls`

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
| Latency (median) | **13.438 ms** (rounds: 13.438, 13.439, 13.434 ms, 50 inferences per round) |
| Equivalent rate | **74.42 FPS** |
| Probe latency | 13.446 ms |
| NPU memory | 51.4 MiB (weights 28.8 MiB, internal 22.4 MiB, I/O 0.2 MiB) |
| Stability | 371 inferences in 5.00 s, 0 failures |
| Model UID | `0x9e249314` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 72.0 / 93.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 72.0 / 94.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/yolov11x-cls-a1000/`, compiled from [`conversion/configs/a1000/yolov11x-cls-a1000/classify.yaml`](../../../conversion/configs/a1000/yolov11x-cls-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 30,160,000 | `152ec8f339399400ae3161e85ed740a8b3793f9753af98fbaba85fef5bc853ab` |
| `yolov11x-cls.ModelGraph.bin` | 1,400 | `8a5908440aec68b08e701d163ca1115ee66531b7fe25628ada0c472c0094a8ab` |
| `yolov11x-cls.ModelGraph.bin.txt` | 25,035 | `2343cc1e5de512ec80ed83f7efaeaf69cacad5ee5b8a680c6d6f0dda106e07ca` |
| `yolov11x-cls.meta` | 1,553 | `0c36f82cab85d179e793bc060b8d4cf3d6a97cc1114f75387dc11c724faf97f2` |
| `yolov11x-cls.sdag.bin` | 131,840 | `55f87b73653b4ab26dd767bb0c150f798f2692b05ed736349bc30d2d7e7ed173` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11x-cls
sh tools/benchmark.sh yolov11x-cls --chip a1000
```
