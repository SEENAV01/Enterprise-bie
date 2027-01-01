"""Kachcha film: a film's measuring lines as code wrote them, played at once from the form, before any picture, voice or film is
made (promised to Navin on 27 December 2026: "Tasveer aur AI ke bina ek saadi film, taaki galti pehle hi dikh jaaye").

    python tools/kachcha_film.py --run <a tags run's folder or raw address> --out kachcha.html [--films h2-2d,h2-2c]

It reads the run's ``soch-karo.json`` (``bie.brain.soch_karo``) and ``chhaya.json``. The things are drawn by the film player's
own code, cut from ``studio_player.html``, so what is seen here is what the film will draw; the words of a line stand under
it, and the time of a line is guessed from its length (there is no voice). A line code could not write is shown as it was left,
with the reason, so nobody takes it for done. Nothing is asked of an AI and nothing is fetched by the page."""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

FROM, TO = "// ---- things: a thing's card drawn", "function clearShot()"
A_WORD = 0.40                      # seconds a word takes to say, about


def player_code() -> str:
    """The film player's own drawing of the cards, word for word."""
    page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
    return page[page.index(FROM):page.index(TO)]


def when(text: str, word: str) -> float:
    """How far into a line its word is said, 0 to 1."""
    from bie.brain import sawaal
    line, said = sawaal._plain(text), sawaal._plain(word)
    at = line.find(said) if said else -1
    return round(at / max(1, len(line)), 3) if at >= 0 else 0.0


def scenes(film: str, title: str, lines: list, tags: dict, got: dict) -> dict:
    """One film's measuring lines for the page: its worlds, and each line's changes and marks on their words."""
    from bie.brain import soch_badal, vastu
    worlds = {name: vastu.things(spec) for name, spec in got["karo"]["duniya"].items()}
    start = {name: vastu.for_player(spec) for name, spec in got["karo"]["duniya"].items()}
    why, out = {int(k): v for k, v in got["baaki"].items()}, []
    for row in tags["lines"]:
        n, name = int(row["n"]), row["duniya"]
        if name not in worlds:
            continue
        world, text, moves, marks, put = worlds[name], lines[n - 1], [], [], []
        entries = sorted(got["karo"]["lines"].get(str(n)) or [], key=lambda e: when(text, e.get("shabd")))       # as they happen, the words in their order
        def touches(e, naam):
            """Whether a change moves the thing a sign stands on: itself, what it stands on, or what it is tied to."""
            thing = world.get(naam) or {"par": "", "jod": {}}
            return e.get("badlo") in {naam, thing["par"]} | {q[0] for x in thing["jod"].values() for q in x["refs"]}
        moving = [e for e in entries if e.get("badlo") and e.get("maan")]
        for e in entries:
            at = when(text, e.get("shabd"))
            for m in [m for m in moving if when(text, m.get("shabd")) <= at and not m.get("_done")]:
                m["_done"] = True
                vastu.change(world, m["badlo"], m["maan"])
                moves.append({"thing": m["badlo"], "maan": m["maan"], "at": when(text, m.get("shabd")), **({"kshan": m["kshan"]} if "kshan" in m else {})})
            if e in moving:
                continue
            if e.get("bada"):
                marks.append({"kind": "bada", "words": e["bada"], "x": 50, "y": 4.6 + 5 * sum(m.get("kind") == "bada" for m in marks), "at": at})      # a second one stands under the first
                continue
            if e.get("soch"):
                box, mid = soch_badal.jagah(e["soch"], lambda w, h, tries: vastu.free_place(world, w, h, tries, [q[:4] for q in put if q[4] > at]))
                marks.append({"kind": "soch", "words": e["soch"], "x": mid[0], "y": round(mid[1] * vastu.HIGH / 100 + 0.7, 2), "box": [box[0][0], round(box[0][1] * vastu.HIGH / 100, 2), box[1][0], round(box[1][1] * vastu.HIGH / 100, 2)], "at": at})
                continue
            if e.get("soch_toot"):
                continue
            named = str(e.get("chamke") or e.get("kaato") or e.get("par") or "")
            naam, _ = vastu.named(world, named)
            later = [when(text, m.get("shabd")) for m in moving if not m.get("_done") and touches(m, naam)]
            if later and not e.get("chamke") and not e.get("hate"):              # a sign that stays waits for the last move of what it stands on
                at = max(later)
                for m in [m for m in moving if when(text, m.get("shabd")) <= at and not m.get("_done")]:
                    m["_done"] = True
                    vastu.change(world, m["badlo"], m["maan"])
                    moves.append({"thing": m["badlo"], "maan": m["maan"], "at": when(text, m.get("shabd")), **({"kshan": m["kshan"]} if "kshan" in m else {})})
            place = vastu.spot(world, named)
            if not place:
                continue
            if e.get("likho"):
                wide, high = vastu.lambai(e["likho"]) * 2.4 + 0.6, 2.7
                side = -1 if re.search(r":\s*(?:shuru|pehla)$", named) else 1 if re.search(r":\s*(?:sira|doosra)$", named) else 0
                place = [min(max(place[0] + side * (wide / 2 - 1), wide / 2 + 1), 99 - wide / 2), place[1]]      # an end's words run outward from it
                me = vastu.kshetra_ke_shabd(world, named, wide, high)
                x, y = vastu.free_place(world, wide, high, me + [[place[0], place[1] - 8], [place[0], place[1] + 8], [place[0] + 14, place[1]]], [q[:4] for q in put if q[4] > at], andar=bool(me))
                put.append((x - wide / 2, y * vastu.HIGH / 100 - high / 2, x + wide / 2, y * vastu.HIGH / 100 + high / 2, when(text, e["hate"]) if e.get("hate") else 9))
                marks.append(dict({"kind": "likho", "words": e["likho"], "x": x, "y": round(y * vastu.HIGH / 100 + 0.8, 2), "at": at}, **({"tak": max(when(text, e["hate"]), at + 0.05)} if e.get("hate") else {})))      # it goes on that word
            else:                                          # a ring is a flash: it goes when what it is on begins to move
                marks.append(dict({"kind": "kaato" if e.get("kaato") else "chamke", "x": place[0], "y": round(place[1] * vastu.HIGH / 100, 2), "at": at}, **({"tak": min(later)} if later else {})))
        for m in moving:
            m.pop("_done", None)
        out.append({"n": n, "text": text, "duniya": name, "ms": round(max(2.4, A_WORD * len(text.split())) * 1000), "badlo": moves, "nishaan": marks, "why": why.get(n) or []})
    return {"film": film, "title": title, "duniya": start, "lines": out}


