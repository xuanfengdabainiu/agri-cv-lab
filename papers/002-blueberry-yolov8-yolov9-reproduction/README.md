# Blueberry YOLOv8/YOLOv9 Reproduction

## Goal

Fully reproduce the main experiments from **Canopy Image-based Blueberry Detection by YOLOv8 and YOLOv9**.

The target is to reproduce the paper's main workflow as closely as possible:

- download the public BlueberryDCM dataset
- inspect the official code and dataset split
- reproduce YOLOv8l experiments
- reproduce YOLOv9-c experiments
- test high-resolution settings such as 2560 and 3520 image size if hardware allows
- compute detection metrics
- compute fruit counting RMSE
- compute Blue fruit percentage RMSE
- compare reproduced results with the paper

Achieved scope:

- A first-stage local reproduction on a fixed seed-42 split, not an exact reproduction of the paper.
- The official split was never published, and the paper's 2560 and 3520 image sizes do not fit the 8 GB laptop GPU.

## Paper

- Title: Canopy Image-based Blueberry Detection by YOLOv8 and YOLOv9
- Authors: Boyang Deng, Yuzhen Lu
- Paper URL: https://ssrn.com/abstract=4981340
- Code: https://github.com/vicdxxx/BlueberryDetectionAndCounting
- Dataset: https://zenodo.org/records/14002517

## Status

`done` for the first-stage local scope.

The YOLOv8l 1920 local reproduction is complete and archived, together with the counting and Blue-percentage application metrics. The paper's 2560 and 3520 image sizes were not run because they exceed the available GPU memory, and YOLOv9-c was only reachable as a 640 smoke test. Continuing this paper locally would be hardware tuning rather than new science, so the project is closed at this scope and kept as a workflow reference.

## Why This Paper

This paper is a good next reproduction after the Fruits YOLOv8 baseline because:

- it is agricultural object detection
- it uses YOLOv8, which matches the previous experiment workflow
- it focuses on blueberries, which is close to the lab direction
- it has public code and a public dataset
- it includes detection, counting, and maturity assessment

## Dataset

Dataset name:

- BlueberryDCM

Dataset description:

- 140 RGB blueberry canopy images
- captured by smartphones in natural field light
- 17,955 bounding box annotations
- two maturity classes:
  - `Blue`: ripe blueberry
  - `Unblue`: unripe blueberry
- visibility sub-categories:
  - `visible`
  - `occluded`

Local dataset target path:

```text
D:\science-data\datasets\blueberry-dcm
```

Large dataset files should stay on D drive and should not be committed to Git.

Current local dataset status:

- Archive: `D:\science-data\datasets\blueberry-dcm\BlueberryDCM.7z`
- Extracted folder: `D:\science-data\datasets\blueberry-dcm\extracted\Dataset`
- YOLO local split: `D:\science-data\datasets\blueberry-dcm\yolo-local-split`
- YOLO data config: `configs/blueberry-local-seed42.yaml`
- Split lists: `configs/split-local-seed42/`
- Verified MD5: `77fc808520dbe7751cb367dbd06ea32f`
- Extracted files: 140 images, 140 JSON labels, 140 TXT labels, 140 XML labels
- Local split: 112 train, 14 val, 14 test
- Local classes:
  - `0`: Unblue
  - `1`: Blue

The official `train2017.0`, `val2017.0`, and `test2017.0` split folders were not included in the released Zenodo archive. For the first reproduction, this project uses a fixed local split with seed `42`.

## Runs

| Run | Model | Image Size | Outcome |
|---|---|---:|---|
| inspect-dataset | - | - | Done. Dataset structure, label format, and split availability were checked. |
| yolov8l-1920-e20-b1-local-seed42 | YOLOv8l | 1920 | Done. 20-epoch training, validation mAP50 0.75591. |
| yolov8l-1920-e50-b1-local-seed42 | YOLOv8l | 1920 | Done. 50-epoch training, best run of this project. |
| yolov8l-2560-e20-b1-local-seed42 | YOLOv8l | 2560 | Stopped before epoch 1 because of GPU memory pressure. |
| smoke-yolov9c-640-e1-b1-local-seed42-final | YOLOv9-c | 640 | Done as a smoke test; peak GPU memory about 4.06 GB. |
| smoke-yolov9c-1920-e1-b1-local-seed42 | YOLOv9-c | 1920 | Failed with CUDA out of memory; needed about 12.4 GB. |
| reproduce-yolov8l-2560 | YOLOv8l | 2560 | Not run; the paper's main setting does not fit this GPU. |
| reproduce-yolov8l-3520 | YOLOv8l | 3520 | Not run; the paper's highest setting does not fit this GPU. |
| reproduce-yolov9c-2560 | YOLOv9-c | 2560 | Not run; YOLOv9-c at 1920 already does not fit. |

If the laptop GPU cannot fit the paper's exact settings, the reproduction log must record the limitation clearly and use the closest possible batch size or image size.

## Local Results

Best run: `yolov8l-1920-e50-b1-local-seed42`, evaluated on the local seed-42 test split.

| Eval split | Precision | Recall | mAP50 | mAP50-95 | Counting RMSE | Blue Percentage RMSE |
|---|---:|---:|---:|---:|---:|---:|
| val (best epoch 48) | 0.86003 | 0.77750 | 0.86768 | 0.56141 | - | - |
| test | 0.88500 | 0.83100 | 0.89700 | 0.60500 | 6.9334 | 7.8007 |

The paper reports nearly 93% mAP@50 for YOLOv8l at 3520, with about 10.4 counting RMSE and 3.62% Blue-percentage RMSE. Those numbers come from the official split and a higher image size, so they are not directly comparable to this local result.

- Dataset inspection: [`results/dataset-inspection.md`](results/dataset-inspection.md)
- Stage summary: [`results/experiment-summary.md`](results/experiment-summary.md)
- Application metrics: [`results/application-metrics.md`](results/application-metrics.md)
- Error analysis: [`results/error-analysis.md`](results/error-analysis.md)
- Metrics table: [`results/metrics.md`](results/metrics.md)

## Local Paths

- Dataset: `D:\science-data\datasets\blueberry-dcm`
- Runs: `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction`
- Weights: `D:\science-data\weights`
- Official code: `D:\science-data\code\BlueberryDetectionAndCounting`
- Conda environment: `D:\conda_envs\blueberry-yolo`

## Notes

- The official train/val/test split was never published with the dataset, so every result here uses the fixed local seed-42 split.
- This project is closed at the first-stage local scope. Further work on this paper needs either a larger GPU or a narrower optional experiment.
- The environment record is stored in `configs/environment.yaml`.
- If conversion is needed, conversion scripts should be placed in `scripts/`.
- Every run or analysis must be recorded in `reproduction-log.md`.
