"""A thing that goes up or down a hill goes on the way the picture has for it (bie/brain/chhaya_film.track; the player's onRoad). The world is ours, of no book."""
import unittest

from bie.brain import chhaya_film

GAADI = {"id": "gaadi", "name": "Khilauna gaadi", "box": [8.0, 70.0, 16.0, 78.0], "seen": "side"}
RASSI = {"id": "rassi", "name": "Kheenchne wali rassi", "box": [16.0, 20.0, 60.0, 78.0], "seen": "side"}
DHALAN = [[17.0, 76.0], [30.0, 58.0], [45.0, 38.0], [58.0, 22.0]]


def world(**at):
    return {"at": {"choti": [60.0, 20.0], "ghar": [90.0, 80.0], **at}, "parts": [GAADI, RASSI]}


class ApniRaah(unittest.TestCase):
    def test_the_way_begins_by_the_thing_and_ends_where_it_goes(self):
        got = chhaya_film.track(world(**{"Kheenchne wali rassi": DHALAN}), [RASSI, GAADI], [60.0, 20.0])
        self.assertEqual((got["goes"], got["of"]), ("gaadi", chhaya_film.norm("Kheenchne wali rassi")))      # the rope up the hill is the way, and goes nowhere
        self.assertEqual(got["road"][0], DHALAN[0])
        self.assertEqual(got["road"][-1], [60.0, 20.0])

    def test_a_way_drawn_from_its_far_end_is_walked_from_the_near_one(self):
        got = chhaya_film.track(world(dhalan=DHALAN[::-1]), [GAADI], [60.0, 20.0])
        self.assertEqual(got["road"][0], DHALAN[0])

    def test_no_way_is_made_up(self):
        self.assertEqual(chhaya_film.track(world(dhalan=DHALAN), [GAADI], [90.0, 80.0]), {})                 # it does not lead there
        self.assertEqual(chhaya_film.track(world(dhalan=DHALAN[2:]), [GAADI], [60.0, 20.0]), {})             # two points are no way
        self.assertEqual(chhaya_film.track(world(), [GAADI], [60.0, 20.0]), {})
        self.assertEqual(chhaya_film.track(world(dhalan=DHALAN), [GAADI], None), {})


if __name__ == "__main__":
    unittest.main()
