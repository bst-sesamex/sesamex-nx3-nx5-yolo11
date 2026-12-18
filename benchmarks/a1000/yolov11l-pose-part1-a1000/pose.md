# YOLO11 · `yolov11l-pose-part1-a1000`

Pose estimation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-pose` · part 1 of 2 (`part1`)

Parts in execution order: **`yolov11l-pose-part1-a1000`** → [`yolov11l-pose-part2-a1000`](../../../benchmarks/a1000/yolov11l-pose-part2-a1000/pose.md)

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
| Latency (median) | **56.028 ms** (rounds: 56.028, 56.027, 56.028 ms, 20 inferences per round) |
| Equivalent rate | **17.85 FPS** |
| Probe latency | 56.060 ms |
| NPU memory | 165.0 MiB (weights 12.5 MiB, internal 147.0 MiB, I/O 5.5 MiB) |
| Stability | 89 inferences in 5.04 s, 0 failures |
| `yolov11l-pose` (each package once) | **83.883 ms / 11.92 FPS** |
| Model UID | `0x006375b4` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.549 on COCO val2017 (first 200 images) |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/a1000/yolov11l-pose-part1-a1000/`, compiled from [`conversion/configs/a1000/yolov11l-pose-part1-a1000/pose.yaml`](../../../conversion/configs/a1000/yolov11l-pose-part1-a1000/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 13,155,712 | `b6ebef83b4f96a101bc813770c6d6ed6597e0f113aa122bae8fd5079e8658ca9` |
| `yolov11l-pose-part1.ModelGraph.bin` | 1,432 | `5359b0e9681c04dbc32703a8847b423afdf86455400bdabd28cdf18cecb3846e` |
| `yolov11l-pose-part1.ModelGraph.bin.txt` | 25,660 | `3209628755170d7d457f956e9e381d16b0b5d10236f3fa141c5a4fa1ecb171ca` |
| `yolov11l-pose-part1.meta` | 2,675 | `1334fa8f45728d32593b88123e88ab4453ddbeef380b8a9c295d199e8e402323` |
| `yolov11l-pose-part1.sdag.bin` | 401,920 | `502ba02cd86be409eecc56f68b7de163cc57c9ec8b8ede4c0edd6190d59aa5b0` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11l-pose
sh tools/benchmark.sh yolov11l-pose --chip a1000
```
