"""Stage film of the Claude maker (Navin, 2 December 2026, 22:47: "yess for the claude film step"): Claude plans and
directs, BIE draws through Codex, builds and plays; Claude reviews. Offline: Claude, Codex, the build and the browser are
stand-ins; what is checked is the order of the steps, what Claude may do, what is held back and what is published."""
import argparse
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import codex_vm  # noqa: E402
import vm_claude_film  # noqa: E402
from bie.brain import bolo_kosh  # noqa: E402
from tests.test_studio_naksha import chapter  # noqa: E402
from tests.test_studio_script import parts  # noqa: E402


def job(**extra):
    base = {"job": codex_vm.JOB_SCHEMA, "id": "film-test", "section": "studio", "stage": "film", "maker": "claude",
            "from_run": "https://example.org/run", "videos": "h11-6"}
    base.update(extra)
    return base


class Job(unittest.TestCase):
    def test_a_film_job_is_the_claude_makers_with_one_film_from_a_script_run(self):
        out = codex_vm.validate(job())
        self.assertEqual(out["stage"], "film")
        cmd = codex_vm.argv(out, Path("/tmp/out"), python="py")
        self.assertEqual(cmd[2:4], [str(ROOT / "tools" / "vm_claude.py"), "film"])
        self.assertIn("--from-run", cmd)
        self.assertIn("h11-6", cmd)
        self.assertEqual(cmd[cmd.index("--brain") + 1], "claude")
        codex = codex_vm.argv(codex_vm.validate(job(maker="codex")), Path("/tmp/out"), python="py")
        self.assertEqual(codex[2:4], [str(ROOT / "tools" / "vm_claude.py"), "film"])     # the same stage, Codex its brain
        self.assertEqual(codex[codex.index("--brain") + 1], "codex")
        for bad in (job(maker="google"), job(videos="h11-6,h11-6-1"), job(from_run="")):
            bad = {k: v for k, v in bad.items() if v != ""}
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)


class Permissions(unittest.TestCase):
    def test_claude_may_read_the_repository_write_its_work_folder_and_run_only_the_film_check(self):
        env = {"CLAUDE_CONFIG_DIR": "/var/lib/bie/claude", "BIE_HOME": "/var/lib/bie"}
        work = Path("/var/lib/bie/out/work")
        hold = vm_claude_film.held("h11-6-3a")
        cmd = vm_claude_film.command("task", work, binary="claude", python="py", env=env, hold=hold)
        allowed = cmd[cmd.index("--allowedTools") + 1:cmd.index("--disallowedTools")]
        self.assertIn("Bash(py tools/film_check.py *)", allowed)
        self.assertFalse([a for a in allowed if a.startswith("Bash(") and "film_check" not in a])
        self.assertIn(f"Write(/{work}/**)", allowed)
        refused = cmd[cmd.index("--disallowedTools") + 1:]
        for secret in ("/var/lib/bie/claude", "/var/lib/bie/codex", "/var/lib/bie/deploy_key", "/etc", "/root"):
            self.assertIn(f"Read(/{secret}/**)", refused)
        golden = ROOT / "bie" / "brain" / "namuna_film" / "11.6.3a"
        self.assertIn(f"Read(/{golden}/**)", refused)                      # the golden film of the same heading
        self.assertIn(f"Read(/{ROOT / '.claude/skills/bie-scene-planner/references/vyakaran.md'})", refused)
        self.assertNotIn("--resume", cmd)
        self.assertEqual(cmd[cmd.index("--output-format") + 1], "stream-json")   # the turns come back as a turn log
        self.assertIn("--verbose", cmd)
        later = vm_claude_film.command("task", work, binary="claude", python="py", env=env, session="s1")
        self.assertEqual(later[-2:], ["--resume", "s1"])                   # the later steps go on in the same session
        self.assertEqual(vm_claude_film.held("h11-6-3b"), [])               # no golden film there: nothing held


class CodeRunsTheCheck(unittest.TestCase):
    """Option b (Navin, 26 December 2026): code runs film_check after the review and hands back only what its fixes
    brought; the session's allowed commands are not changed."""

    def test_only_the_findings_the_review_brought_go_back(self):
        before = {"problems": ["S1: an aside is an everyday picture"], "lines": [], "found": 1}
        after = {"problems": ["S1: an aside is an everyday picture"], "lines": ["line 3 is said before line 2"],
                 "notes": ["a repeated word"], "found": 2}
        self.assertEqual(vm_claude_film.check_lines(after, before), ["- lines: line 3 is said before line 2"])
        self.assertEqual(vm_claude_film.check_lines(before, before), [])
        env = {"CLAUDE_CONFIG_DIR": "/var/lib/bie/claude", "BIE_HOME": "/var/lib/bie"}
        cmd = vm_claude_film.command("x", Path("/var/lib/bie/out/work"), binary="claude", python="py", env=env)
        allowed = cmd[cmd.index("--allowedTools") + 1:cmd.index("--disallowedTools")]
        self.assertEqual([a for a in allowed if a.startswith("Bash(")], ["Bash(py tools/film_check.py *)"])


