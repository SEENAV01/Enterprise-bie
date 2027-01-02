"""The ground before which vapour is seen, and what does the work seen from near (bie/brain/paas_se.py, hote_hue.nazdeek; NIYAM TG-266, 2 January 2027). A lake under a pale sky and a lump of clay: our own."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import film_frame, hote_hue, paas_se  # noqa: E402

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = np = None


def lake(sky=(244, 236, 226)):
    """BGR: a pale sky down to two fifths, then a green shore with a bright boat of the sky's own colour on it."""
    out = np.zeros((540, 960, 3), np.float32)
    out[:216] = np.float32(sky) - np.linspace(0, 8, 216)[:, None, None]
    out[216:] = (60, 140, 90)
    out += cv2.GaussianBlur(np.random.default_rng(3).normal(0, 5, out.shape).astype(np.float32), (0, 0), 1.5)
    cv2.circle(out, (300, 420), 40, tuple(float(v) for v in sky), -1)
    return np.clip(out, 0, 255).astype(np.uint8)


def clay():
    out = np.full((540, 960, 3), (110, 160, 130), np.float32)
    for x, y, r in ((480, 320, 46), (450, 300, 26), (512, 300, 26), (470, 352, 24), (505, 345, 22), (480, 285, 22)):
        cv2.circle(out, (x, y), r, (50, 130, 220), -1, cv2.LINE_AA)
    return np.clip(out, 0, 255).astype(np.uint8)


class TheDarkAir(unittest.TestCase):
    def test_only_the_open_air_goes_dark(self):
        if cv2 is None:
            return self.assertEqual(paas_se.karo(Path("."), {"shots": []}, {}), [])
        before = lake()
        after = paas_se.gehri(before, [50, 15])
        self.assertLess(float(after[60, 400].mean()), 130)
        self.assertLess(float(np.abs(after[300:].astype(int) - before[300:]).max()), 3)      # the shore, and the boat of the sky's colour, stay
        self.assertIsNone(paas_se.gehri(lake((90, 60, 40)), [50, 15]))       # a dark one is dark already
        self.assertIsNone(paas_se.gehri(before, [31, 78]))                   # a small pale thing is no air

    def test_every_state_of_the_world_in_which_vapour_rises_and_no_other(self):
        if cv2 is None:
            return self.assertFalse(paas_se.andhera("x.png", [50, 20]))
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("jheel-1", "jheel-2", "jheel-1b2", "ghar"):
                cv2.imwrite(f"{tmp}/{name}.png", lake())
            maps = {"worlds": {"Jheel": {"picture": "jheel-1", "haalat_at": {"jheel-2": {}}, "haalat_raah": {"jheel-1|jheel-2": "jheel-1b2"}}, "Ghar": {"picture": "ghar"}}}
            film = {"shots": [{"place": "Jheel", "sentences": [{"hote": [{"kya": "bhaap", "tak": [50, 12]}]}]}, {"place": "Ghar", "sentences": [{}]}]}
            self.assertFalse(paas_se.andhera(f"{tmp}/jheel-1.png", [50, 12]))
            self.assertEqual(sorted(paas_se.karo(Path(tmp), film, maps)), ["jheel-1", "jheel-1b2", "jheel-2"])
            self.assertTrue(paas_se.andhera(f"{tmp}/jheel-1.png", [50, 12]))
            self.assertEqual(paas_se.karo(Path(tmp), film, maps), [])        # once

    def test_without_opencv_all_stays(self):
        with mock.patch.dict(sys.modules, {"cv2": None}):
            self.assertEqual((paas_se.karo(Path("."), {}, {}), paas_se.andhera("x", [1, 1]), paas_se.tukda("x", [1, 1])), ([], False, None))


