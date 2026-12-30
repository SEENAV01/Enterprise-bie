"""What Navin found wrong in the chain game on 30 December 2026 (rules TG-38 to TG-44), each held by a test: a machine that had two clocks, a wrong answer about "now"
that was answered with what happens later, a first stop that was never shown, a wall that "took" oxygen, a last question a remembered order could answer, a page that
asked another site for its letters. The slips are our own."""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from contextlib import contextmanager
from copy import deepcopy
from pathlib import Path

from bie.brain import dhaara_parchi as dp
from bie.brain import ghatna_khel as gk
from bie.brain.saancha import ghatna
from tests.test_dhaara_parchi import _box
from tests.test_ghatna_khel import ANAJ, DOODH

# water that a wheel's cups carry to a trough, through whose wall it seeps by itself to the roots: a goer that does not wait, what drives it, and a wall
RAHAT = {"schema": dp.SCHEMA, "point": "rahat", "naam": "Paani jad tak", "cheez": {"paani": {}, "phasal": {"ling": "f"}},
         "jagah": {"pahaad": {"naam": "Pahaad", "kahan": "g", "hai": {"paani": 9}}, "kuaan": {"naam": "Kuaan", "kahan": "a", "hai": {"paani": 2}, "seat": {"paani": 4}}, "haudi": {"naam": "Haudi", "ling": "f", "kahan": "b", "hai": {"paani": 1}, "seat": {"paani": 2}},
                   "mitti": {"naam": "Mitti", "ling": "f", "kahan": "c", "hai": {"paani": 1}, "seat": {"paani": 3}}, "bahar": {"hai": {"phasal": 0}}},
         "hisse": [{"naam": "Nala", "kahan": "h", "leta": {"paani@pahaad": 1}, "deta": {"paani@kuaan": 1}, "srot": "ours"},
                   {"naam": "Dol", "gaadi": {"kitni": 2, "bhaar": 1, "chal": 2, "laad": 0.5, "rukti": False}, "leta": {"paani@kuaan": 1}, "deta": {"paani@haudi": 1}, "srot": "ours"},
                   {"naam": "Chakka", "tirchha": "Chakke", "kahan": "d", "chalata": ["Dol"], "srot": "ours"},
                   {"naam": "Haudi ki deewar", "ling": "f", "kahan": "e", "paar": "dabaav", "leta": {"paani@haudi": 1}, "deta": {"paani@mitti": 1}, "srot": "ours"},
                   {"naam": "Jad", "ling": "f", "kahan": "f", "leta": {"paani@mitti": 1}, "deta": {"phasal@bahar": 1}, "srot": "ours"}],
         "sach": [{"kya": "phasal@bahar", "hota": "badhta", "srot": "ours"}]}
RAHAT["ruke"] = [{"band": "Chakka", "ruka": ["Dol", "Haudi ki deewar"], "srot": "ours"}]
_KHAANE = (("g", 7, 6), ("h", 16, 3), ("a", 26, 7), ("d", 37, 4), ("b", 49, 7), ("e", 60, 4), ("c", 71, 7), ("f", 88, 8))
RAHAT_NAKSHA = {"picture": "p", "at": {n: [x, 30] for n, x, _ in _KHAANE}, "areas": {n: _box(x - w, 10, x + w, 50) for n, x, w in _KHAANE}}

