# YOLO11 · `yolov11x-seg-part1-c1200`

Instance segmentation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11x-seg` · part 1 of 2 (`part1`)

Parts in execution order: **`yolov11x-seg-part1-c1200`** → [`yolov11x-seg-part2-c1200`](../../../benchmarks/c1200/yolov11x-seg-part2-c1200/segment.md)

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
| Latency (median) | **47.246 ms** (rounds: 47.246, 47.257, 47.232 ms, 20 inferences per round) |
| Equivalent rate | **21.17 FPS** |
| Probe latency | 47.117 ms |
| NPU memory | 293.7 MiB (weights 27.9 MiB, internal 258.2 MiB, I/O 7.6 MiB) |
| Stability | 106 inferences in 5.05 s, 0 failures |
| `yolov11x-seg` (each package once) | **79.181 ms / 12.63 FPS** |
| Model UID | `0xa2e51aa8` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.421 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.468 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/c1200/yolov11x-seg-part1-c1200/`, compiled from [`conversion/configs/c1200/yolov11x-seg-part1-c1200/segment.yaml`](../../../conversion/configs/c1200/yolov11x-seg-part1-c1200/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 29,264,640 | `840950fb622bff49eab0f9dafc882ee6dd170a271946868c02684e703ce59cfc` |
| `yolov11x-seg-part1.ModelGraph.bin` | 1,416 | `e4a5cc514831f295c95bb521b4216d6015c67d328bb08ebe55fcdc345d7c4185` |
| `yolov11x-seg-part1.ModelGraph.bin.txt` | 25,370 | `47bfa7cf9b8a52bbaeb00ff821b536a6a4f3798e6ada6e920ed541538006dcfc` |
| `yolov11x-seg-part1.meta` | 2,673 | `47ab8ebbdd3d0b24ff8b3a05b8f3d8803d805bb15e2484b7ec147d08cb129c58` |
| `yolov11x-seg-part1.sdag.bin` | 135,680 | `e3080cbee183b052bffcdc6f00eaeeddee5d4ec3971fa5bbe4b38ed9f8ad03a0` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11x-seg
sh tools/benchmark.sh yolov11x-seg --chip c1200
```
