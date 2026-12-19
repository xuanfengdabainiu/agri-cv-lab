import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from sklearn.model_selection import KFold, train_test_split
from torch.utils.data import DataLoader, TensorDataset

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'source'))
from data_loader import snp_to_matrix
from model import PCAGP
from formal_train_resume import append_csv, set_seed


def predict(model, x, device):
    model.eval()
    with torch.no_grad():
        return np.concatenate([model(batch.to(device)).cpu().numpy().ravel() for batch in x.split(32)])


def train(x, y, indices, epochs, device, fold, phase, run, validation=None):
    set_seed(2023)
    lower, span = float(y[indices].min()), float(np.ptp(y[indices]))
    if span <= 0:
        raise ValueError('Constant training target')
    target = torch.tensor((y[indices] - lower) / span, dtype=torch.float32)
    loader = DataLoader(TensorDataset(x[indices], target), batch_size=32, shuffle=True)
    model = PCAGP(x.shape[2], x.shape[3]).to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=0.00009, weight_decay=1e-4)
    loss_fn = torch.nn.HuberLoss()
    best_epoch, best_score = 1, -np.inf
    for epoch in range(1, epochs + 1):
        model.train()
        losses = []
        for features, labels in loader:
            optimizer.zero_grad()
            loss = loss_fn(model(features.to(device)).ravel(), labels.to(device))
            loss.backward()
            optimizer.step()
            losses.append(float(loss.item()))
        score = None
        if validation is not None:
            pred = predict(model, x[validation], device)
            score = float(np.corrcoef(y[validation], pred)[0, 1])
            if np.isfinite(score) and score > best_score:
                best_epoch, best_score = epoch, score
        append_csv(run / 'progress.csv', ['fold', 'phase', 'epoch', 'target_epochs', 'loss', 'val_pcc'],
                   dict(fold=fold, phase=phase, epoch=epoch, target_epochs=epochs,
                        loss=float(np.mean(losses)), val_pcc=score))
        if epoch % 50 == 0 or epoch == epochs:
            print(f'fold={fold} phase={phase} epoch={epoch}/{epochs} val_pcc={score}', flush=True)
    if validation is not None and not np.isfinite(best_score):
        raise ValueError('No finite validation PCC')
    return model, lower, span, best_epoch, best_score


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-dir', type=Path, required=True)
    parser.add_argument('--run-dir', type=Path, required=True)
    parser.add_argument('--epochs', type=int, default=150)
    args = parser.parse_args()
    args.run_dir.mkdir(parents=True, exist_ok=False)
    (args.run_dir / 'checkpoints').mkdir()
    start = time.time()
    if not torch.cuda.is_available():
        raise RuntimeError('CUDA required for this run')
    device = torch.device('cuda:0')
    raw = pd.read_csv(args.data_dir / '2000gene.csv', dtype=np.float32).to_numpy()
    y = pd.read_csv(args.data_dir / '2000_2_phe.csv')['testw'].to_numpy(dtype=np.float64)
    if raw.shape != (2000, 33709) or y.shape != (2000,) or not np.isfinite(raw).all() or not np.isfinite(y).all():
        raise ValueError('Unexpected input shape or non-finite data')
    x = snp_to_matrix(torch.from_numpy(raw))
    del raw
    rows, predictions = [], []
    for fold, (outer_train, test) in enumerate(KFold(5, shuffle=True, random_state=2023).split(y), 1):
        inner, val = train_test_split(outer_train, test_size=0.2, random_state=2023)
        assert len(set(inner) & set(val)) == len(set(outer_train) & set(test)) == 0
        model, _, _, best_epoch, best_score = train(x, y, inner, args.epochs, device, fold, 'select', args.run_dir, val)
        del model
        model, lower, span, _, _ = train(x, y, outer_train, best_epoch, device, fold, 'refit', args.run_dir)
        prediction = predict(model, x[test], device) * span + lower
        raw_mse = float(np.mean((prediction - y[test]) ** 2))
        row = dict(fold=fold, best_epoch=best_epoch, val_pcc=best_score,
                   pcc=float(np.corrcoef(y[test], prediction)[0, 1]), mse=raw_mse / span**2, raw_mse=raw_mse)
        rows.append(row)
        predictions.extend(dict(fold=fold, row_index=int(i), observed=float(y[i]), predicted=float(p)) for i, p in zip(test, prediction))
        torch.save(dict(model=model.state_dict(), epoch=best_epoch, target_min=lower, target_range=span), args.run_dir / 'checkpoints' / f'fold{fold}.pt')
        pd.DataFrame(rows).to_csv(args.run_dir / 'fold-results.csv', index=False)
        pd.DataFrame(predictions).to_csv(args.run_dir / 'predictions.csv', index=False)
        print(row, flush=True)
        del model
        torch.cuda.empty_cache()
    table = pd.DataFrame(rows)
    summary = {key: float(table[key].mean()) for key in ['pcc', 'mse', 'raw_mse']}
    summary['elapsed_seconds'] = time.time() - start
    (args.run_dir / 'metrics.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(summary, flush=True)


if __name__ == '__main__':
    main()
