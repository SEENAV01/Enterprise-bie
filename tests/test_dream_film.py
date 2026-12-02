"""The dream film's tools (Navin, 2 December 2026, 07:24: "jo dream video tumne sochi hai vo banao wo bhi dekh lun"):
big moving words, sketches, the question board, sounds and music, the ways a shot comes in, the membrane stood up like a
dam wall, the ball on real ground, and the film watched whole and made into an MP4."""
import json
import math
import sys
import tempfile
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import film_sound, studio_film  # noqa: E402

PLAYER = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")


def sentence(roman="Ab chemiosmotic shabd ko do hisson mein todo.", **extra):
    base = {"roman": roman, "voice": roman, "pins": [], "arrows": [], "effects": [], "focus": [],
            "zoom": {"x": 50, "y": 50, "scale": 1}, "moves": [], "grows": [], "fuses": [], "reacts": [], "cycles": [],
            "acts": [], "step": 0, "count": {"x": 50, "y": 86, "groups": [], "then": []}, "teaches": [], "beyond": "",
            "part": "concept", "real_time": "", "to_step": -1, "words": [], "sketch": [], "unsketch": [],
            "board": {"add": [], "lit": ""}, "sounds": []}
    base.update(extra)
    return base


def shot(sid="G1", sentences=None, **extra):
    base = {"id": sid, "title": "", "key": "", "covers": [], "dive": {"x": -1, "y": -1}, "place": "Membrane", "aside": False,
            "visual": {"type": "cutaway", "image_prompt": "", "svg": "", "library": "", "same_as": "", "turn": 0,
                       "parts": [], "steps": []},
            "split": {"left": "", "right": ""}, "table": [], "figure": {"svg": "", "title": "", "on": [], "shot": "",
                                                                         "corner": ""},
            "enter": "", "enter_at": {"x": -1, "y": -1}, "mood": "", "sentences": sentences or [sentence()]}
    base.update(extra)
    return base


