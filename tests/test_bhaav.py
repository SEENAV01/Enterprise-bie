"""Part 6, step 3: feelings at a few turns (Navin, 12 December 2026: "bhav har line par nhi ... main thing is teaching
the science fact ... yeh sabji mein masale ki tarah use hoga"; his lines: the oily layer "I will not let you go!", the
electron that wakes "Subah ho gayi, mamu!", each "usi bhav mein bolta sunai de").

A family of the kriya kosh may carry a feeling: who has it (the moving thing, or the wall that turns it back), a face and
a short line said in the thing's own voice after the teacher's line. A film takes a feeling only at its strongest turns,
never two within four lines, each once, not in its first two lines and never on a question, an answer, an exam line or a
misconception; the thing's science move goes on as before."""
import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import chhaya_film, kriya_kosh, studio_film, studio_voice  # noqa: E402

KOSH = json.loads((ROOT / "bie" / "brain" / "kriya_kosh.json").read_text(encoding="utf-8"))
PLAYER = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
FIX = ROOT / "tests" / "fixtures" / "passed_outputs" / "code_form"


def k18_form() -> tuple:
    import vm_claude_film
    kept = json.load(gzip.open(FIX / "k18-1163b.json.gz", "rt", encoding="utf-8"))
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name, value in (("maps.json", kept["maps"]), ("voices.json", kept["voices"]),
                            ("flips.json", kept["flips"]), ("pictures.json", kept["pictures"])):
            (work / name).write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
        vm_claude_film.code_form(work, kept["chhaya"], kept["question"])
        film = json.loads((work / "film.json").read_text(encoding="utf-8"))
    return kept, [s for shot in film["shots"] for s in shot["sentences"]]


class TheFeelings(unittest.TestCase):
    def test_navins_lines_and_the_order_of_turns(self):
        feel = {f["naam"]: f["bhaav"] for f in KOSH["families"] if f.get("bhaav")}
        self.assertEqual(feel["rokna-lautna"]["line"], "I will not let you go!")
        self.assertEqual(feel["rokna-lautna"]["who"], "wall")
        self.assertEqual(feel["jagna-uchhalna"]["line"], "Subah ho gayi, mamu!")
        self.assertEqual(feel["jagna-uchhalna"]["bolna"], "सुबह हो गई, मामू!")          # said in Hindi
        self.assertEqual(len({b["rank"] for b in feel.values()}), len(feel))
        for b in feel.values():
            self.assertIn(b["who"], ("thing", "wall"))
            self.assertLessEqual(len(b["line"].split()), 6)                          # a short line
        self.assertEqual(kriya_kosh.bhaav_of("rok")["face"], "firm")
        self.assertIsNone(kriya_kosh.bhaav_of("raasta"))


