# YOLO11 · `yolov11l-cls-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-cls`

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
| Latency (median) | **5.547 ms** (rounds: 5.543, 5.572, 5.547 ms, 50 inferences per round) |
| Equivalent rate | **180.27 FPS** |
| Probe latency | 5.561 ms |
| NPU memory | 28.9 MiB (weights 13.8 MiB, internal 15.0 MiB, I/O 0.2 MiB) |
| Stability | 897 inferences in 5.00 s, 0 failures |
| Model UID | `0x7b67c1d7` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 72.0 / 92.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 73.0 / 91.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/yolov11l-cls-c1200/`, compiled from [`conversion/configs/c1200/yolov11l-cls-c1200/classify.yaml`](../../../conversion/configs/c1200/yolov11l-cls-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 14,484,928 | `a850a2efb3d2b06e4891a19c1066182de27315752ddf8cd3bb439b13a94a4c95` |
| `yolov11l-cls.ModelGraph.bin` | 1,368 | `d71489951d3dff1c8fef3e79cd3dd9698c34a6d05ad87f78ea4d547a2e90cea6` |
| `yolov11l-cls.ModelGraph.bin.txt` | 24,455 | `7b169a5a9a2b560ab9d56ae2b20b6e19e7c2c3dae0254bb96cd37157468ea39f` |
| `yolov11l-cls.meta` | 1,550 | `40cbae1ecf289cef4683128aad288ddb32af29cf7f675946d65412d1740087cd` |
| `yolov11l-cls.sdag.bin` | 118,016 | `2ed11f959c941fe92c58c97a4d2c13b070fa2316a9a906ae1ec522f4e3bef757` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11l-cls
sh tools/benchmark.sh yolov11l-cls --chip c1200
```
