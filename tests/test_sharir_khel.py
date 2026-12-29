"""A puppet that a run moves, and the game of two worlds side by side (bie/brain/sharir_drishya.py, sharir_khel.py). The forms are the tests' own."""
import io
import json
import shutil
import subprocess
import tempfile
import unittest
from copy import deepcopy
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from bie.brain import sharir_drishya as sd
from bie.brain import sharir_khel as sk
from bie.brain.saancha import sharir


def model(**k):
    return {"schema": sharir.SCHEMA, "sharir": {"oonchai": 1.5, "vazan": 42}, "zameen": {"pakad": 0.7}, "kahan_se": "his middle's first place", **k}


def chalna():
    return {"schema": sk.SCHEMA, "naam": "Kaun badhata hai", "kaun": "ladki", "zameen": {"naam": "Raasta", "rang": "#777777"}, "pehle": "Dekho.", "model": model(kaam=[{"kya": "chalna", "kadam": 3, "lambai": 0.5, "samay": 0.9}]),
            "sawaal": [{"badlo": {"zameen.pakad": 0.0}, "zameen": {"naam": "Chikna", "tasveer": "chikna"}, "naam": "Chikna", "kya": "Ab farsh tel se bheega hai", "poochho": "Woh kahan pahunchegi?", "puch": {"kya": "aage"},
                        "vikalp": {"zyada": "Aur door", "wahi": "Wahin tak", "nahi": "Kahin nahi"}, "wajah": "Farsh use aage nahi dhakel paata.", "galat": {"zyada": "Phisalna aage jaana nahi.", "wahi": "Pair wahi, zameen alag."}}]}


def rukna():
    return {**chalna(), "model": model(kaam=[{"kya": "rukna", "chaal": 1.4}]),
            "sawaal": [{"badlo": {"kaam.0.aage": 0.03}, "naam": "Neeche", "kya": "Ab pair theek neeche rakha", "poochho": "Kya hoga?", "puch": {"kya": "gira"}, "vikalp": {"wahi": "Ruk jaayegi", "gira": "Gir jaayegi"},
                        "wajah": "Sharir aage chalta rehta hai.", "galat": {"wahi": "Chaal pair ke saath khatam nahi hoti."}}]}


@lru_cache(maxsize=None)
def ready(which):
    return sk.banao({"chalna": chalna, "rukna": rukna}[which]())


def sheet(W=1536, H=864):
    """A sheet like the one that is ordered: seven parts of our own drawing, each in its box; the shoe is white on white, told by its shade."""
    im = Image.new("RGB", (W, H), (254, 254, 254))
    d, bw, bh = ImageDraw.Draw(im), W / 4, H / 2
    for i in range(1, 4):
        d.line([(bw * i, 0), (bw * i, H)], fill=(205, 205, 205), width=2)
    d.line([(0, bh), (W, bh)], fill=(205, 205, 205), width=2)
    cap = lambda c, r, w, h, col: d.rounded_rectangle([bw * (c + 0.5) - w / 2, bh * (r + 0.5) - h / 2, bw * (c + 0.5) + w / 2, bh * (r + 0.5) + h / 2], radius=w / 2, fill=col)
    for c, r, w, h, col in ((0, 0, 170, 345, (150, 90, 60)), (1, 0, 150, 345, (222, 170, 40)), (2, 0, 86, 300, (222, 170, 40)), (3, 0, 64, 345, (196, 136, 96)), (0, 1, 112, 345, (40, 60, 110)), (1, 1, 84, 345, (40, 60, 110))):
        cap(c, r, w, h, col)
    x, y = bw * 2.5, bh * 1.5
    d.polygon([(x - 130, y + 60), (x - 125, y - 60), (x - 40, y - 70), (x + 20, y - 10), (x + 130, y + 20), (x + 140, y + 60)], fill=(232, 229, 226))
    return im


class ThePuppet(unittest.TestCase):
    def test_each_part_is_cut_whole_with_its_joints(self):
        parts = sd.kaato(sheet())
        self.assertEqual(set(parts), {x for row in sd.DIBBE for x in row if x})
        for name, p in parts.items():
            im = np.asarray(Image.open(io.BytesIO(p["png"])))
            self.assertEqual((p["w"], p["h"]), (im.shape[1], im.shape[0]))
            self.assertGreater((im[..., 3] > 200).mean(), 0.6, name)
            self.assertEqual(im[0, 0, 3], 0, name)
            if name != "pair":
                self.assertGreater(im[int(p["a"][1]), int(p["a"][0]), 3], 200, name)          # a joint is on the part, not beside it
        self.assertAlmostEqual(parts["pair"]["w"] / parts["pair"]["h"], 270 / 130, delta=0.1)

    def test_an_empty_box_is_said(self):
        bad = sheet()
        ImageDraw.Draw(bad).rectangle([390, 10, 760, 420], fill=(254, 254, 254))
        with self.assertRaisesRegex(sd.DrishyaError, "dhad"):
            sd.kaato(bad)

    def test_the_ground_begins_at_the_roads_own_edge_not_the_fields(self):
        im = Image.new("RGB", (1600, 900), (190, 205, 235))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 560, 1600, 660], fill=(110, 170, 60))
        d.rectangle([0, 660, 1600, 900], fill=(120, 120, 122))
        got = sd.zameen(im)
        self.assertAlmostEqual(got["lakeer"], 660 / 900, delta=0.015)
        self.assertTrue(got["src"].startswith("data:image/jpeg;base64,"))
        with self.assertRaisesRegex(sd.DrishyaError, "ground"):
            sd.zameen(Image.new("RGB", (1600, 900), (190, 205, 235)))

    def test_the_order_names_every_box_and_asks_for_no_writing(self):
        for kaun in sd.PUTLE:
            said = sd.hukm(kaun)
            self.assertEqual(said.count("ROW, box"), 8)
            self.assertIn("DO NOT paint", said)
        with self.assertRaises(sd.DrishyaError):
            sd.hukm("sher")


