# 02 — Supervised vs Unsupervised Learning

## Supervised learning

Supervised learning uses examples that include both inputs and a known target (label). The algorithm learns a mapping from inputs to the target.

Example: historical loan records contain income, debt, and a known `defaulted` outcome. A model learns to predict the outcome for a new record.

Common supervised tasks:

- **Classification:** Predict a category, such as fraud / not fraud.
- **Regression:** Predict a number, such as a house price.

Common algorithms include linear regression, logistic regression, decision trees, and random forests.

## Unsupervised learning

Unsupervised learning uses data without a supplied target label. The algorithm looks for structure or patterns.

Example: group customers by spending behaviour when no customer segments have been provided.

Common tasks:

- **Clustering:** Group similar records, for example with K-Means.
- **Dimensionality reduction:** Represent data using fewer variables, for example with PCA.
- **Anomaly detection:** Identify unusual observations; some approaches are unsupervised.

## Comparison

| Aspect | Supervised | Unsupervised |
|---|---|---|
| Target labels | Available | Not supplied |
| Main goal | Predict a known target | Discover structure |
| Example | Predict loan default | Segment customers |
| Evaluation | Compare predictions with known labels | Often assess structure, stability, or usefulness |

## Important note

Unsupervised does not mean there are no inputs. It means there is no known target label supplied for the learning task.

## Check your understanding

1. Is predicting whether an email is spam supervised or unsupervised?
2. Is grouping customers by purchase behaviour supervised or unsupervised?
3. Why are historical labels useful in supervised learning?
