# YOLO11 · `yolov11l-seg-part2-a1000`

Instance segmentation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-seg` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11l-seg-part1-a1000`](../../../benchmarks/a1000/yolov11l-seg-part1-a1000/segment.md) → **`yolov11l-seg-part2-a1000`**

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
| Latency (median) | **34.695 ms** (rounds: 34.683, 34.695, 34.698 ms, 20 inferences per round) |
| Equivalent rate | **28.82 FPS** |
| Probe latency | 34.637 ms |
| NPU memory | 138.1 MiB (weights 14.5 MiB, internal 115.3 MiB, I/O 8.2 MiB) |
| Stability | 138 inferences in 5.00 s, 0 failures |
| `yolov11l-seg` (each package once) | **90.705 ms / 11.02 FPS** |
| Model UID | `0xc41f501f` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.424 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.462 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x512x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x512x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x512x80x80 | INT8 | DEFAULT | DWH |
| outputs | 7 tensors | | | |

## Package

Directory `model/a1000/yolov11l-seg-part2-a1000/`, compiled from [`conversion/configs/a1000/yolov11l-seg-part2-a1000/segment.yaml`](../../../conversion/configs/a1000/yolov11l-seg-part2-a1000/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 15,255,168 | `276bf07ba81ee77b6f5e13288ba9330887e9df131bfbc5012b8c1c8a53784916` |
| `yolov11l-seg-part2.ModelGraph.bin` | 1,540 | `d4635f1c3bc363736b643c4b82b5849fed5184fe520a86f505e9d850c0ab01af` |
| `yolov11l-seg-part2.ModelGraph.bin.txt` | 27,529 | `7e3b3a9f4b840217d40cb942cfc496c775b0240276e0c551b7192a6b3701b08a` |
| `yolov11l-seg-part2.meta` | 7,695 | `6b51dcb32fa25a9cb16397ca70d2f0486b4265dd75a10ac18e792ea0aef852ea` |
| `yolov11l-seg-part2.sdag.bin` | 218,624 | `8bd9f2113f51d21ffbe06bbd53d35a919309bca57cff36e27235c5b8c94b7d5e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11l-seg
sh tools/benchmark.sh yolov11l-seg --chip a1000
```
