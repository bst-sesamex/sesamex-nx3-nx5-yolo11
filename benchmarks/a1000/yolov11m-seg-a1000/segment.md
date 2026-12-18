# YOLO11 · `yolov11m-seg-a1000`

Instance segmentation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11m-seg`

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
| Latency (median) | **51.414 ms** (rounds: 51.414, 51.414, 51.413 ms, 20 inferences per round) |
| Equivalent rate | **19.45 FPS** |
| Probe latency | 51.438 ms |
| NPU memory | 189.6 MiB (weights 22.0 MiB, internal 163.5 MiB, I/O 4.1 MiB) |
| Stability | 97 inferences in 5.03 s, 0 failures |
| Model UID | `0xeb90b29c` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.409 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.433 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 7 tensors | | | |

## Package

Directory `model/a1000/yolov11m-seg-a1000/`, compiled from [`conversion/configs/a1000/yolov11m-seg-a1000/segment.yaml`](../../../conversion/configs/a1000/yolov11m-seg-a1000/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 23,033,152 | `6fd6fbae31e300d9dfb179cbed6ebc5b551445fe74136e0d2d7cc060c67ae9ce` |
| `yolov11m-seg.ModelGraph.bin` | 1,916 | `163f1d52654b9264996a12911791fe9af59c3e323690f40dda7b35b00a135506` |
| `yolov11m-seg.ModelGraph.bin.txt` | 34,274 | `2b7845f8b4d51f74e774e46e5c73c0aa8d89e10c5027b2d1d6829b57994d3256` |
| `yolov11m-seg.meta` | 12,533 | `72949a0413f8eb67447abc9c6b675904185b14c2d60f9ce85bcc7ad28382d0f5` |
| `yolov11m-seg.sdag.bin` | 161,280 | `cd3493f5072ee84dc85dd1525527bc118dafe171dce3bc533671ebfeb2939462` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11m-seg
sh tools/benchmark.sh yolov11m-seg --chip a1000
```
