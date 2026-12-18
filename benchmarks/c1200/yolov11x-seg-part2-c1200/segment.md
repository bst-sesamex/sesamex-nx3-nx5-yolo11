# YOLO11 · `yolov11x-seg-part2-c1200`

Instance segmentation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11x-seg` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11x-seg-part1-c1200`](../../../benchmarks/c1200/yolov11x-seg-part1-c1200/segment.md) → **`yolov11x-seg-part2-c1200`**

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
| Latency (median) | **31.935 ms** (rounds: 31.920, 31.935, 31.938 ms, 20 inferences per round) |
| Equivalent rate | **31.31 FPS** |
| Probe latency | 31.954 ms |
| NPU memory | 226.3 MiB (weights 32.3 MiB, internal 183.7 MiB, I/O 10.3 MiB) |
| Stability | 152 inferences in 5.02 s, 0 failures |
| `yolov11x-seg` (each package once) | **79.181 ms / 12.63 FPS** |
| Model UID | `0xd5e295b5` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.421 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.468 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x768x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x768x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x768x80x80 | INT8 | DEFAULT | DWH |
| outputs | 7 tensors | | | |

## Package

Directory `model/c1200/yolov11x-seg-part2-c1200/`, compiled from [`conversion/configs/c1200/yolov11x-seg-part2-c1200/segment.yaml`](../../../conversion/configs/c1200/yolov11x-seg-part2-c1200/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 33,909,632 | `c1c5fee77a0e65def41436394f9b32c0f46a89c89b12ccafa3182f7cc4cab174` |
| `yolov11x-seg-part2.ModelGraph.bin` | 1,540 | `d4635f1c3bc363736b643c4b82b5849fed5184fe520a86f505e9d850c0ab01af` |
| `yolov11x-seg-part2.ModelGraph.bin.txt` | 27,529 | `7e3b3a9f4b840217d40cb942cfc496c775b0240276e0c551b7192a6b3701b08a` |
| `yolov11x-seg-part2.meta` | 7,688 | `6f8462649d9dfdff22c5f702604b47ca06d082338e2d78cba8340377e5f2b017` |
| `yolov11x-seg-part2.sdag.bin` | 137,216 | `18a94096204c9fc6237daeb5c765c9ce02d9b3d465db2c7633e23255ed788f34` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11x-seg
sh tools/benchmark.sh yolov11x-seg --chip c1200
```
