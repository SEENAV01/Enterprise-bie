"""One page for a heading: its films, game, notes and script, what BIE itself still finds wrong, what it cost, and a place
for Navin's verdict on each (register step 2.13; "Navin ek link kholta hai aur heading ka sab dekhta hai").

The parts are the runs' own pages, copied as they are; nothing is made or changed here and no AI is asked. The page goes
out as a small folder: ``index.html``, ``files.json`` (published name: source) and the parts beside it.

    python tools/heading_page.py 12.6 --runs runs --films vm-w12a-film-126a-brain-studio,... \\
        --game vm-w7-khel-126-brain-studio --notes vm-w7-book-126-brain-studio --cost naap.json --out page/
"""
from __future__ import annotations

import argparse
import html
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# a narrow tab on the left edge: at the top it lay over the game's own menu button and the film's name (24 December 2026)
BACK = ('<a href="../index.html" aria-label="Sab hisse par wapas" style="position:fixed;left:env(safe-area-inset-left,0px);top:50%;'
        'transform:translateY(-50%);z-index:99999;writing-mode:vertical-rl;font:600 13px/1 system-ui,sans-serif;padding:14px 7px;'
        'border-radius:0 10px 10px 0;background:rgba(10,20,24,.72);color:#fff;text-decoration:none">↑ Sab hisse</a>')


def _json(path: Path) -> dict:
    try:
        got = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return got if isinstance(got, dict) else {}


def _thumb(run: Path) -> str:
    """The film's picture that most of its lines stand on, small, as a data address; "" without one."""
    from PIL import Image
    film, best = _json(run / "film.json"), {}
    for shot in film.get("shots") or []:
        for pic in run.glob("pictures/*.jpg"):
            if pic.stem in json.dumps(shot.get("visual") or {}, ensure_ascii=False) or pic.stem == str(shot.get("picture") or ""):
                best[pic] = best.get(pic, 0) + len(shot.get("sentences") or [])
    pics = sorted(best, key=lambda p: -best[p]) or sorted(run.glob("pictures/*.jpg"), key=lambda p: -p.stat().st_size)
    if not pics:
        return ""
    import base64
    im = Image.open(pics[0]).convert("RGB")
    im.thumbnail((640, 360))
    out = io.BytesIO()
    im.save(out, "JPEG", quality=72)
    return "data:image/jpeg;base64," + base64.b64encode(out.getvalue()).decode()


def _with_back(page: str) -> str:
    """The part's page with one small link back to the heading's page."""
    at = re.search(r"<body[^>]*>", page)
    return page[:at.end()] + BACK + page[at.end():] if at else BACK + page


def film_row(run: Path) -> dict:
    """What the page says about one film: its lines, what BIE found, and whether BIE calls it ready."""
    from tools import film_again
    film, summary = _json(run / "film.json"), _json(run / "SUMMARY.json")
    lines = [str(s.get("roman") or "") for shot in film.get("shots") or [] for s in shot.get("sentences") or []]
    kinds: dict = {}
    for p in summary.get("problems") or []:
        k = film_again.kind(str(p))
        kinds[k] = kinds.get(k, 0) + 1
    look = summary.get("for_navin") or {}
    places = list(dict.fromkeys(str(shot.get("place") or shot.get("name") or "").strip() for shot in film.get("shots") or []))
    return {"id": str(summary.get("film") or run.name), "lines": lines, "kinds": sorted(kinds.items(), key=lambda x: -x[1]),
            "places": [x for x in places if x], "unshown": look.get("unshown"), "ready": bool(look.get("ready")), "thumb": _thumb(run)}


def gather(runs: Path, films: list, game: str = "", notes: str = "") -> tuple:
    """(the rows of the page, {published name: page}) of a heading's runs; a run without its page is refused."""
    rows, pages = [], {}
    for n, name in enumerate(films):
        run = runs / name
        page = run / "film.html"
        if not page.is_file():
            raise SystemExit(f"{name}: no film.html")
        row = film_row(run)
        part = re.search(r"([a-z])$", row["id"])
        row.update(kind="film", name=f"Film {part.group(1) if part else n + 1}", href=f"parts/film-{part.group(1) if part else n + 1}.html")
        pages[row["href"]] = _with_back(page.read_text(encoding="utf-8"))
        rows.append(row)
    for name, file, kind, label in ((game, "KHEL.html", "khel", "Khel"), (notes, "BOOK.html", "notes", "Living Book notes")):
        if name:
            page = runs / name / file
            if not page.is_file():
                raise SystemExit(f"{name}: no {file}")
            rows.append({"kind": kind, "id": kind, "name": label, "href": f"parts/{kind}.html", "lines": [], "kinds": []})
            pages[f"parts/{kind}.html"] = _with_back(page.read_text(encoding="utf-8"))
    return rows, pages


