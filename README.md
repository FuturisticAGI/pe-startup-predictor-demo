# Private Equity Startup Prediction — Finance AI Portfolio

**FuturisticAGI | Applied AI for private equity research**

This public portfolio demonstrates an area of my personal AI project work: exploring machine learning in the context of startup outcome prediction. The goal is to investigate how quantitative research can supplement, rather than replace, expert due diligence.

## Illustrative workflow

```mermaid
flowchart LR
    A[Illustrative inputs] --> B[Data preparation] --> C[Candidate models] --> D[Evaluation] --> E[Human review]
```

This is a generic educational workflow, not a disclosure of the underlying private model or its architecture.

## Selected research methodology

The original academic project presentation describes an exploratory comparison of established machine-learning approaches for historical startup outcomes. The following describes research methods, not proprietary implementation details or independently reproduced performance.

| Technique | Research purpose |
|---|---|
| Logistic regression | Interpretable classification baseline |
| Random forest | Nonlinear ensemble comparison |
| Support vector machine (SVM) | Margin-based classification |
| K-nearest neighbours (KNN) | Similarity-based baseline |
| SHAP explainability | Interpret model outputs and investigate feature contributions |
| Survival analysis | Explore time-to-outcome patterns using Kaplan–Meier and Cox proportional hazards techniques |

## Research interpretation and evaluation

The historical binary classification task examines acquisition versus closure. Acquisition is not necessarily a profitable investment exit or evidence of positive returns. Other outcome statuses and censored observations require appropriate treatment.

Reliable forward-looking evaluation requires avoiding post-outcome information and other data leakage, fitting preprocessing exclusively on training data, and evaluating unseen periods and populations. Numerical model-performance claims are withheld pending reconciliation of differing accuracy summaries in the original project presentation and reproduction of the evaluation. Neither investment performance nor readiness for deployment is asserted.

## Runnable educational example

```bash
python evaluation_demo.py
python -m unittest -v
```

The independent example uses invented labels and predictions to explain confusion-matrix counts, precision, recall and F1. It does not train a model, rank actual startups or represent original project performance. No investment recommendation or returns are implied.

Python 3.10+; no external packages required.

## Disclosure boundary

The original notebooks, data, implementation, model artifacts, feature design, scoring rules, numerical model-performance results and commercial product strategy are not included. No production performance or deployment is claimed.

Project direction and finance problem framing by FuturisticAGI; public educational example and documentation developed with AI assistance.

No commercial-use license has been granted in this showcase. Contact the repository owner about collaboration or reuse.