# salt that comes into one pot by two ways: ground from its grains, and lifted out of a sack by a wheel that the drops of the grinding turn
DO_RAASTE = {"schema": dp.SCHEMA, "point": "namak", "naam": "Namak matke tak", "cheez": {"namak": {}, "daana": {}, "boond": {"ling": "f", "bahut": "boonden"}},
             "jagah": {"tashtari": {"kahan": "tashtari", "naam": "Tashtari", "ling": "f", "hai": {"daana": 14}}, "chalni": {"kahan": "chalni", "naam": "Chalni", "ling": "f", "hai": {"boond": 0}, "seat": {"boond": 4}}, "matka": {"kahan": "matka", "naam": "Matka", "tirchha": "Matke", "hai": {"namak": 1}},
                       "bori": {"kahan": "bori", "naam": "Bori", "ling": "f", "hai": {"namak": 9}}, "naali": {"kahan": "naali", "naam": "Naali", "ling": "f", "hai": {"boond": 0}, "seat": {"boond": 3}}, "bahar": {"hai": {"boond": 0}}},
             "hisse": [{"naam": "Pathhar", "kahan": "Pathhar", "leta": {"daana@tashtari": 1}, "deta": {"namak@matka": 1, "boond@chalni": 1}, "srot": "ours"},
                       {"naam": "Pahiya", "kahan": "Pahiya", "leta": {"boond@chalni": 1, "namak@bori": 1}, "deta": {"namak@matka": 1, "boond@naali": 1}, "srot": "ours"},
                       {"naam": "Mori", "kahan": "Mori", "ling": "f", "leta": {"boond@naali": 1}, "deta": {"boond@bahar": 1}, "srot": "ours"}],
             "sach": [{"kya": "namak@matka", "hota": "badhta", "srot": "ours"}],
             "raaste": [{"hissa": "Pathhar", "kya": "namak@matka", "naam": "Pisne wala raasta", "bol": ["Pathhar ke neeche daana pisa.", "Namak seedha matke mein gira."]},
                        {"hissa": "Pahiya", "kya": "namak@matka", "naam": "Pahiye wala raasta", "bol": ["Pahiya bori se namak uthata hai.", "Woh namak matke mein gira."]}]}


def page(slips, maps=()) -> tuple:
    """The games of these slips and the page they make, as text."""
    games = [gk.banao(s, kitne=2) for s in slips]
    for g, m in zip(games, [*maps, *[None] * len(games)]):
        g["manch"] = gk.manch(g, dict(m, picture="p")) if m else gk.manch(g)
    with tempfile.TemporaryDirectory() as box:
        out = Path(box) / "khel.html"
        gk.page(games, {"p": "data:image/gif;base64,R0lGODlhAQABAAAAACwAAAAAAQABAAA="}, out, "namuna")
        return games, out.read_text(encoding="utf-8")


# a stage of the page played in node: every call on the canvas is written down
MANCH = """
const fs=require('fs'),vm=require('vm');const html=fs.readFileSync(process.argv[1],'utf8');const pack=JSON.parse(html.match(/window\\.PACK = (\\{.*?\\});<\\/script>/s)[1].replace(/<\\\\\\//g,'</'));
let sab=[];const grad={addColorStop(){}};const ctx=new Proxy({},{get:(o,k)=>k in o?o[k]:k==='measureText'?s=>({width:s.length*50}):/^create.*Gradient$/.test(String(k))?()=>grad:k==='isPointInPath'?()=>false:k==='getImageData'?()=>({data:[90,90,90,255]}):k==='createImageData'?(w,h)=>({data:new Uint8ClampedArray(4*w*h)}):k==='putImageData'?()=>{}:(...a)=>{sab.push(String(k)+' '+a.map(x=>typeof x==='number'?x.toFixed(3):typeof x==='string'?x:'#').join(' '))},set:(o,k,v)=>{o[k]=v;return true}});
class Image{constructor(){this.width=120;this.height=90}set src(v){setTimeout(()=>this.onload&&this.onload(),0)}}
const w={document:{createElement:()=>({getContext:()=>ctx,width:1,height:1})},Image,Path2D:class{moveTo(){}lineTo(){}closePath(){}addPath(){}rect(){}arc(){}},setTimeout,console,Math,performance:{now:()=>0}};w.window=w;w.devicePixelRatio=1;vm.createContext(w);
for(const n of %s)vm.runInContext(fs.readFileSync(n,'utf8'),w);const Kaal=w.Kaal;
"""


def node(text: str, body: str):
    """What a script prints that has the page's stages in hand (None when there is no node here)."""
    if not shutil.which("node"):
        return None
    with tempfile.TemporaryDirectory() as box:
        Path(box, "khel.html").write_text(text, encoding="utf-8")
        js = MANCH % json.dumps([str(gk.KHEL / f"{n}.js") for n in ("ghatna_kaal", "ghatna_jaan", "ghatna_jeeti", "ghatna_sukshm")]) + body
        Path(box, "chalao.js").write_text(js.replace("process.argv[1]", "process.argv[2]"), encoding="utf-8")
        got = subprocess.run(["node", str(Path(box, "chalao.js")), str(Path(box, "khel.html"))], capture_output=True, text=True)
    if got.returncode:
        raise AssertionError(got.stderr[-1200:])
    return json.loads(got.stdout)


