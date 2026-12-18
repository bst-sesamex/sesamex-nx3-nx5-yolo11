# YOLO11 · `yolov11m-det-a1000`

Object detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11m-det`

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
| Latency (median) | **43.420 ms** (rounds: 43.418, 43.420, 43.426 ms, 20 inferences per round) |
| Equivalent rate | **23.03 FPS** |
| Probe latency | 43.467 ms |
| NPU memory | 168.9 MiB (weights 19.8 MiB, internal 146.8 MiB, I/O 2.3 MiB) |
| Stability | 115 inferences in 5.04 s, 0 failures |
| Model UID | `0x8653a013` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | box mAP50-95 0.507 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | box mAP50-95 0.536 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/a1000/yolov11m-det-a1000/`, compiled from [`conversion/configs/a1000/yolov11m-det-a1000/detect.yaml`](../../../conversion/configs/a1000/yolov11m-det-a1000/detect.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 20,718,912 | `10d142e6d45f77b095327efe2ba17e0c9f18d79eca6783518093ee04fb252e7f` |
| `yolov11m-det.ModelGraph.bin` | 1,768 | `179c62c19eb120aaf0f50b192814159eda6ec890965c4d677b1ea496f58c53f2` |
| `yolov11m-det.ModelGraph.bin.txt` | 31,767 | `cda17677074c996efb941ff4fb6097bdb19b466adc1bf3abc41b3a37e5a0a9a3` |
| `yolov11m-det.meta` | 8,647 | `58fe78aa324645a581e75fb0dd91305f53bed5b88ff992448c4728fccf48377c` |
| `yolov11m-det.sdag.bin` | 149,760 | `afb8dd43190672c5e48b25cf0fc994a513edbdcb10797c42502c907f2d871259` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11m-det
sh tools/benchmark.sh yolov11m-det --chip a1000
```
