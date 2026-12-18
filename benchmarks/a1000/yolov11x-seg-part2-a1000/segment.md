# YOLO11 · `yolov11x-seg-part2-a1000`

Instance segmentation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11x-seg` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11x-seg-part1-a1000`](../../../benchmarks/a1000/yolov11x-seg-part1-a1000/segment.md) → **`yolov11x-seg-part2-a1000`**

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
| Latency (median) | **54.241 ms** (rounds: 54.232, 54.241, 54.244 ms, 20 inferences per round) |
| Equivalent rate | **18.44 FPS** |
| Probe latency | 54.166 ms |
| NPU memory | 216.9 MiB (weights 32.3 MiB, internal 174.3 MiB, I/O 10.3 MiB) |
| Stability | 89 inferences in 5.03 s, 0 failures |
| `yolov11x-seg` (each package once) | **131.449 ms / 7.61 FPS** |
| Model UID | `0x5d0ec0f0` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.422 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.468 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x768x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x768x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x768x80x80 | INT8 | DEFAULT | DWH |
| outputs | 7 tensors | | | |

## Package

Directory `model/a1000/yolov11x-seg-part2-a1000/`, compiled from [`conversion/configs/a1000/yolov11x-seg-part2-a1000/segment.yaml`](../../../conversion/configs/a1000/yolov11x-seg-part2-a1000/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 33,909,632 | `2d089c4b38f5d2fa4e02243a10379fa3afe1e25bf6c9dec8667efccf4c78b151` |
| `yolov11x-seg-part2.ModelGraph.bin` | 1,540 | `d4635f1c3bc363736b643c4b82b5849fed5184fe520a86f505e9d850c0ab01af` |
| `yolov11x-seg-part2.ModelGraph.bin.txt` | 27,529 | `7e3b3a9f4b840217d40cb942cfc496c775b0240276e0c551b7192a6b3701b08a` |
| `yolov11x-seg-part2.meta` | 7,691 | `0f8a06433640c43a8d6912d48747fa8f1844a9a9bd4d888ae0c949f9206fceb0` |
| `yolov11x-seg-part2.sdag.bin` | 219,648 | `e008dbbfb63d60c3373a1b625d397bd3316bb98bb749d00413fd900d9e581095` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11x-seg
sh tools/benchmark.sh yolov11x-seg --chip a1000
```
