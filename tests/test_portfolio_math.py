import unittest

import numpy as np

from portfolio_math import markowitz_objective


class PortfolioMathTests(unittest.TestCase):
    def test_regularization_penalizes_concentration(self):
        expected = np.array([0.1, 0.1])
        covariance = np.zeros((2, 2))
        concentrated = markowitz_objective([1, 0], expected, covariance, 1, 0.5)
        diversified = markowitz_objective([0.5, 0.5], expected, covariance, 1, 0.5)
        self.assertGreater(concentrated, diversified)

    def test_objective_includes_variance_and_return(self):
        value = markowitz_objective([0.5, 0.5], [0.1, 0.2], np.eye(2), 2)
        self.assertAlmostEqual(value, 0.85)


if __name__ == "__main__":
    unittest.main()