class TheFrames(unittest.TestCase):
    def test_the_arrow_and_the_words_turn_when_the_push_turns(self):
        d = ready("chalna")["runs"][""][0]["d"]
        ahead = [f[38] + f[41] for f in d["fr"]]
        self.assertGreater(max(ahead), 20)
        self.assertLess(min(ahead), -20)
        said = [w for _, w in d["kaho"]]
        self.assertIn(sd.kaho("aage", "ladki"), said)
        self.assertTrue(any(w.startswith(sd.ULTA + "pair zameen ko aage") for w in said), said)
        self.assertIn("khadi hai", said[-1])                          # she, and at rest
        for (t, word), (nxt, _) in zip(d["kaho"], d["kaho"][1:] + [[d["T"], ""]]):
            here = ahead[round(t * d["fps"]):round(nxt * d["fps"])]
            middle = sum(here) / len(here)
            self.assertGreaterEqual(nxt - t, sd.PADHO - 0.02)
            if "dhakelta" in word:
                self.assertEqual(middle > 0, "zameen ko peeche" in word, (t, word, middle))
        first = ready("rukna")["runs"][""][0]["d"]["kaho"][0]
        self.assertEqual(first, [0.0, sd.kaho("peeche")])             # nothing has turned round yet

    def test_one_who_lies_on_his_hands_is_not_drawn_with_the_push_of_his_feet_alone(self):
        d = ready("rukna")["runs"]["q1"][1]["d"]
        self.assertEqual(d["fr"][-1][38:40] + d["fr"][-1][41:43], [0.0] * 4)
        self.assertEqual(d["kaho"][-1][1], "Woh gir gayi.")

    def test_on_oil_no_push_is_drawn_and_it_is_said(self):
        d = ready("chalna")["runs"]["q1"][1]["d"]
        self.assertLess(max(abs(v) for f in d["fr"] for v in (f[38], f[41])), 1e-6)
        self.assertIn(sd.kaho("kuchh_nahi"), [w for _, w in d["kaho"]])
        self.assertNotIn(sd.kaho("aage"), [w for _, w in d["kaho"]])

    def test_a_jump_is_told_up_and_down(self):
        for pakad in (0.7, 0.0):
            d = sd.tasveer(sharir.chalao(model(zameen={"pakad": pakad}, kaam=[{"kya": "kood", "neeche": 0.42, "samay": 0.26}])))
            self.assertTrue(d["seedha"])
            said = [w for _, w in d["kaho"]]
            self.assertEqual([w for w in said if w in (sd.kaho("neeche"), sd.kaho("upar"), sd.kaho("hawa"))][:3], [sd.kaho("neeche"), sd.kaho("upar"), sd.kaho("hawa")], said)
            self.assertFalse(set(said) & {sd.kaho("aage"), sd.kaho("peeche"), sd.kaho("kuchh_nahi")})


