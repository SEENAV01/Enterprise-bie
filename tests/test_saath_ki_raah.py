"""What moves is on its own way, and the line beside it only reads its height (NIYAM TG-171, TG-172; 1 January 2027). In the rehearsal of 2.4 g the ball ran up and
down the axis while the way it had gone was drawn at the building, somewhere else: two places for one ball. The sentences here are our own; the motion is BIE's own form."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import soch_film, soch_karo, vastu  # noqa: E402
from tests.test_apni_jagah import CHAAL, GEND, KHADI, KIS, NEECHE, RAASTA, UPAR, film  # noqa: E402
from tests.test_saamaan import LINE, MARK, MODEL, pal, there  # noqa: E402
from tests.test_taar import OnTheScreen  # noqa: E402

GHATNE = {"naam": "Gend ka a teer", "card": "naap.teer", "par": LINE["naam"], "maan": {"naam": "a", "ikai": "m/s²", "maan": -10}}
JAATE = {"naam": "Jaate hue ka nishaan", "card": "naap.nishan", "par": LINE["naam"], "maan": {"maan": 25, "naam": "jaate hue"}}
AATE = {"naam": "Aate hue ka nishaan", "card": "naap.nishan", "par": LINE["naam"], "maan": {"maan": 25, "naam": "aate hue"}}
GHADI = {"naam": "Gend ki ghadi", "card": "naap.ghadi", "maan": {}}
OWN = dict(KIS, **{"Gend ka a teer": "ball", "Jaate hue ka nishaan": "ball", "Aate hue ka nishaan": "ball"})


def world(things, ground=soch_film.JAGAH):
    """The world of these things as the film gets it, and the same read by the cards."""
    given = [dict(x, gati=OWN[x["naam"]]) if x["naam"] in OWN else x for x in things]
    spec = soch_film.duniya(soch_film.raaste_par(given, MODEL), MODEL, [], ground)
    return spec, vastu.things(spec)


def at(got, naam):
    """Where the picture has it across, from the line: its own drawing."""
    x = got[naam]
    first = next(g for g in vastu.draw(x["card"], dict(x["maan"], dikhe=1), vastu._chain(got, x)[3]) if g["kind"] == "circle")
    return first["at"][0]


class OneBallOnePlace(unittest.TestCase):
    def test_it_is_on_its_way_at_the_moment_it_is_at(self):
        spec, got = world([KHADI, MARK, UPAR, NEECHE, GEND, RAASTA])
        way = got["Gend ka raasta"]["maan"]
        line = vastu.draw(got["Gend ka raasta"]["card"], dict(way, dikhe=1, tak=5), vastu._chain(got, got["Gend ka raasta"])[3])[0]["at"]      # the way as it is drawn, a point every 1/24 s
        for t, high in ((0, 25), (1, 40), (1.75, 44.6875), (2, 45), (2.25, 44.6875), (4, 25), (5, 0)):
            vastu.change(got, "Laal gend", {"maan": high, "kshan": t})
            i = round(t * 120 / 5)
            self.assertAlmostEqual(at(got, "Laal gend"), way["hat_x"] + line[2 * i], places=2, msg=f"at {t} s")
        self.assertLess(at(got, "Laal gend"), -7)                        # it never goes over the line's numbers
        self.assertTrue(all("raah_x" not in x["maan"] or x["card"] == "naap.bindu" for x in spec["cheezein"]))

    def test_it_goes_straight_up_and_straight_down(self):
        """A way that opened evenly with time looked like a throw across the field; what is thrown straight up does not go sideways, and what falls falls straight."""
        _, got = world([KHADI, GEND, RAASTA])
        side = {}
        for t in (0, 0.5, 1, 3, 4, 5):
            vastu.change(got, "Laal gend", {"maan": 25 + 20 * t - 5 * t * t, "kshan": t})
            side[t] = at(got, "Laal gend")
        self.assertEqual(len({round(side[t], 6) for t in (0, 0.5, 1)}), 1)
        self.assertEqual(len({round(side[t], 6) for t in (3, 4, 5)}), 1)
        self.assertAlmostEqual(side[5] - side[0], soch_film.RAAH)
        falls = [[0, 25, 0], [2, 5, -20]]
        self.assertEqual({k[1] for k in soch_film.bagal_dhaaga(falls, 0, 2, 0.6)}, {0.0})
        bounce = [[0, 5, 0], [1, 0, -10], [1, 0, 8], [2.6, 0, -8]]                   # down, up from the floor, over its top, down
        self.assertEqual([round(t, 6) for t in soch_film.mudne(bounce, 0, 2.6)], [1, 1.8])
        self.assertEqual(soch_film.bagal_dhaaga(bounce, 0, 2.6, 0.6)[-1][1], 2 * soch_film.RAAH)

    def test_going_down_it_is_not_where_it_was_going_up(self):
        _, got = world([KHADI, GEND, RAASTA])
        up = at(got, "Laal gend")
        for high in (45, 25):                                            # no moment is given: along its own motion, over the top
            vastu.change(got, "Laal gend", {"maan": high})
        self.assertAlmostEqual(got["Laal gend"]["maan"]["kshan"], 4)
        self.assertGreater(at(got, "Laal gend"), up + 4)

    def test_without_a_way_it_is_on_the_line(self):
        _, got = world([KHADI, GEND])
        self.assertEqual(at(got, "Laal gend"), 0)
        self.assertFalse(got["Laal gend"]["maan"]["raah"])

    def test_a_level_leads_from_it_to_its_number(self):
        _, got = world([KHADI, GEND, RAASTA])
        x = got["Laal gend"]
        level = next(g for g in vastu.draw(x["card"], dict(x["maan"], dikhe=1), vastu._chain(got, x)[3]) if g["kind"] == "line")
        self.assertEqual(level["at"][1], level["at"][3])
        self.assertLess(level["at"][2], -6)                              # up to the numbers, not over them

    def test_two_moments_at_one_height_are_two_points_of_the_way(self):
        _, got = world([KHADI, GEND, RAASTA, JAATE, AATE])
        self.assertAlmostEqual(at(got, "Aate hue ka nishaan") - at(got, "Jaate hue ka nishaan"), soch_film.RAAH, places=2)
        self.assertAlmostEqual(at(got, "Jaate hue ka nishaan"), at(got, "Laal gend"), places=2)

    def test_the_building_and_the_way_have_room_at_the_left(self):
        things = [dict(x, gati=OWN[x["naam"]]) if x["naam"] in OWN else x for x in (KHADI, GEND, RAASTA, CHAAL, GHATNE)]
        base, _ = soch_film.baithao(things, MODEL, [({LINE["naam"]}, 1.5)], soch_film.JAGAH, [{x["naam"] for x in things}], [[{x["naam"] for x in things}]])
        line, way = (next(x for x in base["cheezein"] if x["naam"] == k) for k in (LINE["naam"], "Gend ka raasta"))
        self.assertGreater(line["x"] + (way["maan"]["hat_x"] + 5) * line["maan"].get("size", 1), 14)


class ItsArrows(unittest.TestCase):
    def test_they_begin_at_the_ball_and_go_with_it(self):
        _, got = world([KHADI, GEND, RAASTA, CHAAL, GHATNE])
        for high, t in ((45, 2), (25, 4)):
            vastu.change(got, "Laal gend", {"maan": high, "kshan": t})
            self.assertAlmostEqual(got["Gend ka teer"]["maan"]["hat_x"], at(got, "Laal gend"), places=2)
            self.assertAlmostEqual(got["Gend ka a teer"]["maan"]["hat_x"], at(got, "Laal gend") + soch_film.TEER_BAGAL, places=2)

    def test_on_the_ground_they_end_at_the_ball_with_their_words_over_them(self):
        """The words at the tip lay on the ball, and under the subtitles (2.4 h lines 8, 20, 25)."""
        _, got = world([KHADI, GEND, RAASTA, GHATNE, CHAAL])
        for k in ("Gend ka teer", "Gend ka a teer"):
            vastu.change(got, k, {"dikhe": 1})
        vastu.change(got, "Laal gend", {"maan": 0, "kshan": 5})
        vastu.change(got, "Gend ka teer", {"maan": -30})
        foot, seen = got[LINE["naam"]]["maan"]["chaudai"] / 2, {}
        for k in ("Gend ka teer", "Gend ka a teer"):
            m, ((y, op),) = got[k]["maan"], self.words(got, k)
            self.assertLessEqual(m["hat_y"] - m["maan"] * m["per"], foot - 2)          # its tip is over the ground
            seen[k] = m["hat_y"] + y
            self.assertEqual(op, 1)
            self.assertLess(y, 0)
        self.assertGreater(abs(seen["Gend ka teer"] - seen["Gend ka a teer"]), 2.4)
        self.assertTrue(soch_karo.teer_kehta(got, [], {"likho": "30 m/s"}))            # and "30 m/s" is not written beside "v = −30 m/s"
        self.assertFalse(soch_karo.teer_kehta(got, [], {"likho": "25 m/s"}))
        self.assertTrue(soch_karo.teer_kehta(got, [], {"likho": "− y"}))
        self.assertFalse(soch_karo.teer_kehta(got, [], {"likho": "−"}))                 # a sign alone is what the line is about: "+" was written on "plus", and nothing on "minus bhi" (2.4 a line 36)

    def words(self, got, naam):
        x = got[naam]
        return [(g["at"][1], g["op"]) for g in vastu.draw(x["card"], dict(x["maan"], dikhe=1), vastu._chain(got, x)[3]) if g["kind"] == "text"]

    def test_two_that_point_one_way_have_their_words_apart(self):
        """"v = −30 m/s" lay over "a = −10 m/s²" at the two tips (2.4 g line 42)."""
        _, got = world([KHADI, GEND, RAASTA, GHATNE, CHAAL])
        for k in ("Gend ka teer", "Gend ka a teer"):
            vastu.change(got, k, {"dikhe": 1})
        vastu.change(got, "Gend ka teer", {"maan": -30})
        (v,), (a,) = self.words(got, "Gend ka teer"), self.words(got, "Gend ka a teer")
        self.assertGreater(abs(v[0] - a[0]), 5)
        vastu.change(got, "Gend ka teer", {"maan": 20})                  # up, and the other down: each at its own tip
        (v,), (a,) = self.words(got, "Gend ka teer"), self.words(got, "Gend ka a teer")
        self.assertTrue(v[0] < 0 < a[0], (v, a))

    def test_the_words_of_an_arrow_that_is_nought_are_not_on_the_ball(self):
        _, got = world([KHADI, dict(GEND, maan=dict(GEND["maan"], bada=1.7)), RAASTA, CHAAL])
        vastu.change(got, "Gend ka teer", {"maan": 0})
        self.assertLess(self.words(got, "Gend ka teer")[0][0], -1.25 * 1.7 - 1)


class OnTheFilm(unittest.TestCase):
    def test_each_line_says_at_which_moment_it_is(self):
        rows = [("Gend B tak upar jaati hai", pal("B tak", "Laal gend", "aana-jaana", "gend upar chale", "B (upar)", MARK["naam"])),
                ("Ab woh zameen par aati hai", pal("zameen par", "Laal gend", "aana-jaana", "gend neeche aaye", "C (zameen)", "B (upar)"))]
        lines, why, _ = film(rows, [KHADI, MARK, UPAR, NEECHE, GEND, RAASTA], OWN)
        self.assertEqual(why, {})
        said = [e["maan"]["kshan"] for n in ("1", "2") for e in lines[n] if e.get("badlo") == "Laal gend" and "maan" in e["maan"]]
        self.assertEqual([round(t, 6) for t in said], [2, 5])

    def test_a_way_that_is_to_be_drawn_behind_it_is_there_while_it_goes(self):
        """"ball upar chale, peeche dashed raasta khinchta jaaye": the way came three lines later (2.4 g lines 6 and 9)."""
        def go(seen):
            rows = [("Gend ek raaste se B tak jaati hai", pal("B tak", "Laal gend", "aana-jaana", seen, "B (upar)", MARK["naam"]))]
            return film(rows, [KHADI, MARK, UPAR, GEND, RAASTA], OWN)[2][1]
        after = go("gend upar chale, peeche dashed raasta khinchta jaaye")
        self.assertTrue(there(after, "Gend ka raasta"))
        self.assertAlmostEqual(float(after["Gend ka raasta"]["maan"]["tak"]), 2)                # as far as the ball has come
        self.assertFalse(there(go("gend upar chale, raasta abhi na dikhe"), "Gend ka raasta"))

    def test_it_goes_on_from_where_it_is(self):
        """"Woh 25 m girne mein 1 second aur": the ball was at the roof's height on its way down; it was thrown up again from the roof, and five seconds went by over the words "one second more" (2.4 h line 8)."""
        rows = [("Gend phir A par aati hai", pal("phir A", "Laal gend", "aana-jaana", "gend B se neeche A ki oonchai tak aaye", "A ki oonchai", "B (upar)")),
                ("Wahan se zameen tak ek second aur", pal("zameen tak", "Laal gend", "aana-jaana", "gend A ki oonchai se zameen tak gire", "C (zameen)", "A ki oonchai"))]
        lines, _, after = film(rows, [KHADI, MARK, UPAR, NEECHE, GEND, RAASTA], OWN)
        self.assertAlmostEqual(float(after[1]["Laal gend"]["maan"]["kshan"]), 4)
        self.assertEqual([e["maan"]["kshan"] for e in lines["2"] if e.get("badlo") == "Laal gend" and "kshan" in e["maan"]], [5])

    def test_the_number_that_is_wrong_is_crossed_and_not_the_clock_that_is_right(self):
        rows = [("Kul 5 s lage, 4 nahi", pal("5 s", "Gend ki ghadi", seen="ghadi 5 s par", tak="5 s"), pal("4 nahi", "Gend ki ghadi", "bas dikhana", "4 s ke nishaan par ✕")),
                ("Yeh ghadi hi galat hai", pal("galat", "Gend ki ghadi", "bas dikhana", "ghadi par ✕"))]
        lines, _, _ = film(rows, [KHADI, GEND, GHADI], dict(OWN, **{"Gend ki ghadi": "ball"}))
        self.assertEqual([e["likho"] for e in lines["1"] if "likho" in e], ["✕ 4 s"])
        self.assertFalse([e for e in lines["1"] if "kaato" in e])
        self.assertTrue([e for e in lines["2"] if e.get("kaato") == "Gend ki ghadi"])

    def test_a_part_of_the_way_glows_from_its_one_end_to_its_other(self):
        """"A se B ka hissa chamke, label: 2 s; B se A ki oonchai ka hissa ...": a ring stood at the top for both, and the second "2 s" far from the way (2.4 h line 9)."""
        rows = [("Upar 2 s, neeche 2 s, aur phir 1 s", pal("Upar", "Gend ka raasta", "chamakna", "A se B ka hissa chamke, label: 2 s"), pal("neeche", "Gend ka raasta", "chamakna", "B se A ki oonchai ka hissa chamke, label: 2 s"),
                 pal("phir", MARK["naam"], "chamakna", "A chamke; A se C ka hissa alag rang, label: 1 s aur"))]
        lines, why, after = film(rows, [KHADI, MARK, UPAR, NEECHE, GEND, dict(RAASTA, maan={"tak": 5})], OWN)
        self.assertEqual(why, {})
        self.assertEqual([(e["likho"], e["par"]) for e in lines["1"] if "likho" in e], [("2 s", "Gend ka raasta: 1"), ("2 s", "Gend ka raasta: 3"), ("1 s aur", "Gend ka raasta: 4.5")])
        self.assertEqual([float(after[1]["Gend ka raasta"]["maan"][k]) for k in ("r_se", "r_tak", "roshan")], [4, 5, 1])
        self.assertFalse([e for e in lines["1"] if e.get("chamke") == "Gend ka raasta"])
        at_ = vastu.spot(after[1], "Gend ka raasta: 4.5")
        self.assertGreater(at_[0], vastu.spot(after[1], "Gend ka raasta: 1")[0])                    # its words stand on the side it comes down

    def test_an_older_form_that_gave_the_way_a_width_is_still_read(self):
        rows = [("Gend ka raasta dekho", pal("raasta", "Gend ka raasta", seen="gend ka raasta"))]
        _, why, after = film(rows, [KHADI, MARK, UPAR, NEECHE, GEND, dict(RAASTA, maan={"phail": 3, "chhaap": 1})], OWN)
        self.assertEqual(why, {})
        self.assertTrue(there(after[1], "Gend ka raasta"))

    def test_a_lone_sign_that_the_arrow_already_writes_is_not_hung_in_the_air(self):
        rows = [("Neeche ka teer a hai", pal("teer", "Gend ka a teer", seen="gend par neeche ka teer")),
                ("Upar ko plus chuna hai", pal("plus", LINE["naam"], "chamakna", "line ki nok chamke; teer usse ulta, isliye label: −"))]
        lines, _, _ = film(rows, [KHADI, GEND, RAASTA, GHATNE], OWN)
        self.assertFalse([e for e in lines["2"] if e.get("likho") in ("−", "-")])