class OneClock(unittest.TestCase):
    """"Machine, kanastar, belt aur crate ka ek hi samay": till a part is shut every world is one and the same; shut, the work stands where it was; opened, it goes on from there."""
    @classmethod
    def setUpClass(cls):
        cls.games, cls.text = page([DOODH])

    def ask(self, body):
        got = node(self.text, body)
        if got is None:
            self.skipTest("no node here")
        return got

    def test_the_machines_seconds_are_one_in_every_world_till_it_is_shut_and_stand_still_after(self):
        rows = self.ask("""const g=pack.khel[0],f=g.hisse.find(h=>h.mashine).id,out=[];const doosra=new Kaal(g.runs[Object.keys(g.runs).find(n=>g.runs[n].band&&g.runs[n].band!==f&&!n.includes(':'))],g);
for(const n of [f,'khula:'+f]){const K=new Kaal(g.runs[n],g),S=K.run.band_se,s=(k,t)=>{const q=k.kaam(f,t);return q?Kaal.chala(q.e,t):-1};const pehle=[];for(let t=S-20;t<S-.03;t+=.11)pehle.push([s(K,t),s(doosra,t)]);const baad=[];const e=(K.kaam(f,S+.5)||{}).e;const khula=e&&e.ruki?e.ruki[1]:K.T;for(let t=S+.02;t<Math.min(khula,K.T)-.02;t+=.9)baad.push(s(K,t));const phir=[];if(khula<K.T)for(let t=khula+.05;t<Math.min(K.T,e.t1-.02);t+=.2)phir.push([t-khula-.05,s(K,t)]);out.push({n,pehle,baad,phir})}console.log(JSON.stringify(out));""")
        for row in rows:
            self.assertGreater(sum(a > 0 for a, _ in row["pehle"]), 20)
            for a, b in row["pehle"]:
                self.assertAlmostEqual(a, b, places=6)
            self.assertGreater(len(row["baad"]), 5)
            self.assertGreater(row["baad"][0], 0)                                       # shut in the middle of its work, it holds the work
            self.assertLess(max(row["baad"]) - min(row["baad"]), 1e-6)
        opened = rows[1]["phir"]
        self.assertGreater(len(opened), 3)
        for gone, s in opened:                                                          # and it goes on from there, second for second
            self.assertAlmostEqual(s, rows[1]["baad"][-1] + gone, places=4)

    def test_nothing_that_is_drawn_tells_beforehand_which_part_will_be_shut(self):
        games, text = page([DOODH, ANAJ, RAHAT], [None, None, RAHAT_NAKSHA])
        for i, g in enumerate(games):
            self.nothing_is_told(text, i, g["naam"])

    def nothing_is_told(self, text, i, naam):
        rows = node(text, f"const g=pack.khel[{i}]," + """M=w.MANCH[g.duniya](g,pack);M.taiyaar.then(()=>{const bands=Object.keys(g.runs).filter(n=>g.runs[n].band&&!n.includes(':')),S=g.runs[bands[0]].band_se,out=[];
for(let t=S-14;t<S-.03;t+=.7){const pics=[...bands,...bands].map(n=>{sab=[];M.draw(ctx,new Kaal(g.runs[n],g),t,{now:3,k:40,x:M.bounds[2]/2,y:10,W:1480,H:924,D:1,marks:[],ank:{},bada:1});return sab.join('|')}).slice(bands.length);out.push([t,pics[0].length,pics.every(p=>p===pics[0])])}console.log(JSON.stringify(out))});""")
        if rows is None:
            self.skipTest("no node here")
        self.assertGreater(len(rows), 15)
        for t, size, same in rows:
            self.assertGreater(size, 2000)
            self.assertTrue(same, (naam, t))

    def test_both_hands_reach_the_can_as_long_as_it_pours(self):
        rows = self.ask("""const g=pack.khel[0],f=g.hisse.find(h=>h.mashine).id,M=w.MANCH[g.duniya](g,pack);const [a,b,c]=M.bharna,out=[];for(let s=a;s<=a+b+c;s+=.02)out.push([s,...M.pakad(f,s,'kanastar')]);console.log(JSON.stringify(out));""")
        self.assertGreater(len(rows), 60)
        self.assertLess(max(max(r[1:]) for r in rows), 0.006)                           # in his own heights: under one centimetre

    def test_every_moment_of_every_run_can_be_drawn(self):
        games, text = page([DOODH, ANAJ, RAHAT], [None, None, RAHAT_NAKSHA])
        got = node(text, """let n=0;Promise.all(pack.khel.map(g=>{const M=w.MANCH[g.duniya](g,pack);return M.taiyaar.then(()=>{for(const r in g.runs){const K=new Kaal(g.runs[r],g);for(let t=0;t<K.T;t+=2.3){M.draw(ctx,K,t,{now:t,k:30,x:50,y:12,W:1480,H:924,D:1,marks:g.runs[r].band?[[g.runs[r].band,'band'],['@'+Object.keys(g.jagah)[1],'bhara']]:[],ank:{},bada:1});n++}}})})).then(()=>console.log(n));""")
        if got is None:
            self.skipTest("no node here")
        self.assertGreater(got, 400)


