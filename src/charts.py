"""Generate the English research figures directly from the released tables."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "charts"
BG, TEXT, MUTED, ACCENT, GRAY = "#202020", "#f6f5f2", "#c5c2be", "#ed735a", "#aaa6a0"


def plot(name, title, caption, labels, values, emphasis, footer, decimals=1):
    height = max(4.6, 2.4 + len(labels) * 0.43)
    fig, axis = plt.subplots(figsize=(10.8, height), facecolor=BG)
    fig.subplots_adjust(left=0.36, right=0.92, bottom=0.16, top=0.76)
    axis.set_facecolor(BG)
    positions = np.arange(len(labels))
    axis.barh(positions, values, height=0.54,
              color=[ACCENT if i in emphasis else GRAY for i in positions])
    axis.set_yticks(positions, labels, color=TEXT, fontsize=11)
    axis.invert_yaxis()
    axis.set_xlim(0, max(values) * 1.24)
    axis.set_xticks([])
    axis.spines[:].set_visible(False)
    axis.tick_params(length=0, pad=8)
    for i, v in enumerate(values):
        axis.text(v + max(values) * 0.025, i, f"{v:.{decimals}f}%", va="center", color=TEXT, fontsize=12)
    fig.text(0.045, 0.925, title, color=TEXT, fontsize=21, weight="bold")
    fig.text(0.045, 0.84, caption, color=MUTED, fontsize=12)
    fig.text(0.045, 0.055, footer, color=MUTED, fontsize=10)
    fig.savefig(OUT / f"{name}.png", dpi=150, metadata={"Software": "Gremlin Research"})
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    data = ROOT / "data"
    feed = pd.read_csv(data / "recommendations.csv")
    panel = pd.read_csv(data / "hour.csv")
    lengths = pd.cut(panel.chars, [-1, 39, 280, 1000, np.inf],
                     labels=["0–39", "40–280", "281–1,000", "1,001+"])
    rates = panel.groupby(lengths, observed=False).outcome.mean() * 100
    plot("post-length", "Which posts appeared in the next hour?",
         "Share observed by either account, within each character-count band",
         rates.index, rates.to_numpy(), {2}, "873 posts from 60 channels  /  56 observed in the following hour")
    reviewed = feed.dropna(subset=["hook_weight"])
    hooks = reviewed.groupby("hook").hook_weight.sum().sort_values(ascending=False)
    plot("openings", "How recommended posts open",
         "Estimated share of each primary opening, using the manual-review weights",
         hooks.index, hooks.to_numpy() * 100 / hooks.sum(), {0},
         "360 reviewed openings  /  estimates for 4,259 unique posts")
    labels, rates = [], []
    for name, group in [("All lengths", panel), ("281–1,000 characters", panel[panel.chars.between(281, 1000)])]:
        for present in [1, 0]:
            labels.append(f"{name} · {'link' if present else 'no link'}")
            rates.append(100 * group.loc[group.link == present, "outcome"].mean())
    plot("links", "The link comparison changes with length", "Share observed in the next hour",
         labels, rates, {0, 2}, "Identical time window and accounts across groups")
    sizes = feed.dropna(subset=["subscribers"]).drop_duplicates("channel_id").subscribers
    bins = pd.cut(sizes, [0,1000,5000,10000,50000,100000,np.inf], right=False,
                  labels=["Under 1,000", "1,000–4,999", "5,000–9,999",
                          "10,000–49,999", "50,000–99,999", "100,000+"])
    shares = bins.value_counts(sort=False, normalize=True) * 100
    plot("channel-size", "Audience size of recommended channels",
         "Each channel with a measured subscriber count receives equal weight",
         shares.index, shares.to_numpy(), {0}, "Size known for 1,422 of 2,607 channels  /  median 8,173.5 subscribers")

    age_band = pd.cut(feed.age_hours, [0, 6, 12, 24, 48, np.inf], right=False,
                      labels=["Under 6 hours", "6 to <12 hours", "12 to <24 hours",
                              "24 to <48 hours", "48 hours or more"])
    ages = age_band.value_counts(sort=False, normalize=True) * 100
    plot("post-age", "How old were posts when first observed?",
         "Time from publication to the first recorded feed appearance",
         ages.index, ages.to_numpy(), {0}, "4,259 unique posts  /  median 5.04 hours")
    pairs = pd.read_csv(data / "matched.csv")
    labels, medians = [], []
    for field, caption in [("fr", "Forwards/views"), ("rr", "Reactions/views")]:
        complete = pairs[[field + "_case", field + "_control"]].dropna()
        for side, label in [("case", "observed later"), ("control", "control")]:
            labels.append(f"{caption} · {label}")
            medians.append(complete[field + "_" + side].median())
    plot("matched-engagement", "Engagement before a feed appearance",
         "Median percentage of views at the same history scan in each pair",
         labels, medians, {0, 2}, "25 pairs with forward counts  /  20 pairs with reaction counts", decimals=2)


if __name__ == "__main__":
    main()
