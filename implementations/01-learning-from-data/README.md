# Stage 1: Learning from data

Status: in progress (started 2027-01-01).

Papers and context: [reading-list.md, Stage 1](../../reading-list.md#stage-1-learning-from-data).

## Project

Logistic regression from scratch with gradient descent and L2 on a tabular
dataset; bias-variance curves over polynomial degree; a decision tree and a
small random forest compared with scikit-learn on the same split.

Data: scikit-learn `load_breast_cancer`; a synthetic polynomial. See
[datasets.md](../../datasets.md).

## First paper

Geman, Bienenstock & Doursat (1992), Neural Networks and the Bias/Variance
Dilemma. Initial notes:
[notes/01-geman-1992-bias-variance.md](notes/01-geman-1992-bias-variance.md).

## In this folder

| Path | What it is |
|---|---|
| `notes/01-geman-1992-bias-variance.md` | first-paper notes and a small measurement sketch |
| `src/logistic_regression.py` | skeleton: signatures, shapes and TODOs; bodies not written |

No run results yet. This README gains the run command, the measured result and
the main snippet as the project lands.
