# YOLO11 · `yolov11s-pose-a1000`

Pose estimation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11s-pose`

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
| Latency (median) | **27.851 ms** (rounds: 27.856, 27.850, 27.851 ms, 20 inferences per round) |
| Equivalent rate | **35.91 FPS** |
| Probe latency | 27.889 ms |
| NPU memory | 83.6 MiB (weights 10.0 MiB, internal 71.2 MiB, I/O 2.3 MiB) |
| Stability | 178 inferences in 5.02 s, 0 failures |
| Model UID | `0xb9593e4a` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.465 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | keypoint mAP50-95 0.568 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 6 tensors | | | |

## Package

Directory `model/a1000/yolov11s-pose-a1000/`, compiled from [`conversion/configs/a1000/yolov11s-pose-a1000/pose.yaml`](../../../conversion/configs/a1000/yolov11s-pose-a1000/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 10,484,416 | `2e0245bd44791d846d04dc00fda43143063afad0f5a3ff39e0adc2ac114f85eb` |
| `yolov11s-pose.ModelGraph.bin` | 1,476 | `4c435f60231760aa5e924d2d5446bf9fa42e988d1fbb4c9ffb181723871759c9` |
| `yolov11s-pose.ModelGraph.bin.txt` | 26,141 | `5c439783a5656fead97868e07a3aac0fd8f3102a31396100936ca340670fc733` |
| `yolov11s-pose.meta` | 9,653 | `3c1a824b5fec214179b726cb79804c7652139d2f267dc2f5a23286cdb215e42a` |
| `yolov11s-pose.sdag.bin` | 123,904 | `d04d87f95f1c16d75cce6d9d7962fecbd791a5d16b3ea8f02e0acaed42df1a99` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11s-pose
sh tools/benchmark.sh yolov11s-pose --chip a1000
```