class ItsOwnMoment(unittest.TestCase):
    """"Abhi" is answered at that very moment: the free seat, the question whether this one can still be put down, and it is seen to be."""
    @classmethod
    def setUpClass(cls):
        cls.games = [gk.banao(s, kitne=2) for s in (DOODH, ANAJ, RAHAT)]

    def test_what_is_told_of_now_happens_before_that_part_stops(self):
        seen = 0
        for game in self.games:
            model_runs = game["runs"]
            for k in [k for k in game["kadam"] if k.get("abhi")]:
                a, run = k["abhi"], model_runs[k["band"]]
                stop = min(r[1] for r in ([[None, k["ruka"][a["f"]]]] if k["ruka"].get(a["f"]) is not None else [[None, run["T"]]]))
                self.assertEqual(k["haal"][a["f"] + ":abhi"] if a["f"] + ":abhi" in k["haal"] else ["chalega"], ["chalega"])
                self.assertGreaterEqual(a["kahani"][0]["se"], run["band_se"])
                self.assertLess(a["kahani"][-1]["tak"], stop + 0.01)
                said = " ".join(b["bol"] for b in a["kahani"])
                self.assertIn("abhi", a["kahani"][0]["bol"])
                self.assertIn("?", a["kahani"][1]["bol"])
                self.assertIn("Haan!", said)
                turn = [e for e in run["kaam"] if e.get("f") == a["f"] and a["kahani"][1]["se"] - 5 <= e["t0"] <= a["kahani"][2]["se"] + 0.01]
                self.assertTrue(turn, (game["naam"], k["band"], a["f"]))             # and in the diary that part does do its turn then
                seen += 1
        self.assertGreaterEqual(seen, 3)

    def test_the_free_seats_are_counted_from_the_diary(self):
        game = self.games[0]
        for k in [k for k in game["kadam"] if k.get("abhi") and k["abhi"]["haal"] == "bhara"]:
            a, run = k["abhi"], ghatna.ruki_duniya(ghatna.se_parchi(DOODH), k["band"])
            free = a["seat"] - run.ginti(a["key"], k["abhi"]["kahani"][0]["se"])
            self.assertEqual(a["kitne"], free)
            self.assertIn(f"{free} jagah khaali", a["kahani"][0]["bol"])


