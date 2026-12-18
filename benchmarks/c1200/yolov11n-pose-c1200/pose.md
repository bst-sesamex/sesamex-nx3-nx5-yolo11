# YOLO11 · `yolov11n-pose-c1200`

Pose estimation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11n-pose`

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
| Latency (median) | **10.543 ms** (rounds: 10.543, 10.555, 10.539 ms, 50 inferences per round) |
| Equivalent rate | **94.85 FPS** |
| Probe latency | 10.674 ms |
| NPU memory | 49.8 MiB (weights 3.1 MiB, internal 44.2 MiB, I/O 2.5 MiB) |
| Stability | 465 inferences in 5.01 s, 0 failures |
| Model UID | `0x234b2de8` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.432 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | keypoint mAP50-95 0.477 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 6 tensors | | | |

## Package

Directory `model/c1200/yolov11n-pose-c1200/`, compiled from [`conversion/configs/c1200/yolov11n-pose-c1200/pose.yaml`](../../../conversion/configs/c1200/yolov11n-pose-c1200/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 3,210,368 | `b98e4496ba6e028a880725d34b7a467e8d9aab8fe0745627b82d9e9af3a4f711` |
| `yolov11n-pose.ModelGraph.bin` | 1,476 | `4c435f60231760aa5e924d2d5446bf9fa42e988d1fbb4c9ffb181723871759c9` |
| `yolov11n-pose.ModelGraph.bin.txt` | 26,141 | `5c439783a5656fead97868e07a3aac0fd8f3102a31396100936ca340670fc733` |
| `yolov11n-pose.meta` | 9,730 | `c2a42c18278850b035ae940b6cf400c77ea0e43dccdb827aa16fc1f7e7cea33b` |
| `yolov11n-pose.sdag.bin` | 122,880 | `f4ac96c2ce1f7e093c04e2fa294b341559e171b7b2981b49d31067d20dc7b451` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11n-pose
sh tools/benchmark.sh yolov11n-pose --chip c1200
```
