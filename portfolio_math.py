"""Pure portfolio helpers shared by platform-hosted strategies."""

import numpy as np


def markowitz_objective(weights, expected_returns, covariance, risk_aversion, regularization=0.0):
    """Mean-variance objective with L2 diversification regularization."""
    weights = np.asarray(weights, dtype=float)
    expected_returns = np.asarray(expected_returns, dtype=float)
    covariance = np.asarray(covariance, dtype=float)
    variance = weights @ covariance @ weights
    expected = weights @ expected_returns
    return float(risk_aversion * variance - expected + regularization * (weights @ weights))
