# YOLO11 · `yolov11n-seg-a1000`

Instance segmentation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11n-seg`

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
| Latency (median) | **24.305 ms** (rounds: 24.305, 24.302, 24.417 ms, 20 inferences per round) |
| Equivalent rate | **41.14 FPS** |
| Probe latency | 24.275 ms |
| NPU memory | 47.4 MiB (weights 3.0 MiB, internal 40.2 MiB, I/O 4.1 MiB) |
| Stability | 203 inferences in 5.02 s, 0 failures |
| Model UID | `0xb9770e1b` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.313 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.337 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 7 tensors | | | |

## Package

Directory `model/a1000/yolov11n-seg-a1000/`, compiled from [`conversion/configs/a1000/yolov11n-seg-a1000/segment.yaml`](../../../conversion/configs/a1000/yolov11n-seg-a1000/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 3,136,768 | `717a5bbde196c78b1a0b6c2bf7d6ec276de9981a7e79d73c103dc2c7d98c6a81` |
| `yolov11n-seg.ModelGraph.bin` | 1,516 | `2999e3b36ad9d828d413ebbf56605a5a830ef1f3618110e6042574cc2ce38b2d` |
| `yolov11n-seg.ModelGraph.bin.txt` | 26,875 | `d97b022c1656328a551e30d0d5d0c673ad3c5fa97246065f67951c05e2b3da2c` |
| `yolov11n-seg.meta` | 12,408 | `1d3d13dcf639d1765de363dc4f2873604cec58bbd5bce7fc2d093bb4f5b82895` |
| `yolov11n-seg.sdag.bin` | 126,208 | `0547442b422e5c301f459c43d31dd39cf0aa6a6345ed99d4893020e39fd84a99` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11n-seg
sh tools/benchmark.sh yolov11n-seg --chip a1000
```
