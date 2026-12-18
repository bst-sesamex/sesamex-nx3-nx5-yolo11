# YOLO11 · `yolov11l-seg-part1-a1000`

Instance segmentation · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `yolov11l-seg` · part 1 of 2 (`part1`)

Parts in execution order: **`yolov11l-seg-part1-a1000`** → [`yolov11l-seg-part2-a1000`](../../../benchmarks/a1000/yolov11l-seg-part2-a1000/segment.md)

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
| Latency (median) | **56.010 ms** (rounds: 56.010, 56.009, 56.012 ms, 20 inferences per round) |
| Equivalent rate | **17.85 FPS** |
| Probe latency | 56.034 ms |
| NPU memory | 165.0 MiB (weights 12.5 MiB, internal 147.0 MiB, I/O 5.5 MiB) |
| Stability | 89 inferences in 5.03 s, 0 failures |
| `yolov11l-seg` (each package once) | **90.705 ms / 11.02 FPS** |
| Model UID | `0xaba69632` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | mask mAP50-95 0.424 on COCO val2017 (first 200 images) |
| FP32 reference (ONNX Runtime, same images) | mask mAP50-95 0.462 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x640x640 | UINT8 | RGB888P | WHD |
| outputs | 3 tensors | | | |

## Package

Directory `model/a1000/yolov11l-seg-part1-a1000/`, compiled from [`conversion/configs/a1000/yolov11l-seg-part1-a1000/segment.yaml`](../../../conversion/configs/a1000/yolov11l-seg-part1-a1000/segment.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `weights.bin` | 13,155,712 | `c8595daed06070944c78c951955ab515c39b7e087b0c233791e04228fe565d37` |
| `yolov11l-seg-part1.ModelGraph.bin` | 1,432 | `5359b0e9681c04dbc32703a8847b423afdf86455400bdabd28cdf18cecb3846e` |
| `yolov11l-seg-part1.ModelGraph.bin.txt` | 25,660 | `3209628755170d7d457f956e9e381d16b0b5d10236f3fa141c5a4fa1ecb171ca` |
| `yolov11l-seg-part1.meta` | 2,676 | `3df772fb8e6ae680fdd6bd079adcb24341d74b6c27f125409e55b54ae64e1c59` |
| `yolov11l-seg-part1.sdag.bin` | 401,920 | `396ba5eabed7c35ac152a30714c124e65c2c89c963be9cfab15e4f2c54cedc50` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 yolov11l-seg
sh tools/benchmark.sh yolov11l-seg --chip a1000
```
