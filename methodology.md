# Methodology

## What counts as a recommendation?

A post counts when it occurs in a successful response from the Telegram For You feed. The accounts requested the feed without a search term. A response can contain non-post items, including prompts to choose categories. We excluded those. A channel message is identified within its channel; messages belonging to an album count together. Repeated appearances retain a single post ID across accounts and phases. A response is evidence that the server offered a post; it does not establish that a person scrolled to it.

## Sampling on December 2, 2026

All times below are Moscow time (UTC+3).

| Phase | Account A | Account B | Shared | Union |
|---|---:|---:|---:|---:|
| Initial, separate windows (17:23–18:41; 20:41–21:05) | 2,020 | 1,888 | 373 | 3,535 |
| Synchronous, 21:18–22:40, one request per minute per account | 1,184 | 1,243 | 241 | 2,186 |
| Across both phases | 2,608 | 2,155 | 504 | 4,259 |

Of the synchronized posts, 1,462 had appeared in the initial phase and 724 were new. The two accounts produced 166 successful synchronized responses in 83 rounds. The intersection divided by the union gives Jaccard overlap. Mean minute-level Jaccard compares feeds at the same time; the Jaccard of the union across all minutes permits a post to match much later.

## A denominator for possible appearances

Channels were drawn from those observed in the initial feed. We sampled 20 unique to account A, 20 unique to B, and 20 seen by both. Six passes through their preceding 48 hours of history yielded 891 distinct posts; 61 also appeared at some point in the synchronized feed. These histories sample from channels already shown by Telegram, so appearance rates cannot be extrapolated to all public channels.

For the prospective test, we started the clock after the first history scan. It supplied 875 candidates. We removed two already observed during the synchronized run. For each of the remaining 873, the measured outcome was whether either account received it in a request started during the next 60 minutes. The 817 zeros include posts Telegram may have shown to other accounts or at other times. Predictors come from the history scan before that window. Thirty-six of the 60 channels contributed a positive example.

A separate comparison matched a future appearance to the nearest publication from the same channel, posted within three hours and measured in the same scan before the case appeared. Controls had no observed appearance in the synchronized run. Some controls were reused: 25 pairs cover 15 channels and 21 distinct controls. Missing reactions reduce the corresponding comparison to 20 pairs.

## Measurements

- **Counters and time.** Use the earliest recorded feed observation per post for descriptive statistics. Measure age from publication to observation. For albums, count media across components and use counters from the first message. Forwards and ordinary reactions per view are computed at the individual-post level, with paid reactions excluded. An unavailable counter stays missing. The two account-specific membership flags describe the first observed state for each account.
- **Channel size.** Size was measured separately for channels collected in the initial account-A run. Each channel contributes once to the size distribution. Coverage is 1,422 of 2,607, with substantial selection by account. A fraction among recommended channels cannot give the chance that a channel of that size will be recommended.
- **Length and formatting.** We measured the text as collected, including spaces, line breaks and captions. Distinct album captions are joined with a blank line. Media with no caption can have length zero. Formatting flags combine Telegram entities with text rules: a hidden hyperlink counts as a link. Heuristic features for the beginning of a post use the first sentence of its first nonempty line, within 140 characters. Russian keyword rules have limited coverage in other languages.
- **Opening types.** Each post has one primary type. An initial 100 openings received manual labels; another 260 were sampled by rule-based opening type and membership in the synchronized phase. For each sampled stratum, weight each audited item by population size divided by the number audited. Initial known labels have unit weight. Sum the weights per type and divide by their total. Remaining rows have classifier labels for inspection. The reported margins approximate 95% sampling uncertainty within this design; classifier error, interpretive ambiguity and account selection add other uncertainty.

## Where the conclusions stop

The experiment covers one day, two accounts and a preselected panel. We observed the delivered items and public counters. Telegram's eligible candidate set, ranking scores, global exposure history and individual dwell times were unavailable. Genre, channel, time and editing style can affect several measured features together. Channel-held-out validation measures performance in the same time window; a future-date replication is still needed.
