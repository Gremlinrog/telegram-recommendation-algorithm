# Experiments

## Completed: predict a future appearance in unseen channels

**Question.** Given a post already available in a sampled channel's history, can a model rank its chance of surfacing for either observer within one hour?

**Protocol.** Keep the five original channel-grouped folds in the released panel. Fit median imputation, standardization and logistic regression separately in each training fold. Transform age, characters and engagement percentages with log(1+x); photo is binary. Each row has one held-out prediction. Models share exactly the same outcome, folds and rows.

| Features | ROC AUC ↑ | Average precision ↑ | Brier loss ↓ | Hits in top tenth |
|---|---:|---:|---:|---:|
| Age only | 0.635 | 0.088 | 0.0636 | 14/91 |
| Length only | 0.659 | 0.105 | 0.0594 | 4/91 |
| Age + length | 0.780 | 0.172 | 0.0572 | 15/91 |
| Age + length + forwards/view + reactions/view + photo | 0.752 | 0.149 | 0.0589 | 14/91 |

The 91 slots are the top 10% within each test fold, rounded up. Pooled point metrics use all 873 out-of-fold predictions. Average precision is particularly informative with only 56 positives (6.4%). Group sizes and outcome rates differ across folds; the table uses the stored fold assignments so the comparison can be reproduced exactly. The example candidate CSV is synthetic.

**Interpretation.** Age and length won this comparison. With only 60 channels and one evaluation hour, the result gives limited evidence about the relative importance of richer engagement features in a production recommender. A fixed-score channel bootstrap from the original run put the full model's ROC AUC between 0.666 and 0.808 (approximate 95% interval). Subsequent comparisons should preserve channel isolation and add an independent date.

[Machine-readable held-out results](held-out-results.json) · [Runnable estimator](../src/rank.py)

## Replication plan

| Question | Data still needed | Evaluation |
|---|---|---|
| Do selected interests change topic mix? | Repeated synchronized sessions before and after a controlled interest selection | Change in target-topic share against a simultaneous comparison account |
| Does early sharing velocity help? | Time-stamped counter snapshots at fixed post ages | Incremental AP over age + length with all snapshots preceding the prediction |
| Do formatting or media add information? | More channels and more positive examples per format and length band | Grouped ablation; estimates with channel-level uncertainty |
| Does the score travel to another day? | A frozen model followed by a new collection window | Temporal holdout, AP, calibration and precision at a fixed review budget |
