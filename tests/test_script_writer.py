"""The script writer's skill and self-check (Navin, 26 November 2026: script writing moves from Codex to Claude, "mujhe
hubahu tumhare jaisi script chahiye"; `.claude/skills/bie-script-writer`, `tools/script_writer_check.py`)."""
from __future__ import annotations

import copy
import io
import json
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import script_writer_check  # noqa: E402
from bie.brain import studio_script  # noqa: E402
from tests.test_studio_naksha import chapter  # noqa: E402
from tests.test_studio_script import parts  # noqa: E402

SKILL = ROOT / ".claude" / "skills" / "bie-script-writer"


class Skill(unittest.TestCase):
    def test_the_skill_names_itself_and_says_when_to_use_it(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        head = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
        self.assertIsNotNone(head)
        self.assertEqual(head.group(1), "bie-script-writer")
        self.assertIn("script", head.group(2))

    def test_every_file_and_command_the_skill_names_exists(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for name in re.findall(r"`references/([\w.-]+)`", text):
            self.assertTrue((SKILL / "references" / name).exists(), name)
        for path in ("bie/brain/namuna/script_11.6.3.json", "tools/script_writer_check.py", "CLAUDE.md",
                     "docs/roadmap/STATUS.md"):
            self.assertIn(path, text)
            self.assertTrue((ROOT / path).exists(), path)

    def test_the_skill_keeps_navins_settled_rules_and_the_gold_standard_withheld(self):
        words = " ".join((SKILL / "references" / "navin-ki-baatein.md").read_text(encoding="utf-8").split())
        for rule in ("A4", "B3", "B4", "B7", "B8", "C2", "C3", "H3", "N1"):
            self.assertIn(f"**{rule}", words)
        self.assertIn("bilkul passed hai meri taraf se", words)
        skill = " ".join((SKILL / "SKILL.md").read_text(encoding="utf-8").split())
        self.assertIn("Never open it while you write heading 11.6.3", skill)
        self.assertIn("ek aise teacher ki bhanti padhaya hai jise us concept ki poori knowledge hai", skill)
        self.assertNotIn("to a Class 11 NEET learner", skill)        # the learner is the course's, not a fixed class
        self.assertIn("not by adding lines", skill)

    def test_the_pairs_never_quote_six_words_of_the_withheld_example_as_text_to_copy(self):
        # jode.md quotes the gold standard on purpose (its reader is the writer); the scripts BIE's rules show Codex must
        # not (tests/test_studio_script.py checks that). Here: the skill says the pairs are never text to copy.
        self.assertIn("never as text to copy", (SKILL / "references" / "jode.md").read_text(encoding="utf-8"))


class SelfCheck(unittest.TestCase):
    def test_the_books_bold_words_are_said_here_before_or_not_yet(self):
        ch = chapter()
        ch["book_bold"] = {"p0001-b0001": ["food"], "p0002-b0001": ["lumen", "splitting of water", "food"]}
        result = script_writer_check.check({"parts": parts()}, ch, "11.6.1")
        self.assertEqual(result["bold"], [{"term": "lumen", "where": "here"},
                                          {"term": "splitting of water", "where": "missing"},
                                          {"term": "food", "where": "before"}])
        out = io.StringIO()
        with tempfile.TemporaryDirectory() as tmp:
            s, c = Path(tmp) / "s.json", Path(tmp) / "c.json"
            s.write_text(json.dumps({"parts": parts()}), encoding="utf-8")
            c.write_text(json.dumps(ch), encoding="utf-8")
            with redirect_stdout(out):
                script_writer_check.main(["--script", str(s), "--chapter", str(c), "--heading", "11.6.1"])
        self.assertIn("3 words the book prints in bold in this heading (its key terms); 1 not said here or before: "
                      "splitting of water", out.getvalue())

    def test_bies_problems_and_the_voice_measures_for_one_heading(self):
        result = script_writer_check.check({"parts": parts()}, chapter(), "11.6")
        self.assertEqual(result["heading"], "11.6")
        self.assertIsInstance(result["problems"], list)
        voice = result["voice"]
        self.assertEqual(voice["sentences"], sum(len(studio_script.sentences(p)) for p in parts()[1]["points"]))
        self.assertGreater(voice["words_per_sentence"], 0)
        self.assertTrue(0 <= voice["talk_share"] <= 1)

    def test_a_heading_in_its_own_file_is_checked_in_its_place(self):
        # the per-heading way (18 December 2026): the writer's new heading is checked as if it stood in the script
        mine = copy.deepcopy(parts()[1])
        mine["points"][0]["says"] = ["Ek bilkul nayi line jo yahan likhi gayi."] + mine["points"][0]["says"]
        merged = script_writer_check.with_part({"parts": parts()}, mine, chapter())
        self.assertEqual([x["section"] for x in merged["parts"]], [x["section"] for x in parts()])
        self.assertEqual(merged["parts"][1], mine)
        alone = script_writer_check.with_part({"parts": [parts()[0]]}, mine, chapter())
        self.assertEqual([x["section"] for x in alone["parts"]], [parts()[0]["section"], "11.6"])  # added in its place
        with tempfile.TemporaryDirectory() as tmp:
            s, c, m = Path(tmp) / "s.json", Path(tmp) / "c.json", Path(tmp) / "m.json"
            s.write_text(json.dumps({"parts": parts()}), encoding="utf-8")
            c.write_text(json.dumps(chapter()), encoding="utf-8")
            m.write_text(json.dumps(mine), encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                script_writer_check.main(["--script", str(s), "--chapter", str(c), "--heading", "11.6", "--part", str(m)])
            self.assertIn("11.6:", out.getvalue())
            with self.assertRaises(SystemExit):                    # the file names another heading
                script_writer_check.main(["--script", str(s), "--chapter", str(c), "--heading", "11.6.1", "--part", str(m)])
        self.assertEqual(script_writer_check.check(merged, chapter(), "11.6")["voice"]["sentences"],
                         script_writer_check.check({"parts": parts()}, chapter(), "11.6")["voice"]["sentences"] + 1)

    def test_a_heading_that_grew_a_lot_is_called_patching(self):
        now = parts()
        before = copy.deepcopy(now)
        before[1]["points"] = before[1]["points"][:1]
        grown = script_writer_check.check({"parts": now}, chapter(), "11.6", {"parts": before})["growth"]
        self.assertTrue(grown["patching"] and grown["now"] > grown["before"])
        same = script_writer_check.check({"parts": now}, chapter(), "11.6", {"parts": now})["growth"]
        self.assertFalse(same["patching"])

    def test_the_command_prints_and_saves_the_result(self):
        with tempfile.TemporaryDirectory() as folder:
            script, chap, out = (Path(folder) / name for name in ("script.json", "chapter.json", "out.json"))
            script.write_text(json.dumps({"parts": parts()}), encoding="utf-8")
            chap.write_text(json.dumps(chapter()), encoding="utf-8")
            printed = io.StringIO()
            with redirect_stdout(printed):
                script_writer_check.main(["--script", str(script), "--chapter", str(chap), "--heading", "11.6",
                                          "--json", str(out)])
            self.assertIn("words each", printed.getvalue())
            self.assertEqual(json.loads(out.read_text())["heading"], "11.6")
            with self.assertRaises(SystemExit):
                script_writer_check.check({"parts": parts()}, chapter(), "9.9")


class NumbersInTheSelfCheck(unittest.TestCase):
    """The number and ledger engines (bie.brain.ank, bie.brain.hisaab) in the writer's self-check: what the heading says
    and shows, and the book's own text for the heading."""

    def test_a_wrong_constant_and_an_unbalanced_equation_are_reported(self):
        now = parts()
        now[1]["points"][0]["says"] = list(now[1]["points"][0]["says"]) + [
            "Electron ka charge 1.6 × 10¹⁹ C hota hai.", "Yahan 2H₂O → 4H⁺ + O₂ + 2e⁻ hota hai."]
        found = script_writer_check.check({"parts": now}, chapter(), "11.6")["numbers"]
        self.assertEqual([f["kind"] for f in found], ["constant", "balance"])

    def test_a_number_without_a_witness_is_a_line_to_look_at_again_and_no_problem(self):
        now = parts()
        part = next(p for p in now if p["section"] == "11.6")
        says = part["points"][0]["says"]
        before = script_writer_check.check({"parts": copy.deepcopy(now)}, chapter(), "11.6")
        says[0] = says[0].rstrip(".?!") + " 8317."
        after = script_writer_check.check({"parts": now}, chapter(), "11.6")
        self.assertFalse(any("8317" in r["why"] for r in before["look_again"].get("gawah", [])))
        self.assertTrue(any("the number 8317" in r["why"] for r in after["look_again"]["gawah"]))
        self.assertFalse(any("8317" in str(p) for p in after["problems"]))

    def test_the_book_text_for_the_heading_is_checked_too(self):
        chap = chapter()
        head = next(h for h in studio_script.headings(chap) if h["number"] == "11.6")
        item = head["items"][0]
        chap["items"][item]["content"] = chap["items"][item]["content"] + " RBC 1,500,00 per mm³."
        found = script_writer_check.check({"parts": parts()}, chap, "11.6")["book_numbers"]
        self.assertEqual([f["kind"] for f in found], ["grouping"])

    def test_every_passed_heading_has_no_number_problems(self):
        import gzip
        for path in sorted((ROOT / "tests" / "fixtures" / "passed_outputs" / "scripts").glob("*.json.gz")):
            with gzip.open(path, "rt", encoding="utf-8") as f:
                kept = json.load(f)
            result = script_writer_check.check(kept["script"], kept["chapter_map"], kept["section"])
            self.assertEqual((result["numbers"], result["book_numbers"]), ([], []), path.name)
            self.assertEqual((result["names"], result["book_names"]), ([], []), path.name)
            self.assertEqual(result["dated"], [], path.name)

    def test_a_name_problem_is_reported(self):
        now = parts()
        now[1]["points"][0]["says"] = list(now[1]["points"][0]["says"]) + ["Mosquitoes are parasites."]
        found = script_writer_check.check({"parts": now}, chapter(), "11.6")["names"]
        self.assertEqual([f["kind"] for f in found], ["term"])


class PassedScripts(unittest.TestCase):
    """Seekh → BIE (CLAUDE.md): a script heading Navin passed must still pass BIE's script checks after any change. The
    first is 11.7.2 by the taught chat's copy (job c3, its start and end fixed in job c6; Navin, 27 November 2026: "C3 is
    our golden benchmark ...", then "Haan, pakka karo")."""

    def test_every_passed_heading_still_passes(self):
        import gzip
        found = sorted((ROOT / "tests" / "fixtures" / "passed_outputs" / "scripts").glob("*.json.gz"))
        self.assertTrue(found)
        for path in found:
            with gzip.open(path, "rt", encoding="utf-8") as f:
                kept = json.load(f)
            self.assertIn("Navin", kept["accepted"])
            chap, parts_ = kept["chapter_map"], kept["script"]["parts"]
            heads = {h["number"]: h for h in studio_script.headings(chap)}
            order = list(heads)
            n = order.index(kept["section"])
            part = next(p for p in parts_ if p["section"] == kept["section"])
            earlier = [p for p in parts_ if p.get("section") in order[:n]]
            later = [t for h in list(heads.values())[n + 1:] for t, _ in studio_script.first_terms(h)
                     if studio_script._technical(t)]
            self.assertEqual(studio_script.problems(part, heads[kept["section"]], chap, earlier, later), [], path.name)

    def test_the_writer_reads_the_benchmark_as_the_heading_it_was_passed(self):
        import gzip
        bench = json.loads((ROOT / ".claude" / "skills" / "bie-script-writer" / "references" / "benchmark-11.7.2.json")
                           .read_text(encoding="utf-8"))
        # the heading as Navin last passed it: c3 fixed in c6 (27 November), its figure lines by S-10 in fx2 (4 December),
        # the lines his two tests named in fx4-fx10 (5 December: "Pass, 2 lines teacher jaisi karke"), and the one line of
        # k6 he had mended on 31 December ("Haan karwa do", job bi7-h)
        with gzip.open(ROOT / "tests" / "fixtures" / "passed_outputs" / "scripts" / "photosynthesis-11.7.2-bi7i.json.gz",
                       "rt", encoding="utf-8") as f:
            kept = json.load(f)
        part = next(p for p in kept["script"]["parts"] if p["section"] == "11.7.2")
        self.assertEqual([[line["says"] for line in p["lines"]] for p in bench["points"]],
                         [p["says"] for p in part["points"]])
        self.assertEqual(studio_script.book_figure_lines(part), [])               # S-10: no line sends to the book
        with gzip.open(ROOT / "tests" / "fixtures" / "passed_outputs" / "scripts" / "photosynthesis-11.7.2-c3.json.gz",
                       "rt", encoding="utf-8") as f:
            first = next(p for p in json.load(f)["script"]["parts"] if p["section"] == "11.7.2")
        old, new = ([x for p in h["points"] for x in p["says"]] for h in (first, part))
        self.assertEqual(sum(line not in old for line in new), 11)    # seven figure lines (4 Dec), three of 5 Dec, one of 31 Dec
        with gzip.open(ROOT / "tests" / "fixtures" / "passed_outputs" / "scripts" / "photosynthesis-11.7.2-fx2.json.gz",
                       "rt", encoding="utf-8") as f:
            before = next(p for p in json.load(f)["script"]["parts"] if p["section"] == "11.7.2")
        then = [x for p in before["points"] for x in p["says"]]
        self.assertEqual((sum(line not in then for line in new), sum(line not in new for line in then)), (4, 4))
        with gzip.open(ROOT / "tests" / "fixtures" / "passed_outputs" / "scripts" / "photosynthesis-11.7.2-fx10.json.gz",
                       "rt", encoding="utf-8") as f:
            was = next(p for p in json.load(f)["script"]["parts"] if p["section"] == "11.7.2")
        badle = [(a, b) for p, q in zip(was["points"], part["points"]) for a, b in zip(p["says"], q["says"]) if a != b]
        self.assertEqual(len(badle), 1)                                 # one line, and no other, on 31 December
        self.assertIn("teen carbon wahi hain", badle[0][0])
        self.assertIn("ginti barabar hai", badle[0][1])                 # as many, never the same atoms (S-22)
        self.assertEqual(bench["withheld_for"]["section"], "11.7.2")
        self.assertIn("never copy", bench["made_by"])
        words = (ROOT / ".claude" / "skills" / "bie-script-writer" / "references" / "navin-ki-baatein.md").read_text()
        self.assertIn("references/benchmark-11.7.2.json", words)
        self.assertIn("references/benchmark-11.6.2.json", words)
        other = json.loads((ROOT / ".claude" / "skills" / "bie-script-writer" / "references" / "benchmark-11.6.2.json")
                           .read_text(encoding="utf-8"))
        self.assertEqual(other["withheld_for"]["section"], "11.6.2")
        self.assertIn("never copy", other["made_by"])
        self.assertTrue(all(line["says"] for p in other["points"] for line in p["lines"]))


if __name__ == "__main__":
    unittest.main()


FAKE_CLAUDE = r'''
import json, os, re, sys
args = sys.argv[1:]
if args[:2] == ["auth", "status"]:
    print(json.dumps({"loggedIn": True, "authMethod": os.environ.get("FAKE_AUTH", "claude.ai"), "email": "secret@x"}))
    sys.exit(0)
task = args[args.index("-p") + 1]
log = os.environ["FAKE_LOG"]
open(log, "a").write(json.dumps({"args": args, "api_key": "ANTHROPIC_API_KEY" in os.environ,
                                 "config": os.environ.get("CLAUDE_CONFIG_DIR", "")}) + "\n")
if task.startswith("Teen chhote jawab do"):                     # the copy's test
    model = args[args.index("--model") + 1]
    if os.environ.get("FAKE_COPY_ONLY_1M") and model == "opus":
        print(json.dumps({"type": "result", "is_error": True, "result": "Prompt is too long", "usage": {}}))
        sys.exit(1)
    if os.environ.get("FAKE_FORK_DIR"):
        open(os.environ["FAKE_FORK_DIR"] + "/fork-test.jsonl", "w").write("{}")
    print(json.dumps({"type": "result", "is_error": False, "session_id": "fork-test",
                      "result": "(1) 11.6.3 ka c2-c3; Navin: bilkul passed (2) B8: film script ki lines hubahu (3) Navin ki",
                      "usage": {"input_tokens": 10, "cache_read_input_tokens": int(os.environ.get("FAKE_COPY_TOKENS", "300000"))}}))
    sys.exit(0)
if task.startswith("BIE's line guard found"):                   # the restore turn: this fake changes nothing
    print(json.dumps({"type": "result", "is_error": False, "result": "11.6: put back", "session_id": "s1", "usage": {}}))
    sys.exit(0)
work = re.search(r"(\S+)/script\.json(?: in place| \(you wrote)", task).group(1)
chapter_heading = re.search(r"this copy writes heading (.+?) only", task)
if chapter_heading:                                              # a chapter job: one heading per call
    number = "" if chapter_heading.group(1).startswith('""') else chapter_heading.group(1)
    tag = number or "0"
    stamp = os.environ["FAKE_LOG"] + ".limited"
    if os.environ.get("FAKE_LIMIT") == tag and not os.path.exists(stamp):
        open(stamp, "w").write("1")
        print(json.dumps({"type": "result", "is_error": True, "session_id": "fork-" + tag,
                          "result": "Claude AI usage limit reached|" + os.environ.get("FAKE_RESET", "1700000000")}))
        sys.exit(1)
    script = json.load(open(work + "/script.json"))
    for p in script["parts"]:
        if p.get("section") == number and os.environ.get("FAKE_SKIP") != tag:
            p["points"][0]["says"] = ["Nayi line " + tag + "."] + p["points"][0]["says"]
        if p.get("section") == os.environ.get("FAKE_TOUCH"):
            p["points"][0]["says"] = ["Galat chhed."] + p["points"][0]["says"]
    open(work + "/script.json", "w").write(json.dumps(script))
    open(work + "/YAADEIN_NEW.md", "a").write("- " + tag + ": seekha ki ...\n")
    print(json.dumps({"type": "result", "is_error": False, "result": tag + ": 0 problems", "num_turns": 5,
                      "session_id": "fork-" + tag,
                      "usage": {"input_tokens": 10, "cache_read_input_tokens": 90, "output_tokens": 5}}))
    sys.exit(0)
written = json.loads(open(os.environ["FAKE_PART"]).read())
if os.environ.get("FAKE_STREAM"):                                # stream-json: the turns' events, then the result line
    script = json.load(open(work + "/script.json"))
    script["parts"] = [written if p.get("section") == written["section"] else p for p in script["parts"]]
    open(work + "/script.json", "w").write(json.dumps(script))
    root = os.getcwd()
    def turn(n, ctx, *uses):
        return {"type": "assistant", "message": {"id": "m%d" % n, "usage": {"input_tokens": 10, "cache_read_input_tokens": ctx,
                "cache_creation_input_tokens": 5}, "content": [{"type": "text", "text": "the chat's own words"}] + [
                {"type": "tool_use", "name": name, "input": given} for name, given in uses]}}
    events = [{"type": "system", "subtype": "init"},
              turn(1, 1000, ("Read", {"file_path": root + "/.claude/skills/bie-script-writer/SKILL.md"})),
              turn(1, 1000),
              {"type": "user", "message": {"content": [{"type": "tool_result", "content": "a file's words"}]}},
              turn(2, 2000, ("Read", {"file_path": work + "/chapter_map.json", "offset": 1}),
                   ("Read", {"file_path": work + "/chapter_map.json", "offset": 900})),
              turn(3, 3000, ("Edit", {"file_path": work + "/script.json", "old_string": "a", "new_string": "b"}),
                   ("Bash", {"command": "python3 tools/script_writer_check.py --script x --heading 11.6"})),
              {"type": "result", "is_error": False, "result": "11.6: 0 problems", "num_turns": 3, "session_id": "s1",
               "usage": {"input_tokens": 30, "cache_read_input_tokens": 6000, "output_tokens": 20}}]
    print("\n".join(json.dumps(e) for e in events))
    sys.exit(0)
if os.environ.get("FAKE_NEW"):                                   # the per-heading way: its own file, script.json untouched
    seen = {name: sorted(os.listdir(os.path.join(work, name))) for name in ("book", "headings", "new")}
    open(os.environ["FAKE_NEW"], "w").write(json.dumps(seen))
    open(os.path.join(work, "new", (written["section"] or "opening") + ".json"), "w").write(json.dumps(written))
    open(work + "/YAADEIN_NEW.md", "w").write("- 11.6: seekha ki ...\n")
    print(json.dumps({"type": "result", "is_error": False, "result": "11.6: 0 problems", "num_turns": 3,
                      "session_id": "s1", "usage": {"input_tokens": 10, "output_tokens": 5}}))
    sys.exit(0)
script = json.load(open(work + "/script.json"))
script["parts"] = [written if p.get("section") == written["section"] else p for p in script["parts"]]
open(work + "/script.json", "w").write(json.dumps(script))
open(work + "/YAADEIN_NEW.md", "w").write("- 11.6: seekha ki ...\n")
print(json.dumps({"type": "result", "is_error": False, "result": "11.6: 10 sentences, 0 problems", "num_turns": 7,
                  "session_id": "s1", "total_cost_usd": 1.5,
                  "usage": {"input_tokens": 100, "cache_read_input_tokens": 50, "output_tokens": 20}}))
'''


class WriterBase(unittest.TestCase):
    """A run folder, a chapter map, a fake Claude Code and its config folder for the writer's tests."""

    def setUp(self):
        import os
        import vm_claude
        self.vm_claude = vm_claude
        self.folder = tempfile.TemporaryDirectory()
        root = Path(self.folder.name)
        self.run_dir, self.map_dir = root / "srun", root / "nrun"
        self.run_dir.mkdir()
        self.map_dir.mkdir()
        (self.run_dir / "script.json").write_text(json.dumps({"chapter_title": "Ch", "parts": parts()}), encoding="utf-8")
        (self.map_dir / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
        self.fake = root / "claude"
        self.fake.write_text(f"#!{sys.executable}\n" + FAKE_CLAUDE, encoding="utf-8")
        self.fake.chmod(0o755)
        part = copy.deepcopy(parts()[1])
        part["points"][0]["says"] = ["Yeh nayi line hai jo teacher ki tarah samjhati hai."] + part["points"][0]["says"]
        (root / "part.json").write_text(json.dumps(part), encoding="utf-8")
        self.env = {"FAKE_LOG": str(root / "log.json"), "FAKE_PART": str(root / "part.json"),
                    "CLAUDE_CONFIG_DIR": str(root / "conf"), "ANTHROPIC_API_KEY": "sk-never"}
        self.old = {k: os.environ.get(k) for k in self.env}
        os.environ.update(self.env)
        (root / "conf").mkdir()

    def tearDown(self):
        import os
        for k, v in self.old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        self.folder.cleanup()

    def call(self, n=-1):
        return [json.loads(line) for line in Path(self.env["FAKE_LOG"]).read_text().splitlines()][n]

    def args(self, **more):
        from types import SimpleNamespace
        return SimpleNamespace(**dict({"from_run": str(self.run_dir), "chapter_map": str(self.map_dir), "videos": "h11-6",
                                       "course": "Class 11", "language": "Hinglish",
                                       "out": str(Path(self.folder.name) / "out")}, **more))


class VmClaude(WriterBase):
    """The script stage on the VM with Claude as the writer (tools/vm_claude.py) and its job (maker "claude")."""

    def test_the_writer_writes_one_heading_and_bie_checks_it(self):
        summary = self.vm_claude.script(self.args(fresh=True), binary=str(self.fake))
        out = Path(self.folder.name) / "out"
        self.assertIn(summary["status"], ("ok", "needs_fix"), summary.get("error"))
        self.assertEqual(summary["rewritten"], ["11.6"])
        script = json.loads((out / "script.json").read_text(encoding="utf-8"))
        written = next(p for p in script["parts"] if p["section"] == "11.6")
        self.assertEqual(written["points"][0]["says"][0], "Yeh nayi line hai jo teacher ki tarah samjhati hai.")
        self.assertEqual([p["section"] for p in script["parts"]], [p["section"] for p in parts()])   # the rest kept
        for name in ("record.json", "SCRIPT.md", "SCRIPT.html", "chapter_map.json", "YAADEIN_NEW.md", "SUMMARY.json"):
            self.assertTrue((out / name).exists(), name)
        self.assertFalse((out / "work").exists())
        self.assertEqual(summary["usage"], {"input_tokens": 150, "output_tokens": 20})
        self.assertEqual(summary["cost"], {"total_inr": 0.0})
        call = self.call()
        self.assertFalse(call["api_key"])                       # never an Anthropic API key: Navin's plan only
        for flag in ("--model", "opus", "--effort", "xhigh", "--permission-mode", "dontAsk"):
            self.assertIn(flag, call["args"])
        allowed = call["args"][call["args"].index("--allowedTools") + 1:]
        self.assertTrue(any(a.startswith("Write(//") and a.endswith("/work/**)") for a in allowed))
        self.assertNotIn("Bash", allowed)                       # only the self-check may run
        allowed = allowed[:allowed.index("--disallowedTools")]
        self.assertNotIn("Read", allowed)                       # plan point 5: reading only the repository and the work
        self.assertIn(f"Read(/{ROOT}/**)", allowed)
        refused = call["args"][call["args"].index("--disallowedTools") + 1:]
        conf = self.env["CLAUDE_CONFIG_DIR"]
        for place in (conf, "/var/lib/bie/codex", "/var/lib/bie/deploy_key", "/etc", "/var/lib/bie/data_bank",
                      "/var/lib/bie/backup", "/var/lib/bie-vault"):
            self.assertIn(f"Read(/{place}/**)", refused)        # sign-ins, the chat's copy and key, the deploy key, the bank
        self.assertNotIn("--fork-session", call["args"])
        self.assertIn("bie-script-writer", call["args"][call["args"].index("-p") + 1])
        self.assertNotIn("You are the chat Navin taught", call["args"][call["args"].index("-p") + 1])

    def test_a_base_session_is_forked_for_every_job(self):
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        summary = self.vm_claude.script(self.args(), binary=str(self.fake))
        call = self.call()
        self.assertTrue(summary["base_session"])
        self.assertEqual(call["args"][call["args"].index("--resume") + 1], "session-taught")
        self.assertIn("--fork-session", call["args"])
        task = call["args"][call["args"].index("-p") + 1]
        self.assertTrue(task.startswith("You are the chat Navin taught"))       # its memory first, the skill a reminder
        self.assertIn("follow his latest word", task)

    def test_a_verdict_is_applied_to_the_heading_and_the_change_is_recorded(self):
        # Navin, 27 November 2026: c3 is the golden benchmark once its start and end follow B3; the writer applies it
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        words = "Navin: shuruaat mein recap ke saath 'yaad rakhein'; baaki har line jaisi hai waisi."
        summary = self.vm_claude.script(self.args(verdict=words), binary=str(self.fake))
        self.assertIn(summary["status"], ("ok", "needs_fix"), summary.get("error"))
        task = self.call()["args"][self.call()["args"].index("-p") + 1]
        self.assertTrue(task.startswith("You are the chat Navin taught"))
        self.assertIn("Navin gave his verdict on heading 11.6", task)
        self.assertIn(words, task)
        self.assertIn("word for word", task)
        self.assertNotIn("Write the script of heading", task)
        changed = summary["verdict_changes"]
        self.assertEqual([p["id"] for p in changed["points_changed"]], [parts()[1]["points"][0]["id"]])
        self.assertEqual(changed["points_changed"][0]["lines_added"],
                         ["Yeh nayi line hai jo teacher ki tarah samjhati hai."])
        self.assertEqual(changed["points_changed"][0]["lines_removed"], [])
        self.assertEqual(changed["points_same"], len(parts()[1]["points"]) - 1)
        self.assertEqual(summary["verdict"], words)

    def test_a_verdict_needs_the_heading_it_judges(self):
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        (self.run_dir / "script.json").write_text(json.dumps({"chapter_title": "Ch", "parts": parts()[:1]}),
                                                  encoding="utf-8")
        summary = self.vm_claude.script(self.args(verdict="Navin ka verdict, lambi si baat yahan."),
                                        binary=str(self.fake))
        self.assertEqual(summary["status"], "failed")
        self.assertIn("verdict: one heading", summary["error"])
        self.assertFalse(Path(self.env["FAKE_LOG"]).exists())

    def test_the_writer_gets_no_packet(self):
        # Navin, 27 November 2026: "packet needs wala option bhi hata do" (the c5 test, kept out)
        self.vm_claude.script(self.args(fresh=True), binary=str(self.fake))
        task = self.call()["args"][self.call()["args"].index("-p") + 1]
        self.assertNotIn("packet", task)

    def test_the_per_heading_way_lays_out_the_material_and_takes_the_heading_from_its_own_file(self):
        # the writer's cost experiment (18 December 2026, NIYAM S-18): the same material, one heading per file; the
        # writer writes its heading into new/ and BIE puts it in its place; every other heading stays as it was
        import os
        seen_file = Path(self.folder.name) / "seen.json"
        os.environ["FAKE_NEW"] = str(seen_file)
        try:
            summary = self.vm_claude.script(self.args(fresh=True, layout="per_heading"), binary=str(self.fake))
        finally:
            os.environ.pop("FAKE_NEW")
        self.assertIn(summary["status"], ("ok", "needs_fix"), summary.get("error"))
        self.assertEqual((summary["layout"], summary["taken_from_new"]), ("per_heading", ["11.6"]))
        seen = json.loads(seen_file.read_text())
        self.assertIn("INDEX.md", seen["book"])
        self.assertIn("CHAPTER.md", seen["book"])
        self.assertIn("11.6.md", seen["book"])
        self.assertEqual(sorted(seen["headings"]), sorted(f"{p['section'] or 'opening'}.json" for p in parts()))
        task = self.call()["args"][self.call()["args"].index("-p") + 1]
        for words in ("book/INDEX.md", "--part", "/new/<name>.json", "leave it unread"):
            self.assertIn(words, task)
        self.assertNotIn("packet", task)                          # Navin, 27 November: no packet; all the material stays
        script = json.loads((Path(self.folder.name) / "out" / "script.json").read_text(encoding="utf-8"))
        self.assertEqual([p["section"] for p in script["parts"]], [p["section"] for p in parts()])
        written = next(p for p in script["parts"] if p["section"] == "11.6")
        self.assertEqual(written["points"][0]["says"][0], "Yeh nayi line hai jo teacher ki tarah samjhati hai.")
        self.assertEqual([p for p in script["parts"] if p["section"] != "11.6"],
                         [p for p in parts() if p["section"] != "11.6"])

    def test_the_turns_are_logged_without_their_words(self):
        # how a heading's turns went (18 December 2026, after the cost experiment: 77 turns of side B still unexplained):
        # tool calls, files read and how often, edits, self-checks and each call's context; never the chat's words
        import os
        os.environ["FAKE_STREAM"] = "1"
        try:
            summary = self.vm_claude.script(self.args(fresh=True), binary=str(self.fake))
        finally:
            os.environ.pop("FAKE_STREAM")
        self.assertIn(summary["status"], ("ok", "needs_fix"), summary.get("error"))
        call = self.call()
        fmt = call["args"][call["args"].index("--output-format") + 1]
        self.assertEqual(fmt, "stream-json")
        self.assertIn("--verbose", call["args"])
        log = summary["turn_log"]
        self.assertEqual(log["calls"], 3)                                   # one model call counted once
        self.assertEqual(log["tools"], {"Read": 3, "Edit": 1, "Bash": 1})
        self.assertEqual(log["reads"], {".claude/skills/bie-script-writer/SKILL.md": 1, "work/chapter_map.json": 2})
        self.assertEqual(log["writes"], {"Edit work/script.json": 1})
        self.assertEqual(log["checks"], 1)
        self.assertEqual(log["context"]["per_call"], [1015, 2015, 3015])
        self.assertEqual(summary["usage"], {"input_tokens": 6030, "output_tokens": 20})
        text = json.dumps(summary)
        for words in ("the chat's own words", "a file's words", "old_string"):
            self.assertNotIn(words, text)

    def test_the_turn_log_names_what_was_searched_for_and_what_was_read_in_pieces(self):
        # job t1c (19 December 2026): makers read BIE's code again and again; the log now says what they hunted for
        root = str(self.vm_claude.ROOT)
        uses = [("Grep", {"pattern": "def maps_of", "path": root + "/bie/brain/chhaya_film.py"}),
                ("Grep", {"pattern": "def maps_of", "path": root + "/bie/brain/chhaya_film.py"}),
                ("Read", {"file_path": "/x/work/script.json", "offset": 400, "limit": 80}),
                ("Read", {"file_path": "/x/work/script.json"})]
        events = [{"type": "assistant", "message": {"id": "m1", "usage": {"input_tokens": 5},
                                                    "content": [{"type": "tool_use", "name": n, "input": g} for n, g in uses]}}]
        log = self.vm_claude.turn_log(events)
        self.assertEqual(log["searches"], {"def maps_of @ bie/brain/chhaya_film.py": 2})
        self.assertEqual(log["read_in_pieces"], {"work/script.json": 1})
        self.assertEqual(log["reads"], {"work/script.json": 2})

    def test_one_json_object_is_still_read(self):
        self.assertEqual(self.vm_claude.read_result('{"result": "ok", "num_turns": 2}'), {"result": "ok", "num_turns": 2})
        self.assertEqual(self.vm_claude.read_result("not json at all")["result"], "not json at all")
        self.assertNotIn("turn_log", self.vm_claude.read_result('{"type": "result", "result": "x"}'))

    def test_the_file_way_stays_as_it_was(self):
        summary = self.vm_claude.script(self.args(fresh=True), binary=str(self.fake))
        self.assertEqual(summary["layout"], "file")
        self.assertNotIn("taken_from_new", summary)
        task = self.call()["args"][self.call()["args"].index("-p") + 1]
        self.assertNotIn("book/INDEX.md", task)

    def test_the_per_heading_way_is_not_for_a_verdict(self):
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        summary = self.vm_claude.script(self.args(verdict="Navin ka verdict, lambi si baat yahan.", layout="per_heading"),
                                        binary=str(self.fake))
        self.assertEqual(summary["status"], "failed")
        self.assertIn("layout per_heading", summary["error"])
        self.assertFalse(Path(self.env["FAKE_LOG"]).exists())

    def test_a_heading_file_must_hold_its_own_heading(self):
        work = Path(self.folder.name) / "w"
        (work / "new").mkdir(parents=True)
        (work / "script.json").write_text(json.dumps({"chapter_title": "Ch", "parts": parts()}), encoding="utf-8")
        (work / "new" / "11.6.json").write_text(json.dumps(parts()[0]), encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.vm_claude.take_new(work, chapter(), ["11.6"])
        (work / "new" / "11.6.json").write_text("{not json", encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.vm_claude.take_new(work, chapter(), ["11.6"])
        (work / "new" / "11.6.json").unlink()
        self.assertEqual(self.vm_claude.take_new(work, chapter(), ["11.6"]), [])     # nothing written: nothing taken

    def test_a_job_may_ask_for_the_per_heading_way_only_for_writing(self):
        import codex_vm
        job = {"job": codex_vm.JOB_SCHEMA, "id": "w1-layout-test", "section": "studio", "stage": "script",
               "maker": "claude", "from_run": "https://x/run", "videos": "h11-7-1", "layout": "per_heading"}
        cmd = codex_vm.argv(codex_vm.validate(job), Path("/tmp/o"))
        self.assertEqual(cmd[cmd.index("--layout") + 1], "per_heading")
        for bad in (dict(job, layout="packet"), dict(job, stage="tags"), dict(job, maker="codex"),
                    dict(job, verdict="Navin: c3 hi rakho; shuruaat mein yaad rakhein.")):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)

    def test_fresh_means_a_new_session_even_where_the_taught_chat_is(self):
        # job n1 (19 December 2026): "fresh": true still forked the copy in use, so the new-session test was not one
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        summary = self.vm_claude.script(self.args(fresh=True), binary=str(self.fake))
        self.assertIn(summary["status"], ("ok", "needs_fix"), summary.get("error"))
        call = self.call()
        self.assertNotIn("--resume", call["args"])
        self.assertFalse(summary["base_session"])
        task = call["args"][call["args"].index("-p") + 1]
        self.assertNotIn("You are the chat Navin taught", task)
        summary = self.vm_claude.script(self.args(), binary=str(self.fake))          # every other job: the copy in use
        self.assertEqual(self.call()["args"][self.call()["args"].index("--resume") + 1], "session-taught")

    def test_without_the_taught_chat_a_job_stops_unless_it_says_fresh(self):
        summary = self.vm_claude.script(self.args(), binary=str(self.fake))       # Navin, 26 November: the writer is that chat
        self.assertEqual(summary["status"], "failed")
        self.assertIn("step 3", summary["error"])
        self.assertFalse(Path(self.env["FAKE_LOG"]).exists())                    # Claude was never started

    def test_a_missing_writer_or_heading_fails_with_the_fix(self):
        summary = self.vm_claude.script(self.args(fresh=True), binary=str(Path(self.folder.name) / "nothing"))
        self.assertEqual(summary["status"], "failed")
        self.assertIn("bie-claude-setup", summary["error"])
        summary = self.vm_claude.script(self.args(videos="h99", fresh=True), binary=str(self.fake))
        self.assertIn("no heading", summary["error"])

    def test_the_login_is_reported_without_account_details(self):
        status = self.vm_claude.login_status(binary=str(self.fake))
        self.assertEqual(status, {"installed": True, "logged_in": True, "method": "claude.ai", "base_session": False})
        import os
        os.environ["FAKE_AUTH"] = "api_key"
        try:
            self.assertFalse(self.vm_claude.login_status(binary=str(self.fake))["logged_in"])   # a key is not the plan
        finally:
            os.environ.pop("FAKE_AUTH")

    def test_a_job_may_name_claude_only_for_the_script(self):
        import codex_vm
        job = codex_vm.validate({"job": codex_vm.JOB_SCHEMA, "id": "c1-script-test", "section": "studio", "stage": "script",
                                 "maker": "claude", "from_run": "https://x/run", "chapter_map": "https://x/map",
                                 "videos": "h11-6-3"})
        cmd = codex_vm.argv(job, Path("/tmp/o"))
        self.assertTrue(cmd[2].endswith("vm_claude.py") and cmd[3] == "script")
        self.assertEqual(cmd[cmd.index("--videos") + 1], "h11-6-3")
        self.assertNotIn("--fresh", cmd)
        self.assertIn("--fresh", codex_vm.argv(dict(job, fresh=True), Path("/tmp/o")))
        with self.assertRaises(codex_vm.JobError):                               # fresh belongs to the Claude writer only
            codex_vm.validate({"job": codex_vm.JOB_SCHEMA, "id": "c3-bad-test", "section": "studio", "stage": "script",
                               "from_run": "https://x/run", "fresh": True})
        words = "Navin: c3 hi rakho; shuruaat mein yaad rakhein, ant mein khula sawaal."
        cmd = codex_vm.argv(codex_vm.validate(dict(job, id="c6-verdict-test", verdict=words)), Path("/tmp/o"))
        self.assertEqual(cmd[cmd.index("--verdict") + 1], words)
        for bad in (dict(job, verdict="short"), dict(job, verdict=words, videos="h11-6-3,h11-7-2"),
                    {"section": "studio", "stage": "films", "from_run": "https://x/r", "verdict": words},
                    {"section": "studio", "stage": "script", "from_run": "https://x/r", "verdict": words}):
            bad = dict(bad, job=codex_vm.JOB_SCHEMA, id="c7-bad-verdict")
            with self.assertRaises(codex_vm.JobError):                           # a verdict: Claude's script, one heading
                codex_vm.validate(bad)
        for bad in ({"section": "studio", "stage": "films", "from_run": "https://x/r"},
                    {"section": "understand", "source": "https://x/b.pdf"}):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(dict({"job": codex_vm.JOB_SCHEMA, "id": "c2-bad-test", "maker": "claude"}, **bad))

    def test_verdicts_on_several_headings_in_one_job_keep_every_other_line(self):
        # Navin, 4 December 2026, after the chapter review: "yaad rahe pdhaane ka andaaj bahut badhiya hai wo na badal
        # jaaye khi" (rule S-12): the fake writer adds one line before point 1; the verdict names another line
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        named = parts()[1]["points"][0]["says"][0]
        verdicts = json.dumps({"h11-6": {"verdict": "Navin: is line ko saaf karo, baaki sab waisa hi.", "lines": [named]}})
        summary = self.vm_claude.script(self.args(verdicts=verdicts), binary=str(self.fake))
        self.assertIn(summary["status"], ("ok", "needs_fix"), summary.get("error"))
        task = self.call()["args"][self.call()["args"].index("-p") + 1]
        self.assertIn("pdhaane ka andaaj", task)
        self.assertIn("- " + named, task)
        self.assertEqual(summary["put_back"], [])
        check = summary["guard"]["11.6"]
        self.assertTrue(check["ok"])
        self.assertEqual(check["added"], ["Yeh nayi line hai jo teacher ki tarah samjhati hai."])
        self.assertEqual(check["unfixed"], [named])                 # the writer left it: reported, not put back
        self.assertIn("11.6", summary["verdict_changes"])

    def test_science_fixes_are_said_as_a_checkers_findings_under_the_same_line_guard(self):
        # Navin, 20 December 2026: "Independent science verification for every heading", in the six-heading writer test;
        # the writer is told these are a checker's findings, not his words, and the line guard is the one of S-12
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        named = parts()[1]["points"][0]["says"][0]
        fixes = json.dumps({"h11-6": {"finding": "Yeh line zaroorat se zyada pakki hai; 'zyadatar' kaho.", "lines": [named]}})
        summary = self.vm_claude.script(self.args(fixes=fixes), binary=str(self.fake))
        self.assertIn(summary["status"], ("ok", "needs_fix"), summary.get("error"))
        task = self.call()["args"][self.call()["args"].index("-p") + 1]
        self.assertIn("independent check of the science", task)
        self.assertIn("not Navin's words", task)
        self.assertNotIn("Navin gave his verdict", task)
        self.assertIn("Findings: Yeh line zaroorat se zyada pakki hai", task)
        self.assertIn("- " + named, task)
        self.assertEqual(summary["put_back"], [])
        self.assertTrue(summary["guard"]["11.6"]["ok"])
        self.assertEqual(summary["fixes"], {"11.6": "Yeh line zaroorat se zyada pakki hai; 'zyadatar' kaho."})
        self.assertNotIn("verdicts", summary)
        both = self.vm_claude.script(self.args(fixes=fixes, verdicts=fixes.replace("finding", "verdict")),
                                     binary=str(self.fake))
        self.assertIn("fixes: not together", both["error"])
        stranger = self.vm_claude.script(self.args(fixes=json.dumps({"h11-9": {"finding": "x" * 30, "lines": ["y"]}})),
                                         binary=str(self.fake))
        self.assertIn("fixes:", stranger["error"])

    def test_a_heading_whose_other_lines_changed_is_put_back(self):
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        part = copy.deepcopy(parts()[1])
        lost = part["points"][0]["says"].pop(1)                     # a line the verdict never named goes
        Path(self.env["FAKE_PART"]).write_text(json.dumps(part), encoding="utf-8")
        named = parts()[1]["points"][0]["says"][0]
        verdicts = json.dumps({"11.6": {"verdict": "Navin: sirf pehli line saaf karo, baaki waisa hi.", "lines": [named]}})
        summary = self.vm_claude.script(self.args(verdicts=verdicts), binary=str(self.fake))
        self.assertEqual(summary["put_back"], ["11.6"])
        self.assertEqual(summary["guard"]["11.6"]["strayed"], [lost])
        restore = self.call()                                       # one more turn of the same writer, to put it back
        self.assertEqual(restore["args"][restore["args"].index("--resume") + 1], "s1")
        self.assertNotIn("--fork-session", restore["args"])
        self.assertIn("- " + lost, restore["args"][restore["args"].index("-p") + 1])
        script = json.loads((Path(self.folder.name) / "out" / "script.json").read_text(encoding="utf-8"))
        self.assertEqual(next(p for p in script["parts"] if p["section"] == "11.6"), parts()[1])

    def test_the_line_guard(self):
        before = {"points": [{"id": "k1", "says": ["Ek.", "Do.", "Teen."]}, {"id": "k2", "says": ["Char."]}]}
        def after(*lines):
            return {"points": [{"id": "k1", "says": list(lines)}]}
        ok = self.vm_claude.guard(before, after("Ek.", "Do naya.", "Do ka matlab.", "Teen.", "Char."), ["Do."])
        self.assertTrue(ok["ok"] and ok["lines_same"] == 3 and not ok["unfixed"])
        self.assertEqual(self.vm_claude.guard(before, after("Ek.", "Do naya.", "Char."), ["Do."])["strayed"], ["Teen."])
        self.assertTrue(self.vm_claude.guard(before, after("Teen.", "Ek.", "Do naya.", "Char."), ["Do."])["moved"])
        many = self.vm_claude.guard(before, after("Ek.", "a.", "b.", "c.", "d.", "Teen.", "Char."), ["Do."])
        self.assertTrue(many["too_many_added"] and not many["ok"])

    def test_the_line_guard_tells_places_apart(self):
        """Astra, 18 December 2026: a sentence said twice and named once let both places change, and a new line put far
        from the named one still passed. Lines are now told apart by their place."""
        twice = {"points": [{"id": "k1", "says": ["Ek.", "Yaad rakho.", "Do.", "Yaad rakho.", "Teen."]}]}
        def after(*lines):
            return {"points": [{"id": "k1", "says": list(lines)}]}
        both = self.vm_claude.guard(twice, after("Ek.", "Naya.", "Do.", "Naya.", "Teen."), ["Yaad rakho."])
        self.assertEqual((both["ok"], both["strayed"]), (False, ["Yaad rakho."]))
        one = self.vm_claude.guard(twice, after("Ek.", "Naya.", "Do.", "Yaad rakho.", "Teen."), ["Yaad rakho."])
        self.assertTrue(one["ok"])
        both_named = self.vm_claude.guard(twice, after("Ek.", "Naya.", "Do.", "Naya.", "Teen."), ["Yaad rakho."] * 2)
        self.assertTrue(both_named["ok"])
        four = {"points": [{"id": "k1", "says": ["Ek.", "Do.", "Teen."]}, {"id": "k2", "says": ["Char."]}]}
        far = self.vm_claude.guard(four, after("Ek.", "Do naya.", "Teen.", "Char.", "Kahin aur."), ["Do."])
        self.assertEqual((far["ok"], far["outside"]), (False, ["Kahin aur."]))
        beside = self.vm_claude.guard(four, after("Ek.", "Do.", "Do ka matlab.", "Teen.", "Char."), ["Do."])
        self.assertTrue(beside["ok"])                         # a line added right beside the named one, which stays
        grown = self.vm_claude.guard(four, after("Ek.", "Pehla.", "Doosra.", "Teesra.", "Teen.", "Char."), ["Do."])
        self.assertTrue(grown["ok"])                          # one named line become three, in its place (fx12's way)

    def test_a_job_may_carry_verdicts_on_several_headings(self):
        import codex_vm
        job = {"job": codex_vm.JOB_SCHEMA, "id": "fx1-verdicts-test", "section": "studio", "stage": "script",
               "maker": "claude", "from_run": "https://x/run", "chapter_map": "https://x/map"}
        items = {"h11-2": {"verdict": "Navin: bell jar neeche se khula hota hai.", "lines": ["Yeh bartan neeche se band hota hai."]}}
        cmd = codex_vm.argv(codex_vm.validate(dict(job, verdicts=items)), Path("/tmp/o"))
        self.assertEqual(json.loads(cmd[cmd.index("--verdicts") + 1]), items)
        for bad in (dict(job, verdicts={}), dict(job, verdicts={"h11-2": {"verdict": "short", "lines": ["x"]}}),
                    dict(job, verdicts={"h11-2": {"verdict": "Navin: theek karo yeh line.", "lines": []}}),
                    dict(job, verdicts=items, verdict="Navin: ek aur verdict yahan."),
                    dict(job, verdicts=items, maker="codex"), dict(job, verdicts=items, from_run="")):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)

    def test_the_lean_way_gives_the_heading_card_and_the_form_and_asks_for_few_turns(self):
        # Navin, 20 December 2026: "innovation laao aur kharcha aur bhi kam karo ... bina quality se samjhota kiye"
        summary = self.vm_claude.script(self.args(fresh=True, lean=True), binary=str(self.fake))
        self.assertIn(summary["status"], ("ok", "needs_fix"), summary.get("error"))
        self.assertTrue(summary["lean"])
        task = self.call()["args"][self.call()["args"].index("-p") + 1]
        self.assertIn("How to work in few turns", task)
        self.assertIn("/book/11.6.md", task)
        self.assertIn("FORMAT.json", task)
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        self.assertEqual(self.vm_claude.script(self.args(lean=True), binary=str(self.fake))["error"],
                         "lean: only with fresh (a test of the new-session writer's way of working)")
        plain = self.vm_claude.script(self.args(fresh=True), binary=str(self.fake))
        self.assertNotIn("lean", plain)
        import codex_vm
        job = {"job": codex_vm.JOB_SCHEMA, "id": "u1c-lean-test", "section": "studio", "stage": "script", "maker": "claude",
               "from_run": "https://x/run", "chapter_map": "https://x/map", "videos": "h11-6", "fresh": True, "lean": True}
        self.assertIn("--lean", codex_vm.argv(codex_vm.validate(job), Path("/tmp/o")))
        for bad in (dict(job, fresh=False), dict(job, lean="yes"), dict(job, layout="per_heading"),
                    dict(job, verdict="Navin: ek verdict yahan likha hai."), dict(job, maker="codex")):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)

    def test_a_new_session_writer_reads_each_headings_teacher_brief(self):
        # Navin, 20 December 2026: the new writer and the lean way made strong from every outside review of Chapters 11 and
        # 12; the brief is that memory, per heading, written by BIE's code
        summary = self.vm_claude.script(self.args(fresh=True), binary=str(self.fake))
        self.assertIn(summary["status"], ("ok", "needs_fix"), summary.get("error"))
        self.assertEqual(summary["briefs"], 1)
        task = self.call()["args"][self.call()["args"].index("-p") + 1]
        self.assertIn("read its teacher brief", task)
        self.assertIn("/brief/11.6.md", task)
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        self.assertNotIn("briefs", self.vm_claude.script(self.args(), binary=str(self.fake)))   # today's taught writer

    def test_a_job_may_carry_science_fixes(self):
        import codex_vm
        job = {"job": codex_vm.JOB_SCHEMA, "id": "v1a-fixes-test", "section": "studio", "stage": "script",
               "maker": "claude", "from_run": "https://x/run", "chapter_map": "https://x/map"}
        items = {"h12-1": {"finding": "Cheeni chammach mein kaali hoti hai: yeh adhoora jalna hai.", "lines": ["Woh jalti hai."]}}
        cmd = codex_vm.argv(codex_vm.validate(dict(job, fixes=items)), Path("/tmp/o"))
        self.assertEqual(json.loads(cmd[cmd.index("--fixes") + 1]), items)
        self.assertIn("--fresh", codex_vm.argv(codex_vm.validate(dict(job, fixes=items, fresh=True)), Path("/tmp/o")))
        for bad in (dict(job, fixes={}), dict(job, fixes={"h12-1": {"finding": "short", "lines": ["x"]}}),
                    dict(job, fixes={"h12-1": {"finding": "Yeh line theek karo, science galat hai.", "lines": []}}),
                    dict(job, fixes={"h12-1": {"verdict": "Yeh line theek karo, science galat hai.", "lines": ["x"]}}),
                    dict(job, fixes=items, verdict="Navin: ek aur verdict yahan."),
                    dict(job, fixes=items, verdicts={"h12-1": {"verdict": "Navin: theek karo yeh line.", "lines": ["x"]}}),
                    dict(job, fixes=items, layout="per_heading"),
                    dict(job, fixes=items, maker="codex"), dict(job, fixes=items, from_run="")):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)

    def test_the_setup_script_pins_the_writer_and_never_uses_a_key(self):
        text = (ROOT / "deployment" / "codex-vm" / "bie-claude-setup").read_text(encoding="utf-8")
        self.assertIn(f'CLAUDE_VERSION="{self.vm_claude.CLAUDE_VERSION}"', text)
        self.assertIn("env -u ANTHROPIC_API_KEY", text)
        self.assertIn("auth login", text)
        self.assertNotIn("--teleport", text)                    # 27 November: teleport cannot bring a Claude app chat
        self.assertIn('"$CONF/chat.key"', text)                 # the copy's key, kept only on the machine
        self.assertIn('chmod 600 "$CONF/chat.key"', text)
        self.assertIn('read -rsp', text)                        # pasted unseen
        self.assertIn('"cleanupPeriodDays"', text)              # the copies are never swept away
        self.assertIn('"hasTrustDialogAccepted"', text)         # a job never stops at the folder question
        self.assertIn("bie-claude-setup", (ROOT / "deployment" / "codex-vm" / "setup.sh").read_text(encoding="utf-8"))


class ChapterJob(WriterBase):
    """Stage chapter (Navin, 28 November 2026, "Option 1 chapter job ka code banaunga"): the chapter's headings one after
    another by the taught chat, one heading per call, his chosen headings never changed, paused at the plan's limit."""

    def setUp(self):
        super().setUp()
        (Path(self.env["CLAUDE_CONFIG_DIR"]) / "BASE_SESSION").write_text("session-taught\n")
        self.out = Path(self.folder.name) / "out"
        self.clock = [1_800_000_000.0]

    def now(self):
        return self.clock[0]

    def turn(self, **more):
        import os
        fake = {k: more.pop(k) for k in list(more) if k.startswith("FAKE_")}
        old = {k: os.environ.get(k) for k in fake}
        os.environ.update(fake)
        try:
            return self.vm_claude.chapter(self.args(videos="", keep="h11-6", **more), binary=str(self.fake),
                                          now=self.now)
        finally:
            for k, v in old.items():
                os.environ.pop(k) if v is None else os.environ.__setitem__(k, v)

    def calls(self):
        return [json.loads(line) for line in Path(self.env["FAKE_LOG"]).read_text().splitlines()]

    def task(self, n=-1):
        args = self.calls()[n]["args"]
        return args[args.index("-p") + 1]

    def script(self):
        return {p["section"]: p for p in json.loads((self.out / "script.json").read_text(encoding="utf-8"))["parts"]}

    def test_the_headings_are_written_one_per_call_in_the_chapters_order(self):
        seen = []
        for _ in range(6):
            summary = self.turn()
            seen.append(summary["status"])
            self.clock[0] += 1800
            if summary["status"] != "paused":
                break
        self.assertEqual(seen, ["paused", "paused", "ok"] if seen[-1] == "ok" else seen[:2] + ["needs_fix"])
        self.assertEqual(summary["rewritten"], ["", "11.6.1", "recap"])          # 11.6 is Navin's choice: kept
        script = self.script()
        self.assertEqual(list(script), ["", "11.6", "11.6.1", "recap"])
        self.assertEqual(script["11.6"], parts()[1])                             # word for word as he chose it
        for number, tag in (("", "0"), ("11.6.1", "11.6.1"), ("recap", "recap")):
            self.assertEqual(script[number]["points"][0]["says"][0], f"Nayi line {tag}.")
        calls = self.calls()
        self.assertEqual(len(calls), 3)                                          # one heading, one copy of the chat
        for call in calls:
            self.assertEqual(call["args"][call["args"].index("--resume") + 1], "session-taught")
            self.assertIn("--fork-session", call["args"])
            self.assertFalse(call["api_key"])
        first, second = self.task(0), self.task(1)
        self.assertTrue(first.startswith("You are the chat Navin taught"))
        self.assertIn('this copy writes heading "" (the opening) only', first)
        self.assertIn("--heading ''", first)
        self.assertIn("Write the script of heading(s)", first)                   # c3's own task, as it was
        self.assertNotIn("were written earlier in this job", first)
        self.assertIn("heading(s) 11.6 are the ones Navin chose: never change them", first)
        self.assertIn("heading 11.6, just after this one, is one Navin chose: end on its opening question", first)
        self.assertNotIn("recap recalls heading", first)                         # nothing before the opening
        self.assertIn('heading(s) "" (the opening) were written earlier in this job', second)
        self.assertIn("--heading 11.6.1", second)
        # after a heading Navin chose, too: the recap recalls it and takes up the question it left open
        self.assertIn("recap recalls heading 11.6, just before it, as it is written there, and its question\n  takes up "
                      "the question 11.6 left open", second)
        self.assertNotIn("just after this one", second)
        self.assertIn("recap recalls heading 11.6.1, just before it", self.task(2))
        self.assertIn("older script", self.task(1))                              # recap is still BIE's older script
        self.assertNotIn("older script", self.task(2))                           # nothing old is left after the last
        self.assertEqual((self.out / "YAADEIN_NEW.md").read_text(encoding="utf-8").count(": seekha"), 3)
        self.assertEqual(summary["usage"], {"input_tokens": 300, "output_tokens": 15})
        self.assertEqual(summary["progress"]["left"], [])
        for name in ("record.json", "SCRIPT.md", "SCRIPT.html", "chapter_map.json", "SUMMARY.json"):
            self.assertTrue((self.out / name).exists(), name)
        self.assertFalse((self.out.parent / "out.work").exists())               # the job's state goes when it is done

    def test_each_call_publishes_what_is_written_so_far(self):
        summary = self.turn()
        self.assertEqual(summary["status"], "paused")
        self.assertEqual(summary["progress"], {"written": [""], "left": ["11.6.1", "recap"], "kept": ["11.6"],
                                               "now": None, "per_window": 4})
        self.assertEqual(summary["resume_at"], self.clock[0])                    # at once: other jobs go first
        self.assertEqual(self.script()[""]["points"][0]["says"][0], "Nayi line 0.")
        self.assertEqual(self.script()["11.6.1"], parts()[2])                    # not yet written: as it was
        self.assertEqual(summary["headings"][""]["turns"], 5)
        self.assertTrue((self.out.parent / "out.work" / "state.json").exists())

    def test_the_plans_limit_pauses_the_job_and_the_same_copy_goes_on(self):
        import time as clock
        reset = int(clock.time()) + 7200
        self.turn()                                                              # the opening
        stopped = self.turn(FAKE_LIMIT="11.6.1", FAKE_RESET=str(reset))
        self.assertEqual(stopped["status"], "paused")
        self.assertEqual(stopped["resume_at"], reset + 180)
        self.assertIn("plan's limit", stopped["waiting_for"])
        self.assertEqual(stopped["progress"]["now"], "11.6.1")
        self.assertEqual(stopped["progress"]["written"], [""])
        went_on = self.turn()
        self.assertEqual(went_on["progress"]["written"], ["", "11.6.1"])
        args = self.calls()[-1]["args"]
        self.assertEqual(args[args.index("--resume") + 1], "fork-11.6.1")        # the copy that stopped, not a new one
        self.assertNotIn("--fork-session", args)
        self.assertTrue(self.task().startswith("The plan's usage limit stopped you part-way"))
        self.assertIn("this copy writes heading 11.6.1 only", self.task())

    def test_the_older_script_is_named_while_any_of_it_is_left(self):
        # only the opening asked for: the other headings stay BIE's older script, so the note on them stays
        self.vm_claude.chapter(self.args(videos="h0", keep="h11-6"), binary=str(self.fake), now=self.now)
        self.assertIn("older script", self.task())

    def test_a_copy_that_touches_another_heading_has_it_put_back(self):
        summary = self.turn(FAKE_TOUCH="11.6")
        self.assertEqual(self.script()["11.6"], parts()[1])
        self.assertEqual(summary["headings"][""]["put_back"], ["11.6"])

    def test_a_heading_left_unwritten_is_tried_again_from_the_script_before_it(self):
        summary = self.turn(FAKE_SKIP="0")
        self.assertEqual(summary["status"], "paused")
        self.assertEqual(summary["progress"]["written"], [])
        self.assertIn("not written", summary["waiting_for"])
        summary = self.turn()
        self.assertEqual(summary["progress"]["written"], [""])
        self.assertTrue(self.calls()[-1]["args"].count("--fork-session"))

    def test_after_its_headings_in_one_window_the_job_waits_for_the_next(self):
        self.turn(per_window=1)
        self.clock[0] += 600
        summary = self.turn(per_window=1)
        self.assertEqual(summary["status"], "paused")
        self.assertEqual(summary["resume_at"], 1_800_000_000.0 + self.vm_claude.WINDOW + 120)
        self.assertIn("window", summary["waiting_for"])
        self.assertEqual(len(self.calls()), 1)                                   # the plan is left for Navin's chats
        self.clock[0] = 1_800_000_000.0 + self.vm_claude.WINDOW + 200
        summary = self.turn(per_window=1)
        self.assertEqual(summary["progress"]["written"], ["", "11.6.1"])

    def test_the_chosen_heading_can_come_from_another_run(self):
        chosen = copy.deepcopy(parts()[1])
        chosen["points"][0]["says"] = ["Navin ki chuni hui line."] + chosen["points"][0]["says"]
        other = Path(self.folder.name) / "chosen"
        other.mkdir()
        (other / "script.json").write_text(json.dumps({"chapter_title": "Ch", "parts": [chosen, parts()[2]]}),
                                           encoding="utf-8")
        self.turn(keep_from=str(other))
        self.assertEqual(self.script()["11.6"], chosen)
        self.assertEqual(self.script()["11.6.1"], parts()[2])                    # only the kept heading is taken from it

    def test_a_kept_heading_must_exist(self):
        summary = self.vm_claude.chapter(self.args(videos="", keep="h11-6,h99"), binary=str(self.fake), now=self.now)
        self.assertEqual(summary["status"], "failed")
        self.assertIn("keep:", summary["error"])
        self.assertFalse(Path(self.env["FAKE_LOG"]).exists())

    def test_the_time_the_plan_opens_again(self):
        from datetime import datetime, timezone
        now = datetime(2026, 11, 28, 10, 0, tzinfo=timezone.utc).timestamp()
        at = lambda text: datetime.fromtimestamp(self.vm_claude.reset_at(text, now) - 180, timezone.utc)
        self.assertEqual(at(f"Claude AI usage limit reached|{int(now) + 3600}"), datetime(2026, 11, 28, 11, 0,
                                                                                          tzinfo=timezone.utc))
        self.assertEqual(at("5-hour limit reached ∙ resets 3pm (UTC)").hour, 15)
        self.assertEqual(at("You've hit your session limit · resets 3:30am (UTC)"),
                         datetime(2026, 11, 29, 3, 30, tzinfo=timezone.utc))                # tomorrow: 3:30 has gone
        self.assertEqual(at("Weekly limit reached · resets Dec 2, 5am (UTC)"),
                         datetime(2026, 12, 2, 5, 0, tzinfo=timezone.utc))
        self.assertEqual(self.vm_claude.reset_at("usage limit reached", now), now + 3600)    # no time: an hour
        self.assertTrue(self.vm_claude.LIMIT.search("Claude AI usage limit reached|1764345600"))
        self.assertFalse(self.vm_claude.LIMIT.search("Prompt is too long"))

    def test_the_chapter_job_is_checked_and_routed(self):
        import codex_vm
        job = {"job": codex_vm.JOB_SCHEMA, "id": "k1-chapter-test", "section": "studio", "stage": "chapter",
               "maker": "claude", "from_run": "https://x/c6", "chapter_map": "https://x/s4", "keep_from": "https://x/c7",
               "keep": "h11-6-2,h11-7-2", "per_window": 4}
        cmd = codex_vm.argv(codex_vm.validate(dict(job)), Path("/tmp/o"))
        self.assertEqual(cmd[3], "chapter")
        self.assertEqual(cmd[cmd.index("--keep") + 1], "h11-6-2,h11-7-2")
        self.assertEqual(cmd[cmd.index("--keep-from") + 1], "https://x/c7")
        self.assertEqual(cmd[cmd.index("--per-window") + 1], "4")
        for bad in (dict(job, maker="codex"), dict(job, per_window=0), dict(job, per_window=13), dict(job, per_window=True),
                    {k: v for k, v in job.items() if k != "keep"}, dict(job, keep_from="http://x"),
                    {k: v for k, v in job.items() if k not in ("from_run", "chapter_map")},
                    dict(job, stage="script", videos="h11-6-3")):
            with self.subTest(bad=str(bad)[-80:]), self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)

    def test_the_runner_runs_a_paused_job_again_when_its_time_comes(self):
        import os
        import time as clock
        from unittest import mock
        import codex_vm
        rep = mock.Mock()
        rep.files.return_value = ["jobs/k1-chapter-test.json"]
        answers = [{"job": "k1-chapter-test", "status": "paused", "resume_at": clock.time() + 3600},
                   {"job": "k1-chapter-test", "status": "ok"}]
        ran = []

        def run_one(rep_, name, python=sys.executable):
            ran.append(name)
            return dict(answers[len(ran) - 1])
        home = Path(self.folder.name) / "home"
        with mock.patch.dict(os.environ, {"BIE_HOME": str(home)}), mock.patch.object(codex_vm, "repo", return_value=rep), \
                mock.patch.object(codex_vm, "run_one", side_effect=run_one), redirect_stdout(io.StringIO()):
            first = codex_vm.poll(update_main=False)
            self.assertEqual([r["status"] for r in first], ["paused"])
            self.assertFalse((home / "done" / "k1-chapter-test").exists())       # not finished: no result yet
            pushed = rep.commit_files.call_args[0][1]
            self.assertEqual(list(pushed), ["progress/k1-chapter-test.json"])
            self.assertEqual(codex_vm.poll(update_main=False), [])                # its time has not come
            (home / "paused" / "k1-chapter-test").write_text(json.dumps({"resume_at": clock.time() - 1}))
            last = codex_vm.poll(update_main=False)
        self.assertEqual([r["status"] for r in last], ["ok"])
        self.assertEqual(len(ran), 2)
        self.assertTrue((home / "done" / "k1-chapter-test").exists())
        self.assertFalse((home / "paused" / "k1-chapter-test").exists())
        self.assertEqual(list(rep.commit_files.call_args[0][1]), ["jobs/k1-chapter-test.result.json"])

    def test_a_resumed_chapter_job_lets_waiting_jobs_go_first(self):
        import os
        import time as clock
        from unittest import mock
        import codex_vm
        rep = mock.Mock()
        rep.files.return_value = ["jobs/k2-chapter.json", "jobs/kk2-picture.json", "jobs/a1-film.json"]
        home = Path(self.folder.name) / "home"
        (home / "paused").mkdir(parents=True)
        (home / "paused" / "k2-chapter").write_text(json.dumps({"resume_at": clock.time() - 1}))
        with mock.patch.dict(os.environ, {"BIE_HOME": str(home)}):
            self.assertEqual(codex_vm.queued(rep), ["jobs/kk2-picture.json", "jobs/a1-film.json", "jobs/k2-chapter.json"])
            (home / "paused" / "k2-chapter").write_text(json.dumps({"resume_at": clock.time() + 3600}))
            self.assertEqual(codex_vm.queued(rep), ["jobs/kk2-picture.json", "jobs/a1-film.json"])


def locked_copy(folder: Path, key: Path, sid: str = "aaaaaaaa-1111-2222-3333-444444444444", lines: int = 3):
    """A locked copy as Claude makes it: the chat's lines, gzip, then openssl AES-256-CBC with PBKDF2."""
    import gzip
    import hashlib
    import subprocess
    text = "".join(json.dumps({"type": "user", "sessionId": sid, "n": n}) + "\n" for n in range(lines))
    path = folder / f"copy-{sid[:4]}-{lines}.enc"
    done = subprocess.run(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-salt", "-pass",
                           f"file:{key}"], input=gzip.compress(text.encode()), capture_output=True, check=True)
    path.write_bytes(done.stdout)
    return path, hashlib.sha256(done.stdout).hexdigest(), text


