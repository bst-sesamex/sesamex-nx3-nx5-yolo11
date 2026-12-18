# YOLO11 · `yolov11l-det-part2-a1000`

Object detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-det` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11l-det-part1-a1000`](../../../benchmarks/a1000/yolov11l-det-part1-a1000/detect.md) → **`yolov11l-det-part2-a1000`**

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
| Latency (median) | **26.705 ms** (rounds: 26.785, 26.705, 26.700 ms, 20 inferences per round) |
| Equivalent rate | **37.45 FPS** |
| Probe latency | 26.855 ms |
| NPU memory | 117.3 MiB (weights 12.3 MiB, internal 98.6 MiB, I/O 6.4 MiB) |
| Stability | 178 inferences in 5.01 s, 0 failures |
| `yolov11l-det` (each package once) | **82.736 ms / 12.09 FPS** |
| Model UID | `0x02baffef` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.529 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.570 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x512x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x512x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x512x80x80 | INT8 | DEFAULT | DWH |
| outputs | 3 tensors | | | |

## Package

Directory `model/a1000/yolov11l-det-part2-a1000/`, compiled from [`conversion/configs/a1000/yolov11l-det-part2-a1000/detect.yaml`](../../../conversion/configs/a1000/yolov11l-det-part2-a1000/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 12,940,928 | `ff9abe8a2d58e7a241cf3f7eedb09cc8946b089e23b09baea0d7a0639fd2178c` |
| `yolov11l-det-part2.ModelGraph.bin` | 1,392 | `b1d79c2e763d3b8cd4a04e897ed254201a50cb1746f1f40774c5a28119b7d1c2` |
| `yolov11l-det-part2.ModelGraph.bin.txt` | 25,018 | `6bbeb965ec710c8c3aa2eac6ae509d753ed7331f8f4ee02abab93c7310c4202e` |
| `yolov11l-det-part2.meta` | 3,816 | `d1f441fc6c63d163227e89944cdeae3c06649cb44db3e0a4144d929d7f5cd714` |
| `yolov11l-det-part2.sdag.bin` | 207,104 | `9b4a8fb03ead75b8b561ed1b5c863199c376ae3c9922a6e8b23df780d4162c82` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11l-det
sh tools/benchmark.sh yolov11l-det --chip a1000
```
