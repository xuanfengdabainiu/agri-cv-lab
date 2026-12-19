import csv
import os
import sys
import time

import numpy as np
import pandas as pd
import torch
from sklearn.model_selection import KFold
from torch.utils.data import DataLoader, TensorDataset

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_DIR = os.path.join(PROJECT_DIR, "source")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SOURCE_DIR)
sys.path.insert(0, SCRIPT_DIR)

from data_loader import load_data, snp_to_matrix
from evaluate import metrics_sklearn
from ablation_models import build_model


EPOCHS = int(os.environ.get("PCAGP_EPOCHS", "200"))
LR = float(os.environ.get("PCAGP_LR", "0.0001"))
BATCH_SIZE = int(os.environ.get("PCAGP_BATCH_SIZE", "32"))
SEED = int(os.environ.get("PCAGP_SEED", "2023"))
SPLIT_SEED = int(os.environ.get("PCAGP_SPLIT_SEED", str(SEED)))
RUN_DIR = os.environ.get("PCAGP_RUN_DIR", r"D:\science-data\runs\pcagp\formal-002-5fold-e200")
MODEL_VARIANT = os.environ.get("PCAGP_VARIANT", "pcagp")
CHECKPOINT_DIR = os.path.join(RUN_DIR, "checkpoints")
PROGRESS_FILE = os.path.join(RUN_DIR, "progress.csv")
FOLD_RESULTS_FILE = os.path.join(RUN_DIR, "fold-results.csv")


def set_seed(seed):
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def append_csv(path, header, row):
    exists = os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=header)
        if not exists:
            writer.writeheader()
        writer.writerow(row)
        handle.flush()


def read_completed_folds():
    if not os.path.exists(FOLD_RESULTS_FILE):
        return {}
    return {
        int(row["fold"]): row
        for row in csv.DictReader(open(FOLD_RESULTS_FILE, encoding="utf-8"))
    }


def main():
    set_seed(SEED)
    os.makedirs(RUN_DIR, exist_ok=True)
    os.makedirs(CHECKPOINT_DIR, exist_ok=True)
    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
    X, Y = load_data()
    kfold = KFold(n_splits=5, shuffle=True, random_state=SPLIT_SEED)
    loss_func = torch.nn.HuberLoss()
    completed = read_completed_folds()
    start_time = time.time()

    for fold, (train_idx, test_idx) in enumerate(kfold.split(X), start=1):
        if fold in completed:
            print(f"Fold {fold}/5 already complete; skipping", flush=True)
            continue

        print(f"Fold {fold}/5", flush=True)
        x_train = snp_to_matrix(torch.from_numpy(X[train_idx].astype(np.float32)))
        x_test = snp_to_matrix(torch.from_numpy(X[test_idx].astype(np.float32)))
        y_train = torch.from_numpy(Y[train_idx].astype(np.float32)).unsqueeze(1)
        y_test = torch.from_numpy(Y[test_idx].astype(np.float32)).unsqueeze(1)
        loader = DataLoader(
            TensorDataset(x_train, y_train),
            batch_size=BATCH_SIZE,
            shuffle=True,
            num_workers=0,
        )
        model = build_model(MODEL_VARIANT, x_train.shape[2], x_train.shape[3]).to(device)
        optimizer = torch.optim.Adam(model.parameters(), lr=LR, weight_decay=1e-4)
        checkpoint_path = os.path.join(CHECKPOINT_DIR, f"fold{fold}-last.pt")
        best_path = os.path.join(CHECKPOINT_DIR, f"fold{fold}-best.pt")
        best_r = -np.inf
        best_mse = np.nan
        start_epoch = 1

        if os.path.exists(checkpoint_path):
            checkpoint = torch.load(checkpoint_path, map_location=device, weights_only=False)
            model.load_state_dict(checkpoint["model"])
            optimizer.load_state_dict(checkpoint["optimizer"])
            best_r = checkpoint["best_r"]
            best_mse = checkpoint["best_mse"]
            start_epoch = checkpoint["epoch"] + 1
            print(f"Resuming Fold {fold} at epoch {start_epoch}", flush=True)

        for epoch in range(start_epoch, EPOCHS + 1):
            model.train()
            losses = []
            for batch_x, batch_y in loader:
                batch_x, batch_y = batch_x.to(device), batch_y.to(device)
                pred = model(batch_x)
                loss = loss_func(pred.squeeze(), batch_y.squeeze())
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()
                losses.append(loss.item())

            model.eval()
            with torch.no_grad():
                pred = model(x_test.to(device)).cpu().numpy()
            r, mse = metrics_sklearn(y_test.numpy(), pred)
            train_loss = float(np.mean(losses))
            append_csv(
                PROGRESS_FILE,
                ["fold", "epoch", "train_loss", "pcc", "mse"],
                {"fold": fold, "epoch": epoch, "train_loss": train_loss, "pcc": r, "mse": mse},
            )
            print(
                f"Fold {fold}/5 epoch={epoch}/{EPOCHS} loss={train_loss:.6f} PCC={r:.4f} MSE={mse:.6f}",
                flush=True,
            )
            if r > best_r:
                best_r, best_mse = r, mse
                torch.save({"model": model.state_dict(), "epoch": epoch, "pcc": r, "mse": mse}, best_path)
            torch.save(
                {
                    "model": model.state_dict(),
                    "optimizer": optimizer.state_dict(),
                    "epoch": epoch,
                    "best_r": best_r,
                    "best_mse": best_mse,
                },
                checkpoint_path,
            )

        append_csv(
            FOLD_RESULTS_FILE,
            ["fold", "best_pcc", "best_mse"],
            {"fold": fold, "best_pcc": best_r, "best_mse": best_mse},
        )
        completed[fold] = {"fold": fold, "best_pcc": best_r, "best_mse": best_mse}
        del model, x_train, x_test, y_train, y_test
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    if len(completed) == 5:
        result = pd.DataFrame(list(completed.values()))
        result = result.astype({"fold": int, "best_pcc": float, "best_mse": float})
        result.loc[len(result)] = {
            "fold": 0,
            "best_pcc": result["best_pcc"].mean(),
            "best_mse": result["best_mse"].mean(),
        }
        result.to_csv(os.path.join(RUN_DIR, "metrics.csv"), index=False)
        print("TRAINING_COMPLETE", flush=True)
        print(result.to_string(index=False), flush=True)
    else:
        print(f"TRAINING_INCOMPLETE completed_folds={len(completed)}/5", flush=True)
    print(f"elapsed_seconds={time.time() - start_time:.1f}", flush=True)


if __name__ == "__main__":
    main()
