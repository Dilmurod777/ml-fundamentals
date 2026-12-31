"""Stage 1: logistic regression from scratch.

Skeleton only: signatures, shapes and TODOs. Fill in each body.

Conventions:
- X: float64 array, shape (n, d), features standardized on the training split
- y: int array, shape (n,), values in {0, 1}
- w: float64 array, shape (d,); b: float
"""

from __future__ import annotations

import numpy as np


def sigmoid(z: np.ndarray) -> np.ndarray:
    """Return 1 / (1 + exp(-z)) without overflowing on large |z|."""
    raise NotImplementedError("stage 1")


def loss(X, y, w, b, l2=0.0):
    """Mean binary cross-entropy plus (l2 / 2) * ||w||^2.

    p = sigmoid(X @ w + b)
    L = -(1/n) * sum(y * log(p) + (1 - y) * log(1 - p)) + (l2 / 2) * sum(w^2)
    """
    raise NotImplementedError("stage 1")


def gradients(X, y, w, b, l2=0.0):
    """Return (dL/dw, dL/db).

    With p = sigmoid(X @ w + b), err = p - y, n = len(y):
      dL/dw = (1/n) * X.T @ err + l2 * w
      dL/db = (1/n) * sum(err)
    """
    raise NotImplementedError("stage 1")


def fit(X, y, lr=0.1, steps=2000, l2=0.0):
    """Batch gradient descent from w = 0, b = 0.

    Return (w, b, history) where history holds the loss before each step.
    """
    raise NotImplementedError("stage 1")


def predict_proba(X, w, b):
    """Return p(y = 1 | x)."""
    raise NotImplementedError("stage 1")
