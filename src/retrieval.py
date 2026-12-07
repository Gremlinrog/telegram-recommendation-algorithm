"""Retrieve bounded candidate lists from a catalog of eligible channel posts."""
from collections import defaultdict
from heapq import nsmallest
from math import isfinite


class Catalog:
    def __init__(self, posts):
        self.by_id = {}
        self.by_channel = defaultdict(list)
        self.by_topic = defaultdict(list)
        for post in posts:
            key = post["id"]
            if key in self.by_id:
                raise ValueError(f"Duplicate post ID: {key}")
            age = post["age_at_start_hours"]
            if not isfinite(age) or age < 0:
                raise ValueError(f"Invalid observation age for {key}")
            self.by_id[key] = post
            self.by_channel[post["channel"]].append(post)
            for topic in set(post["topics"]):
                self.by_topic[topic].append(post)

    def retrieve(self, subscriptions, interests, seen, muted, budget):
        """Take up to budget distinct eligible posts per route, newest first."""
        routes = {
            "subscriptions": (p for c in set(subscriptions) for p in self.by_channel.get(c, ())),
            "related topics": (p for t in interests for p in self.by_topic.get(t, ())),
            "recent across channels": self.by_id.values(),
        }
        reasons = defaultdict(list)
        for route, pool in routes.items():
            eligible = {p["id"]: p for p in pool if p["id"] not in seen and p["channel"] not in muted}
            for p in nsmallest(budget, eligible.values(), key=lambda p: (p["age_at_start_hours"], p["id"])):
                reasons[p["id"]].append(route)
        return reasons
