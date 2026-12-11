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
sys.path.insert(0, SOURCE_DIR)

from data_loader import load_data, snp_to_matrix
from evaluate import metrics_sklearn
from model import PCAGP


EPOCHS = int(os.environ.get("PCAGP_EPOCHS", "2"))
BATCH_SIZE = int(os.environ.get("PCAGP_BATCH_SIZE", "32"))
SEED = int(os.environ.get("PCAGP_SEED", "2023"))
RUN_DIR = os.environ.get("PCAGP_RUN_DIR", r"D:\science-data\runs\pcagp\pilot-5fold-e2")


def set_seed(seed):
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def main():
    set_seed(SEED)
    os.makedirs(RUN_DIR, exist_ok=True)
    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
    X, Y = load_data()
    kfold = KFold(n_splits=5, shuffle=True, random_state=SEED)
    loss_func = torch.nn.HuberLoss()
    rows = []
    start_time = time.time()

    for fold, (train_idx, test_idx) in enumerate(kfold.split(X), start=1):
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
        model = PCAGP(x_train.shape[2], x_train.shape[3]).to(device)
        optimizer = torch.optim.Adam(model.parameters(), lr=0.0001, weight_decay=1e-4)
        best_r = -np.inf
        best_mse = np.nan

        for epoch in range(1, EPOCHS + 1):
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
            print(
                f"  epoch={epoch} loss={np.mean(losses):.6f} PCC={r:.4f} MSE={mse:.6f}",
                flush=True,
            )
            if r > best_r:
                best_r, best_mse = r, mse

        rows.append({"fold": fold, "best_pcc": best_r, "best_mse": best_mse})
        del model, x_train, x_test, y_train, y_test
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    result = pd.DataFrame(rows)
    result.loc[len(result)] = {
        "fold": "mean",
        "best_pcc": result["best_pcc"].mean(),
        "best_mse": result["best_mse"].mean(),
    }
    result.to_csv(os.path.join(RUN_DIR, "metrics.csv"), index=False)
    print(result.to_string(index=False), flush=True)
    print(f"elapsed_seconds={time.time() - start_time:.1f}", flush=True)
    print(f"saved={os.path.join(RUN_DIR, 'metrics.csv')}", flush=True)


if __name__ == "__main__":
    main()
