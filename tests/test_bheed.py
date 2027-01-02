"""Water or air in a thing is a crowd that fills it (bie/brain/hote_hue.py "bheed", the film's "kan"; NIYAM TG-265, 2 January 2027). A balloon, a football and its pump, a workshop: our own, and no lesson of BIE's."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")]

import film_build  # noqa: E402
import test_beech as kit  # noqa: E402
import test_hote_hue as base  # noqa: E402
from bie.brain import beech, hote_hue, tasveer_karo  # noqa: E402

GOL = [[72.0, 45], [66.0, 62.0], [50, 70.0], [34.0, 62.0], [28.0, 45], [34.0, 28.0], [50, 20.0], [66.0, 28.0]]


class InTheForm(unittest.TestCase):
    def test_water_in_a_place_is_a_crowd_and_what_is_counted_stays_counted(self):
        say = lambda text, e: base.form("Karkhana", [(text, "bharna-khaali", [e])], "anu")[0]
        row = {"ginti": "Paani", "par": "ghol", "pehle": 5, "kitne": 2, "shabd": "ghata"}
        (got,) = say("Paani ghata", row)
        self.assertEqual({k: got[k] for k in ("bheed", "what", "par", "pehle", "kitne", "shabd")}, {"bheed": "Paani", "what": "H2O", "par": "ghol", "pehle": 1.0, "kitne": .3, "shabd": "ghata"})      # two of five are seen to be few
        self.assertEqual(say("Yahan paani ke do molecules hain", row), [row])
        sugar = dict(row, ginti="Sugar")
        self.assertEqual(say("Sugar ghati", sugar), [sugar])
        nowhere = dict(row, par="bahar")                                     # a place of which nobody knows the outline
        self.assertEqual(say("Paani ghata", nowhere), [nowhere])

    def test_water_that_was_there_all_the_time_does_not_fly_in(self):
        row = {"ginti": "Paani", "par": "ghol", "pehle": 0, "kitne": 5, "shabd": "paani"}
        say = lambda text: base.form("Karkhana", [(text, "jamna", [row])], "anu")[0][0]
        self.assertEqual((say("Reactions paani mein chalti hain").get("yahin"), say("Paani andar aata hai").get("yahin")), (1, None))

    def test_it_goes_where_the_form_says_and_runs_over_nothing_that_stands(self):
        world = {"at": {"ghol": [50, 40], "Enzymes": [44, 40], "paani": [50, 40], "bahar": [90, 60]}, "areas": {"ghol": base.area(50, 40, 22), "Enzymes": dict(base.area(44, 40, 4), share=1.0), "paani": dict(base.area(50, 40, 5), share=1.0)}}
        (got,) = hote_hue._bheed([{"ginti": "Paani", "par": "ghol", "pehle": 4, "kitne": 1, "jaaye": "bahar"}], {hote_hue._norm(v["naam"]): v for v in base.KOSH}, world, "Paani ghata")
        self.assertEqual(got["kidhar"], [90, 60])
        self.assertEqual(got["bina"], [world["areas"]["Enzymes"]["poly"]])      # the water itself does not stand in the water's way

    def test_air_needs_no_card_of_its_own(self):
        (got,) = base.form("Mez", [("Gubbara hawa se bhara", "bharna-khaali", [base.FULL])])
        self.assertEqual([next(iter(e)) for e in got], ["haalat", "haalat", "bheed"])
        self.assertEqual((got[2]["what"], got[2]["par"], got[2]["kitne"]), ("hawa", "Gubbara", 1.0))

    def test_the_thing_that_changes_is_found_where_the_form_does_not_name_it(self):
        (got,) = base.form("Mez", [("Paani ghata, gubbara dheela", "bharna-khaali", [{k: v for k, v in base.FULL.items() if k != "kiska"}, {k: v for k, v in base.FLAT.items() if k != "kiska"}])], "anu")
        self.assertEqual(hote_hue._badli(base.MAPS["worlds"]["Mez"], "mez-1", "mez-2"), "Gubbara")
        self.assertIn(("Gubbara", 1.0), [(e.get("par"), e.get("pehle")) for e in got if e.get("bheed")])

    def test_it_is_written_into_the_film_and_stays_through_the_next_line(self):
        rows = [{"ginti": "Paani", "par": "ghol", "pehle": 5, "kitne": 2, "shabd": "ghata"}]
        (got, more) = base.form("Karkhana", [("Paani ghata", "bharna-khaali", rows), ("Ab Sugar dekho", "dikhna", [{"chamke": "Enzymes"}])], "anu")
        (s, t), report = base.likha("Karkhana", [("Paani ghata", "bharna-khaali", got), ("Ab Sugar dekho", "dikhna", more)], "anu")
        (h,) = s["hote"]
        self.assertEqual((h["kya"], h["what"], h["par"], h["pehle"], h["kitne"], h["on"]), ("kan", "H2O", "ghol", 1.0, .3, "ghata"))
        self.assertTrue(34 <= h["n"] <= 130)
        shots = [{"sentences": [s, t]}]
        tasveer_karo.chalta_rahe(shots)
        self.assertEqual([(x["kya"], x["pehle"], x["kitne"]) for x in t["hote"]], [("kan", .3, .3)])


class InThePicture(unittest.TestCase):
    def ring(self):
        import cv2
        image = kit.ground()
        cv2.ellipse(image, (400, 280), (190, 190), 0, 0, 360, (30, 30, 30), -1, cv2.LINE_AA)
        cv2.ellipse(image, (400, 280), (150, 150), 0, 0, 360, (200, 200, 205), -1, cv2.LINE_AA)
        return image

    def test_a_ring_is_hollow_in_its_coat_and_a_ball_all_through(self):
        if kit.cv2 is None:
            return self.assertEqual(beech.andar_kya("a.png", "b.png"), {})
        circle = lambda r: [[(400 + r * kit.np.cos(u)) / 9.6, (280 + r * kit.np.sin(u)) / 5.4] for u in kit.np.linspace(0, 6.28, 40, endpoint=False)]
        self.assertAlmostEqual(beech.khaal(self.ring(), circle(190)), 40 / 9.6, delta=.5)
        whole = kit.ground()
        kit.cv2.ellipse(whole, (400, 280), (190, 190), 0, 0, 360, (30, 30, 30), -1)
        self.assertEqual(beech.khaal(whole, circle(190)), 0.0)

    def test_the_way_in_goes_through_the_hose_and_not_over_the_ground(self):
        if kit.cv2 is None:
            return self.assertEqual(beech.andar_kya("a.png", "b.png"), {})
        image, goal = kit.ground(), kit.np.zeros((beech.H, beech.W), kit.np.uint8)
        kit.cv2.circle(goal, (250, 300), 100, 1, -1)
        kit.cv2.polylines(image, [kit.np.array([[330, 340], [450, 420], [600, 420], [760, 330]])], False, (30, 30, 30), 9, kit.cv2.LINE_AA)
        way = beech.nali(image, (760, 330), goal)
        self.assertGreater(max(p[1] for p in way), 74)                       # down where the hose hangs
        self.assertLess(abs(way[-1][0] - 34), 3)
        self.assertEqual(beech.nali(kit.ground(), (760, 330), goal), [])

    def test_an_outline_meant_for_the_whole_body_takes_its_edge(self):
        if kit.cv2 is None:
            return self.assertEqual(beech.andar_kya("a.png", "b.png"), {})
        a, b = kit.ball(kit.ground(), 150, 90), kit.ball(kit.ground(), 150, 150)
        j = beech._naapo(a, b, [])
        rough = [[x / 9.6, y / 5.4] for x, y in ((530, 300), (480, 375), (380, 400), (280, 375), (230, 300), (280, 225), (380, 205), (480, 225))]
        end = beech.raah(j, rough, 1.0)
        self.assertAlmostEqual(max(y for _, y in end) * 5.4, 450, delta=6)
        self.assertAlmostEqual(min(y for _, y in end) * 5.4, 150, delta=6)


class InTheBuild(unittest.TestCase):
    def test_how_full_it_is_goes_with_the_picture(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            shape = lambda r: [[50 + r, 45], [50, 45 + r], [50 - r, 45], [50, 45 - r]]
            (folder / "g-2__g-1~b.json").write_text(json.dumps({"Gubbara": [shape(r) for r in range(10, 22)]}), encoding="utf-8")
            (folder / "g-2__g-1~k.json").write_text(json.dumps({"baar": 3, "moti": {"Gubbara": 4.0}, "aaye": [[80, 50], [60, 60]]}), encoding="utf-8")
            h = {"kya": "kan", "par": "Gubbara", "poly": GOL, "pehle": .2, "kitne": 1.0}
            clip = {"fps": 10, "order": [0, 0, 0, *range(1, 12)]}
            self.assertTrue(film_build.bharta(h, ["x/g-2.png", "x/g-1.png"], {}, clip, folder))
            self.assertEqual((h["poly"], h["kabhi"][-1][1], h["moti"], h["aaye"]), (shape(10), shape(21), 4.0, [[80, 50], [60, 60]]))
            share = [x for _, x in h["star"]]
            self.assertEqual((share[0], share[-1], share), (0.0, 1.0, sorted(share)))
            self.assertFalse(film_build.bharta({"kya": "kan", "par": "Chhaata", "poly": GOL}, ["x/g-2.png", "x/g-1.png"], {}, clip, folder))


class OnThePage(unittest.TestCase):
    def test_as_many_as_there_is_of_it_and_the_named_one_stands_clear(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("function hKan(", page)
        if not shutil.which("node"):
            return
        cut = page[page.index("const hR="):page.index("function hoteGo(")] + page[page.index("const hRakho="):page.index("function hBhaap(")] + page[page.index("// one molecule of water, and one of air"):page.index("function hKirnein(")]
        js = "const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);\n" + cut + """
