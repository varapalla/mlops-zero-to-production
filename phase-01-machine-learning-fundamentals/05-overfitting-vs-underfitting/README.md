# 05 — Overfitting vs Underfitting

A useful model learns patterns that generalize to new examples, rather than memorizing training records or being too simple to learn useful patterns.

## Overfitting

Overfitting occurs when a model fits the training data very closely, including noise or accidental details. Training performance is strong, but performance on unseen data is noticeably worse.

Example:

| Dataset | Accuracy |
|---|---:|
| Training | 99% |
| Validation | 72% |
| Test | 70% |

Possible ways to reduce overfitting:

- Collect more representative data.
- Reduce model complexity.
- Use regularization.
- Use cross-validation for model selection.
- Apply early stopping where appropriate.
- Remove leakage and investigate irrelevant features.

## Underfitting

Underfitting occurs when a model is too simple or insufficiently trained to capture important patterns. It performs poorly on both training and unseen data.

Example:

| Dataset | Accuracy |
|---|---:|
| Training | 65% |
| Validation | 63% |
| Test | 62% |

Possible ways to reduce underfitting:

- Try a more suitable model.
- Add useful features.
- Increase model capacity when justified.
- Reduce excessive regularization.
- Check whether training has converged.

## Bias and variance intuition

- High bias is often associated with models that are too simple.
- High variance is often associated with models that are overly sensitive to the training sample.

The goal is not to maximize training accuracy. The goal is reliable performance on data that represents real use.

## Check your understanding

1. What pattern suggests overfitting?
2. What pattern suggests underfitting?
3. Name two ways to reduce overfitting.
4. Why is training accuracy alone insufficient?
