# YOLO11 · `yolov11s-cls-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11s-cls`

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
| Latency (median) | **4.130 ms** (rounds: 4.130, 4.124, 4.130 ms, 50 inferences per round) |
| Equivalent rate | **242.13 FPS** |
| Probe latency | 4.141 ms |
| NPU memory | 12.4 MiB (weights 6.6 MiB, internal 5.6 MiB, I/O 0.2 MiB) |
| Stability | 1198 inferences in 5.00 s, 0 failures |
| Model UID | `0xf2211d42` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 66.0 / 84.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 68.0 / 87.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/yolov11s-cls-a1000/`, compiled from [`conversion/configs/a1000/yolov11s-cls-a1000/classify.yaml`](../../../conversion/configs/a1000/yolov11s-cls-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 6,940,608 | `47acd64bdc1a2f1ee2725cbde2fd42e33be69513cff3670f331c403c00413f46` |
| `yolov11s-cls.ModelGraph.bin` | 692 | `65ce160843a106e65533690b3b39bd8c18ca5329e8df2fd44652e73b5f757d07` |
| `yolov11s-cls.ModelGraph.bin.txt` | 12,091 | `976115365a3f67b5abe2e90a429c91fdea3220bed08d528defad3b903074aa67` |
| `yolov11s-cls.meta` | 1,550 | `c6e59af468c91dfe4422e2ab081368d241cc92d18c7f9fc2dc1972114d2c57ec` |
| `yolov11s-cls.sdag.bin` | 60,928 | `1791eb315639eb97d3cc28cee082d65e81b17bda712fae9e8bf367309c53c521` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11s-cls
sh tools/benchmark.sh yolov11s-cls --chip a1000
```
