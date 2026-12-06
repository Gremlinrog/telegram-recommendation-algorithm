# Inside Telegram’s Recommendation Algorithm

**Gremlin Research · December 2026**  
**4,259 unique recommended posts · 2,607 channels · 2 observer accounts**

How often does an ordinary channel post turn up in Telegram’s *For You* feed? On December 2 we collected recommendations from two accounts, opened the histories of 60 channels and watched the feed for another hour. Of 873 eligible posts in those histories, 56 appeared. Posts of **281–1,000 characters appeared in 28 of 233 cases (12.0%)**, versus **18 of 340 (5.3%)** for posts of 40–280 characters.

![One-hour appearance rates by post length](charts/post-length.png)

### Eight findings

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