class AWall(unittest.TestCase):
    """A gas goes across a wall by itself: the wall takes nothing, carries nothing and has no "room"."""
    @classmethod
    def setUpClass(cls):
        cls.game = gk.banao(RAHAT, kitne=2)
        cls.wall = next(h for h in cls.game["hisse"] if h["naam"] == "Haudi ki deewar")

    def words(self):
        def sab(x):
            return [s for v in (x.values() if isinstance(x, dict) else x) for s in sab(v)] if isinstance(x, (dict, list)) else [x] if isinstance(x, str) else []
        return [s for k in self.game["kadam"] for s in sab({a: v for a, v in k.items() if a not in ("jagah", "key")})]

    def test_it_is_never_said_to_take_or_to_give(self):
        self.assertEqual(dp.dekho(RAHAT), [])
        said = self.words()
        self.assertTrue(any("ke paar" in s for s in said))
        self.assertEqual([s for s in said if re.search(r"deewar ne|deewar ka kaam|deewar ko .*chahiye", s)], [])
        self.assertIn("paani ka dabaav kam hai", " ".join(b["bol"] for b in self.game["kadam"][0]["safar"]))      # by the measure the slip names

    def test_what_is_asked_of_it_is_whether_the_thing_goes_on_across(self):
        self.assertEqual(self.wall["kaam_ka"], "Haudi ki deewar ke paar paani jaana")
        self.assertEqual(self.wall["haal"]["bhara"], "Rukega: dono taraf paani barabar")
        self.assertEqual(self.wall["rukna"], "paani paar jaana ruka")
        self.assertNotIn("haal", next(h for h in self.game["hisse"] if h["naam"] == "Jad"))

    def test_a_wall_in_a_slip_is_one_thing_from_one_side_to_the_other(self):
        for change in ({"deta": {"phasal@bahar": 1}}, {"leta": {"paani@haudi": 2}}, {"paar": 3}):
            bad = deepcopy(RAHAT)
            bad["hisse"][3].update(change)
            self.assertTrue(any("paar: true, or the measure" in s for s in dp.dekho(bad)), change)


class TheFirstStop(unittest.TestCase):
    def test_a_goer_that_stands_at_once_is_in_the_order_and_can_be_asked_of(self):
        """The wheel is shut and its cups stand that very moment: "screen par number 2 se shuru hota hai" was the fault."""
        game = gk.banao(RAHAT, kitne=2)
        k = next(k for k in game["kadam"] if k["kism"] == "kaise" and k["band"] == "f3")
        self.assertAlmostEqual(k["ruka"]["f2"], game["runs"]["f3"]["band_se"], places=2)
        self.assertEqual(min(k["ruka"].values()), k["ruka"]["f2"])
        self.assertIn("f2", k["wajah"])


