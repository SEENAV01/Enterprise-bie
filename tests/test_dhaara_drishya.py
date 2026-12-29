"""A run of flows on a picture (bie/brain/dhaara_drishya.py). The example is our own: a mill between a grain store and a shop, a picture
of plain shapes; no lesson of BIE's and no answer of another AI's bank stands here."""
import re
import unittest
from copy import deepcopy
from pathlib import Path

from bie.brain import dhaara_drishya as dd
from bie.brain import vastu
from bie.brain.saancha import dhaara


def _n(v, why="chosen", unit="1"):
    return {"fix": v, "unit": unit, "naap": "absolute", "kahan_se": "absolute|0", "srot": "chuna", "why": why}


def _s(v, where):
    return {"shuru": v, "unit": "1", "naap": "absolute", "kahan_se": "absolute|0", "srot": "chuna", "why": "chosen", "jagah": where}


MODEL = {"schema": "bie.dhaara/1", "dt": 0.05, "steps": 400,
         "khaane": {"bori": _s(10, "godaam"), "aata": _s(0, "aangan"), "aata_bahar": _s(0, "dukaan"), "k1": _n(0.08, unit="s^-1"), "k2": _n(0.15, unit="s^-1")},
         "dhaara": {"peesna": {"se": {"bori": 1}, "tak": {"aata": 2}, "niyam": "maatra", "k": "k1", "x": ["bori"], "unit": "s^-1", "srot": "ours"},
                    "bhejna": {"se": {"aata": 1}, "tak": {"aata_bahar": 1}, "niyam": "maatra", "k": "k2", "x": ["aata"], "unit": "s^-1", "srot": "ours"}},
         "bachat": [{"bori": 2, "aata": 1, "aata_bahar": 1}], "nateeja": [["end", "aata_bahar", ">", "aata", 0]]}


def _box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


WORLD = {"picture": "chakki", "at": {"Godaam": [14, 50], "Chakki": [30, 50], "Aangan": [48, 50], "Phaatak": [66, 50], "Dukaan": [84, 50], "Peepal": [48, 8]},
         "areas": {"Godaam": _box(2, 20, 25, 90), "Chakki": _box(25, 40, 35, 60), "Aangan": _box(35, 20, 62, 90), "Phaatak": _box(62, 40, 70, 60), "Dukaan": _box(70, 20, 98, 90), "Peepal": _box(42, 2, 54, 14)}}
FORM = {"kahan": {"bori": "Godaam", "aata": "Aangan", "aata_bahar": "Dukaan", "peesna": "Chakki", "bhejna": "Phaatak"},
        "cheez": {"bori": {"naam": "gehu", "rang": "gold"}, "aata": {"naam": "aata", "rang": "white"}, "aata_bahar": {"naam": "aata", "rang": "white"}},
        "hisse": {"peesna": "Chakki"},
        "kadam": [{"tak": 8, "der": 8, "bol": "Gehu pista hai.", "kya": ["peesna", "aata"]}, {"tak": 20, "der": 8, "bol": "Aata dukaan jaata hai.", "kya": ["bhejna", "aata_bahar"]}]}


def _ways(got, naam):
    """Every drawn thing of a kind: where it is at any moment and whether it is seen."""
    out = []
    for x in got["cheezein"]:
        if got["kiski"].get(x["naam"]) == naam:
            fx, fy, fd = (vastu.taar(x["taar"][k]) for k in ("kx", "ky", "kd"))
            out += [(lambda u, i=i: (fx(i * x["maan"]["per"] + u), fy(i * x["maan"]["per"] + u), fd(i * x["maan"]["per"] + u))) for i in range(int(x["maan"]["n"]))]
    return out


