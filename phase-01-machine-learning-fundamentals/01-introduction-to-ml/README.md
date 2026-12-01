# 01 — Introduction to Machine Learning

## What is machine learning?

Machine learning (ML) is a field in which a computer learns patterns from examples and uses those patterns to make predictions or decisions on new data.

For example, a bank may have historical loan applications with information such as income, existing debt, and whether each customer later defaulted. An ML algorithm can learn relationships in that history and estimate the risk for a new application.

## Rule-based programming vs ML

**Rule-based programming:** A developer writes explicit rules.

```python
if monthly_income < 20000 and existing_loans > 3:
    risk = "high"
```

**Machine learning:** We provide examples and known outcomes. A learning algorithm fits a model to patterns in those examples.

The model is not automatically correct or fair. It must be evaluated on representative data and monitored after deployment.

## Key vocabulary

- **Dataset:** A collection of examples or records.
- **Sample / observation:** One row or example.
- **Feature:** An input variable used to make a prediction.
- **Target / label:** The answer the model is trained to predict in supervised learning.
- **Algorithm:** The learning procedure, such as a decision tree.
- **Model:** The learned result of applying an algorithm to training data.
- **Inference:** Using a trained model to make predictions.
- **Training:** The process of fitting a model to data.

## A simple lifecycle

1. Gather and inspect data.
2. Prepare features and target.
3. Train a model.
4. Evaluate on data not used to fit it.
5. Package and serve the model.
6. Monitor predictions, data quality, latency, and model quality.

## Why this matters to MLOps

MLOps applies software engineering, automation, infrastructure, testing, security, and monitoring practices to the ML lifecycle. A DevOps engineer's experience with CI/CD, containers, cloud, IaC, observability, and reliability is highly relevant.

## Check your understanding

1. How is a learned model different from a hand-written `if` statement?
2. What is the difference between training and inference?
3. Why should a model be tested on data it did not train on?
