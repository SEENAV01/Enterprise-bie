"""The life in the chain game's worlds (Navin, 30 December 2026: people who speak and feel, a sack lifted with the hands, a tempo that turns as a real one does; real molecules, broken and joined
before his eyes; a judge): bie/brain/khel/ghatna_jaan.js, ghatna_jeeti.js, ghatna_sukshm.js, bie/brain/jeeti.py and ghatna_khel.py. The chains are our own."""
from __future__ import annotations

import json
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tests")):
    if p not in sys.path:
        sys.path.insert(0, p)

from bie.brain import dhaara_parchi as dp  # noqa: E402
from bie.brain import ghatna_khel as gk  # noqa: E402
from bie.brain import jeeti  # noqa: E402
from test_ghatna_sudhaar import ANAJ, DOODH, node, page  # noqa: E402

NAAPO = """const out={kooda:[],haath:[],beech:[],mude:[]};Promise.all(pack.khel.map(g=>{const M=w.MANCH[g.duniya](g,pack),J=M.jaanch;return M.taiyaar.then(()=>{for(const r of ['',...Object.keys(g.runs).filter(k=>/^f/.test(k)).slice(0,2)]){const K=new Kaal(g.runs[r],g),was={},door=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),dekho=(k,p,max,t)=>{if(was[k]&&p&&door(p,was[k])>max)out.kooda.push([g.naam,r,k,+t.toFixed(2),+door(p,was[k]).toFixed(2)]);was[k]=p};J.kam();const go=Object.keys(g.manch.gaadi).filter(f=>g.manch.gaadi[f].roop!=='paidal');
for(let t=0,n=0;t<Math.min(K.T,60);t+=.05,n++){for(const x of K.nags){const q=J.kahan(x,K,t);dekho('cheez '+x,q&&q.p,.8,t)}
for(const f of go){const V=K.gaadi[f].map((_,i)=>J.gaadi(K,f,i,t));V.forEach((v,i)=>{const k=f+'#'+i;dekho(k,v.p,.7,t);if(was['th'+k]!=null){const a=v.th-was['th'+k],d=Math.abs(Math.atan2(Math.sin(a),Math.cos(a)));if(d>1)out.mude.push([g.naam,r,k,+t.toFixed(2),+d.toFixed(2)])}was['th'+k]=v.th});
for(const s of 'AB'){const m=J.mazdoor(K,f,s,t);dekho('mazdoor '+f+s,m.p,.45,t);for(const f2 of go)K.gaadi[f2].forEach((_,i)=>{const v=J.gaadi(K,f2,i,t);if(v.kya==='lautna'&&v.chal&&Math.abs(v.p[0]-m.p[0])<1.5&&Math.abs(v.p[1]-m.p[1])<.3)out.beech.push([g.naam,r,f+s,f2,+t.toFixed(2)])})}}
for(const f in g.manch.hissa)for(const ff of J.kaamgar(f))dekho('karigar '+ff,J.karigar(K,ff,t).p,.6,t);
if(n%5===0){M.draw(ctx,K,t,{now:t,k:40,x:20,y:10,W:1480,H:924,D:1,marks:[],ank:{},bada:1});sab=[];const q=J.kam();if(q>.09)out.haath.push([g.naam,r,+t.toFixed(2),+q.toFixed(3)])}}}})})).then(()=>console.log(JSON.stringify(out)))"""


class HeWorksAsAManDoes(unittest.TestCase):
    """"Yeh bori hatho se real admi ki tarah uthate dikhte"."""
    @classmethod
    def setUpClass(cls):
        cls.games, text = page([DOODH, ANAJ])
        cls.got = node(text, NAAPO)

    def setUp(self):
        if self.got is None:
            self.skipTest("no node here")

    def test_nothing_and_nobody_leaps(self):
        self.assertEqual(self.got["kooda"][:6], [])

    def test_both_hands_are_on_what_is_held(self):
        self.assertEqual(self.got["haath"][:6], [])

    def test_a_cart_turns_and_does_not_flip(self):
        self.assertEqual(self.got["mude"][:6], [])

    def test_nobody_stands_where_one_that_comes_back_goes(self):
        self.assertEqual(self.got["beech"][:6], [])

    def test_there_is_time_to_lift_a_sack(self):
        """However short the slip's own time is: nobody runs with a sack."""
        slip = deepcopy(ANAJ)
        for h in slip["hisse"]:
            if h.get("gaadi"):
                h["gaadi"]["laad"] = 0.5
        game = gk.banao(slip, kitne=1)
        on = [e["t1"] - e["t0"] for e in game["runs"][""]["kaam"] if e["k"] == "laad" and next(h for h in game["hisse"] if h["id"] == e["f"]).get("roop") != "paidal"]
        self.assertTrue(on)
        self.assertGreaterEqual(min(on), 2.95)


