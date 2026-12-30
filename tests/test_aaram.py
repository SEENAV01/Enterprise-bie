"""A page on which nothing moves does no work (31 December 2026). Measured before: BIE's notes of 11.6 and its film, open and untouched, kept the browser at work all the time (5.05 s of every 5 s
on this machine), for the same picture drawn again and again. A tablet's battery and a small laptop pay for that. Each page rests in its own way and wakes at once."""
import base64
import tempfile
import unittest
from contextlib import contextmanager
from io import BytesIO
from pathlib import Path

from PIL import Image

from bie.brain import ghatna_film as gf
from tests.test_ghatna_kahani import LINES, NAKSHA, PARCHI
from tests.test_ghatna_sudhaar import ANAJ, khula
from tests.test_screen_words import film_page

# how many pictures a canvas is given, how many frames the page asks for, and a clock that can be put forward
GINO = """window.__n=0;window.__r=0;window.__aage=0;{const P=CanvasRenderingContext2D.prototype,o=P.clearRect;P.clearRect=function(...a){window.__n++;return o.apply(this,a);};
const r=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>{window.__r++;return r(f);};const p=performance.now.bind(performance);performance.now=()=>p()+window.__aage;}"""


def plain() -> str:
    out = BytesIO()
    Image.new("RGB", (160, 90), (120, 140, 130)).save(out, "PNG")
    return "data:image/png;base64," + base64.b64encode(out.getvalue()).decode()


@contextmanager
def tab_of(case, text: str):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        case.skipTest("playwright is not installed here")
    with tempfile.TemporaryDirectory() as box, sync_playwright() as pw:
        (Path(box) / "p.html").write_text(text, encoding="utf-8")
        try:
            browser = pw.chromium.launch()
        except Exception as exc:                                                       # no browser on this machine
            case.skipTest(str(exc)[:80])
        tab, errors = browser.new_page(viewport={"width": 1280, "height": 800}), []
        tab.on("pageerror", lambda e: errors.append(str(e)))
        tab.add_init_script(GINO)
        tab.goto((Path(box) / "p.html").as_uri())
        yield tab
        case.assertEqual(errors, [])
        browser.close()


def kaam(tab, ms: int = 700) -> tuple:
    """How many pictures were drawn and frames asked for in this while."""
    a = tab.evaluate("[__n,__r]")
    tab.wait_for_timeout(ms)
    b = tab.evaluate("[__n,__r]")
    return b[0] - a[0], b[1] - a[1]


class Aaram(unittest.TestCase):
    def test_the_worlds_picture_is_drawn_once_when_it_stands(self):
        """``wahi``: the same moment, the same size, the eye at rest, nobody else's picture on the canvas."""
        film = gf.banao(PARCHI, LINES)
        with tempfile.TemporaryDirectory() as box:
            gf.page(PARCHI, film, NAKSHA, plain(), Path(box) / "f.html")
            text = (Path(box) / "f.html").read_text(encoding="utf-8")
        with tab_of(self, text) as tab:
            tab.wait_for_function("!!window.FILM")
            got = tab.evaluate("""async () => { const P = window.PACK, mk = () => window.GHATNA_FILM(P.khel[0], P.film, P), A = mk(), B = mk(); await A.M.taiyaar; await B.M.taiyaar; await document.fonts.ready;
                const v = document.createElement('canvas'); v.width = 800; v.height = 450; const c = v.getContext('2d'), out = {pehle: A.wahi(c, 800, 450, 1, 3, 400)};
                A.paint(c, 800, 450, 1, 3, 3, 400, null); out.khadi = A.wahi(c, 800, 450, 1, 3, 400); const a = v.toDataURL(); A.paint(c, 800, 450, 1, 3, 3, 400, .016); out.wahi = a === v.toDataURL();
                out.doosra_pal = A.wahi(c, 800, 450, 1, 3.5, 400); out.doosra_naap = A.wahi(c, 801, 450, 1, 3, 400);
                B.paint(c, 800, 450, 1, 9, 9, 400, null); out.kisi_aur_ki = A.wahi(c, 800, 450, 1, 3, 400); out.uski = B.wahi(c, 800, 450, 1, 9, 400);
                A.paint(c, 800, 450, 1, 3, 3, 400, null); let chala = false, ruka = 0; for (let f = 3; f < 40 && !chala; f += .5) { A.paint(c, 800, 450, 1, f, f, 400, .016); if (!A.wahi(c, 800, 450, 1, f, 400)) { chala = true; while (!A.wahi(c, 800, 450, 1, f, 400) && ruka < 900) { A.paint(c, 800, 450, 1, f, f, 400, .016); ruka++; } } }
                return {...out, chala, ruka}; }""")
        self.assertEqual({k: v for k, v in got.items() if k != "ruka"}, {"pehle": False, "khadi": True, "wahi": True, "doosra_pal": False, "doosra_naap": False, "kisi_aur_ki": False, "uski": True, "chala": True})
        self.assertTrue(0 < got["ruka"] < 900, got["ruka"])                              # while the eye is on its way it is drawn, and it does arrive

    def test_a_film_that_stands_rests_and_play_wakes_it(self):
        with tab_of(self, film_page()) as tab:
            tab.wait_for_function("document.readyState==='complete'&&!!window.BIEFilm")
            self.assertGreater(kaam(tab)[1], 10)                                         # it has just come: the picture lives
            tab.evaluate("__aage+=21000")
            tab.wait_for_timeout(300)
            self.assertEqual(kaam(tab), (0, 0))
            tab.evaluate("show(0,0)")                                                    # another line is shown by the page itself
            tab.wait_for_timeout(250)
            self.assertGreater(kaam(tab)[1], 10)
            tab.evaluate("__aage+=21000")
            tab.wait_for_timeout(300)
            self.assertEqual(kaam(tab), (0, 0))
            tab.mouse.move(300, 300)
            self.assertGreater(kaam(tab)[1], 10)
            tab.evaluate("__aage+=21000")
            tab.wait_for_timeout(300)
            tab.click("#play")
            tab.evaluate("__aage+=21000")                                                # a film that runs never rests
            self.assertGreater(kaam(tab)[1], 10)

    def test_a_game_that_waits_breathes_slowly_then_stands_and_a_touch_wakes_it(self):
        with khula(self, [ANAJ]) as tab:
            tab.evaluate("()=>{" + GINO + "}")
            tab.evaluate("KHEL.jao(1)")
            tab.wait_for_function("KHEL.state().phase==='socho'")
            tab.mouse.move(5, 5)
            tab.wait_for_timeout(300)
            lively = kaam(tab, 1500)[0]
            tab.evaluate("__aage+=13000")
            tab.wait_for_timeout(200)
            slow = kaam(tab, 1500)[0]
            self.assertGreater(slow, 3)
            self.assertLessEqual(slow, 31)
            self.assertGreaterEqual(lively, slow)
            tab.evaluate("__aage+=60000")
            tab.wait_for_timeout(300)
            self.assertEqual(kaam(tab, 900)[0], 0)
            tab.mouse.move(8, 8)
            self.assertGreater(kaam(tab, 900)[0], 3)


if __name__ == "__main__":
    unittest.main()
