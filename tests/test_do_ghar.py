"""What leaves one place arrives in another (bie/brain/do_ghar.py, the film's "ghar"; NIYAM TG-267, 2 January 2027). A wax lamp, a wet wall, a block of salt: our own, and no lesson of BIE's."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")]

from bie.brain import do_ghar, film_frame, hote_hue  # noqa: E402

BOX = lambda x0, y0, x1, y1: {"poly": do_ghar.chauras(x0, y0, x1, y1), "box": [x0, y0, x1, y1], "share": (x1 - x0) * (y1 - y0) / 100}


def duniya(one: dict, two: dict, naap="roz") -> dict:
    return {"picture": "x-1", "naap": naap, "at": {}, "areas": one, "haalat_naam": {"x-1": "pehla", "x-2": "doosra"}, "haalat_at": {"x-2": {"at": {}, "areas": two}}}


def form(text, one, two, naap="roz", extra=()):
    rows = [{"haalat": "x-1", "shabd": text.split()[0]}, {"haalat": "x-2", "shabd": text.split()[-1]}, *extra]
    return do_ghar.form(rows, {}, duniya(one, two, naap), text)


class WhatALineTells(unittest.TestCase):
    def test_the_family_is_found_from_the_verb(self):
        for text, naam in (("Lohe ki chhad par zang lag jaata hai", "zang"), ("Ghee dheere dheere pighalta hai", "pighalna"), ("Namak paani mein ghul jaata hai", "ghulna"), ("Doodh ubalta hai", "ubalna"),
                           ("Lakdi jalti hai", "jalna"), ("Paani jamkar barf ban jaata hai", "jamna"), ("Kapda paani sokhta hai", "sokhna"), ("Hawa chattan ko kaat deti hai", "katna"),
                           ("Gilaas par boondein jam jaati hain", "sanghanan"), ("Ret neeche baith jaati hai", "jamaav"), ("Ghol se namak ke crystal bante hain", "crystal")):
            self.assertEqual(do_ghar.pehchaano(text).get("naam"), naam, text)

    def test_what_does_not_happen_is_not_shown_happening(self):
        for text in ("Tel paani mein nahi ghulta", "Yeh dhaatu kabhi zang nahi khaati", "Bachche school jaate hain", ""):
            self.assertEqual(do_ghar.pehchaano(text), {}, text)

    def test_a_word_that_is_said_of_something_else(self):
        for text in ("Chromosomes condense before they part", "Rust and smut are fungi that live on wheat", "Fish take in dissolved oxygen", "Its melting point is low", "Trees prevent soil erosion", "Rang rokne se loha zang se bachta hai"):
            self.assertEqual(do_ghar.pehchaano(text), {}, text)
        self.assertEqual(do_ghar.pehchaano("Steam condenses on the cold lid").get("naam"), "sanghanan")

    def test_what_breaks_or_falls(self):
        for text, yes in (("Kaanch gir kar toot jaata hai", True), ("Deewar dhas gayi", True), ("The branch snapped", True), ("Nadi chattan ko kaat deti hai", True), ("Patta nahi girta", False), ("Ghee pighalta hai", False)):
            self.assertEqual(do_ghar.toota(text), yes, text)


class TheTwoHomes(unittest.TestCase):
    def test_from_the_thing_to_what_has_grown(self):
        (_, _, got) = form("Ghee ke kan dheele padkar ghee pighalta hai", {"Ghee": BOX(40, 30, 60, 60)}, {"Ghee": BOX(46, 50, 54, 60), "Kadhai": BOX(20, 60, 80, 70)})
        self.assertEqual((got["ghar"], got["a"], got["b"]["haal"], got["b"]["naam"], got["gire"]), ("Ghee", {"haal": "thos", "naam": "Ghee"}, "drav", "Kadhai", 1))

    def test_it_comes_to_lie_about_its_foot_when_no_place_has_grown(self):
        (_, _, got) = form("Ghee ke kan dheele padkar ghee pighalta hai", {"Ghee": BOX(40, 30, 60, 60)}, {"Ghee": BOX(46, 50, 54, 60)})
        self.assertEqual(got["b"]["foot"], "Ghee")

    def test_what_burns_goes_through_its_flame_and_is_something_else_then(self):
        (_, _, got) = form("Mom ke molecules lau mein jalte hain", {"Diya": BOX(45, 40, 55, 80), "Lau": BOX(48, 28, 52, 40)}, {"Diya": BOX(45, 65, 55, 80), "Lau": BOX(48, 52, 52, 64)})
        self.assertEqual((got["hokar"], got["what2"], got["b"]["haal"]), ({"naam": "Lau"}, ["CO2", "H2O"], "gas"))

    def test_what_comes_into_a_thing_that_stays(self):
        same = {"Deewar": BOX(30, 30, 70, 90)}
        (_, _, got) = form("Deewar paani ke kan sokhti hai", same, same)
        self.assertEqual((got["b"]["naam"], got["what"]), (do_ghar.NAYA, "H2O"))
        self.assertLess(max(p[1] for p in got["a"]["poly"]), 30)            # the water stands over it

    def test_not_where_the_eye_sees_matter_and_the_line_names_no_grain(self):
        one, two = {"Ghee": BOX(40, 30, 60, 60)}, {"Ghee": BOX(46, 50, 54, 60)}
        self.assertEqual(len(form("Ghee pighalta hai", one, two)), 2)
        self.assertEqual(len(form("Ghee pighalta hai", one, two, naap="anu")), 3)

    def test_not_when_nothing_changes_or_it_is_told_already(self):
        one = {"Ghee": BOX(40, 30, 60, 60)}
        still = [{"haalat": "x-1", "shabd": "Ghee"}]
        self.assertEqual(do_ghar.form(still, {}, duniya(one, one), "Ghee ke kan pighalte hain"), still)
        told = form("Ghee ke kan pighalte hain", one, {"Ghee": BOX(46, 50, 54, 60)})
        self.assertEqual(do_ghar.form(told, {}, duniya(one, {}), "Ghee ke kan pighalte hain"), told)

    def test_the_count_of_the_same_water_is_not_shown_beside_it(self):
        got = form("Doodh ke kan ubalkar bhaap bante hain", {"Doodh": BOX(40, 30, 60, 60)}, {"Doodh": BOX(40, 50, 60, 60)}, extra=[{"ginti": "Paani", "par": "Doodh", "pehle": 5, "kitne": 2}, {"chamke": "Doodh"}])
        self.assertEqual([next(iter(e)) for e in got], ["haalat", "haalat", "chamke", "ghar"])

    def test_it_reaches_the_film_and_the_camera_keeps_it(self):
        (_, _, e) = form("Ghee ke kan dheele padkar ghee pighalta hai", {"Ghee": BOX(40, 30, 60, 60)}, {"Ghee": BOX(46, 50, 54, 60), "Kadhai": BOX(20, 60, 80, 70)})
        s = {}
        self.assertTrue(hote_hue.dikhao(None, s, {}, {}, "", e, "ghar", "karo1-2", "pighalta"))
        (h,) = s["hote"]
        self.assertEqual((h["kya"], h["parivaar"], h["on"]), ("ghar", "pighalna", "pighalta"))
        h["a"]["poly"], h["b"]["poly"] = do_ghar.chauras(40, 30, 60, 60), do_ghar.chauras(20, 60, 80, 70)
        h["sheesha"] = {"x": 80.0, "y": 33.0, "r": 16.5}
        boxes = film_frame.line_things(dict(s, roman=""), [])
        self.assertTrue(any(b[2] > 95 for b in boxes), boxes)             # the round glass beside them too


class NothingVanishes(unittest.TestCase):
    def test_as_many_grains_at_every_moment_and_what_leaves_arrives(self):
        page = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        self.assertIn("function gharGo(h)", page)
        if not shutil.which("node"):                                         # (the page's own code is run where there is a node to run it)
            return
        cut = lambda a, b: page[page.index(a):page.index(b)]
        js = "const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);\n" + cut("const hR=", "function hoteGo(") + cut("const hRakho=", "function hBhaap(") + cut("// one molecule of water, and one of air", "function hKirnein(") + cut("// Two homes (", "// The round glass (d.sheesha")
        d = {"T": 4, "at": 1, "n": 80, "a": {"haal": "thos", "kabhi": [[1, do_ghar.chauras(40, 20, 60, 60)], [4, do_ghar.chauras(48, 58, 52, 60)]]}, "b": {"haal": "drav", "poly": do_ghar.chauras(20, 60, 80, 80)}, "what": "H2O", "safar": 1}
        run = js + f";const h={{d:{json.dumps(d)}}};gharGo(h);const at=t=>h.pa.map((_,i)=>gharAt(h,i,t));console.log(JSON.stringify([h.pa.length,[0,2,3,9].map(t=>at(t).map(q=>q[2])),at(9).filter(q=>q[2]===2).every(q=>q[1]>55),[0,2,3,9].every(t=>at(t).every(q=>q.every(Number.isFinite)))]))"
        n, states, low, finite = json.loads(subprocess.run(["node", "-e", run], capture_output=True, text=True, check=True).stdout)
        self.assertGreater(n, 40)
        self.assertTrue(low and finite)
        self.assertEqual([len(s) for s in states], [n] * 4)
        self.assertEqual(states[0].count(0), n)                              # all at home
        self.assertTrue(0 < sum(q > 0 for q in states[1]) < n)               # some are on their way
        self.assertGreater(states[3].count(2), .9 * n)                       # and come to the other


class Toot(unittest.TestCase):
    def test_the_word_at_which_it_breaks(self):
        for text, word in (("Balti mein paani girta hai to bojh badhta hai. Jab bojh had se aage nikalta hai, lakdi beech se toot jaati hai.", "toot"),
                           ("Phir upar ka tukda apne wazan se toot kar girta hai.", "toot"), ("Pathar upar se girta hai.", "girta"), ("The rock falls and cracks.", "cracks"),
                           ("Raat mein taapmaan girta hai.", ""), ("Patte par roshni girti hai.", ""), ("Baarish girti hai.", ""), ("Lakdi nahi tooti.", ""), ("The temperature falls at night.", "")):
            self.assertEqual(do_ghar.toot_shabd(text), word, text)
            self.assertEqual(do_ghar.toota(text), bool(word), text)


if __name__ == "__main__":
    unittest.main()