UTHAAV = {"naam": "Uthaav ka teer", "card": "naap.teer", "par": LINE["naam"], "maan": {"naam": "Δy", "ikai": "m", "maan": 20}}


class TheWayThatIsGone(unittest.TestCase):
    """An arrow from where a thing stood to where it came (2.4 g line 29: "ball launch ki jagah se 20 m upar jaati hai" was said while the arrow grew alone at the far side and the ball lay on the ground)."""
    KIS = dict(OWN, **{"Uthaav ka teer": "ball"})

    def test_the_thing_goes_as_its_arrow_grows(self):
        rows = [("Gend zameen par hai", pal("zameen par", "Laal gend", seen="gend zameen par", tak="C (zameen)")),
                ("Dekho, Δy = 20 m: gend chhat se itna upar jaati hai", pal("Δy = 20 m", "Uthaav ka teer", seen="teer dikhe, label: Δy = 20 m"))]
        lines, why, after = film(rows, [KHADI, MARK, UPAR, NEECHE, GEND, RAASTA, UTHAAV], self.KIS)
        self.assertEqual(why, {})
        ball = [(e["shabd"], e["maan"]["maan"], e["kshan"]) for e in lines["2"] if e.get("badlo") == "Laal gend" and "maan" in e["maan"]]
        self.assertEqual(ball, [("Dekho", 25, 0), ("Δy = 20 m", 45, 2)])                 # from the roof at the first word, up as the arrow is named
        arrow = [(e["maan"].get("dikhe"), e["maan"]["maan"], e["kshan"]) for e in lines["2"] if e.get("badlo") == "Uthaav ka teer" and "maan" in e["maan"]]
        self.assertEqual(arrow, [(None, 0, 0), (1, 20, 2)])                               # nothing yet, and it is not seen before it is named
        self.assertEqual((after[2]["Laal gend"]["maan"]["maan"], after[2]["Uthaav ka teer"]["maan"]["maan"]), (45, 20))

    def test_on_a_line_that_does_not_speak_of_the_thing_it_stays(self):
        rows = [("Gend zameen par hai", pal("zameen par", "Laal gend", seen="gend zameen par", tak="C (zameen)")), ("Yeh Δy = 20 m hai", pal("Δy = 20 m", "Uthaav ka teer", seen="teer dikhe"))]
        lines, _, _ = film(rows, [KHADI, MARK, UPAR, NEECHE, GEND, RAASTA, UTHAAV], self.KIS)
        self.assertFalse([e for e in lines["2"] if e.get("badlo") == "Laal gend" and "maan" in e["maan"]])

    def test_it_is_as_long_as_the_way_that_is_gone_at_every_moment(self):
        spec, _ = world([KHADI, GEND, RAASTA, UTHAAV]) if "Uthaav ka teer" in OWN else (soch_film.duniya([dict(x, gati="ball") if x["naam"] in self.KIS else x for x in (KHADI, GEND, UTHAAV)], MODEL, [], soch_film.JAGAH), None)
        arrow = next(x for x in spec["cheezein"] if x["naam"] == "Uthaav ka teer")
        gone = vastu.taar(arrow["chaal"]["maan"])
        for t in (0, 0.5, 1, 2, 3):
            self.assertAlmostEqual(gone(t), 20 * t - 5 * t * t)
        self.assertEqual((arrow["maan"]["se_par"], arrow["maan"]["sire_par"]), (25, 0))      # its words beside its middle

    def test_it_stands_next_to_the_line_before_the_bars(self):
        bar = {"naam": "Chhat ki oonchai", "card": "naap.patti", "par": LINE["naam"], "maan": {"shuru": 0, "lambai": 25, "ikai": "m", "naam": ""}}
        got = vastu.things(soch_film.duniya([dict(x, gati="ball") if x["naam"] in self.KIS else x for x in (KHADI, bar, GEND, UTHAAV)], MODEL, [], soch_film.JAGAH))
        self.assertLess(got["Uthaav ka teer"]["maan"]["hat_x"], got["Chhat ki oonchai"]["maan"]["hat_x"])

    def test_the_sign_of_a_way_that_the_arrow_says_is_not_written_beside_it(self):
        rows = [("Teer v hai, ab gend neeche ki or", pal("neeche ki or", "Laal gend", "aana-jaana", "gend zameen tak", "C (zameen)", "B (upar)"), pal("v", "Gend ka v teer", seen="teer neeche, label: −y"))]
        lines, _, _ = film(rows, [KHADI, UPAR, NEECHE, GEND, RAASTA, dict(GHATNE, naam="Gend ka v teer", maan={"naam": "v", "ikai": "m/s"})], dict(OWN, **{"Gend ka v teer": "ball"}))
        self.assertFalse([e for e in lines["1"] if "y" in str(e.get("likho") or "")])


