# Where Telegram recommendations came from

**97.5% of the observed account–post pairs came from channels the receiving account had not joined** (5,035 of 5,163). The share ranged from 95.7% to 99.6% across three accounts.

| Receiving account | Unique posts received | From joined channels | From unjoined channels | Share from unjoined channels | Marked in news |
|---|---:|---:|---:|---:|---:|
| A · December 2 | 2,608 | 111 | 2,497 | 95.7% | 0 |
| B · December 2 | 2,155 | 9 | 2,146 | 99.6% | 0 |
| Gremlin · December 5 | 400 | 8 | 392 | 98.0% | 0 |
| All three | 5,163 | 128 | 5,035 | 97.5% | 0 |

Each post counts once per receiving account. Repeated deliveries to one account count once. A post seen by two accounts counts twice because their subscriptions can differ. The three feeds contained 4,654 distinct posts overall. Channel-history records are outside this calculation.

Membership refers to the source channel at first observation. For accounts A and B, the counts come from the account-specific joined and news flags in [recommendations.csv](recommendations.csv). For Gremlin, we matched each post to the channel object in its first archived feed response and read the channel membership and in-news flags separately. Gremlin had already subscribed to five English-language crypto channels before recording began.

The 97.5% measures discovery beyond existing subscriptions. Someone following one crypto channel might receive a post from another crypto channel precisely because of that subscription. These observations cannot tell us what percentage Telegram would have recommended without using subscriptions as a signal. Estimating that effect would require a controlled change in subscriptions and a comparison feed over the same period.