def index(heading: str, title: str, rows: list, cost: dict | None = None, note: str = "") -> str:
    """The heading's page. Every word that comes from a run is written as text."""
    e = html.escape
    cards = []
    for r in rows:
        said = {"film": f"{len(r['lines'])} line", "khel": "Game", "notes": "Notes"}[r["kind"]]
        found = ""
        if r["kind"] == "film":
            total = sum(n for _, n in r["kinds"])
            found = f'<p class="p">{e(" → ".join(r["places"][:6]))}</p>' if r.get("places") else ""
            found += (f'<p class="f">BIE ki apni jaanch: {total} kami baaki'
                     + (f", {r['unshown']} line ka drishya nahi" if r.get("unshown") else "") + ".</p>")
            if r["kinds"]:
                found += "<ul>" + "".join(f"<li>{e(k)}: {n}</li>" for k, n in r["kinds"][:4]) + "</ul>"
            found += ("<details><summary>Is film ki lines</summary><ol>" + "".join(f"<li>{e(x)}</li>" for x in r["lines"]) + "</ol></details>")
        pic = f'<img src="{r["thumb"]}" alt="">' if r.get("thumb") else '<span class="blank"></span>'
        cards.append(f'<article data-id="{e(r["id"], True)}"><a class="open" href="{e(r["href"], True)}">{pic}<b>{e(r["name"])}</b>'
                     f'<span>{e(said)}</span></a><div>{found}<div class="v" hidden><button type="button" data-v="paas">Paas</button>'
                     f'<button type="button" data-v="theek-karo">Theek karo</button><textarea rows="2" aria-label="{e(r["name"], True)} par baat" '
                     f'placeholder="Kya theek karna hai? (line number bhi chalega)"></textarea><p class="s" role="status"></p></div></div></article>')
    money = ""
    if cost:
        spent, goal = cost.get("output") or {}, cost.get("goal") or {}
        money = (f'<p>Kharcha: hafte ka {spent.get("week_percent") or 0:.1f} % aur machine ke {round(spent.get("clock") or spent.get("minutes") or 0)} minute. '
                 f'Lakshya: {goal.get("week_percent") or 0:.2f} % aur {round(goal.get("minutes") or 0)} minute.</p>')
    return PAGE.replace("__H__", e(heading)).replace("__T__", e(title)).replace("__NOTE__", f"<p>{e(note)}</p>" if note else "")\
        .replace("__COST__", money).replace("__CARDS__", "\n".join(cards))