class WriterCopy(WriterBase):
    """Stage copy (Navin, 27 November 2026, "Raasta 1"): a newer locked copy of the taught chat is installed only when
    it passes its test, the copy before is kept, and job copies beyond five are deleted."""

    def setUp(self):
        super().setUp()
        import os
        self.conf = Path(self.env["CLAUDE_CONFIG_DIR"])
        self.key = self.conf / "chat.key"
        self.key.write_text("k3y-for-tests\n")
        self.project = self.vm_claude.project_dir(self.vm_claude.environment())
        self.project.mkdir(parents=True)
        os.environ["FAKE_FORK_DIR"] = str(self.project)

    def tearDown(self):
        import os
        for name in ("FAKE_FORK_DIR", "FAKE_COPY_TOKENS", "FAKE_COPY_ONLY_1M"):
            os.environ.pop(name, None)
        super().tearDown()

    def copy_args(self, path, sha, tokens=300000):
        from types import SimpleNamespace
        return SimpleNamespace(url=str(path), sha256=sha, tokens=tokens, out=str(Path(self.folder.name) / "cout"))

    def test_a_good_copy_is_installed_and_the_one_before_kept(self):
        old = "bbbbbbbb-1111-2222-3333-444444444444"
        (self.project / f"{old}.jsonl").write_text("old chat\n")
        (self.conf / "BASE_SESSION").write_text(old + "\n")
        path, sha, text = locked_copy(Path(self.folder.name), self.key)
        summary = self.vm_claude.install_copy(self.copy_args(path, sha), binary=str(self.fake))
        self.assertEqual(summary["status"], "ok", summary.get("error"))
        sid = "aaaaaaaa-1111-2222-3333-444444444444"
        self.assertEqual((self.conf / "BASE_SESSION").read_text().strip(), sid)
        self.assertEqual((self.project / f"{sid}.jsonl").read_text(), text)
        kept = list((self.conf / "archive").glob("*.jsonl"))
        self.assertEqual([p.read_text() for p in kept], ["old chat\n"])          # never deleted
        self.assertEqual((self.conf / "MODEL").read_text().strip(), "opus")
        self.assertFalse((self.project / "fork-test.jsonl").exists())            # the test's own copy goes at once
        self.assertEqual(summary["checks"], {"answered": True, "knows_the_gold": True, "memory_whole": True})
        published = (Path(self.folder.name) / "cout" / "SUMMARY.json").read_text()
        self.assertNotIn("bilkul passed", published)                            # the chat's words stay on the machine
        self.assertIn("bilkul passed", (self.conf / "copy-test.txt").read_text())
        call = self.call()
        self.assertEqual(call["args"][call["args"].index("--resume") + 1], sid)
        self.assertIn("--fork-session", call["args"])
        self.assertFalse(call["api_key"])

    def test_a_copy_whose_memory_is_not_whole_is_refused_and_the_old_one_comes_back(self):
        import os
        old = "bbbbbbbb-1111-2222-3333-444444444444"
        (self.project / f"{old}.jsonl").write_text("old chat\n")
        (self.conf / "BASE_SESSION").write_text(old + "\n")
        os.environ["FAKE_COPY_TOKENS"] = "150000"                                 # a summary, not the whole memory
        path, sha, _ = locked_copy(Path(self.folder.name), self.key)
        summary = self.vm_claude.install_copy(self.copy_args(path, sha, tokens=320000), binary=str(self.fake))
        self.assertEqual(summary["status"], "failed")
        self.assertIn("memory_whole", summary["error"])
        self.assertTrue(summary["restored"])
        self.assertEqual((self.conf / "BASE_SESSION").read_text().strip(), old)
        self.assertEqual((self.project / f"{old}.jsonl").read_text(), "old chat\n")
        self.assertFalse((self.project / "aaaaaaaa-1111-2222-3333-444444444444.jsonl").exists())
        self.assertFalse((self.conf / "MODEL").exists())

    def test_only_the_bigger_window_holds_it_then_that_setting_stays(self):
        import os
        os.environ["FAKE_COPY_ONLY_1M"] = "1"
        path, sha, _ = locked_copy(Path(self.folder.name), self.key)
        summary = self.vm_claude.install_copy(self.copy_args(path, sha), binary=str(self.fake))
        self.assertEqual(summary["status"], "ok", summary.get("error"))
        self.assertEqual([t["model"] for t in summary["tries"]], ["opus", "opus[1m]"])
        self.assertEqual((self.conf / "MODEL").read_text().strip(), "opus[1m]")
        self.assertEqual(self.vm_claude.model_of(self.vm_claude.environment()), "opus[1m]")

    def test_a_copy_that_is_not_the_named_one_changes_nothing(self):
        path, sha, _ = locked_copy(Path(self.folder.name), self.key)
        summary = self.vm_claude.install_copy(self.copy_args(path, "0" * 64), binary=str(self.fake))
        self.assertEqual(summary["status"], "failed")
        self.assertIn("sha256", summary["error"])
        self.assertFalse((self.conf / "BASE_SESSION").exists())
        self.assertFalse(Path(self.env["FAKE_LOG"]).exists())                   # Claude never asked
        self.key.write_text("another key\n")
        summary = self.vm_claude.install_copy(self.copy_args(path, sha), binary=str(self.fake))
        self.assertIn("did not unlock", summary["error"])

    def test_a_wrong_key_whose_padding_happens_to_pass_still_does_not_unlock(self):
        # PR #293's CI, 3 December 2026: about one wrong key in 256 leaves valid CBC padding, openssl exits 0 with noise
        from types import SimpleNamespace
        noise = SimpleNamespace(returncode=0, stdout=b"%D\x91 not a copy", stderr=b"")
        with self.assertRaises(SystemExit) as caught:
            self.vm_claude.unlock(b"locked", self.key, run=lambda *a, **k: noise)
        self.assertIn("did not unlock", str(caught.exception))
        failed = SimpleNamespace(returncode=1, stdout=b"", stderr=b"bad decrypt")
        with self.assertRaises(SystemExit) as caught:
            self.vm_claude.unlock(b"locked", self.key, run=lambda *a, **k: failed)
        self.assertIn("did not unlock", str(caught.exception))

    def test_job_copies_beyond_five_are_deleted_never_the_copy_in_use(self):
        import os
        import time
        base = "aaaaaaaa-1111-2222-3333-444444444444"
        (self.conf / "BASE_SESSION").write_text(base + "\n")
        (self.project / f"{base}.jsonl").write_text("chat\n")
        now = time.time()
        for n in range(8):
            fork = self.project / f"fork-{n}.jsonl"
            fork.write_text("{}")
            os.utime(fork, (now - 100 + n, now - 100 + n))
        (self.project / "fork-0").mkdir()
        gone = self.vm_claude.prune_forks(self.vm_claude.environment())
        self.assertEqual(sorted(gone), ["fork-0", "fork-1", "fork-2"])
        left = sorted(p.stem for p in self.project.glob("*.jsonl"))
        self.assertEqual(left, [base] + [f"fork-{n}" for n in range(3, 8)])
        self.assertFalse((self.project / "fork-0").exists())

    def test_the_copy_job_is_checked_and_routed(self):
        import codex_vm
        sha = "a" * 64
        job = codex_vm.validate({"job": codex_vm.JOB_SCHEMA, "id": "b1-writer-copy", "section": "studio", "stage": "copy",
                                 "maker": "claude", "url": codex_vm.COPY_URL + "writer-chat-1/chat.enc", "sha256": sha,
                                 "tokens": 320000})
        cmd = codex_vm.argv(job, Path("/tmp/o"))
        self.assertEqual(cmd[3], "copy")
        self.assertEqual(cmd[cmd.index("--sha256") + 1], sha)
        self.assertEqual(cmd[cmd.index("--tokens") + 1], "320000")
        for bad in ({"url": "https://example.com/chat.enc", "sha256": sha},          # only this repository's files
                    {"url": codex_vm.COPY_URL + "x/chat.enc", "sha256": "xyz"},
                    {"url": codex_vm.COPY_URL + "x/chat.enc", "sha256": sha, "maker": "codex"}):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(dict({"job": codex_vm.JOB_SCHEMA, "id": "b2-bad-copy", "section": "studio",
                                        "stage": "copy", "maker": "claude"}, **bad))
        with self.assertRaises(codex_vm.JobError):                                   # url belongs to the copy job only
            codex_vm.validate({"job": codex_vm.JOB_SCHEMA, "id": "c9-bad", "section": "studio", "stage": "script",
                               "maker": "claude", "from_run": "https://x/r", "url": codex_vm.COPY_URL + "a"})

    # the slim copy for a test (Navin, 19 December 2026: "Haan, test karo", then his security yes "Haan, karo")
    def chat_lines(self, sid):
        long_file = "x" * 9000
        return [{"type": "user", "sessionId": sid, "uuid": "u1", "message": {"role": "user", "content": "Navin: " + "s" * 5000}},
                {"type": "assistant", "sessionId": sid, "uuid": "a1", "message": {"role": "assistant", "content": [
                    {"type": "text", "text": "Claude ka jawab " + "r" * 5000},
                    {"type": "tool_use", "id": "t1", "name": "Write", "input": {"file_path": "/w/s.json", "content": "w" * 6000}}]}},
                {"type": "user", "sessionId": sid, "uuid": "u2", "message": {"role": "user", "content": [
                    {"type": "tool_result", "tool_use_id": "t1", "content": long_file},
                    {"type": "tool_result", "tool_use_id": "t2", "content": [{"type": "text", "text": long_file},
                                                                            {"type": "image", "source": {"data": "Zm9v"}}]}]},
                 "toolUseResult": {"file": {"content": long_file, "numLines": 3}}},
                {"type": "summary", "summary": "kept as it is"}]

    def test_the_slim_copy_keeps_every_word_and_cuts_only_tool_outputs(self):
        sid = "aaaaaaaa-1111-2222-3333-444444444444"
        text = "\n".join(json.dumps(x) for x in self.chat_lines(sid)) + "\n"
        slim, counts = self.vm_claude.slim_copy(text, "cccccccc-1111-2222-3333-444444444444", keep=2000)
        lines = [json.loads(x) for x in slim.splitlines()]
        self.assertEqual(len(lines), 4)
        self.assertEqual({x.get("sessionId") for x in lines if "sessionId" in x}, {"cccccccc-1111-2222-3333-444444444444"})
        before = self.chat_lines(sid)
        self.assertEqual(lines[0]["message"], before[0]["message"])             # Navin's words as they are
        self.assertEqual(lines[1]["message"], before[1]["message"])             # the chat's reply and its tool call too
        self.assertEqual(lines[3], before[3])
        results = lines[2]["message"]["content"]
        self.assertTrue(results[0]["content"].startswith("x" * 2000))
        self.assertIn("slim copy: 7000 more characters", results[0]["content"])
        self.assertLess(len(results[0]["content"]), 2200)
        self.assertEqual(results[1]["content"][1], {"type": "text", "text": "[slim copy: a picture left out]"})
        self.assertLess(len(lines[2]["toolUseResult"]["file"]["content"]), 2200)
        self.assertEqual(lines[2]["toolUseResult"]["file"]["numLines"], 3)
        self.assertEqual((counts["tool_outputs_cut"], counts["pictures_left_out"], counts["lines"]), (2, 1, 4))
        self.assertLess(counts["characters_after"], counts["characters_before"])

    def test_the_slim_copy_sits_beside_the_copy_in_use_which_is_never_touched(self):
        base = "aaaaaaaa-1111-2222-3333-444444444444"
        whole = "\n".join(json.dumps(x) for x in self.chat_lines(base)) + "\n"
        (self.project / f"{base}.jsonl").write_text(whole)
        (self.conf / "BASE_SESSION").write_text(base + "\n")
        (self.conf / "MODEL").write_text("opus\n")
        from types import SimpleNamespace
        new_id = "dddddddd-1111-2222-3333-444444444444"
        args = SimpleNamespace(out=str(Path(self.folder.name) / "sout"), slim=True)
        summary = self.vm_claude.install_slim(args, binary=str(self.fake), new_id=lambda: new_id)
        self.assertEqual(summary["status"], "ok", summary.get("error"))
        self.assertEqual((self.conf / "BASE_SESSION").read_text().strip(), base)        # the copy in use: unchanged
        self.assertEqual((self.project / f"{base}.jsonl").read_text(), whole)
        self.assertEqual((self.conf / "SLIM_SESSION").read_text().strip(), new_id)
        self.assertTrue((self.project / f"{new_id}.jsonl").exists())
        self.assertEqual(summary["checks"], {"answered": True, "knows_the_gold": True, "smaller": True})
        published = (Path(self.folder.name) / "sout" / "SUMMARY.json").read_text()
        for words in ("bilkul passed", "Navin: sss", "Claude ka jawab"):
            self.assertNotIn(words, published)                                      # only numbers leave the machine
        call = self.call()
        self.assertEqual(call["args"][call["args"].index("--resume") + 1], new_id)
        self.assertIn("--fork-session", call["args"])
        self.assertEqual(sorted(self.vm_claude.prune_forks(self.vm_claude.environment(), keep=0)), [])  # both kept
        # a script job forks the slim copy only when it asks; every other job keeps the copy in use
        summary = self.vm_claude.script(self.args(memory="slim"), binary=str(self.fake))
        self.assertEqual(summary["memory"], "slim")
        self.assertEqual(self.call()["args"][self.call()["args"].index("--resume") + 1], new_id)
        summary = self.vm_claude.script(self.args(), binary=str(self.fake))
        self.assertEqual(summary["memory"], "whole")
        self.assertEqual(self.call()["args"][self.call()["args"].index("--resume") + 1], base)

    def test_a_slim_copy_that_fails_its_test_is_removed_and_the_one_before_comes_back(self):
        import os
        base = "aaaaaaaa-1111-2222-3333-444444444444"
        (self.project / f"{base}.jsonl").write_text("\n".join(json.dumps(x) for x in self.chat_lines(base)) + "\n")
        (self.conf / "BASE_SESSION").write_text(base + "\n")
        old = "eeeeeeee-1111-2222-3333-444444444444"
        (self.project / f"{old}.jsonl").write_text("old slim\n")
        (self.conf / "SLIM_SESSION").write_text(old + "\n")
        os.environ["FAKE_COPY_ONLY_1M"] = "1"                                   # the slim copy's test answers with an error
        from types import SimpleNamespace
        args = SimpleNamespace(out=str(Path(self.folder.name) / "sout"), slim=True)
        summary = self.vm_claude.install_slim(args, binary=str(self.fake), new_id=lambda: "ffffffff-1111-2222-3333-444444444444")
        self.assertEqual(summary["status"], "failed")
        self.assertIn("answered", summary["error"])
        self.assertEqual((self.conf / "SLIM_SESSION").read_text().strip(), old)
        self.assertEqual((self.project / f"{old}.jsonl").read_text(), "old slim\n")
        self.assertFalse((self.project / "ffffffff-1111-2222-3333-444444444444.jsonl").exists())
        self.assertEqual((self.conf / "BASE_SESSION").read_text().strip(), base)

    def test_without_a_copy_in_use_no_slim_copy_is_made_and_a_slim_job_stops(self):
        from types import SimpleNamespace
        summary = self.vm_claude.install_slim(SimpleNamespace(out=str(Path(self.folder.name) / "sout"), slim=True),
                                              binary=str(self.fake))
        self.assertIn("no copy of the taught chat", summary["error"])
        self.assertFalse((self.conf / "SLIM_SESSION").exists())
        summary = self.vm_claude.script(self.args(memory="slim"), binary=str(self.fake))
        self.assertEqual(summary["status"], "failed")
        self.assertIn("no slim copy", summary["error"])

    def test_the_slim_and_memory_fields_are_checked_and_routed(self):
        import codex_vm
        job = codex_vm.validate({"job": codex_vm.JOB_SCHEMA, "id": "m1-slim-copy", "section": "studio", "stage": "copy",
                                 "maker": "claude", "slim": True})
        cmd = codex_vm.argv(job, Path("/tmp/o"))
        self.assertEqual(cmd[3], "copy")
        self.assertIn("--slim", cmd)
        self.assertNotIn("--url", cmd)
        job = codex_vm.validate({"job": codex_vm.JOB_SCHEMA, "id": "m2-slim-script", "section": "studio", "stage": "script",
                                 "maker": "claude", "from_run": "https://x/r", "videos": "h11-7-1", "memory": "slim"})
        cmd = codex_vm.argv(job, Path("/tmp/o"))
        self.assertEqual(cmd[cmd.index("--memory") + 1], "slim")
        base = {"job": codex_vm.JOB_SCHEMA, "id": "m3-bad", "section": "studio", "maker": "claude"}
        for bad in ({"stage": "copy", "slim": True, "url": codex_vm.COPY_URL + "a/chat.enc", "sha256": "a" * 64},
                    {"stage": "copy", "slim": "yes"},
                    {"stage": "script", "from_run": "https://x/r", "slim": True},
                    {"stage": "script", "from_run": "https://x/r", "memory": "half"},
                    {"stage": "script", "from_run": "https://x/r", "memory": "slim", "fresh": True},
                    {"stage": "tags", "from_run": "https://x/r", "memory": "slim"}):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(dict(base, **bad))


class SelfCheckS10(unittest.TestCase):
    def test_the_self_check_lists_the_book_figure_lines(self):
        now = copy.deepcopy(parts())
        now[1]["points"][0]["says"].append("Ab Figure 11.5 dekho; uspar likha hai PS I.")
        result = script_writer_check.check({"parts": now}, chapter(), "11.6")
        self.assertEqual(len(result["book_figure"]), 1)
        self.assertEqual(result["book_figure"][0]["why"], ["book figure", "printed label"])
        self.assertNotIn("Figure 11.5", " ".join(result["problems"]))           # advice, never a problem
