"""How much may leave, so that it goes on? (bie/brain/ghatna_barabar.py): the ask of a cycle that gives something away in every round. The garden is our own (tests/test_ghatna_jama.py)."""
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tests")):
    if p not in sys.path:
        sys.path.insert(0, p)

from bie.brain import ghatna_barabar as gb  # noqa: E402
from bie.brain import ghatna_khel as gk  # noqa: E402
from bie.brain.saancha import ghatna  # noqa: E402
from test_ghatna_jama import BAGH  # noqa: E402


class HowMuchMayLeave(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = ghatna.se_parchi(BAGH)
        cls.step, cls.runs = gb.kadam(BAGH, cls.model, gk.Bol(BAGH, cls.model))

    def test_the_number_comes_out_of_the_slip_and_the_run_bears_it_out(self):
        self.assertEqual((self.step["kul"], self.step["sahi"], self.step["vikalp"]), (6, 1, [0, 1, 2, 3, 4, 5, 6]))
        self.assertEqual({x: r["hua"] for x, r in self.step["raah"].items()}, {"0": "jam", "1": "chala", **{str(x): "khatam" for x in range(2, 7)}})
        rounds = [len(self.step["raah"][str(x)]["round"]) for x in range(2, 7)]
        self.assertEqual(rounds, sorted(rounds, reverse=True))         # the more leaves, the sooner it ends
        self.assertGreater(rounds[0], rounds[-1])
        self.assertEqual(self.step["poochho"], "Har round mein 6 phal bante hain. Kitne bahar jaane doge, ki chakkar chalta rahe?")

    def test_the_world_runs_with_just_the_share_he_said(self):
        at = gb._jagah(self.model)
        for x in (1, 2, 3):
            run = gb._chalao(self.model, at, x, T=70)
            back = [e["t0"] for e in run.kaam if e["k"] == "kaam" and e["f"] == "f4"]
            out = sum(e["k"] == "kaam" and e["f"] == "f3" and e["t0"] <= back[-1] for e in run.kaam)
            each = 5 * x / (6 - x)                                     # so many go out for every five that go back (what is left when the cycle has died is anybody's)
            self.assertLessEqual(abs(out - each * len(back)), each + 1, (x, out, len(back)))
            self.assertGreater(out, (x - 1) * len(back) * 0.8)
        self.assertEqual([h.get("baari") for h in self.model["hisse"]], [None, None, 1, 1])               # the world itself is as it was

    def test_it_is_said_why(self):
        said = {x: r["bol"] for x, r in self.step["raah"].items()}
        self.assertRegex(said["1"], "^5 wapas gaye, aur unse phir 3 beej bane: jitne lage the, utne hi. Isliye chakkar chalta raha")
        self.assertRegex(said["3"], r"^3 phal bahar gaye, 3 bache. Par 3 beej banane ko 5 phal chahiye. .* 3 round ke baad chakkar ruk gaya")
        self.assertRegex(said["6"], "^Saare phal bahar gaye")
        self.assertRegex(said["0"], "^Kuchh bahar nahi gaya. .*1 bachta gaya. Dheere-dheere jagah bhar gayi")

    def test_where_the_ledger_knows_the_atoms_they_say_why_just_so_many(self):
        self.assertEqual(self.step["ganit"], "")                       # nobody knows the atoms of a fruit
        calvin = __import__("json").loads(__import__("json").dumps(BAGH, ensure_ascii=False).replace("phal", "G3P").replace('"beej', '"RuBP'))
        model = ghatna.se_parchi(calvin)
        self.assertEqual(gb.kadam(calvin, model, gk.Bol(calvin, model))[0]["ganit"], "5 G3P mein 5 × 3 = 15 carbon hain, aur 3 RuBP mein bhi 3 × 5 = 15.")

    def test_it_is_a_step_of_the_game_with_all_its_worlds(self):
        game = gk.banao(BAGH)
        self.assertEqual([k["kism"] for k in game["kadam"]][:3], ["seedhi", "barabar", "jama"])
        self.assertEqual([k["kism"] for k in gk.banao(BAGH, seedhi=False)["kadam"]][:4], ["dekho", "andar", "barabar", "jama"])
        for r in self.step["raah"].values():
            self.assertIn(r["run"], game["runs"])
            self.assertLessEqual(r["tak"], game["runs"][r["run"]]["T"] + 1e-6)

    def test_where_nothing_leaves_or_the_run_says_otherwise_it_is_not_asked(self):
        from test_dhaara_parchi import PARCHI
        from test_ghatna_sudhaar import RAHAT
        for slip in (PARCHI, RAHAT):
            model = ghatna.se_parchi(slip)
            self.assertIsNone(gb.kadam(slip, model, gk.Bol(slip, model)))
        two = deepcopy(BAGH)                                           # two that carry away: there is no one number
        two["hisse"].append({**deepcopy(two["hisse"][2]), "naam": "Khaane wala"})
        model = ghatna.se_parchi(two)
        self.assertIsNone(gb.kadam(two, model, gk.Bol(two, model)))


if __name__ == "__main__":
    unittest.main()
