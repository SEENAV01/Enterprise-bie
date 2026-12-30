"""The atoms counted in the things of a chain's world (bie/brain/anu_ginti.py), and the lines of a cycle that a film shows on it. The yeast and the garden are our own."""
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tests")):
    if p not in sys.path:
        sys.path.insert(0, p)

from bie.brain import anu_ginti as ag  # noqa: E402
from bie.brain import dhaara_parchi as dp  # noqa: E402
from bie.brain import ghatna_film as gf  # noqa: E402
from bie.brain import hisaab  # noqa: E402
from bie.brain.saancha import ghatna  # noqa: E402
from test_ghatna_jama import BAGH  # noqa: E402

KHAMEER = {"schema": dp.SCHEMA, "point": "khameer", "naam": "Glucose se ethanol", "cheez": {"Glucose": {}, "Pyruvate": {}, "Ethanol": {}, "CO₂": {}, "ATP": {}, "ADP": {}},
           "jagah": {"ras": {"naam": "Ras", "kahan": "a", "hai": {"Glucose": 3}}, "beech": {"naam": "Beech ki jagah", "kahan": "b", "seat": {"Pyruvate": 6}, "hai": {"Pyruvate": 0}}, "ghol": {"naam": "Ghol", "kahan": "c", "hai": {"Ethanol": 0, "ATP": 0, "ADP": 6}}, "hawa": {"naam": "Hawa", "ling": "f", "kahan": "d", "hai": {"CO₂": 0}}},
           "hisse": [{"naam": "Todne wala", "kahan": "e", "leta": {"Glucose@ras": 1, "ADP@ghol": 1}, "deta": {"Pyruvate@beech": 2, "ATP@ghol": 1}, "srot": "ours", "kam_zyada": "Pi nahi dikhaya"}, {"naam": "Dabbe wala", "kahan": "f", "leta": {"Pyruvate@beech": 1}, "deta": {"Ethanol@ghol": 1, "CO₂@hawa": 1}, "srot": "ours"}],
           "sach": [{"kya": "Ethanol@ghol", "hota": "badhta", "srot": "ours"}]}
line = lambda n, bol, *pal: {"point": "khameer", "n": n, "bol": bol, "pal": [dict(zip(("shabd", "cheez", "kriya", "tak", "dikhe"), q)) for q in pal]}


class AtomsAreCounted(unittest.TestCase):
    def test_what_a_name_means_and_how_many_are_in_one(self):
        self.assertEqual([ag.tatva(n) for n in ("Carbon moti", "carbon ke atom", "Carbon dioxide", "Moti", None)], ["C", "C", None, None, None])
        self.assertEqual([ag.ek_mein(KHAMEER, t, "C") for t in ("Glucose", "Pyruvate", "Ethanol", "CO₂")], [6, 3, 2, 1])
        self.assertEqual(ag.ek_mein(BAGH, "beej", "C"), 0)
        self.assertEqual([ag.kitna(s) for s in ("15 moti", "3 = 3", "kul pandrah", "sab")], [15, 3, 15, None])
        self.assertNotIn("ATP", ag.har_ek(KHAMEER, "C", set()))        # a carrier's own carbons are not meant
        self.assertEqual(ag.har_ek(KHAMEER, "C", {"Pyruvate"}), {"Pyruvate": 3})

    def test_a_name_that_begins_with_a_number_is_weighed(self):
        """"3-PGA" was read as three of "-PGA", and a turn with it was weighed by nobody."""
        self.assertEqual((hisaab.species("3-PGA").coefficient, hisaab.species("6 3-PGA").coefficient, hisaab.species("3-PGA").counts["C"]), (1, 6, 3))
        self.assertEqual(hisaab.balance("3 RuBP + 3 CO₂ → 6 3-PGA"), [])
        self.assertTrue(hisaab.balance("3 RuBP + 3 CO₂ → 5 3-PGA"))

    def test_why_so_many_of_one_make_so_many_of_another(self):
        p = {"cheez": {"G3P": {}, "RuBP": {}, "beej": {}}}
        self.assertEqual(ag.barabar(p, "G3P", 5, "RuBP", 3), "5 G3P mein 5 × 3 = 15 carbon hain, aur 3 RuBP mein bhi 3 × 5 = 15.")
        self.assertEqual(ag.barabar(p, "G3P", 4, "RuBP", 3), "")
        self.assertEqual(ag.barabar(p, "beej", 5, "RuBP", 3), "")

    def test_two_kinds_are_added_only_where_they_are_together(self):
        run = ghatna.chalao(ghatna.se_parchi(KHAMEER), T=40, band="f2", band_se=6.0)
        stops = gf.padaav(run)
        got = ag.pal({"Pyruvate": 3}, run, stops, 6, next(t for t in (x / 10 for x in range(200)) if run.ginti("Pyruvate@beech", t) == 2 and t > 6))
        self.assertEqual((got["gine"], got["kahan"], len(got["nag"])), ([[2, 3]], "@beech", 2))
        self.assertFalse([w for w in ag._rakhe({"Pyruvate": 3, "CO₂": 1}, run, stops) if w == "*"])
        done = next(e for e in run.kaam if e["k"] == "kaam" and e["f"] == "f2" and e["t1"])
        held = [r for r in ag._rakhe({"Pyruvate": 3}, run, stops)["f2"] if r[3] == done["liya"][0][0]]
        self.assertLessEqual(held[0][1], done["t1"])                   # what has become something else is held no more


