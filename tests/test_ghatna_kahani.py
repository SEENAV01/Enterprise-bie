"""A told world (bie/brain/ghatna_kahani.py): it does what the voice tells, when it tells it, and nothing else. The slip is our own light meter (a metal plate that light takes an electron from), and a
grain chain; no lesson of BIE's stands here."""
import base64
import json
import shutil
import subprocess
import tempfile
import unittest
from copy import deepcopy
from io import BytesIO
from pathlib import Path

from PIL import Image

from bie.brain import dhaara_parchi as dp
from bie.brain import ghatna_film as gf
from bie.brain import ghatna_kahani as gk_
from bie.brain import ghatna_khel as gk
from bie.brain.saancha import ghatna
from tests.test_ghatna import BEEJ

ROOT = Path(__file__).resolve().parents[1]
# light on a metal plate throws its electron to a collector; a small runner takes it from there to a wire's end, whose electron fills the plate again
PARCHI = {"schema": dp.SCHEMA, "point": "p1", "naam": "Roshni se current", "drishya": "a plate, a collector and a wire's end on a bench",
          "cheez": {"photon": {"nishan": "", "rang": "yellow", "roshni": True}, "e⁻": {"nishan": "e⁻", "rang": "blue", "naam": "electron"}},
          "jagah": {"dhoop": {"naam": "400 nm roshni", "nm": 400, "hai": {"photon": 1}, "ling": "f"}, "hawa": {"naam": "Hawa", "kahan": "Hawa"},
                    "patti": {"naam": "Plate", "kahan": "Plate", "hai": {"e⁻": 1}, "seat": {"e⁻": 1}, "chhota": True},
                    "jaal": {"naam": "Collector", "kahan": "Collector", "hai": {"e⁻": 0}, "seat": {"e⁻": 1}, "chhota": True},
                    "taar": {"naam": "Taar", "kahan": "Taar", "hai": {"e⁻": 0}, "seat": {"e⁻": 1}, "chhota": True}},
          "hisse": [{"naam": "Photocell", "kahan": "Photocell", "leta": {"photon@dhoop": 1, "e⁻@patti": 1}, "deta": {"e⁻@jaal": 1}, "srot": "p1 line 2"},
                    {"naam": "Harkara", "chalta": {"jagah": "hawa", "roop": "protein", "rang": "green"}, "leta": {"e⁻@jaal": 1}, "deta": {"e⁻@taar": 1}, "srot": "ours"},
                    {"naam": "Ammeter", "kahan": "Ammeter", "leta": {"e⁻@taar": 1}, "deta": {"e⁻@patti": 1}, "srot": "ours"}],
          "samooh": {"raasta": {"naam": "Lautne ka raasta", "hisse": ["Harkara", "Ammeter"]}},
          "star": {"naam": "energy scale", "of": "e⁻", "upar": "zyada energy", "neeche": "kam energy", "girta": True, "srot": "ours", "kahan": {"patti": 1, "patti*": 9, "jaal": 7, "Harkara": 6, "taar": 4}},
          "sach": [{"kya": "e⁻@patti", "hota": "utna hi", "srot": "ours"}]}


def line(n, bol, *pal):
    return {"point": "p1", "n": n, "bol": bol, "pal": [dict(zip(("shabd", "cheez", "kriya", "se", "tak", "dikhe"), p)) for p in pal]}


LINES = [line(1, "Yeh photocell hai, jiski plate par abhi roshni nahi hai.", ("photocell", "Photocell", "chamakna", None, None, "photocell chamke")),
         line(2, "Ab is photocell par roshni padti hai, neeli aur tez.", ("roshni", "Roshni", "aana-jaana", None, "Photocell", "roshni photocell par gire")),
         line(3, "Plate ka electron yeh energy lekar excite ho jaata hai.", ("excite", "Electron", "aana-jaana", "Plate", "Plate ke upar", "electron uchhle")),
         line(4, "Phir collector is electron ko le leta hai.", ("collector", "Electron", "aana-jaana", "Plate", "Collector", "electron collector par aaye")),
         line(5, "Ab energy scale dekho: collector plate se kaafi upar hai.", ("scale", "energy scale", "dikhna", None, None, "scale par collector upar")),
         line(6, "Plate ka apna electron ja chuka hai, toh uski jagah khaali hai.", ("ja chuka", "Electron", "aana-jaana", "Plate", "Collector", "electron chala jaaye"), ("khaali", "Plate", "chamakna", None, None, "khaali jagah chamke")),
         line(7, "Ruko, pehle khud socho: is khaali jagah ko kaun bharta hoga?", ("socho", "Plate", "chamakna", None, None, "khaali jagah chamke")),
         line(8, "Aapne socha hoga ki wahi electron ghoom kar wapas aata hai; aao dekhte hain.", ("electron", "Electron", "aana-jaana", "Collector", "Plate", "electron plate tak aaye")),
         line(9, "Roshni rahe toh plate baar-baar electron deti hai, aur har baar bhar jaati hai.", ("baar-baar", "Electron", "aana-jaana", "Collector", "Plate", "electron plate tak aaye, baar-baar"))]


def _box(x, y, w, h):
    return {"poly": [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], "box": [x, y, x + w, y + h]}


NAKSHA = {"picture": "p1", "areas": {"Hawa": _box(0, 0, 100, 20), "Photocell": _box(10, 30, 35, 40), "Plate": _box(14, 40, 8, 20), "Collector": _box(34, 40, 8, 20), "Taar": _box(55, 45, 8, 10), "Ammeter": _box(70, 35, 20, 25)}}
NAKSHA["at"] = {n: [(a["box"][0] + a["box"][2]) / 2, (a["box"][1] + a["box"][3]) / 2] for n, a in NAKSHA["areas"].items()}


class ToldAndNothingElse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(PARCHI, LINES)
        cls.k = cls.film["kahani"]
        cls.asks = {(a["n"] + 1, a["kya"]): (a, cls.k.mila.get(i)) for i, a in enumerate(cls.film["asks"])}

    def test_the_slip_stands(self):
        self.assertEqual(dp.dekho(PARCHI) + dp.santulan(PARCHI), [])

    def test_every_line_is_met_and_nothing_happens_that_no_line_tells(self):
        self.assertEqual(self.film["baaki"], [])
        self.assertEqual(gf.jaanch(self.film, self.k.model), [])
        look = gk_.teen_pal(self.film)
        self.assertEqual((look["kami"], look["faaltu"], look["jawab_pehle"]), ([], [], []))
        self.assertEqual(ghatna.sach(self.film["runs"]["r0"]), [])
        self.assertEqual({g["n"] + 1 for g in self.k.ghatna}, {3, 4, 8, 9})       # the lines that tell of a happening, and no other

    def test_it_is_excited_before_it_leaves_and_each_state_has_its_name(self):
        rows = gk_.haalat(self.k, self.film["runs"]["r0"])
        plate = [(r[1], r[2]) for r in rows["patti"]["rows"]][:4]
        self.assertEqual(plate, [("aam", "Plate"), ("josh", "Plate*"), ("kam", "Plate⁺"), ("aam", "Plate")])
        self.assertEqual([r[2] for r in rows["jaal"]["rows"]][:2], ["Collector", "Collector⁻"])
        when = {r[1]: r[0] - self.k.shuru for r in rows["patti"]["rows"][:4]}
        self.assertLess(self.k.when[2][0], when["josh"])                         # line 3 excites it, line 4 takes it
        self.assertLess(when["josh"], self.k.when[2][1] + 0.4)
        self.assertGreater(when["kam"], self.k.when[2][1])

    def test_what_has_been_seen_is_not_made_to_happen_again(self):
        self.assertTrue(self.asks[(6, "safar")][1]["pehle_se"])                  # "has gone"
        self.assertTrue(self.asks[(6, "haal")][1]["pehle_se"])
        self.assertTrue(self.asks[(7, "haal")][1]["pehle_se"])

    def test_the_empty_place_that_is_spoken_of_is_pointed_at(self):
        rows = gk_.dikhao(self.k, self.film)["khaali"]
        when = [(a - self.k.shuru, b - self.k.shuru) for _, a, b in rows]
        self.assertEqual({k for k, _, _ in rows}, {"e⁻@patti"})
        self.assertTrue(any(self.k.when[5][0] < a < b <= self.k.when[5][1] + 0.01 for a, b in when))      # on the line that calls it empty

    def test_a_question_on_what_a_line_has_told_is_no_spoiler(self):
        early = deepcopy(LINES)
        early.insert(5, line(10, "Dekho, electron wapas plate par aa jaata hai.", ("wapas", "Electron", "aana-jaana", "Collector", "Plate", "electron plate par aaye")))
        early[6] = line(6, "Phir se roshni padi, aur plate ka electron phir se chala gaya.", ("chala gaya", "Electron", "aana-jaana", "Plate", "Collector", "electron phir jaaye"))
        got = gk_.jawab_pehle(gf.banao(PARCHI, early))
        self.assertEqual(got, [])

    def test_the_old_clock_is_caught_too(self):
        was = gk_.laayak
        try:
            gk_.laayak = lambda *a: "as before"                                   # the world that runs by itself (11.6, film V1)
            film = gf.banao(PARCHI, LINES)
        finally:
            gk_.laayak = was
        self.assertNotIn("kahani", film)
        self.assertIn("line 7 asks, and what answers it has been seen", gk_.jawab_pehle(film)[0])

    def test_again_and_again_is_a_stretch_in_which_all_work(self):
        ask, got = self.asks[(9, "safar")]
        self.assertGreaterEqual(len(got["nag"]), 1)
        self.assertEqual([g["kya"] for g in self.k.ghatna if g["n"] == 8], ["sab"])
        self.assertEqual(self.k.kami, [])

    def test_the_scale_is_read_off_beside_the_world(self):
        star = self.film["star"]
        high = {r[0]: r[2] for r in star["rows"]}
        self.assertEqual((high["patti"], high["patti*"]), (0.0, 1.0))
        self.assertIn("f2", high)                                                 # a part stands on it by its own id
        self.assertEqual(len(star["kab"]), 1)
        self.assertEqual(set(star["kab"][0][2]), {"patti", "jaal"})

    def test_what_no_line_has_named_yet_stands_back(self):
        got = gk_.dikhao(self.k, self.film)["kaha"]
        first = next(a["kab"] for a in self.film["asks"] if a.get("cheez") == "e⁻")
        self.assertAlmostEqual(got["e⁻"], first - 0.4, places=1)
        more = {**PARCHI, "cheez": {**PARCHI["cheez"], "dhool": {"nishan": "", "rang": "white"}}, "jagah": {**PARCHI["jagah"], "mez": {"naam": "Mez", "kahan": "Mez", "hai": {"dhool": 3}}}}
        film = gf.banao(more, LINES)
        self.assertNotIn("dhool", gk_.dikhao(film["kahani"], film)["kaha"])

    def test_the_eye_holds_still_while_it_happens(self):
        rows = self.film["nazar"]
        for g in self.k.ghatna:
            if g["kya"] == "sab":
                continue
            a, b = g["a"] - self.k.shuru, g["b"] - self.k.shuru
            self.assertEqual(len({json.dumps(r["aankh"]) for r in rows if a + 0.05 < r["a"] < b - 0.05} | {json.dumps([r for r in rows if r["a"] <= a + 0.05][-1]["aankh"])}), 1)


