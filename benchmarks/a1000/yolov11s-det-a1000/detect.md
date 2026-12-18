# YOLO11 · `yolov11s-det-a1000`

Object detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11s-det`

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
| Latency (median) | **26.752 ms** (rounds: 26.757, 26.750, 26.752 ms, 20 inferences per round) |
| Equivalent rate | **37.38 FPS** |
| Probe latency | 26.796 ms |
| NPU memory | 80.9 MiB (weights 9.4 MiB, internal 69.1 MiB, I/O 2.3 MiB) |
| Stability | 185 inferences in 5.01 s, 0 failures |
| Model UID | `0x4295639f` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.463 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.503 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/a1000/yolov11s-det-a1000/`, compiled from [`conversion/configs/a1000/yolov11s-det-a1000/detect.yaml`](../../../conversion/configs/a1000/yolov11s-det-a1000/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 9,883,072 | `220706716a7166f29ddb40ccd6433ffa086a69681e9e0d049922432dd8bc6984` |
| `yolov11s-det.ModelGraph.bin` | 1,368 | `e157328b222efec1eac85bb2a08f19cb04cb78eefc60ca416da2bcc6ca1054ee` |
| `yolov11s-det.ModelGraph.bin.txt` | 24,370 | `bb14b0395c5c710b678b94ea0c6eab43864c1925149ae2c9a7f3a804eb21ebb4` |
| `yolov11s-det.meta` | 8,645 | `8312e47311cbb720c4476f329780071104ff073344c0d6656aa8083a052650da` |
| `yolov11s-det.sdag.bin` | 115,968 | `d071f89cb48fee47958821a07df28a4531c5a1090e13ea9272add5f35568d57e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11s-det
sh tools/benchmark.sh yolov11s-det --chip a1000
```
