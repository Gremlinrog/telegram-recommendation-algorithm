"""Reproduce the fitted weights and fictional-account sensitivity table."""
import json

import pandas as pd

from feed import recommend
from rank import ROOT, MODELS, design, estimator, evaluate

if __name__ == "__main__":
    panel = pd.read_csv(ROOT / "data/hour.csv")
    validation = evaluate(panel)
    results = {}
    for name in ("age_length", "full"):
        features = MODELS[name]
        model = estimator().fit(design(panel, features), panel.outcome)
        scale = model.named_steps["standardscaler"]
        fit = model.named_steps["logisticregression"]
        results[name] = dict(intercept=float(fit.intercept_[0]),
                             weights=dict(zip(features, fit.coef_[0])),
                             means=dict(zip(features, scale.mean_)),
                             scales=dict(zip(features, scale.scale_)),
                             imputation=dict(zip(features, model.named_steps["simpleimputer"].statistics_)),
                             channel_holdout=validation[name])
    scenario = json.loads((ROOT / "experiments/feed-demo.json").read_text())
    sweep = {}
    for weight in (0, 0.02, 0.05, 0.10, 0.20):
        sweep[weight] = {}
        for account, profile in scenario["accounts"].items():
            feed = recommend(profile, scenario["posts"], scenario["channel_topics"], panel, 5,
                             topic_weight=weight)
            sweep[weight][account] = [row["post"] for row in feed]
    print(json.dumps(dict(models=results, demo_top_five=sweep), indent=2))
