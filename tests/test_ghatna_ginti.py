"""How many does it take? (bie/brain/ghatna_ginti.py). The chain is our own: a mill whose stone turns only when somebody pushes it, and a sieve that needs
a shake: two pushes and two shakes for a loaf."""
import re
import unittest
from copy import deepcopy
from pathlib import Path

from bie.brain import dhaara_parchi as dp
from bie.brain import ghatna_ginti as gg
from bie.brain import ghatna_khel as gk
from bie.brain.saancha import ghatna

ROTI = {"schema": dp.SCHEMA, "point": "roti", "naam": "Roti kaise banti hai", "drishya": "a small mill from the side",
        "cheez": {"gehu": {"nishan": "g", "rang": "gold"}, "aata": {"nishan": "a", "rang": "white"}, "roti": {"nishan": "r", "rang": "orange", "ling": "f", "bahut": "rotiyan"},
                  "dhakka": {"nishan": "", "rang": "red", "tikta": False, "bahut": "dhakke"}},
        "jagah": {"godaam": {"naam": "Godaam", "kahan": "Godaam", "hai": {"gehu": 9}}, "hattha": {"naam": "Chakki ka hattha", "kahan": "Hattha", "hai": {"dhakka": 1}, "chhota": True},
                  "tokri": {"naam": "Tokri", "kahan": "Tokri", "ling": "f", "seat": {"aata": 3}}, "jhatka": {"naam": "Chhalni ka hattha", "kahan": "Chhalni ka hattha", "hai": {"dhakka": 1}, "chhota": True},
                  "parat": {"naam": "Parat", "kahan": "Parat", "ling": "f", "seat": {"aata": 2}}, "ghar": {"naam": "Ghar", "kahan": "Ghar", "hai": {"roti": 0}}},
        "hisse": [{"naam": "Chakki", "ling": "f", "kahan": "Chakki", "leta": {"gehu@godaam": 1, "dhakka@hattha": 1}, "deta": {"aata@tokri": 1}, "srot": "ours"},
                  {"naam": "Chhalni", "ling": "f", "kahan": "Chhalni", "leta": {"aata@tokri": 1, "dhakka@jhatka": 1}, "deta": {"aata@parat": 1}, "srot": "ours"},
                  {"naam": "Tava", "kahan": "Tava", "leta": {"aata@parat": 2}, "deta": {"roti@ghar": 1}, "srot": "ours"}],
        "sach": [{"kya": "roti@ghar", "hota": "badhta", "srot": "ours"}],
        "ginti": {"do": ["dhakka@hattha", "dhakka@jhatka"], "bane": "roti@ghar", "kitne": 1, "jawab": 4, "srot": "ours"}}


def bina(**change):
    out = deepcopy(ROTI)
    out["ginti"].update(change)
    return out


class TheCount(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = ghatna.se_parchi(ROTI)
        cls.taar = gg.taar(ROTI, cls.model)
        cls.game = gk.banao(ROTI, kitne=1)
        cls.step = next(k for k in cls.game["kadam"] if k["kism"] == "ginti")

    def test_the_world_itself_says_how_many(self):
        self.assertEqual((self.taar["kam"], sorted(self.taar["raah"])), (4, [0, 0, 1, 1]))
        self.assertEqual((self.step["sahi"], self.game["kadam"][1]["kism"]), (4, "ginti"))         # right after the child has set the world going part by part
        self.assertEqual(self.step["ant"], ["1 roti ke liye Tava ko 2 aata chahiye.", "Har aata ke liye 2 dhakke: 1 Chakki ka hattha + 1 Chhalni ka hattha.", "Isliye 2 × 2 = 4 dhakke."])

    def test_every_order_is_a_way_through_real_runs(self):
        """Whatever he touches, in whatever order, he comes to a moment that a run of the world has made, and the fewest is never beaten."""
        node = self.step["node"]
        def walk(at, sent, made):
            here = node[at]
            run = self.game["runs"][here["run"]]
            self.assertLessEqual(here["tak"], run["T"] + 0.31)
            self.assertGreaterEqual(here["bana"], made)
            if here["bana"] >= 1:
                self.assertGreaterEqual(sent, 4)
                return 1
            if sent > 5:
                return 0
            return sum(walk(a["node"], sent + 1, here["bana"]) for a in here["aage"].values() if "node" in a)
        self.assertGreater(walk(0, 0, 0), 3)

    def test_what_falls_where_nothing_can_use_it_is_gone_and_said_so(self):
        first = self.step["node"][0]["aage"][1]
        self.assertEqual(first, {"khaali": "Chhalni par koi asar nahi. Tokri khaali hai."})

    def test_a_count_that_the_source_does_not_give_is_refused(self):
        with self.assertRaisesRegex(gk.KhelError, "in this slip's world it takes 4 .* the source says 3"):
            gk.banao(bina(jawab=3), kitne=1)
        self.assertEqual(gg.taar(bina(kitne=2), self.model)["kam"], 8)

    def test_what_cannot_be_asked_is_said_to_the_writer(self):
        for change, words in (({"do": ["aata@tokri"]}, "is made by a part"), ({"do": ["gehu@ghar"]}, "nobody takes"), ({"bane": "gehu@godaam"}, "nobody makes"), ({"jawab": 0}, "from 1 to 12"),
                              ({"srot": ""}, "where does the source say"), ({"do": []}, "\"do\"")):
            self.assertRegex(" ".join(gg.dekho(bina(**change))), words)
        with self.assertRaisesRegex(gg.GintiError, "made before he has sent|goes on by itself"):
            gg.taar(bina(do=["gehu@godaam"], bane="aata@tokri"), ghatna.se_parchi({**ROTI, "hisse": [dict(ROTI["hisse"][0], leta={"dhakka@hattha": 1}), *ROTI["hisse"][1:]]}))
        self.assertEqual(gg.dekho({"hisse": []}), [])

    def test_the_other_asks_stand_beside_it(self):
        self.assertEqual([k["kism"] for k in self.game["kadam"]].count("ginti"), 1)
        self.assertIn("kaise", [k["kism"] for k in self.game["kadam"]])
        self.assertEqual(gk.andhe(self.game["kadam"]), [])

    def test_no_subject_is_known_to_the_code(self):
        code = re.sub(r'""".*?"""|#[^\n]*', "", Path(gg.__file__).read_text(encoding="utf-8"), flags=re.S)
        self.assertEqual(re.findall(r"(?i)\b(photon|electron|nadph|roshni|light|thylakoid)\b", code), [])


class TheHand(unittest.TestCase):
    def test_many_touches_one_after_another(self):
        model = gg._model(ghatna.se_parchi(ROTI), ["dhakka@hattha", "dhakka@jhatka"])
        run = ghatna.chalao(model, haath=[{"t": 1.0, "kya": "do", "key": "dhakka@hattha"}, {"t": 5.0, "kya": "do", "key": "dhakka@jhatka"}], band_se=0.0)
        self.assertEqual([round(e["t0"], 2) for e in run.kaam if e["k"] == "haath"], [1.0, 5.0])
        self.assertEqual([e["f"] for e in run.kaam if e["k"] == "kaam"], ["f1", "f2"])
        self.assertEqual((run.ant["aata@parat"], run.ant["aata@tokri"]), ((0,), ()))


if __name__ == "__main__":
    unittest.main()