PAGE = '''<title>Heading __H__</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700&family=Mukta:wght@400;600&display=swap">
<style>
/* VOICE  work: a review desk for one heading
   IDEA   a contact sheet: every part as its own frame, the verdict written under it
   PICTURE the films' own pictures, large
   COLOUR plain ground, ink, deep teal for what can be opened, green and red only for the verdict
   TYPE   Baloo 2 for names, Mukta for sentences
   LAYOUT two frames a row on a tablet, one on a phone */
:root{--page:#fbfaf5;--ink:#17282b;--soft:#4c6165;--line:#d8d6cb;--card:#fff;--wall:#0d5a5e;--on:#f3fffd;--ok:#1b7f45;--no:#b3261e;color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--page:#0f1b1e;--ink:#eef4f1;--soft:#a9bcbd;--line:#2d4549;--card:#17282c;--wall:#136a6e;--ok:#3aa869;--no:#d9584e;color-scheme:dark}}
:root[data-theme="dark"]{--page:#0f1b1e;--ink:#eef4f1;--soft:#a9bcbd;--line:#2d4549;--card:#17282c;--wall:#136a6e;--ok:#3aa869;--no:#d9584e;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--page);color:var(--ink);font:400 16px/1.5 Mukta,system-ui,sans-serif;padding:18px max(3vw,16px,env(safe-area-inset-right,0px)) 48px max(3vw,16px,env(safe-area-inset-left,0px))}
.in{max-width:1240px;margin:auto}
h1{font:700 clamp(26px,3.6vw,40px)/1.1 "Baloo 2",Mukta,sans-serif;margin:0 0 6px}
.top p{margin:0 0 4px;color:var(--soft);max-width:75ch}
.sheet{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,420px),1fr));gap:22px;margin-top:18px}
article{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;min-width:0}
article>div{padding:10px 14px 14px}
.open{display:grid;grid-template-columns:1fr auto;align-items:baseline;gap:2px 12px;padding-bottom:10px;color:var(--on);background:var(--wall);text-decoration:none}
.open img,.open .blank{grid-column:1/-1;display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:linear-gradient(160deg,var(--wall),#0a3336)}
.open b{font:700 20px/1.2 "Baloo 2",Mukta,sans-serif;padding:8px 0 0 14px}.open span{padding-right:14px}.open .blank{padding:0;aspect-ratio:16/5}
.open:focus-visible,button:focus-visible,textarea:focus-visible,summary:focus-visible{outline:3px solid var(--wall);outline-offset:2px}
.p{margin:0 0 6px;font-weight:600}.f{margin:0}ul,ol{margin:4px 0 8px;padding-left:22px;color:var(--soft)}ol{color:var(--ink)}
summary{cursor:pointer;padding:6px 0;font-weight:600}
.v{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}
button{appearance:none;cursor:pointer;min-height:44px;border-radius:12px;border:1.5px solid var(--line);background:transparent;color:var(--ink);font:600 16px/1.2 Mukta,sans-serif}
button[data-v=paas][aria-pressed=true]{background:var(--ok);border-color:var(--ok);color:#fff}
button[data-v=theek-karo][aria-pressed=true]{background:var(--no);border-color:var(--no);color:#fff}
textarea{grid-column:1/-1;font:400 16px/1.4 Mukta,sans-serif;padding:8px 10px;border-radius:12px;border:1.5px solid var(--line);background:var(--page);color:var(--ink);resize:vertical;width:100%}
.s{grid-column:1/-1;margin:0;color:var(--soft);font-size:14px;min-height:1.4em}
</style>
<div class="in"><div class="top"><h1>__H__ · __T__</h1>__NOTE____COST__</div><div class="sheet">
__CARDS__
</div></div>
<script>
(async function(){
  // Navin's verdict on each part: one row a part, kept with the page, read by Claude
  let db=null;try{db=await (window.claude&&window.claude.use?window.claude.use('db'):null);}catch(e){}
  if(!db)return;
  document.querySelectorAll('article').forEach(a=>{
    const id=a.dataset.id.replace(/[^A-Za-z0-9-]/g,'-'),box=a.querySelector('.v'),note=box.querySelector('textarea'),st=box.querySelector('.s'),bs=[...box.querySelectorAll('button')],doc=db.doc('verdicts/'+id);
    let now=null,busy=false,again=false,timer=0;
    const show=d=>{now=d||null;bs.forEach(b=>b.setAttribute('aria-pressed',String(!!d&&d.faisla===b.dataset.v)));if(d&&document.activeElement!==note)note.value=d.baat||'';};
    const save=async()=>{if(busy){again=true;return;}busy=true;st.textContent='Likh raha hoon…';
      try{const t=new Date();await doc.set({faisla:(now&&now.faisla)||'',baat:note.value.trim().slice(0,4000),kab:t.toISOString()});st.textContent='Likh liya';}
      catch(e){st.textContent='Nahi likha gaya. Dobara dabaiye, ya chat mein bata dijiye.';}
      busy=false;if(again){again=false;save();}};
    bs.forEach(b=>b.onclick=()=>{const v=b.dataset.v;now=Object.assign({},now,{faisla:now&&now.faisla===v?'':v});bs.forEach(x=>x.setAttribute('aria-pressed',String(x.dataset.v===now.faisla)));save();});
    note.oninput=()=>{clearTimeout(timer);timer=setTimeout(save,900);};
    doc.onSnapshot(s=>{if(!busy)show(s.exists?Object.assign({},s.data()):null);box.hidden=false;},()=>{});
  });
})();
</script>
'''


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("heading")
    p.add_argument("--runs", required=True, help="the folder of run folders")
    p.add_argument("--films", default="", help="the film runs, in order, with commas")
    p.add_argument("--game", default="")
    p.add_argument("--notes", default="")
    p.add_argument("--title", default="")
    p.add_argument("--note", default="", help="one line at the top, in Navin's language")
    p.add_argument("--cost", default="", help="tools/naap.py's --json file")
    p.add_argument("--out", required=True)
    a = p.parse_args(argv)
    runs, films = Path(a.runs), [x.strip() for x in a.films.split(",") if x.strip()]
    rows, pages = gather(runs, films, a.game, a.notes)
    if not rows:
        raise SystemExit("nothing to show: give --films, --game or --notes")
    cost = None
    if a.cost:
        cost = next((m for m in json.loads(Path(a.cost).read_text(encoding="utf-8")) if m.get("heading") == a.heading), None)
    out = Path(a.out)
    (out / "parts").mkdir(parents=True, exist_ok=True)
    title = a.title or next((str(_json(runs / f / "film.json").get("title") or "") for f in films), "") or a.heading
    (out / "index.html").write_text(index(a.heading, title, rows, cost, a.note), encoding="utf-8")
    for name, page in pages.items():
        (out / name).write_text(page, encoding="utf-8")
    (out / "files.json").write_text(json.dumps({n: n for n in pages}, indent=1), encoding="utf-8")
    print(f"{out}/index.html: {len(rows)} parts, {sum(len(p) for p in pages.values()) / 1e6:.1f} MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
