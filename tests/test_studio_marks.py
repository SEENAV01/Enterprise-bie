"""A symbol's small letters on screen and in the voice (``bie/brain/studio_marks.py`` and ``studio_marks.js``).

The book reader writes a small letter Unicode has no subscript for after "_" (A_y, v_av, Bohr's n_f, the book's
∆_f H); every player draws it small below the line and the voice says "A y" (16 December 2026).
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import studio_book, studio_film, studio_game, studio_marks, studio_voice  # noqa: E402

BRAIN = ROOT / "bie" / "brain"


def shown(text: str) -> str:
    return "".join(piece if kind == "t" else f"[{kind}:{piece}]" for kind, piece in studio_marks.parts(text))


CASES = {
    "then Aₓ = A cos t, A_y = A sin t and F_z.": "then Aₓ = A cos t, A[sub:y] = A sin t and F[sub:z].",
    "v_av = ∆x/∆t": "v[sub:av] = ∆x/∆t",
    "∆v_z and ΔH_f": "∆v[sub:z] and ΔH[sub:f]",
    "1/n_f² − 1/n_i²": "1/n[sub:f]² − 1/n[sub:i]²",                  # Bohr's n_f, squared
    "10^-3 m and x^2 + e^{-kt}": "10[sup:−3] m and x[sup:2] + e[sup:−kt]",
    "∆_f H = –286 kJ mol⁻¹": "∆[sub:f] H = –286 kJ mol⁻¹",              # Chemistry 6's enthalpy of formation
    "π∗2p²_y and 2p¹_y": "π∗2p²[sub:y] and 2p¹[sub:y]",
    "½ mv²_f =100 J": "½ mv²[sub:f] =100 J",
    "(x+y)^2": "(x+y)[sup:2]",
    "CO_2 and 2^10": "CO[sub:2] and 2[sup:10]",
    "A_z 2": "A[sub:z] 2",
    # stays as written
    "The value is ____ and __________.": "The value is ____ and __________.",
    "file_name and cause_effect": "file_name and cause_effect",
    "max_val_x and speed_of_light": "max_val_x and speed_of_light",
    "H_2O": "H_2O",                     # a mixed word: never half-drawn
    "`a_b`": "`a_b`",                   # code
    "mhrd_ncert/": "mhrd_ncert/",
    "with a cap (^) to distinguish": "with a cap (^) to distinguish",
    "a_-b^2": "a_-b[sup:2]",
}

# real lines of Physics 3 and 4, Chemistry 2, 4 and 6 as the reader gives them (15 December 2026 measure)
BOOK = [
    "designated as 2p_z and *2p_z. [Fig. 4.20(b)]", "E ( )= W₁ + mV_f²/2", "standard molar enthalpy of formation, ∆_f H ,",
    "15. If an object is moving in a plane with constant acceleration a = a = √(aₓ² +a_y²) and",
    "∆_f G/ (kJ mol⁻¹)", "= – 2.303 nRT log V_f/Vᵢ", "of 2pₓ and 2p_y molecular orbitals.",
    "√(v²ₓ +v_y²) = √(15² +98²) =99 m s⁻1 ⊳", "Or, v = i dx/dt + j dy/dt =vₓ i+v_y j.",
    "= Aₓ i+A_y j + Bₓ i+B_y j", "v_y = v – g t", "6.6 l = xp_y – ypₓ, lₓ = yp_z – zp_y, l_y = zpₓ – xp_z",
    "T_f = (2 v sin θ)/g = (2× 28 × sin 30° )/9.8", "= p . (–∆V) = – p ∆V = – p (V_f – Vᵢ )",
    "v_f = (√(2×100 J))/(0.05 kg)", "2p_z¹.Theenergyrequiredforthisexcitationis", "R = Aₓ +Bₓ i+ A_y +B_y j | (3.19b)",
    "∆_r H = ∑ bond enthalpies reactants", "∫ F(x)dx = −∫ dV =Vᵢ −V_f", "tanθ= A_y/Aₓ , θ= tan⁻¹ A_y/Aₓ",
    "1s <  ∗1s <  2s < ∗2s < 2p_z < (π 2pₓ=π 2p_y)", "1/nᵢ² − 1/n_f² = 2.18×10⁻¹⁸ J 1/nᵢ² − 1/n_f²",
    "A₁= Aₓ i, A₂ = A_y j", "a¥b=− b¥a= aₓ a_y a_z", "∆_vap U = ∆_vap H – p∆V = ∆_vap H – ∆n RT",
    "∆_eg H, is the", "mals (except a few) have __________ cervical vertebrae", "v²_h = 2g(H − h)",
]


class Parts(unittest.TestCase):
    def test_marks_are_drawn_small_and_the_rest_stays(self):
        for text, want in CASES.items():
            with self.subTest(text=text):
                self.assertEqual(shown(text), want)

    def test_every_book_mark_is_drawn(self):
        for text in BOOK:
            with self.subTest(text=text):
                left = "".join(piece for kind, piece in studio_marks.parts(text) if kind == "t")
                self.assertNotRegex(left, r"(?<!_)_(?!_)")
                # nothing lost: the letters are the line's, less each lone "_" (a blank's run stays whole)
                self.assertEqual("".join(p for _, p in studio_marks.parts(text)), re.sub(r"(?<!_)_(?!_)", "", text))

    def test_a_line_without_marks_is_one_piece(self):
        self.assertEqual(studio_marks.parts("CO₂ aur H₂O se glucose"), [("t", "CO₂ aur H₂O se glucose")])
        self.assertEqual(studio_marks.parts(""), [("t", "")])
        self.assertFalse(studio_marks.marked("2 PS II"))
        self.assertTrue(studio_marks.marked("A_y"))

    def test_plain_keeps_the_letters_apart(self):
        self.assertEqual(studio_marks.plain("A_y = A sin θ"), "A y = A sin θ")
        self.assertEqual(studio_marks.plain("v_{av}"), "v av")


@unittest.skipUnless(shutil.which("node"), "needs node")
class Script(unittest.TestCase):
    def test_the_players_script_reads_every_line_as_python_does(self):
        texts = list(CASES) + BOOK
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "texts.json"
            src.write_text(json.dumps(texts, ensure_ascii=False), encoding="utf-8")
            code = ("const M=require(process.argv[1]);const L=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'));"
                    "process.stdout.write(JSON.stringify(L.map(s=>M.parts(s).map(p=>[p.k,p.s]))));")
            out = subprocess.run(["node", "-e", code, str(BRAIN / "studio_marks.js"), str(src)],
                                 capture_output=True, text=True, timeout=60, check=True).stdout
        for text, js in zip(texts, json.loads(out)):
            with self.subTest(text=text):
                self.assertEqual(js, [list(p) for p in studio_marks.parts(text)])

    def test_html_escapes_and_marks(self):
        code = ("const M=require(process.argv[1]);process.stdout.write(JSON.stringify("
                "[M.html('<b>A_y</b> & x^2'), M.html('plain <i>')]));")
        out = subprocess.run(["node", "-e", code, str(BRAIN / "studio_marks.js")], capture_output=True, text=True,
                             timeout=60, check=True).stdout
        marked, plain = json.loads(out)
        self.assertEqual(marked, '&lt;b&gt;A<sub class="bm">y</sub>&lt;/b&gt; &amp; x<sup class="bm">2</sup>')
        self.assertEqual(plain, "plain &lt;i&gt;")


class Voice(unittest.TestCase):
    def test_the_voice_says_the_letters_never_the_mark(self):
        self.assertEqual(studio_marks.said("Yahan A_y = A sin θ hai."), "Yahan A y = A sin θ hai.")
        self.assertEqual(studio_marks.said("x^2 + y^3", english=True), "x squared + y cubed")
        self.assertEqual(studio_marks.said("10^-3 m", english=True), "10 to the power minus 3 m")
        self.assertEqual(studio_marks.said("Blank: ____ bharo"), "Blank: ____ bharo")
        self.assertIn("A y", studio_voice.spoken("Yahan A_y = A sin θ hai.", "hi"))
        self.assertEqual(studio_voice.unsaid("Yahan A_y = A sin θ hai.", "hi"), [])
        self.assertEqual(studio_voice.unsaid("v_av = A sin θ", "en"), [])

    def test_a_line_without_marks_is_said_as_before(self):
        line = "सूरज की रोशनी से पानी टूटता है, CO₂ से glucose बनता है."
        self.assertEqual(studio_marks.said(line), line)


class Pages(unittest.TestCase):
    def test_every_player_has_the_slot_and_every_maker_fills_it(self):
        for name in ("studio_player.html", "studio_tall.html", "studio_book_player.html", "studio_game_player.html",
                     "khel/khel_shell.html"):
            with self.subTest(page=name):
                self.assertIn("<script>/*__MARKS__*/</script>", (BRAIN / name).read_text(encoding="utf-8"))
        pages = {"film": studio_film.html({"shots": []}, (BRAIN / "studio_player.html").read_text(encoding="utf-8")),
                 "tall": studio_film.tall_html("a.html", "t"),
                 "book": studio_book.html({}, (BRAIN / "studio_book_player.html").read_text(encoding="utf-8")),
                 "game": studio_game.html({}, (BRAIN / "studio_game_player.html").read_text(encoding="utf-8"))}
        for name, page in pages.items():
            with self.subTest(page=name):
                self.assertIn("var BIEMarks", page)
                self.assertNotIn("/*__MARKS__*/", page)

    def test_the_players_write_their_words_through_the_marks(self):
        film = (BRAIN / "studio_player.html").read_text(encoding="utf-8")
        for spot in ("MK.fill($('sub'),t.en||t.text)", "MK.fill($('key'),s.key||'')", "MK.fill(l.box,l.short||l.text)",
                     "if(x!=null)MK.fill(e,x)", "MK.raw(c)===b.lit"):
            self.assertIn(spot, film)
        for name in ("studio_book_player.html", "studio_game_player.html"):
            self.assertIn("if(x!=null)MK.fill(e,x)", (BRAIN / name).read_text(encoding="utf-8"))
        self.assertIn("BIEMarks.watch(document.getElementById('frame'))",
                      (BRAIN / "khel" / "khel_shell.html").read_text(encoding="utf-8"))


class Browser(unittest.TestCase):
    """The script in a real page: a <sub> in HTML, a lowered <tspan> in SVG, the game's written HTML mended."""

    def test_a_page_draws_the_marks(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        page_html = ("<!doctype html><meta charset=utf-8><body><div id=a></div><svg width=300 height=60>"
                     "<text id=s x=10 y=30 font-size=20></text></svg><div id=frame></div>"
                     "<script>" + (BRAIN / "studio_marks.js").read_text(encoding="utf-8") + "</script><script>"
                     "BIEMarks.fill(document.getElementById('a'),'A_y = A sin θ, blank ____');"
                     "BIEMarks.fill(document.getElementById('s'),'v_av and x^2');"
                     "BIEMarks.watch(document.getElementById('frame'));"
                     "document.getElementById('frame').innerHTML='<p title=\"A_y\">F_z ka hissa</p>';"
                     "</script>")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "marks.html"
            path.write_text(page_html, encoding="utf-8")
            try:
                with sync_playwright() as play:
                    browser = play.chromium.launch()
                    page = browser.new_page()
                    page.goto(path.as_uri())
                    page.wait_for_timeout(100)
                    got = page.evaluate("""() => ({
                        a: document.getElementById('a').innerHTML,
                        text: document.getElementById('a').textContent,
                        drop: (() => { const s = document.querySelector('#a sub'); const r = s.getBoundingClientRect();
                                       const p = document.getElementById('a').getBoundingClientRect(); return r.bottom > p.top; })(),
                        svg: [...document.querySelectorAll('#s tspan')].map(t => [t.textContent, t.getAttribute('dy')]),
                        frame: document.getElementById('frame').innerHTML})""")
                    browser.close()
            except Exception as exc:              # no browser on this machine
                self.skipTest(f"no browser: {exc}")
        self.assertEqual(got["a"], 'A<sub class="bm">y</sub> = A sin θ, blank ____')
        self.assertEqual(got["text"], "Ay = A sin θ, blank ____")
        self.assertEqual(got["svg"], [["v", None], ["av", "0.429em"], [" and x", "-0.300em"], ["2", "-0.600em"]])
        self.assertEqual(got["frame"], '<p title="A_y">F<sub class="bm">z</sub> ka hissa</p>')


if __name__ == "__main__":
    unittest.main()