class ACycleOnTheFilm(unittest.TestCase):
    def test_the_number_the_voice_says_is_the_number_that_is_there(self):
        lines = [line(1, "Ek glucose lo.", ("glucose", "Glucose", "dikhna", None, "ek glucose")),
                 line(2, "Usse do pyruvate bane, har ek mein teen carbon: ab bhi kul chhe carbon.", ("do pyruvate", "Glucose", "roop badalna", "2 pyruvate", "glucose pyruvate bane"), ("kul chhe", "Carbon moti", "ginna", "6 moti", "3 + 3"))]
        film = gf.banao(KHAMEER, lines)
        self.assertEqual(gf.ginti(film), {"lines": 2, "poori": 2, "aadhi": 0, "nahi": 0})
        row = next(r for r in film["nazar"] if r.get("tatva"))
        self.assertEqual((row["tatva"], sum(n * e for n, e in row["gine"]), row["tatva_ka"]), ("C", 6, "carbon"))
        self.assertEqual(gf.jaanch(film, ghatna.se_parchi(KHAMEER)), [])
        wrong = [lines[0], line(2, "Usse do pyruvate bane: kul saat carbon.", ("kul saat", "Carbon moti", "ginna", "7 moti", ""))]
        self.assertEqual([b["shabd"] for b in gf.banao(KHAMEER, wrong)["baaki"]], ["kul saat"])      # a number that is never there is not shown

    def test_a_round_can_be_played_as_one(self):
        model = ghatna.se_parchi(BAGH)
        one = ghatna.ek_round(model)
        self.assertEqual([(h["leta"], h["deta"]) for h in one["hisse"]][1], ({"paudha@kyari": 6}, {"phal@chatai": 6}))
        run = ghatna.chalao(one, T=60)
        self.assertEqual(max(n for _, n in run.levels["paudha@kyari"]), 6)      # the six of one round stand there together
        self.assertEqual(ghatna.sach(run), [])
        self.assertEqual(model["hisse"][1]["leta"], {"paudha@kyari": 1})
        self.assertIsNone(ghatna.ek_round(ghatna.se_parchi(KHAMEER)))
        tight = deepcopy(BAGH)
        tight["jagah"]["kyari"]["seat"] = {"paudha": 4}
        self.assertIsNone(ghatna.ek_round(ghatna.se_parchi(tight)))

    def test_the_round_stops_when_its_maker_is_shut_and_goes_on_when_it_is_open(self):
        bagh = lambda n, bol, *pal: {**line(n, bol, *pal), "point": "bagh"}
        lines = [bagh(1, "Yeh chakkar hai.", ("chakkar", "Chakkar ka teer", "bas dikhana", None, "teer ghoome")),
                 bagh(2, "Ab socho, beej dobara na bane, to kya hoga? Agli fasal ke liye kuchh nahi bachega.", ("beej dobara na bane", "Beej", "mitna", None, "tokri khaali")),
                 bagh(3, "Tab dhoop aur gamle bhare pade rahenge, phir bhi thodi der mein poora chakkar ruk jaayega.", ("ruk jaayega", "Chakkar ka teer", "bas dikhana", None, "teer ruk jaaye")),
                 bagh(4, "Beej banta rahe to chakkar chalta rehta hai.", ("chakkar chalta", "Chakkar", "aana-jaana", None, "teer lagaataar ghoome"))]
        slip = deepcopy(BAGH)
        slip["jagah"]["tokri"]["hai"] = {"beej": 3}                    # with no seed over
        film = gf.banao(slip, lines)
        self.assertEqual([a["kya"] for a in film["asks"]], ["dekho", "band", "haal", "kholo"])
        self.assertEqual({a.get("hissa") for a in film["asks"] if a["kya"] in ("band", "kholo")}, {"f4"})
        self.assertEqual(film["baaki"], [])


if __name__ == "__main__":
    unittest.main()
