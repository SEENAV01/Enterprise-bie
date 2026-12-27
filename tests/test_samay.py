"""When the voice says each word (bie/brain/samay.py), held against the pauses measured in BIE's own voice files."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import chhaya_film, manch, samay, studio_film  # noqa: E402

LINE = "Ab t = 4.0 s ke dono taraf barabar interval lo: Δt = 2.0 s, 1.0 s, 0.5 s, 0.1 s aur 0.01 s."
VOICE = ("अब टी बराबर फ़ोर पॉइंट ज़ीरो सेकंड के दोनों तरफ़ बराबर इंटरवल लो: डेल्टा टी बराबर टू पॉइंट ज़ीरो सेकंड, वन पॉइंट ज़ीरो सेकंड, "
         "ज़ीरो पॉइंट फ़ाइव सेकंड, ज़ीरो पॉइंट वन सेकंड और ज़ीरो पॉइंट ज़ीरो वन सेकंड।")


class TheWordClock(unittest.TestCase):
    def test_a_word_is_timed_where_the_voice_really_says_it(self):
        """Ten lines of jobs ph21-a, ph23-a and ph23-b: where each word after a breath begins, measured in the sound file."""
        rows = json.loads((ROOT / "tests/fixtures/samay_pauses.json").read_text(encoding="utf-8"))
        before, now, bare = [], [], []
        for r in rows:
            line, alone = samay.Bola.of(r["roman"], r["voice"]), samay.Bola.of(r["roman"])
            for place, real in r["pauses"]:
                before.append(abs(place / len(line) * r["seconds"] - real))
                now.append(abs(line.when(place, r["seconds"]) - real))
                bare.append(abs(alone.when(place, r["seconds"]) - real))
        mean = lambda x: sum(x) / len(x)
        self.assertLess(mean(now), 0.16)
        self.assertLess(max(now), 0.45)
        self.assertGreater(mean(before), 3 * mean(now))
        self.assertLess(mean(bare), mean(before))              # no voice text: still by how long each piece is to say

    def test_a_number_is_as_long_as_it_is_said(self):
        line = samay.Bola.of(LINE, VOICE)
        got = [studio_film.said_on(w, line, 15.02) for w in ("4", "2", "1", "5", "aur", "01")]
        self.assertEqual(got, sorted(got))
        for a, b in zip(got, (0.8, 5.9, 7.7, 9.3, 12.9, 13.1)):         # its own voice breathes up to 4.78, 7.68, 9.34 and 12.93
            self.assertLess(abs(a - b), 0.5, got)

    def test_a_letter_or_a_digit_is_found_and_a_part_of_a_number_is_not(self):
        self.assertEqual(samay.place_of("10", "100 m aage, 10 m upar"), 12)
        self.assertEqual(samay.place_of("4", "3.84 par, t = 4.0 s"), 14)
        self.assertEqual(samay.place_of("x", "axis par x(t1)"), 9)
        self.assertEqual(samay.place_of("P", "Point P hai"), 6)
        self.assertIsNone(samay.place_of("7", "3.84 m"))
        line = "Ab graph par us pal ka point P hai, aur v = dx/dt."
        self.assertIsNone(studio_film.said_at(["P"], line, 8.0))                  # why these came as the line began
        self.assertGreater(studio_film.said_on("P", line, 8.0), 3.0)
        self.assertGreater(studio_film.said_on("v", line, 8.0), 5.0)

    def test_the_form_keeps_a_whole_number(self):
        self.assertEqual(chhaya_film.on_word(LINE, "0.1"), "0.1")
        self.assertEqual(chhaya_film.on_word(LINE, "interval lo"), "interval")

    def test_a_line_of_any_kind_is_timed_in_order(self):
        for text, voice in (("", ""), ("...", "।"), ("H₂O todkar O₂ bante hain.", "पानी तोड़कर ऑक्सीजन बनते हैं।"), ("Ek — do", "एक दो"),
                            ("6CO₂ + 12H₂O → C₆H₁₂O₆", "सिक्स सीओटू प्लस ट्वेल्व एचटूओ से ग्लूकोज़")):
            line = samay.Bola.of(text, voice)
            when = [line.when(k, 6.0) for k in range(len(text))]
            self.assertEqual(when, sorted(when), text)
            self.assertTrue(all(0 <= w <= 6.0 for w in when), text)


class NeverABlackShot(unittest.TestCase):
    def plate(self, lean: int):
        import numpy as np
        from PIL import Image
        rng = np.random.default_rng(4)
        a = np.zeros((450, 800, 3), dtype=np.uint8)
        a[:280], a[280:] = (150, 185, 230), (70, 150, 60)
        for x in range(800):
            y = 300 + round(lean * x / 800)
            a[y:y + 18, x] = np.clip(np.array([128, 130, 133]) + rng.integers(-22, 22), 0, 255)
            a[y + 3:y + 5, x] = 235
        return Image.fromarray(a)

    def test_a_road_that_leans_with_lines_on_it_is_found(self):
        """Job ph23-b (2.2c): a drawn road was refused and four lines played on a black screen with a broken picture."""
        self.assertLess(abs(manch.road_lanes(self.plate(5))["near"] - 316 / 450), 0.02)

    def test_a_word_on_a_light_ground_gets_dark_ink(self):
        from PIL import Image
        import film_build
        with tempfile.TemporaryDirectory() as d:
            im = Image.new("RGB", (640, 360), (20, 40, 60))
            im.paste((250, 250, 248), (320, 0, 640, 360))
            im.save(Path(d) / "p.png")
            word = lambda x: {"kind": "text", "style": "ink", "text": "slope", "points": [[x, 40]]}
            film = {"shots": [{"id": "S1", "sentences": [{"sketch": [word(20), word(75), dict(word(75), style="red")]}]}]}
            self.assertEqual(film_build.dark_ink(film, {"S1": Path(d) / "p.png"}), 1)
            self.assertEqual([k["style"] for k in film["shots"][0]["sentences"][0]["sketch"]], ["ink", "syahi", "red"])
        self.assertIn("syahi", studio_film.SKETCH_STYLES)


if __name__ == "__main__":
    unittest.main()
