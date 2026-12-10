"""The MP4 rendered frame by frame on the page's own clock (tools/film_render.py; Navin, 10 December 2026, on k17 beside
Claude's demo: "film b is neat and smooth"). Recorded on the slow studio machine, k17's camera moved at 12.5 pictures a
second (a whole-frame change, then the same frame again); the same page rendered here frame by frame changed on every
one of its 25 frames a second (no repeated frame while the screen moved, 2 sudden jumps in its first 20 s against 13)."""
import argparse
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")]

import film_render  # noqa: E402
import vm_claude_film  # noqa: E402
from test_vm_claude_film import chapter, parts  # noqa: E402


class TheRenderer(unittest.TestCase):
    def test_every_frame_is_the_page_at_its_own_moment(self):
        source = (ROOT / "tools" / "film_render.py").read_text(encoding="utf-8")
        for hook in ("tab.clock.install()", "tab.clock.pause_at(", "tab.clock.run_for(", "Page.captureScreenshot",
                     "image2pipe", "t0 + frames * step_ms", "film_watch.mp4("):
            self.assertIn(hook, source)
        self.assertEqual(film_render.FPS, 25)
        self.assertIn("document.getAnimations()", film_render._step_js())    # CSS motion set to film time each frame

    def test_the_lines_come_from_the_players_own_line_events(self):
        events = [{"kind": "line", "t": 1000.0, "shot": 0, "k": 0}, {"kind": "line", "t": 1000.0, "shot": 0, "k": 0},
                  {"kind": "move", "t": 1500.0}, {"kind": "line", "t": 4000.0, "shot": 0, "k": 1},
                  {"kind": "line", "t": 9000.0, "shot": 1, "k": 0}]
        lines = film_render.lines_of(events, 1000.0, 12.0)
        self.assertEqual([(l["n"], l["shot_index"], l["k"], l["start"], l["end"]) for l in lines],
                         [(1, 0, 0, 0.0, 3.0), (2, 0, 1, 3.0, 8.0), (3, 1, 0, 8.0, 12.0)])


class TheStage(unittest.TestCase):
    def stage(self, rendered: bool):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir = tmp / "run"
            run_dir.mkdir()
            (run_dir / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
            (run_dir / "script.json").write_text(json.dumps({"chapter_title": "T", "parts": parts()}), encoding="utf-8")
            out = tmp / "out"
            calls = []

            def fake_run(cmd, **kw):
                if cmd[0] == "claude":
                    task, work = cmd[2], out / "work"
                    if "Step 1 of 3" in task:
                        lines = [l.split(". ", 1)[1] for l in (work / "lines.md").read_text().splitlines() if l]
                        (work / "film.json").write_text(json.dumps({"shots": [{"id": "S1", "visual": {
                            "type": "photo", "image_prompt": "a lab"}, "sentences": [{"roman": r} for r in lines]}]}))
                        (work / "pictures.json").write_text(json.dumps(
                            {"pictures": [{"id": "lab", "prompt": "x" * 50, "grid": False}], "shots": {"S1": "lab"}}))
                    elif "Step 3 of 3" in task:
                        (work / "review.md").write_text("line 1: fine")
                    return SimpleNamespace(returncode=0, stdout=json.dumps({"result": "ok", "session_id": "s1",
                                           "usage": {"input_tokens": 1, "output_tokens": 1}}), stderr="")
                text = " ".join(map(str, cmd))
                if cmd[0] == "ffmpeg" and str(cmd[-1]).endswith(".mp4"):     # the published copy
                    Path(cmd[-1]).write_bytes(Path(cmd[cmd.index("-i") + 1]).read_bytes())
                if "film_look.py" in text:                # the look, as the real tool leaves it
                    from PIL import Image
                    into = Path(cmd[3])
                    (into / "frames").mkdir(parents=True, exist_ok=True)
                    Image.new("RGB", (64, 36)).save(into / "frames" / "01-0000.5.jpg")
                    (into / "look.json").write_text(json.dumps({"how": "film_look", "problems": [], "lines": [
                        {"n": 1, "start": 0.0, "end": 1.2, "moving": 80}]}))
                for tool in ("film_render.py", "film_watch.py"):
                    if tool in text:
                        calls.append(tool)
                        folder = Path(cmd[3])
                        folder.mkdir(parents=True, exist_ok=True)
                        if tool == "film_render.py" and rendered or tool == "film_watch.py":
                            (folder / "film.mp4").write_bytes(b"mp4 " + tool.encode())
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

            args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET",
                                      language="Hinglish", mp4=True)
            venv = tmp / "venv" / "bin"
            venv.mkdir(parents=True)
            summary = vm_claude_film.run_film(args, run=fake_run, binary="claude", image_run=fake_draw, build=fake_build,
                                              python=str(venv / "python"),
                                              measure_pair=lambda a, b: {"jump": 4.0, "face": None})
            mp4 = (out / "film.mp4").read_bytes() if (out / "film.mp4").exists() else b""
            return summary, calls, mp4

    def test_the_mp4_is_rendered_not_recorded(self):
        summary, calls, mp4 = self.stage(rendered=True)
        self.assertIsNone(summary["error"], summary)
        self.assertEqual(calls, ["film_render.py"])
        self.assertEqual(mp4, b"mp4 film_render.py")
        self.assertEqual(summary["mp4_how"], "render")
        self.assertIn("render mp4", summary["times"])

    def test_the_recording_only_when_the_render_made_none(self):
        summary, calls, mp4 = self.stage(rendered=False)
        self.assertEqual(calls, ["film_render.py", "film_watch.py"])
        self.assertEqual(mp4, b"mp4 film_watch.py")
        self.assertEqual(summary["mp4_how"], "recording")


if __name__ == "__main__":
    unittest.main()
