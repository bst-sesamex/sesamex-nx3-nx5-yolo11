# YOLO11 · `yolov11m-pose-c1200`

Pose estimation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11m-pose`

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
| Latency (median) | **25.118 ms** (rounds: 25.106, 25.142, 25.118 ms, 20 inferences per round) |
| Equivalent rate | **39.81 FPS** |
| Probe latency | 25.100 ms |
| NPU memory | 172.6 MiB (weights 20.5 MiB, internal 149.7 MiB, I/O 2.5 MiB) |
| Stability | 198 inferences in 5.02 s, 0 failures |
| Model UID | `0x1d8eeb5b` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.547 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | keypoint mAP50-95 0.635 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 6 tensors | | | |

## Package

Directory `model/c1200/yolov11m-pose-c1200/`, compiled from [`conversion/configs/c1200/yolov11m-pose-c1200/pose.yaml`](../../../conversion/configs/c1200/yolov11m-pose-c1200/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 21,532,608 | `c8324cea12232af9312d08142172b221e6370ef3948f2b6c71261b037f2a7a1a` |
| `yolov11m-pose.ModelGraph.bin` | 1,876 | `54e814f375a03d3a07213034ace381834cf4dbb4d3d4d120019cfdf20ddc1124` |
| `yolov11m-pose.ModelGraph.bin.txt` | 33,539 | `02726a89ba0fec36c02b16769038def716a8fdd008e4e75ca85f0adb43afdf36` |
| `yolov11m-pose.meta` | 9,638 | `8b6879445352b90b40b00f26e0471788bd783fbe6e91102f64b4bc6635aa40d6` |
| `yolov11m-pose.sdag.bin` | 157,952 | `4ce692a972bcd06817a3933d4676c79cf97f44d43b524f87aa59bc99013608db` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11m-pose
sh tools/benchmark.sh yolov11m-pose --chip c1200
```