class AShotGoesOnFromTheOneBefore(unittest.TestCase):
    def test_a_cut_away_and_back_leaves_the_world_as_it_was(self):
        one = gf.banao(PARCHI, LINES[:5])
        two = gf.banao(PARCHI, LINES[5:], pehle=one["kahani"])
        self.assertEqual(two["baaki"], [])
        self.assertEqual(gk_.teen_pal(two)["kami"], [])
        run = two["runs"]["r0"]
        self.assertEqual(run.ginti("e⁻@patti", two["kahani"].shuru + 0.1), 0)       # what the first shot has thrown is still gone when the second begins
        self.assertGreater(two["kahani"].shuru, one["kahani"].shuru + one["lines"][-1]["b"])

    def test_the_player_hands_the_telling_on(self):
        from tests.test_dhaara_parchi import _box
        said = lambda rows: [{"text": x["bol"], "dur": 4.0, "after": 0.5} for x in rows]
        world = {"picture": "p", "at": {}, "areas": {"Hawa": _box(2, 6, 98, 30), "Photocell": _box(8, 35, 34, 85), "Plate": _box(12, 60, 18, 72), "Collector": _box(26, 40, 32, 52), "Taar": _box(56, 60, 62, 72), "Ammeter": _box(60, 35, 90, 85)}}
        world["at"] = {k: [(v["poly"][0][0] + v["poly"][2][0]) / 2, (v["poly"][0][1] + v["poly"][2][1]) / 2] for k, v in world["areas"].items()}
        kahani = {}
        a = gf.for_player({"parchi": PARCHI, "world": world, "point": "p1", "pal": [x["pal"] for x in LINES[:5]]}, said(LINES[:5]), kahani)
        b = gf.for_player({"parchi": PARCHI, "world": world, "point": "p1", "pal": [x["pal"] for x in LINES[5:]]}, said(LINES[5:]), kahani)
        self.assertGreater(b["film"]["gaanth"][0][1], a["film"]["gaanth"][-1][1])
        self.assertEqual(a["g"]["kahani"]["ujala"]["f1"]["nm"], 400)
        self.assertTrue(a["g"]["kahani"]["chalte"]["f2"]["chitra"].startswith("data:image/png"))
        json.dumps([a, b])                                                        # all of it is data for a page
        self.assertEqual(a["jaanch"] + b["jaanch"], [])



class OneOfThemIsShut(unittest.TestCase):
    """"If the link stops, what then?": the part is seen shut on its word, what would go on strives and is held up, what comes of it waits for the line that tells of it, and when it is opened all go on."""
    AGAR = [line(1, "Socho: agar Harkara band ho jaaye, aur electron taar tak na pahunche, toh plate ka kya hoga?", ("band ho", "Harkara", "khulna-band", None, None, "Harkara par laal rok"),
                 ("na pahunche", "Electron", "aana-jaana", None, "Taar", "electron aage jaane ki koshish kare aur atak jaaye"), ("kya hoga", "Plate", "chamakna", None, None, "plate ki jagah khaali?")),
            line(2, "Tab plate ki khaali jagah bharne wala koi nahi rahega.", ("khaali jagah", "Plate", "chamakna", None, None, "plate khaali hi chamke")),
            line(3, "Harkara phir se chale, toh plate phir bharti hai.", ("phir se chale", "Harkara", "khulna-band", None, None, "Harkara khul jaaye"))]

    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(PARCHI, cls.AGAR)
        cls.k = cls.film["kahani"]
        cls.got = [(a["n"] + 1, a["kya"], cls.k.mila.get(i)) for i, a in enumerate(cls.film["asks"])]

    def test_it_is_told_and_all_of_it_is_met(self):
        self.assertEqual([g[:2] for g in self.got], [(1, "band"), (1, "atka"), (1, "dekho"), (2, "haal"), (3, "kholo")])      # what is asked is not shown
        self.assertEqual((self.film["baaki"], gf.jaanch(self.film, self.k.model), gk_.teen_pal(self.film)["kami"]), ([], [], []))

    def test_what_comes_of_it_waits_for_the_line_that_tells_it(self):
        film = gf.banao(PARCHI, [line(1, "Socho, agar Ammeter band ho jaaye toh taar par kya hoga?", ("band ho", "Ammeter", "khulna-band", None, None, "Ammeter par rok")),
                                 line(2, "Tab electron taar par aakar wahin padaa rehta hai, taar ki jagah bhari rehti hai.", ("bhari", "Taar", "chamakna", None, None, "taar bhara chamke"))])
        k = film["kahani"]
        self.assertEqual((film["baaki"], gf.jaanch(film, k.model), gk_.teen_pal(film)["kami"]), ([], [], []))
        self.assertGreaterEqual(k.mila[1]["film_se"], film["lines"][0]["b"])
        self.assertLessEqual(k.mila[1]["film"], film["lines"][1]["b"])
        self.assertFalse([e for e in film["runs"]["r0"].kaam if e["k"] == "kaam" and e["t0"] < k.shuru + film["lines"][0]["b"]])
        ends = self.film["lines"][0]["b"]                             # and where the electron has to be brought before the shut door, that alone happens
        run = self.film["runs"]["r0"]
        moved = [e for e in run.kaam if e["k"] == "kaam" and self.k.shuru < e["t0"] < self.k.shuru + ends]
        self.assertEqual({e["f"] for e in moved}, {"f1"})             # only the one that brings the electron before the shut door

    def test_who_is_shut_begins_nothing_and_then_goes_on(self):
        (f, a, b), = self.k.kram["band"]
        turns = [e["t0"] for e in self.film["runs"]["r0"].kaam if e["k"] == "kaam" and e["f"] == f]
        self.assertFalse([t for t in turns if a <= t < b])
        self.assertTrue([t for t in turns if t >= b])

    def test_it_strives_before_the_door(self):
        (key, f, a, b), = gk_.dikhao(self.k, self.film)["koshish"]
        self.assertEqual((key, f), ("e⁻@jaal", "f2"))
        self.assertGreater(b - a, 1.5)

    def test_a_name_for_several_shuts_them_all_and_says_so_once(self):
        film = gf.banao(PARCHI, [line(1, "Lautne ka raasta band ho gaya.", ("band", "Lautne ka raasta", "khulna-band", None, None, "poora raasta band"))])
        self.assertEqual([r[0] for r in film["kahani"].kram["band"]], ["f2", "f3"])
        self.assertEqual(film["nazar"][-1]["nishan"], [["f2", "band", ""], ["f3", "band", "band"]])
        self.assertEqual(film["kahani"].band(), ["f2", "f3"])
        after = gf.banao(PARCHI, [line(2, "Isliye plate khaali reh jaati hai.", ("khaali", "Plate", "chamakna", None, None, "plate khaali"))], pehle=film["kahani"])      # the next shot finds it shut
        self.assertEqual((after["baaki"], after["kahani"].band()), ([], ["f2", "f3"]))


class ARoundThatGivesSomethingAway(unittest.TestCase):
    """Of six grains one is sold and five are sown again (our own Calvin cycle, tests/test_ghatna.py): each share on its own line, and what is made comes from where that lay of which it was made."""
    def test_each_share_on_its_line(self):
        p = deepcopy(BEEJ)
        p.update(schema=dp.SCHEMA, naam="Beej ka chakkar")
        p["cheez"]["beej"]["naam"], p["cheez"]["daana"]["naam"] = "beej", "daana"
        film = gf.banao(p, [line(1, "In paanch beejon se fasal hoti hai, aur khalihan mein chhah daane aate hain.", ("chhah daane", "Daana", "aana-jaana", "Fasal", "Khalihan", "chhah daane khalihan mein")),
                            line(2, "Inme se sirf ek daana haat mein bikta hai.", ("ek daana", "Daana", "aana-jaana", "Khalihan", "Haat", "ek daana haat tak")),
                            line(3, "Baaki paanch daane beej ban kar wapas khet mein aa jaate hain.", ("wapas khet", "Beej", "aana-jaana", "Khalihan", "Khet", "paanch beej khet mein")),
                            line(4, "Yahi chakkar baar-baar chalta hai, aur har baar ek daana haat jaata hai.", ("baar-baar", "Daana", "aana-jaana", "Khalihan", "Haat", "baar-baar"))])
        k = film["kahani"]
        self.assertEqual((film["baaki"], gf.jaanch(film, k.model), gk_.teen_pal(film)["kami"]), ([], [], []))
        self.assertEqual([(g["f"], g["n"] + 1) for g in k.ghatna if g["kya"] == "de"], [("f2", 1), ("f1", 2), ("f3", 3)])
        self.assertEqual(ghatna.sach(film["runs"]["r0"]), [])


class OnItsWay(unittest.TestCase):
    """"Beech ka padaav, aakhri manzil nahi" stood still over the place itself (11.7.2 b, 31 December 2026): the ring comes to it and goes on. Our own grain, barn and market."""
    LINES = [line(1, "Yeh khalihan hai.", ("khalihan", "Khalihan", "chamakna", None, None, "khalihan chamke")),
             line(2, "Khalihan daane ka beech ka padaav hai, aakhri manzil nahi.", ("beech ka padaav", "Khalihan", "chamakna", None, None, "PADAAV ude khalihan par"), ("aakhri manzil nahi", "daana", "bas dikhana", None, None, "daana aage jaaye")),
             line(3, "Kheti ka daana haat tak jaata hai, aur haat mein yahi daana bikta hai.", ("haat tak", "daana", "aana-jaana", "Khalihan", "Haat", "daana haat jaaye"), ("yahi daana", "daana", "chamakna", None, None, "daana chamke")),
             line(4, "Kya khalihan aakhri manzil hai?", ("aakhri manzil", "Khalihan", "chamakna", None, None, "khalihan chamke"))]

    @classmethod
    def setUpClass(cls):
        cls.model = ghatna.se_parchi(BEEJ)
        cls.film = gf.banao({**deepcopy(BEEJ), "schema": dp.SCHEMA, "point": "p1", "naam": "Beej ka chakkar"}, cls.LINES)
        cls.asks = {n: [a for a in cls.film["asks"] if a["n"] == n - 1] for n in (1, 2, 3, 4)}

    def test_from_the_one_that_makes_it_to_where_nothing_takes_it_farther(self):
        self.assertEqual(gk_.aage_ka(self.model, ["@khalihan"]), ["f2", "daana@khalihan", "f1", "daana@haat"])
        self.assertEqual(gk_.aage_ka(self.model, ["@haat"]), [])                             # the last place is on no way onward
        ring = gk_.aage_ka(ghatna.se_parchi(PARCHI), ["@jaal"])                              # a round has no end: once round, back to it
        self.assertEqual((ring[0], ring[-1], len(ring)), ("e⁻@jaal", "e⁻@jaal", 7))

    def test_the_line_has_one_ring_for_all_of_it(self):
        self.assertEqual([a.get("raah") for a in self.asks[2]], [["f2", "daana@khalihan", "f1", "daana@haat"]])
        rows = gk_.dikhao(self.film["kahani"], self.film)["yaad"]
        a, b = self.film["kahani"].when[1]
        self.assertAlmostEqual(rows[0][2] - self.film["kahani"].shuru, a + .3, places=1)      # from the line's first words
        self.assertTrue(rows[0][3] - self.film["kahani"].shuru <= b + .01)
        self.assertEqual([a.get("raah") for a in [*self.asks[1], *self.asks[4]]], [None, None])      # a place is only looked at, and what is asked is not shown

    def test_what_has_just_gone_is_spoken_of_once_more(self):
        self.assertEqual([(a["kya"], a.get("raah")) for a in self.asks[3]], [("safar", None), ("dekho", ["daana@khalihan", "f1", "daana@haat"])])
        k = self.film["kahani"]
        since, till = next((r[2] - k.shuru, r[3] - k.shuru) for r in gk_.dikhao(k, self.film)["yaad"] if r[0] == "daana@khalihan")
        self.assertTrue(k.when[2][0] + .99 <= since <= till - 2.4, (since, till, k.when[2]))      # there is time for it to go all the way before the line ends


class WhatIsMissing(unittest.TestCase):
    """What is said to be missing stands struck out on the card; who is only said not to do a thing is not missing ("Khiladi ✕", 11.6.2 b, line 43)."""
    def test_only_what_the_word_itself_says_is_not_there(self):
        kahe = lambda bol, shabd, cheez: next(iter(gf.banao({**deepcopy(BEEJ), "schema": dp.SCHEMA, "point": "p1", "naam": "Beej ka chakkar"}, [line(1, bol, (shabd, cheez, "bas dikhana", None, None, "us par ✕"))])["asks"]))["kya"]
        self.assertEqual(kahe("Is gaon mein tractor nahi hai.", "tractor nahi", "Tractor"), "soochi")
        self.assertEqual(kahe("Woh machine yahan hai hi nahi.", "hai hi nahi", "Tractor"), "soochi")
        self.assertNotEqual(kahe("Aakhri dost use manzil tak nahi le jaata.", "manzil tak nahi", "Dost"), "soochi")


