"""Where does it gather, and what runs out? (bie/brain/ghatna_jama.py): the ask for a cycle, in which in the end every part stops. The garden is our own."""
import sys
import unittest
from copy import deepcopy
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tests")):
    if p not in sys.path:
        sys.path.insert(0, p)

from bie.brain import dhaara_parchi as dp  # noqa: E402
from bie.brain import ghatna_jama as gj  # noqa: E402
from bie.brain import ghatna_khel as gk  # noqa: E402
from bie.brain.saancha import ghatna  # noqa: E402

# three seeds and three pots give six seedlings; each becomes a fruit; five fruits are kept for the next three seeds, one is sold
BAGH = {"schema": dp.SCHEMA, "point": "bagh", "naam": "Beej ka chakkar", "cheez": {"gamla": {"bahut": "gamle"}, "beej": {}, "paudha": {"bahut": "paudhe"}, "phal": {}},
        "jagah": {"godaam": {"naam": "Godaam", "kahan": "a", "hai": {"gamla": 9}}, "tokri": {"naam": "Beej ki tokri", "ling": "f", "kahan": "b", "hai": {"beej": 6}, "seat": {"beej": 6}}, "kyari": {"naam": "Kyari", "ling": "f", "kahan": "c", "hai": {"paudha": 0}, "seat": {"paudha": 12}},
                  "chatai": {"naam": "Chatai", "ling": "f", "kahan": "d", "hai": {"phal": 0}, "seat": {"phal": 8}, "par": True}, "haat": {"hai": {"phal": 0}}},
        "hisse": [{"naam": "Maali", "kahan": "e", "leta": {"beej@tokri": 3, "gamla@godaam": 3}, "deta": {"paudha@kyari": 6}, "srot": "ours"}, {"naam": "Dhoop", "ling": "f", "kahan": "f", "leta": {"paudha@kyari": 1}, "deta": {"phal@chatai": 1}, "srot": "ours"},
                  {"naam": "Bechne wala", "kahan": "h", "leta": {"phal@chatai": 1}, "deta": {"phal@haat": 1}, "srot": "ours"}, {"naam": "Beej nikalne wala", "kahan": "g", "leta": {"phal@chatai": 5}, "deta": {"beej@tokri": 3}, "srot": "ours"}],
        "sach": [{"kya": "phal@haat", "hota": "badhta", "srot": "ours"}]}


class ACycleIsAskedOf(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = gk.banao(BAGH)
        cls.step = next(k for k in cls.game["kadam"] if k["kism"] == "jama")

    def test_where_everything_stops_the_ask_is_what_gathers_and_what_runs_out(self):
        self.assertFalse([k for k in self.game["kadam"] if k["kism"] == "kaise"])
        self.assertEqual((self.step["band"], self.step["badhega"], self.step["ghatega"]), ("f2", ["@kyari"], ["@chatai", "@tokri"]))
        self.assertEqual(self.step["poochho"][0], "Dhoop band hai. Ab sabse zyada kahan jama hoga?")
        self.assertEqual(self.step["jagahen"], ["@godaam", "@tokri", "@kyari", "@chatai"])
        self.assertIn("paudhe jama hue", self.step["jawab"])

    def test_each_why_goes_on_in_time_and_ends_at_the_place(self):
        run = self.game["runs"]["f2"]
        for side in ("badhega", "ghatega"):
            self.assertEqual(sorted(self.step["kyun"][side]), self.step[side])
            for place, beats in self.step["kyun"][side].items():
                times = [t for b in beats for t in (b["se"], b["tak"])]
                self.assertEqual(times, sorted(times))
                self.assertTrue(run["band_se"] <= times[0] and times[-1] <= run["T"] + 1)
                self.assertIn(place, beats[-1]["dekho"])
                self.assertTrue(all(b["gino"][0][0] == place for b in beats))          # its count stands at it all the while
        said = " ".join(b["bol"] for b in self.step["kyun"]["badhega"]["@kyari"])
        self.assertRegex(said, "Kyari mein paudhe Maali se aate hain, aur aage Dhoop le jaati hai. Lekin Dhoop band hai. .*Isliye yahan 12 paudhe jama ho gaye")
        said = " ".join(b["bol"] for b in self.step["kyun"]["ghatega"]["@tokri"])
        self.assertRegex(said, "Naya beej banane ka kaam Beej nikalne wala ka hai. Use phal chahiye, aur Dhoop band hone se woh ab nahi mil raha")

    def test_who_touches_any_two_places_is_not_right_often(self):
        n = len(self.step["jagahen"])
        self.assertLessEqual(4 * len(self.step["badhega"]) * len(self.step["ghatega"]), n * (n - 1))

    def test_there_is_no_ask_when_it_hangs_on_the_times_or_nothing_gathers(self):
        model = ghatna.se_parchi(BAGH)
        bol, ask = gk.Bol(BAGH, model), lambda f: gj.kadam(BAGH, model, f, ghatna.ruki_duniya(model, f), ghatna.kaun_ruka(model, f), bol)
        self.assertTrue(ask("f2"))
        self.assertIsNone(ask("f3"))                                   # nobody sells: all fills up, and nothing runs out
        real = gj._kahan
        with mock.patch.object(gj, "_kahan", side_effect=[real(model, ghatna.ruki_duniya(model, "f2"), ghatna.chalao(model, T=80)), ({}, [])]):
            self.assertIsNone(ask("f2"))

    def test_a_chain_that_has_its_own_ask_keeps_it(self):
        from test_ghatna_sudhaar import DO_RAASTE, RAHAT
        for slip in (RAHAT, DO_RAASTE):
            kinds = [k["kism"] for k in gk.banao(slip)["kadam"]]
            self.assertIn("kaise", kinds)
            self.assertNotIn("jama", kinds)

    def test_what_goes_about_is_at_no_place(self):
        model = deepcopy(ghatna.se_parchi(BAGH))
        model["hisse"][0]["gaadi"] = {"kitni": 1}
        self.assertIsNone(gj.kadam(BAGH, model, "f2", None, {}, None))


if __name__ == "__main__":
    unittest.main()
