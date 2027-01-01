"""Part 6, the screen's words (Navin, 11 December 2026: "screen par aane wale words thode proper readable size mein ho;
jis colour ki cheej hai us colour mein ho"; on Claude's demo: "yeh kaise pata chalega yeh chalta phirta emoji ek
electron hai").

Every word on the frame reads on a phone: at least 1.75 % of the frame's width (12 px when the MP4 plays on a phone held
sideways, 390 px tall) and 12 px on any screen. A name takes the colour of what it names (a moving thing's own colour, a
place's from the picture under its point). A particle carries its scientific mark on its body and its name under it the
first time it comes on a shot unnamed. Measured on the passed films b2 and b6c (SEEKH_LOG, part 6 step 1)."""
import base64
import json
import re
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import studio_film  # noqa: E402

PLAYER = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
KIT = json.loads((ROOT / "bie" / "brain" / "molecule_kit.json").read_text(encoding="utf-8"))
REM = 16.0


def rule(selector: str) -> str:
    """The body of the player's CSS rule that starts with ``selector{``."""
    start = PLAYER.index(selector + "{") + len(selector) + 1
    return PLAYER[start:PLAYER.index("}", start)]


def font(selector: str) -> tuple:
    """(lowest px, middle value, its unit, highest px) of a rule's font-size clamp."""
    m = re.search(r"font-size:clamp\(([\d.]+)rem,(?:calc\()?([\d.]+)(cqw|vh)(\*var\(--rk,1\)\))?,([\d.]+)rem\)", rule(selector))
    assert m, selector
    return float(m.group(1)) * REM, float(m.group(2)), m.group(3), float(m.group(5)) * REM


def png(width: int, height: int, colour_at) -> str:
    """A PNG data URI drawn pixel by pixel (no imaging library)."""
    rows = b"".join(b"\x00" + b"".join(bytes(colour_at(x, y)) for x in range(width)) for y in range(height))

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    raw = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))
    return "data:image/png;base64," + base64.b64encode(raw).decode()


FRAME_WORDS = (".pin", ".pin.old", ".pin.word", ".pin.bubble", ".flab", ".qcard", ".when", "#stage>.side", ".came",
               ".years", ".path", ".board", ".fig .ft", ".beads", ".tbl")


class TheFloors(unittest.TestCase):
    def test_every_word_on_the_frame_reads_on_a_phone(self):
        for selector in FRAME_WORDS:
            low, mid, unit, high = font(selector)
            self.assertGreaterEqual(low, 12, selector)                       # 12 px on any screen
            self.assertEqual(unit, "cqw", selector)                           # sized by the frame, not the window
            self.assertGreaterEqual(mid, 1.75, selector)                      # 12 px on a phone held sideways
            self.assertGreaterEqual(high, 1280 * mid / 100, selector)         # and not cut back on the MP4's frame
            self.assertIn("*var(--rk,1))", rule(selector), selector)        # and tall.html's views by the same factor
        self.assertIn(".view-whole .stage,.view-close .stage{--rk:1.78}", PLAYER)   # 1280 / 720

    def test_the_mp4s_subtitle_reads_on_a_phone(self):
        sub = rule(".film.cinema .sub")
        size = float(re.search(r"font-size:([\d.]+)vh", sub).group(1))
        self.assertGreaterEqual(size * 720 / 100 * 390 / 720, 12)            # was 2.6vh: 10.1 px on a phone sideways

    def test_words_drawn_on_the_picture_and_tags_have_the_floor(self):
        self.assertIn("const READ_PCT=1.75,READ_PX=12;", PLAYER)
        self.assertIn(",readable,", PLAYER)                               # every frame, a few times a second
        self.assertIn("if(spec.tag||many){const fs=Math.max(READ_PCT*rk(),READ_PX/unitPx()),", PLAYER)
        self.assertIn("fl=Math.max(FLOOR*rk(),2000/($('stage').getBoundingClientRect().width||1000))", PLAYER)


class TheMarks(unittest.TestCase):
    def test_a_particle_carries_its_mark_and_its_name(self):
        marks = {name: next(q for q in spec["parts"] if q[0] == "t") for name, spec in KIT["molecules"].items()
                 if name in ("H+", "e-")}
        self.assertEqual(marks["H+"][1], "H⁺")                               # was "+"
        self.assertEqual(marks["e-"][1], "e⁻")                               # was "−"
        self.assertEqual(marks["e-"][4], "#ffffff")                          # white on the blue body
        self.assertEqual(KIT["molecules"]["e-"]["name"], "electron")
        self.assertEqual(KIT["molecules"]["H+"]["name"], "proton")
        self.assertIn("'font-size':q[5]||.62,'font-weight':800,fill:q[4]||'#1a1206'", PLAYER)


