# YOLO11 · `yolov11x-pose-part1-c1200`

Pose estimation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11x-pose` · part 1 of 2 (`part1`)

Parts in execution order: **`yolov11x-pose-part1-c1200`** → [`yolov11x-pose-part2-c1200`](../../../benchmarks/c1200/yolov11x-pose-part2-c1200/pose.md)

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
| Latency (median) | **47.251 ms** (rounds: 47.251, 47.242, 47.269 ms, 20 inferences per round) |
| Equivalent rate | **21.16 FPS** |
| Probe latency | 47.322 ms |
| NPU memory | 293.7 MiB (weights 27.9 MiB, internal 258.2 MiB, I/O 7.6 MiB) |
| Stability | 106 inferences in 5.05 s, 0 failures |
| `yolov11x-pose` (each package once) | **72.815 ms / 13.73 FPS** |
| Model UID | `0x208aad93` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.561 on COCO val2017 (first 200 images) |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/c1200/yolov11x-pose-part1-c1200/`, compiled from [`conversion/configs/c1200/yolov11x-pose-part1-c1200/pose.yaml`](../../../conversion/configs/c1200/yolov11x-pose-part1-c1200/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 29,264,640 | `14d7a7da1ea6c21ec6b09c98a1b1aa8c26251393f2bb53940a143c5ebcca92f3` |
| `yolov11x-pose-part1.ModelGraph.bin` | 1,416 | `e4a5cc514831f295c95bb521b4216d6015c67d328bb08ebe55fcdc345d7c4185` |
| `yolov11x-pose-part1.ModelGraph.bin.txt` | 25,370 | `47bfa7cf9b8a52bbaeb00ff821b536a6a4f3798e6ada6e920ed541538006dcfc` |
| `yolov11x-pose-part1.meta` | 2,673 | `a1971121bfc9586ae99d6a6a7c515906a29de6e8ddd9e3b11ff71cea79ffaf37` |
| `yolov11x-pose-part1.sdag.bin` | 135,680 | `d8d2220e5a3731282252c6e646275ed77ac1d5a467ae442e4d80b72f791fe9b2` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11x-pose
sh tools/benchmark.sh yolov11x-pose --chip c1200
```
