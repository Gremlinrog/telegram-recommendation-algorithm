"""Refit the research models on the released panel and score unseen candidates."""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
MODELS = {
    "age": ["age_at_start_hours"],
    "length": ["chars"],
    "age_length": ["age_at_start_hours", "chars"],
    "full": ["age_at_start_hours", "chars", "fr_pct", "rr_pct", "photo"],
}


def design(frame, columns):
    matrix = frame[columns].apply(pd.to_numeric, errors="raise").copy()
    if (matrix < 0).any().any() or np.isinf(matrix.to_numpy()).any():
        raise ValueError("Counts, age and engagement rates must be finite and nonnegative.")
    for name in columns:
        if name == "photo":
            if not matrix[name].isin([0, 1]).all():
                raise ValueError("photo must be 0 or 1")
        else:
            if name in ("chars", "age_at_start_hours") and matrix[name].isna().any():
                raise ValueError(f"{name} must be present")
            matrix[name] = np.log1p(matrix[name])
    return matrix


def estimator():
    return make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                         LogisticRegression(C=1.0, max_iter=1000))


def evaluate(panel):
    if panel.groupby("channel_id").fold.nunique().max() != 1:
        raise ValueError("A channel occurs in multiple test folds.")
    results = {}
    for name, columns in MODELS.items():
        x = design(panel, columns)
        y = panel.outcome
        scores = pd.Series(index=panel.index, dtype=float)
        selected = []
        for fold in sorted(panel.fold.unique()):
            test = panel.fold == fold
            model = estimator().fit(x.loc[~test], y.loc[~test])
            scores.loc[test] = model.predict_proba(x.loc[test])[:, 1]
            count = int(np.ceil(test.sum() * 0.1))
            selected.extend(scores.loc[test].nlargest(count).index)
        results[name] = {
            "roc_auc": float(roc_auc_score(y, scores)),
            "average_precision": float(average_precision_score(y, scores)),
            "brier": float(brier_score_loss(y, scores)),
            "top_decile_hits": int(y.loc[selected].sum()),
            "top_decile_posts": len(selected),
        }
        if name in ("age_length", "full"):
            np.testing.assert_allclose(scores, panel["score_" + name], atol=1e-6, rtol=0)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--score", type=Path, help="Candidate CSV; writes a ranked CSV to stdout.")
    parser.add_argument("--model", choices=MODELS, default="age_length")
    args = parser.parse_args()
    panel = pd.read_csv(ROOT / "data/hour.csv")
    if args.score is None:
        print(json.dumps(evaluate(panel), indent=2))
        return
    candidates = pd.read_csv(args.score)
    columns = MODELS[args.model]
    model = estimator().fit(design(panel, columns), panel.outcome)
    candidates["study_score"] = model.predict_proba(design(candidates, columns))[:, 1]
    print(candidates.sort_values("study_score", ascending=False).to_csv(index=False), end="")


if __name__ == "__main__":
    main()