class AllThatALineNames(unittest.TestCase):
    """Film c of 11.6.2 in rehearsal, 31 December 2026: "the membrane of the grana has both photosystems, PS I as well as PS II" with PS I half outside the picture, for the line's moment pointed at one of them."""
    def test_each_part_whose_name_is_said_is_in_the_frame(self):
        film = gf.banao(deepcopy(PARCHI), [*LINES[:2], line(3, "Is bench par dono hain, photocell bhi aur ammeter bhi.", ("dono", "Photocell", "chamakna", None, None, "dono chamken")), line(4, "Photocell metal ki ek plate hai.", ("photocell", "Photocell", "chamakna", None, None, "photocell chamke"))])
        eye = {n: next(r for r in film["nazar"] if r["n"] == n)["aankh"] for n in (2, 3)}
        self.assertTrue({"f1", "f3"} <= set(eye[2]))
        self.assertNotIn("f3", eye[3])                               # and no wider than what is said

    def test_a_line_that_points_at_nothing_keeps_the_frame_it_has(self):
        film = gf.banao(deepcopy(PARCHI), [*LINES[:2], line(3, "Ammeter ka naam baad mein aayega.")])
        self.assertNotIn("f3", next(r for r in film["nazar"] if r["n"] == 2)["aankh"] if any(r["n"] == 2 for r in film["nazar"]) else [])


class ThePartThatTheFormLights(unittest.TestCase):
    """Film b of 11.7.2, line 19: "yeh poore chakkar ka sabse zaroori kadam hai" had its ring at another part when the word came, though the form said "carboxylation hissa chamke"."""
    def test_the_round_is_lit_at_that_part(self):
        ask = lambda dikhe: next(iter(gf.banao({**deepcopy(BEEJ), "schema": dp.SCHEMA, "point": "p1", "naam": "Beej ka chakkar"}, [line(1, "Yeh poore chakkar ka sabse zaroori kadam hai.", ("zaroori kadam", "Chakkar ka teer", "chamakna", None, None, dikhe))])["asks"]))
        self.assertEqual(ask("bechne wala hissa chamke; bade shabd: ZAROORI")["dekho"], ["f1"])
        self.assertTrue(ask("poora chakkar chamke")["chale"])        # and where no part is named the ring goes round


class WhereItIsFrom(unittest.TestCase):
    """Film d of 11.7.2, in rehearsal on 31 December 2026: "yeh teen carbon wahi hain jo teen CO₂ lekar aaye the" over a thing that lay still, and "ADP, Pᵢ aur NADP⁺ bahar jaate" that never went, for "bahar" is the name of no place."""
    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao({**deepcopy(BEEJ), "schema": dp.SCHEMA, "point": "p1", "naam": "Beej ka chakkar"}, [
            line(1, "Khalihan se daana haat jaata hai.", ("jaata", "daana", "aana-jaana", "Khalihan", "Haat", "daana haat jaaye")),
            line(2, "Dhyan do, haat ka yeh maal wahi hai jo khet se beej lekar aaya tha.", ("wahi hai", "daana", "chamakna", None, None, "daana chamke")),
            line(3, "Fasal se nikalta maal daane ka hai, aur kuchh nahi.", ("nikalta maal", "daana", "aana-jaana", "Fasal", "bahar ka teer", "daana bahar jaaye"))])

    def test_the_ring_goes_the_whole_way_that_it_has_come(self):
        self.assertEqual([a["raah"] for a in self.film["asks"] if a.get("raah")], [["beej@khet", "f2", "daana@khalihan", "f1", "daana@haat"]])

    def test_what_has_gone_out_before_is_followed_by_the_ring(self):
        film = gf.banao({**deepcopy(BEEJ), "schema": dp.SCHEMA, "point": "p1", "naam": "Beej ka chakkar"}, [
            line(1, "Ek daana khalihan se haat jaata hai.", ("haat jaata", "daana", "aana-jaana", "Khalihan", "Haat", "daana haat jaaye")),
            line(2, "Yeh khalihan ab khaali khaali sa hai, aur gaon chain se hai.", ("khalihan", "Khalihan", "chamakna", None, None, "khalihan chamke")),
            line(3, "Kisaan ki asli kamaai yahi hai, jo ab haat pahunch chuki hai.", ("asli kamaai", "daana", "aana-jaana", None, "Haat", "daana haat ki or"))])
        k = film["kahani"]
        self.assertFalse([g for g in k.ghatna if g["n"] == 2])                         # nothing more goes there for it
        self.assertEqual([r[4] for r in gk_.yaad(k, film) if len(r) == 5], [["daana@khalihan", "f1", "daana@haat"]])

    def test_what_a_part_gives_goes_out_to_where_this_world_puts_it(self):
        (i, ask), = [(i, a) for i, a in enumerate(self.film["asks"]) if a["n"] == 2]
        self.assertEqual((ask["kya"], ask["se"], ask["tak"], ask.get("kami"), self.film["baaki"]), ("safar", ["f2"], ["@khalihan"], None, []))
        self.assertIn(i, self.film["mila"])


class OneEventALine(unittest.TestCase):
    """The script tells the light's coming and the excitement in two lines, and that a carrier goes by itself: each is seen on its own word."""
    LINES = [line(1, "Yeh photocell hai.", ("photocell", "Photocell", "chamakna")),
             line(2, "Roshni ki energy is plate tak pahunchti hai.", ("energy", "Roshni", "aana-jaana", None, "Plate", "roshni plate tak aaye")),
             line(3, "Is energy se plate ka ek electron excite ho jaata hai.", ("excite", "Electron", "aana-jaana", "Plate", "Plate ke upar", "electron uchhle")),
             line(4, "Collector yeh electron le leta hai.", ("collector", "Electron", "aana-jaana", "Plate", "Collector", "electron aaye")),
             line(5, "Energy scale par dekho, lautne ke raaste mein electron apni energy deta jaata hai.", ("scale", "energy scale", "dikhna", None, None, "scale par neeche")),
             line(6, "Aage badhne ke liye use dobara energy chahiye.", ("energy", "energy scale", "dikhna", None, None, "scale par upar")),
             line(7, "Lautne ka raasta koi fixed wire nahi hai.", ("raasta", "Lautne ka raasta", "chamakna")),
             line(8, "Uska pehla molecule Harkara khud chal kar taar tak jaata hai.", ("khud", "Harkara", "aana-jaana", None, "Taar", "harkara chale"))]

    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(PARCHI, cls.LINES)
        cls.k = cls.film["kahani"]

    def test_the_light_comes_on_one_word_and_excites_on_the_next(self):
        self.assertEqual((self.film["baaki"], gk_.teen_pal(self.film)["kami"], gf.jaanch(self.film, self.k.model)), ([], [], []))
        kya = {(a["n"] + 1, a["kya"]): self.k.mila[i] for i, a in enumerate(self.film["asks"]) if i in self.k.mila}
        came, excited = kya[(2, "urja")], kya[(3, "josh")]
        self.assertLess(came["film"], self.k.when[1][1] + 0.3)
        self.assertGreater(excited["film"], self.k.when[2][0])
        rows = gk_.haalat(self.k, self.film["runs"]["r0"])["patti"]["rows"]
        self.assertAlmostEqual(next(r[0] for r in rows if r[1] == "josh") - self.k.shuru, excited["film"], delta=0.05)
        self.assertEqual(len(self.k.pal["f1"][0]), 5)                             # the fifth: when its energy came

    def test_a_carrier_that_is_said_to_go_goes(self):
        self.assertEqual([(g["f"], g["kya"], g["n"] + 1) for g in self.k.ghatna if g["n"] == 7], [("f2", "lo", 8)])

    def test_the_scale_shows_what_comes_down_and_what_is_lifted(self):
        self.assertEqual([r[4] for r in self.film["star"]["kab"]], ["utar", "chadh"])

    def test_the_scale_stays_open_from_line_to_line_and_long_enough_to_be_seen(self):
        film = gf.banao(PARCHI, [line(1, "Yeh plate hai, aur yeh collector.", ("plate", "Plate", "chamakna", None, None, "plate chamke")),
                                 line(2, "Ab energy scale dekho: collector plate se kaafi upar hai.", ("scale", "energy scale", "dikhna", None, None, "scale par collector upar")),
                                 line(3, "Aur dhyan rakho, is lambe vaakya ke bilkul ant mein hi phir se dekho energy scale.", ("energy scale", "energy scale", "dikhna", None, None, "scale")),
                                 line(4, "Yeh plate hai.", ("plate", "Plate", "chamakna", None, None, "plate chamke"))])
        kab = film["star"]["kab"]
        self.assertGreaterEqual(kab[0][1], kab[1][0])
        self.assertGreaterEqual(kab[1][1] - kab[1][0], 3.4)

    def test_several_parts_called_by_one_name_bear_that_name(self):
        by = {r["n"] + 1: r["naam"] for r in self.film["nazar"]}
        self.assertIn("&raasta", by[7])
        self.assertNotIn("f2", by[7])
        self.assertIn("f2", by[8])                                                # till the voice names it
        self.assertEqual(gk_.dikhao(self.k, self.film)["samooh"]["&raasta"], {"naam": "Lautne ka raasta", "hisse": ["f2", "f3"]})


class TheSlipIsWrittenForItsFilm(unittest.TestCase):
    """The film of a teaching point is told on the slip's own world (30 December 2026): BIE's first slip for 11.6's film left out what the film speaks of, and the gate of the game threw it away."""
    BOLTE = {"Roshni": "photon", "Plate ke upar": "patti"}

    def test_a_name_that_code_would_only_guess_is_asked(self):
        found = gf.film_kami(PARCHI, LINES)
        self.assertEqual(len(found), 1)
        self.assertIn("'Roshni' (line 2; code would take it for 400 nm roshni)", found[0])
        self.assertEqual(gf.film_kami({**PARCHI, "bolte": self.BOLTE}, LINES), [])

    def test_a_thing_that_is_like_one_of_this_world_is_not_taken_for_it(self):
        more = LINES[:4] + [line(5, "Doosri plate bhi ek electron bhejti hai.", ("bhejti", "Electron", "aana-jaana", "Doosri plate", "Plate", "electron aaye"))] + LINES[5:]
        found = gf.film_kami({**PARCHI, "bolte": self.BOLTE}, more)
        self.assertIn("'Doosri plate' (line 5; code would take it for Plate)", found[0])

    def test_what_the_slip_says_a_name_is_goes_before_any_guess(self):
        slip = {**PARCHI, "bolte": {"Electron daata": "taar", "Meter": None}}
        naam = gf.Naam(gk.ek_ling(slip), ghatna.se_parchi(gk.ek_ling(slip)))
        self.assertEqual((naam.kaun("Electron daata"), naam.kaun("Meter")), ({"@taar"}, set()))
        self.assertEqual((naam.apna("Electron daata"), naam.apna("Meter")), (True, False))

    def test_a_name_is_of_the_slip_or_null(self):
        self.assertEqual(dp.dekho({**PARCHI, "bolte": {**self.BOLTE, "Ghadi": None, "Scale": "star", "Raasta": "raasta"}}), [])
        self.assertIn("bolte 'Roshni': 'chaand' is no place", dp.dekho({**PARCHI, "bolte": {"Roshni": "chaand"}})[0])
        self.assertIn("bolte: {", dp.dekho({**PARCHI, "bolte": ["Roshni"]})[0])

    def test_a_world_with_no_fair_game_still_stands_for_its_film(self):
        slip = {**PARCHI, "bolte": self.BOLTE}
        form, why = dp.bina_tasveer(slip)
        self.assertEqual((form, why), (None, ["2 parts that can be shut; a choice needs three"]))
        form, why = dp.bina_tasveer(slip, None, LINES)
        self.assertEqual((why, form["kadam"], form["khel_nahi"]), ([], [], "2 parts that can be shut; a choice needs three"))
        self.assertIn("Photocell", form["hukm"])

    def test_what_no_turn_brings_about_is_told(self):
        back = [*LINES[:4], line(5, "Ab taar ka electron hawa mein ud jaata hai.", ("ud", "Electron", "aana-jaana", "Taar", "Hawa", "electron hawa mein jaaye")), *LINES[5:]]
        self.assertTrue(any("the film's line 5 ('ud')" in x for x in gf.film_kami({**PARCHI, "bolte": self.BOLTE}, back)))

    def test_lines_of_other_things_ask_nothing_of_it(self):
        other = [line(n, "Ghoda daudta hai.", ("ghoda", "Ghoda", "chamakna", None, None, "ghoda")) for n in range(1, 6)]
        self.assertIn("speak of other things", gf.film_kami(PARCHI, other)[0])
        self.assertEqual(gf.film_kami(PARCHI, [{"point": "p1", "n": 1, "bol": "x", "pal": []}]), [])


