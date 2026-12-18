# YOLO11 · `yolov11m-cls-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11m-cls`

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
| Latency (median) | **3.880 ms** (rounds: 3.880, 3.878, 3.884 ms, 50 inferences per round) |
| Equivalent rate | **257.75 FPS** |
| Probe latency | 3.891 ms |
| NPU memory | 22.9 MiB (weights 11.3 MiB, internal 11.4 MiB, I/O 0.2 MiB) |
| Stability | 1281 inferences in 5.00 s, 0 failures |
| Model UID | `0x68150107` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 68.0 / 89.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 70.0 / 91.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/yolov11m-cls-c1200/`, compiled from [`conversion/configs/c1200/yolov11m-cls-c1200/classify.yaml`](../../../conversion/configs/c1200/yolov11m-cls-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 11,863,808 | `35f62598c767b45ca68cd874e16f933c66e090400b800abf2b979e12f13c9c66` |
| `yolov11m-cls.ModelGraph.bin` | 836 | `4e6e21a32737875f198dd35770de395c6f1344f6f0d267f08b64b0d659ed38cc` |
| `yolov11m-cls.ModelGraph.bin.txt` | 14,696 | `524412562b6b1befed000059c09af3b29e5c99141695ed0fd7561c51de89476a` |
| `yolov11m-cls.meta` | 1,550 | `127b78c8b0654017b1de89c06267ffc7d6b53a49f6b10c807f8dab38c56a64ca` |
| `yolov11m-cls.sdag.bin` | 71,424 | `2c19b2ddb845afadb2f7d5c42f9e5a8da19784856ef2e5e87754ca8de6506b65` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11m-cls
sh tools/benchmark.sh yolov11m-cls --chip c1200
```