let drawn=[];const c=new Proxy({},{get:(o,k)=>k==='arc'?(x,y,r)=>drawn.push([x,y,r]):()=>{},set:()=>true});
const go=d=>{const h={d};kanGo(h,()=>({setAttribute(){}}));return t=>{drawn=[];hKan(c,h,t,x=>x,y=>y,100);return drawn;};};
const poly=JSON.parse(process.argv[2]);const air=go({what:'hawa',poly,pehle:.2,kitne:1,n:100,at:1.5});
const shut=go({what:'hawa',poly,pehle:1,kitne:1,n:100,bina:[[50,45,9]]});
const sack=go({what:'hawa',poly,pehle:.3,kitne:1,n:100,at:.5,moti:3});
const h={d:{what:'H2O',poly,pehle:1,kitne:1,n:60,bina:[[50,45,9]]}};kanGo(h,()=>({setAttribute(){}}));
const C=[50,45],q=kanPar(poly,C,h.ekat[0],h.ekat[1]);
console.log(JSON.stringify({before:air(.2).length,after:air(12).length,near:Math.min(...shut(3).map(p=>Math.hypot(p[0]-50,(p[1]-45)*.5625))),coat:Math.min(...sack(12).map(p=>Math.hypot(p[0]-50,(p[1]-45)*.5625))),again:JSON.stringify(air(1.3))===JSON.stringify(air(1.3)),ek:Math.hypot(q[0]-50,(q[1]-45)*.5625)}));"""
        got = json.loads(subprocess.run(["node", "-e", js, "x", json.dumps(GOL)], capture_output=True, text=True, check=True).stdout)
        self.assertEqual((got["before"], got["after"], got["again"]), (20, 100, True))      # its share of them is there; and a second of the film looks the same each time it is asked for
        self.assertGreater(got["near"], 7)                                   # nothing runs over what stands there
        self.assertGreater(got["coat"], 9)                                   # in a hollow coat it stays in the coat
        self.assertGreater(got["ek"], 9)


if __name__ == "__main__":
    unittest.main()
