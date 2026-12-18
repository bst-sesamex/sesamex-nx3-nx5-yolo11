# YOLO11 · `yolov11x-det-part1-a1000`

Object detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11x-det` · part 1 of 2 (`part1`)

Parts in execution order: **`yolov11x-det-part1-a1000`** → [`yolov11x-det-part2-a1000`](../../../benchmarks/a1000/yolov11x-det-part2-a1000/detect.md)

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
| Latency (median) | **77.209 ms** (rounds: 77.207, 77.209, 77.332 ms, 20 inferences per round) |
| Equivalent rate | **12.95 FPS** |
| Probe latency | 77.237 ms |
| NPU memory | 256.0 MiB (weights 27.9 MiB, internal 220.5 MiB, I/O 7.6 MiB) |
| Stability | 65 inferences in 5.06 s, 0 failures |
| `yolov11x-det` (each package once) | **116.078 ms / 8.61 FPS** |
| Model UID | `0xeec969f1` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.537 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.583 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/a1000/yolov11x-det-part1-a1000/`, compiled from [`conversion/configs/a1000/yolov11x-det-part1-a1000/detect.yaml`](../../../conversion/configs/a1000/yolov11x-det-part1-a1000/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 29,264,640 | `1a02bd26401c429754ef7e8dd28a97f7c42951d645cc459ad87dbfaf84c2dbc7` |
| `yolov11x-det-part1.ModelGraph.bin` | 1,432 | `5359b0e9681c04dbc32703a8847b423afdf86455400bdabd28cdf18cecb3846e` |
| `yolov11x-det-part1.ModelGraph.bin.txt` | 25,660 | `3209628755170d7d457f956e9e381d16b0b5d10236f3fa141c5a4fa1ecb171ca` |
| `yolov11x-det-part1.meta` | 2,676 | `a64cdcba34c554a48182f321122c1f035330bfe610206af009b1e7039d2c24b2` |
| `yolov11x-det-part1.sdag.bin` | 407,040 | `9447dc5b51af4828b46e7e5535b2f88430c8d29a6c390a221714414d6a00a6ad` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11x-det
sh tools/benchmark.sh yolov11x-det --chip a1000
```
