# YOLO11 · `yolov11x-pose-part2-c1200`

Pose estimation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11x-pose` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11x-pose-part1-c1200`](../../../benchmarks/c1200/yolov11x-pose-part1-c1200/pose.md) → **`yolov11x-pose-part2-c1200`**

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
| Latency (median) | **25.564 ms** (rounds: 25.566, 25.562, 25.564 ms, 20 inferences per round) |
| Equivalent rate | **39.12 FPS** |
| Probe latency | 25.614 ms |
| NPU memory | 198.0 MiB (weights 29.2 MiB, internal 160.9 MiB, I/O 7.9 MiB) |
| Stability | 188 inferences in 5.01 s, 0 failures |
| `yolov11x-pose` (each package once) | **72.815 ms / 13.73 FPS** |
| Model UID | `0xc976d267` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.561 on COCO val2017 (first 200 images) |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x768x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x768x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x768x80x80 | INT8 | DEFAULT | DWH |
| outputs | 6 tensors | | | |

## Package

Directory `model/c1200/yolov11x-pose-part2-c1200/`, compiled from [`conversion/configs/c1200/yolov11x-pose-part2-c1200/pose.yaml`](../../../conversion/configs/c1200/yolov11x-pose-part2-c1200/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 30,578,176 | `03cf7123fc34fdc7295ad504d54a747f9cb257b19e8f2befb0f0ffeed15bbde8` |
| `yolov11x-pose-part2.ModelGraph.bin` | 1,500 | `ba97f770ddcba76884c092113545fd73f578e93fcd9247c353d04e5f4186bfdd` |
| `yolov11x-pose-part2.ModelGraph.bin.txt` | 26,791 | `7649909baf7cc96d343f2f6acc8c918279dbf905e87d151af1ab3153eb4dddee` |
| `yolov11x-pose-part2.meta` | 7,917 | `7b78a3cdb7ac4ef8681938620ef81c2acb8548fc45b8f0e62e070e4405e72fce` |
| `yolov11x-pose-part2.sdag.bin` | 133,632 | `6faa691773f40c7e00665b5a9d7d60f39c4bbdbae20b4da3dddf6d4ebf9d4051` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11x-pose
sh tools/benchmark.sh yolov11x-pose --chip c1200
```