class InThePassedFilm(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kept, cls.lines = k18_form()

    def test_a_few_turns_take_a_feeling_like_a_spice(self):
        felt = {n: s["bhaav"][0] for n, s in enumerate(self.lines, 1) if s.get("bhaav")}
        self.assertEqual(sorted(felt), [13, 18, 36])                 # 3 of 40 lines
        self.assertEqual((felt[18]["what"], felt[18]["face"]), ("e-", "wake"))
        self.assertEqual((felt[36]["who"], felt[36]["line"]), ("wall", "I will not let you go!"))
        gaps = [b - a for a, b in zip(sorted(felt), sorted(felt)[1:])]
        self.assertTrue(all(g >= chhaya_film.FEEL_GAP for g in gaps))
        self.assertEqual(len({b["face"] + b["line"] for b in felt.values()}), len(felt))   # each once
        rows = {r["n"]: r for r in self.kept["chhaya"]["lines"]}
        for n in felt:
            self.assertGreater(n, 2)
            self.assertFalse(chhaya_film.NO_FEELING & set(rows[n].get("kaam") or []), n)

    def test_the_line_is_said_in_its_own_voice_and_shown_in_a_bubble(self):
        line18 = self.lines[17]
        self.assertIn({"text": "सुबह हो गई, मामू!", "who": "electron", "on": ""}, line18["voices"])
        bubble = next(x for x in line18["sketch"] if x["id"] == "bhaav18")
        self.assertEqual((bubble["kind"], bubble["text"]), ("bubble", "Subah ho gayi, mamu!"))
        body = bubble["points"][1]
        self.assertTrue(5 <= body[1] <= chhaya_film.BAND_TOP - 4, body)               # inside the frame
        mover = next(m for m in line18["moves"] if m.get("how") == "jag")
        self.assertTrue(mover.get("stay"))                                           # it stays to say it
        self.assertEqual(bubble["points"][0], mover["points"][-1])
        line36 = self.lines[35]
        self.assertIn({"text": "I will not let you go!", "who": "wall", "on": ""}, line36["voices"])
        self.assertTrue(any(x.get("icon") == "ban" for x in line36["sketch"]))       # the ban stays; the face beside it

    def test_the_science_is_untouched(self):
        for n in (18, 36):
            self.assertTrue(any(m.get("how") for m in self.lines[n - 1]["moves"]))


class TheVoices(unittest.TestCase):
    def test_a_things_voice_is_kokoros_at_its_own_pitch(self):
        self.assertEqual(set(studio_film.CHARACTERS), set(studio_voice.CHARACTER_VOICES))
        self.assertTrue(set(studio_film.CHARACTERS) <= set(studio_film.VOICE_WHO))
        made = []

        class Fake:
            def __init__(self, language, who, **kw):
                self.voice, self.lang = studio_voice.KOKORO_VOICES[who][language]

            def speak(self, text, pace):
                import numpy as np
                made.append((self.voice, self.lang, round(pace, 3), text))
                return np.zeros(24000, dtype="float32"), 24000
        with mock.patch.object(studio_voice, "KokoroEngine", Fake), mock.patch.dict(studio_voice._SIDE, {}, clear=True), \
                mock.patch.object(studio_voice, "to_mp3", lambda wav: None):
            wall = studio_voice.side_say("I will not let you go!", "wall")
            electron = studio_voice.side_say("सुबह हो गई, मामू!", "electron")
        self.assertEqual(made[0][:2], ("bm_lewis", "en-gb"))
        self.assertEqual(made[1][:2], ("hm_psi", "hi"))                              # Devanagari: the Hindi voice
        self.assertAlmostEqual(wall["dur"], 1 / 0.82, places=2)                     # a deep wall: played slower
        self.assertAlmostEqual(electron["dur"], 1 / 1.3, places=2)                  # a small electron: higher, quicker
        self.assertAlmostEqual(made[1][2], 1.08 / 1.3, places=3)                     # spoken slower by its pitch

    def test_the_film_check_takes_a_things_voice(self):
        film = {"shots": [{"sentences": [{"voices": [{"text": "I will not let you go!", "who": "wall", "on": ""}]}]}]}
        said = [p for p in studio_film.problems(film, {}) if "a voice is who" in p]
        self.assertEqual(said, [])


class TheWaking(unittest.TestCase):
    """Navin, 12 December 2026, on step 3's video: "activation dikhana jagana thoda sa aur effect ho sakta hai". The
    electron wakes when the light that wakes it gets there (on k18's L18 it had leapt the moment it came, before the light
    reached it), and then a flash, a jolt, a crouch, a leap with bursts and sparks and a glowing flight."""

    LIGHT = {"what": "light", "points": [[22.5, 2.0], [16.5, 40.0]], "ms": 1400, "at": 0.3, "hold": True, "how": "gir"}
    E = {"what": "e-", "points": [[16.5, 43.0], [17.0, 20.0]], "ms": 3854, "at": 2.5, "how": "jag", "stay": True}

    def test_it_wakes_when_the_light_gets_there(self):
        light, e = studio_film.woken([dict(self.LIGHT), dict(self.E)])
        hit = e["at"] + e["wake"] * e["ms"] / 1000
        self.assertAlmostEqual(hit, 3.1, places=2)                # the held light's arrival after it is seen asleep
        self.assertEqual(e["at"], 2.0)                            # it comes a moment early, to be seen asleep
        self.assertGreaterEqual(e["ms"] / 1000 - (hit - e["at"]), studio_film.WAKE_AFTER - 1e-6)
        self.assertEqual(light, self.LIGHT)

    def test_nothing_reaches_it_and_it_keeps_the_short_sleep(self):
        far = dict(self.LIGHT, points=[[80.0, 2.0], [80.0, 40.0]])
        self.assertNotIn("wake", studio_film.woken([far, dict(self.E)])[1])
        gone = dict(self.LIGHT, hold=False)                       # the light came and went before the electron did
        self.assertNotIn("wake", studio_film.woken([gone, dict(self.E)])[1])
        quiet = dict(self.E, how="raasta")
        self.assertNotIn("wake", studio_film.woken([dict(self.LIGHT), quiet])[1])

    def test_the_page_times_it(self):
        page = (ROOT / "bie" / "brain" / "studio_film.py").read_text(encoding="utf-8")
        self.assertIn("woken(in_time(held(", page.replace("\n", "").replace(" ", ""))
        for piece in ("fx('flash'", "fx('sparks'", "fx('spark'", "'startle'", "'joy'", "ac.wake"):
            self.assertIn(piece, PLAYER)


class InTheBrowser(unittest.TestCase):
    def test_the_electron_wakes_with_a_face_and_the_wall_frowns_where_it_was_hit(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        sentences = [
            {"text": "jag", "en": "jag", "dur": 5, "zoom": {"x": 50, "y": 50, "scale": 1}, "pins": [],
             "moves": [{"what": "e-", "points": [[30, 70], [40, 40]], "count": 1, "ms": 3000, "colour": "blue", "label": "",
                        "how": "jag", "size": 2.0, "stay": True, "wake": 0.3}],
             "bhaav": [{"who": "thing", "what": "e-", "how": "jag", "face": "wake", "at": [40, 40], "line": "Subah ho gayi, mamu!"}]},
            {"text": "rok", "en": "rok", "dur": 5, "zoom": {"x": 50, "y": 50, "scale": 1}, "pins": [],
             "moves": [{"what": "H+", "points": [[20, 50], [48, 50], [22, 54]], "count": 1, "ms": 2600, "colour": "gold",
                        "label": "", "how": "rok", "size": 2.0}],
             "bhaav": [{"who": "wall", "what": "H+", "how": "rok", "face": "firm", "at": [52, 40], "line": "I will not let you go!"}]}]
        data = {"shots": [{"id": "S1", "img": "", "parts": [], "sentences": sentences}]}
        data["kit"] = studio_film.kit_for(data["shots"])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "film.html"
            path.write_text(studio_film.html(data, PLAYER), encoding="utf-8")
            try:
                with sync_playwright() as play:
                    browser = play.chromium.launch()
                    tab = browser.new_page(viewport={"width": 1280, "height": 720})
                    errors = []
                    tab.on("pageerror", lambda e: errors.append(str(e)))
                    tab.goto(path.as_uri() + "#cinema")
                    tab.wait_for_function("!!window.BIEFilm", timeout=60000)
                    looks = []
                    tab.evaluate("() => { try { stop(); } catch (e) {} show(0, 0); }")
                    for _ in range(24):
                        tab.wait_for_timeout(150)
                        looks.append(tab.evaluate("""() => { const f = document.querySelector('#stage g.face:not(.wallface)');
                            if (!f) return {shown: 0};
                            const z = [...f.querySelectorAll('text:not(.bang)')].filter(t => +t.getAttribute('opacity') > .2).length;
                            const o = s => +f.querySelector(s).getAttribute('opacity');
                            return {shown: +f.getAttribute('opacity'), z, pupil: o('.pupil'), white: o('.eyewhite'), bang: o('.bang'),
                                    open: f.querySelector('.mouth').getAttribute('fill') !== 'none'}; }"""))
                    tab.evaluate("() => { try { stop(); } catch (e) {} show(0, 1); }")
                    tab.wait_for_timeout(300)
                    early = tab.evaluate("() => { const w = document.querySelector('#stage g.wallfeel'); return w ? +w.getAttribute('opacity') : -1; }")
                    tab.wait_for_timeout(2200)
                    late = tab.evaluate("() => { const w = document.querySelector('#stage g.wallfeel'); return w ? +w.getAttribute('opacity') : -1; }")
                    browser.close()
            except Exception as exc:
                self.skipTest(f"no browser: {type(exc).__name__}")
        self.assertEqual(errors, [])
        def first(test):
            return next((i for i, l in enumerate(looks) if l["shown"] == 1 and test(l)), 99)
        asleep = first(lambda l: l["z"] > 0 and l["pupil"] == 0)                             # eyes shut, z z
        startled = first(lambda l: l["bang"] == 1 and l["white"] == 1 and l["pupil"] == 1)   # hit: eyes wide, "!"
        joyful = first(lambda l: l["open"] and l["bang"] == 0)                               # flying: a wide open smile
        self.assertLess(asleep, startled, looks)
        self.assertLess(startled, joyful, looks)
        self.assertLess(joyful, 99, looks)
        self.assertEqual(early, 0)                                                          # the wall frowns when hit
        self.assertGreater(late, .9)


if __name__ == "__main__":
    unittest.main()