class TheWordsOfAnotherForm(unittest.TestCase):
    """The same events, called in other words by the form (as BIE wrote 11.6's second film)."""
    LINES = [line(1, "Yeh photocell hai.", ("photocell", "Photocell", "chamakna")),
             line(2, "Roshni ki energy is plate tak pahunchti hai.", ("energy", "Roshni", "aana-jaana", None, "Plate", "roshni plate tak aaye")),
             line(3, "Is energy se plate ka ek electron excite ho jaata hai.", ("excite", "Electron", "roop badalna", None, None, "electron excite hokar chamke")),
             line(4, "Collector yeh electron le leta hai.", ("collector", "Electron", "aana-jaana", "Plate", "Collector", "electron aaye")),
             line(5, "Ab energy scale kholo.", ("energy scale", "energy scale", "dikhna", None, None, "scale khule")),
             line(6, "Is par plate neeche hai.", ("plate", "Plate", "dikhna", None, None, "plate ka nishaan neeche")),
             line(7, "Lautne ke raaste se naya electron aata hai, aur khaali jagah bhar jaati hai.", ("naya electron", "Electron", "aana-jaana", "Taar", "Plate", "electron plate tak aaye"),
                  ("bhar", "Plate ki khaali jagah", "mitna", None, None, "khaali jagah mite")),
             line(8, "Ab plate phir se taiyaar hai.", ("plate", "Plate", "chamakna"))]

    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(PARCHI, cls.LINES)
        cls.k = cls.film["kahani"]

    def test_each_is_met(self):
        self.assertEqual((self.film["baaki"], gf.jaanch(self.film, self.k.model), gk_.teen_pal(self.film)["kami"]), ([], [], []))

    def test_it_changes_by_being_excited(self):
        self.assertIn((3, "josh"), [(a["n"] + 1, a["kya"]) for a in self.film["asks"]])
        when = next(r[0] for r in gk_.haalat(self.k, self.film["runs"]["r0"])["patti"]["rows"] if r[1] == "josh") - self.k.shuru
        self.assertGreater(when, self.k.when[2][0])
        self.assertLess(when, self.k.when[2][1] + 0.4)

    def test_a_mark_on_the_scale_just_opened(self):
        self.assertEqual([a["kya"] for a in self.film["asks"] if a["n"] == 5], ["star"])
        self.assertEqual(next(a["kis"] for a in self.film["asks"] if a["n"] == 5), ["patti"])

    def test_the_empty_place_goes_by_being_filled(self):
        ask = next(a for a in self.film["asks"] if a["n"] == 6 and a["kya"] == "haal")
        self.assertEqual((ask["haal"], ask["key"]), ("bhara", "e⁻@patti"))


class NothingBeforeItsLine(unittest.TestCase):
    """BIE's own slip for 11.6's second film (job bi6-d, 30 December 2026) had more parts than the ones before it, and the told world did 27 things for 14 that the lines tell: P700 was excited two lines early, and filled
    before the voice asked who fills it. The same on our photocell."""
    LINES = [line(1, "Yeh photocell hai, aur is par roshni padti hai.", ("roshni", "Roshni", "aana-jaana", None, "Photocell", "roshni gire")),
             line(2, "Roshni ki energy plate tak pahunchti hai.", ("energy", "Roshni", "aana-jaana", None, "Plate", "roshni plate tak")),
             line(3, "Is energy se plate ka ek electron excite ho jaata hai.", ("excite", "Electron", "roop badalna", None, None, "electron excite")),
             line(4, "Collector yeh electron le leta hai.", ("collector", "Electron", "aana-jaana", "Plate", "Collector", "electron aaye")),
             line(5, "Ek chhota Harkara yeh electron utha leta hai.", ("Harkara", "Electron", "aana-jaana", "Collector", "Harkara", "harkara uthaye")),
             line(6, "Socho, yeh electron kahan jaayega, aur plate ko kaun bharega?", ("plate", "Plate", "chamakna", None, None, "khaali jagah")),
             line(7, "Harkara khud chal kar taar tak jaata hai.", ("khud", "Harkara", "aana-jaana", None, "Taar", "harkara chale")),
             line(8, "Wahan woh electron taar ko de deta hai.", ("deta", "Electron", "aana-jaana", "Harkara", "Taar", "electron taar par")), line(9, "Bas, itna hi.")]

    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(PARCHI, cls.LINES)
        cls.k = cls.film["kahani"]

    def test_each_turn_is_on_the_line_that_tells_of_it(self):
        self.assertEqual((self.film["baaki"], gk_.teen_pal(self.film)["kami"], gf.jaanch(self.film, self.k.model)), ([], [], []))
        self.assertEqual([(g["f"], g["kya"], g["n"] + 1) for g in self.k.ghatna], [("f1", "lo", 2), ("f1", "josh", 3), ("f1", "de", 4), ("f2", "lo", 5), ("f2", "chale", 7), ("f2", "de", 8)])

    def test_one_that_has_its_load_goes_on_its_word_and_waits_at_the_door(self):
        go, at = self.k.pal["f2"][-1][2:4]
        a, b = (self.k.shuru + x for x in self.k.when[6])
        self.assertTrue(a <= go < at <= b)
        self.assertLess(at, self.k.shuru + self.k.when[7][0])                     # and gives only on the next line

    def test_what_a_coming_line_tells_costs_more_now(self):
        i = next(i for i, a in enumerate(self.k.asks) if a["kya"] == "safar")
        self.assertIn(("de", "f2"), self.k.roko(i))
        self.assertNotIn(("de", "f1"), self.k.roko(i))                            # its own is no trespass

    def test_a_carrier_takes_its_load_though_the_next_seat_is_full(self):
        slip = deepcopy(PARCHI)
        slip["jagah"]["taar"]["hai"] = {"e⁻": 1}
        film = gf.banao(slip, self.LINES[:5] + self.LINES[8:])
        self.assertEqual(film["baaki"], [])
        self.assertNotIn("f3", [g["f"] for g in film["kahani"].ghatna])           # nobody has to clear the seat first, untold

    def test_an_answer_is_looked_for_six_lines_on(self):
        late = [*self.LINES[:5], line(6, "Taar ko electron mil jaata hai.", ("mil", "Electron", "aana-jaana", "Harkara", "Taar", "electron taar par")),
                line(7, "Socho, taar ko yeh electron kaun deta hoga?", ("taar", "Taar", "chamakna")), *[line(n, "Dhyan se dekho.") for n in range(8, 12)], self.LINES[7]]
        film = gf.banao(PARCHI, late)
        for m in film["mila"].values():
            m.pop("pehle_se", None)
        told = {i for i, a in enumerate(film["asks"]) if a["n"] == 5}
        for i in told:
            film["asks"][i]["tak"] = ["@jaal"]                                    # as if no line had told of it
        self.assertIn("line 7 asks, and what answers it has been seen", " ".join(gk_.jawab_pehle(film)))