class OneOnFootFacesHisWork(unittest.TestCase):
    """Navin, 30 December 2026, 11:55, of the milk game: "mahila muh aur hath dusri side kiye khadi hai jabki packet uske peechhe hai"."""
    def test_he_goes_up_to_it_with_his_face_to_it_and_holds_it_in_his_hands(self):
        _, text = page([DOODH])
        got = node(text, """const g=pack.khel[0],M=w.MANCH[g.duniya](g,pack),J=M.jaanch;M.taiyaar.then(()=>{const K=new Kaal(g.runs[''],g),f=Object.keys(g.manch.gaadi).find(f=>g.manch.gaadi[f].roop==='paidal'),out={ulta:[],haath:0,door:0,khade:[0,0]},A=g.manch.gaadi[f].A,s0=g.manch.jagah.haat.spots.crate[0];
        for(let t=0;t<50;t+=.05)K.gaadi[f].forEach((_,i)=>{const v=J.gaadi(K,f,i,t),e=K.gaadiPar(f,i,t).e;if(e&&(e.k==='laad'||e.k==='utaar')&&v.hold&&v.hold.thame&&!v.chal){const pl=e.key.split('@'),s=g.manch.jagah[pl[1]].spots[pl[0]][e.slot];out.haath++;if((s[0]-v.p[0])*v.d<=0)out.ulta.push(+t.toFixed(2));const q=J.kahan(e.nag,K,t);out.door=Math.max(out.door,Math.hypot(q.p[0]-v.p[0],q.p[1]-v.p[1]))}
        if(!e&&v.kya==='A'&&!v.chal&&t>2){out.khade[(s0[0]-v.p[0])*v.d>0?0:1]++}});console.log(JSON.stringify(out))});""")
        if got is None:
            self.skipTest("no node here")
        self.assertGreater(got["haath"], 60)
        self.assertEqual(got["ulta"], [])
        self.assertLess(got["door"], 1.4)
        self.assertGreater(got["khade"][0], 10 * got["khade"][1])        # those who wait look to where it will come


