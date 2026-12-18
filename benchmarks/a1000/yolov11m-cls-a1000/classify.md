# YOLO11 · `yolov11m-cls-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11m-cls`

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
| Latency (median) | **6.395 ms** (rounds: 6.396, 6.382, 6.395 ms, 50 inferences per round) |
| Equivalent rate | **156.37 FPS** |
| Probe latency | 6.380 ms |
| NPU memory | 23.0 MiB (weights 11.3 MiB, internal 11.5 MiB, I/O 0.2 MiB) |
| Stability | 777 inferences in 5.01 s, 0 failures |
| Model UID | `0xb692de5b` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 71.0 / 89.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 70.0 / 91.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/yolov11m-cls-a1000/`, compiled from [`conversion/configs/a1000/yolov11m-cls-a1000/classify.yaml`](../../../conversion/configs/a1000/yolov11m-cls-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 11,879,488 | `0da2018eb4c11425c97ff91ff71ed03916fe60f1c6ae646de4de3972155768a7` |
| `yolov11m-cls.ModelGraph.bin` | 852 | `9da511356e0ff7684c67f2b948b75b384c46fd452c49ca11b03197bf0af5deaf` |
| `yolov11m-cls.ModelGraph.bin.txt` | 14,986 | `7008e5cd38f04002d6aed899d014403d5bcef25d82fe1c01559f2d74fe3b8ff5` |
| `yolov11m-cls.meta` | 1,553 | `e9baec3f3f9316666accfcf5ee5e64f8a871490f9bc8f845a503cea939da6ca7` |
| `yolov11m-cls.sdag.bin` | 74,752 | `9128235b03d4ab0d3c3f43e26c75e26acd3d51d8dcd53ea9ea4ca7d7d7f813a4` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11m-cls
sh tools/benchmark.sh yolov11m-cls --chip a1000
```