class AJourneyThatTwoLinesTell(unittest.TestCase):
    """The rehearsal of 11.6 V2 (30 December 2026): "the last one goes to PS I itself", then "who fills the empty place?", then "it comes to P700 with the electron". The carrier went all the way on the first line, stood at the
    door through the question, and the line that tells of its coming had nothing to show. And a line that says what the electron has given away on its way was spoken for 7 s over a world in which nothing stirred. Our photocell."""
    LINES = [*NothingBeforeItsLine.LINES[:5],
             line(6, "Harkara khud chal kar taar ki taraf jaata hai.", ("khud", "Harkara", "aana-jaana", None, "Taar", "harkara chale")),
             line(7, "Ruko, pehle khud socho: plate ki khaali jagah kaun bharta hoga?", ("khaali jagah", "Plate", "chamakna", None, None, "khaali jagah chamke")),
             line(8, "Harkara electron lekar taar tak aata hai.", ("taar tak aata", "Harkara", "le jaana", None, "Taar", "harkara taar tak aaye")),
             line(9, "Wahan woh electron taar ko de deta hai.", ("deta", "Electron", "aana-jaana", "Harkara", "Taar", "electron taar par")), line(10, "Bas, itna hi.")]

    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(PARCHI, cls.LINES)
        cls.k = cls.film["kahani"]

    def test_each_line_sees_its_own_part_of_it(self):
        self.assertEqual((self.film["baaki"], gk_.teen_pal(self.film)["kami"], gf.jaanch(self.film, self.k.model)), ([], [], []))
        go = [(g["n"] + 1, g["a"] - self.k.shuru, g["b"] - self.k.shuru) for g in self.k.ghatna if g["kya"] == "chale"]
        self.assertEqual([n for n, _, _ in go], [6, 8])
        for n, a, b in go:
            self.assertTrue(self.k.when[n - 1][0] <= a < b <= self.k.when[n - 1][1])
        row = self.k.pal["f2"][-1]
        self.assertEqual((row[2], row[5], row[3]), (round(go[0][1] + self.k.shuru, 2), [round(go[0][2] + self.k.shuru, 2), round(go[1][1] + self.k.shuru, 2), gk_.BEECH], round(go[1][2] + self.k.shuru, 2)))

    def test_it_stays_in_the_frame_while_it_waits(self):
        rows = [r for r in self.film["nazar"] if r["n"] == 6]
        self.assertTrue(rows and all(r["bhi"] == ["f2"] and "f2" not in r["aankh"] for r in rows))          # seen, and not pointed at: that would answer the question

    def test_one_that_waits_on_its_way_comes_to_the_door_before_it_gives(self):
        film = gf.banao(PARCHI, [*self.LINES[:6], self.LINES[7], self.LINES[6], line(9, "Phir plate baar-baar electron deti hai, aur har baar bhar jaati hai.", ("baar-baar", "Electron", "aana-jaana", "Collector", "Plate", "electron plate tak aaye, baar-baar"))])
        for q in film["kahani"].pal["f2"]:
            self.assertIsNotNone(q[3])
            if len(q) > 5:
                self.assertTrue(q[2] < q[5][0] <= q[5][1] < q[3])

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_on_the_screen_it_goes_a_part_of_the_way_waits_and_arrives(self):
        game = gk.duniya(PARCHI)
        game["manch"] = gk.manch(game, NAKSHA)
        game["kahani"] = gk_.dikhao(self.k, self.film)
        turns = [{k: e[k] for k in ("t0", "t1", "f", "liya", "bana")} for e in self.film["runs"]["r0"].kaam if e["k"] == "kaam" and e["f"] == "f2"]
        row = self.k.pal["f2"][-1]
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "a.js"
            f.write_text("const window = globalThis; class Image { set src(v) { this.complete = true; } }; globalThis.Image = Image;\n" + (ROOT / "bie/brain/khel/ghatna_kahani.js").read_text(encoding="utf-8") + "\nconst g = " + json.dumps(game) + ", T = " + json.dumps(turns) + ", at = " + json.dumps([row[2] - 0.1, row[5][0] + 0.1, row[5][1] - 0.1, row[3] + 0.1]) + """;
                const place = k => k.slice(k.indexOf('@') + 1), thing = k => k.slice(0, k.indexOf('@')), J = g.manch.jagah, spot = (k, i) => { const s = J[place(k)] && J[place(k)].spots[thing(k)]; return s && s.length ? s[i % s.length] : null; };
                const K = window.KAHANI(g, g.manch, {spot, place, thing, mix: (a, b, u) => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u], ease: u => u, patti: () => 0, U: 56.25, JN: {}});
                console.log(JSON.stringify(at.map(t => K.jaanch.kitna({kaamF: {f2: T}}, 'f2', t))));""", encoding="utf-8")
            got = subprocess.run(["node", str(f)], capture_output=True, text=True)
        self.assertEqual(got.returncode, 0, got.stderr[-600:])
        x = json.loads(got.stdout)
        self.assertLess(x[0], 0.5)
        self.assertGreater(x[1], x[0] + 0.15)
        self.assertAlmostEqual(x[1], x[2], places=3)
        self.assertLess(x[2], 0.85)
        self.assertAlmostEqual(x[3], 1.0, places=2)

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_what_goes_keeps_its_name_near_the_line_that_is_written(self):      # PC had no name for most of its way: under it lay the subtitle (11.6 c, 31 December 2026)
        game = gk.duniya(PARCHI)
        game["manch"] = gk.manch(game, NAKSHA)
        game["kahani"] = gk_.dikhao(self.k, self.film)
        turns = [{k: e[k] for k in ("t0", "t1", "f", "liya", "bana")} for e in self.film["runs"]["r0"].kaam if e["k"] == "kaam" and e["f"] == "f2"]
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "a.js"
            f.write_text("const window = globalThis; class Image { set src(v) { this.complete = true; } }; globalThis.Image = Image;\n" + (ROOT / "bie/brain/khel/ghatna_kahani.js").read_text(encoding="utf-8") + "\nconst g = " + json.dumps(game) + ", T = " + json.dumps(turns) + """;
                const place = k => k.slice(k.indexOf('@') + 1), thing = k => k.slice(0, k.indexOf('@')), J = g.manch.jagah, spot = (k, i) => { const s = J[place(k)] && J[place(k)].spots[thing(k)]; return s && s.length ? s[i % s.length] : null; };
                const ulta = o => Array.isArray(o) && o.length === 2 && o.every(v => typeof v === 'number') ? [o[0], 56.25 - o[1]] : Array.isArray(o) ? o.map(ulta) : o && typeof o === 'object' ? Object.fromEntries(Object.entries(o).map(([k, v]) => [k, ulta(v)])) : o; g.manch = ulta(g.manch); Object.assign(J, g.manch.jagah);      // here its name is over it: turned upside down, it is under it, as PC's is
                let last = null; const likho = (c, o, x, y, s) => { last = [x, y]; };
                const K = window.KAHANI(g, g.manch, {spot, place, thing, mix: (a, b, u) => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u], ease: u => u, patti: likho, U: 56.25, JN: {}});
                const kaal = {kaamF: {f2: T}}, b = K.box('f2', kaal, 0), R = (b[2] - b[0]) / 2.6, p = [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2], k = 10, H = 700, c = {measureText: s => ({width: 40 / k})}, out = [];
                for (let tal = p[1] + 14; tal > p[1] - 3; tal -= .25) { last = null; K.naam(c, kaal, 0, {k, W: 1200, H, x: p[0], y: tal - (H / 2 - 200 - 8) / k, niche: 200, now: 0}, {f2: 'Harkara'}, []); out.push({tal, at: last}); }
                console.log(JSON.stringify({p, R, h: 14 / k, w: (40 + 14 * .95) / k, out}));""", encoding="utf-8")
            got = subprocess.run(["node", str(f)], capture_output=True, text=True)
        self.assertEqual(got.returncode, 0, got.stderr[-600:])
        said = json.loads(got.stdout)
        (x, y), R, h, w = said["p"], said["R"], said["h"], said["w"]
        there = [q for q in said["out"] if q["tal"] > y + 0.3]
        self.assertTrue(all(q["at"] for q in there))                                               # it has its name as long as it is seen itself
        self.assertTrue(all(q["at"][1] + 0.79 * h <= q["tal"] for q in there))                     # and the name is never under that line
        self.assertAlmostEqual(there[0]["at"][0], x, delta=0.3)                                    # with room, under it as before
        self.assertGreater(there[0]["at"][1], y + R)
        self.assertGreater(there[-1]["at"][0] - w / 2, x + R - 0.3)                                # without room, beside it, and not on it
        self.assertLess(max(abs(a["at"][0] - b["at"][0]) + abs(a["at"][1] - b["at"][1]) for a, b in zip(there, there[1:])), 1.6)      # step by step, no jump
        self.assertIsNone(said["out"][-1]["at"])                                                   # what is itself under the line has no name that stands alone

    def test_what_it_has_given_away_comes_down_on_the_scale_and_no_farther_than_it_has_gone(self):
        film = gf.banao(PARCHI, [*self.LINES[:5], line(6, "Lautne ke raaste mein ek se agle tak jaate hue electron apni energy ka ek hissa de chuka hota hai.", ("ek se agle", "Electron", "aana-jaana", "Collector", "Harkara", "electron chale"),
                                                       ("energy ka ek hissa", "energy scale", "bharna-khaali", None, None, "scale par thoda neeche")),
                                 line(7, "Ab aage badhne ke liye use roshni se dobara energy chahiye.", ("roshni se dobara", "Roshni", "chamakna", None, "Photocell", "roshni gire"))])
        (down, up), when = film["star"]["kab"][-2:], film["kahani"].when
        asks = {(a["n"] + 1, a["kya"]): a for a in film["asks"]}
        self.assertEqual((down[4], down[6][0], down[6][1]), ("utar", ["jaal", "f2"], "energy ka ek hissa"))       # not to the wire's end, where it has not come yet
        self.assertLess(down[0], asks[(6, "star")]["kab"] - 0.4 + 1e-6)                                          # it is looked at from the word that tells of the going
        self.assertEqual((up[4], up[3]), ("chadh", 6))                                                           # and the next line lifts it, when the light falls
        self.assertGreaterEqual(up[0], asks[(7, "roshni")]["kab"])
        self.assertAlmostEqual(down[1], up[0])
        self.assertGreaterEqual(up[1], when[6][1])


class ToldOnceMore(unittest.TestCase):
    """What film job bi6-g showed (31 December 2026): "whole again" stood written over a seat with a plus, and light fell on a seat that had long lost its electron. Our photocell."""
    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(PARCHI, [
            line(1, "Is photocell par roshni padti hai aur plate ka electron excite ho jaata hai.", ("roshni", "Roshni", "aana-jaana", None, "Photocell", "roshni gire"), ("excite", "Electron", "aana-jaana", "Plate", "Plate ke upar", "electron uchhle")),
            line(2, "Phir collector is electron ko le leta hai.", ("collector", "Electron", "aana-jaana", "Plate", "Collector", "electron collector par aaye")),
            line(3, "Roshni yahi kaam karti hai: woh electron ko phir se energy deti hai.", ("Roshni", "Roshni", "chamakna", None, "Photocell", "roshni gire"), ("phir se energy", "energy scale", "bharna-khaali", None, None, "electron upar")),
            line(4, "Lautne wala electron use phir poora kar deta hai, aur yeh baar-baar chalta rehta hai.", ("phir poora", "Electron", "aana-jaana", "Collector", "Plate", "electron plate tak aaye, baar-baar, label: plate poori")),
            line(5, "Yahi is poore raaste ki kahani hai, shuru se aakhir tak.")])
        cls.k = cls.film["kahani"]

    def test_the_first_one_comes_while_its_line_is_said_and_its_word_waits_for_it(self):
        i = next(i for i, a in enumerate(self.k.asks) if a["n"] == 3 and a["kya"] == "safar")
        came, (a, b) = self.k.mila[i]["pehla"], self.k.when[3]
        self.assertTrue(a < came <= b, (a, came, b))
        card = next(r for r in self.film["shabd"] if r[2] == "plate poori")
        self.assertAlmostEqual(card[0], came, delta=0.02)
        run = self.film["runs"]["r0"]
        now = [r[1] for r in gk_.haalat(self.k, run)["patti"]["rows"] if r[0] <= self.k.shuru + card[0] + 0.05][-1]
        self.assertIn(now, ("aam", "josh"))                                       # it is whole (or lit already) when "whole" stands there, and wears no plus
        self.assertEqual(ghatna.sach(run), [])
        x = [q[2] for q in self.k.kram["khula"]]
        self.assertTrue(len(x) == 1 or x[0] < x[1])                               # quicker only till it is there

    def test_light_told_of_again_shows_the_way_it_once_sent_it(self):
        (a, b, since, till), = gk_.dikhao(self.k, self.film)["yaad"]
        self.assertEqual((a, b), ("e⁻@patti", "e⁻@jaal"))
        s, (x, y) = self.k.shuru, self.k.when[2]
        self.assertTrue(x - 0.1 <= since - s < till - s <= y + 1.0)
        self.assertEqual(gk_.dikhao(self.k, {**self.film, "star": None})["yaad"], [])

    def test_a_going_over_that_is_told_once_more_is_shown_as_a_ring_and_not_done_again(self):
        """Line 19 of the same film: "P700 gave its electron away, so a place is empty in it" was said for six seconds over a picture on which nothing stirred: it had gone long ago, and it cannot go twice."""
        said = [*LINES[:4], line(5, "Ab socho, plate ne apna ek electron de diya, toh uski ek jagah khaali ho gayi hai, yeh yaad rakho.", ("ek electron de diya", "Electron", "aana-jaana", "Plate", "Collector", "electron plate se collector ki or jaata dikhe"))]
        film = gf.banao(PARCHI, said)
        k = film["kahani"]
        i, ask = next((i, a) for i, a in enumerate(k.asks) if a["n"] == 4 and a["kya"] == "safar")
        if not k.mila[i].get("pehle_se"):
            self.skipTest("the world had another electron to send")
        (a, b, since, till), = gk_.dikhao(k, film)["yaad"]
        self.assertEqual((a, b), ("e⁻@patti", "e⁻@jaal"))
        self.assertTrue(k.when[4][0] <= since - k.shuru + 0.21 and till - k.shuru <= k.when[4][1] + 0.01 and till - since > 1.6)
        first = next(i for i, a in enumerate(k.asks) if a["n"] < 4 and a["kya"] in ("safar", "josh"))
        self.assertFalse(k.mila[first].get("pehle_se"))                                # and where it goes for the first time it is seen itself, with no ring


