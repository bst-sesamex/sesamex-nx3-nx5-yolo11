# YOLO11 · `yolov11s-seg-c1200`

Instance segmentation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11s-seg`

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
| Latency (median) | **16.625 ms** (rounds: 16.649, 16.625, 16.601 ms, 20 inferences per round) |
| Equivalent rate | **60.15 FPS** |
| Probe latency | 16.639 ms |
| NPU memory | 92.9 MiB (weights 10.1 MiB, internal 78.3 MiB, I/O 4.5 MiB) |
| Stability | 296 inferences in 5.00 s, 0 failures |
| Model UID | `0x9d03d0cd` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.385 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.416 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 7 tensors | | | |

## Package

Directory `model/c1200/yolov11s-seg-c1200/`, compiled from [`conversion/configs/c1200/yolov11s-seg-c1200/segment.yaml`](../../../conversion/configs/c1200/yolov11s-seg-c1200/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 10,542,016 | `3083476844b05a08eeffd932148105814fbe16d5c68dcdb603c99908cb89cad9` |
| `yolov11s-seg.ModelGraph.bin` | 1,516 | `2999e3b36ad9d828d413ebbf56605a5a830ef1f3618110e6042574cc2ce38b2d` |
| `yolov11s-seg.ModelGraph.bin.txt` | 26,875 | `d97b022c1656328a551e30d0d5d0c673ad3c5fa97246065f67951c05e2b3da2c` |
| `yolov11s-seg.meta` | 12,490 | `fe56dfccce59ccac72e3c20da133e6127c262885bcf91a628dbe2667d2b7f580` |
| `yolov11s-seg.sdag.bin` | 127,232 | `f4a3a52fd92928336843b7224a5d7b759ec0ba228e16089a93226462c0057496` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11s-seg
sh tools/benchmark.sh yolov11s-seg --chip c1200
```
