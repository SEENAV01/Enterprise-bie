"""A line in metres stands in its real place (bie/brain/zameen.py; NIYAM PH-1, PH-10, TG-151): the tests' own tower, road and ball, of no book."""
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from bie.brain import manch, soch_film, vastu, zameen

MODEL = {"schema": "bie.gati/1", "heading": ["9.9"], "ikai": {"x": "m", "t": "s", "v": "m/s", "a": "m/s²"}, "had": "",
         "cheezein": {"gend": {"naam": "Tower se phenki ball", "chhota": "ball"}, "gaadi": {"naam": "Laal car", "chhota": "gaadi"}, "patra": {"naam": "Ek khayaali cheez"}},
         "gati": {"gend": [{"t": [0, 3], "x0": "30", "v0": "10", "a": "-10"}], "gaadi": [{"t": [0, 6], "x0": "20", "v0": "10", "a": "0"}]},
         "drishya": [{"naam": "Tower", "jagah": "imarat", "cheez": ["gend"], "sthir": [{"naam": "imarat", "x": [0, 30]}]}, {"naam": "Sadak", "jagah": "sadak", "cheez": ["gaadi"]}]}
KHADI = {"naam": "Oonchai", "card": "naap.rekha", "maan": {"naam": "y (m)", "se": 0, "tak": 40, "kadam": 5, "khadi": 1, "dikhe": 1}}
LETI = {"naam": "Raasta", "card": "naap.rekha", "maan": {"naam": "x (m)", "se": 0, "tak": 100, "kadam": 20, "dikhe": 1}}
GEND = {"naam": "Gend ki ball", "card": "naap.bindu", "par": "Oonchai", "maan": {"maan": 30, "dikhe": 1}}
GAADI = {"naam": "Gaadi", "card": "naap.gaadi", "par": "Raasta", "maan": {"maan": 20, "dikhe": 1}}
KISKA = {"Gend ki ball": "gend", "Gaadi": "gaadi"}


def tower(roof=0.2):
    """A plate as the manch orders it: the building in the left third, sky, and its foot at 0.92."""
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (960, 540), (150, 180, 210))
    d = ImageDraw.Draw(im)
    d.rectangle([0, round(0.92 * 540), 960, 540], fill=(120, 100, 80))
    d.rectangle([40, round(roof * 540), round(zameen.IMARAT_KINARA * 960), round(0.92 * 540)], fill=(90, 88, 84))
    return im


def sadak():
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (960, 540), (150, 180, 210))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 300, 960, 540], fill=(60, 110, 40))
    d.rectangle([0, 360, 960, 430], fill=(110, 110, 110))
    return im


