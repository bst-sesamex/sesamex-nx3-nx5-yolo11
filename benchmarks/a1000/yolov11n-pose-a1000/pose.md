# YOLO11 · `yolov11n-pose-a1000`

Pose estimation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11n-pose`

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
| Latency (median) | **22.560 ms** (rounds: 22.575, 22.560, 22.558 ms, 20 inferences per round) |
| Equivalent rate | **44.33 FPS** |
| Probe latency | 22.625 ms |
| NPU memory | 43.1 MiB (weights 3.1 MiB, internal 37.7 MiB, I/O 2.3 MiB) |
| Stability | 219 inferences in 5.02 s, 0 failures |
| Model UID | `0xb81535e6` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | keypoint mAP50-95 0.440 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | keypoint mAP50-95 0.477 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 6 tensors | | | |

## Package

Directory `model/a1000/yolov11n-pose-a1000/`, compiled from [`conversion/configs/a1000/yolov11n-pose-a1000/pose.yaml`](../../../conversion/configs/a1000/yolov11n-pose-a1000/pose.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 3,210,368 | `837d3ee0de05efdeb27c50cf7c78000a7e5ee5a7f795ea19b96feb756105c474` |
| `yolov11n-pose.ModelGraph.bin` | 1,476 | `4c435f60231760aa5e924d2d5446bf9fa42e988d1fbb4c9ffb181723871759c9` |
| `yolov11n-pose.ModelGraph.bin.txt` | 26,141 | `5c439783a5656fead97868e07a3aac0fd8f3102a31396100936ca340670fc733` |
| `yolov11n-pose.meta` | 9,733 | `e33f38389d8500d04d52eef03dd75f55b34a215d0ec33c7049b119962f374618` |
| `yolov11n-pose.sdag.bin` | 122,880 | `7bf83927f84c7fe2c84fff5ebc1e493779efa17d95646b147345b3382be0d0ac` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11n-pose
sh tools/benchmark.sh yolov11n-pose --chip a1000
```