class FilmCheck(unittest.TestCase):
    def test_the_makers_check_finds_a_missing_picture_and_lines_out_of_order(self):
        import film_check
        q = {"teacher_lines": [{"roman": "Pehli line."}, {"roman": "Doosri line."}], "script_lines": True}
        film = {"shots": [{"id": "S1", "visual": {"type": "photo"}, "sentences": [{"roman": "Doosri line."},
                                                                                   {"roman": "Pehli line."}]},
                          {"id": "S2", "visual": {"type": "photo", "same_as": "S1"}, "sentences": []}]}
        found = film_check.check(film, q, {"pictures": [{"id": "lab", "prompt": "x" * 50}], "shots": {}})
        self.assertTrue(found["lines"])
        self.assertIn("shot S1: no picture in pictures.json", found["pictures"])
        self.assertFalse([p for p in found["pictures"] if "S2" in p])          # the same picture again needs none
        film["shots"].append({"id": "M1", "visual": {"type": "manch", "manch": {}}, "sentences": []})
        self.assertFalse([p for p in film_check.check(film, q, {"pictures": [], "shots": {}})["pictures"] if "M1" in p])
        film["shots"].pop()                                                    # a manch shot draws its own (jobs ph18, ph19)
        good = film_check.picture_problems({"pictures": [{"id": "lab", "prompt": "x" * 50, "grid": True}],
                                            "shots": {"S1": "lab-3"}}, film)
        self.assertEqual(good, [])
        film["shots"][0]["visual"]["steps"] = ["akeli", "dhakka"]
        states = film_check.picture_problems({"pictures": [{"id": "lab", "prompt": "x" * 50, "grid": True}],
                                              "shots": {"S1": "lab-1"}, "states": {"S1": ["lab-1", "lab-9"]},
                                              "depth": ["S1", "S7"]}, film)
        self.assertEqual(states, ["states S1: picture 'lab-9' is not in the list", "depth S7: no picture for this shot"])

    def test_toy_molecules_too_many_cards_and_haze(self):
        # Navin, 3 December 2026, on the VM film of 11.6.3a: "Yeh sab khilone jaise bane aisa kyu"; no haze; 29 cards
        import film_check
        from bie.brain import studio_film
        film = {"shots": [{"id": "S1", "visual": {"type": "cutaway"}, "sentences": [{"roman": "x"}]}]}
        toy = film_check.picture_problems({"pictures": [
            {"id": "thylakoid", "prompt": "16:9 photoreal 3D cutaway render, like a museum science model, of a thylakoid "
                                          "membrane, simple clear shapes"},
            {"id": "dam", "prompt": "16:9 photoreal 3D cutaway render, like a museum science diorama model of a dam"},
            {"id": "dio-lab", "prompt": "16:9 photoreal museum diorama of a 1950s laboratory, two scientists at a bench "
                                        "beside a glass-cased model of a membrane with proteins"}],
            "shots": {"S1": "thylakoid"}}, film)
        self.assertEqual(len(toy), 1)
        self.assertIn("picture thylakoid", toy[0])                 # the dam, an analogy, keeps the museum look, and so
                                                                   # does the model on the story's lab bench
        self.assertIn("structural-biology cutaway", toy[0])
        lines = [{"roman": str(n), "pins": [{"label": "c", "card": True}] if n < 13 else []} for n in range(48)]
        many = film_check.showing_problems({"shots": [{"id": "S1", "sentences": lines}]})
        self.assertIn("word cards on 13 of 48 lines", many[0])
        golden = json.loads((ROOT / "bie" / "brain" / "namuna_film" / "11.6.3a" / "film.json").read_text(encoding="utf-8"))
        self.assertEqual(film_check.showing_problems(golden), [])  # the golden's 9 of 48
        self.assertIn("haze", studio_film.EFFECTS)
        self.assertEqual([p for p in studio_film.dream_problems(golden) if "haze" in p], [])

    def test_the_build_names_a_spinning_part_drawn_at_an_angle(self):
        # Navin: "baandh wali tasveer mein turbine ko galat tarike se ghumaya gaya hai"; the golden's turbine is 0.94 round
        import base64
        import io
        import film_build
        from PIL import Image, ImageDraw

        def part(w, h):
            im = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
            ImageDraw.Draw(im).ellipse(((120 - w) // 2, (120 - h) // 2, (120 + w) // 2, (120 + h) // 2), fill=(90, 90, 90, 255))
            buf = io.BytesIO()
            im.save(buf, "PNG")
            return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

        film = {"shots": [{"id": "L", "sentences": [{"roman": "x", "acts": [{"do": "spin", "part": "turbine"},
                                                                             {"do": "squeeze", "part": "pump"}]}]}]}
        layers = {"L": [{"id": "turbine", "img": part(100, 50)}, {"id": "pump", "img": part(100, 40)}]}
        found = film_build.askew_spins(film, layers)
        self.assertEqual(len(found), 1)                            # the pump is squeezed, not spun
        self.assertIn("part turbine spins but is drawn at an angle", found[0])
        self.assertEqual(film_build.askew_spins(film, {"L": [{"id": "turbine", "img": part(100, 96)}]}), [])
        self.assertGreater(film_build.roundness(part(100, 96)), 0.9)
        # job k13: ATP synthase's head seen from the side turns about its upright line in its own frames (part_spin),
        # so its narrow outline is no fault
        side = {"L": [{"id": "turbine", "img": part(100, 50), "spin": {"axis": "upright", "n": 12}}]}
        self.assertEqual(film_build.askew_spins(film, side), [])

    def test_a_line_that_says_paani_or_pi_names_water_and_phosphate(self):
        # the brain test on 11.6.3c (3 December 2026): "do paani milkar ek poori O₂", "ADP + Pᵢ se ATP" were refused for
        # not naming H2O and Pi, which pushes a maker to take water out of water splitting
        from bie.brain import studio_film
        q = {"teacher_lines": [{"roman": "Do paani milkar ek poori O₂ dete hain."},
                               {"roman": "Paas mein ADP + Pᵢ se ATP banne ka teer hai."}], "script_lines": True}
        film = {"shots": [{"id": "W", "visual": {"type": "cutaway"}, "sentences": [
            {"roman": q["teacher_lines"][0]["roman"], "voice": "दो पानी मिलकर एक पूरी ओ टू देते हैं।",
             "reacts": [{"inputs": [{"what": "H2O", "from": [20, 80]}], "at": [40, 70], "outputs": [{"what": "O2", "to": [40, 60]}]}]},
            {"roman": q["teacher_lines"][1]["roman"], "voice": "पास में एडीपी और पी आई से एटीपी बनने का तीर है।",
             "reacts": [{"inputs": [{"what": "ADP", "from": [20, 80]}, {"what": "Pi", "from": [30, 80]}], "at": [40, 70],
                         "outputs": [{"what": "ATP", "to": [40, 60]}]}]}]}]}
        found = [p for p in studio_film.problems(film, q) if "does not name it" in p]
        self.assertEqual(found, [])
        self.assertEqual(studio_film._plain("Pᵢ"), "Pi")

    def test_the_golden_films_hold_list_names_files_that_exist(self):
        hold = json.loads((ROOT / "bie" / "brain" / "namuna_film" / "11.6.3a" / "HOLD.json").read_text(encoding="utf-8"))
        for path in hold["paths"]:
            self.assertTrue((ROOT / path).exists(), path)


class Stage(unittest.TestCase):
    def test_plan_pictures_placement_build_review_and_what_is_published(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir = tmp / "run"
            run_dir.mkdir()
            (run_dir / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
            (run_dir / "script.json").write_text(json.dumps({"chapter_title": "T", "parts": parts()}), encoding="utf-8")
            out = tmp / "out"
            calls, steps = [], []

            def fake_run(cmd, **kw):
                calls.append(cmd)
                if cmd[0] == "claude":                                     # the maker: writes its files per step
                    task, work = cmd[2], out / "work"
                    if "Step 1 of 3" in task:
                        steps.append("plan")
                        lines = [l.split(". ", 1)[1] for l in (work / "lines.md").read_text().splitlines() if l]
                        film = {"shots": [{"id": "S1", "visual": {"type": "photo", "image_prompt": "a lab"},
                                           "sentences": [{"roman": r} for r in lines]}]}
                        (work / "film.json").write_text(json.dumps(film))
                        (work / "pictures.json").write_text(json.dumps(
                            {"pictures": [{"id": "lab", "prompt": "x" * 50, "grid": True}], "shots": {"S1": "lab-1"}}))
                    elif "Step 2 of 3" in task:
                        steps.append("place")
                        self.assertTrue((work / "pictures" / "lab-4.png").exists())     # the grid was split
                        report = json.loads((work / "pictures-report.json").read_text())
                        self.assertEqual(set(report["pairs"]), {"lab-1|lab-2", "lab-2|lab-3", "lab-3|lab-4"})
                        (work / "flips.json").write_text(json.dumps({"lines": {"S1|0": ["lab-1.png", "lab-2.png"]}}))
                    elif "Step 3 of 3" in task:
                        steps.append("review")
                        self.assertTrue(list((work / "frames").glob("*.jpg")))
                        (work / "review.md").write_text("line 1: fine")
                        (work / "YAADEIN_NEW.md").write_text("learned")
                    return SimpleNamespace(returncode=0, stdout=json.dumps({"result": "ok", "session_id": "s1",
                                                                            "usage": {"input_tokens": 10, "output_tokens": 5},
                                                                            "total_cost_usd": 0.25}),
                                           stderr="")
                if cmd[0] == "ffmpeg":                                     # frames and the published MP4
                    from PIL import Image
                    Image.new("RGB", (64, 36)).save(cmd[-1]) if cmd[-1].endswith(".jpg") else Path(cmd[-1]).write_bytes(b"mp4")
                    return SimpleNamespace(returncode=0, stdout="", stderr="")
                if "film_tween.py" in " ".join(map(str, cmd)):
                    return SimpleNamespace(returncode=0, stdout=json.dumps({f"{cmd[4]}|{cmd[5]}": []}), stderr="")
                return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")   # installs and tool checks

            def fake_draw(prompts, folder, **kw):                         # Codex: one 2x2 grid with white gutters
                from PIL import Image, ImageDraw
                (folder / "images").mkdir(parents=True, exist_ok=True)
                for p in prompts["prompts"]:
                    im = Image.new("RGB", (1672, 941), "white")
                    d = ImageDraw.Draw(im)
                    for box in ((0, 0, 833, 466), (841, 0, 1672, 466), (0, 474, 833, 941), (841, 474, 1672, 941)):
                        d.rectangle(box, fill=(90, 120, 60))
                    im.save(folder / "images" / f"{p['id']}.png")
                return {"status": "ok"}

            def fake_build(spec):
                data = json.loads(spec.read_text())
                self.assertEqual(data["pictures"], {"S1": "pictures/lab-1.png"})
                self.assertEqual(data["flips"], {"S1|0": ["pictures/lab-1.png", "pictures/lab-2.png"]})
                page = spec.parent / "built" / "film.html"
                page.parent.mkdir(exist_ok=True)
                page.write_text("<html>")
                return {"page": str(page), "problems": [], "dream_problems": [], "missing": [], "cuts": [], "minutes": 1}

            def fake_watch(page, folder):
                folder.mkdir(parents=True, exist_ok=True)
                (folder / "film.mp4").write_bytes(b"mp4")
                return {"problems": [], "lines": [{"n": 1, "start": 0.0, "end": 2.0, "moving": 80}]}

            args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET",
                                      language="Hinglish")
            venv = tmp / "venv" / "bin"
            venv.mkdir(parents=True)
            summary = vm_claude_film.run_film(args, run=fake_run, binary="claude", image_run=fake_draw, build=fake_build,
                                              watch=fake_watch, python=str(venv / "python"),
                                              measure_pair=lambda a, b: {"jump": 4.0, "face": None})
            self.assertIsNone(summary["error"], summary)
            self.assertEqual(steps, ["plan", "place", "review"])
            self.assertEqual(summary["notional_usd"], 0.75)                # each step's notional cost, summed
            self.assertEqual([s["notional_usd"] for s in summary["steps"]], [0.25, 0.25, 0.25])
            self.assertEqual(summary["status"], "ok")
            self.assertEqual(summary["pictures"], {"wanted": 1, "made": 1, "failed": []})
            for name in ("film.json", "pictures.json", "flips.json", "review.md", "YAADEIN_NEW.md", "film.mp4",
                         "SUMMARY.json", "pictures/lab-1.jpg"):
                self.assertTrue((out / name).exists(), name)
            self.assertFalse((out / "work").exists())                      # the work folder is not published
            claude_calls = [c for c in calls if c[0] == "claude"]
            self.assertNotIn("--resume", claude_calls[0])
            self.assertTrue(all("--resume" in c for c in claude_calls[1:]))
            self.assertTrue((tmp / "venv" / ".bie-film-extras").exists())     # the film tools installed once, marked
            self.assertIn("opencv", summary["tools"])


class AfterCf1(unittest.TestCase):
    """cf1 on 2 December 2026: the marker beside a venv's python went to /usr (the link was followed) and the film stopped
    at the build after 63 minutes; the plan, the 11 pictures and the placement were thrown away with the work folder."""

    def test_the_marker_goes_beside_the_venv_even_when_its_python_is_a_link(self):
        import vm_studio
        with tempfile.TemporaryDirectory() as tmp:
            venv = Path(tmp) / "venv"
            (venv / "bin").mkdir(parents=True)
            python = venv / "bin" / "python"
            python.symlink_to(sys.executable)                       # as in a real venv
            self.assertEqual(vm_studio.env_root(str(python)), venv)
            got = vm_studio.ensure_parts_extras(str(python), run=lambda cmd, **kw: None)
            self.assertEqual(got, {"installed": True})
            self.assertTrue((venv / ".bie-parts-extras").exists())
            tools = vm_claude_film.ensure_tools(str(python), run=lambda cmd, **kw: SimpleNamespace(
                returncode=0, stdout="ok\n", stderr=""))
            self.assertNotIn("install_error", tools)
            self.assertTrue((venv / ".bie-film-extras").exists())

    def test_a_machine_that_cannot_build_stops_before_claude_starts(self):
        self.assertTrue(vm_claude_film.not_ready({"opencv": "4.10.0", "browser": "missing: no chromium"}))
        self.assertEqual(vm_claude_film.not_ready({"opencv": "4.10.0", "browser": "ok", "torch": "2.6"}), [])
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir = self._run_dir(tmp)
            claude = []

            def fake_run(cmd, **kw):
                claude.append(cmd) if cmd[0] == "claude" else None
                if cmd[0] != "claude" and "playwright" in " ".join(map(str, cmd)) and "-c" in cmd:
                    return SimpleNamespace(returncode=1, stdout="", stderr="Error: missing libnss3")
                return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")

            summary = vm_claude_film.run_film(self._args(tmp, run_dir), run=fake_run, binary="claude",
                                              python=str(tmp / "venv" / "bin" / "python"))
            self.assertEqual(claude, [])
            self.assertIn("cannot build and play", summary["error"])

    def test_a_codex_that_cannot_draw_stops_the_film_before_claude_plans(self):
        """Job w5-film-126f (20 December 2026): 12 minutes and 8.7 M tokens of plan, then no picture ("plan type 'free'")."""
        class Codex:
            def __init__(self, logged_in=True, mode="Logged in using ChatGPT", plan="pro"):
                self.login, self.plan = {"logged_in": logged_in, "mode": mode}, plan

            def login_status(self):
                return self.login

            def plan_usage(self):
                return {"rateLimits.planType": self.plan, "rateLimitsByLimitId.codex.planType": self.plan,
                        "rateLimits.primary.usedPercent": 4}

        self.assertEqual(vm_claude_film.cannot_draw(Codex()), [])
        self.assertEqual(vm_claude_film.cannot_draw(Codex(plan="prolite")), [])
        self.assertIn("free ChatGPT plan", vm_claude_film.cannot_draw(Codex(plan="free"))[0])
        self.assertIn("not signed in", vm_claude_film.cannot_draw(Codex(logged_in=False, mode="Not logged in"))[0])
        self.assertEqual(vm_claude_film.cannot_draw(Codex(logged_in=False, mode="codex not runnable: FileNotFoundError")),
                         [])                                       # no Codex here: the drawing says why, as before
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir = self._run_dir(tmp)
            claude = []

            def fake_run(cmd, **kw):
                claude.append(cmd) if cmd[0] == "claude" else None
                return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")

            summary = vm_claude_film.run_film(self._args(tmp, run_dir), run=fake_run, binary="claude",
                                              client=Codex(plan="free"), python=str(tmp / "venv" / "bin" / "python"))
            self.assertEqual(claude, [])
            self.assertEqual(summary["status"], "stopped: codex cannot draw")
            self.assertIn("sudo bie-setup", summary["error"])

    def _run_dir(self, tmp):
        run_dir = tmp / "run"
        run_dir.mkdir()
        (run_dir / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
        (run_dir / "script.json").write_text(json.dumps({"chapter_title": "T", "parts": parts()}), encoding="utf-8")
        return run_dir

    def _args(self, tmp, run_dir, out="out", resume=""):
        return argparse.Namespace(out=str(tmp / out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET",
                                  language="Hinglish", resume_from=resume)

    def test_a_failed_build_publishes_the_makers_work_and_a_later_run_goes_on_from_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir = self._run_dir(tmp)
            (tmp / "venv" / "bin").mkdir(parents=True)
            tasks = []

            def fake_run(cmd, **kw):
                if cmd[0] == "claude":
                    task = cmd[2]
                    tasks.append(cmd)
                    work = Path(cmd[cmd.index("--add-dir") + 1])
                    if "Step 1 of 3" in task:
                        lines = [l.split(". ", 1)[1] for l in (work / "lines.md").read_text().splitlines() if l]
                        (work / "film.json").write_text(json.dumps({"shots": [{"id": "S1", "visual": {"type": "photo"},
                                                                    "sentences": [{"roman": r} for r in lines]}]}))
                        (work / "pictures.json").write_text(json.dumps(
                            {"pictures": [{"id": "lab", "prompt": "x" * 50, "grid": True}], "shots": {"S1": "lab-1"}}))
                    elif "Step 2 of 3" in task:
                        (work / "flips.json").write_text(json.dumps({"lines": {"S1|0": ["lab-1.png", "lab-2.png"]}}))
                    elif "Step 3 of 3" in task:
                        self.assertTrue((work / "pictures" / "lab-3.png").exists())        # taken back from the JPEGs
                        (work / "review.md").write_text("line 1: fine")
                    return SimpleNamespace(returncode=0, stdout=json.dumps({"result": "ok", "session_id": "s9",
                                                                            "usage": {"input_tokens": 3, "output_tokens": 2,
                                                                                      "cache_read_input_tokens": 100}}),
                                           stderr="")
                if cmd[0] == "ffmpeg":
                    from PIL import Image
                    Image.new("RGB", (64, 36)).save(cmd[-1]) if cmd[-1].endswith(".jpg") else Path(cmd[-1]).write_bytes(b"m")
                    return SimpleNamespace(returncode=0, stdout="", stderr="")
                if "film_tween.py" in " ".join(map(str, cmd)):
                    return SimpleNamespace(returncode=0, stdout=json.dumps({f"{cmd[4]}|{cmd[5]}": []}), stderr="")
                return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")

            def fake_draw(prompts, folder, **kw):
                from PIL import Image, ImageDraw
                (folder / "images").mkdir(parents=True, exist_ok=True)
                for p in prompts["prompts"]:
                    im = Image.new("RGB", (1672, 941), "white")
                    d = ImageDraw.Draw(im)
                    for box in ((0, 0, 833, 466), (841, 0, 1672, 466), (0, 474, 833, 941), (841, 474, 1672, 941)):
                        d.rectangle(box, fill=(90, 120, 60))
                    im.save(folder / "images" / f"{p['id']}.png")
                return {"status": "ok"}

            def broken_build(spec):
                raise PermissionError("[Errno 13] Permission denied: '/usr/.bie-parts-extras'")

            first = vm_claude_film.run_film(self._args(tmp, run_dir), run=fake_run, binary="claude", image_run=fake_draw,
                                            build=broken_build, watch=None, python=str(tmp / "venv" / "bin" / "python"),
                                            measure_pair=lambda a, b: {"jump": 4.0, "face": None})
            out = tmp / "out"
            self.assertIn("PermissionError", first["error"])
            made = json.loads((out / "made.json").read_text())
            self.assertEqual(made["done"], ["plan", "pictures", "place"])
            self.assertEqual(made["pictures"], ["lab-1", "lab-2", "lab-3", "lab-4"])
            for name in ("film.json", "pictures.json", "flips.json", "pictures-report.json", "pictures/lab-4.jpg"):
                self.assertTrue((out / name).exists(), name)
            self.assertEqual(first["steps"][0]["split"]["cache_read_input_tokens"], 100)
            for part in ("claude: plan", "codex: pictures", "claude: place"):      # every part of the run is timed
                self.assertIn(part, first["times"])
            self.assertEqual(first["usage"]["input_tokens"], 2 * 103)

            tasks.clear()

            def fine_build(spec):
                page = spec.parent / "built" / "film.html"
                page.parent.mkdir(exist_ok=True)
                page.write_text("<html>")
                return {"page": str(page), "problems": [], "dream_problems": [], "missing": [], "cuts": [], "minutes": 1}

            def fake_watch(page, folder):
                folder.mkdir(parents=True, exist_ok=True)
                (folder / "film.mp4").write_bytes(b"mp4")
                return {"problems": [], "lines": [{"n": 1, "start": 0.0, "end": 2.0, "moving": 80}]}

            def no_draw(prompts, folder, **kw):
                raise AssertionError("pictures drawn again")

            second = vm_claude_film.run_film(self._args(tmp, run_dir, out="out2", resume=str(out)), run=fake_run,
                                             binary="claude", image_run=no_draw, build=fine_build, watch=fake_watch,
                                             python=str(tmp / "venv" / "bin" / "python"),
                                             measure_pair=lambda a, b: {"jump": 4.0, "face": None})
            self.assertIsNone(second["error"], second)
            self.assertEqual(second["resumed"]["done"], ["plan", "pictures", "place"])
            self.assertEqual([s["step"] for s in second["steps"]], ["review"])               # no plan, no placing again
            self.assertNotIn("--resume", tasks[0])                                         # a new session ...
            self.assertIn("bie-scene-planner skill", tasks[0][2])                          # ... told what was done
            self.assertTrue((tmp / "out2" / "film.mp4").exists())

    def test_a_run_after_a_finished_review_only_builds_and_plays_again(self):
        # cf1r: the review was done, but the MP4's pictures ran behind its voice; going on from it spends no Claude
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir = self._run_dir(tmp)
            (tmp / "venv" / "bin").mkdir(parents=True)
            src = tmp / "cf1r"
            (src / "pictures").mkdir(parents=True)
            from PIL import Image
            Image.new("RGB", (64, 36)).save(src / "pictures" / "lab-1.jpg")
            (src / "made.json").write_text(json.dumps({"schema": vm_claude_film.MADE_SCHEMA, "pictures": ["lab-1"],
                                                       "done": ["plan", "pictures", "place", "review"]}))
            (src / "film.json").write_text(json.dumps({"shots": [{"id": "S1", "visual": {"type": "photo"},
                                                                  "sentences": [{"roman": "x"}]}]}))
            (src / "pictures.json").write_text(json.dumps({"pictures": [{"id": "lab", "prompt": "x" * 50}],
                                                           "shots": {"S1": "lab-1"}}))
            (src / "pictures-report.json").write_text(json.dumps({"made": {"lab": ["lab-1.png"]}, "failed": [], "pairs": {}}))
            (src / "review.md").write_text("line 1: fixed")
            (src / "YAADEIN_NEW.md").write_text("- a learning")
            calls, builds = [], []

            def fake_run(cmd, **kw):
                calls.append(cmd[0])
                if cmd[0] == "ffmpeg":
                    Path(cmd[-1]).write_bytes(b"m")
                return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")

            def fine_build(spec):
                builds.append(spec)
                page = spec.parent / "built" / "film.html"
                page.parent.mkdir(exist_ok=True)
                page.write_text("<html>")
                return {"page": str(page), "problems": [], "dream_problems": [], "missing": [], "cuts": [], "minutes": 1}

            def fake_watch(page, folder):
                folder.mkdir(parents=True, exist_ok=True)
                (folder / "film.mp4").write_bytes(b"mp4")
                return {"problems": [], "lines": [{"n": 1, "start": 0.0, "end": 2.0, "moving": 80}],
                        "clock": {"used": True, "read": 1.0, "fps": 22.0, "lag": 35.0}}

            got = vm_claude_film.run_film(self._args(tmp, run_dir, resume=str(src)), run=fake_run, binary="claude",
                                          image_run=None, build=fine_build, watch=fake_watch,
                                          python=str(tmp / "venv" / "bin" / "python"),
                                          measure_pair=lambda a, b: {"jump": 4.0, "face": None})
            self.assertIsNone(got["error"], got)
            self.assertEqual(got["resumed"]["done"], ["plan", "pictures", "place", "review"])
            self.assertEqual(got["steps"], [])                                   # no Claude session at all
            self.assertNotIn("claude", calls)
            self.assertEqual(len(builds), 1)
            self.assertEqual((tmp / "out" / "review.md").read_text(), "line 1: fixed")
            self.assertEqual((tmp / "out" / "film.html").read_text(), "<html>")          # the film itself, not only its MP4
            self.assertEqual(set(got["times"]), {"build 1", "watch 1", "mp4"})
            self.assertEqual((tmp / "out" / "YAADEIN_NEW.md").read_text(), "- a learning")
            self.assertEqual(got["status"], "ok")

    def test_the_vm_maker_has_the_golden_films_hands_states_depth_and_3d(self):
        # the golden film's ball is pushed through state pictures and its photos have the 2.5D camera; the VM maker
        # names both in pictures.json, and three.js is installed once for 3D scenes
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "question.json").write_text(json.dumps({"course": "NEET"}))
            pictures = {"pictures": [{"id": "slope", "prompt": "x" * 50}, {"id": "push", "prompt": "x" * 50},
                                     {"id": "hall", "prompt": "x" * 50, "grid": True}],
                        "shots": {"G10": "slope", "P17": "hall-2"}, "states": {"G10": ["slope", "push"], "P17": ["nope"]},
                        "depth": ["G10", "X1"]}
            spec = json.loads(vm_claude_film.spec_of(work, {}, pictures, {}, python="py", question_file=work / "question.json",
                                                     three="/var/lib/bie/film-tools/node_modules/three").read_text())
            self.assertEqual(spec["states"], {"G10": ["pictures/slope.png", "pictures/push.png"]})
            self.assertEqual(spec["depth"], ["G10"])
            self.assertEqual(spec["pictures"]["P17"], "pictures/hall-2.png")
            self.assertEqual(spec["three"], "/var/lib/bie/film-tools/node_modules/three")
            none = json.loads(vm_claude_film.spec_of(work, {}, pictures, {}, python="py", question_file=work / "question.json",
                                                     three="missing: npm").read_text())
            self.assertNotIn("three", none)

            calls = []

            def npm(cmd, **kw):
                calls.append(cmd)
                folder = Path(cmd[cmd.index("--prefix") + 1]) / "node_modules" / "three"
                folder.mkdir(parents=True, exist_ok=True)
                (folder / "package.json").write_text(json.dumps({"version": vm_claude_film.THREE}))
            got = vm_claude_film.ensure_three(work / "film-tools", npm)
            self.assertTrue(got.endswith("node_modules/three"))
            self.assertEqual(vm_claude_film.ensure_three(work / "film-tools", npm), got)
            self.assertEqual(len(calls), 1)                                  # installed once
            self.assertIn(f"three@{vm_claude_film.THREE}", calls[0])
            self.assertTrue(vm_claude_film.ensure_three(work / "other", lambda cmd, **kw: None).startswith("missing"))

    def test_resume_from_is_a_film_jobs_field_only(self):
        out = codex_vm.validate(job(resume_from="https://example.org/failed"))
        cmd = codex_vm.argv(out, Path("/tmp/out"), python="py")
        self.assertEqual(cmd[cmd.index("--resume-from") + 1], "https://example.org/failed")
        with self.assertRaises(codex_vm.JobError):
            codex_vm.validate(job(stage="script", resume_from="https://example.org/failed"))


class ChhayaRuns:
    """A script run and a stage tags run, made up for the film-from-chhaya tests."""

    def _script_run(self, tmp):
        from bie.brain import studio_script
        run_dir = tmp / "run"
        run_dir.mkdir()
        script = {"chapter_title": "T", "parts": parts()}
        (run_dir / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
        (run_dir / "script.json").write_text(json.dumps(script), encoding="utf-8")
        film = studio_script.film_questions(script, chapter(), None, wanted=["h11-6"])["questions"][0]
        return run_dir, len(film["teacher_lines"])

    def _tags_run(self, tmp, n, film="h11-6", name="tags-h11-6.json", lines=None):
        tags_dir = tmp / "tags"
        tags_dir.mkdir(exist_ok=True)
        lines = lines if lines is not None else [
            {"n": i, "kaam": ["dava"], "shape": "kram", "duniya": "Baandh" if i % 2 else "Membrane",
             "cheezein": ["Paani"] if i % 2 else ["ATP synthase"], "kriya": "aana-jaana", "shabd": "x",
             "raasta": "upar → neeche", "badlaav": "", "dekhna": "paani neeche bahe", "kahin": "dropped"}
            for i in range(1, n + 1)]
        tags = {"schema": "bie.line-tags/1", "film": film, "heading": "11.6",
                "duniya": [{"naam": "Baandh", "scale": "roz"}, {"naam": "Membrane", "scale": "koshika"},
                           {"naam": "Nobel manch", "scale": "itihaas"}],
                "vastu_kosh": [{"naam": "Paani", "rang": "neela"}, {"naam": "ATP synthase", "rang": "baingani"},
                               {"naam": "Medal", "rang": "sunehra"}],
                "lines": lines}
        (tags_dir / name).write_text(json.dumps(tags, ensure_ascii=False), encoding="utf-8")
        return tags_dir


class FromChhaya(ChhayaRuns, unittest.TestCase):
    """The film made from its chhaya (Navin, 6 December 2026, 09:26: the chhaya as the engines' blueprint, ending the
    70-80 minute scene plan; 7 December, 04:22: he judges the finished film, Claude decides the way)."""

    def test_a_chhaya_is_a_film_jobs_https_field_passed_to_the_stage(self):
        out = codex_vm.validate(job(chhaya="https://example.org/tags-run"))
        cmd = codex_vm.argv(out, Path("/tmp/out"), python="py")
        self.assertEqual(cmd[cmd.index("--chhaya") + 1], "https://example.org/tags-run")
        # a tags job may name an earlier filling since 27 December 2026 (Navin's yes, 23:05; tests/test_vm_purana_form.py)
        for bad in (job(chhaya="file:///etc/passwd"), job(stage="script", chhaya="https://example.org/tags-run")):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)

    def test_a_run_of_one_part_of_a_heading_does_not_say_where_the_others_are_cut(self):
        """Job bi6-f, 30 December 2026: its chhaya's run held part c alone; the cuts were read off it as if it were the whole, the heading became one film, and part c was not found."""
        said = {1: ["Membrane mein ek bada protein baitha hai.", "Us par laal roshni padti hai."], 2: ["Electron uchhal kar acceptor tak jaata hai.", "Wahan se woh kadi mein utarta hai."],
                3: ["Paani lumen mein tootta hai.", "Usse oxygen bahar nikalti hai."], 4: ["Proton andar jama hote jaate hain.", "Unke dabaav se ATP banta hai."]}
        script = {"parts": [{"section": "11.6", "points": [{"id": f"k{i}", "says": said[i]} for i in range(1, 5)]}]}
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            files = {"h11-6a": said[1] + said[2], "h11-6b": said[3] + said[4]}
            for name, lines in files.items():
                (run / f"tags-{name}.json").write_text(json.dumps({"lines": [{"n": n, "says": x} for n, x in enumerate(lines, 1)]}), encoding="utf-8")
            with mock.patch("vm_studio.read_json", lambda base, name: json.loads((Path(base) / name).read_text(encoding="utf-8"))):
                (run / "SUMMARY.json").write_text(json.dumps({"films": ["h11-6a", "h11-6b"]}), encoding="utf-8")
                self.assertEqual(vm_claude_film.planned_cuts(tmp, "h11-6b", script)[0], {"11.6": ["k1", "k3"]})      # the whole heading: its cuts stand
                (run / "SUMMARY.json").write_text(json.dumps({"films": ["h11-6b"]}), encoding="utf-8")
                self.assertEqual(vm_claude_film.planned_cuts(tmp, "h11-6b", script), ({}, []))

    def test_the_golden_chhaya_is_held_from_a_maker_of_its_own_film_once(self):
        import vm_claude_tags
        own = ROOT / "bie" / "brain" / "namuna_tags" / "11.6.3a.json"
        self.assertIn(own, vm_claude_film.held("h11-6-3a"))
        tagger = [p.resolve() for p in vm_claude_tags.held("h11-6-3a")]
        self.assertEqual(tagger.count(own.resolve()), 1)

    def test_only_this_films_chhaya_with_the_scripts_lines_in_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            shadow = vm_claude_film.chhaya_for(str(self._tags_run(tmp, 4)), "h11-6", 4)
            self.assertEqual([w["naam"] for w in shadow["duniya"]], ["Baandh", "Membrane"])     # only the worlds used
            self.assertEqual([t["naam"] for t in shadow["vastu_kosh"]], ["Paani", "ATP synthase"])
            self.assertNotIn("kahin", shadow["lines"][0])                    # only the chhaya's own answers
            for bad in (dict(n=5), dict(film="h11-7"), dict(lines=[{"n": 2}, {"n": 1}, {"n": 3}, {"n": 4}])):
                with tempfile.TemporaryDirectory() as other:
                    run = self._tags_run(Path(other), 4, film=bad.get("film", "h11-6"), lines=bad.get("lines"))
                    with self.assertRaises(SystemExit):
                        vm_claude_film.chhaya_for(str(run), "h11-6", bad.get("n", 4))
        with tempfile.TemporaryDirectory() as other:
            one = self._tags_run(Path(other), 4, name="tags.json")                # a one-film run's tags.json
            self.assertEqual(len(vm_claude_film.chhaya_for(str(one), "h11-6", 4)["lines"]), 4)

    def test_the_plan_step_follows_the_chhaya_and_plans_only_its_changes(self):
        fill = dict(work="/w", film="h11-6", title="T", n=3, course="NEET", language="Hinglish", python="py",
                    max_pictures=20, max_redraw=4, hold="", no3d="")
        story = vm_claude_film.plan_task(fill, False)
        shadow = vm_claude_film.plan_task(fill, True)
        self.assertIn("the whole heading as a story first", story)
        self.assertNotIn("chhaya", story)
        self.assertIn("/w/chhaya.json", shadow)
        self.assertIn("do not plan it again", shadow)
        self.assertNotIn("the whole heading as a story first", shadow)
        self.assertIn("lines changed from the chhaya", shadow)
        for part in ("2. film.json", "3. pictures.json", "4. english.json", "tools/film_check.py"):
            self.assertIn(part, shadow)                                       # the same film form and check

    def test_the_stage_writes_and_publishes_the_chhaya_and_plans_from_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir, n = self._script_run(tmp)
            tags_dir = self._tags_run(tmp, n)
            out = tmp / "out"
            tasks = []

            def fake_run(cmd, **kw):
                if cmd[0] == "claude":
                    tasks.append(cmd[2])
                    work = out / "work"
                    shadow = json.loads((work / "chhaya.json").read_text(encoding="utf-8"))
                    self.assertEqual(len(shadow["lines"]), n)
                    lines = [l.split(". ", 1)[1] for l in (work / "lines.md").read_text().splitlines() if l]
                    (work / "plan.md").write_text("none")
                    (work / "film.json").write_text(json.dumps({"shots": [{"id": "S1", "visual": {"type": "photo"},
                                                                           "sentences": [{"roman": r} for r in lines]}]}))
                    (work / "pictures.json").write_text(json.dumps({"pictures": [], "shots": {}}))
                    raise SystemExit("stop after the plan")                   # the rest of the stage is tested above
                return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")

            venv = tmp / "venv" / "bin"
            venv.mkdir(parents=True)
            args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET",
                                      language="Hinglish", chhaya=str(tags_dir))
            summary = vm_claude_film.run_film(args, run=fake_run, binary="claude", python=str(venv / "python"))
            self.assertEqual(len(tasks), 1)
            self.assertIn("chhaya.json", tasks[0])
            self.assertIn("do not plan it again", tasks[0])
            self.assertEqual(summary["chhaya"], {"from": str(tags_dir), "lines": n, "worlds": 2, "things": 2})
            self.assertTrue((out / "chhaya.json").exists())                   # published with the maker's work
            self.assertTrue((out / "plan.md").exists())



class FlipNames(unittest.TestCase):
    def test_a_frame_named_without_its_extension_is_its_picture_and_a_missing_one_is_left_out(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in ("lab-1.png", "lab-2.png"):
                (folder / name).write_bytes(b"x")
            got = vm_claude_film.flip_names({"lines": {"S4|0": ["lab-1", "lab-2.png", "lab-9"], "S4|1": ["gone"]},
                                             "trust": ["lab-1|lab-2"]}, folder)
            self.assertEqual(got["lines"], {"S4|0": ["lab-1.png", "lab-2.png"]})   # job cf5: every frame without .png
            self.assertEqual(got["trust"], ["lab-1|lab-2"])

    def test_a_grid_frame_shot_carries_its_grids_prompt(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "maps.json").write_text(json.dumps({"worlds": {"Lab": {"picture": "lab-2", "type": "photo", "at": {}}}}))
            (work / "pictures.json").write_text(json.dumps({"pictures": [{"id": "lab", "grid": True, "prompt": "four frames"}]}))
            shadow = {"duniya": [{"naam": "Lab", "scale": "lab"}], "vastu_kosh": [],
                      "lines": [{"n": 1, "kaam": ["kahani"], "shape": "kram", "duniya": "Lab", "cheezein": [], "kriya": "dikhna",
                                 "shabd": "", "raasta": "", "badlaav": "", "dekhna": ""}]}
            vm_claude_film.code_form(work, shadow, {"teacher_lines": [{"roman": "Ek prayogshala thi."}]})
            film = json.loads((work / "film.json").read_text(encoding="utf-8"))
            self.assertEqual(film["shots"][0]["visual"]["image_prompt"], "four frames")   # job cf5: not code's own prompt


class FrozenLook(unittest.TestCase):
    def test_a_look_whose_screen_stood_still_on_most_lines_is_frozen_and_a_still_line_or_two_is_not(self):
        def line(still, moving=0):              # a 5.5 s line as film_look writes it
            return {"start": 0.0, "end": 5.5, "still": still, "moving": moving}
        self.assertTrue(vm_claude_film.frozen({"lines": [line(5.0)] * 40 + [line(1.0, 80)] * 8}))
        # job cf5t's real second look: "moving" 0 on line 1 and "still" 5.0 of its 5.5 s, 39 of 48 lines like it
        self.assertFalse(vm_claude_film.frozen({"lines": [line(5.0)] * 5 + [line(0.5, 100)] * 43}))
        # a line with no moving thing has "moving" 0 though its screen moves: not a frozen look
        self.assertFalse(vm_claude_film.frozen({"lines": [line(0.5, 0)] * 48}))
        self.assertFalse(vm_claude_film.frozen({"lines": [line(5.0)] * 3}))         # too short to say
        self.assertFalse(vm_claude_film.frozen({"error": "no browser"}))

    def test_a_hung_look_is_looked_at_once_more_and_a_second_hang_is_not_hidden(self):
        # job k12: the look hung on the VM for its whole 2-hour limit; the same page looked at here took 2.9 minutes
        self.assertLessEqual(vm_claude_film.LOOK_TIMEOUT, 1800)
        good = {"how": "film_look", "problems": [], "lines": [{"n": 1, "start": 0.0, "end": 1.2, "moving": 80,
                                                               "still": 0.0}]}
        looks = []

        def hangs_once(folder):
            looks.append(folder.name)
            if len(looks) == 1:
                raise subprocess.TimeoutExpired(["film_look.py"], vm_claude_film.LOOK_TIMEOUT)
            return dict(good)

        watched, folder = vm_claude_film.look_film(hangs_once, Path("/w/watch-1"))
        self.assertEqual(looks, ["watch-1", "watch-1-again"])
        self.assertEqual(folder, Path("/w/watch-1-again"))              # the frames of the look that finished
        self.assertTrue(watched["hung_once"])
        self.assertEqual(watched["problems"], [])

        def always_hangs(folder):
            raise subprocess.TimeoutExpired(["film_look.py"], vm_claude_film.LOOK_TIMEOUT)

        with self.assertRaises(subprocess.TimeoutExpired):              # the caller reports "could not be looked at"
            vm_claude_film.look_film(always_hangs, Path("/w/watch-1"))

        seen = []

        def fine(folder):
            seen.append(folder.name)
            return dict(good)

        self.assertEqual(vm_claude_film.look_film(fine, Path("/w/watch-2")), (good, Path("/w/watch-2")))
        self.assertEqual(seen, ["watch-2"])                              # a look that finishes is looked at once

    def test_a_look_that_stood_still_is_taken_again_with_every_frame_played(self):
        """Job bi9-d, 1 January 2027: two looks of the same kind stood still alike, the MP4 of the same page moved; and one who was shown those frames asked of 29 lines why nothing moves."""
        still = {"problems": ["line 1 stays still"], "lines": [{"n": i, "start": 0.0, "end": 5.0, "still": 5.0} for i in range(8)]}
        moves = {"problems": [], "lines": [{"n": i, "start": 0.0, "end": 5.0, "still": 0.5} for i in range(8)]}
        self.assertEqual(vm_claude_film.look_film(lambda folder: moves if folder.name.endswith("-again") else still, Path("/w/watch-1")), (moves, Path("/w/watch-1-again")))
        self.assertTrue(vm_claude_film.look_film(lambda folder: still, Path("/w/watch-1"))[0]["frozen"])
        import film_look
        with mock.patch.object(film_look, "look", return_value={"seconds": 1, "frames": 1, "minutes": 0, "problems": []}) as look, contextlib.redirect_stdout(io.StringIO()):
            film_look.main(["p.html", "out", "--har-frame"])
            film_look.main(["p.html", "out"])
        self.assertEqual([c.kwargs["har_frame"] for c in look.call_args_list], [True, False])


class TweenStore(unittest.TestCase):
    """A pair of flip-book frames is drawn between once while its pictures stay the same (job cf5s: the second round
    redrew every pair, 8.2 minutes)."""

    def test_an_unchanged_pair_is_not_drawn_again_and_a_redrawn_picture_is(self):
        with tempfile.TemporaryDirectory() as tmp:
            pics, out = Path(tmp) / "pictures", Path(tmp) / "tween"
            pics.mkdir()
            for name in ("a.png", "b.png", "c.png"):
                (pics / name).write_bytes(name.encode())
            calls = []

            def run(argv, **_):
                a, b = argv[4], argv[5]
                calls.append((Path(a).name, Path(b).name))
                out.mkdir(exist_ok=True)
                f = out / f"{Path(a).stem}__{Path(b).stem}-01.webp"
                f.write_bytes(b"x")
                return subprocess.CompletedProcess(argv, 0, stdout=json.dumps({f"{a}|{b}": [str(f)]}), stderr="")
            flips = {"lines": {"S1|0": ["a.png", "b.png", "c.png"]}, "trust": []}
            vm_claude_film.tween_pairs(flips, pics, out, "python", run)
            self.assertEqual(calls, [("a.png", "b.png"), ("b.png", "c.png")])
            target = vm_claude_film.tween_pairs(flips, pics, out, "python", run)
            self.assertEqual(len(calls), 2)                                  # nothing drawn the second time
            self.assertEqual(len(json.loads(target.read_text())), 2)           # yet both pairs are listed
            (pics / "c.png").write_bytes(b"redrawn")
            vm_claude_film.tween_pairs(flips, pics, out, "python", run)
            self.assertEqual(calls[2:], [("b.png", "c.png")])                  # only the pair with the new picture


class CodeForm(ChhayaRuns, unittest.TestCase):
    """Padav 4 (7 December 2026): with form "code" BIE's code writes the film form from the chhaya and the maker's maps
    (bie/brain/chhaya_film.py); the maker writes only the pictures, the English, the voices and, looking at the drawn
    pictures, the maps (job cf4: the 28.7-minute plan step was the form itself)."""

    def test_the_job_field_needs_a_chhaya_and_claude(self):
        out = codex_vm.validate(job(chhaya="https://example.org/tags-run", form="code"))
        cmd = codex_vm.argv(out, Path("/tmp/out"), python="py")
        self.assertEqual(cmd[cmd.index("--form") + 1], "code")
        for bad in (job(form="code"), job(chhaya="https://example.org/tags-run", form="ai"),
                    job(chhaya="https://example.org/tags-run", form="code", maker="codex")):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)

    def test_the_plan_step_writes_no_form(self):
        fill = dict(work="/w", film="h11-6", title="T", n=3, course="NEET", language="Hinglish", python="py",
                    max_pictures=20, max_redraw=4, hold="", no3d="")
        task = vm_claude_film.plan_task(fill, True, "code")
        self.assertIn("you do not write film.json", task)
        for part in ("/w/shots.json", "/w/needs.json", "2. pictures.json", "3. english.json", "4. voices.json"):
            self.assertIn(part, task)
        self.assertNotIn("2. film.json", task)
        self.assertNotIn("film_check", task)
        self.assertEqual(vm_claude_film.plan_task(fill, True), vm_claude_film.plan_task(fill, True, ""))  # unchanged
        for text in (vm_claude_film.PLACE_CODE, vm_claude_film.AGAIN_CODE):
            self.assertIn("maps.json", text)
            self.assertNotIn("film.json", text)

    def test_the_stage_maps_then_code_writes_the_form(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir, n = self._script_run(tmp)
            tags_dir = self._tags_run(tmp, n)
            # what the membrane is made of, from the heading's writer (28 December 2026)
            (tags_dir / "banavat.json").write_text(json.dumps({"schema": "bie.banavat-heading/1", "banavat": [
                {"schema": "bie.banavat/1", "cheez": "Membrane", "kahan_se": "namuna", "hisse": [{"naam": n} for n in ("Jhilli", "upar", "neeche", "ATP synthase")],
                 "deewar": [{"hissa": "Jhilli", "ek": ["upar"], "doosri": ["neeche"], "aarpaar": ["ATP synthase"]}]}]}), encoding="utf-8")
            out = tmp / "out"
            tasks, seen = [], {}

            def fake_run(cmd, **kw):
                if cmd[0] == "claude":
                    task, work = cmd[2], out / "work"
                    tasks.append(task)
                    if "Step 1 of 3" in task:
                        shots = json.loads((work / "shots.json").read_text(encoding="utf-8"))
                        needs = json.loads((work / "needs.json").read_text(encoding="utf-8"))
                        seen["needs"] = needs
                        self.assertFalse((work / "film.json").exists())
                        lines = [l.split(". ", 1)[1] for l in (work / "lines.md").read_text().splitlines() if l]
                        (work / "plan.md").write_text("none")
                        pics = {"pictures": [{"id": "dam", "prompt": "x" * 50, "grid": False},
                                             {"id": "membrane", "prompt": "y" * 50, "grid": False}],
                                "shots": {sh["id"]: ("dam" if sh["world"] == "Baandh" else "membrane")
                                          for sh in shots if not sh["same_as"]}}
                        (work / "pictures.json").write_text(json.dumps(pics))
                        (work / "english.json").write_text(json.dumps({l: "E" for l in lines}))
                        (work / "voices.json").write_text(json.dumps({l: "देवनागरी" for l in lines}, ensure_ascii=False))
                    elif "Step 2 of 3" in task:
                        maps = {"schema": "bie.world-map/1", "worlds": {
                            "Baandh": {"picture": "dam", "type": "cutaway", "at": {"upar": [20, 30], "neeche": [80, 80],
                                                                                   "Paani": [20, 30]}},
                            "Membrane": {"picture": "membrane", "type": "cutaway",
                                         "at": {"upar": [50, 20], "neeche": [50, 80], "ATP synthase": [60, 50]}}}}
                        (work / "maps.json").write_text(json.dumps(maps))
                    elif "Step 3 of 3" in task:
                        seen["form"] = json.loads((work / "film.json").read_text(encoding="utf-8"))
                        seen["report"] = json.loads((work / "form-report.json").read_text(encoding="utf-8"))
                        (work / "review.md").write_text("fine")
                    return SimpleNamespace(returncode=0, stdout=json.dumps({"result": "ok", "session_id": "s1",
                                           "usage": {"input_tokens": 1, "output_tokens": 1}}), stderr="")
                return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")

            def fake_draw(prompts, folder, **kw):
                from PIL import Image
                (folder / "images").mkdir(parents=True, exist_ok=True)
                for p in prompts["prompts"]:
                    Image.new("RGB", (1600, 900), (90, 120, 60)).save(folder / "images" / f"{p['id']}.png")
                return {"status": "ok"}

            def fake_build(spec):
                page = spec.parent / "built" / "film.html"
                page.parent.mkdir(exist_ok=True)
                page.write_text("<html>")
                return {"page": str(page), "problems": [], "dream_problems": [], "missing": [], "cuts": [], "minutes": 1}

            looks = []

            def fake_look(page, folder):
                from PIL import Image
                (folder / "frames").mkdir(parents=True, exist_ok=True)
                Image.new("RGB", (64, 36)).save(folder / "frames" / "01-0000.5.jpg")
                looks.append(folder.name)
                if len(looks) == 1:          # the first look's page froze: the screen stood still on every line
                    return {"how": "film_look", "problems": ["line 1 (S1): the screen stays still for 5.0 s"],
                            "lines": [{"n": k, "start": 6.0 * k, "end": 6.0 * k + 5.5, "moving": 0, "still": 5.0}
                                      for k in range(1, 7)]}
                return {"how": "film_look", "problems": [],
                        "lines": [{"n": 1, "start": 0.0, "end": 1.2, "moving": 80, "still": 0.0}]}

            venv = tmp / "venv" / "bin"
            venv.mkdir(parents=True)
            args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET",
                                      language="Hinglish", chhaya=str(tags_dir), form="code")
            summary = vm_claude_film.run_film(args, run=fake_run, binary="claude", image_run=fake_draw, build=fake_build,
                                              look=fake_look, python=str(venv / "python"),
                                              measure_pair=lambda a, b: {"jump": 4.0, "face": None})
            self.assertIsNone(summary["error"], summary)
            self.assertEqual(sorted(seen["needs"]), ["Baandh", "Membrane"])
            said = [x["roman"] for sh in seen["form"]["shots"] for x in sh["sentences"]]
            self.assertEqual(len(said), n)                                    # every line, by code
            self.assertTrue(all(x["voice"] == "देवनागरी" for sh in seen["form"]["shots"] for x in sh["sentences"]))
            first = seen["form"]["shots"][0]["sentences"][0]
            self.assertEqual(first["moves"][0]["points"], [[20.0, 30.0], [80.0, 80.0]])   # upar → neeche on the map
            self.assertEqual(seen["report"]["missing_voices"], 0)
            prompts = {sh["place"]: sh["visual"]["image_prompt"] for sh in seen["form"]["shots"] if not sh["visual"]["same_as"]}
            self.assertEqual(prompts, {"Baandh": "x" * 50, "Membrane": "y" * 50})   # the prompts the pictures were drawn from
            self.assertIn("code: form", summary["times"])
            self.assertEqual(summary["form"]["by"], "code")
            # what the lines say and the film could not show is listed, and a film with any is not ready for Navin
            # (21 December 2026)
            self.assertEqual(summary["form"]["unshown"], seen["report"]["gaps"][:60])
            self.assertEqual(summary["for_navin"]["unshown"], len(summary["form"]["unshown"]))
            self.assertEqual(summary["for_navin"]["ready"], summary["status"] == "ok" and not summary["form"]["unshown"])
            self.assertIn("BIE's code wrote film.json", tasks[-1])          # the review is told what not to fight
            self.assertIn("Jhilli is a wall: on one side upar; on the other neeche; across it ATP synthase", tasks[0])
            self.assertNotIn("MADE OF", tasks[1])                             # the one who reads the places off the picture is not told
            self.assertEqual((summary["banavat"]["cheezein"], summary["banavat"]["shak"]), (["Membrane"], []))
            self.assertGreater(summary["banavat"]["dekha"], 0)                # and code held the picture's map to it
            for name in ("maps.json", "voices.json", "shots.json", "needs.json", "form-report.json", "film.json", "banavat.json"):
                self.assertTrue((out / name).exists(), name)
            self.assertEqual(looks[:2], ["watch-1", "watch-1-again"])          # a frozen look is looked at again
            self.assertNotIn("stays still", json.dumps(summary.get("problems") or []))

    def test_the_fixed_form_is_written_checked_once_and_done_as_written(self):
        # the karo experiment (Navin, 26 December 2026): asked by redo "karo"; a form with a fault goes back once
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir, n = self._script_run(tmp)
            tags_dir = self._tags_run(tmp, n)
            out = tmp / "out"
            tasks, seen = [], {}

            def fake_run(cmd, **kw):
                if cmd[0] == "claude":
                    task, work = cmd[2], out / "work"
                    tasks.append(task)
                    if "Step 1 of 3" in task:
                        shots = json.loads((work / "shots.json").read_text(encoding="utf-8"))
                        lines = [l.split(". ", 1)[1] for l in (work / "lines.md").read_text().splitlines() if l]
                        pics = {"pictures": [{"id": "dam", "prompt": "x" * 50, "grid": False},
                                             {"id": "membrane", "prompt": "y" * 50, "grid": False}],
                                "shots": {sh["id"]: ("dam" if sh["world"] == "Baandh" else "membrane")
                                          for sh in shots if not sh["same_as"]}}
                        (work / "pictures.json").write_text(json.dumps(pics))
                        (work / "voices.json").write_text(json.dumps({l: "देवनागरी" for l in lines}, ensure_ascii=False))
                    elif "Step 2 of 3" in task:
                        maps = {"schema": "bie.world-map/1", "worlds": {
                            "Baandh": {"picture": "dam", "type": "cutaway", "at": {"upar": [20, 30], "neeche": [80, 80],
                                                                                   "Paani": [20, 30]}},
                            "Membrane": {"picture": "membrane", "type": "cutaway",
                                         "at": {"upar": [50, 20], "neeche": [50, 80], "ATP synthase": [60, 50]}}}}
                        (work / "maps.json").write_text(json.dumps(maps))
                    elif "The fixed form (karo)" in task:
                        (work / "karo.json").write_text(json.dumps({"schema": "bie.karo/1", "lines": {
                            str(k): [{"ghoome": "upar"}] for k in range(1, n + 1)}}))
                    elif "BIE's code checked" in task:
                        seen["fix"] = task
                        (work / "karo.json").write_text(json.dumps({"schema": "bie.karo/1", "lines": {
                            str(k): [{"chamke": "upar"}, {"likho": "ऊपर", "par": "neeche"}] for k in range(1, n + 1)}}))
                    elif "Step 3 of 3" in task:
                        seen["form"] = json.loads((work / "film.json").read_text(encoding="utf-8"))
                        seen["report"] = json.loads((work / "form-report.json").read_text(encoding="utf-8"))
                        (work / "review.md").write_text("fine")
                    return SimpleNamespace(returncode=0, stdout=json.dumps({"result": "ok", "session_id": "s1",
                                           "usage": {"input_tokens": 1, "output_tokens": 1}}), stderr="")
                return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")

            def fake_draw(prompts, folder, **kw):
                from PIL import Image
                (folder / "images").mkdir(parents=True, exist_ok=True)
                for p in prompts["prompts"]:
                    Image.new("RGB", (1600, 900), (90, 120, 60)).save(folder / "images" / f"{p['id']}.png")
                return {"status": "ok"}

            def fake_build(spec):
                page = spec.parent / "built" / "film.html"
                page.parent.mkdir(exist_ok=True)
                page.write_text("<html>")
                return {"page": str(page), "problems": [], "dream_problems": [], "missing": [], "cuts": [], "minutes": 1}

            def fake_look(page, folder):
                from PIL import Image
                (folder / "frames").mkdir(parents=True, exist_ok=True)
                Image.new("RGB", (64, 36)).save(folder / "frames" / "01-0000.5.jpg")
                return {"how": "film_look", "problems": [], "lines": [{"n": 1, "start": 0.0, "end": 1.2, "moving": 80}]}

            venv = tmp / "venv" / "bin"
            venv.mkdir(parents=True)
            args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET",
                                      language="Hinglish", chhaya=str(tags_dir), form="code", redo="karo")
            summary = vm_claude_film.run_film(args, run=fake_run, binary="claude", image_run=fake_draw, build=fake_build,
                                              look=fake_look, python=str(venv / "python"),
                                              measure_pair=lambda a, b: {"jump": 4.0, "face": None})
            self.assertIsNone(summary["error"], summary)
            self.assertIn("'upar' is not a cut part", seen["fix"])                 # the first form went back once
            self.assertEqual(summary["karo"]["problems_after"], 0)
            self.assertEqual(seen["report"]["karo"], list(range(1, n + 1)))       # every line done as written
            first = seen["form"]["shots"][0]["sentences"][0]
            self.assertEqual([x["kind"] for x in first["sketch"]], ["ring", "text"])
            self.assertEqual(first["moves"], [])                                  # nothing guessed from the dekhna

    def test_the_lines_code_wrote_from_the_soch_stand_and_a_maker_is_asked_only_for_the_rest(self):
        # promised 4 and 27 December 2026 ("To film banane wale ko andaja na pagana pade isiliye yeh kaam tha na"): the
        # tags run's soch-karo.json is the film's fixed form; the maker writes what code could not, and nothing over it
        for left in (True, False):
            with self.subTest(left=left), tempfile.TemporaryDirectory() as tmp:
                tmp = Path(tmp)
                run_dir, n = self._script_run(tmp)
                lines = [{"n": i, "kaam": ["naam"], "shape": "kram", "duniya": "Board", "cheezein": [], "kriya": "dikhna", "shabd": "x",
                          "raasta": "", "badlaav": "", "dekhna": "board par likha"} for i in range(1, n + 1)]
                tags_dir = self._tags_run(tmp, n, lines=lines)
                tags = json.loads((tags_dir / "tags-h11-6.json").read_text(encoding="utf-8"))
                tags["duniya"] = [{"naam": "Board", "scale": "abstract"}]
                (tags_dir / "tags-h11-6.json").write_text(json.dumps(tags), encoding="utf-8")
                board = {"tasveer": "neela", "cheezein": [{"naam": "Card", "card": "naap.board", "x": 50, "y": 50, "maan": {"panktiyan": 3, "dikhe": 0}}]}
                mine = {str(i): [{"badlo": "Card", "maan": {"dikhe": 1, "p1": f"a = {i}", "roshan_p": 1}}] + ([{"chamke": "Card"}] * 7 if i == 1 else []) for i in range(1, n + 1)}
                baaki = {str(n): ["'x': say in tak the very line that is written on Card"]} if left else {}
                if left:
                    mine[str(n)] = []
                (tags_dir / "soch-karo.json").write_text(json.dumps({"schema": "bie.soch-karo/1", "films": {"h11-6": {
                    "karo": {"schema": "bie.karo/1", "duniya": {"Board": board}, "lines": mine}, "bane": [i for i in range(1, n + 1) if str(i) not in baaki], "baaki": baaki, "naapne": n}}}), encoding="utf-8")
                out, tasks, seen = tmp / "out", [], {}

                def fake_run(cmd, **kw):
                    if cmd[0] == "claude":
                        task, work = cmd[2], out / "work"
                        tasks.append(task)
                        if "Step 1 of 3" in task:
                            seen["shots"] = json.loads((work / "shots.json").read_text(encoding="utf-8"))
                            said = [l.split(". ", 1)[1] for l in (work / "lines.md").read_text().splitlines() if l]
                            (work / "pictures.json").write_text(json.dumps({"pictures": [], "shots": {}}))
                            (work / "voices.json").write_text(json.dumps({l: "देवनागरी" for l in said}, ensure_ascii=False))
                        elif "Step 2 of 3" in task:
                            (work / "maps.json").write_text(json.dumps({"schema": "bie.world-map/1", "worlds": {}}))
                        elif "The fixed form (karo)" in task:
                            seen["asked"] = task
                            karo = json.loads((work / "karo.json").read_text(encoding="utf-8"))
                            seen["began"] = sorted(karo["lines"], key=int)
                            karo["lines"]["1"] = [{"chamke": "Card"}]                   # code's line, written over
                            karo["lines"][str(n)] = [{"badlo": "Teer", "maan": {"dikhe": 1}}]
                            karo["duniya"]["Board"]["cheezein"] = [{"naam": "Teer", "card": "naap.teer", "x": 50, "y": 84, "maan": {"maan": 5, "dikhe": 0}}]
                            (work / "karo.json").write_text(json.dumps(karo))
                        elif "Step 3 of 3" in task:
                            seen["karo"] = json.loads((work / "karo.json").read_text(encoding="utf-8"))
                            seen["report"] = json.loads((work / "form-report.json").read_text(encoding="utf-8"))
                            (work / "review.md").write_text("fine")
                        return SimpleNamespace(returncode=0, stdout=json.dumps({"result": "ok", "session_id": "s1", "usage": {"input_tokens": 1, "output_tokens": 1}}), stderr="")
                    return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")

                def fake_build(spec):
                    page = spec.parent / "built" / "film.html"
                    page.parent.mkdir(exist_ok=True)
                    page.write_text("<html>")
                    return {"page": str(page), "problems": [], "dream_problems": [], "missing": [], "cuts": [], "minutes": 1}

                def fake_look(page, folder):
                    from PIL import Image
                    (folder / "frames").mkdir(parents=True, exist_ok=True)
                    Image.new("RGB", (64, 36)).save(folder / "frames" / "01-0000.5.jpg")
                    return {"how": "film_look", "problems": [], "lines": [{"n": 1, "start": 0.0, "end": 1.2, "moving": 80}]}
                (tmp / "venv" / "bin").mkdir(parents=True)
                args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET", language="Hinglish",
                                          chhaya=str(tags_dir), form="code", redo="")
                summary = vm_claude_film.run_film(args, run=fake_run, binary="claude", image_run=lambda *a, **k: {"status": "ok"}, build=fake_build,
                                                  look=fake_look, python=str(tmp / "venv" / "bin" / "python"), measure_pair=lambda a, b: {"jump": 4.0, "face": None})
                self.assertIsNone(summary["error"], summary)
                self.assertEqual({x.get("by") for x in seen["shots"]}, {"cards"})                       # no picture is asked for
                self.assertEqual((summary["karo"]["by_code"], summary["karo"]["asked"], summary["karo"]["problems"]), (n - 1, 1, 0) if left else (n, 0, 0))
                self.assertEqual(seen["karo"]["lines"]["1"], mine["1"])                                # as code wrote it, eight things and all
                self.assertEqual(seen["report"]["karo"], list(range(1, n + 1)))
                if left:
                    self.assertIn("YOUR LINES ARE THESE AND NO OTHERS (1)", seen["asked"])
                    self.assertIn(f"- line {n}: 'x': say in tak the very line", seen["asked"])
                    self.assertEqual([x["naam"] for x in seen["karo"]["duniya"]["Board"]["cheezein"]], ["Card", "Teer"])      # his thing beside code's
                else:
                    self.assertNotIn("asked", seen)                                                    # nothing left: no AI is asked
                # the same film gone on from: its measuring lines are there again, and what the maker wrote is not asked for twice (rehearsal of 2.4 g V2, 1 January 2027: it came back as names on an empty ground)
                first, out = out, tmp / "phir"
                seen.pop("asked", None)
                seen.pop("karo")
                made = json.loads((first / "made.json").read_text(encoding="utf-8"))
                (first / "made.json").write_text(json.dumps(dict(made, done=[x for x in made["done"] if x != "review"])), encoding="utf-8")
                args = argparse.Namespace(**{**vars(args), "out": str(out), "resume_from": str(first)})
                summary = vm_claude_film.run_film(args, run=fake_run, binary="claude", image_run=lambda *a, **k: {"status": "ok"}, build=fake_build,
                                                  look=fake_look, python=str(tmp / "venv" / "bin" / "python"), measure_pair=lambda a, b: {"jump": 4.0, "face": None})
                self.assertIsNone(summary["error"], summary)
                self.assertNotIn("asked", seen)
                self.assertEqual((summary["karo"]["asked"], summary["karo"]["problems"]), (0, 0))
                self.assertEqual(seen["karo"]["lines"]["1"], mine["1"])
                self.assertEqual([x["naam"] for x in seen["karo"]["duniya"]["Board"]["cheezein"]], ["Card", "Teer"] if left else ["Card"])


class SciencePictures(unittest.TestCase):
    """Navin, 8 December 2026, on 11.6.3b (3 of 10): "tasveere bhi khilona jaisi lagi"."""

    def test_a_science_picture_is_asked_matte_and_natural(self):
        asked = ("16:9 photoreal structural-biology cutaway illustration of one mitochondrion, glossy but restrained, "
                 "soft even studio light, clean clear forms, on a calm plain very light background.")
        got = vm_claude_film.science_look(asked)
        self.assertNotIn("glossy but restrained", got)
        self.assertNotIn("studio light", got)
        self.assertIn("never glossy, plastic, waxy or toy-like", got)
        self.assertEqual(vm_claude_film.science_look(got), got)                  # asked once, not twice

    def test_an_analogy_model_keeps_its_model_look(self):
        dam = ("16:9 photoreal 3D cutaway render of a hydroelectric dam seen exactly from the side, like a museum model "
               "cut in half, on a plain soft light-grey studio background, clean clear forms")
        self.assertEqual(vm_claude_film.science_look(dam), dam)


if __name__ == "__main__":
    unittest.main()


class CodexBrain(unittest.TestCase):
    """Navin, 3 December 2026: "claude vm ko aur chatgpt vm ko bhi apne saman barabar le aao". The same film stage with
    Codex as the brain: read-only, no shell, no files; the skill and the work files in its message, its files taken back,
    film_check run by BIE and its findings sent back."""

    def test_the_message_holds_the_skill_its_references_the_form_and_the_golden_unless_held(self):
        import film_brain
        free = film_brain.context(vm_claude_film.held("h11-6-3c"))
        for name in ("SKILL.md", "references/golden-kaise-bana.md", "references/vyakaran.md", "references/tools.md",
                     "docs/roadmap/NIYAM.md", "studio_film.py (schema and instructions)",
                     "bie/brain/namuna_film/11.6.3a/film.json"):
            self.assertIn(name, free)
        self.assertNotIn('"dive":{"x":-1', free)                         # the golden form without its empty fields
        self.assertEqual(len(film_brain.golden_pictures(vm_claude_film.held("h11-6-3c"))), 15)
        held = film_brain.context(vm_claude_film.held("h11-6-3a"))
        for name in ("references/vyakaran.md", "references/golden-prompts.md", "references/golden-kaise-bana.md",
                     "bie/brain/namuna_film/11.6.3a/film.json"):
            self.assertNotIn(f'<file path=".claude/skills/bie-scene-planner/{name}"' if name.startswith("references")
                             else f'<file path="{name}"', held)
        self.assertIn("references/tools.md", held)
        self.assertEqual(film_brain.golden_pictures(vm_claude_film.held("h11-6-3a")), [])

    def test_only_the_steps_own_files_are_taken_and_json_must_parse(self):
        import film_brain
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            reply = ("<<<FILE film.json>>>\n{\"shots\": []}\n<<<END>>>\n<<<FILE pictures.json>>>\n{oops\n<<<END>>>\n"
                     "<<<FILE ../evil.sh>>>\nrm -rf /\n<<<END>>>\n<<<FILE placed.json>>>\n{}\n<<<END>>>\nDone.")
            written, bad = film_brain.take_files(reply, work, film_brain.STEP_FILES["plan"][1])
            self.assertEqual(written, ["film.json"])
            self.assertEqual(sorted(p.name for p in work.iterdir()), ["film.json"])
            self.assertTrue(any(b.startswith("pictures.json: not valid JSON") for b in bad))
            self.assertTrue(any(b.startswith("placed.json: this step does not write") for b in bad))
            self.assertEqual(len(bad), 2)                                   # a name with a path never matches a block
            fenced = "<<<FILE pictures.json>>>\n```json\n{\"pictures\": []}\n```\n<<<END>>>"
            self.assertEqual(film_brain.take_files(fenced, work, ["pictures.json"]), (["pictures.json"], []))
            self.assertEqual(json.loads((work / "pictures.json").read_text()), {"pictures": []})

    def test_ruled_pictures_and_frame_sheets(self):
        import film_brain
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            pics = tmp / "pictures"
            pics.mkdir()
            for stem in ("lab-1", "lab-2", "lab-3", "lab-4", "dam"):
                Image.new("RGB", (320, 180), (40, 90, 160)).save(pics / f"{stem}.png")
            made = film_brain.rule(pics)
            self.assertEqual(len(made), 5)
            ruled = Image.open(pics / "ruled" / "dam.jpg").convert("RGB")
            self.assertNotEqual(ruled.getpixel((160, 90)), (40, 90, 160))      # the 50 % lines cross in the middle
            listed = film_brain.ruled_images(tmp, {"pictures": [{"id": "lab", "grid": True}, {"id": "dam"}]})
            self.assertEqual([p.name for _, p in listed], ["lab-1.jpg", "lab-2.jpg", "lab-3.jpg", "lab-4.jpg", "dam.jpg"])
            frames = tmp / "frames"
            frames.mkdir()
            for line in range(1, 11):
                for k in range(8 if line == 1 else 2):
                    Image.new("RGB", (64, 36)).save(frames / f"{line:02d}-{line * 10 + k / 2:06.1f}.jpg")
            sheets = film_brain.sheets(frames, tmp / "sheets")
            self.assertEqual(len(sheets), 2)                       # line 1 wraps to two rows: 11 rows, 8 a sheet
            self.assertEqual(Image.open(sheets[0]).size, (320 * 6, (180 + 18) * 8))

    def test_the_stage_with_codex_plan_findings_placement_and_review(self):
        from unittest import mock
        import film_brain
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir = tmp / "run"
            run_dir.mkdir()
            (run_dir / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
            (run_dir / "script.json").write_text(json.dumps({"chapter_title": "T", "parts": parts()}), encoding="utf-8")
            out = tmp / "out"
            asked = []

            class Brain:
                def chat(self, *, model, messages, schema=None):
                    first = messages[1]["content"]
                    text = first[0]["text"]
                    images = len(first) - 1
                    asked.append((text.split("Step ")[1][:6] if "Step " in text else "?", len(messages), images))
                    work = out / "work"
                    if "Step 1 of 3" in text:
                        self.assertIn("<file path=\"{work}/lines.md\">", text)
                        self.assertIn("SKILL.md", messages[0]["content"])
                        lines = [l.split(". ", 1)[1] for l in (work / "lines.md").read_text().splitlines() if l]
                        film = {"shots": [{"id": "S1", "visual": {"type": "photo", "image_prompt": "a lab"},
                                           "sentences": [{"roman": r} for r in lines]}]}
                        pictures = {"pictures": [{"id": "lab", "prompt": "x" * 50, "grid": True}], "shots": {"S1": "lab-1"}}
                        body = (f"<<<FILE plan.md>>>\nthe story\n<<<END>>>\n<<<FILE film.json>>>\n{json.dumps(film)}\n"
                                f"<<<END>>>\n<<<FILE pictures.json>>>\n{json.dumps(pictures)}\n<<<END>>>\n"
                                "<<<FILE english.json>>>\n{}\n<<<END>>>\nplanned")
                    elif "Step 2 of 3" in text:
                        self.assertIn("<file path=\"{work}/pictures-report.json\">", text)
                        if len(messages) == 2:                  # the first answer in words only (job cx3)
                            body = "Revised points: PQ (43,47). film_check awaits BIE execution."
                        else:
                            last = messages[-1]["content"]
                            last = last if isinstance(last, str) else " ".join(x.get("text", "") for x in last)
                            self.assertIn("film.json: not sent", last)
                            film_now = (work / "film.json").read_text()
                            body = ('<<<FILE flips.json>>>\n{"lines": {"S1|0": ["lab-1.png", "lab-2.png"]}}\n<<<END>>>\n'
                                    f'<<<FILE film.json>>>\n{film_now}\n<<<END>>>\nplaced')
                    else:
                        self.assertIn("Step 3 of 3", text)
                        film_now = (work / "film.json").read_text()
                        body = ("<<<FILE review.md>>>\nline 1: fine\n<<<END>>>\n<<<FILE YAADEIN_NEW.md>>>\nlearned\n<<<END>>>\n"
                                f"<<<FILE film.json>>>\n{film_now}\n<<<END>>>")
                    return {"content": body, "usage": {"input_tokens": 100, "output_tokens": 20}}
            brain = Brain()
            brain.assertIn, brain.assertTrue = self.assertIn, self.assertTrue

            def fake_run(cmd, **kw):
                if cmd[0] == "ffmpeg":
                    from PIL import Image
                    Image.new("RGB", (64, 36)).save(cmd[-1]) if cmd[-1].endswith(".jpg") else Path(cmd[-1]).write_bytes(b"mp4")
                    return SimpleNamespace(returncode=0, stdout="", stderr="")
                if "film_tween.py" in " ".join(map(str, cmd)):
                    return SimpleNamespace(returncode=0, stdout=json.dumps({f"{cmd[4]}|{cmd[5]}": []}), stderr="")
                self.assertNotEqual(cmd[0], "claude")                       # no Claude session in a Codex film
                return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")

            def fake_draw(prompts, folder, **kw):
                from PIL import Image, ImageDraw
                (folder / "images").mkdir(parents=True, exist_ok=True)
                for p in prompts["prompts"]:
                    im = Image.new("RGB", (1672, 941), "white")
                    d = ImageDraw.Draw(im)
                    for box in ((0, 0, 833, 466), (841, 0, 1672, 466), (0, 474, 833, 941), (841, 474, 1672, 941)):
                        d.rectangle(box, fill=(90, 120, 60))
                    im.save(folder / "images" / f"{p['id']}.png")
                return {"status": "ok"}

            def fake_build(spec):
                page = spec.parent / "built" / "film.html"
                page.parent.mkdir(exist_ok=True)
                page.write_text("<html>")
                return {"page": str(page), "problems": [], "dream_problems": [], "missing": [], "cuts": [], "minutes": 1}

            def fake_watch(page, folder):
                folder.mkdir(parents=True, exist_ok=True)
                (folder / "film.mp4").write_bytes(b"mp4")
                return {"problems": [], "lines": [{"n": 1, "start": 0.0, "end": 2.0, "moving": 80}]}

            args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET",
                                      language="Hinglish", brain="codex")
            venv = tmp / "venv" / "bin"
            venv.mkdir(parents=True)
            found = [["lines: line 1: the form says 'x' where the script says 'y'"], [], [], [], []]
            with mock.patch.object(film_brain, "findings", side_effect=found):
                summary = vm_claude_film.run_film(args, run=fake_run, image_run=fake_draw, build=fake_build,
                                                  watch=fake_watch, python=str(venv / "python"),
                                                  measure_pair=lambda a, b: {"jump": 4.0, "face": None}, brain_client=brain)
            self.assertIsNone(summary["error"], summary)
            self.assertEqual(summary["brain"], "codex")
            self.assertTrue(summary["maker"].startswith("codex"))
            # plan twice (the findings round sends its answer and the findings back), then place, then review
            self.assertEqual([a[0] for a in asked], ["1 of 3", "1 of 3", "2 of 3", "2 of 3", "3 of 3"])
            self.assertEqual([a[1] for a in asked], [2, 4, 2, 4, 2])
            self.assertEqual(asked[0][2], 15)                                # the golden's pictures, to see its look
            self.assertEqual(asked[2][2], 4)                                 # the grid's four frames, ruled
            self.assertEqual(asked[4][2], 1)                                 # the frames on one sheet
            self.assertEqual([(s["step"], s["turn"]) for s in summary["steps"]],
                             [("plan", 1), ("plan", 2), ("place", 1), ("place", 2), ("review", 1)])
            self.assertEqual(summary["usage"], {"input_tokens": 500, "output_tokens": 100})
            self.assertEqual(summary["status"], "ok")
            for name in ("plan.md", "film.json", "flips.json", "review.md", "YAADEIN_NEW.md", "film.mp4", "film.html"):
                self.assertTrue((out / name).exists(), name)


class CodexSteps(unittest.TestCase):
    """Job cx3 (3 December 2026): Codex answered the placement and the review in words and sent no file."""

    def test_a_step_must_send_its_files_and_placed_only_with_parts(self):
        import film_brain
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "film.json").write_text(json.dumps({"shots": [{"id": "S1", "visual": {"type": "cutaway"}}]}))
            self.assertEqual(film_brain.needs("place", work), ("film.json",))
            (work / "film.json").write_text(json.dumps({"shots": [{"id": "S1", "visual": {"parts": [{"id": "pq"}]}}]}))
            self.assertEqual(film_brain.needs("place", work), ("film.json", "placed.json"))
            found = film_brain.missing("review", work, {"film.json"})
            self.assertEqual(len(found), 1)
            self.assertIn("review.md: not sent", found[0])
            self.assertEqual(film_brain.missing("review", work, {"film.json", "review.md"}), [])

    def test_redo_is_a_resumed_film_jobs_field(self):
        good = job(maker="codex", resume_from="https://example.org/run", redo="place,review")
        cmd = codex_vm.argv(codex_vm.validate(good), Path("/tmp/out"), python="py")
        self.assertEqual(cmd[cmd.index("--redo") + 1], "place,review")
        for bad in (job(redo="place"), job(resume_from="https://example.org/run", redo="place; rm"),
                    {**job(), "section": "studio", "stage": "script", "resume_from": "https://x.org/r", "redo": "place"}):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)


