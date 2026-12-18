# YOLO11 · `yolov11l-det-part1-c1200`

Object detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-det` · part 1 of 2 (`part1`)

Parts in execution order: **`yolov11l-det-part1-c1200`** → [`yolov11l-det-part2-c1200`](../../../benchmarks/c1200/yolov11l-det-part2-c1200/detect.md)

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
| Latency (median) | **29.298 ms** (rounds: 29.295, 29.298, 29.327 ms, 20 inferences per round) |
| Equivalent rate | **34.13 FPS** |
| Probe latency | 29.244 ms |
| NPU memory | 167.2 MiB (weights 12.5 MiB, internal 149.2 MiB, I/O 5.5 MiB) |
| Stability | 169 inferences in 5.00 s, 0 failures |
| `yolov11l-det` (each package once) | **45.796 ms / 21.84 FPS** |
| Model UID | `0xf6c718dd` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.526 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.570 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/c1200/yolov11l-det-part1-c1200/`, compiled from [`conversion/configs/c1200/yolov11l-det-part1-c1200/detect.yaml`](../../../conversion/configs/c1200/yolov11l-det-part1-c1200/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 13,155,712 | `60b8e3c87b78bd39a18726c377340ba79661bb6170a6f2dd309f2b7934c34aad` |
| `yolov11l-det-part1.ModelGraph.bin` | 1,416 | `e4a5cc514831f295c95bb521b4216d6015c67d328bb08ebe55fcdc345d7c4185` |
| `yolov11l-det-part1.ModelGraph.bin.txt` | 25,370 | `47bfa7cf9b8a52bbaeb00ff821b536a6a4f3798e6ada6e920ed541538006dcfc` |
| `yolov11l-det-part1.meta` | 2,673 | `8ff95fbcb8e282b9c9784f716b66eec88cc1b10708f37766d823dd1037d1acdf` |
| `yolov11l-det-part1.sdag.bin` | 130,560 | `f8dc60910a754df65774dfe33e92c658c7b00fda9b74f468cc222ac6eea6c581` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11l-det
sh tools/benchmark.sh yolov11l-det --chip c1200
```
