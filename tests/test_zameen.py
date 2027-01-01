"""A line in metres stands in its real place (bie/brain/zameen.py; NIYAM PH-1, PH-10, TG-151): the tests' own tower, road and ball, of no book."""
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from bie.brain import manch, naap_aankh, soch_film, vastu, zameen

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

    def test_a_line_that_helps_a_graph_or_shares_its_picture_has_no_place(self):
        """The photograph would lie under the graph's numbers (2.2 c line 27) or push the board (2.2 a line 31)."""
        graph, board = {"naam": "Ghadi ka graph", "card": "naap.graph", "maan": {}}, {"naam": "Sawaal", "card": "naap.board", "maan": {}}
        self.assertEqual(zameen.kahan([KHADI, GEND, graph], KISKA, MODEL), {})
        self.assertEqual(zameen.kahan([LETI, GAADI, board], KISKA, MODEL), {})
        self.assertIn("Oonchai", zameen.kahan([KHADI, GEND, board], KISKA, MODEL))              # beside an upright line there is room for a board

    def test_a_line_in_its_place_stands_clear_of_the_question_and_the_subtitles(self):
        self.assertGreater(soch_film.khaane_do([LETI], True)["Raasta"][1], soch_film.khaane_do([LETI])["Raasta"][1])      # less field, more of what stands over the road
        up = soch_film.ZAMEEN_PAR
        self.assertGreater(up["hat_y"] - up["chaudai"] / 2, vastu.ASK_FOOT * vastu.HIGH / 100)
        self.assertLess(up["hat_y"] + up["chaudai"] / 2, soch_film.FOOT * vastu.HIGH)

    def test_a_ball_thrown_up_stands_on_the_roof_and_one_that_falls_goes_down_beside_the_wall(self):
        """The wall ended 4 m before the ball's way, which hung in the air (2.4 g)."""
        way = lambda *ty: {"naam": "Raasta", "card": "naap.raasta", "par": "Oonchai", "maan": {"se": 0, "tak": 5, "alag": 1, "hat_x": -21}, "taar": {"ty": [list(k) for k in ty], "bagal": soch_film.bagal_dhaaga([list(k) for k in ty], ty[0][0], ty[-1][0], 0.62)}}
        up, down = way((0, 25, 20), (5, 0, -30)), way((0, 25, 0), (2, 5, -20))
        self.assertAlmostEqual(zameen._lautna(up), soch_film.RAAH)              # it comes down beside where it went up
        self.assertEqual(zameen._lautna(down), 0)
        line = dict(KHADI)
        self.assertAlmostEqual(zameen._kinara({"cheezein": [line, up]}, line), 16 - soch_film.RAAH / 2, delta=0.1)      # under it: the way starts at 16, on the roof
        self.assertAlmostEqual(zameen._kinara({"cheezein": [line, down]}, line), 16 + 1, delta=0.1)    # clear of the wall
        self.assertEqual(zameen._kinara({"cheezein": [line]}, line), 6.5)

    def test_it_stands_still_through_the_whole_film(self):
        """Its building would grow and leave the frame when a board comes beside it (2.4 g line 36)."""
        board = {"naam": "Sawaal", "card": "naap.board", "maan": {"p1": "y = 20 m"}}
        _, seats = soch_film.baithao([KHADI, GEND, board], MODEL, [({"Oonchai"}, 1.5), ({"Oonchai", "Sawaal"}, 1.5)], soch_film.JAGAH)
        self.assertTrue(all("Oonchai" not in s or not s["Oonchai"] for s in seats), seats)
        _, seats = soch_film.baithao([KHADI, GEND, board], MODEL, [({"Oonchai"}, 1.5), ({"Oonchai", "Sawaal"}, 1.5)])
        self.assertTrue(any(s.get("Oonchai") for s in seats))            # on the plain ground it makes room

    def test_a_name_that_lies_on_another_dot_is_seen(self):
        dot = lambda naam, at, kahan: {"naam": naam, "card": "naap.bindu", "par": "Oonchai", "maan": {"maan": 20, "naam": naam, "ank": 0, "naam_kahan": kahan, "hat_x": at, "dikhe": 1}}
        def on(kahan):
            return vastu.things({"cheezein": [dict(KHADI, x=40, y=47), dot("jaate hue", -16, 1), dot("aate hue", -8, kahan)], "tasveer": "neela"})
        self.assertEqual([bool(vastu.kiska_naam(on(k), "aate hue")) for k in (1, 2)], [False, True])            # at its right, and at its left, where the other dot is

    # what the first Physics film showed on the screen (film 2.4 g, 1 January 2027; NIYAM TG-202 to TG-204)
    def test_how_high_the_roof_is_stands_on_the_building(self):
        """"Baayi taraf 25 m ka nishaan hai: chhat ki height" drew its bar at the right of the scale, and the building stood at the left with nothing on it."""
        bar = lambda naam, lambai, **m: {"naam": naam, "card": "naap.patti", "par": "Oonchai", "maan": {"shuru": 0, "lambai": lambai, "hat_x": -0.5, **m}}
        got = {x["naam"]: x["maan"] for x in zameen.lagao({"cheezein": [KHADI, GEND, bar("Chhat", 30), bar("Aadha", 15), bar("Khisaka", 30, hat_x=20), bar("Upar se", 30, shuru=5)]}, KISKA, MODEL)["cheezein"]}
        per = 35 / 40
        edge = float(got["Oonchai ki jagah"]["src"].split(":")[2]) * per                # the building's right edge, left of the line
        self.assertTrue(-edge - 0.8 * 30 * per < got["Chhat"]["hat_x"] < -edge, got["Chhat"])
        self.assertEqual([got[k]["hat_x"] for k in ("Aadha", "Khisaka", "Upar se")], [-0.5, 20, -0.5])      # another height, one that has its own seat, one that does not begin at the ground
        flat = zameen.lagao({"cheezein": [KHADI, bar("Chhat", 30)]}, KISKA, MODEL)["cheezein"]
        self.assertEqual(flat[1]["maan"]["hat_x"], -0.5)                                # no building there

    def test_the_ground_itself_is_lit_when_the_ground_is_spoken_of(self):
        spec = zameen.lagao({"cheezein": [KHADI, GEND]}, KISKA, MODEL)
        lit = lambda word: {"badlo": "Oonchai", "maan": {"roshan": 1}, "shabd": word}
        pal = lambda cheez, dikhe: {"shabd": "neeche", "cheez": cheez, "kriya": "chamakna", "dikhe": dikhe}
        rows = [{"n": 1, "pal": [pal("Oonchai", "zameen ki lakeer chamke")]}, {"n": 2, "pal": [pal("Oonchai", "zameen se upar ki line chamke")]}, {"n": 3, "pal": [pal("Khula maidan", "chamke")]}]
        lines = {str(k): [lit("neeche")] for k in (1, 2, 3)}
        zameen.roshni(lines, rows, spec)
        self.assertEqual(lines["1"], [{"badlo": "Oonchai ki jagah", "maan": {"roshan": 1}, "shabd": "neeche"}])
        self.assertEqual([(e["badlo"], e["maan"]["roshan"]) for e in lines["2"]], [("Oonchai ki jagah", 0), ("Oonchai", 1)])      # the next line lets it go; what rises from the ground is the scale
        self.assertEqual(lines["3"][0]["badlo"], "Oonchai ki jagah")
        bare = {"1": [lit("neeche")]}
        zameen.roshni(bare, rows[:1], {"cheezein": [KHADI, GEND]})
        self.assertEqual(bare["1"], [lit("neeche")])                                    # no place there: the scale, as before
        world = vastu.things({"cheezein": [dict(x, x=40, y=47) if not x.get("par") else x for x in spec["cheezein"]], "tasveer": "neela"})
        shown = lambda: len([g for g in naap_aankh._marks(world, "Oonchai ki jagah") if g["op"] > 0])
        before = shown()
        vastu.change(world, "Oonchai ki jagah", {"roshan": 1})
        self.assertEqual(shown(), before + 2)

    def test_only_ground_is_carried_on_as_ground(self):
        """The bushes at the field's far end came again under the foot, turned over, as a dark band behind the subtitles."""
        from PIL import Image, ImageDraw
        plate = tower()
        d = ImageDraw.Draw(plate)
        d.rectangle([340, round(0.86 * 540), 960, round(0.945 * 540)], fill=(30, 60, 20))      # bushes, down to less than a fourteenth from the picture's foot
        self.assertAlmostEqual(zameen._zameen_ki_kataar(plate), 540 - round(0.945 * 540), delta=3)
        long = zameen._aage(plate, 0, 400)
        under = long.crop((400, 545, 960, 940))
        self.assertTrue(all(low > ours - 25 and high < ours + 25 for (low, high), ours in zip(under.getextrema(), (120, 100, 80))), under.getextrema())
        self.assertEqual(long.size, (960, 940))
        self.assertGreaterEqual(zameen._zameen_ki_kataar(Image.new("RGB", (40, 60), (9, 9, 9))), 20)



if __name__ == "__main__":
    unittest.main()
