# YOLO11 · `yolov11s-pose-c1200`

Pose estimation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11s-pose`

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
| Latency (median) | **15.372 ms** (rounds: 15.372, 15.381, 15.353 ms, 20 inferences per round) |
| Equivalent rate | **65.05 FPS** |
| Probe latency | 15.331 ms |
| NPU memory | 85.2 MiB (weights 10.0 MiB, internal 72.8 MiB, I/O 2.5 MiB) |
| Stability | 321 inferences in 5.00 s, 0 failures |
| Model UID | `0x49c767ba` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.466 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | keypoint mAP50-95 0.568 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 6 tensors | | | |

## Package

Directory `model/c1200/yolov11s-pose-c1200/`, compiled from [`conversion/configs/c1200/yolov11s-pose-c1200/pose.yaml`](../../../conversion/configs/c1200/yolov11s-pose-c1200/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 10,484,416 | `c730e293c1fe58e07a6f1bdd882560fbd2f19fc853205db2ac0d9a42629497e1` |
| `yolov11s-pose.ModelGraph.bin` | 1,476 | `4c435f60231760aa5e924d2d5446bf9fa42e988d1fbb4c9ffb181723871759c9` |
| `yolov11s-pose.ModelGraph.bin.txt` | 26,141 | `5c439783a5656fead97868e07a3aac0fd8f3102a31396100936ca340670fc733` |
| `yolov11s-pose.meta` | 9,651 | `b0f5468eb290c153f50c3fb915c61babd65687edfd73a024b3b8434d1ce2e2e9` |
| `yolov11s-pose.sdag.bin` | 123,904 | `05cb06b882c9dc4384491c11b849b8b1b3c6099b0bd5cdb0bbb86736eeec6063` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11s-pose
sh tools/benchmark.sh yolov11s-pose --chip c1200
```
