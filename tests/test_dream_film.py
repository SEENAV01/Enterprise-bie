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
if str(ROOT / "tests") not in sys.path:
    sys.path.insert(0, str(ROOT / "tests"))
import claude_gati  # noqa: E402


def setUpModule():          # Claude's models of 2.1 and 2.2 (tests/claude_gati.py)
    claude_gati.start()


def tearDownModule():
    claude_gati.stop()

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


class RoundTwo(unittest.TestCase):
    """Navin's notes on the dream film (2 December 2026, 10:34): the pushed ball turns, no ghost of the hands, the HTML has
    the sounds, English under the film, the story's heads move, a 2.5D camera."""

    def test_a_half_hidden_ball_takes_the_whole_ball_and_lies_under_the_hands(self):
        layers = {"G10": [{"id": "haath", "img": "data:h", "box": [0, 55, 30, 100], "state": 1},
                          {"id": "gend2", "img": "data:half", "box": [22, 56, 38, 80], "state": 1},
                          {"id": "gend", "img": "data:whole", "box": [24, 63, 34, 80], "state": 0}]}
        parts = [{"id": "gend", "name": "gend", "looks": "ball", "seen": "front", "state": 0},
                 {"id": "gend2", "name": "gend", "looks": "ball", "seen": "front", "state": 1, "whole_from": "gend"},
                 {"id": "haath", "name": "haath", "looks": "hands", "seen": "", "state": 1}]
        sh = shot("G10", [sentence("Use dhakelne mein zor lagti hai.")])
        sh["visual"].update({"type": "photo", "parts": parts, "steps": ["a", "b"]})
        out = studio_film.player_data({"shots": [sh]}, images={"G10": ""}, audio={}, chapter="", question={},
                                      parts=layers)["shots"][0]["parts"]
        ball = next(p for p in out if p["id"] == "gend2")
        self.assertEqual(ball["img"], "data:whole")
        self.assertAlmostEqual(ball["box"][2] - ball["box"][0], 16, places=2)       # as wide as the hidden ball
        self.assertLess([p["id"] for p in out].index("gend2"), [p["id"] for p in out].index("haath"))

    def test_heads_nod_and_shake_and_the_player_moves_them(self):
        for do in ("nod", "shake"):
            self.assertIn(do, studio_film.DOES)
            self.assertIn(do, studio_film.UNCOVERS)
        for needed in ("function wiggle(", "a.do==='nod'||a.do==='shake'", "P.wig="):
            self.assertIn(needed, PLAYER)

    def test_a_big_part_on_grass_is_backed_by_clean_grass(self):
        import base64
        import io
        import vm_studio
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            plate = Image.new("RGB", (100, 50), (40, 160, 40))
            plate.paste((230, 200, 170), (0, 25, 20, 50))                      # a smear where the hands were
            path = Path(tmp) / "G10~1.png"
            plate.save(path)
            cut = Image.new("RGBA", (20, 25), (230, 200, 170, 255))
            buf = io.BytesIO()
            cut.save(buf, "PNG")
            layer = {"id": "haath", "state": 1, "box": [0, 50, 20, 100],
                     "img": "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()}
            film = {"shots": [{"id": "G10", "visual": {"parts": [{"id": "haath", "fill_from": [40, 0]}]}}]}
            out = vm_studio.patch_plates(film, {"G10~1": path}, {"G10": [layer]}, Path(tmp))
            patched = Image.open(out["G10~1"]).convert("RGB")
            r, g, b = patched.getpixel((8, 40))
            self.assertGreater(g, r)                                           # grass now, not the smear
            self.assertEqual(vm_studio.patch_plates({"shots": []}, {"X": path}, {}, Path(tmp)), {"X": path})

    def test_the_player_carries_its_sounds_and_depth(self):
        sounds = {"clips": {"pop": "data:audio/mp4;base64,AA"}, "music": {"calm": "data:audio/mp4;base64,AA"}}
        sh = shot("G9", [sentence("Kamre mein khushboo failti hai.")])
        sh["visual"]["type"] = "photo"
        data = studio_film.player_data({"shots": [sh]}, images={"G9": ""}, audio={}, chapter="", question={},
                                       sounds=sounds, depths={"G9": ["data:image/webp;base64,AA"]})
        self.assertEqual(data["sound"], sounds)
        self.assertEqual(data["shots"][0]["depth"], ["data:image/webp;base64,AA"])
        for needed in ("const BIESound=", "BIESound.event(e)", "function deepLayer(", "function deepStep(", "deepTo(stepAt,true)",
                       "P.z-.45", "canvas.alive,canvas.deep"):
            self.assertIn(needed, PLAYER)

    def test_the_depth_at_a_part_and_the_pinned_depth_model(self):
        import base64
        import io
        import film_depth
        from PIL import Image
        image = Image.new("L", (100, 50), 30)
        image.paste(220, (50, 0, 100, 50))                                     # near on the right
        buf = io.BytesIO()
        image.save(buf, "PNG")
        uri = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
        self.assertGreater(studio_film.depth_at(uri, {"box": [60, 10, 90, 40]}), 0.8)
        self.assertLess(studio_film.depth_at(uri, {"box": [5, 10, 30, 40]}), 0.2)
        self.assertIsNone(studio_film.depth_at("", {"box": [0, 0, 1, 1]}))
        self.assertIn("Apache-2.0", film_depth.LICENCE)
        self.assertEqual(len(film_depth.REVISION), 40)

    def test_the_player_sounds_are_small_and_cover_every_kind(self):
        import shutil
        if not shutil.which("ffmpeg"):
            self.skipTest("ffmpeg")
        made = film_sound.player_sounds(kbps=32)
        self.assertEqual(set(made["clips"]), set(film_sound.SOUND_KINDS))
        self.assertEqual(set(made["music"]), set(film_sound.CHORDS))
        self.assertLess(sum(len(v) for v in made["clips"].values()) + sum(len(v) for v in made["music"].values()), 2_000_000)


class RoundThree(unittest.TestCase):
    """Navin, 2 December 2026, 12:37: heads moved "ajeeb", with a mark left behind; try 3D people inside a photo and a
    story told in 3D; show what was searched for and the experiment that proved Mitchell right."""

    SCENE = {"set": "hall", "benches": [{"x": 0, "z": 0.25, "w": 5}],
             "people": [{"id": "a1", "model": "man_suit", "x": 0, "z": 0, "rot": 3.14},
                        {"id": "m", "model": "man_suit", "x": -1, "z": -2, "hold": "medal"}],
             "lines": {"1": {"camera": [{"t": 0, "pos": [0, 1.5, -3], "at": [0, 1, 1]}],
                             "acts": {"a1": {"anim": "Sitting", "head": "shake"}, "m": {"anim": "Idle", "head": ""}}}}}

    def test_a_good_scene_passes_and_a_bad_one_is_named(self):
        self.assertEqual(studio_film.scene3d_problems("G5", json.dumps(self.SCENE)), [])
        bad = dict(self.SCENE, set="castle", people=[{"id": "x", "model": "robot"}],
                   lines={"one": {"camera": [{"t": 0, "pos": [0, 1]}], "acts": {"y": {"anim": "Dance", "head": "spin"}}}})
        found = " | ".join(studio_film.scene3d_problems("G5", json.dumps(bad)))
        for words in ("set is one of", "model is one of", "needs x and z", "keyed by the sentence number",
                      "acts on 'y'", "anim is one of", "pos and at"):
            self.assertIn(words, found)
        self.assertEqual(studio_film.scene3d_problems("G5", "{nope"), ["G5: visual.scene3d is not JSON"])

    def test_a_scene_renders_one_segment_per_line_as_long_as_its_voice(self):
        sh = shot("G5", [sentence("Pehle bahut logon ne yeh baat nahi maani.")])
        sh["visual"]["scene3d"] = json.dumps(self.SCENE)
        seg = studio_film.scene_segments(sh, {0: 3.9})
        self.assertEqual(len(seg), 1)
        self.assertEqual((seg[0]["id"], seg[0]["k"], seg[0]["overlay"]), ("G5-0", 0, False))
        self.assertAlmostEqual(seg[0]["seconds"], 4.4)
        people = {p["id"]: p for p in seg[0]["scene"]["people"]}
        self.assertEqual((people["a1"]["anim"], people["a1"]["acts"][0]["head"]), ("Sitting", "shake"))
        over = dict(self.SCENE, set="none")
        sh["visual"]["scene3d"] = json.dumps(over)
        self.assertTrue(studio_film.scene_segments(sh, {0: 3.9})[0]["overlay"])
        self.assertEqual(studio_film.scene_segments(sh, {}), [])                 # no voice for the line: nothing to render

    def test_tweens_and_clips_reach_the_player(self):
        sh = shot("G3", [sentence("Phir 1961 mein Peter Mitchell ne nayi baat kahi.")])
        sh["visual"].update({"type": "photo", "steps": ["a", "b", "c"]})
        data = studio_film.player_data({"shots": [sh]}, images={"G3": ""}, audio={}, chapter="", question={},
                                       tweens={"G3": [["data:t1", "data:t2"], ["data:t3"]]},
                                       clips={("G3", 0): {"frames": ["data:c1"], "fps": 12, "overlay": True}})
        out = data["shots"][0]
        self.assertEqual(out["tweens"], [["data:t1", "data:t2"], ["data:t3"]])
        self.assertEqual(out["sentences"][0]["clip"], {"frames": ["data:c1"], "fps": 12, "overlay": True, "at": 0})

    def test_a_clip_can_hold_its_frames_in_an_order(self):
        sh = shot("V1a", [sentence("Socho, ek zamaane mein bade-bade vaigyanik bhi yahi maante the.")])
        sh["visual"].update({"type": "photo"})
        data = studio_film.player_data({"shots": [sh]}, images={"V1a": ""}, audio={}, chapter="", question={},
                                       clips={("V1a", 0): {"frames": ["data:a", "data:b"], "order": [0, 0, 0, 1, 1],
                                                           "fps": 12, "overlay": False}})
        self.assertEqual(data["shots"][0]["sentences"][0]["clip"]["order"], [0, 0, 0, 1, 1])
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("t.clip.order", page)

    def test_the_lens_searches_and_is_checked(self):
        self.assertIn("lens", studio_film.SKETCH_KINDS)
        good = sentence(sketch=[{"id": "k", "kind": "lens", "points": [[40, 40], [60, 30]], "text": "", "style": "ink",
                                 "on": ""}])
        film = {"shots": [shot(sentences=[good] + [sentence("Ek line.")] * 3)]}
        self.assertEqual(studio_film.dream_problems(film), [])
        good["sketch"][0]["points"] = [[40, 40]]
        self.assertTrue(studio_film.dream_problems(film))

    def test_the_player_and_the_tools(self):
        import film_3d
        import film_tween
        for needed in ("function flip(", "function clipStep(", "TWEEN_FPS", "it.kind==='lens'", "t.clip&&t.clip.frames",
                       "canvas.clipc"):
            self.assertIn(needed, PLAYER)
        self.assertIn("Apache-2.0", film_tween.LICENCE)
        self.assertEqual(len(film_tween.REVISION), 40)
        self.assertIn("CC0", film_3d.LICENCE)
        self.assertEqual(len(film_3d.CHARACTERS_REVISION), 40)
        self.assertEqual(set(film_3d.CHARACTERS), set(studio_film.SCENE_MODELS))
        page = film_3d.PAGE.read_text(encoding="utf-8")
        for needed in ('"importmap"', "window.frame", "SkeletonUtils.clone", "hold === 'medal'", "h === 'shake'"):
            self.assertIn(needed, page)


class RailWorld(unittest.TestCase):
    """Navin, 25 December 2026: a 3D world built by code where it explains better (physics: who watches from where);
    his card: "Pehle chhota namuna, dono tareeke". Each train moves by a gati model, so the picture and the numbers
    the teacher says are one motion."""

    SCENE = {"set": "rail", "patri": [0, 5.3], "movers": [
        {"id": "apni", "gati": "keph102_2_1", "cheez": "apni", "patri": 1, "label": "100 km/h"},
        {"id": "bagal", "gati": "keph102_2_1", "cheez": "bagal", "patri": 0, "label": "80 km/h"}],
        "lines": {"3": {"kahani": {"from": 2, "rate": 1}, "khidki": {"from": 4.6}, "ghadi": True,
                        "camera": [{"t": 0, "pos": [-60, 6, 90], "at": [-120, 3, 2], "at_on": "apni"},
                                   {"t": 4.6, "pos": [-130, 3, 4.3], "pos_on": "apni", "at": [-130, 2.8, 0],
                                    "at_on": "apni", "fov": 62}],
                        "hud": [{"text": "Kisaan ki nazar se", "at": "tc", "to": 4.4}]}}}

    def test_a_rail_scene_needs_no_people_and_its_movers_need_a_model(self):
        self.assertEqual(studio_film.scene3d_problems("k6", json.dumps(self.SCENE)), [])
        bad = json.loads(json.dumps(self.SCENE))
        bad["movers"][0]["gati"] = "keph999"
        bad["movers"][1]["cheez"] = "rocket"
        bad["lines"]["3"]["camera"][1]["pos_on"] = "tram"
        bad["lines"]["3"]["kahani"] = {"from": 0, "rate": 0}
        bad["lines"]["3"]["movers"] = ["bus"]
        found = " | ".join(studio_film.scene3d_problems("k6", json.dumps(bad)))
        for words in ("gati names a model BIE holds", "cheez is one of", "camera pos_on 'tram'", "kahani is",
                      "shows 'bus'"):
            self.assertIn(words, found)
        self.assertIn("rail has no movers", " | ".join(studio_film.scene3d_problems("k6", json.dumps(dict(self.SCENE, movers=[])))))
        self.assertTrue(studio_film.drawn_in_3d({"scene3d": json.dumps(self.SCENE)}))

    def test_each_train_is_where_its_model_puts_it_at_every_frame(self):
        from fractions import Fraction
        from bie.brain.saancha import gati
        sh = shot("k6", [sentence("Aapki train."), sentence("Bagal ki train."), sentence("Kisaan ke liye dono tez.")])
        sh["visual"]["scene3d"] = json.dumps(self.SCENE)
        seg = studio_film.scene_segments(sh, {2: 7.5}, fps=4)
        self.assertEqual(len(seg), 1)
        movers = {m["id"]: m for m in seg[0]["scene"]["movers"]}
        model = gati.lao("keph102_2_1")
        for t, x in movers["apni"]["path"]:
            self.assertAlmostEqual(x, float(gati.x(model, "apni", 2 + Fraction(t).limit_denominator(1000))), places=2)
        self.assertEqual((movers["apni"]["length"], movers["apni"]["dir"], movers["apni"]["patri"]), (260.0, 1, 1))
        self.assertEqual(seg[0]["scene"]["ghadi"], {"from": 2, "rate": 1, "at": "tr"})
        self.assertEqual(seg[0]["scene"]["khidki"], {"from": 4.6})
        one = json.loads(json.dumps(self.SCENE))
        one["lines"]["3"]["movers"] = ["bagal"]                                    # a line can show some movers only
        sh["visual"]["scene3d"] = json.dumps(one)
        self.assertEqual([m["id"] for m in studio_film.scene_segments(sh, {2: 7.5}, fps=4)[0]["scene"]["movers"]], ["bagal"])

    def test_the_page_builds_the_rail_world(self):
        import film_3d
        page = film_3d.PAGE.read_text(encoding="utf-8")
        for needed in ("S.set === 'rail'", "pathX(", "pos_on", "at_on", "windowFrame()", "S.ghadi", "m.sire",
                       "InstancedMesh", "m.id !== riding"):
            self.assertIn(needed, page)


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

    def test_the_check_uses_the_clock_laid_recording_and_names_a_choppy_or_unread_one(self):
        import film_watch
        data = {"shots": [{"id": "G1", "sentences": [{"text": "Pehli line."}]}]}
        seen = []
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "f.html"
            page.write_text("<script>const F=" + json.dumps(data) + ";const NS='x';</script>", encoding="utf-8")
            rec = {"video": "v.webm", "mark": 1.0, "mark_t": 1000.0, "ended": 9200.0,
                   "events": [{"kind": "play", "t": 2000.0, "shot": 0, "k": 0},
                              {"kind": "line", "t": 2000.0, "shot": 0, "k": 0}], "audits": [],
                   "clock": {"used": True, "video": "laid.mp4", "read": 0.99, "fps": 7.5, "lag": 35.1}}
            real = film_watch.motion
            film_watch.motion = lambda video, start, spans: seen.append((str(video), start)) or [{"moving": 90, "still": 0.4}]
            try:
                laid = film_watch.check(page, rec)
                rec["clock"] = {"used": False, "read": 0.4, "fps": 20.0}
                unread = film_watch.check(page, rec)
            finally:
                film_watch.motion = real
        self.assertEqual(seen, [("laid.mp4", 0.0), ("v.webm", 2.0)])
        self.assertEqual(laid["film_start"], 0.0)
        self.assertEqual(laid["clock"], {"used": True, "read": 0.99, "fps": 7.5, "lag": 35.1})
        self.assertIn("choppy: 7.5 different pictures a second", " | ".join(laid["problems"]))
        self.assertIn("clock could be read on only 40%", " | ".join(unread["problems"]))


class TheClock(unittest.TestCase):
    """Job cf1r, 3 December 2026: on the studio machine the recording ran behind the page (1.5 s at line 2, 35 s by line
    44), so the MP4's pictures lagged its voice and its last four lines were cut off. Every frame now carries the page's
    clock, and the recording is laid out again by it."""

    def strip(self, ms):
        import film_watch
        bits = [(ms >> (film_watch.CELLS - 3 - b)) & 1 for b in range(film_watch.CELLS - 2)]
        return bytes([255] + [255 if v else 0 for v in bits] + [0])

    def test_a_frame_tells_its_millisecond_and_a_blurred_one_is_not_trusted(self):
        import film_watch
        self.assertEqual(film_watch.read_cells(self.strip(123456)), 123456)
        self.assertIsNone(film_watch.read_cells(bytes([0]) + self.strip(5)[1:]))            # no white start
        self.assertIsNone(film_watch.read_cells(self.strip(5)[:-1] + bytes([255])))         # no black end
        self.assertIsNone(film_watch.read_cells(self.strip(5)[:4] + bytes([128]) + self.strip(5)[5:]))
        self.assertIn("performance.now()", film_watch.CLOCK_JS)
        self.assertIn("tab.evaluate(CLOCK_JS)", (ROOT / "tools" / "film_watch.py").read_text(encoding="utf-8"))

    def test_each_film_frame_takes_the_recorded_frame_of_its_own_moment(self):
        import film_watch
        # the recording runs slow: each recorded frame moves the page's clock 60 ms, the film needs one every 40 ms
        stamps = [1000 + 60 * i for i in range(10)]
        stamps[3] = None                                       # an unreadable frame is skipped
        chosen = film_watch.picks(stamps, 1000, 1400, fps=25)
        self.assertEqual(len(chosen), 10)
        self.assertEqual(chosen[:7], [0, 0, 1, 2, 2, 2, 4])     # 1080 ms -> frame 1; 1240 -> 4 (not the unread 3)
        self.assertEqual(film_watch.picks([None, None], 0, 400), [])

    def test_a_slow_recording_is_laid_out_by_its_clock_and_the_strip_is_hidden(self):
        import subprocess
        import film_watch
        from PIL import Image, ImageDraw
        w, h, cell = film_watch.VIEW["width"], film_watch.VIEW["height"], film_watch.VIEW["width"] // film_watch.CELLS
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            for i in range(50):                                 # 2 s of recording that shows 1.8 s of the page
                im = Image.new("RGB", (w, h), (i * 5, i * 5, i * 5))
                d = ImageDraw.Draw(im)
                for c, v in enumerate(self.strip(1000 + 36 * i)):
                    d.rectangle((c * cell, 0, (c + 1) * cell - 1, film_watch.CLOCK_ROWS - 1), fill=(v, v, v))
                im.save(tmp / f"f{i:03d}.png")
            video = tmp / "rec.webm"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "25", "-i", str(tmp / "f%03d.png"), "-c:v", "libvpx",
                            "-b:v", "4M", str(video)], check=True)
            rec = {"video": str(video), "mark": 0.0, "mark_t": 1000.0, "ended": 1000 + 36 * 49 + 1200,
                   "events": [{"kind": "play", "t": 1000.0}]}
            got = film_watch.align(rec, tmp)
            self.assertTrue(got["used"], got)
            self.assertGreaterEqual(got["read"], 0.95)
            self.assertAlmostEqual(got["lag"], 0.2, delta=0.05)              # what the flash alone would have missed
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", got["video"], "-vf", "scale=64:36,format=gray", "-f",
                                  "rawvideo", "-"], capture_output=True, check=True).stdout
            frames = [raw[k * 64 * 36:(k + 1) * 64 * 36] for k in range(len(raw) // (64 * 36))]
            self.assertEqual(len(frames), 44)                                # 1.764 s of the page at 25 a second
            self.assertAlmostEqual(frames[40][64 * 18 + 32], 44 * 5, delta=6)   # 1600 ms -> recorded frame 44
            self.assertLess(abs(frames[40][32] - frames[40][64 * 18 + 32]), 8)  # the strip is covered


class ThePlayer(unittest.TestCase):
    def test_the_player_has_the_dream_tools(self):
        for needed in ("function wordDo(", "function sketchDo(", "function unsketchDo(", "function boardDo(",
                       "function enterShot(", "function dreamLine(", "F.type==='haze'", "a.do==='push'", "a.do==='try'",
                       "a.do==='back'", "function followStep(", "x.taken=true", "ac.leave", "BIEFilm={events,play:",
                       "audit:", ".film.cinema", "/cinema/.test(location.hash)", "function sized("):
            self.assertIn(needed, PLAYER)


class NamedWhereItGoes(unittest.TestCase):
    """Job cf4, 7 December 2026, line 27: the proton went out of the hydrogen atom's cloud (act ``go``) and its name,
    written where it started, stayed on the empty cloud through line 28. A part that goes away is now named where it
    goes, as it arrives, and its name leaves with the line; every other act keeps the name at the part."""

    def test_a_going_part_is_named_at_its_goal_for_this_line_only(self):
        start = PLAYER.index("function doAct(")
        body = PLAYER[start:PLAYER.index("if(a.do==='squeeze')", start)]
        self.assertIn("if(a.do==='go'&&T)addLabel(P.name,T[0],", body)
        self.assertIn("now+1900,{moving:true})", body)                   # as it gets there; dropped at the next line
        self.assertIn("else addLabel(P.name,P.c[0],Math.max(4,P.box[1]-1),'pin new',now)", body)


class IconPlace(unittest.TestCase):
    """Job cf4, 7 December 2026 (the maker's review, C1): an icon flashed huge at the top-left while it popped in, then
    sat about 110 px right of and below its place (line 5's ✕ in the corner, line 21's flask over CHEMIOSMOTIC). The
    pop's CSS transform replaced the icon's SVG transform attribute while it ran, and its centre origin shifted the
    attribute afterwards. The place now sits on an outer group and the pop runs on an inner one."""

    def test_the_pop_runs_on_an_inner_group(self):
        start = PLAYER.index("if(it.kind==='icon')")
        icon = PLAYER[start:PLAYER.index("return;}", start)]
        self.assertIn("transform:`translate(", icon)
        self.assertIn("ip=sv('g',{},ig)", icon)
        self.assertIn("skPop(ip)", icon)
        self.assertNotIn("skPop(ig)", icon)

    def test_an_icon_lands_on_its_point_while_and_after_it_pops(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        film = {"shots": [shot()], "almaari": {"icons": {"probe": '<path d="M4 4 L20 20 M20 4 L4 20"/>'}}}
        page_html = studio_film.html(film, PLAYER)               # the page as the film stage builds it
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "film.html"
            path.write_text(page_html, encoding="utf-8")
            try:
                with sync_playwright() as play:
                    browser = play.chromium.launch()
                    tab = browser.new_page(viewport={"width": 1280, "height": 720})
                    tab.goto(path.as_uri())
                    seen = tab.evaluate("""async () => {
                        if (!wsvg) worldLayers();
                        sketchDo({id: 'p', kind: 'icon', icon: 'probe', points: [[70, 40]], size: 5});
                        const g = document.querySelector('g.skg[data-id="p"]'), out = [];
                        for (const ms of [60, 150, 600]) {
                          await new Promise(r => setTimeout(r, ms));
                          const r = g.getBoundingClientRect(), v = document.getElementById('world').getBoundingClientRect();
                          out.push([r.left + r.width / 2 - (v.left + .7 * v.width), r.top + r.height / 2 - (v.top + .4 * v.height),
                                    r.width / v.width]);
                        }
                        return out; }""")
                    browser.close()
            except Exception as exc:                      # no browser here
                self.skipTest(f"no browser: {type(exc).__name__}")
        for dx, dy, width in seen:
            self.assertLess(abs(dx), 2)                   # before the fix: 626 px left during the pop, 113 px right after
            self.assertLess(abs(dy), 2)
            self.assertLess(width, 0.06)                  # about 5 % of the width, never the flash of 13-14 %


class OneWordInOnePlace(unittest.TestCase):
    """Film 2.4 g, 1 January 2027: the word of the line before fades for 1.2 s, and the next line's word came in the same place on top of it."""

    def test_a_word_on_its_way_out_makes_room_and_one_beside_it_fades_as_before(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "film.html"
            path.write_text(studio_film.html({"shots": [shot()]}, PLAYER), encoding="utf-8")
            try:
                with sync_playwright() as play:
                    browser = play.chromium.launch()
                    tab = browser.new_page(viewport={"width": 1280, "height": 720})
                    tab.goto(path.as_uri())
                    seen = tab.evaluate("""() => {
                        if (!wsvg) worldLayers();
                        const likho = (id, text, x, y) => { sketchDo({id, kind: 'text', text, style: 'ink', points: [[x, y]]}); ekJagah(); };
                        const hai = () => [...document.querySelectorAll('g.skg')].map(g => g.dataset.id).join(' ');
                        likho('a', 'neeche', 40, 60); likho('b', 'upar', 40, 20);
                        unsketchDo({id: 'a', how: 'fade'}); unsketchDo({id: 'b', how: 'fade'});
                        const out = [hai()];
                        likho('c', 'shuru', 41, 60); out.push(hai());
                        unsketchDo({id: 'c', how: 'fade'}); out.push(hai());
                        likho('d', 'pehle se', 70, 40); likho('e', 'wahin', 70, 40); unsketchDo({id: 'd', how: 'fade'}); out.push(hai());
                        return out; }""")
                    browser.close()
            except Exception as exc:                      # no browser here
                self.skipTest(f"no browser: {type(exc).__name__}")
        self.assertEqual(seen, ["a b",                    # both fade, nothing came
                                "b c",                    # the new word stands where "a" was: "a" is gone, "b" fades on
                                "b c",                    # it fades in its turn, slowly, with nobody in its place
                                "b c e"])                 # and one that goes after the other has come leaves at once


class TheSubtitleBesideThePath(unittest.TestCase):
    """Film 2.4 g, 1 January 2027: the place's name stands at the foot's left and the subtitle had kept as much clear at its right; a long one went to three lines and lay on the scale's nought and the ground."""

    def test_a_long_one_takes_the_width_that_is_there_and_a_short_one_stays_in_the_middle(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "film.html"
            path.write_text(studio_film.html({"shots": [shot()]}, PLAYER), encoding="utf-8")
            try:
                with sync_playwright() as play:
                    browser = play.chromium.launch()
                    tab = browser.new_page(viewport={"width": 1280, "height": 720})
                    tab.goto(path.as_uri() + "#cinema")
                    seen = tab.evaluate("""() => {
                        const st = $('stage'); st.querySelectorAll('.path').forEach(p => p.remove());
                        const p = el('div', 'path'); p.textContent = 'Gaon ki chakki'; st.appendChild(p);
                        const box = text => { $('sub').textContent = text; pathClear(); const r = $('sub').getBoundingClientRect(), q = p.getBoundingClientRect(), em = parseFloat(getComputedStyle($('sub')).fontSize);
                          return {left: r.left, right: r.right, lines: Math.round((r.height - .5 * em) / (1.35 * em)), clear: q.right < r.left || q.bottom < r.top}; };
                        // as long as makes three lines of it between two equal margins and two in all the width that is left, whatever letters this machine has
                        const words = 'The wheel turns slower because there is less water in the canal now and so the stone above it grinds fewer grains in an hour than it did before the summer came'.split(' '), probe = el('span', '');
                        $('sub').textContent = 'x'; probe.style.cssText = 'position:absolute;white-space:nowrap;font:' + getComputedStyle($('sub')).font; $('stage').appendChild(probe);
                        const em = parseFloat(getComputedStyle($('sub')).fontSize), at = p.getBoundingClientRect().right, want = (1280 - 2 * (at + 10) - 1.6 * em) + (1280 - at - 16 - 1.6 * em);
                        let text = ''; for (let i = 0; probe.getBoundingClientRect().width < want; i++) { text = (text + ' ' + words[i % words.length]).trim(); probe.textContent = text; } probe.remove();
                        return [box('The water turns the wheel.'), box(text), box('The water turns the wheel.')]; }""")
                    browser.close()
            except Exception as exc:                      # no browser here
                self.skipTest(f"no browser: {type(exc).__name__}")
        short, long, again = seen
        self.assertEqual((short["lines"], long["lines"]), (1, 2))
        self.assertTrue(short["clear"] and long["clear"] and long["right"] < 1280, seen)
        self.assertAlmostEqual((short["left"] + short["right"]) / 2, 640, delta=3)
        self.assertEqual(short, again)                    # what the long one took is given back


if __name__ == "__main__":
    unittest.main()


class RoundFour(unittest.TestCase):
    """Navin, 2 December 2026, 13:51: every way tried on the whole story in one film; the story told in 3D needs its own
    places (a lab, Mitchell's bench, the experiment), a held magnifier and a raised hand."""

    def scene(self, **over):
        base = {"set": "lab", "people": [{"id": "s2", "model": "woman_dress", "x": 0, "z": 0, "hold": "magnifier"},
                                         {"id": "m", "model": "man_suit", "x": 1, "z": 0, "freeze": 4.0}],
                "lines": {"1": {"camera": [{"t": 0, "pos": [0, 1.6, 3], "at": [0, 1.1, 0]}],
                                "acts": {"s2": {"head": "down", "arm": "lift"},
                                         "m": {"anim": "Sitting", "head": "shake", "arm": "raise", "at": 0.5}}}}}
        base.update(over)
        return base

    def test_the_new_places_props_and_arms_pass_and_bad_ones_are_named(self):
        for place in ("lab", "mlab", "beakers", "hall", "none"):
            self.assertEqual(studio_film.scene3d_problems("V3a", json.dumps(self.scene(set=place))), [], place)
        bad = self.scene(people=[{"id": "s2", "model": "woman_dress", "x": 0, "z": 0, "hold": "sword"}],
                         lines={"1": {"acts": {"s2": {"arm": "wave", "at": -1}}}})
        found = " | ".join(studio_film.scene3d_problems("V3a", json.dumps(bad)))
        for words in ("holds one of", "arm is raise or lift", "an act's at"):
            self.assertIn(words, found)

    def test_a_story_drawn_in_3d_needs_no_picture_prompt(self):
        for place in ("lab", "mlab", "beakers", "hall"):
            self.assertTrue(studio_film.drawn_in_3d({"scene3d": json.dumps(self.scene(set=place))}))
        self.assertFalse(studio_film.drawn_in_3d({"scene3d": json.dumps(self.scene(set="none"))}))

    def test_the_arm_and_its_start_reach_the_render(self):
        sh = shot("V3b", [sentence("Unhone kaha ki beech mein aisa koi molecule hai hi nahi.")])
        sh["visual"]["scene3d"] = json.dumps(self.scene(set="mlab"))
        seg = studio_film.scene_segments(sh, {0: 4.0})[0]
        people = {p["id"]: p for p in seg["scene"]["people"]}
        self.assertEqual({k: people["m"]["acts"][0][k] for k in ("t", "anim", "head", "arm")},
                         {"t": 0.5, "anim": "Sitting", "head": "shake", "arm": "raise"})
        self.assertEqual(people["m"]["freeze"], 4.0)
        self.assertEqual(people["s2"]["hold"], "magnifier")

    def test_the_3d_page_builds_the_places_and_finds_bones_without_dots(self):
        page = (ROOT / "bie" / "brain" / "scene3d.html").read_text(encoding="utf-8")
        for words in ("S.set === 'lab'", "S.set === 'beakers'", "p.hold === 'magnifier'", "arm === 'raise'",
                      "replace(/[^A-Za-z0-9]/g, '')", "person.base"):
            self.assertIn(words, page)

    def test_a_clip_sits_under_the_drawing_layer(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("querySelector('.part, svg.wsvg')", page)

    def test_unchanged_3d_scenes_are_not_rendered_again(self):
        import vm_studio
        sh = shot("V3b", [sentence("Unhone kaha ki beech mein aisa koi molecule hai hi nahi.")])
        sh["visual"]["scene3d"] = json.dumps(self.scene(set="mlab"))
        film = {"shots": [sh]}
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            frame = out / "V3b-0-000.webp"
            from PIL import Image
            Image.new("RGB", (16, 9), "white").save(frame, "WEBP")
            segments = [dict(seg, shot="V3b") for seg in studio_film.scene_segments(sh, {0: 4.0}, fps=10)]
            text = json.dumps({"three": "three", "segments": segments}, sort_keys=True)
            (out / "scene3d.done.json").write_text(json.dumps({"spec": text, "made": {"V3b-0": [str(frame)]}}))
            clips, firsts = vm_studio.scene_clips(film, {("V3b", 0): 4.0}, out, "three", python="/no/such/python", fps=10)
            self.assertEqual(list(clips), [("V3b", 0)])
            self.assertEqual(firsts["V3b"], frame)
            changed, _ = vm_studio.scene_clips(film, {("V3b", 0): 5.0}, out, "three", python="/no/such/python", fps=10)
            self.assertEqual(changed, {})          # a changed scene is rendered again (here it cannot run: nothing)

    def test_the_watcher_reads_the_flash_when_it_is_drawn(self):
        text = (ROOT / "tools" / "film_watch.py").read_text(encoding="utf-8")
        self.assertIn("requestAnimationFrame(() => { const t = performance.now()", text)
        self.assertIn("i.decode()", text)


class LivelyPeople(unittest.TestCase):
    """Navin, 2 December 2026, 16:41-16:47: the people in a 2D model picture move like the dam's turbine; speech bubbles,
    their own voices and sounds make the story lively."""

    def film(self, acts, sketch=(), voices=()):
        parts = [{"id": f"sir_{k}", "name": f"aadmi {k}", "looks": "a head", "seen": "", "state": 0} for k in "abcdef"]
        parts.append({"id": "haath", "name": "medal wala haath", "looks": "an arm", "seen": "", "state": 0})
        sh = shot("H17", [sentence("Pehle bahut logon ne yeh baat nahi maani.", acts=acts, sketch=list(sketch),
                                   voices=list(voices))], aside=True)
        sh["visual"].update({"type": "cutaway", "parts": parts})
        return {"shots": [sh]}

    def test_people_reacting_together_count_as_one_act(self):
        crowd = [{"part": f"sir_{k}", "do": "shake", "toward": [], "turns": 0, "rider": "", "with_part": "", "follow": False}
                 for k in "abcdef"]
        found = " | ".join(studio_film.parts_problems(self.film(crowd)))
        self.assertNotIn("acts in one sentence", found)
        mixed = crowd[:1] + [dict(crowd[0], do=d, part="haath") for d in ("spin", "glow", "squeeze")]
        self.assertIn("acts in one sentence", " | ".join(studio_film.parts_problems(self.film(mixed))))

    def test_an_arm_swings_about_its_shoulder(self):
        swing = {"part": "haath", "do": "swing", "toward": [43, 26], "turns": 14, "rider": "", "with_part": "", "follow": False}
        found = " | ".join(studio_film.parts_problems(self.film([swing])))
        self.assertNotIn("swing on", found)
        self.assertIn("swing on 'haath' needs turns", " | ".join(studio_film.parts_problems(self.film([dict(swing, turns=0)]))))
        self.assertIn("needs toward", " | ".join(studio_film.parts_problems(self.film([dict(swing, toward=[])]))))

    def test_bubbles_and_voices_are_short_and_checked(self):
        good = self.film([], sketch=[{"id": "b", "kind": "bubble", "points": [[18, 45], [11, 36]], "text": "Nahi!",
                                      "style": "ink", "on": "logon"}],
                         voices=[{"text": "Nahi!", "who": "man", "on": "logon"}])
        self.assertEqual(studio_film.dream_problems(good), [])
        bad = self.film([], sketch=[{"id": "b", "kind": "bubble", "points": [[18, 45], [11, 36]],
                                     "text": "yeh ek bahut lamba vakya hai jo bubble mein nahi aata", "style": "ink", "on": ""}],
                        voices=[{"text": "Nahi!", "who": "robot", "on": ""}])
        found = " | ".join(studio_film.dream_problems(bad))
        self.assertIn("speech bubble says a few words", found)
        self.assertIn("a voice is who", found)

    def test_a_voice_reaches_the_player_with_its_audio_and_time(self):
        f = self.film([], voices=[{"text": "Nahi!", "who": "man", "on": "nahi"}])
        data = studio_film.player_data(f, images={"H17": ""}, audio={("H17", 0): {"uri": "data:a", "dur": 4.0}}, chapter="",
                                       question={}, voices={("H17", 0, 0): {"uri": "data:audio/mpeg;base64,AA", "dur": 0.7}})
        said = data["shots"][0]["sentences"][0]["voices"][0]
        self.assertEqual((said["text"], said["audio"][:10]), ("Nahi!", "data:audio"))
        line = data["shots"][0]["sentences"][0]
        self.assertGreaterEqual(said["at"], line["dur"])                  # after the teacher's line, never over her voice
        self.assertGreaterEqual(line["after"], said["at"] + 0.7 - line["dur"])   # the next line waits for it
        none = studio_film.player_data(f, images={"H17": ""}, audio={}, chapter="", question={})
        self.assertNotIn("voices", none["shots"][0]["sentences"][0])          # a voice with no audio is left out

    def test_the_player_and_the_tools_carry_the_lively_ways(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for words in ("it.kind==='bubble'", "it.kind==='shake'", "it.kind==='sparkle'", "it.kind==='burst'",
                      "kind:'swing'", "dreamEvent('say'", "@keyframes bubin"):
            self.assertIn(words, page)
        from bie.brain import studio_voice
        self.assertEqual(set(studio_voice.SIDE_VOICES) | set(studio_voice.CHARACTER_VOICES), set(studio_film.VOICE_WHO))   # + things' own voices (part 6)
        watch = (ROOT / "tools" / "film_watch.py").read_text(encoding="utf-8")
        self.assertIn("#ff00ff", watch)
        self.assertIn('e.get("kind") != "say"', watch)

    def test_applause_is_people_clapping(self):
        import numpy as np
        x = film_sound.sound("applause", 2.0)
        env = np.array([np.abs(x[i:i + 441]).max() for i in range(0, len(x) - 441, 441)])
        self.assertGreater(env.max() / env.mean(), 2.2)     # distinct claps, not an even hiss

    def test_the_player_script_parses(self):
        """A slip in the player's script stops the whole film (round five: a name declared twice); node checks it."""
        import re
        import shutil
        import subprocess
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not installed")
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        scripts = [m for m in re.findall(r"<script>(.*?)</script>", page, re.S) if m.strip()]
        self.assertTrue(scripts)
        with tempfile.TemporaryDirectory() as tmp:
            for i, code in enumerate(scripts):
                path = Path(tmp) / f"player{i}.js"
                path.write_text(code, encoding="utf-8")
                done = subprocess.run([node, "--check", str(path)], capture_output=True, text=True)
                self.assertEqual(done.returncode, 0, done.stderr[-600:])

    def test_a_line_that_draws_moves_the_camera(self):
        still = studio_film.steady_camera([sentence(zoom={"x": 50, "y": 50, "scale": 1.0}),
                                           sentence(zoom={"x": 79, "y": 42, "scale": 1.3},
                                                    sketch=[{"id": "l", "kind": "lens", "points": [[70, 45], [80, 40]],
                                                             "text": "", "style": "ink", "on": ""}])])
        self.assertEqual((still[1]["x"], still[1]["scale"]), (79.0, 1.3))


class Blend(unittest.TestCase):
    """Navin, 2 December 2026, 18:28: ways 1 and 4 together; FILM's melting caught before it is seen (his yes, 16:06)."""

    def test_the_jump_check_tells_close_frames_from_far_ones(self):
        import importlib.util
        import film_tween
        text = (ROOT / "tools" / "film_tween.py").read_text(encoding="utf-8")
        self.assertIn('"how": "cut"', text)
        self.assertIn("trusted", text)
        if importlib.util.find_spec("cv2") is None:
            # a machine without OpenCV (the canonical gate's): the measure fails loudly, never lets a pair through
            with self.assertRaises(ImportError):
                film_tween.jump("a.png", "b.png")
            return
        import numpy as np
        from PIL import Image
        rng = np.random.default_rng(3)
        base = (rng.random((270, 480)) * 255).astype("uint8")
        base = np.asarray(Image.fromarray(base).resize((120, 68)).resize((480, 270)))   # smooth texture
        with tempfile.TemporaryDirectory() as tmp:
            a, near, far = Path(tmp) / "a.png", Path(tmp) / "near.png", Path(tmp) / "far.png"
            Image.fromarray(base).convert("RGB").save(a)
            Image.fromarray(np.roll(base, 3, axis=1)).convert("RGB").save(near)               # the same, moved a little
            Image.fromarray(255 - base).convert("RGB").save(far)                             # something else
            self.assertLess(film_tween.jump(a, near), film_tween.SMOOTH_MAX)
            self.assertGreater(film_tween.jump(a, far), film_tween.SMOOTH_MAX)

    def test_frames_made_earlier_are_measured_again_when_the_film_is_built(self):
        # Navin, 19:29: line 17's hall frames were made before the check and used again unmeasured (they scored 13)
        from unittest import mock
        import film_tween
        far_apart = lambda a, b: 13.0 if "far" in str(b) else 4.9                  # the measure itself: the test above
        made = {"a.png|near.png": ["a__near-01.webp"], "a.png|far.png": ["a__far-01.webp", "a__far-02.webp"]}
        with mock.patch.object(film_tween, "jump", side_effect=far_apart) as measured, \
                mock.patch.object(film_tween, "face_jump", return_value=None):
            kept, report = film_tween.checked(made, base=Path("/frames"))
            self.assertEqual(measured.call_count, 2)                               # every pair measured again
            self.assertEqual(Path(measured.call_args_list[0].args[0]), Path("/frames/a.png"))
            self.assertEqual(kept["a.png|near.png"], ["a__near-01.webp"])
            self.assertEqual(kept["a.png|far.png"], [])                       # far apart: a cut, the old frames dropped
            self.assertEqual(report["a|far"], {"jump": 13.0, "face": None, "how": "cut"})
            self.assertEqual(report["a|near"]["how"], "film")
            kept, report = film_tween.checked(made, base=Path("/frames"), trusted=("a|far",))
            self.assertEqual(len(kept["a.png|far.png"]), 2)                   # watched and passed

    def test_a_face_that_melts_makes_a_pair_far_apart_even_when_the_whole_frame_is_close(self):
        # Navin, 20:37: the room scored 4.8-6.7 and the woman's head still melted (her face: 46 and 59)
        from unittest import mock
        import film_tween
        self.assertTrue(film_tween.far_apart(4.86, 47.1))                  # the room's head turn
        self.assertFalse(film_tween.far_apart(4.94, 10.2))                 # the doubting hall: clean
        self.assertFalse(film_tween.far_apart(6.31, None))                 # no face found: the frame decides
        self.assertTrue(film_tween.far_apart(13.1, None))
        made = {"room-1.png|room-2.png": ["r1", "r2"]}
        with mock.patch.object(film_tween, "jump", return_value=4.86), \
                mock.patch.object(film_tween, "face_jump", return_value=47.1):
            kept, report = film_tween.checked(made, base=Path("/frames"))
        self.assertEqual(kept["room-1.png|room-2.png"], [])
        self.assertEqual(report["room-1|room-2"], {"jump": 4.86, "face": 47.1, "how": "cut"})
        text = (ROOT / "tools" / "film_tween.py").read_text(encoding="utf-8")
        self.assertIn('FACE_REVISION = "3cc26e7f', text)                    # the face model is pinned, with its sha256
        self.assertIn("FACE_SHA256", text)

    def test_a_story_told_beat_by_beat_in_asides_does_not_count_against_the_shot_limit(self):
        # 48 lines may have 16 shots (three lines a shot); the scientists' story takes a picture for each of its lines
        main = [shot(f"G{i}", [sentence()] * 3) for i in range(1, 11)]                       # 30 lines in 10 shots
        story = [shot(f"S{i}", [sentence()], aside=True) for i in range(1, 9)]               # 8 beats, a line each
        tail = [shot("G11", [sentence()] * 10)]
        film = {"shots": main[:1] + story + main[1:] + tail}
        question = {"script_lines": ["x"] * 48}
        self.assertFalse([p for p in studio_film.problems(film, question) if "shots; this" in p])
        for s in story:                                                                       # the same, not asides
            s["aside"] = False
        self.assertTrue([p for p in studio_film.problems(film, question) if "shots; this" in p])

    def test_a_close_up_dived_into_does_not_count_against_the_shot_limit(self):
        # job k13: the thin space's own close-up (L10-11) made 15 shots where 14 were allowed
        # 40 lines in 15 shots, as k13: one line of the thin space in its own close-up
        film = {"shots": [shot(f"G{i}", [sentence()] * 3) for i in range(1, 13)] + [shot("G13", [sentence()] * 2)]}
        close = shot("G14", [sentence()])
        close["dive"] = {"x": 70, "y": 80}
        film["shots"] += [close, shot("G15", [sentence()])]
        question = {"script_lines": ["x"] * 40}
        self.assertFalse([p for p in studio_film.problems(film, question) if "shots; this" in p])
        close["dive"] = {"x": -1, "y": -1}                                                       # a cut, not a dive
        self.assertTrue([p for p in studio_film.problems(film, question) if "shots; this" in p])

    def test_inside_a_story_one_aside_may_dive_into_the_next(self):
        a = shot("P11", [sentence("Socho, ek zamaane mein bade-bade vaigyanik bhi yahi maante the.")], aside=True)
        b = shot("G12", [sentence("Woh saalon tak aise molecule ko dhoondhte rahe.")], aside=True)
        b["dive"] = {"x": 50, "y": 10}
        film = {"shots": [shot("G1", [sentence()]), a, b]}
        found = " | ".join(studio_film.problems(film, {}))
        self.assertNotIn("G12: an aside cuts in", found)
        b["aside"] = False
        self.assertIn("G12: after an aside the film cuts back", " | ".join(studio_film.problems(film, {})))



class FilmMaker(unittest.TestCase):
    """Navin, 2 December 2026, 19:44: "skill bna do ... mai just yeh chahta hun ki skill se vm wala claude wahi aa jaaye
    jahan ab tum khade ho". The scene planner's skill and the one build tool any maker uses."""

    SKILL = ROOT / ".claude" / "skills" / "bie-scene-planner"

    def test_the_skill_names_itself_and_every_file_it_points_to_exists(self):
        import re
        text = (self.SKILL / "SKILL.md").read_text(encoding="utf-8")
        head = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
        self.assertIsNotNone(head)
        self.assertEqual(head.group(1), "bie-scene-planner")
        self.assertIn("film", head.group(2))
        for name in set(re.findall(r"`references/([\w./-]+)`", text)):
            self.assertTrue((self.SKILL / "references" / name).exists(), name)
        for path in ("tools/film_build.py", "tools/film_watch.py", "bie/brain/studio_film.py", "docs/roadmap/NIYAM.md",
                     "CLAUDE.md", "docs/roadmap/STATUS.md", "bie/brain/namuna_film/11.6.3a/"):
            self.assertIn(path, text)
            self.assertTrue((ROOT / path).exists(), path)

    def test_the_skill_keeps_his_verdicts_and_what_he_rejected(self):
        words = " ".join((self.SKILL / "references" / "film-verdicts.md").read_text(encoding="utf-8").split())
        for said in ("tareeka 1 aur tareeka 4 hi shi hai", "haan yeh ab perfect hai", "haan kahani jamti hai",
                     "achha bana hai blend", "Koi sa bhi achha ni laga", "10 mein se 10"):
            self.assertIn(said, words)
        skill = " ".join((self.SKILL / "SKILL.md").read_text(encoding="utf-8").split())
        self.assertIn("after the teacher's line, never over her voice", skill)
        self.assertIn("Claude's demo, not BIE output", skill)
        tried = (self.SKILL / "references" / "kya-try-kiya.md").read_text(encoding="utf-8")
        self.assertIn("only row 16, the full film, is golden", tried)       # the other ways are records, not golden

    def test_the_golden_film_passes_bies_checks_and_is_held_back_from_a_maker_of_its_own_heading(self):
        # Navin, 2 December 2026, 20:37: "haan yeh sahi hai yeh golden namuna hai"
        folder = ROOT / "bie" / "brain" / "namuna_film" / "11.6.3a"
        self.assertIn("haan yeh sahi hai yeh golden namuna hai", (folder / "README.md").read_text(encoding="utf-8"))
        film = json.loads((folder / "film.json").read_text(encoding="utf-8"))
        self.assertEqual(sum(len(s["sentences"]) for s in film["shots"]), 48)
        self.assertEqual(studio_film.dream_problems(film), [])
        self.assertFalse([p for p in studio_film.problems(film, {"script_lines": ["x"] * 48}) if "shots; this" in p])
        skill = " ".join((self.SKILL / "SKILL.md").read_text(encoding="utf-8").split())
        self.assertIn("Never open it, or the golden line numbers in `vyakaran.md`, while you plan heading 11.6.3a itself",
                      skill)
        kinds = (self.SKILL / "references" / "vyakaran.md").read_text(encoding="utf-8")
        self.assertEqual(len([line for line in kinds.splitlines() if line.startswith("| ") and line[2:4].strip().isdigit()]), 18)

    def test_a_grid_of_story_frames_splits_at_its_white_gutters(self):
        import numpy as np
        from PIL import Image
        import grid_split
        grid = np.full((941, 1672, 3), 255, dtype="uint8")
        colours = [(200, 30, 30), (30, 200, 30), (30, 30, 200), (200, 200, 30)]
        boxes = [(0, 0, 833, 466), (841, 0, 1672, 466), (0, 474, 833, 941), (841, 474, 1672, 941)]
        for (x0, y0, x1, y1), c in zip(boxes, colours):
            grid[y0:y1, x0:x1] = c
        with tempfile.TemporaryDirectory() as tmp:
            Image.fromarray(grid).save(Path(tmp) / "d-hall.png")
            files = grid_split.split(Path(tmp) / "d-hall.png")
            self.assertEqual([f.name for f in files], ["hall-1.png", "hall-2.png", "hall-3.png", "hall-4.png"])
            for f, c in zip(files, colours):
                panel = Image.open(f)
                self.assertEqual(panel.size, (1280, 720))
                self.assertEqual(panel.getpixel((640, 360)), c)                    # no white gutter left inside
                self.assertEqual(panel.getpixel((2, 2)), c)

    def test_a_kept_cut_brings_the_plates_of_its_state_pictures_too(self):
        # Navin, 22:01: the hands and the ball stayed behind when the hands pushed (the push frame's plate was left out)
        import film_build
        saved = {"layers": {"G10": [{"id": "haath"}], "G11": [{"id": "turbine"}]},
                 "plates": {"G10": "plate-G10.png", "G10~1": "plate-G10~1.png", "G11": "plate-G11.png"}}
        layers, plates = film_build.kept_cut(saved, Path("/kept"), {"G10": "slope.png"})
        self.assertEqual(set(layers), {"G10"})
        self.assertEqual(plates, {"G10": Path("/kept/plate-G10.png"), "G10~1": Path("/kept/plate-G10~1.png")})
        layers, plates = film_build.kept_cut(saved, Path("/kept"), {"G10": "slope.png"}, skip={"G10"})
        self.assertEqual((layers, plates), ({}, {}))

    def test_the_builder_gives_the_cutter_each_shots_state_pictures(self):
        # the VM rehearsal of 2 December 2026: a maker's own film with the ball pushed up the slope (visual.steps and a
        # part of state 1) reached the cutter without its state pictures, so "parts of state 1 not cut"
        import film_build
        import vm_studio
        from unittest import mock
        from PIL import Image
        from bie.brain import studio_voice
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            for name in ("slope", "push"):
                Image.new("RGB", (64, 36), (90, 120, 60)).save(tmp / f"{name}.png")
            film = {"shots": [{"id": "G10", "visual": {"type": "photo", "image_prompt": "a ball on a slope",
                                                       "steps": ["gend akeli", "haath dhakelte"],
                                                       "parts": [{"id": "gend", "name": "gend", "looks": "the ball",
                                                                  "seen": "small", "acts": [{"at": 0, "do": "move"}]}]},
                               "sentences": [{"roman": "Gend upar jaati hai.", "to_step": 1}]}]}
            (tmp / "film.json").write_text(json.dumps(film))
            (tmp / "placed.json").write_text(json.dumps({"G10": {"parts": {"gend": {"inside": [[50, 50]], "outside": [],
                                                                                    "box": [40, 40, 60, 60]}}}}))
            spec = {"film": "film.json", "pictures": {"G10": "slope.png"}, "states": {"G10": ["slope.png", "push.png"]},
                    "placed": "placed.json", "cache": "cache", "out": "out", "page": "f.html"}
            (tmp / "spec.json").write_text(json.dumps(spec))
            seen = {}

            def cutter(part_film, wanted, paths, folder, **kw):
                seen.update(kw)
                return {}, {}, {"wanted": 1, "cut": 0, "problems": []}
            with mock.patch.object(vm_studio, "cut_parts", cutter), \
                    mock.patch.object(studio_voice, "make", lambda *a, **k: (None, "test")):
                film_build.build(tmp / "spec.json")
            self.assertEqual(seen["states"], {"G10": [tmp / "slope.png", tmp / "push.png"]})

    def test_a_flip_book_holds_its_keys_and_plays_a_backwards_pair_backwards(self):
        import film_build
        uri = lambda path, width=960: str(path)
        between = {("a", "b"): ["ab1", "ab2"]}
        clip = film_build.flipbook([Path("a.png"), Path("b.png"), Path("a.png")], between, 2.0, uri, fps=12)
        frames = [clip["frames"][i] for i in clip["order"]]
        self.assertEqual(frames[0], "a.png")
        self.assertIn("ab1", frames)
        first_back = frames.index("b.png") + frames.count("b.png")
        self.assertEqual(frames[first_back:first_back + 2], ["ab2", "ab1"])   # b back to a: the frames reversed
        self.assertGreaterEqual(len(clip["order"]), 20)                        # about the line's length at 12 a second
        self.assertEqual(len(clip["frames"]), 4)                               # each picture once
