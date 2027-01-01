"""The MP4 rendered frame by frame on the page's own clock (tools/film_render.py; Navin, 10 December 2026, on k17 beside
Claude's demo: "film b is neat and smooth"). Recorded on the slow studio machine, k17's camera moved at 12.5 pictures a
second (a whole-frame change, then the same frame again); the same page rendered here frame by frame changed on every
one of its 25 frames a second (no repeated frame while the screen moved, 2 sudden jumps in its first 20 s against 13)."""
import argparse
import json
import re
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")]

import film_look  # noqa: E402
import film_render  # noqa: E402
import vm_claude_film  # noqa: E402
from test_vm_claude_film import chapter, parts  # noqa: E402


class TheRenderer(unittest.TestCase):
    def test_every_frame_is_the_page_at_its_own_moment(self):
        source = (ROOT / "tools" / "film_render.py").read_text(encoding="utf-8")
        for hook in ("film_look.khol(browser, page, ", "tab.clock.run_for(", "Page.captureScreenshot",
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


class TwoHalves(unittest.TestCase):
    """The film rendered in two halves at once (Navin, 10 December 2026, 19:02: "kya isse film banne ka kaam slow to nhi
    ho jaaega"): cut at a fresh shot near the middle, the second half jumped to it and lined up on its first line, the
    halves joined on one clock, and redone the slow way when they do not meet."""

    @staticmethod
    def data(*shots):
        return {"shots": [{"id": f"S{i + 1}", "img": img, "sentences": [{"dur": d, "after": 0.5} for d in durs]}
                          for i, (img, durs) in enumerate(shots)]}

    def test_the_cut_is_a_shot_nearest_the_middle(self):
        film = self.data(("a", [20]), ("b", [10]), ("c", [20, 20]), ("d", [30]), ("e", [20]))
        self.assertEqual(film_render.split_shot(film), (3, 0))
        self.assertIsNone(film_render.split_shot(self.data(("a", [10]), ("b", [10]), ("c", [10]))))   # too short
        self.assertIsNone(film_render.split_shot(self.data(("a", [30, 30, 30]),)))                     # one painted picture: a jump does not know what its earlier lines did to it

    def test_a_picture_that_comes_again_after_the_cut_is_shown_before_it(self):
        # job b6c (11 December 2026): b2's pictures fnr, thy, baandh, thy, ph, nimbu, ph, thy, baandh were cut at the
        # fresh ph (S5); S8 and S9 went back to thy and baandh, and their names from S2-S4 were gone in the second half
        b2 = self.data(("fnr", [5, 8, 9, 6, 7, 6, 3, 6, 7, 8]), ("thy", [9, 5]), ("baandh", [9]), ("thy", [3, 7, 7, 8]),
                       ("ph", [6, 7, 7]), ("nimbu", [8]), ("ph", [5, 5, 7, 3, 7]), ("thy", [8, 6, 2, 8, 7, 5]),
                       ("baandh", [7]))
        self.assertEqual((film_render.split_shot(b2), film_render.lautte(b2, (4, 0))), ((4, 0), [1, 2, 3]))
        self.assertEqual(film_render.lautte(b2, (1, 0)), [])
        self.assertEqual(film_render.pehle_se(b2, (4, 0)), (3, 0))                                       # the change from one picture to the next is the player's own
        # of two places alike the one before which nothing has to be shown again
        self.assertEqual(film_render.split_shot(self.data(("a", [30]), ("b", [30]), ("a", [30]), ("c", [30]), ("d", [30]))), (3, 0))

    def test_a_world_that_is_told_is_cut_at_any_of_its_lines(self):
        """Job bi9-d, 1 January 2027: a film told on one world from end to end had no shot to cut at; its MP4 was made in one browser of two cores."""
        film = self.data(("w", [20, 20, 20, 20, 20]), ("c", [10]), ("w", [10]))
        for i in (0, 2):
            film["shots"][i]["ghatna"] = {"film": {}}
        self.assertEqual((film_render.split_shot(film), film_render.lautte(film, (0, 3))), ((0, 3), []))
        self.assertEqual([film_render.pehle_se(film, c) for c in ((0, 3), (1, 0), (2, 0))], [(0, 2), (0, 4), (1, 0)])
        self.assertEqual([film_render._nishan((0, 3)), film_render._nishan((4, 0)), film_render._kaat("0.3"), film_render._kaat("4"), film_render._kaat("0")], ["0.3", "4", (0, 3), (4, 0), (0, 0)])

    def test_the_halves_join_on_one_clock(self):
        first = {"frames": 250, "ids": ["S1", "S2"], "events": [
            {"kind": "line", "t": 0.0, "shot": 0, "k": 0}, {"kind": "line", "t": 6000.0, "shot": 0, "k": 1},
            {"kind": "say", "t": 7000.0, "shot": 0, "k": 1, "i": 0}]}
        second = {"frames": 125, "ids": ["S1", "S2"], "events": [
            {"kind": "line", "t": 0.0, "shot": 1, "k": 0}, {"kind": "say", "t": 1000.0, "shot": 1, "k": 0, "i": 0}]}
        with tempfile.TemporaryDirectory() as tmp:
            report = film_render._report(25, [first, second], [Path(tmp) / "one.mp4"], Path(tmp))
        self.assertEqual(report["frames"], 375)
        self.assertEqual([(l["shot"], l["k"], l["start"], l["end"]) for l in report["lines"]],
                         [("S1", 0, 0.0, 6.0), ("S1", 1, 6.0, 10.0), ("S2", 0, 10.0, 15.0)])
        self.assertEqual([e["t"] for e in report["events"] if e["kind"] == "say"], [7.0, 11.0])

    def test_halves_that_do_not_meet_are_redone_the_slow_way(self):
        source = (ROOT / "tools" / "film_render.py").read_text(encoding="utf-8")
        for hook in ('show(i, k); if (!playing) document.getElementById(\'play\').click();', "--from-start",
                     "if gap > CUT_MAX:", "SEAM_FRAMES", '"-f", "concat"', '"-c", "copy"'):
            self.assertIn(hook, source)
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            a, b, c = Path(tmp) / "a.jpg", Path(tmp) / "b.jpg", Path(tmp) / "c.jpg"
            Image.new("RGB", (64, 36), (100, 120, 140)).save(a)
            Image.new("RGB", (64, 36), (101, 121, 141)).save(b)
            Image.new("RGB", (64, 36), (10, 200, 40)).save(c)
            self.assertLess(film_render._seam(a, b), film_render.CUT_MAX)
            self.assertGreater(film_render._seam(a, c), film_render.CUT_MAX)
            self.assertEqual(film_render._seam(a, Path(tmp) / "missing.jpg"), 255.0)


class NoFlashAtACut(unittest.TestCase):
    """k18's MP4, rendered frame by frame, flashed the next picture for one frame at two shot changes (23.6 s and
    83.6 s; b1's page at three): the new picture was built at full opacity and hidden only on the next animation
    frame. It now starts hidden in the frame it is built; rendered again, b1's page has no one-frame flash."""

    def test_the_new_picture_is_hidden_as_it_is_built(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("cam.fade=s.enter==='from_line'?1:0;$('world').style.opacity=cam.fade;", page)
        self.assertIn("cam.s=deep?.3:1;cam.fade=0;$('world').style.opacity=0;", page)


class TheMp4ShowsThePictures(unittest.TestCase):
    """Job b3's MP4 (11 December 2026; Navin found it at 1:40): rendered in two halves on the VM, its first half lost the
    molecules and names and then showed only the plain stage for 54 s, while the page itself was right. Every MP4 is now
    looked at for an empty stage, a two-halves render that shows one is redone in one browser, what is still empty is a
    fault of the run, and two browsers run only with enough memory free."""

    @staticmethod
    def video(path, colours):
        import subprocess
        frames = Path(path).parent / "frames"
        frames.mkdir(exist_ok=True)
        from PIL import Image, ImageDraw
        for i, plain in enumerate(colours):
            im = Image.new("RGB", (320, 180), (10, 20, 30))
            if not plain:
                d = ImageDraw.Draw(im)
                for k in range(0, 320, 20):
                    d.rectangle((k, 20 + (k % 60), k + 10, 120), fill=(200, 160 - k % 100, 60 + k % 150))
            im.save(frames / f"{i:04d}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "2", "-i", str(frames / "%04d.png"), "-pix_fmt",
                        "yuv420p", str(path)], check=True)

    def test_an_empty_stage_longer_than_a_fade_is_found(self):
        with tempfile.TemporaryDirectory() as tmp:
            mp4 = Path(tmp) / "a.mp4"
            self.video(mp4, [False] * 4 + [True] * 6 + [False] * 4 + [True] * 2 + [False] * 4)   # 3 s empty, then 1 s
            self.assertEqual(film_render.empty_stretches(mp4), [[2.0, 5.0]])
            whole = Path(tmp) / "b.mp4"
            self.video(whole, [False] * 10)
            self.assertEqual(film_render.empty_stretches(whole), [])

    def test_two_browsers_only_with_memory_to_spare_and_an_empty_half_redone(self):
        source = (ROOT / "tools" / "film_render.py").read_text(encoding="utf-8")
        for hook in ("free >= HALVES_MEMORY_GIB", "redone in one browser", 'report["empty"]', 'report["memory_free_gib"]'):
            self.assertIn(hook, source)
        self.assertIsInstance(film_render.memory_free_gib(), (float, type(None)))
        film = (ROOT / "tools" / "vm_claude_film.py").read_text(encoding="utf-8")
        self.assertIn("the MP4 shows an empty stage from", film)

    def test_an_mp4_still_empty_is_rendered_once_more_alone_on_the_machine(self):
        # job w6b-film-126b (21 December 2026): one browser lost the pictures from 24.5 s to the end of the MP4 while the
        # machine's other worker made its own film; the render goes once more, holding the machine's render lock
        from unittest import mock
        calls, held = [], []
        empties = [[[24.5, 219.0]], []]                    # the first render's MP4, then the one made again

        class Lock:
            def __enter__(self):
                held.append(True)
                return self

            def __exit__(self, *exc):
                held.append(False)
                return False

        def part(page, video, fps=25, limit_s=0):
            calls.append((bool(held) and held[-1]))
            video.write_bytes(b"x")
            return {"part": len(calls)}
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(film_render, "split_shot", return_value=None), \
                mock.patch.object(film_render, "render_part", side_effect=part), \
                mock.patch.object(film_render, "_report", side_effect=lambda fps, parts, videos, out: {"lines": parts}), \
                mock.patch.object(film_render, "empty_stretches", side_effect=lambda v: empties.pop(0)), \
                mock.patch.object(film_render, "alone_on_machine", Lock), \
                mock.patch("film_watch.mp4", return_value="film.mp4"), \
                mock.patch("film_watch.film_data", return_value={}):
            page = Path(tmp) / "film.html"
            page.write_text("<html></html>", encoding="utf-8")
            report = film_render.render(page, Path(tmp) / "out", parts=1)
        self.assertEqual(calls, [False, True])               # the first render free, the second inside the lock
        self.assertEqual(report["again"]["empty_before"], [[24.5, 219.0]])
        self.assertEqual(report["empty"], [])
        self.assertEqual(report["lines"], [{"part": 2}])
        with film_render.alone_on_machine():                  # the real lock can be taken and given back
            pass

    def test_the_living_picture_is_hidden_only_once_drawn(self):
        player = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        step = player[player.index("function aliveStep"):player.index("function pulseNow")]
        self.assertLess(step.index("drawImage"), step.index("im.style.opacity=0"))
        self.assertIn("catch(e){im.style.opacity='';", step)


class PicturesAreDecodedBeforeAFrame(unittest.TestCase):
    """Job w10a-film-122a (22 December 2026): the VM's MP4 showed the plain stage in 13 stretches while the page held
    every picture; the render now decodes the stage's pictures at each new shot and once a second."""

    def test_the_decode_covers_html_and_svg_pictures_and_never_throws(self):
        import film_render
        self.assertEqual(film_render.DECODE, "img, image")
        self.assertIn(".catch(() => 0)", film_look.KHOLO_JS)
        self.assertEqual(film_render.DECODE_EVERY, film_render.FPS)


class ABrowserThatStandsStill(unittest.TestCase):
    """Its own calls have no time limit, so one that stood still would hold the machine for the two hours that a render may take (31 December 2026)."""

    def test_it_is_ended_and_the_part_taken_again_with_screenshots(self):
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                p.chromium.launch().close()
        except Exception:  # noqa: BLE001
            self.skipTest("no browser here")
        tries, watch = [], film_render.Pahra

        def part(page, target, fps, limit_s, start, stop, from_start, pahra, bina):
            tries.append(bina)
            if bina:
                return {"frames": 3}
            with sync_playwright() as p:
                tab = p.chromium.launch().new_page()
                pahra.tasveer()
                tab.evaluate("() => { while (true) {} }")      # never comes back by itself

        with mock.patch.object(film_render, "_render_part", part), mock.patch.object(film_render, "Pahra", lambda: watch(20.0, 2.0)):
            got = film_render.render_part(Path("film.html"), Path("a.mp4"))
        self.assertEqual((tries, got["frames"]), ([False, True], 3))
        self.assertIn("screenshots", got["atka"])
        self.assertIn("after 1 pictures, waiting for the browser to start", got["atka"])      # how far it had come and what it waited for, for the next one who looks (1 January 2027)

    def test_a_page_whose_drawing_loop_stands_still_is_opened_afresh_and_the_report_says_so(self):
        """Job ph35-b, 1 January 2027: three whole renders, 38 minutes, of a page that no longer drew its things."""
        tries = []

        def part(*a):
            tries.append(a[-1])
            if not a[-1]:
                raise film_render.Khada("the page's drawing loop stood still at 31.2 s of the film")
            return {"frames": 3}
        with mock.patch.object(film_render, "_render_part", part):
            got = film_render.render_part(Path("film.html"), Path("a.mp4"))
            self.assertEqual((tries, got["frames"]), ([False, True], 3))
            self.assertIn("stood still at 31.2 s of the film; taken again", got["atka"])
        with mock.patch.object(film_render, "_render_part", lambda *a: part(*a[:-1], False)), self.assertRaises(RuntimeError) as got:
            film_render.render_part(Path("film.html"), Path("a.mp4"))
        self.assertIn("with screenshots too", str(got.exception))

    def test_any_other_fault_is_told_as_it_is_and_nothing_is_tried_twice(self):
        tries = []

        def part(*a):
            tries.append(a[-1])
            raise ValueError("the page has no film")
        with mock.patch.object(film_render, "_render_part", part), self.assertRaises(ValueError):
            film_render.render_part(Path("film.html"), Path("a.mp4"))
        self.assertEqual(tries, [False])


class OnePictureForEachTaken(unittest.TestCase):
    """31 December 2026: 7.9 of film 11.6c's 12.6 minutes were its MP4. Each picture was drawn two or three times and the
    screen taken beside the browser's own frames; now a picture is drawn once, at its own moment, and made on our word."""

    PAGE = """<body style="margin:0;background:#123"><div id="a" style="position:absolute;width:40px;height:40px;background:#fc3"></div>
<script>window.drawn = 0; window.late = []; function tick(now) { drawn++; document.getElementById('a').style.left = (now - t0) / 10 + 'px'; requestAnimationFrame(tick); }
let t0 = performance.now(); requestAnimationFrame(tick);</script>"""

    def browser(self):
        try:
            from playwright.sync_api import sync_playwright
            pw = sync_playwright().start()
        except Exception:  # noqa: BLE001
            self.skipTest("no browser here")
        self.addCleanup(pw.stop)
        try:
            b = pw.chromium.launch(args=film_render.APNE_FRAME if film_render.apne_frame_chalte(pw, {"width": 320, "height": 180}) else [])
        except Exception:  # noqa: BLE001
            self.skipTest("no browser here")
        self.addCleanup(b.close)
        return b

    def test_a_picture_is_drawn_once_and_the_timers_keep_their_own_moments(self):
        tab = self.browser().new_context(viewport={"width": 320, "height": 180}).new_page()
        tab.clock.install()
        tab.set_content(self.PAGE)
        film_look.ghadi_rok(tab)
        t0 = tab.evaluate("() => { t0 = performance.now(); return t0; }")
        tab.evaluate(film_render.FRAME_JS, [t0, 40])
        tab.clock.run_for(80)                              # what was asked for before is done with
        before = tab.evaluate("() => { setTimeout(() => late.push(Math.round(performance.now() - t0)), 17); return drawn; }")
        for _ in range(10):
            tab.clock.run_for(40)
        after = tab.evaluate("() => [drawn, late, document.getElementById('a').style.left, performance.now() - t0]")
        self.assertEqual(after[0] - before, 10)            # ten pictures, ten drawings
        self.assertEqual(after[1], [97])                   # the timer rang at its own millisecond, not at a picture's
        self.assertAlmostEqual(float(after[2][:-2]) * 10, after[3], delta=1)      # and the last drawing is of this very moment

    def test_a_browser_that_is_slow_to_its_first_picture_is_asked_again(self):
        """Film 12.2 a, 1 January 2027: the first frame came before the page was laid out and handed over no picture; the whole film was then taken with screenshots."""
        from unittest import mock

        def browser(empty):
            cdp = mock.Mock()
            cdp.send.side_effect = lambda what, how=None: {} if what.endswith("enable") or next(empty) else {"screenshotData": "eA=="}
            pw = mock.Mock()
            pw.chromium.launch.return_value.new_context.return_value.new_page.return_value.context.new_cdp_session.return_value = cdp
            return pw
        with mock.patch.object(film_render.time, "sleep"):
            self.assertTrue(film_render.apne_frame_chalte(browser(iter([True, True, False])), {}))
            self.assertFalse(film_render.apne_frame_chalte(browser(iter([True] * 20)), {}))

    def test_a_browser_that_cannot_takes_the_screen_as_before(self):
        import base64

        class Cdp:
            def __init__(self, kuchh):
                self.kuchh, self.asked = list(kuchh), []

            def send(self, what, how):
                self.asked.append(what)
                got = self.kuchh.pop(0)
                return {"screenshotData" if what.startswith("Headless") else "data": base64.b64encode(got).decode()} if got else {}
        old = Cdp([b"one"])
        self.assertEqual((film_render.Tasveer(old, False).lo(), old.asked), (b"one", ["Page.captureScreenshot"]))
        new = Cdp([b"one", None, b"two"])
        t = film_render.Tasveer(new, True)
        self.assertEqual([t.lo(), t.lo(), t.lo()], [b"one", b"one", b"two"])       # nothing changed: the last picture stands
        from unittest import mock
        first, never = Cdp([None, None, b"seen"]), Cdp([None] * 20 + [b"screen"])
        with mock.patch.object(film_render.time, "sleep"):
            self.assertEqual(film_render.Tasveer(first, True).lo(), b"seen")       # a page's first frames hand over nothing: asked again
            self.assertNotIn("Page.captureScreenshot", first.asked)                # a screenshot would wait there for a frame that nobody makes
            self.assertEqual(film_render.Tasveer(never, True).lo(), b"screen")

    def test_what_glides_goes_by_the_time_that_has_passed(self):
        """The light and the eye on a travelling part moved a share of the way at each picture: twice as fast on a tablet
        of 120 pictures a second."""
        import shutil
        import subprocess
        player = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"cam\.(\w+)\+=\([^;]*-cam\.\1\)\*\.\d", player))         # no share of the way "at each picture" is left
        if not shutil.which("node"):
            self.skipTest("needs node")
        fn = player[player.index("let picheD=0;"):player.index("function camStep(now){")]
        js = fn + ("const go=hz=>{let x=0;picheD=1000/hz;for(let i=0;i<hz/2;i++)x+=(1-x)*piche(.09);return x;};"
                   "console.log(JSON.stringify([go(60),go(120),go(24)]));")
        a, b, c = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertAlmostEqual(a, b, places=3)
        self.assertAlmostEqual(a, c, places=3)
