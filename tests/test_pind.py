"""Pind: small solid bodies made by code (bie/brain/pind.py)."""
import unittest

from bie.brain import pind


class ABody(unittest.TestCase):
    def test_each_kind_is_a_solid_on_a_clear_ground(self):
        import numpy as np
        for roop in pind.ROOP:
            a = np.asarray(pind.pind(roop, "blue", "x", 96)).astype(float)
            self.assertEqual(a.shape, (96, 96, 4))
            full = a[..., 3] > 250
            self.assertGreater(full.mean(), 0.07, roop)
            self.assertEqual(a[0, 0, 3], 0)
            light = a[..., :3][full].mean(axis=1)
            self.assertGreater(light.max() - light.min(), 90, roop)               # lit on one side, in shade on the other

    def test_the_same_name_has_the_same_body(self):
        self.assertEqual(pind.chitra("protein", "blue", "a", 64), pind.chitra("protein", "blue", "a", 64))
        self.assertNotEqual(pind.chitra("protein", "blue", "a", 64), pind.chitra("protein", "blue", "b", 64))
        self.assertNotEqual(pind.chitra("protein", "blue", "a", 64), pind.chitra("protein", "#c02020", "a", 64))

    def test_a_kind_that_is_not_known_is_said(self):
        with self.assertRaises(ValueError):
            pind.chitra("ghoda")


if __name__ == "__main__":
    unittest.main()