def jeevit(film: str, title: str, got: dict, tasveer: str) -> dict:
    """A run of flows on one of BIE's pictures (``dhaara_drishya.drishya``) as a film for this page; ``tasveer``: the picture as a data: address."""
    from bie.brain import vastu
    name = str(got.get("tasveer") or film)
    return {"film": film, "title": title, "duniya": {name: vastu.for_player({"cheezein": got["cheezein"]})}, "tasveer": {name: tasveer},
            "lines": [{"n": i, "text": k["bol"], "duniya": name, "ms": k["ms"], "badlo": [dict(b, at=0) for b in k["badlo"]], "nishaan": [], "why": []} for i, k in enumerate(got["kadam"], 1)]}


def page(films: list, title: str = "Kachcha film", note: str = "", hisse: dict | None = None) -> str:
    """The whole page, with everything it needs in it; ``hisse``: {a part cut from a picture: its data: address} (``jaal.dhakka``)."""
    from bie.brain import vastu
    ids = sorted({x["card"] for f in films for w in f["duniya"].values() for x in w})
    data = json.dumps({"vastu": vastu.cards_of(ids), "films": films, "note": note, "hisse": hisse or {}}, ensure_ascii=False).replace("<", "\\u003c")
    return PAGE.replace("@@TITLE@@", title).replace("@@HIGH@@", str(vastu.HIGH)).replace("@@CODE@@", player_code()).replace("@@DATA@@", data)


