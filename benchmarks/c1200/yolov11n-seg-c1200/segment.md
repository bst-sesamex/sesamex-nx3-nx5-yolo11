# YOLO11 · `yolov11n-seg-c1200`

Instance segmentation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11n-seg`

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
| Latency (median) | **11.359 ms** (rounds: 11.359, 11.355, 11.361 ms, 50 inferences per round) |
| Equivalent rate | **88.04 FPS** |
| Probe latency | 11.447 ms |
| NPU memory | 56.4 MiB (weights 3.0 MiB, internal 48.9 MiB, I/O 4.5 MiB) |
| Stability | 431 inferences in 5.01 s, 0 failures |
| Model UID | `0x509c7ef6` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.313 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.337 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 7 tensors | | | |

## Package

Directory `model/c1200/yolov11n-seg-c1200/`, compiled from [`conversion/configs/c1200/yolov11n-seg-c1200/segment.yaml`](../../../conversion/configs/c1200/yolov11n-seg-c1200/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 3,136,768 | `ed81266c17346008ea55c1f6665eaa21e0997fe41638a2e1985e8fdde1fe6532` |
| `yolov11n-seg.ModelGraph.bin` | 1,516 | `2999e3b36ad9d828d413ebbf56605a5a830ef1f3618110e6042574cc2ce38b2d` |
| `yolov11n-seg.ModelGraph.bin.txt` | 26,875 | `d97b022c1656328a551e30d0d5d0c673ad3c5fa97246065f67951c05e2b3da2c` |
| `yolov11n-seg.meta` | 12,406 | `8650abcd69bb0ea112b35f454f47b65a61eb156cf60a45ac0103957f928de383` |
| `yolov11n-seg.sdag.bin` | 126,208 | `a28642b8c8a2d781db3b91fed75184b869e935e968559152d90a227ea1a90aa7` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11n-seg
sh tools/benchmark.sh yolov11n-seg --chip c1200
```
