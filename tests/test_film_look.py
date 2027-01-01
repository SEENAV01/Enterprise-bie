"""Looking at a film without playing it (Navin, 3 December 2026, 19:33: "jaanch ka kaam ke liye video chalane ki jarurat
hi na pade"; 19:04: "html par 2 se 3 minute mein yeh jaanch ho jaaye to maja aa jaaye"). ``tools/film_look.py`` runs the
film page on its own clock and keeps a frame every half second with the screen checks; the film stage uses it in place of
playing and recording the film twice, and makes an MP4 only when the job asks for one. On film A of 11.6.3c (a 5-minute
film) it took 2.5 minutes here, 601 frames, the same frames as the recording (looked at side by side) and the same
screen problems, against 7.5 minutes a watch plus 2.4 for the frames on the VM."""
import argparse
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")]

import codex_vm  # noqa: E402
import film_look  # noqa: E402
import vm_claude_film  # noqa: E402
from test_vm_claude_film import chapter, parts  # noqa: E402


class TheTool(unittest.TestCase):
    def test_the_page_runs_on_its_own_clock_with_the_voice_as_a_wait(self):
        source = (ROOT / "tools" / "film_look.py").read_text(encoding="utf-8")
        for hook in ("tab.clock.install()", "khol(browser, page)", "tab.clock.fast_forward(STEP_MS)", "#cinema"):
            self.assertIn(hook, source)
        self.assertIn("BIEVoice.play = (a, o) =>", film_look.SILENT_JS)       # each clip waits its own length
        self.assertIn("o.done", film_look.SILENT_JS)
        self.assertIn("document.getAnimations()", film_look.ANIM_JS)        # CSS motion set to film time
        player = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for hook in ("window.BIEFilm={events,play:", "BIEVoice.play(t.audio,{done:", "audit:()=>"):
            self.assertIn(hook, player)                                        # what the tool relies on
        self.assertEqual(film_look.EVERY, 0.5)


class ThePagesClock(unittest.TestCase):
    """1 January 2027: the clock was told to stop at the page's milliseconds read as seconds, the year 58,900. On the slow studio machine the
    running clock could come back from there without the timers that were waiting: four looks and an MP4 stood still with their words going on."""

    LOOP = """<script>let nabz = performance.now(), rang = 0; function tick() { nabz = performance.now(); requestAnimationFrame(tick); } requestAnimationFrame(tick);
setInterval(() => rang++, 100);</script>"""

    def tab(self, html):
        try:
            from playwright.sync_api import sync_playwright
            pw = sync_playwright().start()
        except Exception:  # noqa: BLE001
            self.skipTest("no browser here")
        self.addCleanup(pw.stop)
        try:
            b = pw.chromium.launch()
        except Exception:  # noqa: BLE001
            self.skipTest("no browser here")
        self.addCleanup(b.close)
        tab = b.new_context().new_page()
        tab.clock.install()
        tab.set_content(html)
        return tab

    def test_it_stops_a_moment_ahead_and_what_was_waiting_rings_on(self):
        tab = self.tab(self.LOOP)
        before = tab.evaluate("() => Date.now()")
        film_look.ghadi_rok(tab)
        now = tab.evaluate("() => Date.now()")
        self.assertTrue(0 < now - before < 60_000, now - before)               # not fifty thousand years
        self.assertTrue(film_look.chal_raha(tab))
        rang = tab.evaluate("() => rang")
        tab.clock.run_for(1000)
        self.assertEqual((tab.evaluate("() => Date.now()") - now, tab.evaluate("() => rang") - rang), (1200, 10))      # and it moves only when it is told to

    def test_a_loop_that_lies_far_ahead_is_seen_not_to_beat(self):
        tab = self.tab("<script>let nabz = performance.now(); setTimeout(() => { nabz = performance.now(); }, 1e9);</script>")
        film_look.ghadi_rok(tab)
        self.assertFalse(film_look.chal_raha(tab))

    def test_a_page_from_before_the_beat_is_believed(self):
        tab = mock.Mock()
        tab.evaluate.return_value = None
        self.assertTrue(film_look.chal_raha(tab))

    def test_a_moment_already_past_is_asked_for_further_ahead(self):
        tab = mock.Mock()
        tab.evaluate.return_value = 5_000_000
        tab.clock.pause_at.side_effect = [Exception("Cannot fast-forward to the past"), None]
        film_look.ghadi_rok(tab)
        self.assertEqual([c.args[0] for c in tab.clock.pause_at.call_args_list], [5002.0, 5006.0])      # seconds
        tab.clock.pause_at.side_effect = Exception("Target closed")
        with self.assertRaises(Exception):
            film_look.ghadi_rok(tab)
        self.assertEqual(tab.clock.pause_at.call_count, 3)                      # another fault is told at once

    def test_pictures_are_opened_with_frames_where_the_frames_are_under_our_hand(self):
        """Chromium 131, the studio machine's browser, opens a picture only with its next frame: a page that waited for its pictures with no frame coming
        held each half of each MP4 for four minutes (1 January 2027)."""
        khuli, frames = iter([0, 0, 1]), []
        tab = mock.Mock()
        tab.evaluate.side_effect = lambda js, *a: None if a else next(khuli)
        self.assertTrue(film_look.tasveerein_kholo(tab, "img", lambda: frames.append(1)))
        self.assertEqual(len(frames), 2)
        self.assertNotIn("await", film_look.KHOLO_JS)                          # the page is told, and never waited for inside the call
        tab.evaluate.side_effect = lambda js, *a: 0
        self.assertFalse(film_look.tasveerein_kholo(tab, "img", lambda: None, hadd=0.05))      # one that never opens does not hold the film
        tab = self.tab("<img src='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'><img src='nowhere.png'>")
        self.assertTrue(film_look.tasveerein_kholo(tab, "img, image"))

    def test_a_page_whose_loop_does_not_beat_is_opened_afresh(self):
        browser = mock.Mock()
        browser.new_context.side_effect = lambda **k: mock.MagicMock()
        beats = iter([False, True])
        with mock.patch.object(film_look, "ghadi_rok"), mock.patch.object(film_look, "tasveerein_kholo"), mock.patch.object(film_look, "chal_raha", lambda tab: next(beats)):
            film_look.khol(browser, Path("film.html"))
        self.assertEqual(browser.new_context.call_count, 2)
        with mock.patch.object(film_look, "ghadi_rok"), mock.patch.object(film_look, "tasveerein_kholo"), mock.patch.object(film_look, "chal_raha", lambda tab: False), self.assertRaises(RuntimeError):
            film_look.khol(browser, Path("film.html"))


