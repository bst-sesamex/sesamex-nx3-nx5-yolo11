# YOLO11 · `yolov11x-det-part2-c1200`

Object detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11x-det` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11x-det-part1-c1200`](../../../benchmarks/c1200/yolov11x-det-part1-c1200/detect.md) → **`yolov11x-det-part2-c1200`**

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
| Latency (median) | **24.685 ms** (rounds: 24.690, 24.685, 24.670 ms, 20 inferences per round) |
| Equivalent rate | **40.51 FPS** |
| Probe latency | 24.628 ms |
| NPU memory | 192.7 MiB (weights 27.4 MiB, internal 156.8 MiB, I/O 8.5 MiB) |
| Stability | 195 inferences in 5.02 s, 0 failures |
| `yolov11x-det` (each package once) | **71.910 ms / 13.91 FPS** |
| Model UID | `0xe957418a` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.529 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.583 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x768x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x768x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x768x80x80 | INT8 | DEFAULT | DWH |
| outputs | 3 tensors | | | |

## Package

Directory `model/c1200/yolov11x-det-part2-c1200/`, compiled from [`conversion/configs/c1200/yolov11x-det-part2-c1200/detect.yaml`](../../../conversion/configs/c1200/yolov11x-det-part2-c1200/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 28,721,536 | `9f6a9558dfeb865954c93d96b73c58d50711a16669edf5a3d8757046b74ff307` |
| `yolov11x-det-part2.ModelGraph.bin` | 1,392 | `b1d79c2e763d3b8cd4a04e897ed254201a50cb1746f1f40774c5a28119b7d1c2` |
| `yolov11x-det-part2.ModelGraph.bin.txt` | 25,018 | `6bbeb965ec710c8c3aa2eac6ae509d753ed7331f8f4ee02abab93c7310c4202e` |
| `yolov11x-det-part2.meta` | 3,816 | `35846b7f39d6dce019dde0466ecc08427e0252fbfc7ee7abb8773fbdb872c601` |
| `yolov11x-det-part2.sdag.bin` | 125,440 | `3a3f557f1053e64ad1889e2e344af21de1e9fb9b770ea8080158ba5f1a8b0184` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11x-det
sh tools/benchmark.sh yolov11x-det --chip c1200
```
