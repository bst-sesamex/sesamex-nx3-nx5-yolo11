# YOLO11 · `yolov11l-seg-part2-c1200`

Instance segmentation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-seg` · part 2 of 2 (`part2`)

Parts in execution order: [`yolov11l-seg-part1-c1200`](../../../benchmarks/c1200/yolov11l-seg-part1-c1200/segment.md) → **`yolov11l-seg-part2-c1200`**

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
| Latency (median) | **20.329 ms** (rounds: 20.327, 20.331, 20.329 ms, 20 inferences per round) |
| Equivalent rate | **49.19 FPS** |
| Probe latency | 20.301 ms |
| NPU memory | 138.4 MiB (weights 14.5 MiB, internal 115.7 MiB, I/O 8.2 MiB) |
| Stability | 237 inferences in 5.01 s, 0 failures |
| `yolov11l-seg` (each package once) | **49.617 ms / 20.15 FPS** |
| Model UID | `0xa5b0bc7a` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.423 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.462 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `p5` | 1x512x20x20 | INT8 | DEFAULT | DWH |
| input `p4` | 1x512x40x40 | INT8 | DEFAULT | DWH |
| input `p3` | 1x512x80x80 | INT8 | DEFAULT | DWH |
| outputs | 7 tensors | | | |

## Package

Directory `model/c1200/yolov11l-seg-part2-c1200/`, compiled from [`conversion/configs/c1200/yolov11l-seg-part2-c1200/segment.yaml`](../../../conversion/configs/c1200/yolov11l-seg-part2-c1200/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 15,255,168 | `97d44ab01761856a54aebb4f6576ad4947ef6795470bb63fa5d99af45ec6b228` |
| `yolov11l-seg-part2.ModelGraph.bin` | 1,540 | `d4635f1c3bc363736b643c4b82b5849fed5184fe520a86f505e9d850c0ab01af` |
| `yolov11l-seg-part2.ModelGraph.bin.txt` | 27,529 | `7e3b3a9f4b840217d40cb942cfc496c775b0240276e0c551b7192a6b3701b08a` |
| `yolov11l-seg-part2.meta` | 7,692 | `5ef0591138a6ab4b54c8e963f9ee091feb0a11335b9e4041081c16eeb74cd85b` |
| `yolov11l-seg-part2.sdag.bin` | 136,192 | `8a664ff594270f16183d79ff1b54fd0953ea171391aad8c2ed6de2f27d305c7a` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11l-seg
sh tools/benchmark.sh yolov11l-seg --chip c1200
```
