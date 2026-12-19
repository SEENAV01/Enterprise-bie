"""Stage khel of the Claude maker (tools/vm_claude_khel.py): the heading's inputs, what the maker may run, and the whole
run (plan, BIE's check, world, page, play, review, publish) with the maker and the machine's heavy tools faked. The
maker's files here are Claude's demo of 11.6 as the maker would write them (the form without its world, the world plan)."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)

import vm_claude_khel  # noqa: E402

FIX = ROOT / "tests" / "fixtures" / "khel"
FORM = json.loads((FIX / "demo-11.6" / "khel.json").read_text(encoding="utf-8"))
PLAN = json.loads((FIX / "world-11.6" / "plan.json").read_text(encoding="utf-8"))
FILM = json.loads((FIX / "world-11.6" / "film-map.json").read_text(encoding="utf-8"))
BOOK = ("In photosystem II the reaction centre chlorophyll a absorbs 680 nm wavelength of red light causing electrons to "
        "become excited and jump into an orbit farther from the atomic nucleus.")


def script() -> dict:
    point = lambda i, s, t: {"id": i, "kind": "explain", "lines": [{"roman": s}], "teaches": [t]}   # noqa: E731
    return {"chapter_title": "11. Photosynthesis", "parts": [
        {"section": "11.5", "title": "Before", "points": [point("a", "Pehle ki baat.", "i0")]},
        {"section": "11.6", "title": "THE ELECTRON TRANSPORT", "points": [point("b", "PS II roshni leta hai.", "i1")]},
        {"section": "11.6.1", "title": "Splitting of Water", "points": [point("c", "Paani tootta hai.", "i2")]},
        {"section": "11.7", "title": "After", "points": [point("d", "Baad ki baat.", "i3")]}]}


def chapter() -> dict:
    # the book's sentences the demo quotes stand in for the chapter's text here (the real check reads the whole chapter)
    quoted = [L["en"] for L in FORM["lines"].values() if L.get("book")] + \
        [q["p"].replace("____", q["o"][q["a"]]) for q in FORM["challenge"] if q.get("t") == "blank"]
    return {"items": {"i0": {"content": "Earlier text."}, "i1": {"content": BOOK}, "i2": {"content": "Water is split. " + " ".join(quoted)},
                      "i3": {"content": "Later text."}}}


class Inputs(unittest.TestCase):
    def test_a_heading_brings_its_sub_headings_and_only_its_book(self):
        parts = vm_claude_khel.heading_parts(script(), "11.6")
        self.assertEqual([p["section"] for p in parts], ["11.6", "11.6.1"])
        lines = vm_claude_khel.lines_of(parts)
        self.assertIn("## 11.6.1 Splitting of Water", lines)
        self.assertNotIn("Baad ki baat", lines)
        book_md, book_txt = vm_claude_khel.book_of(parts, chapter())
        self.assertIn("[i1] " + BOOK, book_md)
        self.assertNotIn("Earlier", book_md)
        self.assertIn("Later text.", book_txt)              # the whole chapter, for the book-line check

    def test_a_brain_made_film_gets_a_map_from_its_own_records(self):
        # job kf1 (11.7.2b, 13 December 2026): a film the brain made itself publishes no maps.json
        film = {"shots": [{"id": "S1", "visual": {"type": "cutaway"}, "sentences": [{"pins": [{"label": "active site", "at": [53, 46]}]}]},
                          {"id": "S5", "visual": {"type": "cutaway", "same_as": "S1"}, "sentences": []}]}
        pictures = {"shots": {"S1": "stroma-rubisco"}}
        placed = {"S5": {"parts": {"rubisco": {"inside": [[62, 40], [78, 58]], "box": [48, 5, 94, 90]}}}}
        maps = vm_claude_khel.film_maps(film, pictures, placed, ["stroma-rubisco", "patti-hawa"])
        w = maps["worlds"]["stroma-rubisco"]
        self.assertEqual(w["picture"], "stroma-rubisco")
        self.assertEqual(w["at"], {"rubisco": [70.0, 49.0], "active site": [53, 46]})
        self.assertEqual(maps["worlds"]["patti-hawa"]["at"], {})

    def test_the_maker_runs_only_the_check_and_never_sees_the_demo(self):
        cmd = vm_claude_khel.command("task", Path("/w"), binary="claude", python="/py", env={"CLAUDE_CONFIG_DIR": "/c"})
        allowed = cmd[cmd.index("--allowedTools") + 1:cmd.index("--disallowedTools")]
        self.assertEqual([a for a in allowed if a.startswith("Bash")], ["Bash(/py tools/khel_check.py *)"])
        refused = cmd[cmd.index("--disallowedTools") + 1:]
        for rel in vm_claude_khel.HOLD:
            self.assertIn(f"Read(/{ROOT / rel}/**)", refused)
        for secret in ("/c", "/etc", "/root"):
            self.assertIn(f"Read(/{secret}/**)", refused)
        self.assertEqual(cmd[cmd.index("--output-format") + 1], "stream-json")   # the turns come back as a turn log
        self.assertIn("--verbose", cmd)


class TheJob(unittest.TestCase):
    def test_the_job_form(self):
        import codex_vm
        good = {"job": codex_vm.JOB_SCHEMA, "id": "kh1-khel-116", "section": "studio", "stage": "khel", "maker": "claude",
                "from_run": "https://example.org/run", "film_from": "https://example.org/film", "videos": "h11-6",
                "course": "NCERT Biology XI"}
        self.assertEqual(codex_vm.validate(good)["stage"], "khel")
        for bad in (dict(good, maker="codex"), {k: v for k, v in good.items() if k != "film_from"},
                    {k: v for k, v in good.items() if k != "from_run"}, dict(good, videos="h11-6,h11-7"),
                    dict(good, videos="h11-6-3a")):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)
        cmd = codex_vm.argv(codex_vm.validate(good), Path("/tmp/out"), python="py")
        self.assertEqual(cmd[2:4], [str(ROOT / "tools" / "vm_claude.py"), "khel"])
        self.assertEqual(cmd[cmd.index("--film-from") + 1], "https://example.org/film")
        self.assertEqual(cmd[cmd.index("--videos") + 1], "h11-6")
        self.assertEqual(vm_claude_khel.heading_number("h11-6"), "11.6")
        self.assertEqual(vm_claude_khel.heading_number("11.6.3"), "11.6.3")


class Language(unittest.TestCase):
    """The language step: the maker writes each line's English; BIE's helper calls write its Hinglish and Devanagari."""

    def test_hinglish_and_devanagari_are_written_from_the_english(self):
        import re
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            form = json.loads(json.dumps(FORM))
            for L in form["lines"].values():
                L.pop("hi", None)
                L.pop("dev", None)
            (work / "khel.json").write_text(json.dumps(form, ensure_ascii=False), encoding="utf-8")
            calls = []

            def call(task):                          # the helper: writes every line it is given
                calls.append(task)
                inp = Path(re.search(r"(\S+in-\d+\.json) holds", task).group(1))
                out = Path(re.search(r"save them as JSON in (\S+out-\d+\.json)", task).group(1))
                got = json.loads(inp.read_text(encoding="utf-8"))
                out.write_text(json.dumps({k: {"hi": "Hinglish " + k, "dev": "देवनागरी"} for k in got}, ensure_ascii=False),
                               encoding="utf-8")
                return {"result": "ok"}

            rep = vm_claude_khel.boli(work, call)
            self.assertEqual(rep["written"], len(form["lines"]))
            self.assertEqual(len(calls), -(-len(form["lines"]) // vm_claude_khel.BOLI_CHUNK))
            made = json.loads((work / "khel.json").read_text(encoding="utf-8"))
            self.assertTrue(all(L["hi"] and L["dev"] for L in made["lines"].values()))
            self.assertEqual(vm_claude_khel.boli(work, call), {"lines": 0})           # nothing new: no call
            lid = next(iter(made["lines"]))
            made["lines"][lid]["en"] += " Again."                                  # the review rewrote one line
            (work / "khel.json").write_text(json.dumps(made, ensure_ascii=False), encoding="utf-8")
            calls.clear()
            self.assertEqual(vm_claude_khel.boli(work, call)["written"], 1)
            self.assertEqual(len(calls), 1)

    def test_the_maker_writes_english_and_checks_it_alone(self):
        self.assertIn("--en-only", vm_claude_khel.PLAN)
        self.assertIn('leave out\n"hi" and "dev"', vm_claude_khel.PLAN)
        cmd = vm_claude_khel.command("t", Path("/w"), binary="claude", python="/py", env={"CLAUDE_CONFIG_DIR": "/c"},
                                     effort=vm_claude_khel.BOLI_EFFORT)
        self.assertEqual(cmd[cmd.index("--effort") + 1], "medium")


class TheGamesOwnFacts(unittest.TestCase):
    def test_publish_writes_naya_md(self):
        # Navin, 14 December 2026: the game's own facts go to the heading's script record and its notes
        import gzip
        form = json.loads(gzip.decompress((ROOT / "tests" / "fixtures" / "passed_outputs" / "khel" / "kh6-118.json.gz")
                                          .read_bytes()))["form"]
        wheat = next(k for k in form["lines"] if k.startswith("x_c4_wheat"))
        form["lines"][wheat]["naya"] = True
        with tempfile.TemporaryDirectory() as t:
            work, out = Path(t) / "work", Path(t) / "out"
            work.mkdir()
            out.mkdir()
            (work / "KHEL.form.json").write_text(json.dumps(form), encoding="utf-8")
            done = vm_claude_khel.publish(work, out)
            self.assertIn("NAYA.md", done)
            text = (out / "NAYA.md").read_text(encoding="utf-8")
            self.assertIn(wheat, text)
            self.assertIn("cool season", text)


class Stage(unittest.TestCase):
    def test_plan_check_world_page_play_review_and_publish(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir, film_dir, out = tmp / "run", tmp / "film", tmp / "out"
            run_dir.mkdir()
            (run_dir / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
            (run_dir / "script.json").write_text(json.dumps(script()), encoding="utf-8")
            (film_dir / "pictures").mkdir(parents=True)
            (film_dir / "maps.json").write_text(json.dumps({"worlds": {FILM["name"]: FILM}}), encoding="utf-8")
            from PIL import Image
            Image.open(FIX / "demo-11.6" / "pics" / "thylakoid.webp").convert("RGB").save(
                film_dir / "pictures" / (FILM["picture"] + ".jpg"))
            (film_dir / "made.json").write_text(json.dumps({"pictures": [FILM["picture"]]}), encoding="utf-8")
            (film_dir / "lines.md").write_text("1. a line\n", encoding="utf-8")
            steps, played = [], []

            def fake_run(cmd, **kw):
                cmd = [str(c) for c in cmd]
                joined = " ".join(cmd)
                work = out / "work"
                if cmd[0] == "claude":
                    task = cmd[2]
                    if "Make the revision game" in task:
                        steps.append("plan")
                        self.assertIn("## 11.6.1", (work / "lines.md").read_text(encoding="utf-8"))
                        self.assertTrue((work / "film" / "pictures" / (FILM["picture"] + ".jpg")).exists())
                        form = {k: v for k, v in FORM.items() if k != "world"}
                        (work / "khel.json").write_text(json.dumps(form, ensure_ascii=False), encoding="utf-8")
                        (work / "world-plan.json").write_text(json.dumps(PLAN, ensure_ascii=False), encoding="utf-8")
                        (work / "notes.md").write_text("the process", encoding="utf-8")
                    elif "Step 2 of 2" in task:
                        steps.append("review")
                        self.assertTrue((work / "play" / "report.json").exists())
                        # the eye's findings on things are kept from the review, the rest of its report is not
                        for folder in ("play", "play-tablet"):
                            seen = json.loads((work / folder / "report.json").read_text(encoding="utf-8"))
                            self.assertNotIn("things", seen["eye"])
                            self.assertIn("covering", seen["eye"])
                        self.assertFalse(list(work.rglob("eye-first.json")))
                        (work / "review.md").write_text("r1_05: the bubble covered PQ; moved the view", encoding="utf-8")
                    else:
                        steps.append("fix")
                    events = [{"type": "assistant", "message": {"id": "m1", "usage": {"input_tokens": 7, "cache_read_input_tokens": 3},
                                                                "content": [{"type": "tool_use", "name": "Bash", "input": {
                                                                    "command": "py tools/khel_check.py --form x"}}]}},
                              {"type": "result", "result": "ok", "session_id": "s1",
                               "usage": {"input_tokens": 10, "output_tokens": 5}}]
                    return SimpleNamespace(returncode=0, stdout="\n".join(json.dumps(e) for e in events), stderr="")
                if "khel_check.py" in joined or "--world-only" in joined:      # BIE's own check and world: for real
                    return subprocess.run(cmd, **{k: v for k, v in kw.items() if k in ("capture_output", "text", "timeout", "cwd")})
                if "khel_build.py" in joined:                                  # the page with voices: faked (no Kokoro here)
                    Path(cmd[cmd.index("--out") + 1]).write_text("<html>game</html>", encoding="utf-8")
                    return SimpleNamespace(returncode=0, stdout=json.dumps({"page": "KHEL.html", "voiced": 94}), stderr="")
                if "khel_play.py" in joined:                                   # the play-tester: faked
                    folder = Path(cmd[cmd.index("--out") + 1])
                    folder.mkdir(parents=True, exist_ok=True)
                    Image.new("RGB", (84, 39)).save(folder / "r1_01_light.png")
                    things = [["hidden", f"pad ps2 ({len(played)})", "bubble", ["r1_01"], 1]]
                    (folder / "report.json").write_text(json.dumps({"ok": True, "stuck": [], "missing": [], "errors": [],
                                                                    "seconds": {"1": 9},
                                                                    "eye": {"covering": [], "cut": [], "weak": [],
                                                                            "things": things}}), encoding="utf-8")
                    played.append(folder.name)
                    return SimpleNamespace(returncode=0, stdout="{}", stderr="")
                raise AssertionError(f"unexpected command: {joined[:200]}")

            args = SimpleNamespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="11.6", film_from=str(film_dir),
                                   course="NCERT Biology XI")
            summary = vm_claude_khel.run_khel(args, run=fake_run, binary="claude", python="")
            self.assertEqual(summary["status"], "ok", summary.get("error"))
            self.assertEqual(steps, ["plan", "review"])
            plan = next(s for s in summary["steps"] if s["step"] == "plan")
            self.assertEqual((plan["turn_log"]["calls"], plan["turn_log"]["checks"]), (1, 1))   # each step's turns, no words
            self.assertEqual(sorted(played), ["play", "play", "play-tablet", "play-tablet"])   # both sizes at once
            self.assertTrue((out / "work" / "play" / "sheet-01.jpg").exists())
            self.assertEqual(summary["check"], {"after_plan": 0, "problems": [], "after_review": 0})
            self.assertIn("stand-in", json.dumps(json.loads((out / "KHEL.world.json").read_text(encoding="utf-8"))))
            for name in ("KHEL.html", "khel.json", "world-plan.json", "review.md", "notes.md", "KHEL.form.json",
                         "play/report.json", "play/r1_01_light.jpg", "SUMMARY.json"):
                self.assertTrue((out / name).exists(), name)
            built = json.loads((out / "KHEL.form.json").read_text(encoding="utf-8"))
            self.assertEqual(built["world"]["places"]["ps2"]["name"], "PS II")
            first = json.loads((out / "eye-first.json").read_text(encoding="utf-8"))   # the first play's, not the second's
            self.assertEqual(sorted(first), ["play", "play-tablet"])
            self.assertTrue(all("(0)" in f["things"][0][1] or "(1)" in f["things"][0][1] for f in first.values()))
            self.assertEqual(summary["eye 1"], {"things": 1, "by_rule": {"hidden": 1}, "tablet_things": 1})
            self.assertIn("things", json.loads((out / "play" / "report.json").read_text(encoding="utf-8"))["eye"])

    def test_files_with_problems_are_not_built(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir, film_dir, out = tmp / "run", tmp / "film", tmp / "out"
            run_dir.mkdir()
            (run_dir / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
            (run_dir / "script.json").write_text(json.dumps(script()), encoding="utf-8")
            (film_dir / "pictures").mkdir(parents=True)
            (film_dir / "maps.json").write_text(json.dumps({"worlds": {FILM["name"]: FILM}}), encoding="utf-8")
            shutil.copy(FIX / "demo-11.6" / "pics" / "thylakoid.webp", film_dir / "pictures" / "x.webp")
            asked = []

            def fake_run(cmd, **kw):
                cmd = [str(c) for c in cmd]
                if cmd[0] == "claude":
                    asked.append(cmd[2][:40])
                    work = out / "work"
                    (work / "khel.json").write_text(json.dumps({"schema": "bie.khel/1"}), encoding="utf-8")
                    (work / "world-plan.json").write_text(json.dumps(dict(PLAN, film_world="Nowhere")), encoding="utf-8")
                    return SimpleNamespace(returncode=0, stdout=json.dumps({"result": "ok", "session_id": "s1"}), stderr="")
                if "khel_check.py" in " ".join(cmd):
                    return subprocess.run(cmd, **{k: v for k, v in kw.items() if k in ("capture_output", "text", "timeout", "cwd")})
                raise AssertionError("nothing is built from files with problems")

            args = SimpleNamespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="11.6", film_from=str(film_dir),
                                   course="")
            summary = vm_claude_khel.run_khel(args, run=fake_run, binary="claude", python="")
            self.assertEqual(summary["status"], "needs_fix")
            self.assertEqual(len(asked), 2)                                  # the plan, and one round of fixing
            self.assertIn("film_world 'Nowhere'", (out / "check.txt").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
