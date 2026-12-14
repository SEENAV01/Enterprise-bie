"""Khel jod: how each question is played, round by round, chosen by code (Navin, 13 December 2026: "even with limited
effects and mechanism we can design games in different possible combinations")."""
from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import khel, khel_jod  # noqa: E402

DEMO = ROOT / "tests" / "fixtures" / "khel" / "demo-11.6"


def demo():
    return json.loads((DEMO / "khel.json").read_text(encoding="utf-8"))


class Choose(unittest.TestCase):
    def test_the_same_game_gets_the_same_choices(self):
        self.assertEqual(khel_jod.choose(demo()), khel_jod.choose(demo()))

    def test_a_question_is_played_another_way_in_the_next_round(self):
        for key, ways in khel_jod.choose(demo()).items():
            seq = [ways[k] for k in sorted(ways)]
            for a, b in zip(seq, seq[1:]):
                self.assertNotEqual(a, b, f"{key}: {seq}")

    def test_every_mechanism_comes_before_one_repeats(self):
        f = demo()
        got = khel_jod.apply(copy.deepcopy(f))["jod"]["count"]
        for style in ("sling", "launcher", "conveyor", "catch", "switch"):
            self.assertGreaterEqual(got.get(style, 0), 1, got)

    def test_light_and_the_electrons_are_never_shot(self):
        f = demo()
        chosen = khel_jod.choose(f)
        for b in f["beats"]:
            if b.get("ask") == "drag" and any(it in ("sun", "ilu") for it, _ in b.get("right") or []):
                self.assertNotIn(b["key"], chosen)

    def test_a_question_the_maker_gave_a_mechanism_keeps_it(self):
        f = demo()
        next(b for b in f["beats"] if b.get("key") == "refill")["as"] = "launcher"
        self.assertEqual(set(khel_jod.choose(f)["refill"].values()), {"launcher"})

    def test_counts_are_weighed_on_the_balance(self):
        f = demo()
        basket = next(b for b in f["beats"] if b.get("key") == "basket")
        basket["need_n"] = {"nadp": 1, "h": 2}
        self.assertEqual(khel_jod.pool(basket, f), ("balance",))
        # job kh4: a counted basket was left plain, and the review had to write "as" itself
        self.assertEqual(set(khel_jod.choose(f)["basket"].values()), {"balance"})

    def test_a_gate_without_a_start_stays_a_gate(self):
        f = demo()
        gate = next(b for b in f["beats"] if b.get("key") == "path")
        del gate["from"]
        self.assertEqual(khel_jod.pool(gate, f), ("gate",))

    def test_another_game_opens_another_way(self):
        firsts = set()
        for gid in ("11.6", "11.7.2", "12.3", "8.4", "5.2", "19.1"):
            f = demo()
            f["section"] = gid
            ways = khel_jod.choose(f)
            firsts.add(tuple(ways[k].get("1") for k in sorted(ways)))
        self.assertGreater(len(firsts), 1)

    def test_why_questions_are_also_argued_or_judged_true_or_false(self):
        # Navin, 14 December 2026: the table of six kinds of work, done in full
        f = khel_jod.apply(demo())
        ways = {w for b in f["beats"] if b.get("why") for w in (b.get("as_by_round") or {}).values()}
        self.assertTrue(ways & {"debate", "sachjhooth"}, ways)

    def test_a_question_whose_options_are_things_can_be_a_delivery(self):
        f = demo()
        b = next(b for b in f["beats"] if b.get("ask") == "choose")
        b["focus"] = "ps2"
        b["options"] = [{"id": "a", "t": "H₂O", "ok": True}, {"id": "b", "t": "CO₂", "x": "x_where"},
                        {"id": "c", "t": "O₂", "x": "x_where"}]
        f["things"]["water"]["label"] = "H₂O"
        d = khel_jod.as_delivery(b, f)
        self.assertIsNotNone(d)
        self.assertEqual(d["right"], [["water", "ps2"]])
        self.assertIn("sling", khel_jod.pool(b, f))

    def test_every_round_has_three_mechanisms(self):
        f = khel_jod.apply(demo())
        for r in f["rounds"]:
            n = str(r["n"])
            got = [b["key"] for b in f["beats"] if (b.get("as_by_round") or {}).get(n) not in (None, *khel_jod.PLAIN)]
            self.assertGreaterEqual(len(got), 3, (n, got))

    def test_twists_and_the_challenge_change_from_heading_to_heading(self):
        seen = set()
        for sec in ("11.5", "11.6", "11.7", "11.8"):
            f = demo()
            f["section"] = sec
            f = khel_jod.apply(f)
            self.assertEqual(set(f["jod"]["twists"]), {"2", "3"})
            seen.add((tuple(sorted(f["jod"]["twists"].items())), f["challenge_style"], f["jod"]["domino"]))
            self.assertEqual(khel.problems(f), [])
        self.assertGreaterEqual(len(seen), 3)
        a, b = khel_jod.apply(dict(demo(), section="11.6")), khel_jod.apply(dict(demo(), section="11.7"))
        self.assertNotEqual((a["jod"]["twists"], a["challenge_style"]), (b["jod"]["twists"], b["challenge_style"]))

    def test_the_chosen_game_passes_the_checks(self):
        f = khel_jod.apply(demo())
        self.assertTrue(any(b.get("as_by_round") for b in f["beats"]))
        self.assertEqual(khel.problems(f), [])


class PlayedInABrowser(unittest.TestCase):
    """Round 1 of the demo with its mechanisms, played by BIE's play-tester in a real browser."""

    def test_round_one_plays_with_its_mechanisms(self):
        try:
            import playwright  # noqa: F401
        except ImportError:
            self.skipTest("playwright is not installed")
        sys.path.insert(0, str(ROOT / "tools"))
        import khel_play
        f = khel_jod.apply(demo())
        round1 = {b["key"]: b["as_by_round"]["1"] for b in f["beats"] if b.get("as_by_round", {}).get("1")}
        self.assertTrue({"catch", "switch"} & set(round1.values()), round1)
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            page = t / "game.html"
            khel.build(f, page, assets=DEMO)
            rep = khel_play.play(page, f, t / "play", rounds=[1], round_seconds=300)
            self.assertTrue(rep["ok"], {k: rep[k] for k in ("stuck", "missing", "errors")})


if __name__ == "__main__":
    unittest.main()
