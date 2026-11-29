# Reproduction Log

## 2026-06-23 Project Setup

Goal:

- Create a new reproduction project for **Canopy Image-based Blueberry Detection by YOLOv8 and YOLOv9**.
- Follow the same project structure used by the first Fruits YOLOv8 baseline experiment.

Sources:

- Paper: https://ssrn.com/abstract=4981340
- Code: https://github.com/vicdxxx/BlueberryDetectionAndCounting
- Dataset: https://zenodo.org/records/14002517

What was created:

- `README.md`
- `paper-notes.md`
- `reproduction-log.md`
- `configs/`
- `scripts/`
- `results/`
- `results/metrics.md`
- `results/figures/`

Initial plan:

- Download the BlueberryDCM dataset to `D:\science-data\datasets\blueberry-dcm`.
- Download or inspect the official GitHub code.
- Identify the exact dataset split, label format, training parameters, and evaluation scripts.
- Reproduce YOLOv8l experiments.
- Reproduce YOLOv9-c experiments.
- Compute detection mAP, counting RMSE, and Blue fruit percentage RMSE.

Notes:

- This project is planned as a full reproduction of the paper's main experiments.
- Large files must stay on D drive and should not be committed to Git.

## 2026-06-23 Plan Updated to Full Reproduction

Reason:

- The project should target full paper reproduction, not a simplified beginner baseline.

Updated plan:

- Reproduce YOLOv8l and YOLOv9-c experiments from the paper.
- Use the paper's high-resolution settings such as 2560 and 3520 image size when hardware allows.
- Record any hardware-driven changes, such as smaller batch size.
- Compute both detection metrics and application metrics:
  - mAP
  - fruit counting RMSE
  - Blue fruit percentage RMSE

Immediate next step:

- Download the BlueberryDCM dataset and official code to D drive.
- Inspect the official file structure before writing configs or commands.

## 2026-06-23 Environment Setup

Goal:

- Prepare a separate environment for the Blueberry YOLOv8/YOLOv9 full reproduction.
- Keep it separate from the previous Fruits YOLOv8 experiment environment.

Local code:

- Official repository: `D:\science-data\code\BlueberryDetectionAndCounting`
- GitHub URL: https://github.com/vicdxxx/BlueberryDetectionAndCounting
- Checked commit: `c47858d`

Environment:

- Conda environment: `D:\conda_envs\blueberry-yolo`
- Python: 3.10.20
- PyTorch: 2.11.0+cu128
- TorchVision: 0.26.0+cu128
- CUDA available: yes
- GPU: NVIDIA GeForce RTX 5060 Laptop GPU
- Ultralytics: 8.4.61

Important packages:

- `opencv-python==4.13.0.92`
- `Pillow==9.5.0`
- `pandas==2.3.3`
- `albumentations==2.0.8`
- `pycocotools==2.0.11`
- `tensorboard==2.20.0`
- `polars==1.33.1`

Validation:

- YOLOv8 CLI works with `D:\conda_envs\blueberry-yolo\Scripts\yolo.exe`.
- YOLOv9 `train.py --help` loads successfully.
- YOLOv8 official `train_yolov8.py` currently fails because `config_da.py` is missing from the repository.

Notes:

- The official YOLOv8 script also contains author-specific Windows paths. For exact reproduction, this must be inspected and adapted carefully.
- YOLOv9 appears more directly runnable once the dataset YAML and weights are prepared.
- Environment record added: `configs/environment.yaml`.

## 2026-06-23 Dataset Download and Extraction

Goal:

- Download and verify the public BlueberryDCM dataset from Zenodo.
- Keep the dataset on D drive, not in the Git repository.

Dataset source:

- Zenodo record: https://zenodo.org/records/14002517
- File: `BlueberryDCM.7z`
- Official file size: `107267412` bytes
- Official MD5: `77fc808520dbe7751cb367dbd06ea32f`

Local dataset:

- Archive: `D:\science-data\datasets\blueberry-dcm\BlueberryDCM.7z`
- Extracted folder: `D:\science-data\datasets\blueberry-dcm\extracted\Dataset`

Download notes:

- Single-connection download from Zenodo was very slow and failed twice before completion.
- The final download was completed by splitting the file into byte ranges, downloading ranges in parallel, and merging them.
- Final local file size: `107267412` bytes
- Final local MD5: `77fc808520dbe7751cb367dbd06ea32f`
- Conclusion: the downloaded archive matches the official Zenodo checksum.

