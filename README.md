# What gets recommended on Telegram?

[Candidate retrieval](src/retrieval.py) → [Ranking and feed assembly](src/feed.py) · [Run the simulator](#run-the-feed-simulator) · [Read the findings as a standalone post](findings.md)

[Download the fitted weights and experiment results (JSON)](https://github.com/Gremlinrog/telegram-recommendation-algorithm/raw/refs/heads/main/experiments/weights.json) · [Reproduce the results](src/weights.py)

We tracked **9,572 Telegram posts** across three accounts. Within the same 60 channels, **57% of recommended posts used bold text**, compared with **45% of other posts** from those channels. Paragraph breaks showed an even larger gap (89% vs. 75%). Video was slightly less common in recommendations (13% vs. 14%).

![Formatting and media in recommended and history-only posts from the same channels](charts/same-channel-comparison.png)

*130 recommended posts · 4,918 history-only posts · each channel weighted equally*

[Explore the data](data/README.md) · [Read the methodology](methodology.md)

Recommended posts were also longer. Averaging the median length within each channel gave 840 characters for recommended posts and 567 for history-only posts. “History only” means the post never appeared in our recorded feeds. Posts could differ in age, so these gaps alone cannot establish what affects ranking.

## How much of the feed came from outside existing subscriptions?

**97.5% of observed recommendations came from channels the receiving account had not joined** (5,035 of 5,163 unique account–post pairs). The shares were 95.7% on account A, 99.6% on B and 98.0% on Gremlin. Each post counts once per account. Subscriptions could still help Telegram identify related channels. This study measures where posts came from and leaves the influence of subscriptions on ranking open.

[Download the standalone findings](https://raw.githubusercontent.com/Gremlinrog/telegram-recommendation-algorithm/main/data/subscription-findings.md) · [View the counts and methodology](data/subscription-findings.md)

## Could earlier feeds predict the next ten posts?

We replayed 83 synchronized rounds. Round one seeded the catalog. In each of the next 82 rounds we generated ten predictions per account from posts previously seen by either account, then compared them with the first ten delivered publications. Both forecasts used only earlier rounds. Each matching post earns one hit regardless of its position.

| Account | Delivered slots tested | Already in catalog | Hits by recency | Hits by pooled frequency | Hits by account frequency |
|---|---:|---:|---:|---:|---:|
| A | 812 | 296 (36.5%) | 0 | 0 | 0 |
| B | 812 | 251 (30.9%) | 3 | 0 | 0 |

Recency ranks by last delivery. Pooled frequency counts earlier account-round appearances. Account frequency first ranks by that reader’s own earlier appearances, then by pooled frequency. The catalog excludes fresh discoveries until their first synchronized delivery. Coverage measures that constraint directly. These are retrospective repeat-prediction baselines for two accounts over one session. Differences can reflect feed rotation as well as account preferences.

[Every forecast and actual post ID](experiments/feed-replay.json) · [Reproduce with Python](src/replay.py)

## Findings across all 9,572 posts

Three accounts received 4,654 distinct recommendations from 2,746 channels. Six history scans of 60 channels returned 5,037 distinct posts. We counted the 119 posts present in both sources once in the full collection.

![Share of all 9,572 unique posts with each feature](charts/full-archive.png)

| Measure | All 9,572 posts | 4,654 recommended posts | 5,037 channel-history posts |
|---|---:|---:|---:|
| Median length, characters | 418 | 514.5 | 335 |
| Mean length, characters | 740.8 | 809.7 | 677.7 |
| Photo | 50.0% | 54.6% | 45.6% |
| Video | 13.9% | 13.3% | 14.5% |
| Blank line between paragraphs | 77.4% | 85.3% | 70.4% |
| Bold text | 48.2% | 56.2% | 40.9% |
| Link | 49.8% | 55.0% | 44.9% |

**The median post was 418 characters long.** Longer posts pulled the mean up to 741. The length figures include 421 publications with no text or caption. Half of all posts included a photo. Albums could contain both photos and video.

**Bold text and paragraph breaks showed the largest differences between sources.** Bold appeared 15.3 percentage points more often in the feed, and blank lines appeared 14.9 points more often. Photos and links were also more common among recommendations. The source groups differed in both channel coverage and age. At first timed observation, the median feed post was about five hours old. The median history post was about ten days old. These comparisons alone cannot establish what Telegram rewards. [Full collection statistics](data/all-posts-summary.json) · [Sampling method](methodology.md#all-collected-posts-december-2-and-5)

**The topic screen identified 2,300 posts about crypto, economics or finance** across the collection (24.0%). It assigned 1,061 to crypto and 1,239 to economics and finance. For 401 posts, the archive contained too little wording to determine a topic. [English texts and source flags](data/crypto-economics.jsonl)

## Which posts appeared within the next hour?

How often does an ordinary channel post turn up in Telegram’s *For You* feed? On December 2 we collected recommendations from two accounts, opened the histories of 60 channels and watched the feed for another hour. Of 873 eligible posts in those histories, 56 appeared. Posts of **281–1,000 characters appeared in 28 of 233 cases (12.0%)**, versus **18 of 340 (5.3%)** for posts of 40–280 characters.

![One-hour appearance rates by post length](charts/post-length.png)

### Eight findings from the December 2 two-account study

| Question | What the sample shows |
|---|---|
| Did the accounts already follow these channels? | Ordinary subscriptions supplied 111/2,608 posts on account A (4.3%) and 9/2,155 on B (0.4%). Their separate *in news* flag was zero throughout the observed feed. |
| Can a small channel appear? | Yes. Among 1,422 channels with known size, 87 had fewer than 1,000 subscribers. Median size was 8,174; mean size was 64,290. This measures the composition of observed channels. |
| How long were the posts? | The median was 557 characters and the mean 837, including spaces and captions. Within 25 same-channel pairs published within three hours of each other, the observed post was longer in 19 pairs. |
| How common were photos and videos? | 55.8% contained a photo, 13.6% a video, and 23.2% had no media. Albums can contain both. Posts with video had a median 1,654 views at first observation; those without video had 948. |
| Did links or formatting signal an appearance? | In the full one-hour panel, 9.6% of posts with a link appeared versus 4.7% without. Among posts of 281–1,000 characters, the rates were 9.6% and 16.1%, respectively. Bold text showed a similar loss of apparent advantage after restricting length. |
| How did authors open? | We estimate 39.3% led with a fact, event or result, 16.6% with personal experience, and 12.3% with a guide, analysis or collection. These are weighted estimates from 360 manually reviewed openings. |
| How early did we see posts, and with how much engagement? | Median age at first observation was 5.04 hours; 88.1% were at most a day old. Median forwards were 8; the median per-post forwards-to-views ratio was 0.78%. The time of first delivery to anyone on Telegram is unknown. |
| How different were the feeds? | In 83 simultaneous rounds A saw 1,184 unique posts, B saw 1,243, and 241 appeared for both. The intersection was 11.0% of the union across the run; mean same-minute overlap was 0.34%. Rotation and account history can both contribute. |

### What appeared after Gremlin followed five English-language crypto channels?

On December 5 a third account received 400 distinct posts from 351 channels in 20 feed requests. It already followed the five channels when the first request went out. The language classifier assigned 374 posts to Russian, seven to other identified languages and 19 to unknown. It assigned zero to English. A bilingual post or short caption can still contain English.

The [226 selected texts](data/gremlin-posts.jsonl) cover topics such as Bitcoin wallet labels, token unlocks, ETF flows and traders’ accounts of the sell-off. They are presented in English for reading. The 400-post count describes the complete feed sample. A measurement before subscribing would be needed to estimate a change from that starting point.

### How well can we predict an appearance?

We trained logistic models and held out entire channels in five folds. **Age and length** achieved **0.780 ROC AUC and 0.172 average precision**. Adding forwards per view, reactions per view and photo presence yielded **0.752 and 0.149**. Positive prevalence was 0.064. The simpler model found 15 of the 56 appearances among its 91 highest-scored posts across folds. Generalization to another day or another pair of accounts remains open.

### Reproduce the study

From the repository root, using Python 3.12:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/rank.py
python src/rank.py --model full --score experiments/example-candidates.csv
python src/charts.py
```

All inputs are bundled. These commands work offline once the dependencies are installed. The ranking command checks its held-out predictions against the archived scores. The example candidate file contains three synthetic rows to demonstrate scoring. To rerun the optional notebook, install JupyterLab in the same environment and open notebooks/study.ipynb with that Python kernel.

### Explore

- [Study design, cohort counts and limitations](methodology.md)
- [Ranking signals and within-length comparisons](ranking-signals.md)
- [Proposed architecture and ways to test it](architecture.md)
- [English analysis notebook](notebooks/study.ipynb) · [Data dictionary](data/README.md)
- [226 crypto and economics posts from the Gremlin feed](data/gremlin-posts.jsonl) · [25 examples from the original study](data/examples.jsonl)
- [Validation results and next experiments](experiments/README.md) · [Figures](charts/)

**Release scope.** This is an independent observational study. Software and original analysis are released under the [MIT license](LICENSE). See the [data notes](data/README.md) for the scope of the license for post examples.

## What weights did we estimate?

The target is whether either observer received a post in the following hour. Among 873 eligible posts, 56 appeared. We fitted logistic regressions and evaluated predictions on channels held out from training. The table gives coefficients from the final fit on the full panel.

| Feature | Simulator base model | Extended model |
|---|---:|---:|
| Intercept | −3.310 | −3.333 |
| Age in hours | −0.844 | −0.801 |
| Text length in characters | +1.119 | +1.132 |
| Forwards per 100 views | — | +0.098 |
| Ordinary reactions per 100 views | — | +0.200 |
| Has photo | — | −0.052 |
| Held-out ROC AUC | 0.780 | 0.752 |
| Held-out average precision | 0.172 | 0.149 |

The base score is sigmoid(−3.310 − 0.844 × z_age + 1.119 × z_length). Each z is a standardized feature. We take log(1 + x) for numeric counts and rates, impute missing rates with the training median, then center and scale each column, including the binary photo flag. Coefficients describe changes in log odds per standard deviation. These associations depend on the sampled channels and time window.

**Personalization experiment.** The simulator adds an assumed topic-match bonus to the base score before applying the channel cap. In the nine-post demo with the default retrieval budget, a zero bonus gives both readers the same top five. At +0.02 their first choices differ. The +0.05, +0.10 and +0.20 runs give identical orderings to one another for each reader. These scenarios illustrate sensitivity. Our observations cannot identify Telegram’s topic weight.

```sh
python3 src/weights.py
python3 src/feed.py --compare reader-b --topic-weight 0.02
```

[Exact weights, preprocessing parameters, validation metrics and demo rankings](experiments/weights.json)

## Run the feed simulator

Give two readers the same nine fictional public posts and change just one subscription. Reader A follows a crypto channel. Reader B follows a bond channel. Both readers have the same seen and muted lists. Run from the repository root:

```sh
python3 -m pip install -r requirements.txt
python3 src/feed.py --account reader-a
python3 src/feed.py --account reader-b
```

**See what changes when one subscription changes.** Run `python3 src/feed.py --account reader-a --compare reader-b` to see both ranks and the topic bonus for each post. Four of the five posts remain in the feed, but the lead story changes.

| Post | Crypto subscriber | Bond subscriber |
|---|---:|---:|
| Bond yields after the auction | 4 | 1 |
| Stablecoin supply rises | 1 | 4 |
| Costs of refinancing | Below cutoff | 3 |
| How validators earn fees | 3 | Below cutoff |

These are simulated ranks for the fictional demo accounts. The measured study results are in [findings.md](findings.md).

A’s first three results are “Stablecoin supply rises”, “Exchange volumes this week” and “How validators earn fees”. B gets “Bond yields after the auction”, “Food prices in November” and “Costs of refinancing”. Each JSON result includes the channel, membership flag, matching topics, base score and topic bonus.

**How the simulation works.** The input supplies accounts, channel topics and a pool of public posts. The simulator removes previously seen posts and muted channels. It fits the study’s age-and-length model on the 873-post panel, then adds 0.10 for a topic shared with an explicit interest or a subscribed channel. It sorts by the combined score and takes up to two posts per channel until the feed is full. With no interests or subscriptions, the base score determines the initial order.

The 0.10 bonus and two-post cap are illustrative design choices. The combined score is an ordering value. Only the base model was evaluated on held-out channels (ROC AUC 0.78 for an appearance on either account). We have no measurements of Telegram’s internal weights or per-reader relevance scores. The simulator imposes no quota for unsubscribed channels.

Edit the [example inputs](experiments/feed-demo.json) or supply your own with `--input scenario.json --account NAME --limit 10`. [Feed code](src/feed.py) · [Base model](src/rank.py) · [Architecture hypotheses](architecture.md)

### Follow a post from the catalog to the feed

The catalog indexes posts by channel and topic. After excluding seen posts and muted channels, three routes retrieve recent posts from subscribed channels, posts on topics the account follows, and recent posts across all channels. Each route keeps its newest eligible candidates up to a configurable budget. A post found by several routes enters scoring once. The JSON field `retrieved_by` lists every route that returned it.

```sh
python3 src/feed.py --account reader-a --compare reader-b --route-budget 2
```

With two slots per route, “Exchange volumes this week” reaches the crypto reader through the topic route alone. For the bond reader it falls outside the retrieval budget and never reaches the ranker. Both readers can receive “Stablecoin supply rises” through the recent-post route. Overlapping routes can leave fewer than five distinct results.

The route design and budgets are experimental. The observations reveal which posts arrived, while the server’s unseen candidate lists and selection rules remain unknown.