PAGE = r"""<title>@@TITLE@@</title><meta name="claude:viewport-fit-sides" content="cover">
<style>
/* VOICE work  IDEA a projectionist's test reel: the picture, its line, and a strip of frames with the bad ones marked
   PICTURE the film itself, as large as the screen lets it  COLOUR night blue ground, chalk white, gold, red for what is left
   TYPE system sans, heavy  LAYOUT picture on top, line under it, strip and buttons at the foot */
:root{--g:#0b1a28;--p:#13293c;--t:#f5f2ea;--s:#a9bccb;--l:#2a465c;--go:#f2c75c;--no:#ff8d7c;--ok:#77d98a}
*{box-sizing:border-box}html,body{height:100%}body{margin:0;background:var(--g);color:var(--t);font:500 17px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;display:flex;flex-direction:column;
padding-left:max(12px,env(safe-area-inset-left,0px));padding-right:max(12px,env(safe-area-inset-right,0px))}
header{display:flex;gap:10px;align-items:center;padding:8px 0;flex-wrap:wrap}h1{font-size:19px;margin:0;font-weight:750;line-height:1.2}select,button{font:inherit;font-weight:650;color:var(--t);background:var(--p);border:1px solid var(--l);border-radius:9px;min-height:44px;padding:0 14px;max-width:100%}
header select{margin-left:auto}main{flex:1 1 0;min-height:120px;display:flex;align-items:center;justify-content:center;overflow:hidden}
#pic{flex:none;background:radial-gradient(ellipse at 50% 42%,#1b3f5a,#0a1826 78%);border-radius:10px;overflow:hidden;position:relative}
#pic svg{width:100%;height:100%;display:block;font-family:Figtree,system-ui,sans-serif;font-weight:750}.vtx{paint-order:stroke;stroke-width:.28px}
#line{min-height:62px;padding:8px 0 2px;text-align:center;font-size:clamp(16px,2.1vw,21px);max-width:1100px;margin:0 auto;width:100%}#line b{color:var(--go)}
#why{color:var(--no);font-size:15px;text-align:center;min-height:22px;max-width:1100px;margin:0 auto 4px;width:100%}
#strip{display:flex;gap:4px;flex-wrap:wrap;justify-content:center;flex:none;max-height:26vh;overflow-y:auto;padding:4px 0}#strip button{min-height:34px;min-width:38px;padding:0 6px;font-size:14px;border-radius:7px}#strip .no{color:var(--no);border-style:dashed}#strip .now{background:var(--go);color:#14202b;border-color:var(--go)}
footer{display:flex;gap:8px;justify-content:center;align-items:center;padding:4px 0 max(10px,env(safe-area-inset-bottom,0px));flex-wrap:wrap}footer small{color:var(--s);font-size:14px;flex-basis:100%;text-align:center}
@media (max-height:520px) and (min-width:640px){body{display:grid;grid-template-columns:minmax(0,1fr) 250px;grid-template-rows:auto 1fr auto auto auto;column-gap:14px}main{grid-row:1/-1;height:100%}
header,#line,#why,#strip,footer{grid-column:2}#line{text-align:left;font-size:16px;overflow-y:auto;min-height:0}#why{text-align:left;font-size:14px}#strip{flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start}footer small{display:none}h1{display:none}header select{margin:0}footer button{padding:0 10px}}
#script{display:none;flex:1 1 0;min-height:0;overflow-y:auto;margin:6px 0;padding:0;list-style:none;border-top:1px solid var(--l)}#script button{display:flex;gap:10px;width:100%;text-align:left;font-weight:500;font-size:15.5px;line-height:1.4;padding:9px 6px;border:0;border-bottom:1px solid var(--l);border-radius:0;background:none}
#script i{font-style:normal;font-weight:750;min-width:2.6em;color:var(--ok)}#script .no i{color:var(--no)}#script .now{background:var(--p);color:var(--go)}
@media (max-width:639px){#strip{display:none}#script{display:block}main{flex:0 0 auto}#line{min-height:56px}}
button:focus-visible,select:focus-visible{outline:3px solid var(--go);outline-offset:2px}.mark{transition:opacity .35s}
</style>
<header><h1>@@TITLE@@</h1><select id="which" aria-label="Kaunsa hissa"></select></header>
<main><div id="pic"><svg id="wsvg" viewBox="0 0 100 @@HIGH@@" role="img" aria-label="film"><defs></defs></svg></div></main>
<div id="line" aria-live="polite"></div><div id="why"></div><div id="strip"></div><ol id="script"></ol>
<footer><button id="prev">Pichhli</button><button id="play">Chalao</button><button id="next">Agli</button><small id="note"></small></footer>
<script type="application/json" id="data">@@DATA@@</script>
<script>
const F=JSON.parse(document.getElementById('data').textContent),$=i=>document.getElementById(i),wsvg=$('wsvg'),NS='http://www.w3.org/2000/svg';window.HISSE=F.hisse||{};
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches,ease=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,dreamEvent=()=>{};let si=0;F.shots=[];
function sv(t,a,p){const e=document.createElementNS(NS,t);for(const k in a||{})e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e;}
function mixHex(a,b,u){const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),A=h(a),B=h(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*u).toString(16).padStart(2,'0')).join('');}
@@CODE@@
function fit(){const m=document.querySelector('main'),w=m.clientWidth,h=innerWidth<640?1e9:m.clientHeight,k=Math.min(w,h*16/9);$('pic').style.width=k+'px';$('pic').style.height=k*9/16+'px';}
addEventListener('resize',fit);
let fi=0,li=0,t0=0,playing=false,fired=0,marks=null,world='',still=0;
const film=()=>F.films[fi],line=()=>film().lines[li];
function clearMarks(){if(marks)marks.remove();marks=sv('g',{class:'marks'},wsvg);}
function mark(m){const g=sv('g',m.tak==null?{class:'mark',opacity:0}:{class:'mark',opacity:0,'data-tak':m.tak},marks);
  if(m.kind==='bada'||m.kind==='likho'){const t=sv('text',{x:m.x,y:m.y,'text-anchor':'middle','font-size':m.kind==='bada'?4:2.4,fill:m.kind==='bada'?'#f2c75c':'#ffe9a8',stroke:'rgba(6,14,24,.75)',class:'vtx'},g);t.textContent=m.words;}
  else if(m.kind==='soch'){const [x0,y0,x1,y1]=m.box;sv('ellipse',{cx:(x0+x1)/2,cy:(y0+y1)/2,rx:(x1-x0)/2*1.1,ry:(y1-y0)/2*1.15,fill:'rgba(255,255,255,.1)',stroke:'#cfd8e6','stroke-width':.35,'stroke-dasharray':'1.4 1'},g);const t=sv('text',{x:m.x,y:m.y,'text-anchor':'middle','font-size':2.1,'font-style':'italic',fill:'#dfe6f2',class:'vtx'},g);t.textContent=m.words;}
  else if(m.kind==='kaato')sv('path',{d:`M${m.x-3} ${m.y-3}L${m.x+3} ${m.y+3}M${m.x+3} ${m.y-3}L${m.x-3} ${m.y+3}`,stroke:'#ff6a55','stroke-width':.9,'stroke-linecap':'round',fill:'none'},g);
  else{sv('circle',{cx:m.x,cy:m.y,r:3.6,fill:'#f2c75c','fill-opacity':.16},g);sv('circle',{cx:m.x,cy:m.y,r:2.2,fill:'none',stroke:'#f2c75c','stroke-width':.42},g);}      // small enough to leave a point's name over it to be read
  requestAnimationFrame(()=>g.setAttribute('opacity',1));}
function build(){document.querySelectorAll('#wsvg .things').forEach(e=>e.remove());world=line().duniya;const pic=(film().tasveer||{})[world];$('pic').style.background=pic?`#0a1826 url(${pic}) center/100% 100%`:'';thingsBuild({vastu:film().duniya[world]});
  for(const l of film().lines.slice(0,li))if(l.duniya===world)for(const b of l.badlo)thingsSet(b,performance.now(),true);thingsStep(performance.now());}
function show(i,fresh){li=Math.max(0,Math.min(film().lines.length-1,i));if(fresh||line().duniya!==world)build();clearMarks();fired=0;still=0;t0=performance.now();
  const L=line();$('line').textContent='';const b=document.createElement('b');b.textContent=L.n+'. ';$('line').append(b,L.text);$('why').textContent=L.why.length?'Code ne nahi banayi: '+L.why[0]:'';
  [...$('strip').children].forEach((c,j)=>{c.classList.toggle('now',j===li);if(j===li)c.scrollIntoView({block:'nearest',inline:'nearest'});});
  [...$('script').children].forEach((c,j)=>{c.firstChild.classList.toggle('now',j===li);if(j===li)c.scrollIntoView({block:'nearest'});});fit();}
function strip(){$('strip').textContent='';film().lines.forEach((l,j)=>{const b=document.createElement('button');b.textContent=l.n;b.className=l.why.length?'no':'';b.onclick=()=>{play(false);show(j,true);};$('strip').appendChild(b);});
  $('script').textContent='';film().lines.forEach((l,j)=>{const b=document.createElement('button'),n=document.createElement('i'),t=document.createElement('span');n.textContent=l.n+(l.why.length?' ✗':' ✓');t.textContent=l.text;b.className=l.why.length?'no':'';b.append(n,t);
    b.onclick=()=>{play(false);show(j,true);};const li_=document.createElement('li');li_.appendChild(b);$('script').appendChild(li_);});fit();}
function play(on){playing=on;$('play').textContent=on?'Roko':'Chalao';}
$('prev').onclick=()=>{play(false);show(li-1,true);};$('next').onclick=()=>{play(false);show(li+1);};$('play').onclick=()=>{if(!playing&&li===film().lines.length-1)show(0,true);else if(!playing)show(li,true);play(!playing);};
$('which').onchange=e=>{fi=+e.target.value;li=0;strip();show(0,true);};
addEventListener('keydown',e=>{if(e.target.tagName==='SELECT')return;if(e.key==='ArrowRight')$('next').click();else if(e.key==='ArrowLeft')$('prev').click();else if(e.key===' '&&e.target.tagName!=='BUTTON'){e.preventDefault();$('play').click();}});
F.films.forEach((f,i)=>{const o=document.createElement('option');o.value=i;const done=f.lines.filter(l=>!l.why.length).length;o.textContent=`${f.title} · ${f.lines.length} mein ${done}`;$('which').appendChild(o);});
$('note').textContent=F.note;
function tick(){const now=performance.now(),L=line(),u=(now-t0)/L.ms,all=[...L.badlo.map(b=>({at:b.at,b})),...L.nishaan.map(m=>({at:Math.min(.92,m.at+.02),m}))].sort((a,b)=>a.at-b.at);
  while(fired<all.length&&all[fired].at*.85<=u&&(all[fired].b||now>=still)){const x=all[fired++];let ms=Math.max(700,Math.min(1800,L.ms*.35));if(x.b){const next=all.slice(fired).find(y=>y.b&&y.b.thing===x.b.thing&&Object.keys(y.b.maan).some(k=>k in x.b.maan));if(next)ms=Math.max(250,Math.min(ms,(next.at*.85-u)*L.ms));thingsSet(Object.assign({ms},x.b),now);still=now+ms;}else mark(x.m);}
  for(const g of marks.querySelectorAll('[data-tak]'))if(+g.dataset.tak*.85<=u){g.removeAttribute('data-tak');g.setAttribute('opacity',0);setTimeout(()=>g.remove(),350);}   // a sign waits till what it stands on has come to rest
  thingsStep(now);if(playing&&now-t0>L.ms+700&&fired>=all.length&&now>=still+500){if(li<film().lines.length-1)show(li+1);else play(false);}requestAnimationFrame(tick);}
fit();strip();show(0,true);requestAnimationFrame(tick);
</script>
"""


