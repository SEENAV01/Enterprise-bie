"""What the brain test of 3 December 2026 taught BIE (Navin, 17:12: "A sabse achha hai"; 17:19: "tum A ki kamiyan dhundh
le use aur bhi perfect bana sakte ho ... isse vm claude aur majboot hoga"). Film A (the VM Claude) and film B (the chat
Claude) of 11.6.3c, matched line by line: faults any maker hits are now BIE's code, not a lesson to remember.

- One thing on a trip to a named place goes once: held, it hopped two or three times and read as that many (film B).
- A part that carries a molecule (``by``) gets a plate under it: else the picture's own copy stays at home (film A, l. 42).
- The watcher names text the subtitle covers (film B lost OXIDATION OF WATER, an ATP label and names there).
- film_check notes a single trip that will repeat, for the maker to decide (a flow may repeat)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import studio_film  # noqa: E402


def sentence(roman, moves=(), acts=()):
    return {"roman": roman, "moves": list(moves), "acts": list(acts)}


class OneTrip(unittest.TestCase):
    def test_a_trip_to_a_named_place_goes_once_and_a_flow_still_flows(self):
        hop = {"what": "e-", "points": [[20, 36], [32, 36]], "count": 1, "ms": 2200, "to": "PQ"}
        flow = dict(hop, what="H+", to="")
        light = dict(hop, what="light", to="PS II")
        sitting = dict(hop, points=[[44, 46], [44.5, 46]])
        carried = dict(hop, by="pq")
        moved = studio_film.held([hop, flow, light, sitting, carried, dict(hop, ms=5000)], 6.5)
        self.assertEqual(moved[0]["ms"], 3900)                # once, slowed to 60 % of the 6.5 s line
        self.assertNotIn("hold", moved[0])
        self.assertTrue(moved[1]["hold"])                     # no place named: a flow keeps flowing, as before
        self.assertTrue(moved[2]["hold"])                     # light keeps falling
        self.assertTrue(moved[3]["hold"])                     # a molecule set in its place (a tiny path)
        self.assertTrue(moved[4]["hold"])                     # carried moves are as before
        self.assertEqual(moved[5], dict(hop, ms=5000))        # long enough already: untouched
        self.assertEqual(hop["ms"], 2200)                     # the form itself is not changed

    def test_the_golden_film_has_no_such_trip_so_it_plays_as_before(self):
        golden = json.loads((ROOT / "bie" / "brain" / "namuna_film" / "11.6.3a" / "film.json").read_text(encoding="utf-8"))
        for shot in golden["shots"]:
            for s in shot["sentences"]:
                # the longest any of its lines takes (film A's estimate plus its widest miss)
                seconds = 0.307 * len(s["roman"].split()) + 1.44 + 1.1
                for move in s.get("moves") or []:
                    if move.get("to"):
                        self.assertEqual(studio_film.held([move], seconds)[0].get("ms"), move.get("ms"), s["roman"])

    def test_film_check_notes_a_single_trip_that_will_repeat_without_counting_it(self):
        import film_brain
        import film_check
        film = {"shots": [{"id": "S1", "visual": {"type": "cutaway"}, "sentences": [
            sentence("Ab electron ka raasta ungli se pakdo: PS II se electron pehle PQ par jaata hai.",
                     [{"what": "e-", "points": [[20, 36], [32, 36]], "count": 1, "ms": 2200}]),
            sentence("PQ se electron peele rang ke Cytochrome B6f complex par pahunchta hai.",
                     [{"what": "e-", "points": [[32, 36], [42, 34]], "count": 1, "ms": 2200, "to": "Cytochrome B6f"},
                      {"what": "light", "points": [[16, 2], [20, 22]], "count": 1, "ms": 1600}])]}]}
        notes = film_check.repeat_notes(film)
        self.assertEqual(len(notes), 1)
        self.assertIn("line 1: the e- trip (2.2 s)", notes[0])
        self.assertIn("`to`", notes[0])
        q = {"teacher_lines": [{"roman": s["roman"]} for s in film["shots"][0]["sentences"]], "script_lines": True}
        result = film_check.check(film, q)
        self.assertEqual(result["notes"], notes)
        before = sum(len(v) for k, v in result.items() if isinstance(v, list) and k != "notes")
        self.assertEqual(result["found"], before)             # notes never fail the check
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "film.json").write_text(json.dumps(film))
            (work / "question.json").write_text(json.dumps(q))
            self.assertFalse([f for f in film_brain.findings(work) if f.startswith("notes:")])


class CarriedPart(unittest.TestCase):
    def test_a_part_that_carries_a_molecule_gets_a_plate(self):
        shot = {"id": "P2", "visual": {"type": "cutaway", "parts": [{"id": "pq", "name": "PQ"}, {"id": "b6f", "name": "b6f"}]},
                "sentences": [sentence("x", [{"what": "H+", "points": [[40, 43], [44, 55]], "count": 1, "by": "pq"}]),
                              sentence("y", acts=[{"part": "b6f", "do": "glow"}])]}
        got = {"pq": {"inside": [[40, 43]], "outside": [], "box": [36, 38, 46, 50]},
               "b6f": {"inside": [[70, 50]], "outside": [], "box": [62, 30, 86, 70]}}
        wanted = {w["id"]: w for w in studio_film.part_requests(shot, got)}
        self.assertTrue(wanted["pq"]["moves"])                # carried only: still leaves its place
        self.assertFalse(wanted["b6f"]["moves"])              # a glow leaves nothing uncovered


class UnderTheSubtitle(unittest.TestCase):
    def test_the_watcher_names_text_the_subtitle_covers(self):
        import film_watch
        self.assertIn("getElementById('sub')", film_watch.UNDER_JS)
        data = {"shots": [{"id": "W1", "sentences": [{"text": "Pehli line."}, {"text": "Doosri line."}]}]}
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "f.html"
            page.write_text("<script>const F=" + json.dumps(data) + ";const NS='x';</script>", encoding="utf-8")
            rec = {"video": "v.webm", "mark": 1.0, "mark_t": 1000.0, "ended": 13200.0,
                   "events": [{"kind": "play", "t": 2000.0, "shot": 0, "k": 0},
                              {"kind": "line", "t": 2000.0, "shot": 0, "k": 0},
                              {"kind": "line", "t": 7000.0, "shot": 0, "k": 1}],
                   "audits": [{"t": 3000.0, "outside": [], "ghost": [], "under": ["OXIDATION OF WATER"]},
                              {"t": 3500.0, "outside": ["Stroma"], "ghost": [], "under": ["Stroma"]},
                              {"t": 8000.0, "outside": [], "ghost": []}]}       # an older recording has no "under"
            real = film_watch.motion
            film_watch.motion = lambda video, start, spans: [{"moving": 90, "still": 0.4}, {"moving": 90, "still": 0.4}]
            try:
                report = film_watch.check(page, rec)
            finally:
                film_watch.motion = real
        self.assertEqual(report["lines"][0]["under"], ["OXIDATION OF WATER"])     # outside already names Stroma
        self.assertEqual(report["lines"][1]["under"], [])
        self.assertIn("line 1 (W1): text under the subtitle: OXIDATION OF WATER", report["problems"])


if __name__ == "__main__":
    unittest.main()