Extracted file count:

- `.jpg`: 140
- `.json`: 140
- `.txt`: 140
- `.xml`: 140

Notes:

- Each image appears to have three annotation formats: JSON, TXT, and XML.
- Next step is dataset inspection: confirm label format, class IDs, split strategy, and whether the official code expects YOLO TXT, VOC XML, or JSON annotations.

## 2026-06-23 Dataset Inspection

Goal:

- Inspect the extracted dataset before writing training configs.
- Confirm annotation format, class IDs, and whether an official train/val/test split is available.

Inspection report:

- `results/dataset-inspection.md`

Findings:

- The extracted dataset contains 140 images.
- Each image has `.txt`, `.xml`, and `.json` annotations.
- The `.txt` annotations are valid YOLO-format labels.
- The YOLO labels contain 17,955 total boxes.
- The YOLO labels only use class IDs `0` and `3`:
  - `0`: Unblue
  - `3`: Blue
- The XML labels preserve four detailed classes:
  - `Unblue_visible`: 4,142
  - `Unblue_occluded`: 6,839
  - `Blue_visible`: 1,722
  - `Blue_occluded`: 5,252

Important reproduction issue:

- The released Zenodo archive does not include the official `train2017.0`, `val2017.0`, or `test2017.0` split folders referenced by the official code.
- This means exact paper reproduction is blocked unless the official split can be recovered.

Next step:

- Create a documented local train/val/test split from the released 140 images.
- Save the split lists in Git.
- Remap YOLO class `3` to `1` for a standard two-class setup:
  - `0`: Unblue
  - `1`: Blue

## 2026-06-23 Local Train/Val/Test Split

Goal:

- Create a simple fixed split for the first reproduction.
- Use the released data even though the official split folders are missing.

Script:

- `scripts/prepare_local_split.py`

Inputs:

- Source folder: `D:\science-data\datasets\blueberry-dcm\extracted\Dataset`
- Source labels: original YOLO `.txt` labels with class IDs `0` and `3`

Outputs:

- YOLO dataset folder: `D:\science-data\datasets\blueberry-dcm\yolo-local-split`
- YOLO data config: `configs/blueberry-local-seed42.yaml`
- Split lists:
  - `configs/split-local-seed42/train.txt`
  - `configs/split-local-seed42/val.txt`
  - `configs/split-local-seed42/test.txt`

Split settings:

- Random seed: `42`
- Train: 112 images
- Val: 14 images
- Test: 14 images

Label handling:

- Original class `0` kept as `0`: Unblue
- Original class `3` remapped to `1`: Blue
- Final class counts:
  - `0`: 10,981 boxes
  - `1`: 6,974 boxes
- Total boxes after conversion: 17,955

Reason:

- This is the first reproduction, so the split is intentionally simple.
- The split is still fixed and documented, so future runs can reproduce the same data setup.

Validation check:

- Command used:

```text
D:\conda_envs\blueberry-yolo\Scripts\yolo.exe detect val data=C:\Users\liuqilu\Documents\science\agri-cv-lab\papers\002-blueberry-yolov8-yolov9-reproduction\configs\blueberry-local-seed42.yaml model=yolov8n.pt imgsz=640 batch=4 device=0 project=D:\science-data\runs\blueberry-yolov8-yolov9-reproduction name=data-check-yolov8n-640
```

- Result: YOLO successfully read the local validation split.
- Val images: 14
- Val boxes: 959
- Saved run folder: `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\data-check-yolov8n-640`

Note:

- This was only a data loading check, not a real model evaluation.
- The command used COCO-pretrained `yolov8n.pt`, so the printed class names came from COCO and the metrics were zero.
- This is expected and does not indicate a dataset problem.

## 2026-06-29 YOLOv8l 1920 Training

Goal:

- Start the first real YOLOv8l reproduction run on the local seed42 split.
- Use image size 1920 as a middle step before trying the paper's higher-resolution settings.

Command:

```text
D:\conda_envs\blueberry-yolo\Scripts\yolo.exe detect train data=C:\Users\liuqilu\Documents\science\agri-cv-lab\papers\002-blueberry-yolov8-yolov9-reproduction\configs\blueberry-local-seed42.yaml model=yolov8l.pt epochs=100 imgsz=1920 batch=1 device=0 project=D:\science-data\runs\blueberry-yolov8-yolov9-reproduction name=yolov8l-1920-e100-b1-local-seed42 workers=4 patience=100 close_mosaic=50 seed=42
```

Actual run:

- User requested stopping at epoch 20.
- Training was manually stopped after epoch 20.
- Run folder: `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\yolov8l-1920-e20-b1-local-seed42`
- Weights:
  - `weights\best.pt`
  - `weights\last.pt`

Settings:

- Model: YOLOv8l
- Dataset split: local seed42
- Image size: 1920
- Batch size: 1
- Completed epochs: 20
- Device: RTX 5060 Laptop GPU

Best validation result:

- Best epoch: 19
- Precision: 0.77062
- Recall: 0.68240
- mAP50: 0.75591
- mAP50-95: 0.46523

Last epoch result:

- Epoch: 20
- Precision: 0.83011
- Recall: 0.64287
- mAP50: 0.75025
- mAP50-95: 0.45129

Notes:

- The run was originally launched with `epochs=100`, but was stopped at epoch 20 by request.
- The local run folder was renamed from `yolov8l-1920-e100-b1-local-seed42` to `yolov8l-1920-e20-b1-local-seed42` so the folder name matches the actual completed epoch count.
- `best.pt` is expected to correspond to epoch 19 because epoch 19 had the best validation mAP.
- Counting RMSE and Blue percentage RMSE were not computed yet.

## 2026-06-29 YOLOv8l 2560 Attempt Stopped

Goal:

- Try a 20-epoch YOLOv8l run at image size 2560 to move closer to the paper's main high-resolution setting.
- Report progress every 5 epochs if the run was able to progress normally.

Command:

```text
D:\conda_envs\blueberry-yolo\Scripts\yolo.exe detect train data=C:\Users\liuqilu\Documents\science\agri-cv-lab\papers\002-blueberry-yolov8-yolov9-reproduction\configs\blueberry-local-seed42.yaml model=yolov8l.pt epochs=20 imgsz=2560 batch=1 device=0 project=D:\science-data\runs\blueberry-yolov8-yolov9-reproduction name=yolov8l-2560-e20-b1-local-seed42 workers=0 patience=20 close_mosaic=10 seed=42
```

Outcome:

- The run was manually stopped before completing epoch 1.
- No `results.csv` was produced.
- No validation metrics were available.
- No `best.pt` or `last.pt` was produced.

Local folder:

- `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\yolov8l-2560-e20-b1-local-seed42`

Files left by the interrupted run:

- `args.yaml`
- `labels.jpg`
- `train_batch0.jpg`
- `train_batch1.jpg`
- `train_batch2.jpg`
- empty `weights\` folder

Reason:

- The run used almost all available GPU memory.
- Observed GPU memory while running: about 7.75 GB used out of 8 GB.
- The machine had only about 50-60 MB free GPU memory during the attempt.
- Training did not finish the first epoch after a long wait, so the run was stopped by request.

Decision:

- Do not treat this as a valid metrics run.
- Keep it in the reproduction log as a resource-limited attempt.
- Next practical option is to use 1920 for longer training, or try an intermediate image size such as 2240 before returning to 2560.

## 2026-06-29 YOLOv8l 1920 50-Epoch Training

Goal:

- Extend the successful 1920 YOLOv8l setup from 20 epochs to 50 epochs.
- Compare whether longer training improves validation performance on the local seed42 split.

Command:

```text
D:\conda_envs\blueberry-yolo\Scripts\yolo.exe detect train data=C:\Users\liuqilu\Documents\science\agri-cv-lab\papers\002-blueberry-yolov8-yolov9-reproduction\configs\blueberry-local-seed42.yaml model=yolov8l.pt epochs=50 imgsz=1920 batch=1 device=0 project=D:\science-data\runs\blueberry-yolov8-yolov9-reproduction name=yolov8l-1920-e50-b1-local-seed42 workers=4 patience=50 close_mosaic=25 seed=42
```

Run folder:

- `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\yolov8l-1920-e50-b1-local-seed42`

Settings:

- Model: YOLOv8l
- Dataset split: local seed42
- Image size: 1920
- Batch size: 1
- Epochs: 50
- Device: RTX 5060 Laptop GPU

Best validation result:

- Best epoch: 48
- Precision: 0.86003
- Recall: 0.77750
- mAP50: 0.86768
- mAP50-95: 0.56141

Final epoch result:

- Epoch: 50
- Precision: 0.85239
- Recall: 0.77773
- mAP50: 0.85786
- mAP50-95: 0.55221

Weights:

- `weights\best.pt`
- `weights\last.pt`

Hardware notes:

- GPU was heavily used during training.
- Checked GPU temperature near the end of training: about 71-76 C, which was acceptable for this laptop run.

Comparison with 20-epoch run:

- 20-epoch best mAP50-95: 0.46523
- 50-epoch best mAP50-95: 0.56141
- Longer training clearly improved validation performance.

Remaining work:

- Run test-set evaluation with `best.pt`.
- Compute counting RMSE and Blue percentage RMSE.

## 2026-06-29 YOLOv8l 1920 50-Epoch Test Evaluation

Goal:

- Evaluate the 50-epoch run's `best.pt` on the held-out local seed42 test split.
- Make the metrics table distinguish validation results from test results.

Command:

```text
D:\conda_envs\blueberry-yolo\Scripts\yolo.exe detect val data=C:\Users\liuqilu\Documents\science\agri-cv-lab\papers\002-blueberry-yolov8-yolov9-reproduction\configs\blueberry-local-seed42.yaml model=D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\yolov8l-1920-e50-b1-local-seed42\weights\best.pt imgsz=1920 batch=1 device=0 split=test project=D:\science-data\runs\blueberry-yolov8-yolov9-reproduction name=yolov8l-1920-e50-b1-local-seed42-test workers=0
```

Run folder:

- `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\yolov8l-1920-e50-b1-local-seed42-test`

Test split:

- Images: 14
- Boxes: 1,363

Overall test result:

- Precision: 0.885
- Recall: 0.831
- mAP50: 0.897
- mAP50-95: 0.605

Per-class test result:

| Class | Images | Instances | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|---:|---:|
| Unblue | 14 | 1,056 | 0.926 | 0.820 | 0.902 | 0.623 |
| Blue | 14 | 307 | 0.843 | 0.842 | 0.891 | 0.586 |

Notes:

- This test used the `best.pt` selected from validation epoch 48.
- The test result is higher than the validation result, but the test set is small, so this should be interpreted cautiously.
- `results/metrics.md` was updated to include an explicit `Eval Split` column.
- Counting RMSE and Blue percentage RMSE still need to be computed separately.

## 2026-06-29 YOLOv8l 1920 Test Prediction and Error Analysis

Goal:

- Generate prediction images for the local seed42 test split.
- Save prediction labels for count-level inspection.
- Write the first error analysis report.

Command:

```text
D:\conda_envs\blueberry-yolo\Scripts\yolo.exe detect predict model=D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\yolov8l-1920-e50-b1-local-seed42\weights\best.pt source=D:\science-data\datasets\blueberry-dcm\yolo-local-split\images\test imgsz=1920 device=0 project=D:\science-data\runs\blueberry-yolov8-yolov9-reproduction name=yolov8l-1920-e50-b1-local-seed42-test-predict save=True save_txt=True save_conf=True conf=0.25 iou=0.7 max_det=5000
```

Outputs:

- Prediction folder: `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\yolov8l-1920-e50-b1-local-seed42-test-predict`
- Prediction labels: `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\yolov8l-1920-e50-b1-local-seed42-test-predict\labels`
- Error analysis: `results/error-analysis.md`
- Copied example figures: `results/figures/test-predictions/`

Findings:

- Ground-truth test boxes:
  - Unblue: 1,056
  - Blue: 307
  - Total: 1,363
- Predicted boxes at confidence 0.25:
  - Unblue: 970
  - Blue: 324
  - Total: 1,294
- Main pattern:
  - Unblue is under-counted.
  - Blue is slightly over-predicted.
  - Dense images show larger count gaps.

Representative images copied:

- `MSState_YL_Cropped_0030.jpg`
- `MSState_YL_Cropped_0072.jpg`
- `MSState_YL_Cropped_0028.jpg`
- `MSState_YL_Cropped_0057.jpg`
- `MSState_YL_Cropped_0037.jpg`

Next step:

- Compute counting RMSE and Blue percentage RMSE.

## 2026-06-29 Application Metrics

Goal:

- Compute the application-level metrics used by the paper:
  - Counting RMSE
  - Blue Percentage RMSE

Script:

- `scripts/compute_application_metrics.py`

Inputs:

- Ground-truth labels: `D:\science-data\datasets\blueberry-dcm\yolo-local-split\labels\test`
- Prediction labels: `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\yolov8l-1920-e50-b1-local-seed42-test-predict\labels`

Output:

- `results/application-metrics.md`

Method:

- Count ground-truth boxes per test image.
- Count predicted boxes per test image at confidence 0.25.
- Compute fruit-count error per image.
- Compute Blue percentage error per image.
- Compute RMSE across the 14 test images.

Results:

- Counting RMSE: 6.9334 berries/image
- Blue Percentage RMSE: 7.8007 percentage points

Notes:

- This follows the count-from-detections application setting.
- It does not perform one-to-one IoU matching for the application metrics.
- Detection quality is already evaluated separately by mAP.
- `results/metrics.md` was updated with these values for the e50 test row.

## 2026-06-29 Experiment Summary

Goal:

- Write a stage-level summary for the completed YOLOv8l 1920 local reproduction.

Output:

- `results/experiment-summary.md`

Summary:

- The current best run is `yolov8l-1920-e50-b1-local-seed42`.
- Test mAP50: 0.89700
- Test mAP50-95: 0.60500
- Counting RMSE: 6.9334 berries/image
- Blue Percentage RMSE: 7.8007 percentage points

Main conclusion:

- YOLOv8l at 1920 produced a usable local reproduction result.
- The 50-epoch run clearly improved over the 20-epoch run.
- The experiment is not an exact paper reproduction because the official split is unavailable and 2560/3520 settings are too heavy for the current laptop GPU.

Recommended next experiment:

- Try a smaller model comparison at 1920, such as YOLOv8m or YOLOv8s.

## 2026-06-30 YOLOv9-c Smoke Test

Goal:

- Check whether the `blueberry-yolo` conda environment can run YOLOv9-c before starting a formal experiment.

Model weight:

- The conda environment does not contain the YOLOv9-c model weight by itself.
- Downloaded official pretrained weight to `D:\science-data\weights\yolov9\yolov9-c.pt`.
- File size: 103,153,312 bytes.

Local code compatibility fixes:

- Patched local D-drive official YOLOv9 code for PyTorch 2.6+ checkpoint loading.
- `D:\science-data\code\BlueberryDetectionAndCounting\yolov9\train_dual.py`
- `D:\science-data\code\BlueberryDetectionAndCounting\yolov9\utils\general.py`
- `D:\science-data\code\BlueberryDetectionAndCounting\yolov9\models\experimental.py`
- In each case, `torch.load(...)` needs `weights_only=False` when loading trusted YOLOv9 checkpoints.

Smoke-test command setting:

- Model: YOLOv9-c
- Pretrained weight: `D:\science-data\weights\yolov9\yolov9-c.pt`
- Dataset config: `configs/blueberry-local-seed42.yaml`
- Epochs: 1
- Image size: 640
- Batch size: 1
- Device: GPU 0
- Workers: 0

Output:

- `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\smoke-yolov9c-640-e1-b1-local-seed42-final`

Result:

| Run | Split | Epochs | Image Size | Batch | Precision | Recall | mAP50 | mAP50-95 | Notes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| smoke-yolov9c-640-e1-b1-local-seed42-final | val | 1 | 640 | 1 | 0.335 | 0.485 | 0.361 | 0.209 | smoke test only |

Per-class final validation:

| Class | Images | Instances | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|---:|---:|
| Unblue | 14 | 661 | 0.463 | 0.330 | 0.380 | 0.226 |
| Blue | 14 | 298 | 0.207 | 0.641 | 0.343 | 0.192 |

Notes:

- This is not a formal reproduction result.
- It only proves that YOLOv9-c can load, train, validate, save weights, strip optimizer, and reload `best.pt` in the current environment.
- Peak GPU memory at image size 640 was about 4.06 GB.
- The official code shows an albumentations warning, but training still completed.
- A formal YOLOv9-c run at 1920 or higher will be much heavier than this smoke test.

## 2026-06-30 YOLOv9-c 1920 Smoke Test Attempt

Goal:

- Check whether YOLOv9-c can train at image size 1920 on the local laptop GPU.

Command setting:

- Model: YOLOv9-c
- Pretrained weight: `D:\science-data\weights\yolov9\yolov9-c.pt`
- Dataset config: `configs/blueberry-local-seed42.yaml`
- Epochs: 1
- Image size: 1920
- Batch size: 1
- Device: GPU 0
- Workers: 0

Output:

- `D:\science-data\runs\blueberry-yolov8-yolov9-reproduction\smoke-yolov9c-1920-e1-b1-local-seed42`

Result:

- Failed during the first epoch because of CUDA out-of-memory.
- No completed epoch metrics were produced.
- The run created partial local files such as `opt.yaml`, `hyp.yaml`, label plots, and `train_batch0.jpg`.

Error summary:

- GPU: NVIDIA GeForce RTX 5060 Laptop GPU, 8151 MiB.
- YOLOv9-c at image size 1920 reported about 12.4 GB GPU memory demand before failing.
- The available GPU memory is not enough for `YOLOv9-c / imgsz=1920 / batch=1`.

Conclusion:

- `YOLOv9-c / imgsz=1920 / batch=1` is not feasible on this laptop GPU.
- A formal YOLOv9-c 1920 experiment should not be started locally unless memory-saving changes are made.
- Lower image sizes such as 1280 or 1536 may be tested next, or YOLOv9-c can be run on a larger GPU.

## 2026-06-30 Stage Summary Update

Goal:

- Update the project summary after completing the local YOLOv8l reproduction and YOLOv9-c feasibility checks.

Output:

- `results/experiment-summary.md`

Summary:

- Marked this project as a completed first-stage local reproduction.
- Added YOLOv9-c smoke-test results.
- Added the YOLOv9-c 1920 memory-limit conclusion.
- Explained why the project can be paused before starting the next paper.

Conclusion:

- The project should be kept as a workflow template and reference.
- Future work on this paper should require either a larger GPU or a narrower optional experiment.

## 2026-11-29: record correction and first-stage close-out

Goal:

- Bring the repository records for this project in line with what was actually run.

Environment:

- No training or evaluation command was run in this step; this is a documentation-only correction.

Commands:

```text
No model or analysis command was run.
```

Config Changes:

- None. No training configuration, dataset, split, or weight was changed.

Output Folder or Generated Files:

- Updated: `README.md`, `paper-notes.md`, `results/metrics.md`, `docs/experiment-index.md`
- Added: this log entry

Results:

- No metric changed. Every number in `results/metrics.md` is one that was already recorded in this log and in `results/experiment-summary.md`.
- Provenance check against the raw run outputs: the two validation rows match epoch 19 of the 20-epoch run and epoch 48 of the 50-epoch run in the stored training `results.csv` on the D drive, and both are the best epoch of their run. The YOLOv9-c smoke-test row comes from the run console and differs from its stored `results.csv` by at most 0.002. The test row also comes from console output; that evaluation stored its curves and prediction labels but no `results.csv`, so it cannot be re-derived from a file.

Problems:

- `docs/experiment-index.md` still showed the project as `setup` with "full reproduction planned".
- `README.md` still showed the status `local split prepared`, and its run table still listed only planned runs that never happened.
- `results/metrics.md` carried three placeholder rows whose Date column said `planned`, and it did not record the YOLOv8l 2560 attempt or the two YOLOv9-c smoke tests.
- The final test evaluation saved its curves and prediction labels but no `results.csv`, so the headline test metrics cannot be re-derived from a stored file.

Fixes:

- Set the status to `done` with the first-stage scope stated, replaced the planned-run table with the actual run list, marked the three unexecuted paper settings as `not run` with the reason in the notes column, and added the three resource-limited attempt rows.
- Recorded the provenance of every row in `results/metrics.md` so that the file-backed numbers and the console-only numbers are distinguishable. No missing `results.csv` was reconstructed, because the original test evaluation never produced one.

Conclusion:

- The repository now reports what this project actually produced, and the gap between the paper settings and the local hardware limits is explicit.

Next Step:

- Keep this project as a workflow reference. Further work on this paper needs either a larger GPU or a narrower optional experiment.