class TheRunIsSeen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.got, cls.run_ = dd.drishya(MODEL, FORM, WORLD), dhaara.chalao(MODEL)
        cls.places = dd.jagahen(WORLD)

    def test_nothing_is_wrong(self):
        self.assertEqual(dd.jaanch(MODEL, FORM, WORLD), [])

    def test_as_many_as_the_model_says_stand_in_each_place(self):
        for u, t in ((0, 0), (8, 8), (16, 20)):
            for stock, naam in (("bori", "gehu"), ("aata", "aata"), ("aata_bahar", "aata")):
                place = self.places[FORM["kahan"][stock]]
                here = sum(d > 0.5 and place.door(x, y) == 0 for x, y, d in (w(u) for w in _ways(self.got, naam)))
                self.assertLessEqual(abs(here - self.run_.par(stock, t)), 1.6, (stock, t, here))

    def test_flour_comes_out_after_the_wheat_goes_in(self):
        mill = self.places["Chakki"]
        gone = min(k for w in _ways(self.got, "gehu") for k in [next((u / 20 for u in range(320) if w(u / 20)[2] < 0.5), 99)])
        born = min(k for w in _ways(self.got, "aata") for k in [next((u / 20 for u in range(320) if w(u / 20)[2] > 0.5), 99)])
        self.assertLess(gone - 0.3, born)
        first = next(w for w in _ways(self.got, "aata") if w(born)[2] > 0.5)
        self.assertLess(mill.door(*first(born)[:2]), 1.5)

    def test_what_goes_on_is_the_same_thing_and_goes_through_the_gate(self):
        gate, shop = self.places["Phaatak"], self.places["Dukaan"]
        went = [w for w in _ways(self.got, "aata") if w(16)[2] > 0.5 and shop.door(*w(16)[:2]) == 0]
        self.assertGreater(len(went), 5)
        for w in went:
            self.assertLess(min(gate.door(*w(u / 40)[:2]) for u in range(641) if w(u / 40)[2] > 0.5), 0.6)
            seen = [w(u / 40)[2] > 0.5 for u in range(641)]
            self.assertEqual(sum(a != b for a, b in zip(seen, seen[1:])), 1)           # it is made once and never made anew

    def test_nothing_hangs_in_the_air_when_a_step_ends(self):
        homes = list(self.places.values())[:1] + [self.places["Aangan"], self.places["Dukaan"]]
        for naam in ("gehu", "aata"):
            for w in _ways(self.got, naam):
                for u in (8, 16):
                    x, y, d = w(u)
                    self.assertTrue(d < 0.5 or min(p.door(x, y) for p in homes) == 0)

    def test_two_in_four_out(self):
        self.assertEqual(dd._ek_baar({"se": {"a": 2}, "tak": {"b": 4, "c": 1}}, {"a": {"ek": 1}, "b": {"ek": 1}, "c": {"ek": 1}}), (1.0, {"a": 2, "b": 4, "c": 1}))
        self.assertEqual(dd._ek_baar({"se": {"a": 1}, "tak": {"b": 3}}, {"a": {"ek": 2}, "b": {"ek": 1}}), (2.0, {"a": 1, "b": 6}))


class NamesStandApart(unittest.TestCase):
    def test_no_name_lies_on_another_where_many_stand_close(self):
        form = deepcopy(FORM)
        form["hisse"] = {"peesna": "Badi purani Chakki", "bhejna": "Gaon ka Phaatak", "bori": "Godaam", "aata": "Aangan", "aata_bahar": "Dukaan ka kamra"}
        got = list(dd.naam_ki_jagah(MODEL, form, dd.jagahen(WORLD)).values())
        self.assertEqual(len(got), 5)
        for i, a in enumerate(got):
            for b in got[i + 1:]:
                self.assertFalse(min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1]), (a, b))
        self.assertEqual(dd.jaanch(MODEL, form, WORLD), [])


class OnePartIsShut(unittest.TestCase):
    def test_only_the_shut_one_is_crossed_and_the_rest_is_the_runs_answer(self):
        self.assertEqual(set(dd.kaun_ruka(MODEL, "peesna")["ruka"]), {"bhejna"})
        self.assertEqual(dd.kaun_ruka(MODEL, "bhejna")["chala"], {"peesna": 1.0})
        model, form = dd.band_karo(MODEL, FORM, "peesna")
        got = dd.drishya(model, form, WORLD)
        shut = {x["naam"]: x["maan"]["band"] for x in got["cheezein"] if x["card"] == "jagah.hissa"}
        self.assertEqual(shut, {"Chakki (peesna)": 1, "Phaatak (bhejna)": 0})
        self.assertEqual(got["khabar"][-1]["ginti"]["aata_bahar"], [0, 0])


