"""Simulate personalized discovery over a supplied pool of public posts."""
import argparse
import math
import json
from collections import Counter
from pathlib import Path

import pandas as pd

from retrieval import Catalog
from rank import MODELS, ROOT, design, estimator

TOPIC_BONUS = 0.10
CHANNEL_LIMIT = 2


def recommend(account, posts, channel_topics, panel, limit, *, trace=False, route_budget=50, topic_weight=TOPIC_BONUS):
    if not math.isfinite(topic_weight) or topic_weight < 0:
        raise ValueError("Topic weight must be finite and nonnegative.")
    interests = set(account["interests"])
    for channel in account["subscriptions"]:
        interests.update(channel_topics[channel])

    decisions = {}
    seen = set(account["seen"])
    if route_budget < 1:
        raise ValueError("The per-route candidate budget must be positive.")
    catalog = Catalog(posts)
    sources = catalog.retrieve(account["subscriptions"], interests, seen, set(account["muted"]), route_budget)
    candidates = [catalog.by_id[key] for key in sources]
    if trace:
        for key, post in catalog.by_id.items():
            if key not in sources:
                status = "outside retrieval budget"
                if key in seen:
                    status = "seen"
                elif post["channel"] in account["muted"]:
                    status = "muted"
                decisions[key] = {"status": status}
    if not candidates or limit == 0:
        return ([], decisions) if trace else []

    columns = MODELS["age_length"]
    model = estimator().fit(design(panel, columns), panel.outcome)
    base = model.predict_proba(design(pd.DataFrame(candidates), columns))[:, 1]
    ranked = []
    for post, study_score in zip(candidates, base):
        matches = sorted(interests.intersection(post["topics"]))
        bonus = topic_weight if matches else 0
        ranked.append(dict(post=post["id"], title=post["title"], channel=post["channel"],
                           subscribed=post["channel"] in account["subscriptions"],
                           retrieved_by=sources[post["id"]], matched_topics=matches, study_score=float(study_score),
                           topic_bonus=bonus, score=float(study_score) + bonus))

    feed = []
    per_channel = Counter()
    for row in sorted(ranked, key=lambda x: (-x["score"], x["post"])):
        detail = dict(topic_bonus=row["topic_bonus"], matched_topics=row["matched_topics"])
        decisions[row["post"]] = detail
        if per_channel[row["channel"]] >= CHANNEL_LIMIT:
            detail["status"] = "channel cap"
            continue
        if len(feed) == limit:
            detail["status"] = "below cutoff"
            continue
        detail.update(status="selected", rank=len(feed) + 1)
        per_channel[row["channel"]] += 1
        feed.append(row)
    return (feed, decisions) if trace else feed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "experiments/feed-demo.json")
    parser.add_argument("--account", default="reader-a")
    parser.add_argument("--compare", metavar="ACCOUNT", help="Compare ranks and selection reasons with a second account.")
    parser.add_argument("--topic-weight", type=float, default=TOPIC_BONUS, help="Assumed additive score bonus for a matched topic.")
    parser.add_argument("--route-budget", type=int, default=50, help="Maximum eligible posts per retrieval route.")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    scenario = json.loads(args.input.read_text())
    if args.limit < 0 or args.account not in scenario["accounts"]:
        parser.error("Choose an account from the input file and a nonnegative limit.")
    accounts = scenario["accounts"]
    if args.compare and args.compare not in accounts:
        parser.error("Unknown comparison account.")
    inputs = (scenario["posts"], scenario["channel_topics"], pd.read_csv(ROOT / "data/hour.csv"), args.limit)
    if args.compare:
        before, left = recommend(accounts[args.account], *inputs, trace=True, route_budget=args.route_budget, topic_weight=args.topic_weight)
        after, right = recommend(accounts[args.compare], *inputs, trace=True, route_budget=args.route_budget, topic_weight=args.topic_weight)
        rows = {r["post"]: r for r in after + before}
        print(f"{args.account} -> {args.compare} | {len({r['post'] for r in before} & {r['post'] for r in after})} posts in both feeds")
        print("Before -> After | Topic bonus (before -> after) | Post")
        for post, row in rows.items():
            a, b = left[post], right[post]
            print(f"{a.get('rank', a['status'])} -> {b.get('rank', b['status'])} | "
                  f"{a.get('topic_bonus', 'n/a')} -> {b.get('topic_bonus', 'n/a')} | {row['title']}")
    else:
        print(json.dumps(recommend(accounts[args.account], *inputs, route_budget=args.route_budget, topic_weight=args.topic_weight), indent=2))