class TheGame(unittest.TestCase):
    def test_the_right_answer_is_read_from_the_two_runs(self):
        self.assertEqual([k.get("sahi") for k in ready("chalna")["kadam"]], [None, "nahi"])
        self.assertEqual([k.get("sahi") for k in ready("rukna")["kadam"]], [None, "gira"])
        for g in (ready("chalna"), ready("rukna")):
            old, new = g["runs"]["q1"]
            self.assertEqual(len(g["runs"][""]), 1)
            self.assertIs(old, g["runs"][""][0])
            self.assertAlmostEqual(old["d"]["fr"][0][36], new["d"]["fr"][0][36], delta=0.001)          # both begin at one place

    def test_what_is_not_fit_for_a_child_is_refused_with_the_reason(self):
        q = lambda f: f["sawaal"][0]
        for spoil, word in ((lambda f: q(f)["galat"].pop("wahi"), "no reason"), (lambda f: q(f)["vikalp"].pop("nahi"), "not among the choices"), (lambda f: q(f).pop("wajah"), "missing"), (lambda f: q(f).update(kya="Ab farsh par woh kahin jaati nahi"), "say the answer"),
                            (lambda f: q(f).pop("zameen"), "its name"), (lambda f: q(f).update(badlo={"kaam.4.lambai": 1}), "no such place"), (lambda f: q(f).update(badlo={"zameen.pakad": -2}), "changed world"), (lambda f: f.update(kaun="sher"), "kaun"),
                            (lambda f: f.update(sawaal=[]), "at least one"), (lambda f: f["model"]["kaam"][0].pop("kadam"), "model"), (lambda f: q(f).update(puch={"kya": "cheez"}), "puch"),
                            (lambda f: (q(f).update(badlo={"kaam.0.lambai": 0.46}, vikalp={"kam": "Kam", "wahi": "Utna"}, galat={"wahi": "Kadam chhota."})), "apart")):
            bad = deepcopy(chalna())
            spoil(bad)
            found = sk.problems(bad)
            self.assertTrue(any(word in x for x in found), (word, found))
        with self.assertRaises(sk.KhelError):
            sk.banao({**chalna(), "sawaal": []})

    def test_a_first_world_in_which_he_falls_is_no_first_world(self):
        bad = rukna()
        bad["model"]["kaam"][0]["aage"] = 0.03
        self.assertTrue(any("falls" in x for x in sk.problems(bad)))

    def test_a_rise_the_eye_cannot_see_is_refused(self):
        f = {**chalna(), "model": model(kaam=[{"kya": "kood", "neeche": 0.28, "samay": 0.28}])}
        f["sawaal"][0].update(puch={"kya": "uthaan"})
        self.assertTrue(any("cm" in x for x in sk.problems(f)), sk.problems(f))

    def test_the_page_is_whole_and_plays(self):
        putla, zameen = {"ladki": sd.kaato(sheet())}, {"chikna": {"src": "data:image/png;base64,iVBORw0KGgo=", "lakeer": 0.75}}
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "k.html"
            got = sk.page([ready("chalna"), ready("rukna")], putla, zameen, out, "Test")
            self.assertEqual(got["kadam"], ["dekho", "badlo", "dekho", "badlo"])
            html = out.read_text(encoding="utf-8")
            self.assertNotIn("/*__", html)
            self.assertIn("window.MANCH.sharir", html)
            with self.assertRaisesRegex(sk.KhelError, "puppet"):
                sk.page([ready("chalna")], {}, zameen, out)
            with self.assertRaisesRegex(sk.KhelError, "picture"):
                sk.page([ready("chalna")], putla, {}, out)

    @unittest.skipUnless(shutil.which("node"), "node is not here")
    def test_the_stage_draws_every_frame_with_numbers_only(self):
        g = ready("chalna")
        code = """
const made = [], node = t => { const n = {t, a: {}, kids: [], style: {}, setAttribute(k, v) { n.a[k] = String(v); }, appendChild(c) { n.kids.push(c); return c; }, set textContent(v) { n.text = v; n.kids = []; }, get textContent() { return n.text; }}; made.push(n); return n; };
global.window = {}; global.document = {createElementNS: (_, t) => node(t)};
""" + (sk.KHEL / "sharir_manch.js").read_text(encoding="utf-8") + """
const {g, PACK} = JSON.parse(require('fs').readFileSync(0, 'utf8')), layer = node('g'), draw = window.MANCH.sharir(layer, g.runs.q1, g, PACK), bad = [];
const dots = made.filter(n => n.t === 'circle'), at = [];
for (let i = 0; i <= 60; i++) { draw(i ? g.U * i / 60 : -0.01, true); for (const n of made) for (const k in n.a) if (/NaN|undefined|Infinity/.test(n.a[k])) bad.push([n.t, k, n.a[k].slice(0, 80)]); at.push(dots.map(d => +d.a.cx)); }
console.log(JSON.stringify({bad: bad.slice(0, 5), first: at[0], last: at[60], images: made.filter(n => n.t === 'image').length}));"""
        pack = {"putla": {"ladki": {k: {**{x: v for x, v in p.items() if x != "png"}, "png": "x"} for k, p in sd.kaato(sheet()).items()}}, "zameen": {"chikna": {"src": "x", "lakeer": 0.75}}}
        ran = subprocess.run(["node", "-e", code], input=json.dumps({"g": g, "PACK": pack}), capture_output=True, text=True, timeout=120)
        self.assertEqual(ran.returncode, 0, ran.stderr[-800:])
        got = json.loads(ran.stdout)
        self.assertEqual(got["bad"], [])
        self.assertEqual(got["images"], 25)                           # twelve parts each, and the one ground that is a picture
        self.assertGreater(got["last"][0] - got["first"][0], 0.1 * 100)
        self.assertLess(abs(got["last"][1] - got["first"][1]), 0.5)


if __name__ == "__main__":
    unittest.main()