class SeenWithTheSoundOff(unittest.TestCase):
    """Film V2 of 11.6c, watched with its sound off (31 December 2026): "the electron of PS II goes on towards PS I" over a picture on which nothing went and PS II had no name; "you will have thought that this one fills it" for eight seconds over
    a picture that stood. Our photocell."""
    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(PARCHI, [*LINES[:4],
            line(5, "Collector se yeh electron harkare ko milta hai, aur woh ise taar tak le jaata hai.", ("harkare", "Electron", "aana-jaana", "Collector", "Taar", "electron collector se taar tak jaaye")),
            line(6, "Ek clue: Photocell ka electron isi raaste mein Ammeter ki taraf aage badh raha hai, dhyan se dekho.", ("clue", "Electron", "chamakna", None, None, "electron chamke, label: clue"), ("raaste mein", "Electron", "aana-jaana", "Collector", "Harkara", "electron collector se harkare par")),
            line(7, "Aapne socha hoga ki yahi electron plate ki khaali jagah bharta hai; ab dekho kya hota hai.", ("Aapne socha hoga", "Electron", "dikhna", None, None, "Lautne ka raasta ka electron plate ke paas dhundhla dikhe")),
            line(8, "Plate ke paas ab bhi ek electron kam hai.", ("ek electron kam", "Plate", "ginna", None, None, "plate par label: −1 e⁻"))])
        cls.k = cls.film["kahani"]
        cls.d = gk_.dikhao(cls.k, cls.film)

    def test_a_part_that_the_voice_names_bears_its_name(self):
        """Whatever its line asks for; and it keeps it, as every name does."""
        said = {i: t for t, i in self.film["bole"]}
        self.assertTrue(self.k.when[5][0] < said["f3"] < self.k.when[5][1])
        self.assertNotIn("f3", [i for r in self.film["nazar"] for i in r["naam"]])       # no line asks for it
        self.assertEqual([i for i in said if i[0] == "@"], [])                            # the slip's name of a place may be an everyday word ("Aage")

    def test_a_going_over_onto_a_carrier_is_shown_once_more_by_the_way_it_went(self):
        ask = next(i for i, a in enumerate(self.k.asks) if a["n"] == 5 and a["kya"] == "safar")
        was = self.k.mila[ask]
        try:                                                                              # (this small world had time to send it round again; the film's had not)
            self.k.mila[ask] = {"film": self.k.asks[ask]["kab"], "pehle_se": True, "nag": (2,)}
            a, b, since, till, way = next(r for r in gk_.yaad(self.k, self.film) if len(r) == 5)
        finally:
            self.k.mila[ask] = was
        self.assertEqual((a, b, way), ("e⁻@jaal", "e⁻@taar", ["e⁻@jaal", "e⁻@taar"]))     # it was carried on since: as far as it was brought
        stops = {2: [["@patti", -1.0, 1.0], ["f1", 2.0, 3.0], ["@jaal", 4.0, 5.0], ["f2", 6.0, 99.0]]}
        self.assertEqual(gk_._gaya(self.k, stops, self.k.asks[ask], (), 7.0), ["e⁻@jaal", "f2"])          # and to the carrier itself, while it has it
        self.assertEqual(gk_._gaya(self.k, stops, self.k.asks[ask], (), 5.5), [])                          # nothing that has not been yet
        self.assertTrue(self.k.when[5][0] <= since - self.k.shuru < till - self.k.shuru <= self.k.when[5][1] + 0.01)

    def test_what_the_voice_only_thinks_aloud_is_a_thought_and_no_event(self):
        (key, parts, since, till), = self.d["socha"]
        self.assertEqual((key, parts), ("e⁻@patti", ["f2", "f3"]))
        self.assertTrue(self.k.when[6][0] < since - self.k.shuru < till - self.k.shuru <= self.k.when[6][1] + 0.01)
        self.assertFalse([g for g in self.k.ghatna if g["n"] == 6])                      # nothing is done for it
        seat = gk_.haalat(self.k, self.film["runs"]["r0"])["patti"]["rows"]
        self.assertEqual([r[1] for r in seat if r[0] <= till][-1], "kam")               # and the place is as empty as before
        self.assertIn("@patti", [i for r in self.film["nazar"] if r["n"] == 6 for i in r["dekho"]])

    def test_one_more_and_one_less_stand_beside_the_seat_they_are_said_of(self):
        (key, said, since, till), = self.d["ghata"]
        self.assertEqual((key, said), ("e⁻@patti", "−1 e⁻"))
        self.assertTrue(self.k.when[7][0] < since - self.k.shuru < till - self.k.shuru <= self.k.when[7][1] + 0.01)

    def test_it_is_drawn_and_the_look_at_the_film_sees_it(self):
        """``badla``: what is drawn on the picture and is no thing of the world going somewhere was "the screen stays still" (12 lines of job bi6-h). And a picture asked for by the look changes nothing of the film's own."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        plain = BytesIO()
        Image.new("RGB", (160, 90), (120, 140, 130)).save(plain, "PNG")
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            gf.page(PARCHI, self.film, NAKSHA, "data:image/png;base64," + base64.b64encode(plain.getvalue()).decode(), Path(tmp) / "f.html")
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                              # no browser on this machine
                self.skipTest(str(exc)[:80])
            tab, bad = browser.new_page(viewport={"width": 1280, "height": 720}), []
            tab.on("pageerror", lambda e: bad.append(str(e)))
            tab.goto((Path(tmp) / "f.html").as_uri())
            tab.wait_for_function("!!window.FILM")
            s = self.k.shuru
            got = tab.evaluate("""async ([socha, chup, naam]) => { const P = window.PACK, G = window.GHATNA_FILM(P.khel[0], P.film, P); await G.M.taiyaar; await document.fonts.ready; const v = document.createElement('canvas'); v.width = 1280; v.height = 720; const c = v.getContext('2d');
                const pic = f => { for (let i = 0; i < 60; i++) G.paint(c, 1280, 720, 1, f, 3, 560, .08); return v.toDataURL(); }, two = (a, b) => { pic(a); G.badla(a); G.badla(a); pic(b); return G.badla(b); };
                const same = pic(socha); G.badla(socha); G.badla(socha); const out = {chala: two(socha, socha + .5), thehra: two(chup, chup), wahi: pic(socha) === same}; pic(naam); const dikha = G.gawah(naam), bole = P.film.bole; P.film.bole = []; const were = P.film.nazar.map(r => r.naam); P.film.nazar.forEach(r => { r.naam = []; }); pic(naam);
                const bina = G.gawah(naam); P.film.bole = bole; P.film.nazar.forEach((r, i) => { r.naam = were[i]; }); return {...out, gawah: {dikha, bina, jagah: G.jagah(naam)}}; }""", [self.d["socha"][0][2] - s + 1.0, self.k.when[7][1] - 0.2, next(t for t, i in self.film["bole"] if i == "f3") + 1.0])
            browser.close()
        self.assertEqual(bad, [])
        gawah = got.pop("gawah")
        self.assertEqual(got, {"chala": 1, "thehra": 0, "wahi": True})
        self.assertEqual([k[:4] for k in gawah["dikha"]["kaun"] if k[0] == "f3" and len(k) == 6], [["f3", "Ammeter", 1, 1]], gawah["dikha"])      # what the line tells of: whole in the picture, and named
        self.assertGreater(gawah["dikha"]["akshar"], 8)
        self.assertEqual([[k[3] for k in gawah[x]["kaun"] if k[0] == "@jaal" and len(k) == 6] for x in ("dikha", "bina")], [[1], [0]])      # its name taken away: the look says so
        self.assertTrue(all(0 <= a < b <= 100 for a, b in zip(gawah["jagah"][:2], gawah["jagah"][2:])), gawah["jagah"])   # where it is, in % of the frame: a phone held upright looks there with its second eye

    def test_a_card_does_not_stand_on_what_its_line_tells_of(self):
        """Film d of 11.7.2 in rehearsal (31 December 2026): "6 × 3-PGA" stood on one of the six, and on the name of their place. NIYAM TG-126."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        plain = BytesIO()
        Image.new("RGB", (160, 90), (120, 140, 130)).save(plain, "PNG")
        f, n = next((r["a"] + 0.5 * (q["a"] - r["a"]), r["nag"][0]) for r, q in zip(self.film["nazar"], self.film["nazar"][1:]) if r["nag"] and q["a"] - r["a"] > 1)
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            gf.page(PARCHI, self.film, NAKSHA, "data:image/png;base64," + base64.b64encode(plain.getvalue()).decode(), Path(tmp) / "f.html")
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                              # no browser on this machine
                self.skipTest(str(exc)[:80])
            tab = browser.new_page(viewport={"width": 1280, "height": 720})
            tab.goto((Path(tmp) / "f.html").as_uri())
            tab.wait_for_function("!!window.FILM")
            got = tab.evaluate("""async ([f, n]) => { const P = window.PACK, G = window.GHATNA_FILM(P.khel[0], P.film, P); await G.M.taiyaar; const c = document.createElement('canvas').getContext('2d'); for (let i = 0; i < 90; i++) G.paint(c, 1280, 720, 1, f, 3, 560, .08);
                const at = G.duniya(f), v = G.nazarAb(), b = G.M.nagBox(n, G.kaal(at.r), at.t), px = [640 + (b[0] - v.x) * v.k, 360 + (b[1] - v.y) * v.k, 640 + (b[2] - v.x) * v.k, 360 + (b[3] - v.y) * v.k], w = 2 * Math.abs(640 - (px[0] + px[2]) / 2) + px[2] - px[0] + 20, y = px[1];
                return {px, w, upar: [G.card('test1', w, y, px[3] - px[1], f), (1280 - w) / 2], door: [G.card('test2', 200, y + 200 < 560 ? y + 200 : y - 200, 40, f), 540]}; }""", [f, n])
            browser.close()
        x, mid = got["upar"]
        cover = lambda x: max(0, min(x + got["w"], got["px"][2]) - max(x, got["px"][0]))
        self.assertGreater(cover(mid), 40, got)                      # in the middle it would have stood on the electron
        self.assertEqual(cover(x), 0, got)
        self.assertEqual(got["door"][0], got["door"][1])             # where it covers nothing it stands in the middle


class WordsForAnEyeWithoutEars(unittest.TestCase):
    """"Film ko mute karke bhi verify karna" (Navin, 30 December 2026): the writer's own "label: ..." of a line was read by nobody where a chain is told; "greater = higher on this scale" was only spoken. Our photocell."""
    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(PARCHI, [
            line(1, "Is photocell par roshni padti hai, aur yahi roshni dhakka deti hai.", ("roshni", "Roshni", "aana-jaana", None, "Photocell", "roshni gire, label: roshni = dhakka")),
            line(2, "Plate ka electron excite hokar collector par jaata hai.", ("electron", "Electron", "aana-jaana", "Plate", "Collector", "electron jaaye, label: Collector")),
            line(3, "Ab plate par ek electron kam hai, aur yahi uska haal hai.", ("ek electron kam", "Plate", "ginna", None, None, "plate par label: −1 e⁻"), ("haal", "Plate", "dikhna", None, None, "label: plate ka naya haal")),
            line(4, "Collector ke paas yeh electron hai, aur yahin se woh aasaani se aage diya ja sakta hai.", ("Collector", "Collector", "chamakna", None, None, "collector chamke"), ("aasaani se aage", "Aage ka teer", "dikhna", None, None, "collector se aage ki or teer, label: aasaani se aage")),
            line(5, "Ruko, pehle khud socho: plate ko kaun bharega?", ("kaun", "Plate", "chamakna", None, None, "khaali jagah chamke, label: kaun?"))])
        cls.k = cls.film["kahani"]

    def test_a_word_that_is_no_thing_of_the_picture_is_a_card_with_its_line(self):
        self.assertEqual([r[2] for r in self.film["shabd"]], ["roshni = dhakka", "plate ka naya haal", "aasaani se aage"])      # not a name that stands there, not a sign that the seat wears, not on the film's own question
        for (a, b, _), n in zip(self.film["shabd"], (0, 2, 3)):
            self.assertTrue(self.k.when[n][0] <= a < b and b - a >= 1.39)
            self.assertLess(b, self.k.when[n][1] + 1.4)

    def test_two_of_one_line_are_read_one_after_the_other(self):
        film = gf.banao(PARCHI, [line(1, "Photocell par neeli roshni padti hai aur plate ko energy milti hai, dekho.", ("neeli", "Roshni", "dikhna", None, "Photocell", "label: neeli = tez"), ("roshni", "Roshni", "aana-jaana", None, "Photocell", "roshni gire, label: 400 nm"))])
        one, two = film["shabd"]
        self.assertGreaterEqual(one[1] - one[0], 1.59)
        self.assertEqual(one[1], two[0])

    def test_on_from_here_points_to_who_takes_it_and_names_nobody(self):
        ask = next(a for a in self.film["asks"] if a["kya"] == "teer")
        self.assertEqual((ask["kahan"], ask["hissa"], ask["dekho"]), ("e⁻@jaal", "f2", ["@jaal"]))
        self.assertEqual(self.film["baaki"], [])
        (key, f, a, b), = gk_.dikhao(self.k, self.film)["teer"]
        self.assertEqual((key, f), ("e⁻@jaal", "f2"))
        self.assertTrue(self.k.when[3][0] < a - self.k.shuru < b - self.k.shuru <= self.k.when[3][1] + 0.01)
        self.assertNotIn("f2", [i for r in self.film["nazar"] if r["n"] == 3 for i in r["naam"]])

    def test_on_from_here_leads_down_the_scale_when_the_scale_is_open(self):
        """11.6 V2, lines 8 to 12: "from here it is easily handed on" was an arrow in the world only; why it is easy (it stands high, and what takes it lies lower) nobody saw. Beside an open scale the way on leads down from its bar."""
        said = [*LINES[:4], line(5, "Ab energy scale dekho: collector plate se upar hai, yaani electron ke paas yahan zyada energy hai.", ("scale", "energy scale", "dikhna", None, None, "scale par collector upar")),
                line(6, "Aur yahin se electron aasaani se aage diya ja sakta hai.", ("yahin se", "Collector", "chamakna", None, None, "scale par collector ka nishaan chamke"), ("aasaani se aage", "Aage ka teer", "dikhna", None, None, "collector se aage ki or teer"))]
        film = gf.banao(PARCHI, said)
        (at, a, b), = film["star"]["aage"]
        self.assertEqual(at, "jaal")
        self.assertTrue(film["kahani"].when[5][0] <= a < b <= film["kahani"].when[5][1] + 0.01)
        self.assertTrue(any(r[0] - 0.5 <= a <= r[1] for r in film["star"]["kab"]))
        self.assertEqual(self.film.get("star") and self.film["star"]["aage"], [])      # no scale is looked at in this one: the world's own arrow is enough


