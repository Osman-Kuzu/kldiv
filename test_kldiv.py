import math
import unittest
import kldiv as m

class T(unittest.TestCase):
    def test_same(self):
        self.assertAlmostEqual(m.kl([0.5, 0.5], [0.5, 0.5]), 0.0)

    def test_known(self):
        got = m.kl([0.9, 0.1], [0.5, 0.5])
        expect = 0.9 * math.log(0.9 / 0.5) + 0.1 * math.log(0.1 / 0.5)
        self.assertAlmostEqual(got, expect)

    def test_zero_q(self):
        with self.assertRaises(ValueError):
            m.kl([1.0, 0.0], [1.0, 0.0])


    def test_js_same(self):
        self.assertAlmostEqual(m.js_distance([0.5, 0.5], [0.5, 0.5]), 0.0)

if __name__ == "__main__":
    unittest.main()
