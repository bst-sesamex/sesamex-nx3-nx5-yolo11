# YOLO11 · `yolov11l-pose-part2-a1000`

Pose estimation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-pose` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11l-pose-part1-a1000`](../../../benchmarks/a1000/yolov11l-pose-part1-a1000/pose.md) → **`yolov11l-pose-part2-a1000`**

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
| Latency (median) | **27.855 ms** (rounds: 27.840, 27.855, 27.951 ms, 20 inferences per round) |
| Equivalent rate | **35.90 FPS** |
| Probe latency | 27.849 ms |
| NPU memory | 119.7 MiB (weights 13.1 MiB, internal 100.6 MiB, I/O 5.9 MiB) |
| Stability | 171 inferences in 5.01 s, 0 failures |
| `yolov11l-pose` (each package once) | **83.883 ms / 11.92 FPS** |
| Model UID | `0xbe79c1ac` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.549 on COCO val2017 (first 200 images) |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x512x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x512x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x512x80x80 | INT8 | DEFAULT | DWH |
| outputs | 6 tensors | | | |

## Package

Directory `model/a1000/yolov11l-pose-part2-a1000/`, compiled from [`conversion/configs/a1000/yolov11l-pose-part2-a1000/pose.yaml`](../../../conversion/configs/a1000/yolov11l-pose-part2-a1000/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 13,754,624 | `10948224318294bdc1c585e6be2bf0fe2f1d0f2cb18e732cd9d9c229d1e1c30f` |
| `yolov11l-pose-part2.ModelGraph.bin` | 1,500 | `ba97f770ddcba76884c092113545fd73f578e93fcd9247c353d04e5f4186bfdd` |
| `yolov11l-pose-part2.ModelGraph.bin.txt` | 26,791 | `7649909baf7cc96d343f2f6acc8c918279dbf905e87d151af1ab3153eb4dddee` |
| `yolov11l-pose-part2.meta` | 7,906 | `d3cf6b8681723f9331224968390a2a10069eb0a19147fa67e5492b0d414dbe4f` |
| `yolov11l-pose-part2.sdag.bin` | 215,296 | `e6b3a380536df93598bdac9df2fe75436aa3730d25db73d827a183d42ac51995` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11l-pose
sh tools/benchmark.sh yolov11l-pose --chip a1000
```