def read(base: str, name: str) -> dict:
    if base.startswith("https://"):
        with urllib.request.urlopen(f"{base.rstrip('/')}/{name}", timeout=60) as got:
            return json.loads(got.read().decode("utf-8"))
    return json.loads((Path(base) / name).read_text(encoding="utf-8"))


def films_of(chhaya: dict, drawn: dict, wanted: list = ()) -> list:
    """The films of a run that have measuring lines, each under its part's number ("2.2d"): a heading's parts share one title."""
    made = [scenes(f, re.sub(r"^h", "", f).replace("-", "."), chhaya[f]["lines"], chhaya[f]["tags"], drawn[f]) for f in wanted or drawn if drawn.get(f) and f in chhaya]
    return [f for f in made if f["lines"]]


def main(argv=None) -> int:
    ask = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ask.add_argument("--run", required=True)
    ask.add_argument("--out", required=True)
    ask.add_argument("--films", default="")
    args = ask.parse_args(argv)
    films = films_of(read(args.run, "chhaya.json")["films"], read(args.run, "soch-karo.json")["films"], [f.strip() for f in args.films.split(",") if f.strip()])
    if not films:
        raise SystemExit("this run holds no measuring lines written by code")
    Path(args.out).write_text(page(films), encoding="utf-8")
    print(json.dumps({f["film"]: [len(f["lines"]), sum(not l["why"] for l in f["lines"])] for f in films}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
