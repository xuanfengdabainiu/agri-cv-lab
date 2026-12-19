import argparse
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.linalg import eigh
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import KFold


ALPHAS = np.array([0.0001, 0.001, 0.01, 0.1, 1.0, 10.0])


def ridge_predictions(kernel, y, train, test, alphas):
    # Center using training samples only; the target mean is the intercept.
    k = kernel[np.ix_(train, train)].astype(np.float64)
    cross = kernel[np.ix_(test, train)].astype(np.float64)
    means = k.mean(axis=0)
    overall = means.mean()
    cross = cross - cross.mean(axis=1, keepdims=True) - means + overall
    k = k - means[:, None] - means[None, :] + overall
    values, vectors = eigh(k)
    values = np.maximum(values, 0)
    target = y[train] - y[train].mean()
    coefficients = (vectors.T @ target)[:, None] / (values[:, None] + alphas)
    return (cross @ vectors) @ coefficients + y[train].mean()


def pcc(y, pred):
    return float(np.corrcoef(y, pred)[0, 1])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-dir', type=Path, required=True)
    parser.add_argument('--run-dir', type=Path, required=True)
    args = parser.parse_args()
    args.run_dir.mkdir(parents=True, exist_ok=False)
    start = time.time()
    x = pd.read_csv(args.data_dir / '2000gene.csv', dtype=np.float32).to_numpy()
    y = pd.read_csv(args.data_dir / '2000_2_phe.csv')['testw'].to_numpy(dtype=np.float64)
    if x.shape != (2000, 33709) or y.shape != (2000,) or not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError('Unexpected input shape or non-finite data')
    # A linear kernel avoids fitting a 33,709-dimensional primal system.
    kernel = x @ x.T / x.shape[1]
    del x
    outer = KFold(n_splits=5, shuffle=True, random_state=2023)
    rows, predictions, tuning = [], [], []
    for fold, (train, test) in enumerate(outer.split(y), 1):
        losses = []
        inner = KFold(n_splits=3, shuffle=True, random_state=2023)
        for inner_train, inner_val in inner.split(train):
            t, v = train[inner_train], train[inner_val]
            pred = ridge_predictions(kernel, y, t, v, ALPHAS)
            losses.append(np.mean((pred - y[v, None]) ** 2, axis=0))
        scores = np.mean(losses, axis=0)
        alpha = float(ALPHAS[np.argmin(scores)])
        for a, score in zip(ALPHAS, scores):
            tuning.append(dict(fold=fold, alpha=float(a), inner_mse=float(score)))
        pred = ridge_predictions(kernel, y, train, test, np.array([alpha]))[:, 0]
        scale = float(np.ptp(y[train]))
        mse = mean_squared_error(y[test], pred)
        rows.append(dict(fold=fold, alpha=alpha, pcc=pcc(y[test], pred), mse=mse / scale**2, raw_mse=mse))
        predictions.extend(dict(fold=fold, row_index=int(i), observed=float(y[i]), predicted=float(p)) for i, p in zip(test, pred))
        pd.DataFrame(rows).to_csv(args.run_dir / 'fold-results.csv', index=False)
        print(rows[-1], flush=True)
    table = pd.DataFrame(rows)
    pd.DataFrame(predictions).to_csv(args.run_dir / 'predictions.csv', index=False)
    pd.DataFrame(tuning).to_csv(args.run_dir / 'inner-tuning.csv', index=False)
    summary = {key: float(table[key].mean()) for key in ['pcc', 'mse', 'raw_mse']}
    summary['elapsed_seconds'] = time.time() - start
    (args.run_dir / 'metrics.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(summary, flush=True)


if __name__ == '__main__':
    main()