@contextmanager
def khula(case, slips, maps=()):
    """The page of these games, open in a browser; when it is closed no error was thrown and nothing was asked of any other site."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        case.skipTest("playwright is not installed here")
    _, text = page(slips, maps)
    with tempfile.TemporaryDirectory() as box, sync_playwright() as pw:
        out = Path(box) / "khel.html"
        out.write_text(text, encoding="utf-8")
        try:
            browser = pw.chromium.launch()
        except Exception as exc:                                                       # no browser on this machine
            case.skipTest(str(exc)[:80])
        tab, errors, asked = browser.new_page(viewport={"width": 1280, "height": 800}), [], []
        tab.on("pageerror", lambda e: errors.append(str(e)))
        tab.on("request", lambda r: asked.append(r.url) if r.url.startswith("http") else None)
        tab.goto(out.as_uri())
        tab.evaluate("window.TEZ=40")
        yield tab
        case.assertEqual(errors, [])
        case.assertEqual(asked, [])
        browser.close()


def khelo(case, slips, maps=(), jawab=None):
    """The asked steps of these games played on the page: (the band, the order of stops, the stops the page dwelt on, what the string of why said first and of which moment). ``jawab``: what the child says of whom ("khaali" of all when it is not said)."""
    rows = []
    with khula(case, slips, maps) as tab:
        for i, k in enumerate(tab.evaluate("KHEL.steps.map(s=>({kism:s.k.kism,abhi:s.k.abhi}))")):
            if k["kism"] != "kaise" or jawab and not k["abhi"]:
                continue
            tab.evaluate("window.TEZ=40")
            tab.evaluate("i=>KHEL.jao(i)", i)
            tab.wait_for_function("KHEL.state().phase==='socho'")
            while not tab.is_visible("#chalao"):
                who = tab.get_attribute("#kaise .hissa", "data-f")
                f = k["abhi"]["f"] if k["abhi"] else ""
                say = (jawab or {}).get("abhi" if who == f + ":abhi" else "baad" if who == f else "", "khaali")
                tab.click(f'#kaise .hissa button[data-s="{say}"]')
                tab.wait_for_timeout(30)
            before = tab.evaluate("KHEL.log.length")
            tab.click("#chalao")
            tab.wait_for_function("KHEL.state().phase==='khula'", timeout=60000)
            band, order, shown = tab.evaluate("n=>[KHEL.state().k.band,KHEL.kram().map(q=>q[0]),KHEL.log.slice(n).filter(l=>l.kism==='thehra').map(l=>l.f)]", before)
            tab.evaluate("window.TEZ=1")
            tab.click("#kyun")
            tab.wait_for_function("document.getElementById('bol').innerText.trim()")
            rows.append((band, order, shown, tab.inner_text("#bol").strip(), tab.evaluate("KHEL.log.filter(l=>l.kism==='kahani').pop()"), k["abhi"]))
    case.assertTrue(rows)
    return rows


class AsItIsPlayed(unittest.TestCase):
    def test_every_stop_is_shown_once_and_in_its_order_the_first_one_too(self):
        rows = khelo(self, [RAHAT, DOODH], [RAHAT_NAKSHA])
        self.assertIn("f2", [row[1][0] for row in rows])                              # the cups, at the very moment the wheel is shut
        for band, order, shown, *_ in rows:
            self.assertEqual(shown, order, band)

    def test_a_wrong_now_is_answered_with_now_and_a_wrong_later_with_later(self):
        for kab, jawab in (("abhi", {"abhi": "khaali", "baad": "bhara"}), ("baad", {"abhi": "chalega", "baad": "khaali"}), ("dono", {"abhi": "khaali", "baad": "chalega"})):
            band, _, _, said, told, a = next(row for row in khelo(self, [DOODH], (), jawab) if row[5]["haal"] == "bhara")
            self.assertEqual((told["f"], told["kab"]), (a["f"], kab), band)
            self.assertEqual("abhi" in said and "jagah khaali" in said, kab != "baad", said)

    def test_the_last_ask_is_played_to_its_end(self):
        """Who first, one cause or two, which place on the screen; the run; his own words; and only then the reason to hold them against."""
        with khula(self, [DOODH]) as tab:
            i = tab.evaluate("KHEL.steps.findIndex(s=>s.k.kism==='pehle')")
            tab.evaluate("i=>KHEL.jao(i)", i)
            tab.wait_for_function("KHEL.state().phase==='socho'")
            k = tab.evaluate("(({kaun,sahi,ek,kahan,jawab})=>({kaun,sahi,ek,kahan,jawab}))(KHEL.state().k)")
            tab.click(f"#kaise button[data-s='{k['sahi']}']")
            tab.click(f"#kaise button[data-s='{'ek' if k['ek'] else 'alag'}']")
            for f in k["kaun"]:
                tab.wait_for_function("KHEL.state().phase==='jagah'")
                tab.click(f"#haathwale [data-id='{k['kahan'][f]}'] button")
                tab.wait_for_timeout(80)
            tab.wait_for_selector("#chalao:not([hidden])")
            self.assertNotIn(k["jawab"], tab.inner_text("body"))
            tab.click("#chalao")
            tab.wait_for_function("KHEL.state().phase==='khula'", timeout=60000)
            self.assertIn("Sab sahi!", tab.inner_text("#upar"))
            tab.click("#aage")                                                          # now he says it aloud
            self.assertNotIn(k["jawab"], tab.inner_text("body"))
            tab.click("#aage")
            self.assertIn(k["jawab"], tab.inner_text("#bol").replace("\n", " "))
            self.assertTrue(tab.evaluate("KHEL.steps[KHEL.state().at].samjha"))


class TwoWays(unittest.TestCase):
    """"Paani tootne wala raasta aur PQ–b6f wala raasta alag dikhao, phir poocho kaunsa ruka": the slip's own two ways."""
    def test_the_tour_goes_with_the_thing_and_the_diary_says_which_way_stops_first(self):
        self.assertEqual(dp.dekho(DO_RAASTE), [])
        game = gk.banao(DO_RAASTE, kitne=2, seedhi=False)
        k = next(k for k in game["kadam"] if k["kism"] == "raaste")
        tour = [b["bol"] for b in game["kadam"][0]["safar"]]
        self.assertEqual(tour[:4], [s for r in DO_RAASTE["raaste"] for s in r["bol"]])
        run = game["runs"][k["band"]]
        last = [max(e["t1"] for e in run["kaam"] if e["k"] == "do" and e["f"] == f and e["key"] == key) for f, key in k["kya"]]
        self.assertEqual(k["sahi"], last.index(min(last)))
        self.assertGreaterEqual(abs(last[0] - last[1]), 2.5)
        self.assertIn(DO_RAASTE["raaste"][k["sahi"]]["naam"], k["bol"].split(".")[0])

    def test_two_ways_that_are_none_are_refused(self):
        for change, said in (({"kya": "boond@naali"}, "the same thing at the same place"), ({"hissa": "Mori"}, "does not give"), ({"naam": ""}, "two ways")):
            bad = deepcopy(DO_RAASTE)
            bad["raaste"][1].update(change)
            self.assertTrue(any(said in s for s in dp.dekho(bad)), (change, dp.dekho(bad)))


