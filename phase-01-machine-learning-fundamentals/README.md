# MLOps Zero to Production — Phase 01: Machine Learning Fundamentals

This phase introduces the core ideas behind machine learning using beginner-friendly explanations and a banking loan-default example.

## Learning objectives

By the end of this phase, you should be able to:

- Explain machine learning and distinguish it from rule-based programming.
- Compare supervised and unsupervised learning.
- Distinguish classification from regression.
- Explain training, validation, and test datasets.
- Recognize overfitting and underfitting.
- Calculate and interpret common classification and regression metrics.
- Explain features, targets, and basic feature engineering.
- Run a small end-to-end classification example with scikit-learn.

## Repository contents

```text
phase-01-ml-fundamentals/
├── README.md
├── 01-introduction-to-ml/
│   └── README.md
├── 02-supervised-vs-unsupervised/
│   └── README.md
├── 03-classification-vs-regression/
│   └── README.md
├── 04-training-validation-testing/
│   └── README.md
├── 05-overfitting-vs-underfitting/
│   └── README.md
├── 06-model-evaluation-metrics/
│   └── README.md
├── 07-feature-engineering/
│   └── README.md
├── examples/
│   ├── requirements.txt
│   ├── loan_default_classification.py
│   └── regression_metrics.py
├── data/
│   └── sample_loan_data.csv
├── exercises/
│   └── exercises.md
├── quiz/
│   └── quiz.md
└── validation.md
```

## Prerequisites

- Basic computer and command-line skills.
- Python 3.10 or later recommended.
- No previous machine-learning experience required.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS/Linux
# .venv\Scripts\activate       # Windows PowerShell

pip install -r examples/requirements.txt
python examples/loan_default_classification.py
python examples/regression_metrics.py
```

The sample data is synthetic and intended only for learning. It must not be used for real lending decisions.

## Suggested learning order

Read the seven topic folders in numerical order. Then run the examples, complete the exercises, take the quiz, and use `validation.md` to decide whether you are ready for Phase 02.

## Important ML workflow

1. Define the prediction problem.
2. Collect and understand data.
3. Identify features and target.
4. Split data into training, validation, and test sets.
5. Preprocess data using transformations fitted only on training data.
6. Train candidate models.
7. Tune model choices using validation data or cross-validation.
8. Evaluate once on the held-out test set.
9. Document limitations before considering deployment.

## Next phase

**Phase 02 — Python for Machine Learning:** Python fundamentals, NumPy, Pandas, plotting, notebooks, virtual environments, and testing.