def film_page() -> str:
    green, grey = (58, 166, 85), (128, 128, 128)
    picture = png(64, 36, lambda x, y: green if x < 32 else grey)
    data = {"shots": [{"id": "S1", "img": picture, "parts": [], "sentences": [{
        "text": "Stroma hara hai.", "en": "The stroma is green.", "dur": 6,
        "zoom": {"x": 50, "y": 50, "scale": 1},
        "pins": [{"t": "Stroma", "x": 22, "y": 50}, {"t": "Grey place", "x": 72, "y": 70}, {"t": "Low name", "x": 50, "y": 93}],
        "moves": [{"what": "e-", "points": [[10, 20], [40, 22]], "count": 1, "ms": 4000, "colour": "blue", "label": ""}]}]}]}
    data["kit"] = studio_film.kit_for(data["shots"])
    return studio_film.html(data, PLAYER)


class InTheBrowser(unittest.TestCase):
    def look(self, view: dict, hash_: str, query: str = "") -> dict:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "film.html"
            path.write_text(film_page(), encoding="utf-8")
            try:
                with sync_playwright() as play:
                    browser = play.chromium.launch()
                    tab = browser.new_page(viewport=view)
                    errors = []
                    tab.on("pageerror", lambda e: errors.append(str(e)))
                    tab.goto(path.as_uri() + query + hash_)
                    tab.wait_for_function("document.readyState === 'complete' && !!window.BIEFilm", timeout=60000)
                    tab.evaluate("() => { try { stop(); } catch (e) {} show(0, 0); }")
                    tab.wait_for_timeout(1500)
                    seen = tab.evaluate("""() => {
                        const pins = [...document.querySelectorAll('#stage .pin')].map(e => ({text: e.textContent,
                            px: parseFloat(getComputedStyle(e).fontSize), thing: e.classList.contains('thing'),
                            colour: getComputedStyle(e).getPropertyValue('--thing').trim()}));
                        const mark = [...document.querySelectorAll('#stage [data-mol="e-"] text')].filter(t => !t.closest('g.mtag')).map(t => {
                            const m = t.getScreenCTM(); return {text: t.textContent, px: parseFloat(getComputedStyle(t).fontSize) * Math.hypot(m.a, m.b)}; });
                        const meet = [...document.querySelectorAll('#stage g.mtag.meet text')].map(t => t.textContent);
                        const low = [...document.querySelectorAll('#stage .pin')].find(e => e.textContent === 'Low name');
                        const sub = document.getElementById('sub').getBoundingClientRect();
                        return {pins, mark, meet, stage: document.getElementById('stage').getBoundingClientRect().width,
                                low: low ? low.getBoundingClientRect().bottom : null, sub: sub.top}; }""")
                    browser.close()
            except Exception as exc:                      # no browser here
                self.skipTest(f"no browser: {type(exc).__name__}")
        self.assertEqual(errors, [])
        return seen

    def test_on_the_mp4_a_name_reads_on_a_phone_in_its_things_colour(self):
        seen = self.look({"width": 1280, "height": 720}, "#cinema")
        pins = {p["text"]: p for p in seen["pins"]}
        self.assertEqual(set(pins), {"Stroma", "Grey place", "Low name"})
        for p in pins.values():
            self.assertGreaterEqual(p["px"] * 390 / 720, 12)                 # the MP4 on a phone held sideways
        self.assertTrue(pins["Stroma"]["thing"])                              # on the green: green
        hue = int(re.match(r"hsl\((\d+),", pins["Stroma"]["colour"]).group(1))
        self.assertTrue(120 <= hue <= 150, pins["Stroma"]["colour"])
        self.assertFalse(pins["Grey place"]["thing"])                         # on the grey: the plain colours
        self.assertEqual([m["text"] for m in seen["mark"]], ["e⁻"])
        self.assertGreaterEqual(seen["mark"][0]["px"] * 390 / 720, 12)       # the mark reads on the body
        self.assertEqual(seen["meet"], ["electron"])                          # its name, the first time on the shot
        self.assertLessEqual(seen["low"], seen["sub"])                        # a name stays above the subtitle

    def test_in_tall_htmls_view_a_name_reads_on_a_phone(self):
        seen = self.look({"width": 720, "height": 405}, "#cinema", "?view=whole")   # one view of the 720 x 1280 recording
        for p in seen["pins"]:
            self.assertGreaterEqual(p["px"] * 390 / 720, 12, p)              # was 2.7cqw: 10.5 px on the phone
        self.assertGreaterEqual(seen["mark"][0]["px"] * 390 / 720, 9)

    def test_on_a_phone_held_upright_every_name_is_12_px(self):
        seen = self.look({"width": 390, "height": 844}, "")
        self.assertLess(seen["stage"], 400)
        for p in seen["pins"]:
            self.assertGreaterEqual(p["px"], 12, p)
        self.assertGreaterEqual(seen["mark"][0]["px"], 9)                    # a 20 px body at least


if __name__ == "__main__":
    unittest.main()