class TheForm(unittest.TestCase):
    def test_the_form_carries_the_new_tools(self):
        props = studio_film.SENTENCE["properties"]
        for field in ("words", "sketch", "unsketch", "board", "sounds"):
            self.assertIn(field, props)
        shot_props = studio_film.SCHEMA["properties"]["shots"]["items"]["properties"]
        for field in ("enter", "enter_at", "mood"):
            self.assertIn(field, shot_props)
        self.assertIn("turn", shot_props["visual"]["properties"])
        act = props["acts"]["items"]["properties"]
        self.assertIn("with_part", act)
        self.assertIn("follow", act)
        for do in ("push", "try", "back"):
            self.assertIn(do, studio_film.DOES)
        self.assertIn("haze", studio_film.INSTRUCTIONS)
        self.assertIn("WORDS, SKETCHES, A BOARD AND SOUND", studio_film.INSTRUCTIONS)
        json.dumps(studio_film.SCHEMA)           # still one JSON schema

    def test_good_dream_tools_raise_no_problem(self):
        s = sentence(words=[{"text": "CHEMIOSMOTIC", "do": "show", "on": "chemiosmotic", "x": 50, "y": 30, "parts": [],
                             "to": []},
                            {"text": "CHEMIOSMOTIC", "do": "split", "on": "todo", "x": 50, "y": 30,
                             "parts": ["CHEMI", "OSMOTIC"], "to": []}],
                     sketch=[{"id": "galat", "kind": "steps", "points": [[10, 20], [20, 30]], "text": "",
                              "style": "thought", "on": ""}],
                     sounds=[{"kind": "glass", "on": "todo"}])
        later = sentence("Par aisa nahi hai.", unsketch=[{"id": "galat", "how": "shatter", "on": "nahi"}])
        film = {"shots": [shot(sentences=[s, later] + [sentence("Ek line.")] * 4, mood="calm")]}
        self.assertEqual(studio_film.dream_problems(film), [])

    def test_wrong_dream_tools_are_named(self):
        s = sentence(words=[{"text": "CHEMI", "do": "split", "on": "", "x": 50, "y": 30, "parts": ["CHEMI"], "to": []},
                            {"text": "CHEMI", "do": "fly", "on": "", "x": 50, "y": 30, "parts": [], "to": [120]}],
                     sketch=[{"id": "", "kind": "measure", "points": [[10, 20]], "text": "", "style": "thought", "on": ""}],
                     unsketch=[{"id": "never", "how": "shatter", "on": ""}],
                     sounds=[{"kind": "trumpet", "on": ""}],
                     acts=[{"part": "gend", "do": "push", "toward": [50, 50], "turns": 0, "rider": "", "with_part": "",
                            "follow": True}])
        bad = shot(sentences=[s], enter="zoom_out", mood="sad")
        bad["visual"]["turn"] = 45
        found = " | ".join(studio_film.dream_problems({"shots": [bad]}))
        for words in ("at least two parts", "needs to [x, y]", "needs an id", "needs 2+ points", "not a sketch drawn earlier",
                      "a sound is one of", "names in with_part", "needs enter_at", "mood must be one of",
                      "visual.turn is 0 or 90", "big words are on 1 of 1 lines"):
            self.assertIn(words, found)

    def test_on_words_time_each_tool(self):
        line = "Ab chemiosmotic shabd ko do hisson mein todo."
        timed = studio_film.on_times([{"text": "X", "on": "todo"}, {"text": "Y", "on": ""}, {"text": "Z", "on": "kabhi"}],
                                     line, 4.0)
        self.assertGreater(timed[0]["at"], 1.5)
        self.assertEqual(timed[1]["at"], 0.3)
        self.assertEqual(timed[2]["at"], 0.3)       # a word the line never says: the line's start

    def test_the_player_gets_the_new_tools(self):
        s = sentence(words=[{"text": "DIFFUSION", "do": "show", "on": "todo", "x": 40, "y": 80, "parts": [], "to": []}],
                     board={"add": ["Kis jagah?"], "lit": ""}, sounds=[{"kind": "match", "on": ""}],
                     acts=[{"part": "gend", "do": "push", "toward": [58, 48], "turns": 0, "rider": "", "with_part": "haath",
                            "follow": True}])
        sh = shot(sentences=[s], enter="zoom_out", enter_at={"x": 61, "y": 52}, mood="mystery", aside=True)
        layers = {"G1": [{"id": "gend", "img": "data:x", "box": [1, 1, 5, 5]}, {"id": "haath", "img": "data:y", "box": [0, 0, 3, 3]}]}
        data = studio_film.player_data({"shots": [sh]}, images={"G1": ""}, audio={}, chapter="", question={}, parts=layers)
        out = data["shots"][0]
        self.assertEqual((out["enter"], out["enter_at"], out["mood"], out["aside"]), ("zoom_out", {"x": 61, "y": 52}, "mystery", True))
        line = out["sentences"][0]
        self.assertEqual(line["words"][0]["text"], "DIFFUSION")
        self.assertIn("at", line["words"][0])
        self.assertEqual(line["board"], {"add": ["Kis jagah?"], "lit": ""})
        self.assertEqual(line["sounds"][0]["kind"], "match")
        self.assertEqual((line["acts"][0]["with"], line["acts"][0]["follow"]), ("haath", True))
        self.assertFalse(out["alive"])             # a cutaway in an analogy is not a living thing


class TheBallAndItsHands(unittest.TestCase):
    def test_the_pushing_hands_are_cut_and_a_two_frame_shot_with_moving_parts_is_allowed(self):
        parts = [{"id": "gend", "name": "gend", "looks": "the ball alone on the slope", "seen": "front", "state": 0},
                 {"id": "gend2", "name": "gend", "looks": "the ball under the hands", "seen": "", "state": 1},
                 {"id": "haath", "name": "haath", "looks": "the two hands on the ball", "seen": "", "state": 1}]
        push = {"part": "gend2", "do": "push", "toward": [58, 48], "turns": 0, "rider": "", "with_part": "haath", "follow": True}
        sh = shot("G10", [sentence("Use dhakelne mein zor, yaani energy, lagti hai.", acts=[push], to_step=1)])
        sh["visual"].update({"type": "photo", "parts": parts, "steps": ["gend akeli", "haath gend par"]})
        self.assertEqual({p["id"] for p in studio_film.acted_parts(sh)}, {"gend2", "haath"})
        self.assertEqual(studio_film.step_problems({"shots": [sh]}), [])
        sh["visual"]["parts"] = parts[:1]                  # two states with no part in the second: a change of shape
        self.assertTrue(studio_film.step_problems({"shots": [sh]}))


