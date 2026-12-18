# YOLO11 · `yolov11l-det-part1-a1000`

Object detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-det` · part 1 of 2 (`part1`)

Parts in execution order: **`yolov11l-det-part1-a1000`** → [`yolov11l-det-part2-a1000`](../../../benchmarks/a1000/yolov11l-det-part2-a1000/detect.md)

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
| Latency (median) | **56.031 ms** (rounds: 56.030, 56.034, 56.031 ms, 20 inferences per round) |
| Equivalent rate | **17.85 FPS** |
| Probe latency | 56.021 ms |
| NPU memory | 165.0 MiB (weights 12.5 MiB, internal 147.0 MiB, I/O 5.5 MiB) |
| Stability | 89 inferences in 5.04 s, 0 failures |
| `yolov11l-det` (each package once) | **82.736 ms / 12.09 FPS** |
| Model UID | `0xdf8bede9` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.529 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.570 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/a1000/yolov11l-det-part1-a1000/`, compiled from [`conversion/configs/a1000/yolov11l-det-part1-a1000/detect.yaml`](../../../conversion/configs/a1000/yolov11l-det-part1-a1000/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 13,155,712 | `c8595daed06070944c78c951955ab515c39b7e087b0c233791e04228fe565d37` |
| `yolov11l-det-part1.ModelGraph.bin` | 1,432 | `5359b0e9681c04dbc32703a8847b423afdf86455400bdabd28cdf18cecb3846e` |
| `yolov11l-det-part1.ModelGraph.bin.txt` | 25,660 | `3209628755170d7d457f956e9e381d16b0b5d10236f3fa141c5a4fa1ecb171ca` |
| `yolov11l-det-part1.meta` | 2,676 | `8291e57b49a5a08501736191f9f3d89e3d4968848cac980643b74bb421fd653f` |
| `yolov11l-det-part1.sdag.bin` | 401,920 | `777546593d768a4a4827455928c9a9576e7c6d54b79344d777a99a2bf2044f8e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11l-det
sh tools/benchmark.sh yolov11l-det --chip a1000
```