class WhatIsWrongIsSaid(unittest.TestCase):
    def test_every_wrong_place(self):
        places, silent, tried = dd.jagahen(WORLD), [], 0
        for i, was in FORM["kahan"].items():
            for p in places:
                if p != was:
                    form = deepcopy(FORM)
                    form["kahan"][i] = p
                    tried += 1
                    if not dd.jaanch(MODEL, form, WORLD):
                        silent.append((i, p))
        self.assertGreaterEqual(tried, 25)
        self.assertEqual(silent, [])

    def test_a_step_where_nothing_moves_and_a_thing_said_that_stands(self):
        form = deepcopy(FORM)
        form["kadam"].append({"tak": 20, "der": 4, "bol": "Aur phir?"})
        self.assertTrue(any("nothing on the picture changes" in p for p in dd.jaanch(MODEL, form, WORLD)))
        form["kadam"][-1]["ruka"] = "the question is asked over the still picture"
        self.assertEqual(dd.jaanch(MODEL, form, WORLD), [])
        form = deepcopy(FORM)
        form["kadam"][0]["tak"], form["kadam"][0]["kya"] = 0.5, ["aata_bahar"]
        self.assertTrue(any("speaks of aata_bahar" in p for p in dd.jaanch(MODEL, form, WORLD)))

    def test_too_many_to_count_and_too_many_to_fit(self):
        form = deepcopy(FORM)
        for s in ("aata", "aata_bahar"):
            form["cheez"][s]["ek"] = 0.1
        self.assertTrue(any("larger ek" in p or "choose ek" in p for p in dd.jaanch(MODEL, form, WORLD)))


class ALevel(unittest.TestCase):
    FORM = {"kahan": dict(FORM["kahan"], bhejna=["Phaatak", "Peepal"]), "door": {"bhejna": "over the tree"},
            "cheez": {"bori": {"naam": "gehu", "roop": "satah", "bhara": 10, "boond": 1, "khaali_rang": "#cccccc"}, "aata": {"naam": "aata"}, "aata_bahar": {"naam": "aata"}}, "kadam": FORM["kadam"]}

    def test_it_falls_with_the_model_and_its_drops_go_through_the_part(self):
        got = dd.drishya(MODEL, self.FORM, WORLD)
        store = next(x for x in got["cheezein"] if x["naam"] == "gehu (bori)")
        level, run = vastu.taar(store["taar"]["q"]), dhaara.chalao(MODEL)
        self.assertAlmostEqual(level(8), run.par("bori", 8) / 10, places=2)
        self.assertEqual(store["maan"]["bharta"], 2)
        drops, mill = _ways(got, "gehu"), dd.jagahen(WORLD)["Chakki"]
        self.assertTrue(drops and all(min(mill.door(*w(u / 20)[:2]) for u in range(320) if w(u / 20)[2] > 0.5) < 0.6 for w in drops))

    def test_what_stands_before_the_level_is_cut_out_of_it(self):
        whole, valve = dd.Jagah("lake", (30, 50), _box(5, 20, 55, 90)["poly"]), dd.Jagah("valve", (30, 60), _box(26, 50, 34, 70)["poly"])
        left = dd._kaato(whole, [valve])
        self.assertGreater(left.door(30, 34), 2)
        self.assertEqual((left.door(15, 34), left.door(30, 20)), (0, 0))


class TheRims(unittest.TestCase):
    def test_a_block_with_a_hole_and_two_that_touch_by_a_corner(self):
        import numpy as np
        mask = np.zeros((40, 60), bool)
        mask[5:30, 10:50], mask[12:20, 20:30] = True, False
        self.assertEqual({size: set(line) for size, line in dd._kinare(mask)}, {1000: {(10, 5), (50, 5), (50, 30), (10, 30)}, -80: {(20, 12), (30, 12), (30, 20), (20, 20)}})
        mask = np.zeros((9, 9), bool)
        mask[2:4, 2:4] = mask[4:6, 4:6] = True
        self.assertEqual([size for size, _ in dd._kinare(mask)], [4, 4])

    def test_a_slanted_side_is_a_side_and_not_a_stair(self):
        import numpy as np
        y, x = np.mgrid[0:200, 0:200]
        (size, line), = dd._kinare((y > 20) & (x > 20) & (x + 2 * y < 300))
        self.assertLess(len(line), 12)
        self.assertAlmostEqual(size, int(((y > 20) & (x > 20) & (x + 2 * y < 300)).sum()))


class NothingHereKnowsASubject(unittest.TestCase):
    def test_no_word_of_a_lesson_in_the_code(self):
        code = Path(dd.__file__).read_text(encoding="utf-8").split('"""', 2)[2]
        self.assertEqual(re.findall(r"(?i)\b(lumen|stroma|membrane|electron|ATP|heart|enzyme|dam|thylakoid|proton)\b", re.sub(r'""".*?"""|#[^\n]*', "", code, flags=re.S)), [])

    def test_no_writer_is_told_of_its_cards(self):
        self.assertFalse({"jagah.bheed", "jagah.hissa"} & set(vastu.film_cards()))
        self.assertNotIn("jagah.bheed", vastu.catalogue())


if __name__ == "__main__":
    unittest.main()
