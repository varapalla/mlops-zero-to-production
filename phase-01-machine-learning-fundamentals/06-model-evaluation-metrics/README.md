# 06 — Model Evaluation Metrics

Metrics help determine whether a model is useful for its intended task. The right metric depends on the problem and the cost of different mistakes.

## Classification: confusion matrix

For a binary classifier:

| | Predicted positive | Predicted negative |
|---|---:|---:|
| Actual positive | True Positive (TP) | False Negative (FN) |
| Actual negative | False Positive (FP) | True Negative (TN) |

- **TP:** Correctly predicted positive.
- **TN:** Correctly predicted negative.
- **FP:** Incorrectly predicted positive (false alarm).
- **FN:** Incorrectly predicted negative (missed positive).

Example: in fraud detection, a false negative is a fraudulent transaction the model misses. A false positive is a legitimate transaction incorrectly flagged.

## Classification metrics

- **Accuracy:** Fraction of all predictions that are correct: `(TP + TN) / (TP + TN + FP + FN)`.
- **Precision:** Of predicted positives, the fraction that are truly positive: `TP / (TP + FP)`.
- **Recall:** Of actual positives, the fraction found: `TP / (TP + FN)`.
- **F1:** Harmonic mean of precision and recall: `2 × precision × recall / (precision + recall)`.

For an example with TP=15, TN=70, FP=10, FN=5:

- Accuracy = 85%
- Precision = 60%
- Recall = 75%
- F1 = 66.67%

Accuracy can be misleading when classes are imbalanced. For example, if only 1% of transactions are fraudulent, a model that always predicts “not fraud” can be 99% accurate while detecting no fraud.

Other useful classification metrics include ROC-AUC, PR-AUC, specificity, and log loss. Choose based on the use case and class balance.

## Regression metrics

For actual values `y` and predictions `ŷ`:

- **MAE:** Average absolute error. Easy to interpret in the target's units.
- **MSE:** Average squared error. Penalizes large errors more heavily.
- **RMSE:** Square root of MSE. Expressed in the target's units.
- **R²:** Compares model performance with a baseline that predicts the target mean. It can be negative on test data.

Example errors in lakh rupees: 5, 5, and 2.

- MAE = `(5 + 5 + 2) / 3` = 4 lakh.
- MSE = `(25 + 25 + 4) / 3` = 18 lakh-squared.
- RMSE = `sqrt(18)` ≈ 4.24 lakh.

## Choose metrics based on impact

- Fraud detection may prioritize recall while monitoring false alarms and operational cost.
- A customer-notification system may need high precision to avoid unnecessary alerts.
- House-price estimation may use MAE or RMSE, alongside residual analysis.

A metric is not a business decision by itself. Define acceptable trade-offs with stakeholders.

## Check your understanding

1. What does a false negative mean in fraud detection?
2. When can accuracy be misleading?
3. What is the difference between precision and recall?
4. Which regression metric is expressed in the same units as the target: MSE or RMSE?
