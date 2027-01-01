"""A heading's script in two sittings with two cold readers between them (bie/brain/do_baithak.py; 1 January 2027, NIYAM S-26). The lines here are our own."""
import copy
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import do_baithak, studio_script  # noqa: E402
from tests.test_script_writer import chapter, parts  # noqa: E402


def bhag() -> dict:
    return copy.deepcopy(next(p for p in parts() if p["section"] == "11.6"))


def heading() -> dict:
    return next(h for h in studio_script.headings(chapter()) if h["number"] == "11.6")


class Lekhak:
    """A writer that gives what it is told to give: one answer a turn, written into the work folder."""

    def __init__(self, work, *answers):
        self.work, self.answers, self.asked = Path(work), list(answers), []

    def __call__(self, words, sitting):
        self.asked.append((words, sitting))
        name, value = self.answers.pop(0)
        if value is not None:
            (self.work / name).write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")
        return "s1", {"input_tokens": 10, "output_tokens": 5}


READ = {"jagahen": [], "mazboot": ["a", "b", "c"]}


class TwoSittings(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.work = folder.name

    def likho(self, writer, said, **more):
        got = [said] if isinstance(said, dict) else said
        return do_baithak.likho(writer, object(), chapter(), heading(), parts(), course={"learners": "Class 11"}, work=self.work, reader=lambda words: self.read.append(words) or got[0], **more)

    def test_the_first_message_holds_all_and_sends_nobody_to_look(self):
        words = do_baithak.pehli(chapter(), heading(), parts(), course={"learners": "Class 11", "subject": "Biology"}, work="/w", register="- Traps: ek jaal yahan")
        for needed in ("HIS WORDS", "WHAT EARLIER WRITERS LEARNT", "THIS HEADING IN THE CHAPTER FILE", "ek jaal yahan", "/w/part.json", "Open no other file", '"points"'):
            self.assertIn(needed, words)
        for iid in heading()["items"]:
            self.assertIn(iid, words)
        self.assertNotIn("script_writer_check.py", words)            # the check is run by BIE, and not by him
        self.assertNotIn(do_baithak.bola(bhag())[:60] or "-", words)      # what stood there before is not shown to him: the heading is written from nothing

    def test_the_findings_go_back_once_and_only_the_named_points_change(self):
        self.read = []
        old = bhag()
        first = old["points"][0]
        new = {**first, "says": ["Yeh line ab seedhi hai."] + first["says"][1:]}
        find = {"jagahen": [{"kahan": f"{first['id']}.1", "kaun": "learner", "kism": "kadam", "kya_hota_hai": "ek kadam chhoot gaya", "chahiye": "pehle woh kadam"}, {"kahan": "99.9-k1.1", "kaun": "teacher", "kism": "science", "kya_hota_hai": "x", "chahiye": "y"}], "mazboot": ["shuruaat"]}
        writer = Lekhak(self.work, ("part.json", old), ("badlav.json", {"points": [new], "jawab": [{"n": 1, "kiya": "badla", "kyun": "sahi kaha"}], "seekh": ["pehla kadam kabhi na chhode"]}), ("badlav.json", {"points": []}), ("badlav.json", {"points": []}))
        part, record = self.likho(writer, find)
        self.assertEqual(part["points"][0]["says"][0], "Yeh line ab seedhi hai.")
        self.assertEqual([p["says"] for p in part["points"][1:]], [p["says"] for p in old["points"][1:]])
        self.assertEqual([q["kahan"] for q in record["padhne"]], [f"{first['id']}.1"])      # a finding at a line that is not there is not passed on
        self.assertIn("ek kadam chhoot gaya", writer.asked[1][0])
        self.assertEqual(writer.asked[1][1], "s1")                   # the same sitting goes on
        self.assertEqual(record["seekh"], ["pehla kadam kabhi na chhode"])
        self.assertIn(first["says"][0], self.read[0])
        self.assertEqual(record["pehla"]["points"][0]["says"], first["says"])      # the first writing stays on record: what the readers changed can be measured

    def test_nothing_found_asks_nothing_more(self):
        self.read = []
        writer = Lekhak(self.work, ("part.json", bhag()))
        with mock.patch.object(studio_script, "problems", return_value=[]):
            part, record = self.likho(writer, READ)
        self.assertEqual((len(writer.asked), record["code"], len(record["baithak"])), (1, [], 1))

    def test_a_broken_answer_is_asked_for_again_and_a_missing_one_stops(self):
        self.read = []
        with mock.patch.object(studio_script, "problems", return_value=[]):
            writer = Lekhak(self.work, ("part.json", "{not json"), ("part.json", bhag()))
            self.assertTrue(self.likho(writer, READ)[0]["points"])
            self.assertIn("part.json", writer.asked[1][0])
            with self.assertRaises(SystemExit):
                self.likho(Lekhak(self.work, ("part.json", None), ("part.json", None)), READ)

    def test_a_mending_that_makes_more_than_it_mends_is_not_taken(self):
        self.read = []
        first = bhag()["points"][0]
        answers = [("part.json", bhag()), ("badlav.json", {"points": [{**first, "says": ["Ek."]}]}), ("badlav.json", {"points": [{**first, "says": ["Do."]}]})]
        with mock.patch.object(studio_script, "problems", side_effect=[["a"], ["b"], ["c", "d"]]):
            part, record = self.likho(Lekhak(self.work, *answers), READ)
        self.assertEqual((part["points"][0]["says"], record["code"]), (["Ek."], ["b"]))

    def test_without_the_other_ai_code_alone_reads(self):
        writer = Lekhak(self.work, ("part.json", bhag()))
        with mock.patch.object(studio_script, "problems", return_value=[]):
            part, record = do_baithak.likho(writer, None, chapter(), heading(), parts(), course={}, work=self.work)
        self.assertEqual((record["padhne"], len(writer.asked)), ([], 1))

        def away(words):
            raise RuntimeError("no plan")
        with mock.patch.object(studio_script, "problems", return_value=[]):
            part, record = do_baithak.likho(Lekhak(self.work, ("part.json", bhag())), object(), chapter(), heading(), parts(), course={}, work=self.work, reader=away)
        self.assertIn("no plan", record["padhne_galti"])


class ThePointsInTheirPlaces(unittest.TestCase):
    PART = {"facts": [{"id": "f1", "fact": "ek"}, {"id": "f2", "fact": "do"}], "points": [{"id": "k1", "says": ["Ek."], "uses": ["f1"]}, {"id": "k2", "says": ["Do."], "uses": ["f2"]}]}

    def test_a_point_is_changed_added_and_taken_away(self):
        got, bad = do_baithak.milao(self.PART, {"points": [{"id": "k1", "says": ["Ek naya."]}], "naye": [{"ke_baad": "k1", "point": {"id": "k1a", "says": ["Beech."], "uses": ["f3"]}}], "hatao": ["k2"], "facts": [{"id": "f3", "fact": "teen"}]})
        self.assertEqual(([p["id"] for p in got["points"]], [p["says"] for p in got["points"]], bad), (["k1", "k1a"], [["Ek naya."], ["Beech."]], []))
        self.assertEqual(got["points"][0]["uses"], ["f1"])           # what the answer does not name stays
        self.assertEqual([f["id"] for f in got["facts"]], ["f1", "f3"])      # a fact that only the taken point used goes with it
        self.assertEqual(self.PART["points"][0]["says"], ["Ek."])

    def test_what_has_no_place_is_told(self):
        got, bad = do_baithak.milao(self.PART, {"points": [{"id": "k9", "says": ["x"]}, {"id": "k1", "says": []}], "naye": [{"ke_baad": "k9", "point": {"id": "k3", "says": ["y"]}}]})
        self.assertEqual((len(bad), got["points"]), (3, self.PART["points"]))


class OnTheMachine(unittest.TestCase):
    def test_the_lean_job_runs_the_two_sittings_and_keeps_their_record(self):
        import vm_claude
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        (root / "s").mkdir(), (root / "conf").mkdir()
        (root / "s" / "script.json").write_text(json.dumps({"chapter_title": "Ch", "parts": parts()}), encoding="utf-8")
        (root / "s" / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
        calls = []

        def call(cmd, env, run):
            words = cmd[2]
            calls.append(cmd)
            at = re.search(r"(\S+/work)/(part|badlav)\.json", words)
            (Path(at[1]) / f"{at[2]}.json").write_text(json.dumps(bhag() if at[2] == "part" else {"points": [], "seekh": ["ek baat"]}), encoding="utf-8")
            return {"session_id": "s7", "num_turns": 2, "usage": {"input_tokens": 100, "output_tokens": 50}, "result": "DONE"}
        reader = SimpleNamespace(chat=lambda **k: {"content": json.dumps({"jagahen": [{"kahan": bhag()["points"][0]["id"] + ".1", "kaun": "learner", "kism": "shabd", "kya_hota_hai": "shabd khula nahi", "chahiye": "pehle kholo"}], "mazboot": []})})
        args = SimpleNamespace(from_run=str(root / "s"), chapter_map=str(root / "s"), videos="h11-6", course="Class 11", language="Hinglish", out=str(root / "out"), fresh=True, lean=True)
        with mock.patch.dict("os.environ", {"CLAUDE_CONFIG_DIR": str(root / "conf")}), mock.patch.object(vm_claude, "call_writer", call):
            summary = vm_claude.script(args, binary="claude", client=reader)
        self.assertIsNone(summary["error"])
        self.assertEqual(summary["lean"], "do baithak")
        self.assertNotIn("--resume", calls[0])
        self.assertEqual(calls[1][calls[1].index("--resume") + 1], "s7")
        self.assertEqual(summary["usage"]["input_tokens"], 100 * len(calls))
        kept = json.loads((root / "out" / "baithak.json").read_text(encoding="utf-8"))["headings"][0]
        self.assertEqual(kept["padhne"][0]["kism"], "shabd")
        self.assertIn("ek baat", (root / "out" / "YAADEIN_NEW.md").read_text(encoding="utf-8"))
        self.assertEqual([p["section"] for p in json.loads((root / "out" / "script.json").read_text(encoding="utf-8"))["parts"]], [p["section"] for p in parts()])


if __name__ == "__main__":
    unittest.main()