class ARoadScene(unittest.TestCase):
    """Jobs ph24-a and ph24-b (27 December 2026): lines 36 to 41 of 2.2f, a car driving 10 m every second beside its graph,
    were all called still: the car is painted on a canvas and is 12 pixels of the frame."""

    def test_a_small_car_that_drives_is_seen_and_a_standing_one_is_not(self):
        from PIL import Image, ImageDraw

        def frame(x):
            im = Image.new("RGB", (1280, 720), (120, 160, 210))
            ImageDraw.Draw(im).rectangle((x, 460, x + 36, 474), fill=(200, 30, 30))
            return im
        self.assertTrue(film_look.drives(frame(300), frame(330)))
        self.assertFalse(film_look.drives(frame(300), frame(300)))

    def test_the_page_tells_which_shots_are_road_scenes(self):
        source = (ROOT / "tools" / "film_look.py").read_text(encoding="utf-8")
        self.assertIn("manch: s.type === 'manch' && !!s.stage", source)
        self.assertIn("if(s.type==='manch'&&s.stage)stageBuild(s)",
                      (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8"))


class TheStage(unittest.TestCase):
    def test_the_film_stage_looks_instead_of_playing_and_makes_no_mp4_unasked(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run_dir = tmp / "run"
            run_dir.mkdir()
            (run_dir / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
            (run_dir / "script.json").write_text(json.dumps({"chapter_title": "T", "parts": parts()}), encoding="utf-8")
            out = tmp / "out"
            seen = {}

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
                        seen["frames"] = sorted(p.name for p in (work / "frames").glob("*.jpg"))
                        seen["watch"] = json.loads((work / "watch.json").read_text())
                        (work / "review.md").write_text("line 1: fine")
                    return SimpleNamespace(returncode=0, stdout=json.dumps({"result": "ok", "session_id": "s1",
                                           "usage": {"input_tokens": 1, "output_tokens": 1}}), stderr="")
                self.assertNotIn("film_watch.py", " ".join(map(str, cmd)))   # nothing is played or recorded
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
                for name in ("01-0000.5.jpg", "01-0001.0.jpg"):
                    Image.new("RGB", (64, 36)).save(folder / "frames" / name)
                return {"how": "film_look", "problems": [], "lines": [{"n": 1, "start": 0.0, "end": 1.2, "moving": 80}]}

            args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET",
                                      language="Hinglish")
            venv = tmp / "venv" / "bin"
            venv.mkdir(parents=True)
            summary = vm_claude_film.run_film(args, run=fake_run, binary="claude", image_run=fake_draw, build=fake_build,
                                              look=fake_look, python=str(venv / "python"),
                                              measure_pair=lambda a, b: {"jump": 4.0, "face": None})
            self.assertIsNone(summary["error"], summary)
            self.assertEqual(seen["frames"], ["01-0000.5.jpg", "01-0001.0.jpg"])   # the review sees the look's frames
            self.assertEqual(seen["watch"]["how"], "film_look")
            self.assertEqual(summary["frames"], 2)
            self.assertIn("look 1", summary["times"])
            self.assertIn("look 2", summary["times"])
            self.assertEqual(summary["status"], "ok")                     # the film is its HTML page
            self.assertTrue((out / "film.html").exists())
            self.assertFalse((out / "film.mp4").exists())


class TheJob(unittest.TestCase):
    def test_an_mp4_is_asked_for_by_the_job_and_only_for_a_film(self):
        job = {"job": "bie.vm-job/1", "section": "studio", "stage": "film", "maker": "claude", "id": "f1-film",
               "from_run": "https://example.org/run", "videos": "h11-6-3c", "max_inr": 1}
        cmd = codex_vm.argv(codex_vm.validate(dict(job, mp4=True)), Path("/tmp/out"), python="py")
        self.assertIn("--mp4", cmd)
        self.assertNotIn("--mp4", codex_vm.argv(codex_vm.validate(job), Path("/tmp/out"), python="py"))
        for bad in (dict(job, mp4="yes"), dict(job, stage="script", mp4=True)):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)


if __name__ == "__main__":
    unittest.main()
