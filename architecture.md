# A testable hypothesis for the For You feed

**Status: proposed architecture, version 0.1.** The research interface exposes the returned items, their positions and public counters. The following stages are hypotheses about one possible implementation. The [runnable simulator](src/feed.py) takes an account and a supplied pool of public posts through eligibility filtering, indexed retrieval, scoring and channel diversification. Our experimental scorer only approximates the chance of observing a particular channel post during a one-hour window.

```mermaid
flowchart LR
  P[Public channel posts] -.-> C[Candidate selection?]
  A[Account interests and subscriptions] -.-> C
  C -.-> R[Relevance and freshness scoring?]
  E[Post engagement and age] -.-> R
  R -.-> D[Rotation or diversity rules?]
  D -.-> F[Observed ordered feed]
  F --> O[Recorded post IDs, positions and time]
```

| Proposed stage | Observation it could explain | Competing explanation | Experiment |
|---|---|---|---|
| Topic-based selection | Much of the feed came from channels outside ordinary subscriptions. | Broadly popular posts could reach both accounts. | Record a baseline and vary an explicitly selected interest across consenting accounts; compare topic shifts at matched times. |
| Freshness weighting | Median observed age was 5.04 hours. Age improved the length model's held-out ordering. | The candidate pool itself may exclude older posts. | Follow several ages within the same channels and topics over multiple days. |
| Engagement weighting | Forward rate was higher for the observed post in 16 of 25 matched pairs. | Topic and earlier exposure can drive both forwards and later appearances. | Collect forward and view increments at fixed ages before a future appearance. |
| Rotation or exploration | Low overlap between accounts in the same minute and increasing overlap over longer windows. | Accounts may draw independently from a large common pool. | Compare within-account repeat rates and between-account overlap under matched settings and repeated sessions. |

Explicit feedback, attention measurement, candidate filtering and final ranking are different questions. This dataset contains no consented per-reader interaction trajectory. Its overlap measurements cannot identify the contribution of any one stage.