class TurnedPicture(unittest.TestCase):
    def test_the_membrane_stands_up_with_its_lumen_on_the_left(self):
        import vm_studio
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "m.png"
            image = Image.new("RGB", (160, 90), (240, 235, 220))             # stroma above
            image.paste((230, 180, 60), (0, 60, 160, 90))                     # lumen below
            image.paste((20, 120, 110), (0, 45, 160, 60))                     # the membrane between them
            image.save(src)
            out = Image.open(vm_studio.turned_picture(src, Path(tmp) / "t.png")).convert("RGB")
            self.assertEqual(out.size, (160, 90))
            left, right = out.getpixel((3, 45)), out.getpixel((156, 45))
            self.assertGreater(left[0] - left[2], 100)                         # gold lumen on the left
            self.assertGreater(right[2], 180)                                   # pale stroma on the right


class Sound(unittest.TestCase):
    def test_every_sound_is_made_by_code(self):
        for kind in film_sound.SOUND_KINDS:
            x = film_sound.sound(kind, 1.5)
            self.assertGreater(len(x), 1000, kind)
            self.assertTrue(math.isfinite(float(abs(x).max())), kind)
            self.assertLessEqual(float(abs(x).max()), 1.0001, kind)
        for kind in studio_film.SOUNDS:
            self.assertIn(kind, film_sound.SOUND_KINDS)

    def test_the_track_lays_the_voice_and_steps_the_music_back(self):
        import numpy as np
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "v.wav"
            t = np.arange(film_sound.RATE) / film_sound.RATE
            film_sound.write_wav(0.5 * np.sin(2 * math.pi * 220 * t), clip)
            mix = film_sound.track([{"start": 1.0, "audio": clip, "dur": 1.0}],
                                   [{"kind": "pop", "t": 0.2}, {"kind": "sound", "what": "applause", "t": 3.0}],
                                   [(0.0, 6.0, "calm")], 6.0)
            r = film_sound.RATE
            self.assertGreater(len(mix), 6 * r)
            self.assertGreater(float(abs(mix[int(1.2 * r):int(1.8 * r)]).mean()), 0.1)     # the voice
            self.assertLessEqual(float(abs(mix).max()), 0.951)
            out = film_sound.write_wav(mix, Path(tmp) / "m.wav")
            with wave.open(str(out)) as w:
                self.assertEqual(w.getframerate(), film_sound.RATE)


class Watching(unittest.TestCase):
    def test_the_check_names_text_outside_a_see_through_part_and_a_still_screen(self):
        import film_watch
        data = {"shots": [{"id": "G1", "sentences": [{"text": "Pehli line."}, {"text": "Doosri line."}]}]}
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "f.html"
            page.write_text("<script>const F=" + json.dumps(data) + ";const NS='x';</script>", encoding="utf-8")
            rec = {"video": "v.webm", "mark": 1.0, "mark_t": 1000.0, "ended": 13200.0,
                   "events": [{"kind": "play", "t": 2000.0, "shot": 0, "k": 0},
                              {"kind": "line", "t": 2000.0, "shot": 0, "k": 0},
                              {"kind": "pop", "t": 2500.0, "shot": 0, "k": 0},
                              {"kind": "line", "t": 7000.0, "shot": 0, "k": 1}],
                   "audits": [{"t": 3000.0, "outside": ["Neeche paani"], "ghost": []},
                              {"t": 8000.0, "outside": [], "ghost": ["gend"]}]}
            real = film_watch.motion
            film_watch.motion = lambda video, start, spans: [{"moving": 90, "still": 0.4}, {"moving": 20, "still": 4.0}]
            try:
                report = film_watch.check(page, rec)
            finally:
                film_watch.motion = real
        self.assertEqual(report["film_start"], 2.0)
        self.assertEqual([x["start"] for x in report["lines"]], [0.0, 5.0])
        self.assertEqual(next(e["t"] for e in report["events"] if e["kind"] == "pop"), 0.5)
        found = " | ".join(report["problems"])
        for words in ("text outside the frame: Neeche paani", "went see-through: gend", "stays still for 4.0 s"):
            self.assertIn(words, found)


class ThePlayer(unittest.TestCase):
    def test_the_player_has_the_dream_tools(self):
        for needed in ("function wordDo(", "function sketchDo(", "function unsketchDo(", "function boardDo(",
                       "function enterShot(", "function dreamLine(", "F.type==='haze'", "a.do==='push'", "a.do==='try'",
                       "a.do==='back'", "function followStep(", "x.taken=true", "ac.leave", "BIEFilm={events,play:",
                       "audit:", ".film.cinema", "/cinema/.test(location.hash)", "function sized("):
            self.assertIn(needed, PLAYER)


if __name__ == "__main__":
    unittest.main()