class TheScaleInOneLook(unittest.TestCase):
    """What is held against what, each by its name; a row of steps by its one name; and nothing on it that nobody has placed."""
    def test_two_of_one_line_are_seen_together_and_then_keep_a_small_name(self):
        film = gf.banao(PARCHI, [line(1, "Ab energy scale par dekho: plate yahan hai, aur collector usse bhi upar.", ("plate", "Plate", "dikhna", None, None, "scale par plate ka nishaan"), ("collector", "Collector", "dikhna", None, None, "scale par collector ka nishaan")),
                                 line(2, "Is scale par upar matlab zyada energy, aur taar ka nishaan neeche hai.", ("taar", "Taar", "dikhna", None, None, "scale par taar ka nishaan")), line(3, "Yeh plate hai.", ("plate", "Plate", "chamakna"))])
        kab = film["star"]["kab"]
        self.assertEqual([r[2] for r in kab], [["patti", "jaal"], ["patti", "jaal"], ["taar"]])
        self.assertEqual(kab[2][5], ["patti", "jaal"])
        self.assertEqual(film["star"]["jode"], [{"naam": "Lautne ka raasta", "ids": ["f2", "taar"]}])      # the wire's end is filled by one of them and emptied by the other

    def test_what_an_end_of_it_means_is_lit_when_the_voice_says_so(self):
        """11.6 V2's rehearsal: "higher on this scale is a more negative redox potential", nine seconds over a scale on which nothing stirred."""
        said = [*LINES[:4], line(5, "Ab energy scale dekho: collector plate se upar hai, yaani electron ke paas yahan zyada energy hai.", ("scale", "energy scale", "dikhna", None, None, "scale par collector upar")), *LINES[5:]]
        film = gf.banao(PARCHI, said)
        a, b = film["kahani"].when[4]
        (t, till, end, way), = film["star"]["sire"]
        self.assertEqual(end, "upar")
        self.assertTrue(a <= way < t < b and till - t >= 2, (a, way, t, till, b))      # the way up from "upar" on, the words when they are said
        self.assertEqual(gf.banao(PARCHI, LINES)["star"]["sire"], [])                  # nobody has said what its ends mean

    def test_an_end_is_known_by_its_telling_words_and_from_the_other_side(self):
        """11.6 V3's rehearsal: "greater means higher on this scale, more negative" and "in Chemistry it is the other way: more positive" were said over a scale that stood still."""
        slip = json.loads(json.dumps(PARCHI))
        slip["star"].update(naam="taar potential scale", upar_bhi="taar potential zyada negative", neeche_bhi="taar potential kam negative")
        ask = ("scale", "taar potential scale", "dikhna", None, None, "scale par nishaan")
        ends = lambda *said: [(r[2], r[3] <= r[0]) for r in gf.banao(slip, [*LINES[:4], *[line(5 + i, x, *([(x.split()[0], *ask[1:])] if asked else [])) for i, (x, asked) in enumerate(said)]])["star"]["sire"]]
        self.assertEqual(ends(("Yahan greater ka matlab hai is scale par upar hona, yaani zyada negative.", True), ("Par doosri kitaab mein iska matlab ulta hai: zyada positive.", True)), [("upar_bhi", True), ("neeche_bhi", True)])
        kaha = gf.banao(slip, [*LINES[:4], line(5, "Yahan upar hona, yaani zyada negative.", ("Yahan", *ask[1:])), line(6, "Par doosri kitaab mein ulta hai: zyada positive.", ("Par", *ask[1:]))])["star"]["sire"]
        self.assertEqual([r[4:] for r in kaha], [[], ["zyada positive"]])              # "kam negative" and "zyada positive" are one end: its other name stands beside it once it is said
        self.assertEqual(ends(("Yeh plate zyada negative hai.", False), ("Aur yeh kam hai.", True)), [])      # a line that does not look at the scale, and one that says half of it


    def test_a_centre_no_light_falls_on_is_not_put_on_it(self):
        slip = deepcopy(PARCHI)
        slip["hisse"][2]["bina"] = ["roshni"]
        slip["star"]["kahan"]["taar*"] = 8
        lines = [line(1, "Yeh plate hai, aur is par roshni padti hai.", ("roshni", "Roshni", "aana-jaana", None, "Photocell", "roshni gire")), line(2, "Ab energy scale dekho.", ("scale", "energy scale", "dikhna", None, None, "scale"))]
        self.assertEqual({r[0] for r in gf.banao(slip, lines)["star"]["rows"]}, {"patti", "patti*", "jaal", "f2"})
        lines.append(line(3, "Aur yeh taar hai.", ("taar", "Taar", "chamakna")))
        self.assertIn("taar*", {r[0] for r in gf.banao(slip, lines)["star"]["rows"]})

    def test_a_thing_bears_the_films_own_name_everywhere(self):
        slip = {**PARCHI, "bolte": {"Pakadne wala": "jaal", "Khaali jagah": "patti", "Photocell (kaanch)": "Photocell", "Taar": "taar"}}
        film = gf.banao(slip, [line(1, "Ab energy scale dekho: pakadne wala plate se kaafi upar hai.", ("scale", "energy scale", "dikhna", None, None, "scale")), line(2, "Yeh plate hai.", ("plate", "Plate", "chamakna"))])
        self.assertEqual(film["naye_naam"], {"@jaal": "Pakadne wala"})
        self.assertIn("Pakadne wala", [r[1] for r in film["star"]["rows"]])


class WhatLiesInsideAPart(unittest.TestCase):
    """The first picture BIE made with its photosystems cut open (job bi6-e, 30 December 2026): the seats lay inside the parts, and a carrier walked through the wall to them, light went over the acceptor to the
    pigment, and the name of one part lay on the part on top of it."""
    def setUp(self):
        self.slip = deepcopy(PARCHI)
        self.slip["jagah"]["taar"]["roop"] = "a small terminal inside the Ammeter"
        self.naksha = deepcopy(NAKSHA)
        self.naksha["areas"].update({"Hawa": _box(0, 0, 100, 27), "Ammeter": _box(60, 28, 30, 24), "Taar": _box(71, 36, 8, 8)})
        self.naksha["at"].update({"Hawa": [50, 13], "Ammeter": [66, 46], "Taar": [75, 40]})
        self.game = gk.duniya(self.slip)
        self.game["manch"] = gk.manch(self.game, self.naksha)

    def test_a_carrier_comes_to_the_wall_and_not_through_it(self):
        se, ko = self.game["manch"]["ghaat"]["f2"]
        self.assertIsNone(se)                                                     # the collector lies open: it stands beside it, as before
        wall, water = self.game["manch"]["hisse"]["f3"]["poly"], self.game["manch"]["jagah"]["hawa"]["poly"]
        self.assertTrue(gk.dd._andar(water, *ko))
        self.assertFalse(gk.dd._andar(wall, *ko))
        self.assertLess(gk.dd._kinara(wall, *ko), self.game["kahani"]["chalte"]["f2"]["r"])      # it touches it
        self.assertNotIn("ghaat", gk.manch(gk.duniya(PARCHI), NAKSHA))            # a slip that says of no seat that it lies inside

    def test_a_name_lies_on_no_other_part(self):
        self.naksha["areas"]["Ammeter"], self.naksha["at"]["Ammeter"] = _box(20, 20, 15, 12), [27, 26]
        self.slip["jagah"]["taar"].pop("roop")
        there = gk.manch(gk.duniya(self.slip), self.naksha)
        x, y = there["hisse"]["f1"]["naam_at"]
        half = (0.95 * len("Photocell") + 1.6) / 2
        self.assertFalse(20 - half < x < 35 + half and 20 * 0.5625 < y < 32 * 0.5625, (x, y))

    def test_a_name_lies_on_no_small_place_that_is_painted_as_a_thing(self):
        self.naksha["areas"]["Collector"], self.naksha["at"]["Collector"] = _box(69, 26, 23, 8), [90, 27]      # just over the Ammeter, where its name stood; its seat is far to the side
        self.slip["jagah"]["taar"].pop("roop")
        there = gk.manch(gk.duniya(self.slip), self.naksha)
        x, y = there["hisse"]["f3"]["naam_at"]
        half = (0.95 * len("Ammeter") + 1.6) / 2
        self.assertFalse(69 - half < x < 92 + half and 26 * 0.5625 < y < 34 * 0.5625, (x, y))

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_light_goes_over_no_other_seat_and_a_carrier_waits_before_no_part(self):
        film = gf.banao(self.slip, LINES)
        self.game["kahani"] = gk_.dikhao(film["kahani"], film)
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "a.js"
            f.write_text("const window = globalThis; class Image { set src(v) { this.complete = true; } }; globalThis.Image = Image;\n" + (ROOT / "bie/brain/khel/ghatna_kahani.js").read_text(encoding="utf-8") + "\nconst g = " + json.dumps(self.game) + """;
                const place = k => k.slice(k.indexOf('@') + 1), thing = k => k.slice(0, k.indexOf('@')), J = g.manch.jagah, spot = (k, i) => { const s = J[place(k)] && J[place(k)].spots[thing(k)]; return s && s.length ? s[i % s.length] : null; };
                const K = window.KAHANI(g, g.manch, {spot, place, thing, mix: (a, b, u) => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u], ease: u => u, patti: () => 0, U: 56.25, JN: {}});
                const r = K.jaanch.raah('f2'); console.log(JSON.stringify({se: K.jaanch.sira('f1'), ko: K.jaanch.seat('f1'), ruka: r.at(r.rest), ant: r.at(1)}));""", encoding="utf-8")
            got = subprocess.run(["node", str(f)], capture_output=True, text=True)
        self.assertEqual(got.returncode, 0, got.stderr[-600:])
        said = json.loads(got.stdout)
        jaal = self.game["manch"]["jagah"]["jaal"]["spots"]["e⁻"][0]
        (x0, y0), (x1, y1) = said["se"], said["ko"]
        way = [(x0 + (x1 - x0) * u / 40, y0 + (y1 - y0) * u / 40) for u in range(41)]
        self.assertGreater(min(((x - jaal[0]) ** 2 + (y - jaal[1]) ** 2) ** 0.5 for x, y in way), 4)
        self.assertEqual([round(v, 1) for v in said["ant"]], [round(v, 1) for v in self.game["manch"]["ghaat"]["f2"][1]])
        self.assertFalse(any(gk.dd._andar(h["poly"], *said["ruka"]) for h in self.game["manch"]["hisse"].values()))

    def test_light_goes_out_when_its_line_is_over(self):
        film = gf.banao(PARCHI, LINES)
        rows = gk_.dikhao(film["kahani"], film)["ujala"]["f1"]["kab"]
        self.assertTrue(rows and all(b is not None and b > a for a, b in rows))
        self.assertLess(rows[0][1] - rows[0][0], 9)
        again = gf.banao(PARCHI, [*LINES[:2], line(3, "Roshni padte hi plate ka electron excite ho jaata hai.", ("excite", "Electron", "aana-jaana", "Plate", "Plate ke upar", "electron uchhle")), *LINES[3:]])
        k = again["kahani"]
        begin, end = (k.shuru + v for v in k.when[2])
        self.assertTrue(any(x <= begin + 0.1 and y >= end for x, y in gk_.dikhao(k, again)["ujala"]["f1"]["kab"]))      # and while a line says that it falls, it falls
        film = gf.banao(PARCHI, NothingBeforeItsLine.LINES)
        first = gk_.dikhao(film["kahani"], film)["ujala"]["f1"]["kab"][0]
        self.assertGreaterEqual(first[1], film["kahani"].shuru + film["kahani"].when[1][1])      # told of in two lines one after the other: once, and not twice with a gap

    def test_only_what_is_spoken_of_is_outlined(self):
        lines = [line(1, "Ab lautne ke raaste ke doosre sire par chalo.", ("raaste", "Lautne ka raasta", "chamakna", "Photocell", "Collector", "camera us sire par jaaye")), *LINES[1:]]
        row = next(r for r in gf.banao(PARCHI, lines)["nazar"] if r["kya"] == "dekho")
        self.assertEqual(set(row["ghera"]), {"f2", "f3"})
        self.assertIn("f1", row["dekho"])                                         # it helps to look, and is not lit

    def test_a_way_does_not_hurry_while_its_line_has_time(self):
        k = gf.banao(PARCHI, LINES)["kahani"]
        way = [("lo", "f1"), ("de", "f1")]
        whole = gk_.LO["ujala"] + gk_.RAKHE["ujala"] + gk_.UDA["ujala"]
        hurried, calm = k.tay(way, k.khali + 1.5), k.tay(way, k.khali + 1.5, 0.0, k.khali + 9)
        self.assertLess(hurried[-1][3] - hurried[0][2], 0.7 * whole)
        self.assertGreater(calm[-1][3] - calm[0][2], 0.85 * whole)
        self.assertLessEqual(k.tay(way, k.khali + 1.5, 0.0, k.khali + 2.2)[-1][3], k.khali + 2.3)      # and never past its line's end


