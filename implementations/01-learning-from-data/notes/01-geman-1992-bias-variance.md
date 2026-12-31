# Geman, Bienenstock & Doursat (1992): bias and variance

Paper: _Neural Networks and the Bias/Variance Dilemma_, Neural Computation 4(1),
1-58. [PDF](https://web.mit.edu/6.435/www/Geman92.pdf) ·
[DOI](https://doi.org/10.1162/neco.1992.4.1.1)

## The claim

A feedforward network trained by backpropagation is a nonparametric regression
estimator. For squared loss, the expected error at a point splits into
irreducible noise, squared bias and variance.

```
y = f(x) + e,   E[e] = 0,   Var(e) = sigma^2
f_D = estimator fit on training set D

expected error = noise + bias^2 + variance
               = sigma^2
                 + (E_D[f_D(x)] - f(x))^2
                 + E_D[(f_D(x) - E_D[f_D(x)])^2]
```

- Bias: how far the average prediction is from the true function.
- Variance: how much the prediction moves when the training set changes.
- Noise: the part no model can remove.

## What the paper argues

- A flexible fit has low bias and high variance. Without a model, the number of
  samples needed grows quickly with dimension.
- A constrained fit trades some bias for lower variance. Stronger assumptions
  need less data, and wrong assumptions leave error on the table.
- More data lowers variance; faster hardware does not.
- The learning rule does not remove the dilemma. Useful bias comes from
  representation: what the model is built to see.

## How this connects to the stage project

Polynomial degree is a small lever on the trade-off: a low degree underfits
(high bias), a high degree chases noise (high variance). L2 shrinks the
coefficients, buying lower variance at the cost of some bias.

A measurement sketch:

```python
# preds has shape (n_fits, n_points); each row is fit on a resampled train set
bias2 = (preds.mean(axis=0) - y_true) ** 2
variance = preds.var(axis=0)
# expected error on fresh noise = noise + bias2 + variance
```

## Questions to answer before moving on

1. Where does the decomposition use squared loss, and what replaces it for
   0-1 loss?
2. Why does a nonparametric estimator need so many samples as dimension grows?
3. What is the difference between the variance of the estimator and the
   variance of the noise?
