# Data dictionary

UTF-8 CSV files have headers, comma delimiters, decimal points and empty cells for unknown values. Join on the numeric study identifiers. Post and channel IDs are local pseudonyms, shared by every file.

| File | One row per | Key | Rows |
|---|---|---|---:|
| [recommendations.csv](recommendations.csv) | Unique delivered post across both accounts and phases | post_id | 4,259 |
| [rounds.csv](rounds.csv) | Delivered post position in the synchronized run | round, account, rank, post_id | 3,274 |
| [history.csv](history.csv) | Unique publication in six history scans | post_id | 891 |
| [hour.csv](hour.csv) | Eligible post at the first scan, with a one-hour outcome | post_id | 873 |
| [matched.csv](matched.csv) | Pair of publications in one channel | case_post_id, control_post_id | 25 |
| [hook-estimates.csv](hook-estimates.csv) | Manually calibrated opening category | hook | 9 |
| [crypto-economics.jsonl](crypto-economics.jsonl) | Unique topical post across the complete collection | id | 2,300 |
| [examples.jsonl](examples.jsonl) | Selected economics or crypto post from the original study | example_id; joins on post_id | 25 |
| [gremlin-posts.jsonl](gremlin-posts.jsonl) | Selected economics or crypto post from the December 5 feed | example_id (G prefix) | 226 |

The [full-collection summary](all-posts-summary.json) gives deduplicated counts and descriptive statistics for every topic across all three accounts and the archived history pages. See the [denominators and definitions](../methodology.md#all-collected-posts-december-2-and-5).

### Feed records

**chars** counts source-text characters before redaction. **age_hours**, **views**, **forwards** and **ordinary_reactions** refer to first observation in the feed. any_media includes link previews. subscribers comes from a separate channel lookup. paired records presence during the synchronized phase. joined1 and joined2 indicate ordinary membership; news1 and news2 indicate the separate *in news* flag, at first observation on each account. An empty membership flag means that account did not encounter this post. hook is the primary opening label. method is reviewed or predicted; use nonmissing hook_weight to reproduce population estimates from reviewed rows. Rounded sampling margins from the original audit are supplied in hook-estimates.csv.

### Source-text feature flags

| Fields | Meaning |
|---|---|
| paragraphs, bold, link, mention | Blank line, Telegram bold entity, URL or linked words, and user mention |
| photo, video | At least one corresponding attachment in the publication or album |
| question, number, emoji, exclaim | Question mark, digit, leading emoji, or exclamation mark in the opening |
| list_mark, hashtag, cta | Line starting with list marker, hashtag entity, or dictionary-based call to action in the post |
| contrast, timeliness, urgency, money | Opening contains a contrast word, time cue, urgency word, or monetary/percentage cue |
| how, quote, first_person, address | Opening starts with how/why or a quotation mark, contains a first-person marker, or addresses a reader |
| uppercase, humor | Predominantly upper-case opening, or explicit humor word/emoji |

These attributes overlap. Lexical rules were applied to the source language; multiple labels on one post are valid.

### Observation and outcome tables

- **rounds:** round numbers 1–83 and account numbers 1–2. Rank is one-based and can include gaps where non-post feed items occurred. A delivered position need not correspond to a human impression.
- **history:** seen_paired is one if the post appeared at any time during synchronized collection. age_first_history_hours, views, fr_pct and rr_pct were measured at first history observation. Rates are percentages of views.
- **hour:** age_at_start_hours uses a common landmark. outcome is one for an appearance in the following hour. fold is the frozen test fold shared by every row from a channel. score_full and score_age_length are archived out-of-fold predictions for verification. Only the predictor columns explicitly selected in the scoring script are used for training.
- **matched:** suffixes case and control identify the outcome side. fr and rr mean forwards or ordinary reactions divided by views, expressed as percentages. Both posts' counters come from the same history scan before the case appeared.
- **hook-estimates:** weighted_percent is the full-feed estimate; margin_95pp is its approximate 95% margin in percentage points. The paired columns refer to the synchronized feed subset.

### Crypto and economics texts

We screened all 9,572 unique publications from the three account feeds and the archived channel histories. The [JSON Lines file](crypto-economics.jsonl) contains the 2,300 publications identified by the screen, including the 251 earlier examples. Each line is a separate JSON object.

| Editorial topic | Posts |
|---|---:|
| Crypto | 1,061 |
| Economics and finance | 1,239 |

| Where the post was observed | Posts |
|---|---:|
| Recommendations only | 1,269 |
| Channel history only | 1,006 |
| Both | 25 |

The crypto category includes digital assets, blockchain projects, trading, markets and regulation. Economics and finance includes prices, wages, public budgets, taxes, investment, credit, housing markets and the financial side of running a business. Each post has one primary topic. Incidental prices, company names in job listings, sponsorships and news about an AI model’s token count do not qualify on their own.

The screen combined multilingual text embeddings, topic vocabulary and a review of ambiguous cases. We checked channel histories for missed market shorthand and checked similarly worded posts across channels. Short captions, irony and mixed-topic posts still leave room for classification errors. Of the 9,572 posts, 401 lacked usable wording after checking captions, poll text and archived attachment metadata. In 384 of those cases no caption or attachment text was available. The photos and videos themselves were not transcribed. The other 6,871 records with readable wording were outside the final selection.

| Field | How to use it |
|---|---|
| id | Unique corpus ID. The same publication appears once, including albums and items seen in multiple sources. |
| topic | Primary editorial topic, either `crypto` or `economics and finance`. |
| in_recommendations, in_channel_history | Independent observation flags. A post seen in a history scan alone has an unknown recommendation outcome outside the recorded feeds. |
| in_gremlin_feed | Whether the Gremlin account received the post. This is a subset of recommendations. |
| study_post_id | Join to the earlier numeric tables where available. |
| earlier_example_id | Join a numeric value to examples.jsonl or a G-prefixed string to gremlin-posts.jsonl. Null indicates a newly included text. |
| text_source | The archived body or caption for 2,285 posts, a poll for 10, a link preview for four, and a caption with a poll for one. |
| text_en | English reading text with line breaks. Links, contacts, wallet addresses and local geographical references may appear as bracketed placeholders. |
| text_treatment | Present on three abridged accounts of a market incident. |

The posts preserve the authors’ claims, which may be inaccurate. Use the source measurement tables for character lengths and formatting. The two older example files below remain available for their original research joins.

### Example selection and privacy

The original study contributes 25 economics and crypto texts selected from the 100 examples with reviewed opening labels. Their original example, post and channel identifiers are preserved so readers can look up the measurements. The numeric tables and figures cover the wider study across topics.

The December 5 collection contributes 226 selected texts from 400 unique deliveries to a third account. Ordinary subscriptions to five English-language crypto channels were already in place. The G-prefixed identifiers belong only to this collection. The two example files have different sampling frames. Pooling them to estimate the frequency of a topic or the effect of subscribing would give a misleading result.

Each record has a broad editorial topic and an English reading text in `text_en`. Texts may be condensed; local references, links, promotional footers and identifying details have been removed or generalized. Figures, predictions and allegations in individual posts reflect what the authors wrote. The research did not independently verify them. Use the original measurement columns for lengths and formatting. The language of the reading text cannot be used to reconstruct the feed’s language mix.

**Scope of the license.** The repository license covers Gremlin's original code and written analysis. The grant excludes third-party post text in the JSON Lines files. The numeric tables are supplied for reproducible analysis; no rights in the underlying third-party posts are granted by distributing the tables.