class AlmaariFilm(ChhayaRuns, unittest.TestCase):
    """Padav 5, kadam 3 (Navin's plan of 7 December 2026): one film run with the review step off, its pictures and their
    naksha from the almaari. BIE's eyes lay each picture's card on the place step's maps (a picture on the shelf is not
    asked about again; a new one gets a card); a picture keeps its id from run to run; no AI session runs."""

    def test_the_job_field_review_false_is_for_a_code_form_film(self):
        out = codex_vm.validate(job(chhaya="https://example.org/tags-run", form="code", review=False))
        self.assertIn("--no-review", codex_vm.argv(out, Path("/tmp/out"), python="py"))
        on = codex_vm.validate(job(chhaya="https://example.org/tags-run", form="code"))
        self.assertNotIn("--no-review", codex_vm.argv(on, Path("/tmp/out"), python="py"))
        with self.assertRaises(codex_vm.JobError):
            codex_vm.validate(job(review=False))                   # a film whose form the maker wrote keeps its review

    def test_a_run_publishes_a_picture_the_way_the_eyes_name_it(self):
        from bie.brain import aankh
        with tempfile.TemporaryDirectory() as tmp:
            from PIL import Image
            png = Path(tmp) / "a.png"
            Image.new("RGB", (160, 90), (200, 40, 40)).save(png)
            self.assertEqual(vm_claude_film._jpeg(png), aankh.jpeg_bytes(png))

    def _run(self, tmp, out, *, resume="", no_review=False, shelf=None, said=None, form_again="", place_fresh=False, client=None):
        """One film run with stand-ins: the maker plans and maps two worlds, the pictures are plain, the eyes run here."""
        from bie.brain import aankh
        run_dir, n = self._script_run(tmp) if not (tmp / "run").exists() else (tmp / "run", None)
        tags_dir = tmp / "tags" if (tmp / "tags").exists() else self._tags_run(tmp, n)
        said = said if said is not None else {"tasks": [], "looks": [], "eyes": []}

        def fake_run(cmd, **kw):
            if cmd[0] == "claude":
                task, work = cmd[2], out / "work"
                said["tasks"].append(task)
                said.setdefault("cmds", []).append(list(cmd))
                if "Step 1 of 3" in task:
                    shots = json.loads((work / "shots.json").read_text(encoding="utf-8"))
                    lines = [l.split(". ", 1)[1] for l in (work / "lines.md").read_text().splitlines() if l]
                    (work / "plan.md").write_text("none")
                    (work / "pictures.json").write_text(json.dumps({
                        "pictures": [{"id": "dam", "prompt": "x" * 50, "grid": False},
                                     {"id": "membrane", "prompt": "y" * 50, "grid": False}],
                        "shots": {sh["id"]: ("dam" if sh["world"] == "Baandh" else "membrane")
                                  for sh in shots if not sh["same_as"]}}))
                    (work / "english.json").write_text(json.dumps({l: "E" for l in lines}))
                    (work / "voices.json").write_text(json.dumps({l: "देवनागरी" for l in lines}, ensure_ascii=False))
                elif "Step 2 of 3" in task:
                    (work / "maps.json").write_text(json.dumps({"schema": "bie.world-map/1", "worlds": {
                        "Baandh": {"picture": "dam", "type": "cutaway", "at": {"upar": [20, 30], "neeche": [80, 80]},
                                   "clear": [[50, 50]]},
                        "Membrane": {"picture": "membrane", "type": "cutaway", "at": {"ATP synthase": [60, 50]}}}}))
                elif "Step 3 of 3" in task:
                    (work / "review.md").write_text("fine")
                elif "reworded lines of this film" in task and said.get("writes", True):
                    voices, english = (json.loads((work / name).read_text(encoding="utf-8")) for name in ("voices.json", "english.json"))
                    for n, line in re.findall(r"(?m)^- line (\d+): (.*)$", task):
                        voices.setdefault(line, "नई"), english.setdefault(line, "E")
                    (work / "voices.json").write_text(json.dumps(voices, ensure_ascii=False), encoding="utf-8")
                    (work / "english.json").write_text(json.dumps(english), encoding="utf-8")
                return SimpleNamespace(returncode=0, stdout=json.dumps({"result": "ok", "session_id": "s1",
                                       "usage": {"input_tokens": 1, "output_tokens": 1}}), stderr="")
            if cmd[2:5] == ["-m", "bie.brain.aankh", "lay"]:         # the eyes, here in this test's python
                said["eyes"].append(cmd[5])
                report = aankh.lay(cmd[5], shelf or (tmp / "no-shelf"))
                return SimpleNamespace(returncode=0, stdout=json.dumps(report), stderr="")
            return SimpleNamespace(returncode=0, stdout="4.10.0\n", stderr="")

        def fake_draw(prompts, folder, **kw):
            from PIL import Image
            (folder / "images").mkdir(parents=True, exist_ok=True)
            for k, p in enumerate(prompts["prompts"]):
                im = Image.new("RGB", (1600, 900), (90, 120, 60 + 40 * k))
                im.paste((240, 240, 240), (300, 300, 700, 600))
                im.save(folder / "images" / f"{p['id']}.png")
            return {"status": "ok"}

        def fake_build(spec):
            page = spec.parent / "built" / "film.html"
            page.parent.mkdir(exist_ok=True)
            page.write_text("<html>")
            return {"page": str(page), "problems": [], "dream_problems": [], "missing": [], "cuts": [], "minutes": 1}

        def fake_look(page, folder):
            from PIL import Image
            (folder / "frames").mkdir(parents=True, exist_ok=True)
            Image.new("RGB", (64, 36)).save(folder / "frames" / "01-0000.5.jpg")
            said["looks"].append(folder.name)
            return {"how": "film_look", "problems": [], "lines": [{"n": 1, "start": 0.0, "end": 1.2, "moving": 80,
                                                                    "still": 0.0}]}

        venv = tmp / "venv" / "bin"
        venv.mkdir(parents=True, exist_ok=True)
        args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET",
                                  language="Hinglish", chhaya=str(tags_dir), form="code", resume_from=resume, redo="",
                                  no_review=no_review, form_again=form_again, place_fresh=place_fresh)
        summary = vm_claude_film.run_film(args, run=fake_run, binary="claude", image_run=fake_draw, build=fake_build,
                                          look=fake_look, python=str(venv / "python"), client=client,
                                          measure_pair=lambda a, b: {"jump": 4.0, "face": None})
        return summary, said

    def test_the_eyes_that_drew_a_picture_place_it_and_the_maker_only_what_is_left(self):
        # 31 December 2026: a session of the maker for the points of one picture was 2.5 minutes and three million tokens (job bi5-a)
        asked = []

        class Eyes:
            def __init__(self, blind=""):
                self.blind = blind

            def chat(self, model, messages, schema):
                said = messages[0]["content"][0]["text"]
                asked.append(said)
                names = [x[2:] for x in said.splitlines() if x.startswith("- ")]
                return {"content": json.dumps({"kind": "cutaway", "places": [{"name": n, "seen": n != self.blind, "points": [{"x": 10 + 7 * k, "y": 50}]} for k, n in enumerate(names)],
                                               "parts": [], "flow": [{"x": 10, "y": 50}, {"x": 90, "y": 50}], "clear": [{"x": 50, "y": 10}], "wrong": ""}), "usage": {"input_tokens": 9, "output_tokens": 1}}
        with tempfile.TemporaryDirectory() as tmp:
            summary, said = self._run(Path(tmp), Path(tmp) / "out", client=Eyes())
            self.assertIsNone(summary["error"], summary)
            self.assertEqual((summary["jagah"]["worlds"], summary["jagah"]["baaki"], len(asked)), (2, {}, 2))
            self.assertFalse([c for c in said["cmds"] if "Step 2 of 3" in c[2]])
        with tempfile.TemporaryDirectory() as tmp:
            summary, said = self._run(Path(tmp), Path(tmp) / "out", client=Eyes("ATP synthase"))
            self.assertIn("ATP synthase: not found", summary["jagah"]["baaki"]["Membrane"])
            self.assertEqual(len([c for c in said["cmds"] if "Step 2 of 3" in c[2]]), 1)
            needs = json.loads((Path(tmp) / "out" / "needs.json").read_text(encoding="utf-8"))
            maps = json.loads((Path(tmp) / "out" / "maps-ai.json").read_text(encoding="utf-8"))["worlds"]
            self.assertEqual((sorted(needs), sorted(maps)), (["Baandh", "Membrane"], ["Baandh", "Membrane"]))

    def _ghar(self, tmp, worlds, names=("upar", "neeche", "Paani")):
        """The tags run's folder with the pictures its heading had drawn once for all its films (bie/brain/chitra_suchi.py)."""
        from PIL import Image
        run_dir, n = self._script_run(tmp)
        tags = self._tags_run(tmp, n)
        at = {"Baandh": {x: [20 + 30 * k, 40] for k, x in enumerate(names)}, "Membrane": {x: [60, 50] for x in ("ATP synthase", "upar", "neeche")}}
        (tags / "chitra").mkdir()
        for w in worlds:
            Image.new("RGB", (1600, 900), (120, 150, 90)).save(tags / "chitra" / f"ghar-{w.lower()}.jpg")
        (tags / "chitra.json").write_text(json.dumps({"pictures": [{"id": f"ghar-{w.lower()}", "world": w, "prompt": "p " * 40} for w in worlds]}), encoding="utf-8")
        (tags / "chitra-maps.json").write_text(json.dumps({"worlds": {w: {"picture": f"ghar-{w.lower()}", "type": "cutaway", "at": at[w], "clear": [[50, 10]]} for w in worlds}}), encoding="utf-8")
        return n

    def test_a_film_whose_heading_has_its_pictures_asks_for_none(self):
        # 31 December 2026: the five films of 11.7.2 stood in 21 worlds and would have had 39 pictures drawn
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            self._ghar(tmp, ("Baandh", "Membrane"))
            summary, said = self._run(tmp, tmp / "out")
            self.assertIsNone(summary["error"], summary)
            self.assertEqual(summary["ghar"], {"worlds": 2, "baaki": {}})
            plan = said["cmds"][0][2]
            self.assertIn("were drawn once for all the films of this heading", plan)
            self.assertNotIn("pictures.json", plan)
            self.assertFalse([c for c in said["cmds"] if "Step 2 of 3" in c[2]])
            self.assertEqual((summary["pictures"]["wanted"], summary["pictures"]["made"]), (0, 0))
            shown = json.loads((tmp / "out" / "pictures.json").read_text(encoding="utf-8"))
            self.assertEqual(sorted(p["id"] for p in shown["pictures"]), ["ghar-baandh", "ghar-membrane"])
            self.assertEqual(set(shown["shots"].values()), {"ghar-baandh", "ghar-membrane"})
            self.assertEqual(sorted(p.name for p in (tmp / "out" / "pictures").glob("ghar-*")), ["ghar-baandh.jpg", "ghar-membrane.jpg"])
            maps = json.loads((tmp / "out" / "maps-ai.json").read_text(encoding="utf-8"))["worlds"]
            self.assertEqual(maps["Baandh"]["at"]["upar"], [20, 40])

    def test_a_world_whose_picture_lacks_a_name_is_still_the_makers(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            self._ghar(tmp, ("Baandh", "Membrane"), names=("upar", "Paani"))
            summary, said = self._run(tmp, tmp / "out")
            self.assertIsNone(summary["error"], summary)
            self.assertIn("neeche", summary["ghar"]["baaki"]["Baandh"])
            plan, place = said["cmds"][0][2], next(c[2] for c in said["cmds"] if "Step 2 of 3" in c[2])
            self.assertIn('world "Baandh"', plan)
            self.assertNotIn('world "Membrane"', plan)
            self.assertIn("ghar-... pictures are placed already", place)
            maps = json.loads((tmp / "out" / "maps-ai.json").read_text(encoding="utf-8"))["worlds"]
            self.assertEqual((maps["Baandh"]["picture"], sorted(maps)), ("dam", ["Baandh", "Membrane"]))
            self.assertEqual(sorted(json.loads((tmp / "out" / "needs.json").read_text(encoding="utf-8"))), ["Baandh", "Membrane"])

    def test_place_fresh_runs_the_place_step_in_a_session_of_its_own(self):
        # job t1b (19 December 2026): the place step began each call with the plan's 206 thousand tokens
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            summary, said = self._run(tmp, tmp / "out", place_fresh=True)
            self.assertIsNone(summary["error"], summary)
            self.assertTrue(summary["place_fresh"])
            place = next(c for c in said["cmds"] if "Step 2 of 3" in c[2])
            self.assertNotIn("--resume", place)                                   # a new session for placing
            self.assertTrue(place[2].startswith(vm_claude_film.PLACE_FRESH[:60]))
            self.assertNotIn("planned and placed", place[2])                      # not the resumed run's preface
            review = next(c for c in said["cmds"] if "Step 3 of 3" in c[2])
            self.assertEqual(review[review.index("--resume") + 1], "s1")          # the review goes on from placing
            plain, said2 = self._run(tmp, tmp / "out2")
            place2 = next(c for c in said2["cmds"] if "Step 2 of 3" in c[2])
            self.assertIn("--resume", place2)                                     # as before when not asked
            self.assertNotIn("place_fresh", plain)

    def _khel_ki(self, tmp, others, shabd=False):
        """A film whose lines stand on its game's own world, but for ``others`` of them at its start. ``shabd``: the form's run has asked for the words and the English of its lines."""
        run_dir, n = self._script_run(tmp)
        tags = self._tags_run(tmp, n, lines=[
            {"n": i, "kaam": ["dava"], "shape": "kram", "duniya": "Baandh" if i <= others else "Dhaara: Gaon", "cheezein": ["Paani"],
             "kriya": "aana-jaana", "shabd": "x", "raasta": "upar → neeche", "badlaav": "", "dekhna": "paani neeche bahe", "kahin": "dropped"}
            for i in range(1, n + 1)])
        if shabd:
            from bie.brain import bolo_kosh, studio_script
            read = lambda name: json.loads((run_dir / name).read_text(encoding="utf-8"))
            said = [x["roman"] for x in studio_script.film_questions(read("script.json"), read("chapter_map.json"), wanted=["h11-6"])["questions"][0]["teacher_lines"]]
            (tags / "shabd.json").write_text(json.dumps({"bolo": {w: "शब्द" for w in bolo_kosh.anjaan(said)}, "english": {x: "E" for x in said}}, ensure_ascii=False), encoding="utf-8")
        summary, said = self._run(tmp, tmp / "out")
        self.assertIsNone(summary["error"], summary)
        return n, summary, said, json.loads((tmp / "out" / "shots.json").read_text(encoding="utf-8"))

    def test_a_film_its_game_already_shows_asks_only_for_what_is_left(self):
        # job bi5-a (30 December 2026): one picture to ask for, and 24 calls to find out whose the other 20 lines were
        with tempfile.TemporaryDirectory() as tmp:
            n, summary, said, shots = self._khel_ki(Path(tmp), 1)
            self.assertEqual([x.get("by") for x in shots], [None, "game"])
            plan, place = said["cmds"][0][2], next(c for c in said["cmds"] if "Step 2 of 3" in c[2])
            self.assertIn(f"already shows {n - 1} of them", plan)
            self.assertIn('shot S1 (lines 1, world "Baandh")', plan)
            self.assertIn("pictures.json", plan)
            for gone in ("fixes.json: {", "read .claude/skills/bie-scene-planner/SKILL.md and the files it names", "film_check"):
                self.assertNotIn(gone, plan)
            self.assertLess(len(plan), len(vm_claude_film.PLAN_CHHAYA_CODE + vm_claude_film.PLAN_FORM_CODE))
            self.assertNotIn("--resume", place)                                   # placing one picture needs nothing of the plan's session
            self.assertIn("are the game's, not yours to read", place[2])
            self.assertEqual(summary["khel_ka"], {"lines": n - 1, "pictures_left": 1})

    def test_a_film_wholly_on_its_games_world_asks_for_words_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            n, summary, said, shots = self._khel_ki(Path(tmp), 0)
            plan = said["cmds"][0][2]
            self.assertNotIn("pictures.json", plan)
            for part in ("english.json", "voices.json"):
                self.assertIn(part, plan)
            self.assertFalse([c for c in said["cmds"] if "Step 2 of 3" in c[2]])  # there is no picture whose places could be read
            self.assertEqual(summary["khel_ka"], {"lines": n, "pictures_left": 0})

    def test_a_film_whose_words_are_known_too_asks_for_nothing(self):
        # 31 December 2026: the plan was 7.4 of the 22.4 minutes of job bi5-a; its voice is code's, its English was asked with the form
        with tempfile.TemporaryDirectory() as tmp:
            n, summary, said, shots = self._khel_ki(Path(tmp), 0, shabd=True)
            self.assertEqual(summary["own_voices"], {"lines": n, "english": n, "of": n, "words": []})
            self.assertFalse([c for c in said["cmds"] if c[0] == "claude" and ("Step 1 of 3" in c[2] or "Step 2 of 3" in c[2])])
            self.assertIn("none asked", summary["plan"])
            voices = json.loads((Path(tmp) / "out" / "voices.json").read_text(encoding="utf-8"))
            self.assertEqual(len(voices), n)
            self.assertTrue(all(any("\u0900" <= c <= "\u097f" for c in v) for v in voices.values()))

    def test_with_a_picture_left_to_ask_for_the_known_words_are_kept(self):
        with tempfile.TemporaryDirectory() as tmp:
            n, summary, said, shots = self._khel_ki(Path(tmp), 1, shabd=True)
            self.assertIn("keep them, add only the lines it lacks", said["cmds"][0][2])
            self.assertNotIn("plan", summary)

    def test_a_film_with_more_lines_elsewhere_is_planned_as_before(self):
        shots = [{"id": "S1", "world": "a", "same_as": "", "lines": [1, 2, 3]}, {"id": "S2", "world": "Dhaara: b", "same_as": "", "lines": [4, 5], "by": "game"}]
        self.assertEqual(vm_claude_film.baaki_kaam(shots), {})
        self.assertEqual(vm_claude_film.baaki_kaam([x for x in shots if x["id"] == "S1"]), {})
        self.assertEqual(vm_claude_film.baaki_kaam([dict(shots[0], lines=[1], by="cards"), shots[1]])["shots"], [])
        # a film of measuring lines and the photo-look stage alone has no picture to plan (rehearsal of 2.4 g, 31 December 2026: a maker was asked for none)
        self.assertEqual(vm_claude_film.baaki_kaam([dict(shots[0], by="cards"), {"id": "S3", "world": "Manch: Car", "same_as": "", "lines": [4]}])["shots"], [])
        self.assertEqual(vm_claude_film.baaki_kaam([dict(shots[0], by="cards"), {"id": "S3", "world": "Manch: Car", "same_as": "", "lines": [4]}, dict(shots[0], id="S4", world="b")]), {})

    def test_the_job_field_place_fresh_is_for_a_claude_film(self):
        out = codex_vm.validate(job(chhaya="https://example.org/tags-run", form="code", place_fresh=True))
        self.assertIn("--place-fresh", codex_vm.argv(out, Path("/tmp/out"), python="py"))
        self.assertNotIn("--place-fresh", codex_vm.argv(codex_vm.validate(job()), Path("/tmp/out"), python="py"))
        for bad in (job(place_fresh="yes"), job(maker="codex", place_fresh=True),
                    {**job(), "stage": "khel", "place_fresh": True}):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)

    def test_a_new_picture_gets_a_card_and_the_next_run_takes_it_from_the_almaari_with_no_ai(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            first, said = self._run(tmp, tmp / "out1")
            self.assertIsNone(first["error"], first)
            self.assertEqual(first["almaari"], {"from_almaari": 0, "new_cards": 2, "filled": [], "missing": [],
                                                "faces_by_eyes": first["almaari"]["faces_by_eyes"], "sam": False})
            cards = sorted((tmp / "out1" / "cards").glob("*.json"))
            self.assertEqual([c.stem for c in cards], ["dam", "membrane"])          # published for the shelf
            made = json.loads((tmp / "out1" / "made.json").read_text(encoding="utf-8"))
            for c in cards:                                     # a card's id is its picture's published JPEG
                card = json.loads(c.read_text(encoding="utf-8"))
                data = (tmp / "out1" / "pictures" / f"{c.stem}.jpg").read_bytes()
                self.assertEqual(card["id"], vm_claude_film._sha1(data))
                self.assertEqual(made["ids"][c.stem], card["id"])
                self.assertEqual(card["source"]["at"], "ai-place")
            self.assertEqual(json.loads((tmp / "out1" / "maps-ai.json").read_text(encoding="utf-8"))["worlds"]["Baandh"]
                             ["clear"], [[50, 50]])                               # the AI's own maps kept beside
            laid = json.loads((tmp / "out1" / "maps.json").read_text(encoding="utf-8"))
            self.assertNotEqual(laid["worlds"]["Baandh"]["clear"], [[50, 50]])      # the eyes' clear places
            self.assertEqual(laid["cards"]["dam"]["from"], "aankh")
            self.assertEqual(sum("Step 3 of 3" in t for t in said["tasks"]), 1)     # the first run was reviewed

            shelf = tmp / "shelf"
            shelf.mkdir()
            for c in cards:
                (shelf / c.name).write_bytes(c.read_bytes())
            second, said2 = self._run(tmp, tmp / "out2", resume=str(tmp / "out1"), no_review=True, shelf=shelf)
            self.assertIsNone(second["error"], second)
            self.assertEqual(said2["tasks"], [])                                    # no AI session at all
            self.assertEqual(second["review"], "off")
            self.assertEqual(said2["looks"], ["watch-1"])                           # built and looked at once
            self.assertEqual(second["almaari"]["from_almaari"], 2)
            self.assertEqual(second["almaari"]["new_cards"], 0)
            self.assertIn("gaps", second["form"])                                  # code wrote the form again
            self.assertNotIn("claude: review", second.get("times") or {})
            self.assertFalse((tmp / "out2" / "cards").exists())                     # nothing new for the shelf
            self.assertTrue((tmp / "out1" / "review.md").exists())
            self.assertFalse((tmp / "out2" / "review.md").exists())                 # the first run's notes stay there
            made2 = json.loads((tmp / "out2" / "made.json").read_text(encoding="utf-8"))
            self.assertEqual(made2["ids"], made["ids"])                             # the pictures keep their ids
            self.assertNotIn("review", made2["done"])
            for stem in ("dam", "membrane"):
                self.assertEqual((tmp / "out2" / "pictures" / f"{stem}.jpg").read_bytes(),
                                 (tmp / "out1" / "pictures" / f"{stem}.jpg").read_bytes())

    def test_a_passed_film_is_continued_and_only_the_shots_its_notes_name_are_formed_again(self):
        # Navin, 11 December 2026, on job b3: "Maine original mein bas teen changes karne ko bola tha ... Original was
        # ok in all other aspects"
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            first, _ = self._run(tmp, tmp / "out1")
            self.assertIsNone(first["error"], first)
            passed = json.loads((tmp / "out1" / "film.json").read_text(encoding="utf-8"))
            ids = [sh["id"] for sh in passed["shots"]]
            self.assertGreaterEqual(len(ids), 2)
            for sh in passed["shots"]:                   # what he saw: marked, so a shot formed again loses the mark
                sh["visual"]["passed_by_navin"] = True
            (tmp / "out1" / "film.json").write_text(json.dumps(passed, ensure_ascii=False), encoding="utf-8")
            second, said = self._run(tmp, tmp / "out2", resume=str(tmp / "out1"), no_review=True, form_again=ids[1])
            self.assertIsNone(second["error"], second)
            self.assertEqual(said["tasks"], [])
            film = json.loads((tmp / "out2" / "film.json").read_text(encoding="utf-8"))
            marked = {sh["id"]: bool(sh["visual"].get("passed_by_navin")) for sh in film["shots"]}
            self.assertFalse(marked[ids[1]])                                         # formed again by today's code
            self.assertTrue(all(marked[i] for i in ids if i != ids[1]))              # the rest exactly as he passed it
            self.assertEqual(second["form"]["kept"]["formed_again"], [ids[1]])
            self.assertEqual(second["form_again"], [ids[1]])
            bad, _ = self._run(tmp, tmp / "out3", form_again=ids[1])                 # nothing passed to continue
            self.assertIn("form_again", bad["error"])

    def test_a_planned_film_takes_the_scripts_new_words(self):
        # NIYAM S-21 (27 December 2026): 60 of heading 2.2's 201 lines were reworded after its films were planned and drawn
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            first, _ = self._run(tmp, tmp / "out1")
            self.assertIsNone(first["error"], first)
            script = json.loads((tmp / "run" / "script.json").read_text(encoding="utf-8"))
            point = next(p for part in script["parts"] if part.get("section") == "11.6" for p in part["points"])
            point["says"][0] = "Jab gaadi apni direction reverse karti hai, uski velocity zero hoti hai."
            point["english"] = ["When the car reverses direction, its velocity is zero."] + [x for x in point["says"][1:]]
            (tmp / "run" / "script.json").write_text(json.dumps(script), encoding="utf-8")
            second, said = self._run(tmp, tmp / "out2", resume=str(tmp / "out1"), no_review=True)
            self.assertIsNone(second["error"], second)
            self.assertEqual(len(said["tasks"]), 1)                                  # only the new words, no new plan
            self.assertIn("- line 1: Jab gaadi apni direction reverse karti hai", said["tasks"][0])
            self.assertIn("its English: When the car reverses direction, its velocity is zero.", said["tasks"][0])
            self.assertIn("its shabd 'x' is no longer said", said["tasks"][0])
            self.assertEqual(second["reworded"], {"lines": [1]})
            english = json.loads((tmp / "out2" / "english.json").read_text(encoding="utf-8"))
            self.assertEqual(english[point["says"][0]], point["english"][0])          # the writer's own English stands
            film = json.loads((tmp / "out2" / "film.json").read_text(encoding="utf-8"))
            line = film["shots"][0]["sentences"][0]
            self.assertEqual((line["roman"], line["voice"]), (point["says"][0], bolo_kosh.bolo(point["says"][0])[0]))      # code knows its words
            self.assertNotIn("SKILL.md", said["tasks"][0])                           # one line's word needs no planner's skill
            for stem in ("dam", "membrane"):                                         # no picture is drawn again
                self.assertEqual((tmp / "out2" / "pictures" / f"{stem}.jpg").read_bytes(),
                                 (tmp / "out1" / "pictures" / f"{stem}.jpg").read_bytes())
            # a chhaya that keeps the lines it was made on is carried over to them, a sentence more included
            tags = json.loads((tmp / "tags" / "tags-h11-6.json").read_text(encoding="utf-8"))
            old = [s["roman"] for shot in json.loads((tmp / "out1" / "film.json").read_text(encoding="utf-8"))["shots"]
                   for s in shot["sentences"]]
            for row, line in zip(tags["lines"], old):
                row["says"] = line
            (tmp / "tags" / "tags-h11-6.json").write_text(json.dumps(tags, ensure_ascii=False), encoding="utf-8")
            (tmp / "tags" / "SUMMARY.json").write_text(json.dumps({"films": ["h11-6"]}), encoding="utf-8")
            point["says"][0], point["english"][0] = old[0] + " Yeh zhublati dhyan rakho.", old[0] + " Keep this in mind."
            (tmp / "run" / "script.json").write_text(json.dumps(script), encoding="utf-8")
            more, said = self._run(tmp, tmp / "out4", resume=str(tmp / "out1"), no_review=True)
            self.assertIsNone(more["error"], more)
            self.assertEqual(more["chhaya"]["carried"], [2])
            self.assertEqual(more["reworded"], {"lines": [2]})
            rows = json.loads((tmp / "out4" / "chhaya.json").read_text(encoding="utf-8"))["lines"]
            self.assertEqual((len(rows), rows[1]["duniya"], rows[1]["raasta"]), (len(old) + 1, rows[0]["duniya"], ""))
            silent, _ = self._run(tmp, tmp / "out3", resume=str(tmp / "out1"), no_review=True,
                                  said={"tasks": [], "looks": [], "eyes": [], "writes": False})
            self.assertIn("lines 2 have no voice", silent["error"])                  # never a film with a silent line

    def test_a_script_of_more_lines_keeps_its_own_form(self):
        # film 11.6 part c (31 December 2026): its 30 lines became 32 with a form of their own, and the form of the 30 was laid over them: from line 10 on every line showed what belongs to another
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            put = lambda name, data: (work / name).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            put("film.json", {"shots": [{"sentences": [{"roman": x} for x in ("Ek.", "Do.", "Teen.")]}]})
            put("shots.json", [{"id": "S1", "world": "Baag"}, {"id": "S2", "world": "Dukaan"}]), put("pictures.json", {"pictures": [], "shots": {"S1": "baag", "S2": "dukaan"}})
            now = {"teacher_lines": [{"roman": x} for x in ("Ek.", "Do, yahan.", "Do, wahan.", "Teen.")]}
            shots = [{"id": "S1", "world": "Baag"}, {"id": "S2", "world": "Chhat"}, {"id": "S3", "world": "Dukaan"}]
            mine = {"shots.json": json.dumps(shots).encode()}
            self.assertEqual(vm_claude_film.dusri_lines(work, now, mine), {"number": {1: 1, 3: 4}, "was": 3, "bina": ["S2"]})
            self.assertEqual(json.loads((work / "pictures.json").read_text(encoding="utf-8"))["shots"], {"S1": "baag", "S3": "dukaan"})      # each place keeps the picture it had
            same = {"teacher_lines": [{"roman": x} for x in ("Ek.", "Do.", "Teen.")]}
            self.assertEqual((vm_claude_film.dusri_lines(work, same, mine), vm_claude_film.dusri_lines(work, now, {})), ({}, {}))

    def test_a_run_gone_on_from_gets_codes_own_worlds_as_code_makes_them_now(self):
        # 11.7.2 b (31 December 2026): what was mended in a world that code draws came back unmended, for the old run's dhaara.json was laid over the new one
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            put = lambda name, data: (work / name).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            shots, world = [{"id": "S1", "world": "Dhaara: Ghadi", "lines": [1, 2]}], lambda **k: {"shots": {"Dhaara: Ghadi": {"id": "jod-1", "lines": {"1": [], "2": []}, **k}}}
            naya = {"shots.json": json.dumps(shots).encode(), "dhaara.json": json.dumps(world(naya=1)).encode()}
            put("shots.json", shots), put("dhaara.json", world())
            self.assertTrue(vm_claude_film.apni_duniya(work, naya))
            self.assertEqual(json.loads((work / "dhaara.json").read_text(encoding="utf-8")), world(naya=1))
            self.assertFalse(vm_claude_film.apni_duniya(work, naya))                       # the same: nothing to do
            for other in ({**naya, "shots.json": json.dumps([{**shots[0], "lines": [1]}]).encode()}, {**naya, "dhaara.json": json.dumps(world(lines={"1": []})).encode()}, {"shots.json": naya["shots.json"]}):
                put("dhaara.json", world())
                self.assertFalse(vm_claude_film.apni_duniya(work, other))                  # other lines, other pictures: the old one stays
                self.assertEqual(json.loads((work / "dhaara.json").read_text(encoding="utf-8")), world())

    def test_only_what_code_cannot_say_is_asked(self):
        with tempfile.TemporaryDirectory() as tmp:
            work, lines = Path(tmp), ["Gaadi chalti hai.", "Zhublati gaadi.", "Purani line."]
            put = lambda name, data: (work / name).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            q = {"teacher_lines": [{"roman": x} for x in lines]}
            put("voices.json", {lines[2]: "पुरानी लाइन।"}), put("english.json", {lines[2]: "An old line."}), put("chhaya.json", {"lines": [{"n": n, "shabd": w} for n, w in enumerate(("Gaadi", "Zhublati", "kahin nahi"), 1)]})
            new = vm_claude_film.bina_awaaz_ki(work, q)
            vm_claude_film.own_voices(q, work)
            got = vm_claude_film.reworded(work, q, new)
            self.assertEqual([(x["n"], x["voice"], x["english"], x["shabd"]) for x in got], [(1, True, "", ""), (2, False, "", "")])      # the old line's word is as it was
            self.assertIn("its voice stands", vm_claude_film.new_words_task(work, got))
            put("english.json", {x: "E" for x in lines})
            self.assertEqual([x["n"] for x in vm_claude_film.reworded(work, q, new)], [2])      # line 1 lacks nothing: nobody is asked for it

    def test_a_continued_film_keeps_its_own_picture_cards(self):
        # job b6b (11 December 2026): the eyes, run again on b2's pictures, grew L4's "Thylakoid membrane" where b2's
        # own card had SAM's clean cut; a continued film now lays the cards its earlier run wrote
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            first, _ = self._run(tmp, tmp / "out1")
            self.assertIsNone(first["error"], first)
            card = json.loads((tmp / "out1" / "cards" / "dam.json").read_text(encoding="utf-8"))
            card["naksha"]["areas"] = {"upar": {"poly": [[10, 20], [30, 20], [30, 40]], "box": [10, 20, 30, 40],
                                                "share": 2.0, "by": "sam"}}
            card["naksha"]["areas_v"] = aankh_areas_v()
            (tmp / "out1" / "cards" / "dam.json").write_text(json.dumps(card), encoding="utf-8")   # what b2's eyes saw
            second, said = self._run(tmp, tmp / "out2", resume=str(tmp / "out1"), no_review=True)  # no shelf at all
            self.assertIsNone(second["error"], second)
            self.assertEqual(said["tasks"], [])
            self.assertEqual((second["almaari"]["from_almaari"], second["almaari"]["new_cards"]), (2, 0))
            laid = json.loads((tmp / "out2" / "maps.json").read_text(encoding="utf-8"))
            self.assertEqual(laid["worlds"]["Baandh"]["areas"]["upar"]["poly"], [[10, 20], [30, 20], [30, 40]])
            self.assertFalse((tmp / "out2" / "cards").exists())                     # nothing new for the shelf

    def test_a_picture_goes_with_its_world_when_the_shots_have_new_numbers(self):
        """31 December 2026, in a rehearsal: the film was continued with one shot less, the roller coaster was S2 and no longer S3, and it stood there without its picture; nothing said so."""
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            was = [{"id": "S1", "world": "Jhilli", "by": "game"}, {"id": "S2", "world": "Jhilli", "by": "game"}, {"id": "S3", "world": "Roller coaster"}, {"id": "S4", "world": "Jhilli", "by": "game"}]
            (work / "shots.json").write_text(json.dumps(was), encoding="utf-8")
            drawn = {"pictures": [{"id": "rc"}], "shots": {"S3": "rc"}, "states": {"S3": ["rc", "rc-2"]}, "depth": ["S3"]}
            (work / "pictures.json").write_text(json.dumps(drawn), encoding="utf-8")
            film = {"shots": [{"id": i, "place": w, "visual": {}, "sentences": [{}] * n} for i, w, n in (("S1", "Jhilli", 14), ("S2", "roller coaster", 3), ("S3", "Jhilli", 13))]}
            got = vm_claude_film.chitra_shot(work, film, drawn)
            self.assertEqual((got["shots"], got["states"], got["depth"]), ({"S2": "rc"}, {"S2": ["rc", "rc-2"]}, ["S2"]))
            self.assertEqual(json.loads((work / "pictures.json").read_text(encoding="utf-8")), got)
            rows = json.loads((work / "shots.json").read_text(encoding="utf-8"))
            self.assertEqual([(r["id"], r["lines"][0], r["lines"][-1], r.get("by")) for r in rows], [("S1", 1, 14, "game"), ("S2", 15, 17, None), ("S3", 18, 30, "game")])
            self.assertIs(vm_claude_film.chitra_shot(work, film, got), got)            # and once more: they are right now, nothing is moved
            self.assertIs(vm_claude_film.chitra_shot(work, {"shots": film["shots"][:1]}, {"pictures": [], "shots": {}})["pictures"].__class__, list)

    def test_form_again_is_a_resumed_code_film_jobs_field(self):
        good = job(resume_from="https://example.org/run", form="code", chhaya="https://example.org/tags", review=False,
                   form_again="S3,S4,S9")
        cmd = codex_vm.argv(codex_vm.validate(good), Path("/tmp/out"), python="py")
        self.assertEqual(cmd[cmd.index("--form-again") + 1], "S3,S4,S9")
        for bad in (job(form="code", form_again="S3"), job(resume_from="https://example.org/run", form_again="S3"),
                    job(resume_from="https://example.org/run", form="code", form_again="S3; rm -rf"),
                    job(resume_from="https://example.org/run", form="code", form_again="all")):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)

    def test_review_off_needs_the_code_form(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir, n = self._script_run(tmp)
            args = argparse.Namespace(out=str(tmp / "out"), from_run=str(run_dir), chapter_map="", videos="h11-6",
                                      course="NEET", language="Hinglish", no_review=True)
            venv = tmp / "venv" / "bin"
            venv.mkdir(parents=True)
            summary = vm_claude_film.run_film(args, run=lambda cmd, **kw: SimpleNamespace(returncode=0, stdout="4.10.0\n",
                                                                                         stderr=""),
                                              binary="claude", python=str(venv / "python"))
            self.assertIn("no_review", summary["error"])


class TheEyesSeeSam(unittest.TestCase):
    """Job k15 (10 December 2026): every area was grown; the eyes looked for SAM in the default model cache while the parts
    worker keeps it in $BIE_HOME/parts-models."""

    def test_the_eyes_run_with_the_parts_model_cache_and_say_whether_sam_ran(self):
        seen = {}

        def run(cmd, **kw):
            seen.update(kw)
            (Path(cmd[-1]) / "eyes.json").write_text(json.dumps({"almaari": [], "new": ["a"], "sam": True}),
                                                     encoding="utf-8")
            return SimpleNamespace(returncode=0, stderr="")
        with tempfile.TemporaryDirectory() as d:
            got = vm_claude_film.lay_cards(Path(d), "python3", run=run)
        self.assertTrue(seen["env"]["HF_HOME"].endswith("parts-models"))
        self.assertTrue(got["sam"])


class TheBOneForm(unittest.TestCase):
    """Job b1 (11.6.3d, 10 December 2026): the plan's corrections of the chhaya (fixes.json) reach the form code writes,
    and each shot says which of the question's points it covers (b1: "no shot covers the question's points 0, 1")."""

    def test_fixes_reach_the_form_and_every_point_is_covered(self):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "b1.json.gz", "rt", encoding="utf-8") as f:
            d = json.load(f)
        question = {"teacher_lines": [{"roman": l["roman"], "point": l["point"], "kind": "explain"} for l in d["lines"]],
                    "points": d["points"], "heading": {"title": "Chemiosmotic Hypothesis"}, "script_lines": True,
                    "film": {"length": "long"}, "course": "NEET"}
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "maps.json").write_text(json.dumps(d["maps"], ensure_ascii=False), encoding="utf-8")
            (work / "voices.json").write_text(json.dumps({l["roman"]: l["voice"] for l in d["lines"]}, ensure_ascii=False),
                                              encoding="utf-8")
            (work / "flips.json").write_text(json.dumps(d["flips"]), encoding="utf-8")
            (work / "pictures.json").write_text(json.dumps({"pictures": [], "states": d["states"]}), encoding="utf-8")
            (work / "fixes.json").write_text(json.dumps(d["fixes"], ensure_ascii=False), encoding="utf-8")
            report = vm_claude_film.code_form(work, d["chhaya"], question)
            film = json.loads((work / "film.json").read_text(encoding="utf-8"))
        self.assertEqual([x.split(":")[0] for x in report["fixes"]], ["line 2 badlaav", "line 33 raasta"])
        self.assertEqual(sorted({k for s in film["shots"] for k in s["covers"]}), [0, 1])
        self.assertEqual(report["gaps"], [])
        self.assertEqual(report["sawaal"]["passed"], report["sawaal"]["asked"])
        two = film["shots"][0]["sentences"][1]                        # the corrected line 2: no NADPH from electrons alone
        self.assertEqual(two["reacts"], [])

    def test_the_planner_is_asked_for_fixes_and_the_run_keeps_them(self):
        self.assertIn("fixes.json", vm_claude_film.PUBLISH)
        self.assertIn("fixes.json", vm_claude_film.TAKE_BACK)
        fill = dict(work="/w", film="h11-6", title="T", n=3, course="NEET", language="Hinglish", python="py",
                    max_pictures=20, max_redraw=4, hold="", no3d="")
        text = (vm_claude_film.PLAN_HEAD + vm_claude_film.PLAN_CHHAYA_CODE + vm_claude_film.PLAN_FORM_CODE).format(**fill)
        self.assertIn('fixes.json: {"lines": {"<line number>": {"badlaav" or "raasta"', text)


