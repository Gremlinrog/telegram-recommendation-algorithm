# Ranking signals in the observed feed

A share **among recommendations** describes what an observer saw. An **appearance rate** starts with ordinary posts from the study channels, then asks what fraction two accounts saw in the next hour. Both are useful; only the second includes posts that could have appeared but went unobserved.

## Length

| Source length, including spaces | Observed in the following hour | Eligible posts | Rate |
|---|---:|---:|---:|
| 0–39 | 0 | 202 | 0.0% |
| 40–280 | 18 | 340 | 5.3% |
| 281–1,000 | 28 | 233 | 12.0% |
| 1,001+ | 10 | 98 | 10.2% |

The middle length band appeared about 2.3 times as often as the 40–280 band. The 202 shortest posts include media without text. In a separate same-channel, similar-time comparison, median lengths were 384 and 128 characters for cases and controls. These measurements do not identify an optimal editing target for an individual author.

## Text, media and the choice of comparison group

| Attribute | Among recommended posts | Appeared with attribute | Appeared without attribute |
|---|---:|---:|---:|
| Blank line separating paragraphs | 86.3% | 49/488 · 10.0% | 7/385 · 1.8% |
| Bold text | 57.9% | 32/291 · 11.0% | 24/582 · 4.1% |
| Link, including linked words | 57.5% | 29/303 · 9.6% | 27/570 · 4.7% |
| Mention | 13.4% | 8/76 · 10.5% | 48/797 · 6.0% |
| Question mark in opening | 7.1% | 6/53 · 11.3% | 50/820 · 6.1% |
| Photo | 55.8% | 26/356 · 7.3% | 30/517 · 5.8% |
| Video | 13.6% | 9/186 · 4.8% | 47/687 · 6.8% |

Within the 281–1,000 band, bold text appeared in 18/153 cases (11.8%), versus 10/80 (12.5%) without bold. Linked posts appeared in 14/146 cases (9.6%), versus 14/87 (16.1%) without a link. The aggregate formatting advantage disappears or changes direction with a different comparison. Multiple attributes coexist. All 23 flags are available for inspection in the notebook.

![Links and length](charts/links.png)

## Openings and readership

A fact, event or result leads the weighted estimates at 39.3% (approximate margin ±5.6 percentage points). Next come personal experiences or scenes (16.6% ±4.5) and guides, analysis or collections (12.3% ±3.5). A question or puzzle accounted for 7.5%. A punctuation flag and a manually interpreted opening answer different questions. These estimates describe editorial choices among recommendations, with no causal estimate for rewriting a hook.

![Weighted shares of opening types](charts/openings.png)

The example IDs link these three openings to their records in the dataset.

| Opening type | Opening excerpt | Example |
|---|---|---:|
| Fact, event or result | “The SberInvestments app is back on the App Store” | 1 |
| Personal experience or scene | “I bought a course, so get ready: your lashes are about to look even more badass 🤟” | 7 |
| Guide, analysis or collection | “25 interview questions for product managers and what interviewers actually want to hear.” | 3 |

## Forwarding and reactions

In 25 matched pairs the median forward-to-view percentage was 0.96% for future feed appearances and 0.39% for controls. Sixteen pairs favored the future appearance, seven favored the control and two tied. Among the 20 pairs with reaction data, the corresponding medians were 1.21% and 1.52%; nine favored the case. Broader reach before the measurement can itself affect these ratios. A count of eight forwards, the corpus median, is no demonstrated threshold.

## An experimental scoring formula

For a candidate at the start of the observation hour, the full fitted logistic model has the following approximate log odds:

```text
s = -4.0573
    - 0.8010 * ln(1 + age_hours)
    + 0.5127 * ln(1 + characters)
    + 0.2407 * ln(1 + forward_percentage)
    + 0.4282 * ln(1 + reaction_percentage)
    - 0.1048 * has_photo

study_score = 1 / (1 + exp(-s))
```

A percentage input of 0.8 means 0.8%, and has_photo is 0 or 1. The model learns median fills from the training records. Fifty-three reaction rates were missing; the full-panel median used by the imputer on the transformed scale corresponds to about 1.7183%. Coefficients above are converted back from standardized units. For the better-performing age-and-length model, use log odds of −3.3723 − 0.8438 × ln(1 + age_hours) + 0.5070 × ln(1 + characters). Only length and formatting are available to an author before publishing. See the [out-of-fold comparison](experiments/README.md) before interpreting the fitted weights.
