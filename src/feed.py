"""Simulate personalized discovery over a supplied pool of public posts."""
import argparse
import json
from collections import Counter
from pathlib import Path

import pandas as pd

from rank import MODELS, ROOT, design, estimator

TOPIC_BONUS = 0.10
CHANNEL_LIMIT = 2


def recommend(account, posts, channel_topics, panel, limit):
    interests = set(account["interests"])
    for channel in account["subscriptions"]:
        interests.update(channel_topics[channel])

    seen = set(account["seen"])
    candidates = []
    ids = set()
    for post in posts:
        if post["id"] in ids:
            raise ValueError(f"Duplicate post ID: {post['id']}")
        ids.add(post["id"])
        if post["id"] not in seen and post["channel"] not in account["muted"]:
            candidates.append(post)
    if not candidates or limit == 0:
        return []

    columns = MODELS["age_length"]
    model = estimator().fit(design(panel, columns), panel.outcome)
    base = model.predict_proba(design(pd.DataFrame(candidates), columns))[:, 1]
    ranked = []
    for post, study_score in zip(candidates, base):
        matches = sorted(interests.intersection(post["topics"]))
        bonus = TOPIC_BONUS if matches else 0
        ranked.append(dict(post=post["id"], title=post["title"], channel=post["channel"],
                           subscribed=post["channel"] in account["subscriptions"],
                           matched_topics=matches, study_score=float(study_score),
                           topic_bonus=bonus, score=float(study_score) + bonus))

    feed = []
    per_channel = Counter()
    for row in sorted(ranked, key=lambda x: (-x["score"], x["post"])):
        if per_channel[row["channel"]] >= CHANNEL_LIMIT:
            continue
        per_channel[row["channel"]] += 1
        feed.append(row)
        if len(feed) == limit:
            break
    return feed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "experiments/feed-demo.json")
    parser.add_argument("--account", default="reader-a")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    scenario = json.loads(args.input.read_text())
    if args.limit < 0 or args.account not in scenario["accounts"]:
        parser.error("Choose an account from the input file and a nonnegative limit.")
    result = recommend(scenario["accounts"][args.account], scenario["posts"],
                       scenario["channel_topics"], pd.read_csv(ROOT / "data/hour.csv"), args.limit)
    print(json.dumps(result, indent=2))
