import ast
import unittest
from pathlib import Path

import numpy as np


def load_momentum_score():
    path = Path(__file__).parents[1] / "etf_rotation.py"
    tree = ast.parse(path.read_text(encoding="utf-8"))
    function = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "momentum_score")
    namespace = {"np": np}
    exec(compile(ast.Module(body=[function], type_ignores=[]), str(path), "exec"), namespace)
    return namespace["momentum_score"]


class EtfRotationTests(unittest.TestCase):
    def test_rising_prices_outscore_falling_prices(self):
        score = load_momentum_score()
        volume = np.linspace(100, 120, 25)
        self.assertGreater(score(np.linspace(10, 12, 25), volume), score(np.linspace(12, 10, 25), volume))

    def test_invalid_history_is_rejected(self):
        score = load_momentum_score()
        self.assertEqual(score([1, 2], [10, 11]), float("-inf"))


if __name__ == "__main__":
    unittest.main()
