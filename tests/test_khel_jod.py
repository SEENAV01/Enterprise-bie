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
        f = demo()
        pools = {b["key"]: khel_jod.pool(b, f) for b in f["beats"] if b.get("key")}
        for key, ways in khel_jod.choose(f).items():
            if len(pools.get(key) or ()) < 2:             # one way only (a basket is caught, a gate with a start switched)
                continue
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
            self.assertEqual(f["jod"]["twists"], {"3": "ghadi"})    # the dark retired (Navin, 14 December 2026, 16:03)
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



class MoreMechanisms(unittest.TestCase):
    """Navin, 14 December 2026, on 11.8's game (12 of 31 questions had a mechanism): "mechanism ke questions abhi bhi
    bahut kam hai". A question is played plain only where no mechanism fits."""

    def form(self):
        return {"section": "11.8", "rounds": [{"n": 1}, {"n": 2}],
                "world": {"places": {"pepcase": {"x": 1, "y": 1, "r": 50}, "mc": {"x": 2, "y": 2, "r": 50}}},
                "things": {"pep": {"what": "PEP", "label": "PEP"}, "pyr": {"what": "pyruvate", "label": "Pyruvate"}},
                "beats": [
                    {"ask": "choose", "key": "hco3", "q": "q", "focus": "pepcase", "rounds": [1, 2], "options": [
                        {"t": "HCO₃⁻ (bicarbonate)", "ok": True}, {"t": "O₂", "x": "x1"}, {"t": "OAA", "x": "x2"}]},
                    {"ask": "choose", "key": "fact", "q": "q", "rounds": [1, 2], "options": [
                        {"t": "The mesophyll lacks RuBisCO", "ok": True}, {"t": "It has no chloroplasts", "x": "x3"}]},
                    {"ask": "multi", "key": "four", "q": "q", "rounds": [2], "options": [
                        {"t": "OAA", "ok": True}, {"t": "Malic acid", "ok": True}, {"t": "Aspartic acid", "ok": True},
                        {"t": "PEP", "x": "x4"}, {"t": "Pyruvate", "x": "x5"}]},
                    {"ask": "multi", "key": "plants", "q": "q", "rounds": [1], "options": [
                        {"t": "Maize", "ok": True}, {"t": "Wheat", "x": "x6"}]},
                    {"ask": "multi", "key": "marks", "q": "q", "rounds": [1], "options": [
                        {"t": "They tolerate higher temperatures", "ok": True}, {"t": "They need cool, wet places", "x": "x7"}]},
                ]}

    def test_a_molecule_of_the_kit_becomes_a_thing_to_deliver(self):
        f = self.form()
        b = khel_jod.apply(f)["beats"][0]
        self.assertTrue(set(b["as_by_round"].values()) <= {"sling", "launcher", "conveyor", "debate", "sachjhooth"})
        if set(b["as_by_round"].values()) & {"sling", "launcher", "conveyor"}:
            self.assertEqual(f["things"]["k_hco3"], {"what": "HCO3-", "label": "HCO₃⁻"})
            self.assertEqual(b["right"], [["k_hco3", "pepcase"]])
        self.assertIsNotNone(khel_jod.as_delivery(self.form()["beats"][0], self.form()))

    def test_no_question_stays_plain_where_a_mechanism_fits(self):
        f = khel_jod.apply(self.form())
        for b in f["beats"]:
            self.assertTrue(b.get("as_by_round"), b["key"])
            self.assertTrue(all(w not in khel_jod.PLAIN + ("multi",) for w in b["as_by_round"].values()), b)

    def test_a_tick_question_of_things_is_caught_and_of_statements_judged(self):
        f = self.form()
        by = {b["key"]: b for b in f["beats"]}
        self.assertEqual(khel_jod.pool(by["four"], f), ("catch", "sachjhooth"))
        self.assertEqual(khel_jod.pool(by["plants"], f), ("catch", "sachjhooth"))
        self.assertEqual(khel_jod.pool(by["marks"], f), ("sachjhooth",))
        caught = khel_jod.as_catch(by["four"], f, make=True)
        self.assertEqual(caught["need"], ["k_oaa", "k_malate", "k_aspartate"])
        self.assertEqual(caught["decoys"], {"pep": "x4", "pyr": "x5"})
        self.assertEqual(f["things"]["k_aspartate"], {"what": "aspartate", "label": "Aspartic acid"})
        P = khel.problems(khel_jod.apply(self.form()), voice_text=False)
        self.assertEqual([x for x in P if "catch" in x or "cannot be played" in x or "delivery" in x or "true-false" in x], [])

    def test_the_tester_marks_every_row_of_a_tick_question(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import khel_play
        f = khel_jod.apply(self.form())
        by = {b["key"]: b for b in f["beats"]}
        by["marks"]["as_by_round"] = {"1": "sachjhooth"}
        act, wrong = khel_play.answers(f, 1)["marks"]
        self.assertEqual(act, [("sjm", [None])])                 # the options have no ids here: the true one, by its id
        self.assertEqual(wrong, [[("sjbad", None)]])

    def test_the_challenges_order_is_dominoes_or_a_factory_line(self):
        seen = set()
        for sec in ("11.6", "11.7", "11.8", "12.1"):
            f = demo()
            f["section"] = sec
            for q in f.get("challenge") or []:
                q.pop("as", None)
            khel_jod.apply(f)
            seen |= {q.get("as") for q in f.get("challenge") or [] if q.get("t") == "order"}
        self.assertEqual(seen - {None}, {"domino", "factory"})


if __name__ == "__main__":
    unittest.main()