class WhatTheSlipMustSay(unittest.TestCase):
    def says(self, change, words):
        p = deepcopy(PARCHI)
        change(p)
        self.assertRegex("; ".join(dp.dekho(p)), words)

    def test_it_is_told_in_its_own_words(self):
        empty = deepcopy(PARCHI)
        empty["jagah"]["patti"]["hai"] = {"e⁻": 0}
        self.assertRegex("; ".join(dp.pehle_se(empty)), "before any light falls patti already has the e⁻")
        self.assertEqual((dp.pehle_se(PARCHI), dp.dekho(empty)), ([], []))         # asked of what is written from now on; what was written before is played as it is
        painted = deepcopy(PARCHI)
        painted["jagah"]["dhoop"]["kahan"] = "Dhoop"
        self.assertRegex("; ".join(dp.pehle_se(painted)), "code draws the light")
        self.says(lambda p: p["jagah"]["hawa"].update(nm=400), "jagah hawa: nm")
        self.says(lambda p: p["hisse"][1].update(kahan="Harkara"), "hissa Harkara: chalta")
        self.says(lambda p: p["hisse"][1]["chalta"].update(roop="ghoda"), "hissa Harkara: chalta")
        self.says(lambda p: p["samooh"]["raasta"].update(hisse=["Harkara", "Koi"]), "samooh raasta")
        self.says(lambda p: p["star"]["kahan"].pop("patti*"), 'give its height then too, as "patti\\*"')
        self.says(lambda p: p["star"]["kahan"].update(jaal=2), "brings e⁻ from jaal \\(2\\) up to taar \\(4\\)|up to")
        self.says(lambda p: p["star"].update(rang="lal"), "star: code does not know 'rang'")

    def test_a_price_may_rise(self):
        p = deepcopy(PARCHI)
        p["star"].pop("girta")
        p["star"]["kahan"]["taar"] = 50
        self.assertEqual(dp.dekho(p), [])

    def test_the_picture_leaves_room_for_those_that_go_and_has_no_light(self):
        said = dp.hukm(PARCHI)
        self.assertIn("Harkara, drawn by code, goes through Hawa", said)
        self.assertIn("DO NOT paint: photon, e⁻, Harkara, any beam or glow", said)
        self.assertNotIn("roshni", said)


class LightHasItsColour(unittest.TestCase):
    def test_from_its_wavelength(self):
        r, g, b = gk_.rang_nm(680)
        self.assertGreater(r, 180)
        self.assertEqual((g, b), (0, 0))                                          # 680 nm is red (film V1 had it yellow)
        r, g, b = gk_.rang_nm(700)
        self.assertEqual((g, b), (0, 0))
        r, g, b = gk_.rang_nm(580)
        self.assertGreater(min(r, g), 200)
        self.assertGreater(gk_.rang_nm(450)[2], 200)
        self.assertEqual(len(set(gk_.rang_nm(1200))), 2)                          # what no eye sees has no colour


@unittest.skipUnless(shutil.which("node"), "needs node")
class ThePage(unittest.TestCase):
    def test_the_films_own_code_reads(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "a.js"
            f.write_text("const window={};\n" + gf.code(["sukshm"]), encoding="utf-8")
            got = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
            self.assertEqual(got.returncode, 0, got.stderr[-600:])

    def test_the_names_on_the_scale_lie_on_nothing_that_is_drawn(self):
        """Film V1 (Navin, 30 December 2026: "label occlusion ... verify karo"): a name on the scale stands free of the bars, of what stands on them and of the arrows, and the two heights that light joins bear their names always."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        film = gf.banao(PARCHI, LINES)
        ask = next(a for a in film["asks"] if a["kya"] == "star")
        plain = BytesIO()
        Image.new("RGB", (160, 90), (120, 140, 130)).save(plain, "PNG")
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            gf.page(PARCHI, film, NAKSHA, "data:image/png;base64," + base64.b64encode(plain.getvalue()).decode(), Path(tmp) / "f.html")
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                              # no browser on this machine
                self.skipTest(str(exc)[:80])
            for size in ({"width": 1280, "height": 720}, {"width": 900, "height": 506}):
                tab = browser.new_page(viewport=size)
                tab.goto((Path(tmp) / "f.html").as_uri())
                tab.evaluate("x => { FILM.jao(x); }", ask["kab"] + 2)
                got = tab.evaluate("FILM.starNaam()")
                self.assertEqual({n[0] for n in got["naam"]}, {"Plate", "Collector", "Lautne ka raasta"})
                for name, x1, y1, x2, y2, _ in got["naam"]:
                    hits = [b for b in got["bhara"] if min(x2, b[2]) - max(x1, b[0]) > 3 and min(y2, b[3]) - max(y1, b[1]) > 3]
                    self.assertEqual(hits, [], f"{name} at {size}")
                tab.close()
            browser.close()

    def test_both_names_of_an_end_are_read_on_a_narrow_panel(self):
        """Notes of 11.6 c, 1 January 2027: "redox potential kam negative = zyada positive" ran out of the panel of the notes' page, and what was cut was the very word the lesson had been mended for."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        slip = json.loads(json.dumps(PARCHI))
        slip["star"].update(naam="taar potential scale", upar_bhi="taar potential zyada negative", neeche_bhi="taar potential kam negative")
        ask = ("taar potential scale", "dikhna", None, None, "scale par nishaan")
        film = gf.banao(slip, [*LINES[:4], line(5, "Yahan upar hona, yaani zyada negative.", ("Yahan", *ask)), line(6, "Par doosri kitaab mein ulta hai: zyada positive.", ("Par", *ask))])
        end = film["star"]["sire"][-1]
        plain = BytesIO()
        Image.new("RGB", (160, 90), (120, 140, 130)).save(plain, "PNG")
        lines_of = {}
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            gf.page(slip, film, NAKSHA, "data:image/png;base64," + base64.b64encode(plain.getvalue()).decode(), Path(tmp) / "f.html")
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                              # no browser on this machine
                self.skipTest(str(exc)[:80])
            for wide, high in ((1280, 720), (880, 760), (390, 330)):
                tab = browser.new_page(viewport={"width": wide, "height": high})
                tab.goto((Path(tmp) / "f.html").as_uri())
                tab.evaluate("x => { FILM.jao(x); }", end[1] - 0.3)
                got = [q for q in tab.evaluate("FILM.starNaam().sire") if q[0] == "neeche_bhi"]
                self.assertEqual(" ".join(q[1] for q in got), "taar potential kam negative = zyada positive")
                self.assertTrue(all(q[2] < q[3] for q in got), (wide, got))
                lines_of[wide] = len(got)
                tab.close()
            browser.close()
        self.assertEqual((lines_of[1280], lines_of[390]), (1, 2))

    def test_more_energy_up_here_is_seen_as_more(self):
        """11.6 V2, line 11, "so here the electron has more energy": it was a yellow mark on the axis and two words. How much stands under each height is a column now, tall for the one, lower and pale for the one it was held against."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        film = gf.banao(PARCHI, [line(1, "Ab energy scale par dekho: plate yahan hai, aur collector usse bhi upar.", ("plate", "Plate", "dikhna", None, None, "scale par plate ka nishaan"), ("collector", "Collector", "dikhna", None, None, "scale par collector ka nishaan")),
                                 line(2, "Collector is scale par upar hai, isliye yahan electron ke paas zyada energy hoti hai.", ("collector", "Collector", "dikhna", None, None, "scale par collector ka nishaan upar")), line(3, "Yeh plate hai.", ("plate", "Plate", "chamakna"))])
        (t, till, end, way), = film["star"]["sire"]
        plain = BytesIO()
        Image.new("RGB", (160, 90), (120, 140, 130)).save(plain, "PNG")
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            gf.page(PARCHI, film, NAKSHA, "data:image/png;base64," + base64.b64encode(plain.getvalue()).decode(), Path(tmp) / "f.html")
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                              # no browser on this machine
                self.skipTest(str(exc)[:80])
            tab = browser.new_page(viewport={"width": 1280, "height": 720})
            tab.goto((Path(tmp) / "f.html").as_uri())
            look = """x => { FILM.jao(x); const c = document.getElementById('duniya'), k = c.width / innerWidth, g = c.getContext('2d'), rows = PACK.film.star.rows.filter(r => !r[0].endsWith('*')), b = FILM.starNaam().bhara.filter(q => q[4] === 3 && q[3] - q[1] === 8), foot = Math.max(...b.map(q => q[3]));
                return Object.fromEntries(rows.map(r => { const q = b[PACK.film.star.rows.indexOf(r)], p = g.getImageData((q[0] + q[2]) / 2 * k + 6, (Math.max(q[3], foot - 24) + 10) * k, 1, 1).data; return [r[0], [p[0], p[1], p[2]]]; })); }"""
            before, now = tab.evaluate(look, way - 0.2), tab.evaluate(look, min(till - 0.5, way + 2.4))
            self.assertIn(["jaal", "energy"], tab.evaluate("FILM.starNaam().stambh"))      # and the column says what it is a column of (film 11.6 c V3, line 13: "what do the two orange bars measure?")
            browser.close()
        orange = lambda p: p[0] - p[2]                                            # cream has little of it
        self.assertLess(orange(before["jaal"]), 40)
        self.assertGreater(orange(now["jaal"]), 90)
        self.assertGreater(orange(now["jaal"]), orange(now["patti"]))


if __name__ == "__main__":
    unittest.main()
