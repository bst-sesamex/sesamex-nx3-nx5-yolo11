# YOLO11 · `yolov11x-pose-part2-a1000`

Pose estimation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11x-pose` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11x-pose-part1-a1000`](../../../benchmarks/a1000/yolov11x-pose-part1-a1000/pose.md) → **`yolov11x-pose-part2-a1000`**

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
| Latency (median) | **40.584 ms** (rounds: 40.568, 40.584, 40.589 ms, 20 inferences per round) |
| Equivalent rate | **24.64 FPS** |
| Probe latency | 40.575 ms |
| NPU memory | 188.8 MiB (weights 29.2 MiB, internal 151.7 MiB, I/O 7.9 MiB) |
| Stability | 117 inferences in 5.00 s, 0 failures |
| `yolov11x-pose` (each package once) | **117.792 ms / 8.49 FPS** |
| Model UID | `0x53116f1d` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.559 on COCO val2017 (first 200 images) |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x768x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x768x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x768x80x80 | INT8 | DEFAULT | DWH |
| outputs | 6 tensors | | | |

## Package

Directory `model/a1000/yolov11x-pose-part2-a1000/`, compiled from [`conversion/configs/a1000/yolov11x-pose-part2-a1000/pose.yaml`](../../../conversion/configs/a1000/yolov11x-pose-part2-a1000/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 30,578,176 | `79402796447f3e1ccf6ecbac734861e46e91b959bac2c110eb994aeaffae658c` |
| `yolov11x-pose-part2.ModelGraph.bin` | 1,500 | `ba97f770ddcba76884c092113545fd73f578e93fcd9247c353d04e5f4186bfdd` |
| `yolov11x-pose-part2.ModelGraph.bin.txt` | 26,791 | `7649909baf7cc96d343f2f6acc8c918279dbf905e87d151af1ab3153eb4dddee` |
| `yolov11x-pose-part2.meta` | 7,920 | `ba9bcd0bdfed386280e298ecc4a8ec29d84bc51f3025935377bb9f9de1327d77` |
| `yolov11x-pose-part2.sdag.bin` | 216,064 | `3472432822123a2b75e31216d2e404a06eb608beaf14f351b0a5ee9f1b5bc5d7` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11x-pose
sh tools/benchmark.sh yolov11x-pose --chip a1000
```