class InItsPlace(unittest.TestCase):
    def test_a_line_whose_motion_has_a_place_is_known_and_no_other(self):
        self.assertEqual(zameen.kahan([KHADI, GEND], KISKA, MODEL), {"Oonchai": {"jagah": "imarat", "unchai": 30.0, "cheez": "gend"}})
        self.assertEqual(zameen.kahan([LETI, GAADI], KISKA, MODEL)["Raasta"]["jagah"], "sadak")
        for things, why in (([dict(KHADI, maan=dict(KHADI["maan"], naam="v (m/s)")), GEND], "not metres"), ([dict(LETI, maan=dict(LETI["maan"], tak=200000)), GAADI], "far too long"), ([dict(LETI), dict(GEND, par="Raasta")], "a tower does not lie"),
                            ([KHADI, dict(GEND, par="Aur")], "it is on another line"), ([KHADI], "nobody moves on it")):
            self.assertEqual(zameen.kahan(things, KISKA, MODEL), {}, why)
        self.assertEqual(zameen.kahan([KHADI, GEND], KISKA, dict(MODEL, drishya=[])), {})
        self.assertEqual(zameen.kahan([KHADI, GEND], KISKA, None), {})

    def test_the_place_stands_on_its_line_and_the_thing_is_the_real_one(self):
        got = zameen.lagao({"cheezein": [KHADI, GEND]}, KISKA, MODEL)["cheezein"]
        place = next(x for x in got if x["card"] == zameen.CARD)
        self.assertEqual((place["par"], place["maan"]["src"].split(":")[:2]), ("Oonchai", ["imarat", "30"]))
        self.assertTrue(next(x for x in got if x["naam"] == "Gend ki ball")["maan"]["asli"].startswith("mover:ball"))
        self.assertTrue(next(x for x in zameen.lagao({"cheezein": [LETI, GAADI]}, KISKA, MODEL)["cheezein"] if x["naam"] == "Gaadi")["maan"]["asli_ulta"].endswith(":ulta"))
        self.assertEqual(zameen.lagao({"cheezein": got}, KISKA, MODEL)["cheezein"], got)              # laid once
        self.assertEqual(sorted(zameen.chahiye([{"cheezein": got}])), sorted({"plate-" + manch.JAGAH_PLATE["imarat"], place and next(x for x in got if x["naam"] == "Gend ki ball")["maan"]["asli"].split(":")[1]}))
        vastu.things({"cheezein": [dict(x, x=40, y=47) if not x.get("par") else x for x in got], "tasveer": "neela"})      # a world the cards can draw

    def test_the_roof_is_at_its_height_on_the_line(self):
        """Measured on the picture: the row where the building begins is as many metres above the foot as the model says, whatever the plate."""
        for tall, roof in ((30, 0.2), (12, 0.35)):
            src = f"imarat:{tall}:7:68"
            size, im = zameen.naap(src), zameen.banao(src, tower(roof))
            per = im.height / size["uncha"]
            foot, col = size["gy"] * im.height, round(size["ax"] * im.width - 7 * per - 3 * per)
            own = im.getpixel((col, round(foot - tall * per / 2)))
            top = next(y for y in range(im.height) if sum(abs(a - b) for a, b in zip(im.getpixel((col, y)), own)) < 12)
            self.assertAlmostEqual((foot - top) / per, tall, delta=0.06 * tall)

    def test_the_road_lies_under_its_line(self):
        src = "sadak:0:100"
        size, im = zameen.naap(src), zameen.banao(src, sadak())
        self.assertAlmostEqual(im.width / im.height, size["lamba"] / size["uncha"], delta=0.02)
        r, g, b = im.getpixel((im.width // 2, round(size["gy"] * im.height)))
        self.assertLess(max(r, g, b) - min(r, g, b), 40)              # grey: the road, not the field nor the sky

    def test_what_has_no_picture_is_drawn_as_before(self):
        film = {"shots": [{"id": "s1", "vastu": deepcopy(zameen.lagao({"cheezein": [KHADI, GEND]}, KISKA, MODEL)["cheezein"])}]}
        with tempfile.TemporaryDirectory() as tmp:
            plate = Path(tmp, "p.png")
            tower().save(plate)
            made, gone = zameen.hisse(film, {"plate-" + manch.JAGAH_PLATE["imarat"]: plate})
        self.assertEqual((len(made), len(gone)), (1, 1))               # the place came, the ball's picture did not
        zameen.bina(film, made)
        by = {x["naam"]: x["maan"] for x in film["shots"][0]["vastu"]}
        self.assertEqual(by["Gend ki ball"]["asli"], "")
        self.assertTrue(by["Oonchai ki jagah"]["src"])

    def test_the_line_has_more_room_where_its_place_is_seen(self):
        plain, there = soch_film.khaane_do([KHADI]), soch_film.khaane_do([KHADI], True)
        self.assertGreater(there["Oonchai"][2], plain["Oonchai"][2])
        self.assertGreater(soch_film.khaane_do([LETI], True)["Raasta"][1], soch_film.khaane_do([LETI])["Raasta"][1])      # less field, more of what stands over the road


if __name__ == "__main__":
    unittest.main()
