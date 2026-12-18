# YOLO11 · `yolov11l-seg-part1-c1200`

Instance segmentation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-seg` · part 1 of 2 (`part1`)

Parts in execution order: **`yolov11l-seg-part1-c1200`** → [`yolov11l-seg-part2-c1200`](../../../benchmarks/c1200/yolov11l-seg-part2-c1200/segment.md)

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
| Latency (median) | **29.288 ms** (rounds: 29.288, 29.299, 29.281 ms, 20 inferences per round) |
| Equivalent rate | **34.14 FPS** |
| Probe latency | 29.216 ms |
| NPU memory | 167.2 MiB (weights 12.5 MiB, internal 149.2 MiB, I/O 5.5 MiB) |
| Stability | 169 inferences in 5.00 s, 0 failures |
| `yolov11l-seg` (each package once) | **49.617 ms / 20.15 FPS** |
| Model UID | `0x7167abd9` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.423 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.462 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/c1200/yolov11l-seg-part1-c1200/`, compiled from [`conversion/configs/c1200/yolov11l-seg-part1-c1200/segment.yaml`](../../../conversion/configs/c1200/yolov11l-seg-part1-c1200/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 13,155,712 | `60b8e3c87b78bd39a18726c377340ba79661bb6170a6f2dd309f2b7934c34aad` |
| `yolov11l-seg-part1.ModelGraph.bin` | 1,416 | `e4a5cc514831f295c95bb521b4216d6015c67d328bb08ebe55fcdc345d7c4185` |
| `yolov11l-seg-part1.ModelGraph.bin.txt` | 25,370 | `47bfa7cf9b8a52bbaeb00ff821b536a6a4f3798e6ada6e920ed541538006dcfc` |
| `yolov11l-seg-part1.meta` | 2,673 | `a69b253209c2463d894b156ebe7fa17cf4b533bb92a8453477cbbbcf91750428` |
| `yolov11l-seg-part1.sdag.bin` | 130,560 | `c1e2e6c97a9ecc0902e523fe9e02cd7c210812a1817444233d1e4b1a842d92f1` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11l-seg
sh tools/benchmark.sh yolov11l-seg --chip c1200
```