class InThePlayer(OnTheScreen):
    """The page and the checks have the ball at one place in every frame. (Of the class it comes from only the page is used.)"""
    def test_the_page_has_it_where_the_checks_have_it(self):
        spec, got = world([KHADI, GEND, RAASTA, CHAAL])
        for x in spec["cheezein"]:
            x["maan"]["dikhe"] = 1
        for u, now in zip((0.25, 0.5, 1), self.play(spec, "Laal gend", {"maan": 0, "kshan": 5}, (0.25, 0.5, 1), kshan=5)):
            self.assertAlmostEqual(now["Laal gend"]["kshan"], 5 * u, places=6)                  # one clock with its height
            self.assertAlmostEqual(now["Laal gend"]["maan"], 25 + 20 * 5 * u - 5 * (5 * u) ** 2, places=5)
            self.assertAlmostEqual(now["Gend ka teer"]["hat_x"], now["Laal gend"]["raah_x"] + vastu.taar(next(x for x in spec["cheezein"] if x["naam"] == "Laal gend")["taar"]["bagal"])(5 * u), places=5)
        self.assertEqual(self.errors, [])


for name in [n for n in dir(OnTheScreen) if n.startswith("test_")]:       # those run in their own file
    setattr(InThePlayer, name, None)
del OnTheScreen


if __name__ == "__main__":
    unittest.main()