class TheNearView(unittest.TestCase):
    LINE = {"hote": [{"kya": "kan", "what": "H2O", "par": "ghol", "poly": [[20, 20], [80, 20], [80, 80], [20, 80]], "pehle": 1.0, "kitne": .3, "on": "Paani", "n": 90},
                     {"kya": "kaam", "jagah": [[30, 40, 5], [50, 60, 5]], "paas": 1, "pehle": 1.0, "kitne": .2, "dikhe": 1.1}]}

    def test_it_is_cut_from_its_picture_with_its_pocket_open(self):
        if cv2 is None:
            return self.assertIsNone(paas_se.tukda("x", [1, 1]))
        with tempfile.TemporaryDirectory() as tmp:
            cv2.imwrite(f"{tmp}/a.png", clay())
            got = paas_se.tukda(f"{tmp}/a.png", [50, 59])
            x, y, w, h = got["box"]
            self.assertLess(abs(x + w / 2 - 50), 1.5)
            self.assertTrue(9 < w < 14 and 18 < h < 27)
            big, (jx, jy, *_ ) = got["chitra"], got["jeb"]
            at = lambda px, py: int(big[int((py - y) / h * big.shape[0]), int((px - x) / w * big.shape[1]), 3])
            self.assertEqual((at(jx, jy) < 30, at(50, 62) > 240, int(big[1, 1, 3]) < 30), (True, True, True))
            self.assertIsNone(paas_se.tukda(f"{tmp}/a.png", [10, 10]))       # nothing stands there

    def test_the_line_goes_near_to_one_and_what_it_works_in_is_all_round(self):
        s = json.loads(json.dumps(self.LINE))
        hote_hue.nazdeek(s, {"chitra": "data:a", "peeche": "data:b", "box": [44, 50, 12, 20], "jeb": [50, 52, 2, 3]})
        kan, kaam = s["hote"]
        self.assertEqual((kaam["box"][2], kaam["chhota"], "dikhe" in kaam), (hote_hue.PAAS, [44, 50, 12, 20], False))
        self.assertAlmostEqual(kaam["box"][0] + kaam["box"][2] / 2, 50)
        self.assertLessEqual(kaam["box"][1] + kaam["box"][3], 96.01)
        self.assertTrue(kaam["box"][1] < kaam["jeb"][1] < kaam["box"][1] + kaam["box"][3] / 3)
        self.assertEqual((min(q[0] for q in kan["poly"]), kan["bina"][0][2]), (-4, 13))
        self.assertTrue(film_frame.line_things(s, []))

    def test_the_next_line_of_the_same_work_goes_to_another_and_shows_the_cause_again(self):
        was, now = json.loads(json.dumps(self.LINE)), json.loads(json.dumps(self.LINE))
        now["hote"][0].update(pehle=.3, on="")
        hote_hue.phir_dekho(was, now)
        self.assertEqual((now["hote"][1]["paas"], now["hote"][0]["pehle"], now["hote"][0]["kitne"]), (0, 1.0, .3))
        alone = json.loads(json.dumps(self.LINE))
        hote_hue.phir_dekho({}, alone)
        self.assertEqual(alone, self.LINE)

    def test_on_the_page_the_work_slows_and_the_barrel_fills_as_the_handle_goes_back(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("function hPaas(", page)
        if not shutil.which("node"):
            return
        cut = page[page.index("const hR="):page.index("function hoteGo(")] + page[page.index("const hRakho="):page.index("function hBhaap(")] + page[page.index("// one molecule of water, and one of air"):page.index("function hKirnein(")] + page[page.index("const KAAT="):page.index("function hKaam(")]
        js = "const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);\n" + cut + """
const any=()=>new Proxy({},{get:(o,k)=>k==='createRadialGradient'?()=>({addColorStop(){}}):()=>{},set:()=>true});
const naya=()=>{const o={};o.setAttribute=(k,v)=>{o[k]=v;};return o;};
const d={at:2,pehle:1,kitne:.2,paas:0,box:[37,40,26,40],chhota:[44,50,12,20],jeb:[50,46,4,6]};const h={d,kaam:[Array.from({length:7},()=>({le:[naya(),naya()],de:[naya(),naya()]}))]};
const jagah=t=>{hPaas(any(),h,t,x=>x,y=>y,100);return h.kaam[0].flatMap(q=>[...q.le,...q.de]).map(o=>+o.opacity>0?o.transform.match(/-?[\\d.]+/g).map(Number):null);};
const chaal=t=>{const a=jagah(t),b=jagah(t+.04);const v=a.map((p,i)=>p&&b[i]?Math.hypot(p[0]-b[i][0],p[1]-b[i][1]):null).filter(x=>x!==null&&x<3).sort((x,y)=>x-y);return v[Math.floor(v.length/2)];};
const haath=[[1,0],[1.2,.5],[1.4,1],[1.6,.5],[1.8,0],[2,.5],[2.2,1]];let n=0,low=0;const c=new Proxy({},{get:(o,k)=>k==='arc'?(x,y)=>{if(x<22){n++;low+=y;}}:()=>{},set:()=>true});
const k={d:{what:'hawa',poly:JSON.parse(process.argv[1]),pehle:.2,kitne:1,n:100,star:[[0,0],[1,0],[1.4,.5],[1.8,.5],[2.2,1]],haath,aaye:[[20,20,1],[20,40,1],[20,60,1],[20,80,1],[40,80,.4],[46,70,.4]],naali:3}};kanGo(k,()=>naya());
const bhari=t=>{n=low=0;hKan(c,k,t,x=>x,y=>y,100);return [n,n?low/n:0];};
console.log(JSON.stringify({pehle:chaal(1),baad:chaal(6),sun:jagah(3).filter(Boolean).length,dhakke:k.dhakke.length,bharti:[bhari(.9),bhari(1.3),bhari(1.45),bhari(1.79),bhari(2.6)]}));"""
        got = json.loads(subprocess.run(["node", "-e", js, json.dumps([[72, 45], [66, 62], [50, 70], [40, 62], [40, 45], [40, 28], [50, 20], [66, 28]])], capture_output=True, text=True, check=True).stdout)
        self.assertGreater(got["pehle"], 2.5 * got["baad"])                  # the same work, at a fifth of its pace
        self.assertGreater(got["sun"], 14)
        start, pushed, empty, again, end = got["bharti"]
        self.assertEqual(got["dhakke"], 2)
        self.assertTrue(start[0] > 25 and pushed[1] > start[1] and empty[0] < start[0] / 2 and again[0] > 25 and end[0] == 0, got["bharti"])


if __name__ == "__main__":
    unittest.main()
