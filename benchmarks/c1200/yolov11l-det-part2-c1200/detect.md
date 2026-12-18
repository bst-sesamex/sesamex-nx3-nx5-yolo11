# YOLO11 · `yolov11l-det-part2-c1200`

Object detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-det` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11l-det-part1-c1200`](../../../benchmarks/c1200/yolov11l-det-part1-c1200/detect.md) → **`yolov11l-det-part2-c1200`**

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
| Latency (median) | **16.498 ms** (rounds: 16.514, 16.498, 16.483 ms, 20 inferences per round) |
| Equivalent rate | **60.61 FPS** |
| Probe latency | 16.544 ms |
| NPU memory | 117.7 MiB (weights 12.3 MiB, internal 99.0 MiB, I/O 6.4 MiB) |
| Stability | 290 inferences in 5.00 s, 0 failures |
| `yolov11l-det` (each package once) | **45.796 ms / 21.84 FPS** |
| Model UID | `0x65344fdb` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.526 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.570 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x512x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x512x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x512x80x80 | INT8 | DEFAULT | DWH |
| outputs | 3 tensors | | | |

## Package

Directory `model/c1200/yolov11l-det-part2-c1200/`, compiled from [`conversion/configs/c1200/yolov11l-det-part2-c1200/detect.yaml`](../../../conversion/configs/c1200/yolov11l-det-part2-c1200/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 12,940,928 | `68da6670c35c2ab2381bfde776a392314ac31726b618c59c91b87986a7d3e8c4` |
| `yolov11l-det-part2.ModelGraph.bin` | 1,392 | `b1d79c2e763d3b8cd4a04e897ed254201a50cb1746f1f40774c5a28119b7d1c2` |
| `yolov11l-det-part2.ModelGraph.bin.txt` | 25,018 | `6bbeb965ec710c8c3aa2eac6ae509d753ed7331f8f4ee02abab93c7310c4202e` |
| `yolov11l-det-part2.meta` | 3,815 | `8e41b07058740bde8ba8c265a5d49834577c5f2433a37f161eee9147996677bf` |
| `yolov11l-det-part2.sdag.bin` | 124,672 | `fc0039b5193f6b49814d689393004824683b27c58623cb3ec7837e64fbd77d1a` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11l-det
sh tools/benchmark.sh yolov11l-det --chip c1200
```
