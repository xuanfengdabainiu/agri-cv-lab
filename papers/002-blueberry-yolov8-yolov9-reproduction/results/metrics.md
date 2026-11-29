# Metrics

`Eval Split` matters:

- `val`: validation split used during training to select `best.pt`.
- `test`: held-out split used after training for final evaluation.

Paper reference values, from `paper-notes.md`:

- YOLOv8l at 3520 reaches nearly 93% mAP@50.
- The paper reports about 10.4 fruit counting RMSE and 3.62% ripe fruit percentage RMSE.

Those values come from the official split and a higher image size, so they are not directly comparable to the local rows below.

Provenance of the local rows:

- Both validation rows are reproducible from the stored training `results.csv` on the D drive: epoch 19 of `yolov8l-1920-e20-b1-local-seed42` and epoch 48 of `yolov8l-1920-e50-b1-local-seed42`. Both epochs are also the best epoch of their run.
- The YOLOv9-c smoke-test row comes from the run console output. Its stored `results.csv` reports the same metrics at higher precision and differs by at most 0.002.
- The test row comes from the console output of the `split=test` evaluation. That run stored its curves and prediction labels but no `results.csv`, so the test metrics cannot be re-derived from a stored file. The recorded values are the ones that run printed.

| Run | Date | Model | Eval Split | Dataset Split | Epochs | Image Size | Precision | Recall | mAP50 | mAP50-95 | Counting RMSE | Blue Percentage RMSE | Notes |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| reproduce-yolov8l-2560 | not run | YOLOv8l | test | official | - | 2560 | - | - | - | - | - | - | paper main setting; not run locally, the 2560 attempt was stopped before epoch 1 because of GPU memory pressure |
| reproduce-yolov9c-2560 | not run | YOLOv9-c | test | official | - | 2560 | - | - | - | - | - | - | paper main setting; not run locally, YOLOv9-c at 1920 already needs about 12.4 GB on an 8 GB GPU |
| reproduce-yolov8l-3520 | not run | YOLOv8l | test | official | - | 3520 | - | - | - | - | - | - | highest-resolution paper setting; not attempted locally, it exceeds the available GPU memory |
| yolov8l-1920-e20-b1-local-seed42 | 2026-06-29 | YOLOv8l | val | local seed42 | 20 | 1920 | 0.77062 | 0.68240 | 0.75591 | 0.46523 | - | - | best epoch 19; training manually stopped after epoch 20 |
| yolov8l-1920-e50-b1-local-seed42 | 2026-06-29 | YOLOv8l | val | local seed42 | 50 | 1920 | 0.86003 | 0.77750 | 0.86768 | 0.56141 | - | - | best epoch 48 |
| yolov8l-1920-e50-b1-local-seed42 | 2026-06-29 | YOLOv8l | test | local seed42 | 50 | 1920 | 0.88500 | 0.83100 | 0.89700 | 0.60500 | 6.9334 | 7.8007 | evaluated with best.pt from epoch 48 |
| yolov8l-2560-e20-b1-local-seed42 | not run | YOLOv8l | - | local seed42 | 20 | 2560 | - | - | - | - | - | - | resource-limited attempt; stopped before epoch 1, about 7.75 GB of 8 GB in use, no best.pt and no results.csv produced |
| smoke-yolov9c-640-e1-b1-local-seed42-final | 2026-06-30 | YOLOv9-c | val | local seed42 | 1 | 640 | 0.335 | 0.485 | 0.361 | 0.209 | - | - | smoke test only; confirms YOLOv9-c trains, saves, and reloads in this environment; peak GPU memory about 4.06 GB |
| smoke-yolov9c-1920-e1-b1-local-seed42 | not run | YOLOv9-c | - | local seed42 | 1 | 1920 | - | - | - | - | - | - | CUDA out of memory during the first epoch; needed about 12.4 GB on an 8 GB GPU |