class HeadsAndSides(unittest.TestCase):
    def test_eight_heads_hang_from_one_neck_and_are_one_size(self):
        from PIL import Image, ImageDraw
        sheet = Image.new("RGB", (1600, 900), "white")
        d = ImageDraw.Draw(sheet)
        for n in range(8):
            x, y, big = 400 * (n % 4), 450 * (n // 4), 1 + 0.04 * (n % 3)      # none is drawn at quite the same size and place
            cx = x + 190 + 6 * (n % 2)
            d.ellipse([cx - 110 * big, y + 40, cx + 110 * big, y + 40 + 260 * big], fill=(190, 120, 70))
            d.rectangle([cx - 60 * big, y + 40 + 200 * big, cx + 20 * big, y + 40 + 330 * big], fill=(190, 120, 70))
        got = jeeti.chehre(sheet)
        self.assertEqual(tuple(got), jeeti.CHEHRE)
        self.assertEqual({q["h"] for q in got.values()}, {200})
        self.assertLess(max(abs(q["a"][0] - got["aam"]["a"][0]) for q in got.values()), 3)
        self.assertLess(max(abs(q["w"] - got["aam"]["w"]) for q in got.values()), 5)

    def test_every_mover_is_kept_from_three_more_sides_at_its_own_size(self):
        kept = json.loads((jeeti.GHAR / "saamaan.json").read_text(encoding="utf-8"))
        for roop in set(jeeti.LAMBAI) - {"paidal"}:
            q = kept["cheez"][roop]
            whole = q.get("lamba") or q["m"]
            self.assertEqual(set(q["mod"]), {"paas", "aage", "door"}, roop)
            self.assertTrue(q["mod"]["aage"]["m"] < q["mod"]["paas"]["m"] < whole * 1.08 and q["mod"]["door"]["m"] < whole * 1.08, roop)      # turned, it is seen shorter
            high = lambda v: v["m"] * v["h"] / v["w"]
            self.assertLess(max(map(high, q["mod"].values())) / min(map(high, q["mod"].values())), 1.18, roop)
            self.assertEqual("baith" in q["mod"]["paas"], roop != "bailgaadi")      # on the ox cart's sheet he who drives is drawn himself
        for kaun, parts in kept["putla"].items():
            self.assertEqual(set(parts["chehre"]), set(jeeti.CHEHRE) - {"aam"}, kaun)
            self.assertTrue(all(q["h"] == parts["sir"]["h"] for q in parts["chehre"].values()), kaun)


class WhatTheySay(unittest.TestCase):
    def test_a_cart_does_not_speak_he_who_drives_it_does(self):
        game = gk.banao(ANAJ, kitne=1)
        by = {h["naam"]: h["boli"] for h in game["hisse"]}
        cart = by["Bailgaadi"]
        self.assertIn("raha hun", cart["lautna"])                        # "Bailgaadi" is feminine; the farmer on it is not
        self.assertIn("nahi mil rah", next(iter(cart["khaali"].values())))
        for said in (s for b in by.values() for v in b.values() for s in (v.values() if isinstance(v, dict) else [v])):
            self.assertTrue(said[0].isupper() and said[-1] in ".!?…", said)

    def test_one_that_goes_in_the_unseen_world_speaks_too_and_has_no_cart(self):
        """The red blood cell of the oxygen world had no face and no word (found on 30 December 2026 beside the others that had)."""
        from test_ghatna_sudhaar import RAHAT, RAHAT_NAKSHA
        games, text = page([RAHAT], [RAHAT_NAKSHA])
        goer = next(h for h in games[0]["hisse"] if h.get("gaadi"))
        self.assertIn("chal sakt", goer["boli"]["band"])
        self.assertIn("chalte hain", goer["boli"]["jaana"])
        got = node(text, """const g=pack.khel[0],M=w.MANCH[g.duniya](g,pack);M.taiyaar.then(()=>{const K=new Kaal(g.runs[''],g),f=g.hisse.find(h=>h.gaadi).id,out=[];for(const bechehra of [false,true]){let said=0,n=0;for(let t=0;t<20;t+=.5){sab=[];M.draw(ctx,K,t,{now:t,k:12,x:50,y:28,W:1480,H:924,D:1,marks:[],ank:{},bada:1,kiski:[f],maun:bechehra,bechehra});n+=sab.length;said+=sab.some(s=>/^fillText .*(chalte|laut)/.test(s))}out.push([said,n])}console.log(JSON.stringify(out))})""")
        if got is None:
            self.skipTest("no node here")
        self.assertGreater(got[0][0], 3)
        self.assertEqual(got[1][0], 0)
        self.assertGreater(got[0][1], got[1][1])                         # with faces more is drawn than without

    def test_what_is_counted_while_the_clock_stands_is_what_is_seen(self):
        """BIE's own game of 11.6: "P680 mein 4 jagah khaali", and an electron lay on one of the four: PS II was at work with it just there; and what a part had that moment taken still lay on its seat."""
        from test_ghatna_sudhaar import RAHAT, RAHAT_NAKSHA, _box
        naksha = deepcopy(RAHAT_NAKSHA)
        naksha["areas"]["h"], naksha["areas"]["a"], naksha["at"]["a"] = _box(13, 10, 33, 50), _box(20, 25, 26, 35), [23, 30]      # the well lies on the channel
        naksha["areas"]["f"] = {"poly": [[80, 10], [86, 10], [96, 34], [96, 50], [90, 50], [80, 20]]}                              # a slanting root: the middle of its box is in the air
        games, text = page([RAHAT], [naksha])
        got = node(text, """const g=pack.khel[0],M=w.MANCH[g.duniya](g,pack),J=M.jaanch,O=(now,more)=>({now,k:12,x:50,y:28,W:1480,H:924,D:1,marks:[],ank:{},bada:1,maun:true,...more});M.taiyaar.then(()=>{const door=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),out={kaam:g.hisse.filter(h=>h.kahan).map(h=>[h.id,Math.min(...J.seaten.map(p=>door(p,J.kaam(h.id))))]),muh:Object.fromEntries(g.hisse.filter(h=>h.kahan).map(h=>[h.id,[J.muh(h.id).x,J.muh(h.id).y,J.muh(h.id).s]])),le:[],film:[]};
for(const film of [false,true]){const K=new Kaal(g.runs[''],g);for(let t=2;t<20;t+=.05){const now=n=>{for(const x of K.nags){const s=K.kahan(x,t);if(s&&s.k==='le'&&t-s.a<.12&&s.se){const p=J.kahan(x,K,t),a=g.manch.jagah[s.se[0].split('@').pop()].spots[s.se[0].split('@')[0]][s.se[1]];if(p)out[film?'film':'le'].push([n,+t.toFixed(2),x,+door(p.p,a).toFixed(2),+(J.kaam(s.e.f)?door(J.kaam(s.e.f),a):9).toFixed(2)])}}};M.draw(ctx,K,t,O(t*9,{bechehra:film}));now(0);for(let q=.1;q<1;q+=.1)M.draw(ctx,K,t,O(t*9+q,{bechehra:film}));now(1);}}console.log(JSON.stringify(out))})""")
        if got is None:
            self.skipTest("no node here")
        self.assertTrue(got["kaam"] and all(d >= 2.29 for _, d in got["kaam"]), got["kaam"])
        held, begun = [r for r in got["le"] if r[0] == 1], [r for r in got["le"] if r[0] == 0]
        self.assertGreater(len(held), 5)
        self.assertTrue(all(r[3] > 0.45 * r[4] for r in held), held[:4])          # it has left its place ...
        self.assertTrue(any(r[3] < 0.2 * r[4] for r in begun))                    # ... where it still was a second ago, on the same moment of the diary
        self.assertEqual([r[3] for r in got["film"] if r[0] == 1], [r[3] for r in got["film"] if r[0] == 0])      # a film's picture hangs on its moment alone
        poly = games[0]["manch"]["hisse"][next(h["id"] for h in games[0]["hisse"] if h["naam"] == "Jad")]["poly"]
        x, y, size = got["muh"][next(h["id"] for h in games[0]["hisse"] if h["naam"] == "Jad")]
        from bie.brain import dhaara_drishya as dd
        self.assertTrue(all(dd._andar(poly, x + a * size, y + b * size) for a, b in ((-27, -14), (27, -14), (0, 22), (0, 0))))      # the face is on its body

    def test_his_words_hide_nobodys_face_and_not_the_seat_they_are_said_to(self):
        """BIE's own game of 11.6.2: "Lo Upar ki seat, electron sambhalo!" was written over that very seat; on a phone lying down most of what was said in 11.6 lay over somebody's face."""
        from test_ghatna_sudhaar import RAHAT, RAHAT_NAKSHA
        _, text = page([RAHAT], [RAHAT_NAKSHA])
        got = node(text, """const g=pack.khel[0],M=w.MANCH[g.duniya](g,pack),J=M.jaanch,out=[],s=(a,b)=>Math.max(0,Math.min(a[0]+a[2]/2,b[0]+b[2]/2)-Math.max(a[0]-a[2]/2,b[0]-b[2]/2))*Math.max(0,Math.min(a[1]+a[3]/2,b[1]+b[3]/2)-Math.max(a[1]-a[3]/2,b[1]-b[3]/2))/(b[2]*b[3]);
M.taiyaar.then(()=>{let now=1;for(const [k,W,H] of [[14,1480,924],[7,800,390]]){const K=new Kaal(g.runs[''],g);for(let t=0;t<K.T;t+=.2){now+=.2;M.draw(ctx,K,t,{now,k,x:50,y:30,W,H,D:1,marks:[],ank:{},bada:1});const q=J.bola();if(q)out.push([W,q.f,Math.max(0,...J.chehre(q.f).map(b=>s(q.box,b)))])}}console.log(JSON.stringify(out))})""")
        if got is None:
            self.skipTest("no node here")
        self.assertEqual({r[0] for r in got}, {1480, 800})
        self.assertGreater(len(got), 100)
        self.assertLess(max(r[2] for r in got), 0.5, [r for r in got if r[2] >= 0.5][:3])       # 1.0 before: a whole face

    def test_what_someone_has_begun_to_take_up_is_in_his_hands_while_the_child_counts(self):
        """The milk game: "Dairy mein 3 jagah khaali hain", and a can still stood on one of the three, for the man at the machine had that moment begun to take it."""
        _, text = page([DOODH, ANAJ])
        got = node(text, """const out=[];Promise.all(pack.khel.map(g=>{const M=w.MANCH[g.duniya](g,pack),J=M.jaanch,O=(now,film)=>({now,k:40,x:20,y:10,W:1480,H:924,D:1,marks:[],ank:{},bada:1,maun:true,bechehra:!!film}),door=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);return M.taiyaar.then(()=>{for(const film of [false,true])for(let T=6;T<40;T+=.45){const K=new Kaal(g.runs[''],g),le=K.nags.filter(x=>{const s=K.kahan(x,T);return s&&(s.k==='le'||s.k==='laad'&&g.manch.gaadi[s.e.f].roop!=='paidal')&&T-s.a<.4});if(!le.length)continue;M.draw(ctx,K,T,O(T,film));const a=le.map(x=>J.kahan(x,K,T).p.slice());for(let n=1;n<=26;n++)M.draw(ctx,K,T,O(T+n*.05,film));J.kam();M.draw(ctx,K,T,O(T+1.35,film));const haath=J.kam(),b=le.map(x=>J.kahan(x,K,T).p.slice());let was=b,kood=0,t=T;for(;t<T+3;t+=.05){M.draw(ctx,K,t,O(t+2,film));const c=le.map((x,i)=>{const q=J.kahan(x,K,t);return q?q.p.slice():was[i]});c.forEach((p,i)=>kood=Math.max(kood,door(p,was[i])));was=c}out.push([film,g.naam,+T.toFixed(2),...le.map((x,i)=>+door(a[i],b[i]).toFixed(2)),haath,kood])}})})).then(()=>console.log(JSON.stringify(out.map(r=>({film:r[0],naam:r[1],t:r[2],gaya:r.slice(3,-2),haath:r[r.length-2],kood:r[r.length-1]})))))""")
        if got is None:
            self.skipTest("no node here")
        khel, film = [r for r in got if not r["film"]], [r for r in got if r["film"]]
        self.assertGreater(len(khel), 6)
        self.assertEqual({r["naam"] for r in khel}, {DOODH["naam"], ANAJ["naam"]})
        self.assertTrue(all(min(r["gaya"]) > 0.25 for r in khel), [r for r in khel if min(r["gaya"]) <= 0.25][:3])       # in the world's measure a can is one high
        self.assertTrue(all(r["haath"] < 0.09 for r in khel), [r for r in khel if r["haath"] >= 0.09][:3])                 # his hands are on it
        self.assertTrue(all(r["kood"] < 0.8 for r in khel), [r for r in khel if r["kood"] >= 0.8][:3])                     # and nothing leaps when the clock goes on
        self.assertTrue(film and all(max(r["gaya"]) == 0 for r in film))                                                   # a film's picture hangs on its moment alone

    def test_one_speaks_at_a_time_is_let_finish_and_is_silent_while_the_child_is_asked(self):
        _, text = page([DOODH])
        got = node(text, """const J=w.JAAN(pack),q=J.bolnewala(),o={},m=(id,kaho,se,dikhe=true)=>({id,f:id,kaho,se,nag:[],dikhe:()=>dikhe}),r=[];
r.push(q.chuno(1,o,[m('a','ek',1),m('b','do',0)],0).id);r.push(q.chuno(1,o,[m('a','ek',1),m('b','do',5)],1).id);r.push(q.chuno(1,o,[m('a','ek',1),m('b','do',5)],2).id);r.push(q.chuno(1,o,[m('a','ek',9,false),m('b',null,5)],3.2));q.chup();r.push(q.chuno(1,o,[m('a',null,1)],4));
const g=pack.khel[0],M=w.MANCH[g.duniya](g,pack);M.taiyaar.then(()=>{const n=maun=>{let k=0;const K=new Kaal(g.runs[''],g);for(let t=0;t<30;t+=.5){sab=[];M.draw(ctx,K,t,{now:t,k:40,x:20,y:10,W:1480,H:924,D:1,marks:[],ank:{},bada:1,maun});k+=sab.some(s=>/^fillText .*(!|\\?|\\.\\.\\.) /.test(s))}return k};console.log(JSON.stringify([...r,n(false),n(true)]))})""")
        if got is None:
            self.skipTest("no node here")
        self.assertEqual(got[:3], ["a", "a", "b"])
        self.assertEqual(got[3:5], [None, None])
        self.assertGreater(got[5], 15)
        self.assertEqual(got[6], 0)

    def test_why_he_stands_is_not_said_while_that_is_what_is_asked(self):
        _, text = page([DOODH])
        got = node(text, """const J=w.JAAN(pack),g=pack.khel[0],b=Object.keys(g.runs).find(k=>/^f/.test(k)),K=new Kaal(g.runs[b],g),out=[];for(const h of g.hisse)if(h.id!==b)for(let t=K.run.band_se;t<K.T;t+=.4)for(const chup of [false,true]){const q=h.gaadi?J.haalGaadi(K,h,0,t,false,chup):J.haal(K,h,t,false,chup);if(q.dukh)out.push([chup,q.bhaav,q.kaho||''])}console.log(JSON.stringify(out))""")
        if got is None:
            self.skipTest("no node here")
        self.assertTrue(any(q[2] and q[1] in ("pareshan", "udaas") for q in got))
        self.assertFalse([q for q in got if q[0]])


class RealMolecules(unittest.TestCase):
    KHEL = [{"duniya": "sukshm", "cheez": {"H₂O": {}, "O₂": {}, "H⁺": {}, "e⁻": {}, "Glucose": {}, "NADP⁺": {}, "aata": {}}}]

    def test_a_thing_is_known_by_its_formula_or_its_name(self):
        got = gk.anu(self.KHEL)
        self.assertEqual(got["naam"], {"H₂O": "H2O", "O₂": "O2", "H⁺": "H+", "e⁻": "e-", "Glucose": "glucose", "NADP⁺": "NADP+"})
        self.assertEqual(set(got["molecules"]), set(got["naam"].values()))
        self.assertEqual({n: gk.anu([{"duniya": "sukshm", "cheez": {n: {}}}])["naam"].get(n) is not None for n in gk.anu_naam()}, {n: True for n in gk.anu_naam()})      # all that the writer is told of

    def test_big_molecules_do_not_lie_on_each_other_nor_under_the_title(self):
        from bie.brain import dhaara_drishya as dd
        self.assertEqual((gk._chaudai("aata", 1.2), gk._chaudai("H₂O", 1.2)), ([1.2], [1.2]))
        wide = gk._chaudai("NADPH", 0.9)
        self.assertTrue(wide[0] > 2 * 0.9 and wide[-1] == 0.9 and wide == sorted(wide, reverse=True), wide)
        world = {"at": {"Kamra": [50, 20], "Darwaza": [85, 50]}, "areas": {"Kamra": {"poly": [[0, 0], [100, 0], [100, 45], [0, 45]]}, "Darwaza": {"poly": [[80, 40], [90, 40], [90, 60], [80, 60]]}}}
        places = dd.jagahen(world)
        got = dd._khaali(places["Kamra"], places, 14, wide[0], [places["Darwaza"].beech()], 7, [], upar=gk.UPAR)
        self.assertEqual(len(got), 14)
        self.assertGreaterEqual(min(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 for i, a in enumerate(got) for b in got[:i]), 2 * wide[0])
        self.assertGreaterEqual(min(y for _, y in got), gk.UPAR + wide[0])

    def test_the_atoms_that_go_in_are_the_atoms_that_come_out(self):
        _, text = page([DOODH])
        got = node(text, "pack.kit=" + json.dumps(gk.anu(self.KHEL)) + """;w.JAAN.ek=null;const J=w.JAAN(pack),q=(id,i)=>({id,p:[i*4,i],r:1,i}),se=[q('H2O',0),q('H2O',1)],ko=[q('H+',2),q('H+',3),q('H+',4),q('H+',5),q('e-',6),q('e-',7),q('e-',8),q('e-',9),q('O2',10)],n=u=>{sab=[];J.badle(ctx,se,ko,u,1,40);return sab.filter(s=>s.startsWith('drawImage')).length};console.log(JSON.stringify([n(.05),n(.3),n(.6),n(.7),J.kit('H₂O'),J.kit('photon'),J.kit('aata')]))""")
        if got is None:
            self.skipTest("no node here")
        self.assertEqual(got[:4], [6, 6, 10, 10])                        # two waters: four of hydrogen, two of oxygen, at every moment; and from when they leave, the four electrons
        self.assertEqual(got[4:], ["H2O", "photon", None])


class ThingsHaveWeight(unittest.TestCase):
    """Navin, 30 December 2026, 11:55, of the electron, light, the red cell and O₂: they are to look solid. A ball is lit point by point; light keeps its colour over any ground; one that goes has a body."""
    @classmethod
    def setUpClass(cls):
        cls.games, text = page([DOODH], [None])
        cls.got = node(text, """const J=w.JAAN(pack),pics=[];ctx.putImageData=im=>pics.push(im);const at=(im,W,x,y)=>[...im.data.slice(4*(y*W+x),4*(y*W+x)+4)];
        J.golak('10,10,10');const b=pics.pop();sab=[];J.golak('10,10,10');const again=pics.length;
        J.kiranDhaar(ctx,[0,0],[0,20],'170,0,0',1,0);const r=pics.pop();const added=sab.some(s=>/lighter/.test(s))||ctx.globalCompositeOperation==='lighter';
        sab=[];J.poonchh(ctx,[[1,1],[2,2],[3,3]],1,1,0);const tail=sab.filter(s=>/^arc/.test(s)).map(s=>+s.split(' ')[3]);
        console.log(JSON.stringify({n:Math.sqrt(b.data.length/4),lit:at(b,176,58,50),shade:at(b,176,132,140),out:at(b,176,2,2),again,beam:at(r,128,64,60),edge:at(r,128,24,60),far:at(r,128,1,60),end:at(r,128,64,191),added,tail}));""")

    def setUp(self):
        if self.got is None:
            self.skipTest("no node here")

    def test_a_ball_is_lit_from_above_on_the_left_and_painted_once(self):
        g = self.got
        self.assertEqual((g["n"], g["again"], g["out"][3], g["lit"][3]), (176, 0, 0, 255))
        self.assertGreater(sum(g["lit"][:3]), 2 * sum(g["shade"][:3]))

    def test_red_light_is_red_over_a_green_leaf_and_has_no_edge(self):
        g = self.got
        self.assertFalse(g["added"])                                      # laid on, never added: red added to green is seen as yellow
        self.assertGreater(g["edge"][0], 2 * g["edge"][1])
        self.assertGreater(g["beam"][3], g["edge"][3])
        self.assertEqual((g["far"][3], g["end"][3]), (0, 0))

    def test_what_moves_leaves_a_tail_that_grows_thin(self):
        self.assertEqual(self.got["tail"], sorted(self.got["tail"], reverse=True))
        self.assertEqual(len(self.got["tail"]), 3)

    def test_one_that_goes_has_a_body_of_its_own(self):
        from test_ghatna_sudhaar import RAHAT, RAHAT_NAKSHA
        slip = deepcopy(RAHAT)
        cart = next(h for h in slip["hisse"] if h.get("gaadi"))
        was = gk.manch(gk.duniya(slip), RAHAT_NAKSHA)["gaadi"]
        cart["gaadi"].update(roop="goli", rang="brown")
        self.assertEqual(dp.dekho(slip), [])
        now = gk.manch(gk.duniya(slip), RAHAT_NAKSHA)["gaadi"]
        for g in (was, now):
            self.assertTrue(all(r["chitra"].startswith("data:image/png") for r in g.values()))
        self.assertNotEqual([r["chitra"] for r in was.values()], [r["chitra"] for r in now.values()])
        cart["gaadi"]["roop"] = "balti"
        self.assertIn("gaadi: roop is one of", dp.dekho(slip)[0])


class WhatOpens(unittest.TestCase):
    """What of a part opens for the thing that goes through and shuts behind it (Navin, 30 December 2026, 11:55, of the demo of 26 November: "top view se pankhudi khulti hai band hoti hai"). A valve of two leaves and a
    ring of three petals, our own, drawn here."""
    SLIP = {"schema": dp.SCHEMA, "point": "v1", "naam": "Paani ek taraf", "drishya": "a pipe with a valve, and a wheel of three petals", "cheez": {"paani": {"rang": "blue", "bahut": "paani"}},
            "jagah": {"upar": {"kahan": "Upar", "hai": {"paani": 6}}, "beech": {"kahan": "Beech", "hai": {"paani": 0}}, "neeche": {"kahan": "Neeche", "hai": {"paani": 0}}},
            "hisse": [{"naam": "Valve", "kahan": "Valve", "leta": {"paani@upar": 1}, "deta": {"paani@beech": 1}, "khulta": ["Patta 1", "Patta 2"], "srot": "kitab: ours"},
                      {"naam": "Phool", "kahan": "Phool", "leta": {"paani@beech": 1}, "deta": {"paani@neeche": 1}, "khulta": ["Pankhudi 1", "Pankhudi 2", "Pankhudi 3"], "srot": "kitab: ours"}],
            "sach": [{"kya": "paani@neeche", "hota": "badhta", "srot": "kitab: ours"}]}

    @classmethod
    def setUpClass(cls):
        import math

        from PIL import Image, ImageDraw
        cls.image = Image.new("RGB", (800, 450), (214, 190, 170))
        d, areas = ImageDraw.Draw(cls.image), {}
        def poly(name, pts, fill):
            d.polygon(pts, fill=fill)
            q = [[x / 8, y / 4.5] for x, y in pts]
            xs, ys = [p[0] for p in q], [p[1] for p in q]
            areas[name] = {"poly": q, "box": [min(xs), min(ys), max(xs), max(ys)]}
        rect = lambda name, x0, y0, x1, y1, fill: poly(name, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill)
        rect("Upar", 40, 90, 260, 360, (150, 200, 235))
        rect("Valve", 260, 165, 340, 285, (170, 80, 80))
        rect("Beech", 340, 90, 480, 360, (150, 200, 235))
        rect("Neeche", 631, 90, 760, 360, (150, 200, 235))
        rect("Patta 1", 292, 192, 306, 225, (245, 220, 190))
        rect("Patta 2", 292, 226, 306, 259, (245, 220, 190))
        poly("Phool", [(555 + 72 * math.cos(a / 12 * math.pi), 225 + 72 * math.sin(a / 12 * math.pi)) for a in range(24)], (90, 120, 60))
        for i in range(3):
            b = i * 2 * math.pi / 3 - math.pi / 2
            poly(f"Pankhudi {i + 1}", [(555 + 9 * math.cos(b), 225 + 9 * math.sin(b))] + [(555 + 59 * math.cos(b + t), 225 + 59 * math.sin(b + t)) for t in (-0.92, -0.45, 0, 0.45, 0.92)], (235, 170, 70))
        cls.world = {"picture": "p", "areas": areas, "at": {n: [(a["box"][0] + a["box"][2]) / 2, (a["box"][1] + a["box"][3]) / 2] for n, a in areas.items()}}
        cls.game = gk.duniya(cls.SLIP)
        cls.there = gk.manch(cls.game, cls.world)
        cls.khul = gk.hilte(cls.game, cls.there, cls.world, cls.image)["khul"]

    def test_a_leaf_swings_the_way_the_thing_goes_about_its_outer_end(self):
        up, low = self.khul["f1"]
        self.assertLess(up["kabza"][1], self.there["hisse"]["f1"]["dwar"][1])
        self.assertGreater(low["kabza"][1], self.there["hisse"]["f1"]["dwar"][1])
        self.assertEqual((up["kon"] < 0, low["kon"] > 0), (True, True))         # hung from above it turns against the clock, from below with it: both to the right, as the water goes

    def test_petals_go_outward_one_after_another(self):
        rows = self.khul["f2"]
        self.assertEqual([(r["i"], r["n"]) for r in rows], [(0, 3), (1, 3), (2, 3)])
        self.assertLess(rows[0]["hat"][1], -0.3)
        self.assertGreater(rows[1]["hat"][0], 0.3)
        self.assertLess(rows[2]["hat"][0], -0.3)

    def test_it_is_open_when_the_thing_goes_through_and_shut_between(self):
        game = dict(self.game, manch={**self.there, "khul": self.khul}, kadam=[])
        text = "<script>window.PACK = " + json.dumps({"khel": [game], "tasveer": {"p": "data:,"}, "kit": gk.anu([game]), "saaman": {}}).replace("</", "<\\/") + ";</script>"
        got = node(text, """const g=pack.khel[0],M=w.MANCH[g.duniya](g,pack),J=M.jaanch;M.taiyaar.then(()=>{const K=new Kaal(g.runs[''],g),out=[];for(let t=0;t<9;t+=.05){const n=K.nags.find(n=>{const s=K.kahan(n,t);return s&&s.k!=='jagah'&&s.e&&s.e.f==='f1'}),q=n!=null&&J.kahan(n,K,t);out.push([+t.toFixed(2),J.khula(K,'f1',t)[0],Math.max(...J.khula(K,'f2',t)),q?Math.hypot(q.p[0]-g.manch.hisse.f1.dwar[0],q.p[1]-g.manch.hisse.f1.dwar[1]):99])}
        sab=[];M.draw(ctx,K,1.0,{now:1,k:10,x:50,y:28,W:1000,H:562,D:1,marks:[],ank:{},bada:1,maun:true});console.log(JSON.stringify({out,ghuma:sab.filter(s=>s.startsWith('rotate')).length}))});""")
        if got is None:
            self.skipTest("no node here")
        valve = [r[1] for r in got["out"]]
        self.assertLess(min(valve[20:]), 0.35)                            # it shuts between one and the next
        self.assertGreater(max(valve), 0.99)
        self.assertGreater(min(r[1] for r in got["out"] if r[3] < 0.6 and 0.6 < r[0] < 1.5), 0.5)      # what is between the leaves has them open
        self.assertGreater(max(r[2] for r in got["out"]), 0.9)
        self.assertGreaterEqual(got["ghuma"], 2)

    def test_the_slip_and_its_order(self):
        self.assertEqual(dp.dekho(self.SLIP), [])
        self.assertTrue({"Patta 1", "Pankhudi 3"} <= set(dp.jagahen(self.SLIP)))
        order = dp.hukm(self.SLIP)
        self.assertIn("Patta 1, Patta 2: shut, each whole", order)
        self.assertIn("the petals of a ring, seen from straight above", order)
        wrong = deepcopy(self.SLIP)
        wrong["hisse"][0]["khulta"] = "Patta 1"
        self.assertIn("khulta: the names of those pieces", dp.dekho(wrong)[0])
        self.assertIn("Raasta khula, paani guzra, aur raasta phir band ho gaya.", [b["bol"] for b in gk.andar(self.SLIP, gk.ghatna.se_parchi(self.SLIP), gk.ghatna.chalao(gk.ghatna.se_parchi(self.SLIP), T=12.0))])
        gone = {**self.world, "areas": {k: v for k, v in self.world["areas"].items() if not k.startswith("P") or k == "Phool"}, "at": self.world["at"]}
        self.assertEqual(gk.hilte(self.game, self.there, gone, self.image), {})            # not found: it stays shut, and that sends no picture back

    def test_a_film_moves_it_too(self):
        from bie.brain import ghatna_film as gf
        lines = [{"point": "v1", "n": n, "bol": b, "pal": p} for n, b, p in ((1, "Yeh valve hai.", [{"shabd": "valve", "cheez": "Valve", "kriya": "chamakna"}]), (2, "Paani beech ki tanki mein aata hai.", [{"shabd": "aata", "cheez": "paani", "kriya": "aana-jaana", "se": "Upar", "tak": "Beech"}]))]
        film = gf.banao(self.SLIP, lines)
        self.assertIn("khul", gf._khel(self.SLIP, film, self.world, self.image)["manch"])
        self.assertNotIn("khul", gf._khel(self.SLIP, film, self.world)["manch"])


class TheSlip(unittest.TestCase):
    def slip(self, **more):
        slip = deepcopy(DOODH)
        slip.pop("duniya", None)
        slip["hisse"][1].update(more)
        return slip

    def test_light_and_what_turns_are_said_in_their_own_words(self):
        said = lambda slip: " ".join(dp.dekho(slip))
        self.assertIn("bina:", said(self.slip(bina=["bijli"])))
        self.assertNotIn("bina:", said(self.slip(bina=["roshni"])))
        self.assertIn("ghoomta:", said(self.slip(ghoomta="Pahiya")))
        self.assertNotIn("ghoomta:", said(self.slip(ghoomta=["Pahiya"])))
        alive = deepcopy(DOODH)
        alive["hisse"][1]["ghoomta"] = ["Pahiya"]
        self.assertIn("ghoomta:", said(alive))

    def test_the_wheel_turns_by_what_goes_through_it_while_that_is_said(self):
        """"Uski wo jo dandi ghumate the H⁺ ke flow hone se, usme ek asli pan lagna": in the page he had then, the clock stood still under "aur dandi ghoomi"."""
        import tempfile
        from test_ghatna_sudhaar import _box
        for kitne in (1, 2):                                          # one by one, and two behind each other
            slip = {"schema": dp.SCHEMA, "point": "p", "naam": "Chakki", "cheez": {"H⁺": {}, "ADP": {}, "Pi": {}, "ATP": {}, "kaam": {}},
                    "jagah": {"neeche": {"naam": "Neeche", "kahan": "n", "hai": {"H⁺": 6}}, "upar": {"naam": "Upar", "kahan": "u", "hai": {"H⁺": 4, "ADP": 5, "Pi": 5, "ATP": 0}}, "bahar": {"hai": {"kaam": 0}}},
                    "hisse": [{"naam": "Bhejne wala", "kahan": "b", "leta": {"H⁺@upar": kitne}, "deta": {"H⁺@neeche": kitne}, "srot": "ours"},
                              {"naam": "Chakki", "kahan": "c", "ghoomta": ["Pahiya"], "dwar": "Pahiya", "leta": {"H⁺@neeche": kitne, "ADP@upar": 1, "Pi@upar": 1}, "deta": {"H⁺@upar": kitne, "ATP@upar": 1}, "srot": "ours"},
                              {"naam": "Kharch wala", "kahan": "k", "leta": {"ATP@upar": 1}, "deta": {"kaam@bahar": 1}, "srot": "ours"}],
                    "sach": [{"kya": "kaam@bahar", "hota": "badhta", "srot": "ours"}], "ruke": [{"band": "Bhejne wala", "ruka": ["Chakki", "Kharch wala"], "srot": "ours"}]}
            self.assertEqual(dp.dekho(slip), [])
            naksha = {"picture": "p", "at": {"n": [50, 85], "u": [50, 15], "b": [20, 50], "c": [70, 40], "k": [45, 45], "Pahiya": [70, 60]},
                      "areas": {"n": _box(1, 72, 99, 98), "u": _box(1, 2, 99, 40), "b": _box(14, 38, 26, 74), "c": _box(62, 20, 78, 74), "k": _box(40, 38, 50, 52), "Pahiya": _box(64, 52, 76, 68)}}
            game = gk.banao(slip, kitne=2, seedhi=False)
            game["manch"] = gk.manch(game, naksha)
            wheel = [64, 52 * .5625, 12, 16 * .5625]
            game["manch"]["ghoom"] = {"f2": [{"box": wheel, "n": 6, "phere": 3, "chitra": "data:image/gif;base64,R0lGODlhAQABAAAAACwAAAAAAQABAAA="}]}
            with tempfile.TemporaryDirectory() as box:
                gk.page([game], {"p": "data:image/gif;base64,R0lGODlhAQABAAAAACwAAAAAAQABAAA="}, Path(box) / "k.html", "namuna")
                text = (Path(box) / "k.html").read_text(encoding="utf-8")
            beats = [b for k in game["kadam"] if k["kism"] == "andar" for b in k["safar"] if "Chakki" in b["raasta"]]
            self.assertEqual([b["dekho"][0] for b in beats], ["f2", "f2%", "f2^"])
            self.assertTrue(beats[0]["tak"] == beats[1]["se"] < beats[1]["tak"] == beats[2]["se"] < beats[2]["tak"], beats)
            got = node(text, "const T=" + json.dumps([beats[0]["se"], beats[1]["se"], beats[1]["tak"], beats[2]["tak"]]) + """,g=pack.khel[0],M=w.MANCH[g.duniya](g,pack),J=M.jaanch,O=t=>({now:t,k:12,x:50,y:28,W:1480,H:924,D:1,marks:[],ank:{},bada:1});M.taiyaar.then(()=>{const K=new Kaal(g.runs[''],g),e=K.kaamF.f2.find(e=>e.t0<=T[1]+.01&&e.t1>T[1]),par=e.bana.filter(r=>e.liya.some(q=>q[0]===r[0])).map(r=>r[0]),h=g.hisse.find(h=>h.id==='f2'),bana=Math.min(...e.bana.filter(r=>!par.includes(r[0])).map(r=>r[2])),out={jaldi:0,ghooma:T.map(t=>J.ghooma(e,t)),y:T.slice(1,3).map(t=>par.map(n=>J.kahan(n,K,t).p[1])),kood:0,kaam:J.kaam('f2')};for(let t=e.t0;t<bana-.05;t+=.05)if(w.JAAN(pack).haal(K,h,t).kaho===h.boli.diya)out.jaldi++;let was=null;for(let t=T[1];t<e.t1+1;t+=.005){const p=par.map(n=>{const s=K.kahan(n,t);return s&&(s.e===e||s.k==='do')?J.kahan(n,K,t).p:null});if(was)p.forEach((q,i)=>{if(q&&was[i])out.kood=Math.max(out.kood,Math.hypot(q[0]-was[i][0],q[1]-was[i][1]))});was=p}console.log(JSON.stringify(out))})""")
            if got is None:
                self.skipTest("no node here")
            self.assertEqual([round(v, 1) for v in got["ghooma"]], [0, 0, 1, 1])                         # all of its turning lies in the beat that speaks of it
            self.assertTrue(all(y > wheel[1] + wheel[3] for y in got["y"][0]) and all(y < wheel[1] for y in got["y"][1]), got["y"])      # before it all are on the one side, after it on the other
            self.assertLess(got["kood"], 1.5)
            self.assertEqual(got["jaldi"], 0)                                                             # and nobody says that it is ready before it is there
            self.assertFalse(wheel[0] < got["kaam"][0] < wheel[0] + wheel[2] and wheel[1] < got["kaam"][1] < wheel[1] + wheel[3])        # what is made is not made in the wheel

    def test_an_arrow_of_the_figure_is_no_part(self):
        """BIE's writer's slip of 11.6.2 (job bi3-c) had three parts, and all three were arrows of the book's figure."""
        bad = self.slip()
        bad["hisse"][0].update(naam="Mudi teer", roop="a curved arrow from the trough down to the wheel")
        self.assertIn("never an arrow", " ".join(dp.dekho(bad)))
        self.assertNotIn("never an arrow", " ".join(dp.dekho(self.slip())))
        narrow = self.slip()
        narrow["hisse"][0]["roop"] = "a narrow gate"
        self.assertNotIn("never an arrow", " ".join(dp.dekho(narrow)))

    def test_the_writer_is_told_what_is_drawn_as_it_is(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import vm_claude_parchi
        for word in ("{anu}", '"ghoomta"', '"bina"', '"sirf_dikhao"', '"dwar"', '"kaun"'):
            self.assertIn(word, vm_claude_parchi.DHAARA)


class TheJudge(unittest.TestCase):
    def test_every_answer_is_judged_and_no_sound_comes_before_a_touch(self):
        js = (gk.KHEL / "ghatna_khel.js").read_text(encoding="utf-8")
        for kism in ("'kaise'", "'haath'", "'pehle'", "'ginti'", "'pakdo'", "'farq'"):
            i = js.index("log.push({kism: " + ("S.dobara ? 'dobara' : " if kism == "'kaise'" else "") + kism)
            self.assertIn("nyaay(", js[i:i + 1100], kism)
        self.assertIn("addEventListener('pointerdown', () => JN.awaaz.chalu()", js)
        self.assertIn("#nyaay", (gk.KHEL / "ghatna.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
