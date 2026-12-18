# YOLO11 · `yolov11m-seg-c1200`

Instance segmentation · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `yolov11m-seg`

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
| Latency (median) | **28.407 ms** (rounds: 28.399, 28.412, 28.407 ms, 20 inferences per round) |
| Equivalent rate | **35.20 FPS** |
| Probe latency | 28.358 ms |
| NPU memory | 190.5 MiB (weights 22.0 MiB, internal 164.0 MiB, I/O 4.5 MiB) |
| Stability | 175 inferences in 5.02 s, 0 failures |
| Model UID | `0x6312105a` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.413 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.433 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 7 tensors | | | |

## Package

Directory `model/c1200/yolov11m-seg-c1200/`, compiled from [`conversion/configs/c1200/yolov11m-seg-c1200/segment.yaml`](../../../conversion/configs/c1200/yolov11m-seg-c1200/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 23,033,152 | `0c79d764dc60df5abedf902e8706d58261ccbaacbc7a31b5028ccc904370b337` |
| `yolov11m-seg.ModelGraph.bin` | 1,916 | `163f1d52654b9264996a12911791fe9af59c3e323690f40dda7b35b00a135506` |
| `yolov11m-seg.ModelGraph.bin.txt` | 34,274 | `2b7845f8b4d51f74e774e46e5c73c0aa8d89e10c5027b2d1d6829b57994d3256` |
| `yolov11m-seg.meta` | 12,531 | `536668d279900588dffe361be221ffbf5c111d93c5fce96edc744fca792c8e62` |
| `yolov11m-seg.sdag.bin` | 161,280 | `5b8a306bc028c1f5c899bbd20911ba60b943442efd40939076f4727a305769e9` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 yolov11m-seg
sh tools/benchmark.sh yolov11m-seg --chip c1200
```