class PassedCodeFilms(unittest.TestCase):
    """Seekh → BIE (CLAUDE.md): a film made by code that Navin passed keeps passing after any change. The first is k18
    of 11.6.3b (Navin, 10 December 2026, blind beside Claude's demo v2: "film b behtar hai passed"); the second b2 of
    11.6.3d ("paas hai film", 22:24 the same day); the third b6c, b2 continued with his three notes ("Ok move ahead",
    11 December 2026), locked as a regression benchmark on his word of 17 December 2026. Its own form is
    held to the checks it met when he passed it, and the form today's code writes from its chhaya, maps and pictures
    may break no more rules than when it was locked, and passes its whole exam."""

    def test_every_passed_code_film_keeps_its_floor(self):
        import gzip
        import film_check
        found = sorted((ROOT / "tests" / "fixtures" / "passed_outputs" / "code_form").glob("*.json.gz"))
        self.assertTrue(found)
        for path in found:
            with gzip.open(path, "rt", encoding="utf-8") as f:
                kept = json.load(f)
            self.assertIn("Navin", kept["accepted"])
            q = kept["question"]
            as_passed = film_check.check(kept["film"], q, kept["pictures"])
            import hashlib
            import passed_outputs                      # a decided known issue (corrected in the next version) is not new
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            self.assertLessEqual(sum(1 for v in as_passed.values() if isinstance(v, list) for x in v
                                     if not passed_outputs.known_issue(path.name, x, digest)), kept["film_problems"],
                                 path.name)
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp)
                for name, value in (("maps.json", kept["maps"]), ("voices.json", kept["voices"]),
                                    ("flips.json", kept["flips"]), ("pictures.json", kept["pictures"])):
                    (work / name).write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
                if kept.get("fixes"):              # the planner's corrections the passed film was made with (b2)
                    (work / "fixes.json").write_text(json.dumps(kept["fixes"], ensure_ascii=False), encoding="utf-8")
                report = vm_claude_film.code_form(work, kept["chhaya"], q)
            problems = sum(1 for v in (report.get("checks") or {}).values() for x in v
                           if not passed_outputs.known_issue(path.name, x, digest))
            self.assertLessEqual(problems, kept["most_problems"], (path.name, report.get("checks")))
            self.assertGreaterEqual(report["sawaal"]["passed"], kept["exam"]["passed"], (path.name, report["sawaal"]))
            self.assertEqual(report["sawaal"]["failed"], [], path.name)



