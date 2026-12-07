# What we saw in Telegram’s recommendations

We collected 9,572 unique posts across three accounts and channel histories. The feeds themselves contained 4,654 distinct posts. Three observations stood out.

**Discovery happened outside subscriptions.** Of 5,163 unique account–post pairs, 5,035 (97.5%) came from a channel the reader had not joined. A subscription could still point the system toward related channels. Our observations cannot tell us how often that happened.

**Formatting differed even within the same channels.** Across 60 channels, we compared 130 recommended posts with 4,918 posts seen only in history. Giving each channel equal weight, 89% of recommended posts had paragraph breaks versus 75% of the others. Bold text appeared in 57% versus 45%. Video appeared in 13% versus 14%. Publication ages could differ between groups.

**Age and length helped predict an appearance in our one-hour follow-up.** Of 873 eligible posts, 56 appeared within the hour. A model using just age and length achieved a held-out ROC AUC of 0.78 across channel folds. Adding engagement rates and a photo flag gave 0.75. This experiment measured whether either observer received a post. The ranking of posts for an individual reader remains an open question.

[Explore the measurements](data/README.md) · [Run the experimental feed simulator](README.md#run-the-feed-simulator)
