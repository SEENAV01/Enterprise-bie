"""BIE's pages on a phone, and the layer that opens under a KYUN (31 December 2026). Navin's review of the notes: "Mobile viewport aur readability bhi fix karo." The notes were opened as a file, and the file
said nothing of a phone: it was laid out 980 points wide and shrunk to the screen, on every phone, while every check of ours had set the width itself."""
import base64
import re
import tempfile
import unittest
from io import BytesIO
from pathlib import Path

from bie.brain import kitab_panna as kp

ROOT = Path(__file__).resolve().parents[1]
MACHINE_KE = {"manch.html", "scene3d.html"}      # drawn for a film's camera, never opened by a person
BAATEIN = [{"point": "p1", "shart": "Jab ketli band ho.", "notes": [{"khaana": "seedhi baat", "kya": "Ketli mein bhaap dhakkan ko upar dhakelti hai."}],
            "kyun": [{"n": 1, "baat": "Bhaap dhakkan ko andar se dhakelti hai.", "q": "Ketli ka dhakkan upar kyun uchhalta hai?", "aur": {"q": "Bhaap dhakelti kaise hai?", "a": "Molecules dhakkan se takra kar force lagate hain. Garam hone par takkar badhti hai."}},
                     {"n": 2, "baat": "Chulha ketli ko garam karta hai."}], "galat": [{"n": 1, "soch": "Paani dhakkan uthata hai.", "lagta": "Ubalte waqt hilta hua paani hi dikhta hai.", "sach": "Upar bhaap hai."}]}]
FILM = {"shots": [{"id": "s1", "title": "Ketli", "sentences": [{"roman": "Ketli ka dhakkan uchhalta hai."}]}, {"id": "s2", "title": "Chulha", "sentences": [{"roman": "Chulha ketli ko garam karta hai."}]}]}


def panna():
    d = kp.drishya_film(FILM, {"s1": "ketli", "s2": "chulha"}, {"ketli": [{"naam": "Dhakkan", "box": [30, 10, 70, 30], "aur": []}]})
    return kp.panna_soch(BAATEIN, d, heading="9.9", sawaal="Dhakkan kyun uchhalta hai?")


def text():
    from PIL import Image
    plain = BytesIO()
    Image.new("RGB", (160, 90), (120, 140, 130)).save(plain, "PNG")
    uri = "data:image/png;base64," + base64.b64encode(plain.getvalue()).decode()
    return kp.page(panna(), tasveeren={"ketli": uri, "chulha": uri}, title="9.9")


class EveryPage(unittest.TestCase):
    def test_every_page_a_person_opens_says_it_is_for_a_phone_too(self):
        pages = [p for p in (ROOT / "bie" / "brain").rglob("*.html") if p.name not in MACHINE_KE]
        self.assertGreater(len(pages), 8)
        for p in pages:
            head = p.read_text(encoding="utf-8")[:1500].lower()
            self.assertTrue(head.lstrip().startswith("<!doctype html>"), p.name)
            self.assertRegex(head, r'<meta name="?viewport"? content="?width=device-width', p.name)


class TheLayer(unittest.TestCase):
    def test_a_kyun_carries_its_question_and_the_layer_under_it(self):
        rows = [r for r in panna()["rows"] if r["kism"] == "kyun"]
        self.assertEqual((rows[0]["q"], rows[0]["aur"]["q"], len(rows[0]["aur"]["lines"]), "aur" in rows[1], "q" in rows[1]), ("Ketli ka dhakkan upar kyun uchhalta hai?", "Bhaap dhakelti kaise hai?", 2, False, False))
        self.assertTrue(all(x["drishya"] for x in rows[0]["aur"]["lines"]))

    def test_the_half_that_is_right_is_granted_before_the_thought_is_broken(self):
        row = next(r for r in panna()["rows"] if r["kism"] == "galat")
        self.assertEqual(row["lagta"], "Ubalte waqt hilta hua paani hi dikhta hai.")
        self.assertNotIn(row["lagta"], [q["text"] for q in row["lines"]])                    # it is no line that a picture is read with
        self.assertIn("Aisa kyun lagta hai: ", text())

    def test_on_a_phone_it_opens_and_the_hands_buttons_are_off_the_picture(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            (Path(tmp) / "p.html").write_text(text(), encoding="utf-8")
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                  # no browser on this machine
                self.skipTest(str(exc)[:80])
            for w, h in ((412, 839), (863, 360), (320, 658)):
                tab, wrong = browser.new_context(viewport={"width": w, "height": h}, is_mobile=True, has_touch=True, device_scale_factor=2).new_page(), []
                tab.on("pageerror", lambda e: wrong.append(str(e)))
                tab.goto((Path(tmp) / "p.html").as_uri())
                self.assertEqual(tab.evaluate("[innerWidth, document.compatMode, document.documentElement.scrollWidth <= innerWidth]"), [w, "CSS1Compat", True])
                size = tab.evaluate("parseFloat(getComputedStyle(document.querySelector('#kitab p .t')).fontSize)")
                self.assertGreaterEqual(size, 16)
                n = tab.evaluate("PANNA.seq.length")
                walk = "()=>{const s=new Set();PANNA.go(0,true);for(let i=0;i<40;i++){s.add(PANNA.at());document.getElementById('aage').click();}return s.size;}"
                self.assertEqual(tab.evaluate(walk), n - 2)             # what is closed is not read on to
                tab.locator(".gq").first.tap()
                self.assertEqual(tab.evaluate("PANNA.seq[PANNA.at()].q.text"), "Molecules dhakkan se takra kar force lagate hain.")
                self.assertEqual(tab.evaluate(walk), n)
                hit = tab.evaluate("()=>{const m=document.getElementById('manch').getBoundingClientRect(),k=document.getElementById('kitab').getBoundingClientRect(),see=innerWidth<innerHeight?{l:0,r:m.right,t:0,b:k.top}:{l:0,r:k.left,t:0,b:m.bottom};"
                                   "return [...document.querySelectorAll('#chalo button')].filter(b=>{const r=b.getBoundingClientRect();return r.left<see.r-1&&r.right>see.l&&r.top<see.b-1&&r.bottom>see.t||r.height<44;}).length;}")
                self.assertEqual(hit, 0, (w, h))
                self.assertEqual(wrong, [])
            browser.close()


if __name__ == "__main__":
    unittest.main()