class TheLastAsk(unittest.TestCase):
    """"Agli baar ginti badli hui ho, taaki yaad kiya hua kram kaafi na ho"."""
    def test_a_hand_has_changed_the_world_so_that_the_other_one_stops_first(self):
        game = gk.banao(DOODH, kitne=2)
        k = next(k for k in game["kadam"] if k["kism"] == "pehle")
        asked = next(q for q in game["kadam"] if q["kism"] == "kaise" and q["band"] == k["band"])
        first = lambda q, f: q["se"].get(f, {}).get("t", q["ruka"][f])                    # one of them stands: that is what is seen
        a, b = k["kaun"]
        self.assertEqual(k["sahi"], min(k["kaun"], key=lambda f: first(k, f)))
        self.assertNotEqual(first(asked, a) < first(asked, b), first(k, a) < first(k, b))      # the order he may remember is wrong here
        self.assertGreaterEqual(abs(first(k, a) - first(k, b)), 4.0)
        self.assertTrue(set(k["kahan"].values()) <= set(k["jagahen"]))
        self.assertRegex(k["badla"], "(rakh|hata) diya")                                 # he is told what was changed
        self.assertTrue(all(k["kahani"][f] for f in k["kaun"]))
        self.assertIn("Rukaawat ek", k["jawab"])

    def test_a_world_with_a_hand_in_it_is_shut_and_opened_with_that_hand_in_it(self):
        game, model = gk.banao(DOODH, kitne=2), ghatna.se_parchi(DOODH)
        k = next(k for k in game["kadam"] if k["kism"] == "pehle")
        first, opened = game["runs"][k["run"]], game["runs"]["khula:" + k["run"]]
        before = lambda r: [e for e in r["kaam"] if e["t0"] < r["band_se"] - 0.01]
        self.assertEqual([(e["k"], e.get("f"), e["t0"]) for e in before(first)], [(e["k"], e.get("f"), e["t0"]) for e in before(opened)])
        plain = ghatna.ruki_duniya(model, k["band"])
        self.assertTrue([e for e in first["kaam"] if e["k"] == "haath"])
        self.assertFalse([e for e in plain.kaam if e["k"] == "haath"])


class ThePageStandsAlone(unittest.TestCase):
    def test_its_letters_go_with_it_and_no_other_site_is_named(self):
        _, text = page([DOODH])
        self.assertEqual([u for u in re.findall(r"https?://[^\s\"')<]+", text) if "w3.org" not in u], [])
        self.assertEqual(len(re.findall(r"@font-face", text)), 2)
        self.assertGreater(len(re.findall(r"url\(data:font/woff2;base64,[A-Za-z0-9+/=]{20000,}", text)), 1)
        for name in ("nunito", "baloo2"):
            self.assertIn("SIL OPEN FONT LICENSE", (gk.KHEL / "font" / f"OFL-{name}.txt").read_text(encoding="utf-8").upper())


if __name__ == "__main__":
    unittest.main()
