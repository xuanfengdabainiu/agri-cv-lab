import argparse
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import KFold
from xgboost import XGBRegressor


DEPTHS = [3, 5]


def build_model(trees, depth, jobs):
    return XGBRegressor(n_estimators=trees, max_depth=depth, learning_rate=0.05,
                        subsample=0.8, colsample_bytree=0.05, max_bin=16,
                        tree_method='hist', objective='reg:squarederror',
                        random_state=2023, n_jobs=jobs)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-dir', type=Path, required=True)
    parser.add_argument('--run-dir', type=Path, required=True)
    parser.add_argument('--trees', type=int, default=100)
    parser.add_argument('--jobs', type=int, default=8)
    parser.add_argument('--pilot', action='store_true')
    args = parser.parse_args()
    args.run_dir.mkdir(parents=True, exist_ok=False)
    start = time.time()
    x = pd.read_csv(args.data_dir / '2000gene.csv', dtype=np.float32).to_numpy()
    y = pd.read_csv(args.data_dir / '2000_2_phe.csv')['testw'].to_numpy(dtype=np.float64)
    if x.shape != (2000, 33709) or y.shape != (2000,) or not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError('Unexpected input shape or non-finite data')
    rows, predictions, tuning = [], [], []
    for fold, (train, test) in enumerate(KFold(5, shuffle=True, random_state=2023).split(y), 1):
        scores = []
        for depth in DEPTHS:
            losses = []
            for it, iv in KFold(3, shuffle=True, random_state=2023).split(train):
                t, v = train[it], train[iv]
                tick = time.time()
                model = build_model(args.trees, depth, args.jobs).fit(x[t], y[t])
                losses.append(mean_squared_error(y[v], model.predict(x[v])))
                print(f'fold={fold} depth={depth} inner={len(losses)} seconds={time.time()-tick:.1f}', flush=True)
                if args.pilot:
                    break
            scores.append(float(np.mean(losses)))
            tuning.append(dict(fold=fold, max_depth=depth, inner_mse=scores[-1]))
        pd.DataFrame(tuning).to_csv(args.run_dir / 'inner-tuning.csv', index=False)
        if args.pilot:
            print('PILOT_COMPLETE (no outer evaluation)', flush=True)
            return
        depth = DEPTHS[int(np.argmin(scores))]
        model = build_model(args.trees, depth, args.jobs).fit(x[train], y[train])
        pred = model.predict(x[test])
        raw_mse = float(mean_squared_error(y[test], pred))
        rows.append(dict(fold=fold, max_depth=depth, pcc=float(np.corrcoef(y[test], pred)[0, 1]),
                         mse=raw_mse / float(np.ptp(y[train]))**2, raw_mse=raw_mse))
        predictions.extend(dict(fold=fold, row_index=int(i), observed=float(y[i]), predicted=float(p)) for i, p in zip(test, pred))
        pd.DataFrame(rows).to_csv(args.run_dir / 'fold-results.csv', index=False)
        pd.DataFrame(predictions).to_csv(args.run_dir / 'predictions.csv', index=False)
        print(rows[-1], flush=True)
    table = pd.DataFrame(rows)
    summary = {key: float(table[key].mean()) for key in ['pcc', 'mse', 'raw_mse']}
    summary['elapsed_seconds'] = time.time() - start
    (args.run_dir / 'metrics.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(summary, flush=True)


if __name__ == '__main__':
    main()
