# YOLO11 · `yolov11n-cls-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11n-cls`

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
| Latency (median) | **3.457 ms** (rounds: 3.454, 3.470, 3.457 ms, 50 inferences per round) |
| Equivalent rate | **289.23 FPS** |
| Probe latency | 3.466 ms |
| NPU memory | 6.0 MiB (weights 2.8 MiB, internal 3.0 MiB, I/O 0.2 MiB) |
| Stability | 1429 inferences in 5.00 s, 0 failures |
| Model UID | `0x05ae29b7` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 62.0 / 85.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 67.0 / 85.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/yolov11n-cls-a1000/`, compiled from [`conversion/configs/a1000/yolov11n-cls-a1000/classify.yaml`](../../../conversion/configs/a1000/yolov11n-cls-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 2,967,296 | `68c46901e3b474687f6ed43e8a830f015c4e44167d36c69dc9f9af5cc85d8757` |
| `yolov11n-cls.ModelGraph.bin` | 692 | `65ce160843a106e65533690b3b39bd8c18ca5329e8df2fd44652e73b5f757d07` |
| `yolov11n-cls.ModelGraph.bin.txt` | 12,091 | `976115365a3f67b5abe2e90a429c91fdea3220bed08d528defad3b903074aa67` |
| `yolov11n-cls.meta` | 1,548 | `1b55d2abfb99557de4b8dca9200d57db00044e56606d2b872cea56014927c3b7` |
| `yolov11n-cls.sdag.bin` | 58,624 | `d4cbc0ae18d1ff4413102c34bbc6b549806f25e2f61164c081d54455701b00c3` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11n-cls
sh tools/benchmark.sh yolov11n-cls --chip a1000
```
