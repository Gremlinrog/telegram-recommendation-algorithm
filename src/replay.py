"""Replay archived rounds using only earlier synchronized deliveries."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def replay(rows):
    rounds = defaultdict(lambda: defaultdict(list))
    for row in rows:
        rounds[int(row["round"])][int(row["account"])].append((int(row["rank"]), int(row["post_id"])))
    counts = defaultdict(Counter)
    pooled = Counter()
    last = {}
    records = []
    for minute, feeds in sorted(rounds.items()):
        for account, entries in sorted(feeds.items()):
            actual = [post for _, post in sorted(entries)][:10]
            if pooled:
                scores = {
                    "recent": lambda p: (last[p],),
                    "pooled": lambda p: (pooled[p], last[p]),
                    "personal": lambda p: (counts[account][p], pooled[p], last[p]),
                }
                forecasts = {name: sorted(pooled, key=lambda p: (*score(p), -p), reverse=True)[:10]
                             for name, score in scores.items()}
                records.append(dict(round=minute, account=account, actual=actual,
                                    available=sum(p in pooled for p in actual), forecasts=forecasts))
        # Both accounts are scored before either current response enters the catalog.
        for account, entries in feeds.items():
            posts = {p for _, p in entries}
            counts[account].update(posts)
            pooled.update(posts)
            last.update(dict.fromkeys(posts, minute))
    return records


if __name__ == "__main__":
    with (ROOT / "data/rounds.csv").open() as stream:
        records = replay(csv.DictReader(stream))
    print(json.dumps(records, separators=(",", ":")))
