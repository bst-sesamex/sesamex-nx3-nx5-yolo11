# YOLO11 · `yolov11l-pose-part2-c1200`

Pose estimation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-pose` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11l-pose-part1-c1200`](../../../benchmarks/c1200/yolov11l-pose-part1-c1200/pose.md) → **`yolov11l-pose-part2-c1200`**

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
| Latency (median) | **17.006 ms** (rounds: 17.021, 16.988, 17.006 ms, 20 inferences per round) |
| Equivalent rate | **58.80 FPS** |
| Probe latency | 16.958 ms |
| NPU memory | 119.8 MiB (weights 13.1 MiB, internal 100.8 MiB, I/O 5.9 MiB) |
| Stability | 283 inferences in 5.02 s, 0 failures |
| `yolov11l-pose` (each package once) | **46.294 ms / 21.60 FPS** |
| Model UID | `0x58ef4d71` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.545 on COCO val2017 (first 200 images) |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x512x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x512x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x512x80x80 | INT8 | DEFAULT | DWH |
| outputs | 6 tensors | | | |

## Package

Directory `model/c1200/yolov11l-pose-part2-c1200/`, compiled from [`conversion/configs/c1200/yolov11l-pose-part2-c1200/pose.yaml`](../../../conversion/configs/c1200/yolov11l-pose-part2-c1200/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 13,754,624 | `cd0845f39995776fef9e6da02c18afd9b075874fc0b82c244d1d483892733769` |
| `yolov11l-pose-part2.ModelGraph.bin` | 1,500 | `ba97f770ddcba76884c092113545fd73f578e93fcd9247c353d04e5f4186bfdd` |
| `yolov11l-pose-part2.ModelGraph.bin.txt` | 26,791 | `7649909baf7cc96d343f2f6acc8c918279dbf905e87d151af1ab3153eb4dddee` |
| `yolov11l-pose-part2.meta` | 7,903 | `5bb00d9ebc8d44a0896e46be893ebe90f015bbe74146cd2bf62856abb4a926a0` |
| `yolov11l-pose-part2.sdag.bin` | 132,864 | `a4846377aa843c702dee634ea2b2aae13de2b96429e213249ea6dfb6bf96449b` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11l-pose
sh tools/benchmark.sh yolov11l-pose --chip c1200
```
