import unittest
from evaluation_demo import evaluate

class EvaluationTests(unittest.TestCase):
    def test_synthetic_example(self):
        m = evaluate([1,0,1,0,1,0,0,1], [1,1,1,0,0,0,0,1])
        self.assertEqual((m.tp,m.fp,m.tn,m.fn),(3,1,3,1))
        self.assertAlmostEqual(m.precision, .75)
        self.assertAlmostEqual(m.recall, .75)
        self.assertAlmostEqual(m.f1, .75)

    def test_undefined_precision(self):
        m = evaluate([0,1], [0,0])
        self.assertIsNone(m.precision)
        self.assertEqual(m.recall, 0)
        self.assertEqual(m.f1, 0)

    def test_invalid_labels(self):
        for actual,predicted in [([],[]),([1],[0,1]),([2],[1]),([True],[1])]:
            with self.subTest(actual=actual,predicted=predicted), self.assertRaises(ValueError):
                evaluate(actual,predicted)

if __name__ == "__main__":
    unittest.main()