class PassedBrainFilms(unittest.TestCase):
    """Navin, 17 December 2026: "Preserve other approved films ... similarly". A film whose form a brain wrote (not code
    from a chhaya) and that he passed is held to the checks it met when he passed it: film A of 11.6.3c, the VM
    Claude's (jobs cf3, cf3r; passed 4 December 2026). Its form is never rewritten; a fault found later stays named in
    the set (`known_faults`), so it is kept as passed, never offered as an example."""

    def test_every_passed_brain_film_keeps_its_floor(self):
        import gzip
        import film_check
        found = sorted((ROOT / "tests" / "fixtures" / "passed_outputs" / "brain_form").glob("*.json.gz"))
        self.assertTrue(found)
        for path in found:
            with gzip.open(path, "rt", encoding="utf-8") as f:
                kept = json.load(f)
            self.assertIn("Navin", kept["accepted"])
            checked = film_check.check(kept["film"], kept["question"], kept["pictures"])
            found_now = sum(len(v) for v in checked.values() if isinstance(v, list))
            self.assertLessEqual(found_now, kept["film_problems"], (path.name, checked))
            self.assertEqual(len(kept.get("known_faults") or []), kept["film_problems"], path.name)

class MachineTurns(unittest.TestCase):
    """The assembly line (Navin, 10 December 2026): on the VM the parts of a film job that work the machine (eyes, build,
    look, render) wait for the machine; Claude's and Codex's parts never do. Off the VM nothing waits."""

    def test_a_machine_step_waits_for_the_machine_and_counts_the_wait(self):
        import fcntl
        import threading
        with tempfile.TemporaryDirectory() as home, mock.patch.dict(os.environ, {"BIE_HOME": home}):
            held = Path(home, "machine.lock").open("w")
            fcntl.flock(held, fcntl.LOCK_EX)                       # another film is rendering
            threading.Timer(0.8, held.close).start()
            summary = {}
            with vm_claude_film.timed(summary, "codex: pictures"):
                pass                                               # not a machine step: no wait
            self.assertNotIn("waited for the machine", summary["times"])
            started = time.time()
            with vm_claude_film.timed(summary, "render mp4"):
                with vm_claude_film.timed(summary, "mp4"):         # nested: the same turn, no second lock
                    pass
            self.assertGreaterEqual(time.time() - started, 0.7)
            self.assertIn("waited for the machine", summary["times"])
            self.assertEqual(vm_claude_film._MACHINE["depth"], 0)
            free = Path(home, "machine.lock").open("w")
            fcntl.flock(free, fcntl.LOCK_EX | fcntl.LOCK_NB)        # given back
            free.close()

    def test_off_the_vm_nothing_waits(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("BIE_HOME", None)
            summary = {}
            with vm_claude_film.timed(summary, "build 1"):
                pass
            self.assertEqual(list(summary["times"]), ["build 1"])


def aankh_areas_v() -> int:
    from bie.brain import aankh
    return aankh.AREAS_V
