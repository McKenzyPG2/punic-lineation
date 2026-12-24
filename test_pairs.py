import unittest
from math import log
from scripts.reproduce import summarise

class Pairs(unittest.TestCase):
    def setUp(self):
        # The equal pair occupies an off-diagonal position in the candidate grid.
        self.d = dict(cats=[55], cand1=[[2, 4]], cand2=[[[1, 2], [3]]], y=[1],
                      logp={m: [[[log(a), log(b)], [log(.25), None]]]
                            for m,a,b in [("M2",.5,.25),("M3",.25,.5)]})

    def test_summary(self):
        self.assertEqual(summarise(self.d), dict(pairs=1, observed_equal=1,
            expected_equal={"M2":.25, "M3":.5}, mean_gain_nats=.693))

    def test_invalid_mass(self):
        self.d["logp"]["M3"][0][0][0] = 0
        with self.assertRaises(ValueError):
            summarise(self.d)

    def test_missing_observation(self):
        self.d["y"] = [3]
        with self.assertRaises(ValueError):
            summarise(self.d)
