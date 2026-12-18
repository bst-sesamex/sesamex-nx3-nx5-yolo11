# YOLO11 · `yolov11s-seg-a1000`

Instance segmentation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11s-seg`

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
| Latency (median) | **30.489 ms** (rounds: 30.506, 30.489, 30.486 ms, 20 inferences per round) |
| Equivalent rate | **32.80 FPS** |
| Probe latency | 30.526 ms |
| NPU memory | 91.2 MiB (weights 10.1 MiB, internal 77.0 MiB, I/O 4.1 MiB) |
| Stability | 162 inferences in 5.01 s, 0 failures |
| Model UID | `0xd3dc7f5d` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.378 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.416 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 7 tensors | | | |

## Package

Directory `model/a1000/yolov11s-seg-a1000/`, compiled from [`conversion/configs/a1000/yolov11s-seg-a1000/segment.yaml`](../../../conversion/configs/a1000/yolov11s-seg-a1000/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 10,542,016 | `c0a359594cdd358b0bf2d97a2a29103bba9972176d131b8acd68470de3d1bf89` |
| `yolov11s-seg.ModelGraph.bin` | 1,516 | `2999e3b36ad9d828d413ebbf56605a5a830ef1f3618110e6042574cc2ce38b2d` |
| `yolov11s-seg.ModelGraph.bin.txt` | 26,875 | `d97b022c1656328a551e30d0d5d0c673ad3c5fa97246065f67951c05e2b3da2c` |
| `yolov11s-seg.meta` | 12,492 | `852a339d479eae60105fb757f9ae171c92ce17b908c57ad282b939f7b6b51270` |
| `yolov11s-seg.sdag.bin` | 127,232 | `0b82ebb174de798173c76e688fcef56c26645f83dee26d94405d03eeba701d08` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11s-seg
sh tools/benchmark.sh yolov11s-seg --chip a1000
```
