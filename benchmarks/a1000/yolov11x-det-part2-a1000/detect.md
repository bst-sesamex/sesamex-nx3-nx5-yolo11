# YOLO11 · `yolov11x-det-part2-a1000`

Object detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11x-det` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11x-det-part1-a1000`](../../../benchmarks/a1000/yolov11x-det-part1-a1000/detect.md) → **`yolov11x-det-part2-a1000`**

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
| Latency (median) | **38.869 ms** (rounds: 38.865, 38.869, 38.956 ms, 20 inferences per round) |
| Equivalent rate | **25.73 FPS** |
| Probe latency | 38.816 ms |
| NPU memory | 184.3 MiB (weights 27.4 MiB, internal 148.4 MiB, I/O 8.5 MiB) |
| Stability | 122 inferences in 5.01 s, 0 failures |
| `yolov11x-det` (each package once) | **116.078 ms / 8.61 FPS** |
| Model UID | `0x1e185bba` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.537 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.583 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x768x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x768x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x768x80x80 | INT8 | DEFAULT | DWH |
| outputs | 3 tensors | | | |

## Package

Directory `model/a1000/yolov11x-det-part2-a1000/`, compiled from [`conversion/configs/a1000/yolov11x-det-part2-a1000/detect.yaml`](../../../conversion/configs/a1000/yolov11x-det-part2-a1000/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 28,721,536 | `fd3f558d39b6e8037c828dd0f1b8b082c57e6e4c30f1d1888acbd9112495a559` |
| `yolov11x-det-part2.ModelGraph.bin` | 1,392 | `b1d79c2e763d3b8cd4a04e897ed254201a50cb1746f1f40774c5a28119b7d1c2` |
| `yolov11x-det-part2.ModelGraph.bin.txt` | 25,018 | `6bbeb965ec710c8c3aa2eac6ae509d753ed7331f8f4ee02abab93c7310c4202e` |
| `yolov11x-det-part2.meta` | 3,818 | `b1bd7bdda73795fbe6145ae6f14729a11143ef57b6d2fcd7f724bc3907b866ae` |
| `yolov11x-det-part2.sdag.bin` | 207,872 | `d819437ede36bbad8ef37b6551e044e487a13e2f2a08d1e3636e54054af0c006` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11x-det
sh tools/benchmark.sh yolov11x-det --chip a1000
```
