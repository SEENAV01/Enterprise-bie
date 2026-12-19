"""BIE's play-tester for a section's game page (bie.khel/1): plays every round and the challenge in a real browser with
real mouse drags and taps, the way a learner would, and writes what happened.

    python -B tools/khel_play.py GAME.html --form khel.json --out DIR [--size 844x390] [--wrong] [--shots]

The right answers come from the form itself (a drag's ``right``, the ``ok`` options, an arrow's or gate's ``right``, a
basket's ``need``, the challenge's ``items`` order and ``a``). ``--wrong`` first answers each question wrongly once (a
wrong thing, place, option or pad the form gives a reason for), to walk the help ladder. ``--shots`` saves a picture of
every question as it is first asked, of each wrong try, and of each round's end, for the review step.

A question played as a mechanism (its ``as``: a sling, a launcher, a catch, a balance, a switch) is played with that
mechanism's own gestures: the sling pulled back so it lands on the right place, the launcher aimed and fired, the right
floating things tapped, the right number of each put on the scale, the switch's track tapped. ``--parallel`` plays the
rounds and the challenge at once, each in its own browser, and writes one report.

``report.json`` holds, per round, the ladder each question was answered on (``Khel.run.res``), the questions that got
stuck, the challenge's misses, the page's console errors, and the seconds each round took. A game passes when every
round ends, nothing is stuck and the console is clean (exit code 0). With ``--shots`` it also holds what the screen's eye
found on the shots (``eye``: words covering words of another block, words cut by the screen's edge, words that stand out
too little from their ground), as advice for the review, never part of the pass.
"""
from __future__ import annotations

import argparse
import functools
import http.server
import json
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

STUCK_TRIES = 6


def answers(form: dict, rnd=None) -> dict:
    """{question key: (right action, [wrong actions])} from the form's beats, for round ``rnd`` (a question can be played
    with another mechanism in each round: its ``as_by_round``)."""
    out = {}
    for b in form.get("beats") or []:
        style = (b.get("as_by_round") or {}).get(str(rnd)) or b.get("as")
        b = dict(b, **{"as": style}) if style else {k: v for k, v in b.items() if k != "as"}
        kind, key = b.get("ask"), b.get("key")
        if kind == "choose" and style in ("sling", "launcher", "conveyor") and b.get("right"):
            kind = "drag"                                # a choose question played as a delivery: its things are its options
        if kind == "multi" and style == "sachjhooth" and key:      # every statement marked: the true ones true
            opts = b.get("options") or []
            bad = [o.get("id") for o in opts if not o.get("ok")]
            out[key] = ([("sjm", [o.get("id") for o in opts if o.get("ok")])], [[("sjbad", bad[0])]] if bad else [])
            continue
        if kind == "multi" and style == "catch" and key:           # a tick question caught as things float past
            act = [("catch", list(b.get("need") or []))]
            decoy = next(iter(b.get("decoys") or {}), None)
            out[key] = (act, [[("catch", [decoy], True)]] if decoy else [])
            continue
        if kind == "choose" and style == "sachjhooth" and key:
            opts = b.get("options") or []
            ok = next((o.get("id") for o in opts if o.get("ok")), None)
            bad = [o.get("id") for o in opts if not o.get("ok")]
            out[key] = ([("sj", ok, bad[:2])], [[("sjbad", bad[0])]] if bad else [])
            continue
        if not kind or not key:
            continue
        wrong = []
        if kind == "drag":
            right = [("drag", it, tg) for it, tg in b.get("right") or []][:1]   # more pairs are other right answers
            ok_items = {it for it, _ in b.get("right") or []}
            for k in b.get("wrong") or {}:           # the player's keys: "thing@place", "thing", "@place", "*"
                if k == "*" or k.endswith("@*"):          # the reason for any other place: no place of its own to try
                    continue
                it, _, tg = k.partition("@")
                if tg and right:
                    wrong.append([("drag", it or right[0][1], tg)])
                elif k in (b.get("tray") or []) and k not in ok_items and right:
                    wrong.append([("drag", k, right[0][2])])
            if not wrong and "*" in (b.get("wrong") or {}) and right:   # any other place on the picture
                other = [p for p, v in ((form.get("world") or {}).get("places") or {}).items()
                         if not v.get("hidden") and p not in {tg for _, tg in b.get("right") or []} | {b.get("focus")}]
                if other:
                    wrong.append([("drag", right[0][1], other[0])])
            act = right
            if b.get("as") in ("sling", "launcher"):          # the same answers, shot instead of dragged
                tray = bool(b.get("tray"))
                act = [(b["as"], it, tg, tray) for _, it, tg in act]
                wrong = [[(b["as"], it, tg, tray) for _, it, tg in w] for w in wrong]
            if b.get("as") == "conveyor":                     # the right thing tapped on the belt
                act = [("conveyor", it) for _, it, _ in act]
                wrong = [[("conveyor", k)] for k in (b.get("tray") or []) if k in (b.get("wrong") or {})][:1]
        elif kind in ("choose", "predict"):
            opts = b.get("options") or []
            act = [("opt", next((o.get("id") for o in opts if o.get("ok")), None))]
            wrong = [[("opt", o.get("id"))] for o in opts if not o.get("ok")][:1]
        elif kind == "multi":
            opts = b.get("options") or []
            oks = [o.get("id") for o in opts if o.get("ok")]
            bad = [o.get("id") for o in opts if not o.get("ok")]
            act = [("multi", oks)]
            wrong = [[("multi", oks[:1] + bad[:1])]] if bad else []
        elif kind == "arrow":
            r = b.get("right") or [None, None]
            act = [("pads", r[0], r[1])]
            wrong = [[("pads", r[1], r[0])]]
        elif kind == "gate":
            act = [("gate", b.get("right"))]
            wrong = [[("gate", p)] for p in (b.get("wrong") or {})][:1]
        elif kind == "basket" and b.get("as") == "catch":
            act = [("catch", list(b.get("need") or []))]
            decoy = next(iter(b.get("decoys") or {}), None)
            wrong = [[("catch", [decoy], True)]] if decoy else []
        elif kind == "basket" and b.get("as") == "balance":
            act = [("balance", dict(b.get("need_n") or {}))]
            decoy = next(iter(b.get("decoys") or {}), None)
            wrong = [[("balance", {decoy: 1}, True)]] if decoy else [[("balance", {})]]
        elif kind == "basket":
            act = [("basket", list(b.get("need") or []), b.get("at"))]
            decoy = next(iter(b.get("decoys") or {}), None)
            wrong = [[("drag", decoy, b.get("at"))]] if decoy else []          # one decoy dropped: one miss
        else:
            continue
        out[key] = (act, wrong[:1])
    return out


# what the screen's eye needs from each shot (the film's look does the same, tools/film_look.py; the Visual Communication
# Design course, 16 December 2026): every line of text the learner can see, as the browser lays it out: [text, x, y, w,
# h, its letters' colour, how opaque it is, the block it belongs to, what lies over its middle] (the lines of one
# paragraph share a block, and a chip's words are their own)
WORDS_JS = r"""() => { const out = [], blocks = new Map();
  const seen = e => { let o = 1; for (let x = e; x && x !== document.documentElement; x = x.parentElement) {
      const cs = getComputedStyle(x); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; o *= +cs.opacity; }
    return o; };
  const block = e => { let x = e; while (x.parentElement && getComputedStyle(x).display.startsWith('inline')) x = x.parentElement;
    if (!blocks.has(x)) blocks.set(x, blocks.size); return blocks.get(x); };
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n = walk.nextNode(); n; n = walk.nextNode()) {
    const t = n.textContent.replace(/\s+/g, ' ').trim(), e = n.parentElement;
    if (t.length < 2 || !e || e.closest('script,style,noscript,title')) continue;
    const o = seen(e); if (o < .5) continue;
    const cs = getComputedStyle(e), ink = e instanceof SVGElement ? cs.fill : cs.color, g = block(e);
    const r = document.createRange(); r.selectNodeContents(n);
    for (const b of r.getClientRects()) { if (b.width < 2 || b.height < 2) continue;
      // under an opaque card or panel (a round's end card over the world), the word is hidden on purpose: 1; under
      // something see-through (another word's text), 2; seen at its middle, 0
      const top = document.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2); let under = 0;
      if (top && !(e.contains(top) || top.contains(e))) { under = 2;
        for (let x = top; x && !x.contains(e); x = x.parentElement) { const c = getComputedStyle(x);
          const v = (c.backgroundColor.match(/[\d.]+/g) || []).map(Number), a = v.length > 3 ? v[3] : (v.length ? 1 : 0);
          if (a >= .8 || c.backgroundImage !== 'none') { under = 1; break; } } }
      out.push([t.slice(0, 40), Math.round(b.left), Math.round(b.top), Math.round(b.width), Math.round(b.height), ink,
                Math.round(o * 100) / 100, g, under]); } }
  return out; }"""
EYE_OPAQUE = 0.95      # a word is judged for its contrast only when fully shown (a shot can catch a card fading in)

# what the eye needs of the game's things in each shot (18-19 December 2026, Navin's goal: the game's AI review, 16.5 M of
# a game's 25 M tokens, is to give way to code wherever code is shown to catch as much; his rule of 15 December keeps the
# review until then). Of the 52 faults the reviews of kh1-kh6 fixed, most were one thing hiding another: a bubble over a
# face or a name, a molecule on a name chip, a chip on another thing's face, a pad or a badge cut by the screen's edge,
# a view that left blank paper. Each thing the learner must see, as [kind, owner, x, y, w, h], in screen pixels:
# face (a talking thing's face, owner its name), chip (a place's name), pad, tile (a tray's or a basket's molecule),
# item, bead, carrier; and what can hide them: bubble, panel, tray, basket, card, hud (the top bar's own parts), mthing (a
# molecule floating to be picked). "picture": the world picture's box; "text": every visible text that looks like
# markup (a molecule's formula once wrote itself inside an attribute and showed `" style="...` in a bubble, kh6).
SCENE_JS = r"""() => { const out = {things: [], picture: null, text: []};
  const shown = e => { for (let x = e; x && x !== document.documentElement; x = x.parentElement) {
      const cs = getComputedStyle(x); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < .5) return false; }
    return true; };
  const add = (kind, owner, e) => { if (!e || !shown(e)) return; const r = e.getBoundingClientRect();
    if (r.width < 3 || r.height < 3) return;
    out.things.push([kind, String(owner || '').slice(0, 40), Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]); };
  document.querySelectorAll('g.cface').forEach(e => add('face', e.getAttribute('data-who'), e));
  document.querySelectorAll('#kLabels [data-l]').forEach(e => add('chip', e.getAttribute('data-l'), e));
  document.querySelectorAll('#kPads > *').forEach((e, i) => add('pad', e.getAttribute('data-pad') || e.textContent.trim() || i, e));
  document.querySelectorAll('#kItems > [data-item]').forEach(e => add('item', e.getAttribute('data-item'), e));
  document.querySelectorAll('#kBeads > g').forEach((e, i) => add('bead', i, e));
  document.querySelectorAll('#kCarriers [data-carrier]').forEach(e => add('carrier', e.getAttribute('data-carrier'), e));
  document.querySelectorAll('.tile').forEach(e => add('tile', e.getAttribute('data-item'), e));
  for (const [sel, kind] of [['.bubble', 'bubble'], ['.panel', 'panel'], ['.tray', 'tray'], ['.basket', 'basket'],
                             ['.card', 'card'], ['.mthing', 'mthing'], ['#hud > *', 'hud']])
    document.querySelectorAll(sel).forEach(e => add(kind, e.className && e.className.baseVal === undefined ? e.className : '', e));
  out.talk = [...document.querySelectorAll('.bubble, .panel, .card, .tray, .basket, #screen p, #screen button')]
    .filter(shown).map(e => e.textContent.replace(/\s+/g, ' ').trim()).join(' | ').slice(0, 2000);
  out.speakers = [...document.querySelectorAll('.bubble .who, .panel .who')].filter(shown).map(e => e.textContent.trim());
  const pic = document.querySelector('#world svg image[width="1600"]');
  if (pic && shown(pic)) { const r = pic.getBoundingClientRect(); out.picture = [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]; }
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n = walk.nextNode(); n; n = walk.nextNode()) { const t = n.textContent; const e = n.parentElement;
    if (!e || e.closest('script,style,noscript,title') || !shown(e)) continue;
    if (/[a-z-]+="[^"]*"|\bstyle=|\bdata-[a-z]+=|<\/?[a-z]+[\s>]|&(lt|gt|quot|amp);/i.test(t)) out.text.push(t.trim().slice(0, 80)); }
  return out; }"""
# the eye's numbers, set on the passed game kh6 (its final play reads clean) and on its mutated copies
# (tools/khel_eye_test.py)
COVER_FACE = 0.35      # a face this much under one other thing is hidden (a bubble, a molecule, a chip, a panel)
COVER_CHIP = 0.30      # a name chip this much under one other thing cannot be read
COVERS = ("bubble", "panel", "tray", "basket", "mthing", "hud", "bead", "item", "tile", "chip", "pad")
PAPER = 0.20           # blank paper (no picture and no panel or card over it) on more than this share of the screen


def _said(talk: str, names) -> bool:
    words = talk.casefold()
    return any(n and len(n) > 1 and re.search(r"(?<![\w])" + re.escape(n.casefold()) + r"(?![\w])", words) for n in names)


def _shot(pg, path: Path, report: dict) -> None:
    """A picture of the screen for the review, and what the screen's eye needs from it (``WORDS_JS``, ``SCENE_JS``)."""
    pg.screenshot(path=str(path))
    report["shots"].append(path.name)
    try:
        report.setdefault("words", {})[path.name] = pg.evaluate(WORDS_JS)
    except Exception:                      # the eye is advice: a page it cannot read is still played and shot
        pass
    try:
        report.setdefault("scene", {})[path.name] = pg.evaluate(SCENE_JS)
    except Exception:
        pass


def _area(a) -> float:
    return max(0, a[2]) * max(0, a[3])


def _over(a, b) -> float:
    """How much of box a (x, y, w, h) box b covers, as a share of a."""
    w = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
    h = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    return (w * h) / _area(a) if w > 0 and h > 0 and _area(a) else 0.0


def names_of(form: dict) -> dict:
    """{owner key: the names the game says it by}: places, regions, the cast and the things (``form``)."""
    world = form.get("world") or {}
    out = {}
    for group in ("places", "regions"):
        for key, v in (world.get(group) or {}).items():
            out.setdefault(key, set()).update([v.get("name") or ""] + list(v.get("aliases") or []))
    for key, v in (form.get("cast") or {}).items():
        out.setdefault(key, set()).add((v or {}).get("name") or "")
    for key, v in (form.get("things") or {}).items():
        if isinstance(v, dict):
            out.setdefault(key, set()).update([v.get("name") or "", v.get("label") or "", v.get("formula") or ""])
    return {k: {n for n in v if n} for k, v in out.items()}


def must_see(scene: dict, names: dict) -> set:
    """The owners this shot is about: the ones its talk (bubbles, panels, the question, a tray) names, and its speakers."""
    talk = str(scene.get("talk") or "")
    said = {key for key, ns in names.items() if _said(talk, ns | {key})}
    speakers = {str(s).casefold() for s in scene.get("speakers") or []}
    said |= {key for key, ns in names.items() if {n.casefold() for n in ns} & speakers}
    return said


def _blank_paper(pic, covers, size, step: int = 8) -> float:
    """The share of the screen that shows neither the picture nor a panel or card over it (sampled on a grid)."""
    total = blank = 0
    for y in range(step // 2, size[1], step):
        for x in range(step // 2, size[0], step):
            total += 1
            inside = lambda b: b[0] <= x < b[0] + b[2] and b[1] <= y < b[1] + b[3]  # noqa: E731
            if not inside(pic) and not any(inside(c) for c in covers):
                blank += 1
    return blank / total if total else 0.0


def scene_faults(scene: dict, size=(844, 390), names: dict | None = None) -> list:
    """One shot's things hiding a thing the learner must see: [rule, what, by what] (``SCENE_JS``). A thing must be seen
    when the shot's talk names it or it speaks (``must_see``); a pad or a tile to answer with always."""
    out = []
    things = [t for t in scene.get("things") or [] if len(t) >= 6]
    about = must_see(scene, names or {}) if names is not None else None
    for a in things:
        kind, owner, box = a[0], a[1], a[2:6]
        if kind in ("face", "chip", "item") and about is not None and owner not in about:
            continue
        if kind not in ("face", "chip", "item", "pad", "tile"):
            continue
        x, y, w, h = box
        if kind in ("face", "chip", "pad") and (x < -1 or y < -1 or x + w > size[0] + 1 or y + h > size[1] + 1):
            out.append(["cut", f"{kind} {owner}", "the screen's edge"])
        limit = COVER_FACE if kind == "face" else COVER_CHIP
        for b in things:
            if b is a or b[0] not in COVERS:
                continue
            if b[0] == kind == "chip" or (b[0] in ("chip", "item") and b[1] == owner):
                continue                    # two chips are the words' own check; a thing's own name or body by its face is meant
            if kind in ("tile", "item") and b[0] in ("tile", "item", "tray", "basket", "mthing"):
                continue                    # a tray's molecules sit in their tray by design
            if kind == "pad" and b[0] in ("pad",):
                continue
            share = _over(box, b[2:6])
            if share >= limit:
                out.append(["hidden", f"{kind} {owner}", f"{b[0]} {b[1]}".strip()])
    pic = scene.get("picture")
    if pic and len(pic) == 4:
        blank = _blank_paper(pic, [t[2:6] for t in things if t[0] in ("panel", "card", "tray", "basket")], size)
        if blank > PAPER:
            out.append(["paper", f"{round(100 * blank)} % of the screen is blank paper", "the view"])
    for t in scene.get("text") or []:
        out.append(["markup", t, "text that shows code"])
    return out


def eye(out: Path, report: dict, size=(844, 390), form: dict | None = None) -> dict:
    """The screen's eye on the shots (advice for the review, never the game's pass): words that cover words of another
    block (``film_faults.covering_words``), words cut by the screen's edge, and words that stand out too little from
    what lies around their letters (``film_faults.word_contrast``, judged at the word's middle ratio over the shots it
    stands fully shown on)."""
    import film_faults
    from PIL import Image
    covering, cut, ratios = {}, {}, {}
    for name, words in sorted((report.get("words") or {}).items()):
        shown = [w for w in words if w[6] >= EYE_OPAQUE and (len(w) < 9 or w[8] != 1)]     # not behind a card
        for i, a in enumerate(shown):
            for b in shown[i + 1:]:
                if a[7] != b[7] and film_faults.covering_words([a[:5], b[:5]]):
                    covering.setdefault(tuple(sorted((a[0], b[0]))), []).append(name)
        whole = []
        for w in shown:
            x, y, ww, h = w[1:5]
            if x < -1 or y < -1 or x + ww > size[0] + 1 or y + h > size[1] + 1:
                cut.setdefault(w[0], []).append(name)
            else:
                whole.append(w)
        path = out / name
        if not path.exists():
            continue
        im = Image.open(path).convert("RGB")
        for w in whole:                          # a word cut by the edge is named for that, not judged for its contrast
            box = film_faults.contrast_box(w[1:5], im.width, im.height)
            if box:
                ratios.setdefault(w[0], []).append((film_faults.word_contrast(im.crop(box), w[5]), name))
    weak = []
    for word, got in ratios.items():
        rs = sorted(r for r, _ in got if r is not None)
        if rs and rs[len(rs) // 2] < film_faults.WORD_CONTRAST:
            weak.append([word, rs[len(rs) // 2], sorted({n for _, n in got})[:3]])
    things, names = {}, (names_of(form) if form else None)
    for name, scene in sorted((report.get("scene") or {}).items()):
        for rule, what, by in scene_faults(scene, size, names):
            things.setdefault((rule, what, by), []).append(name)
    return {"covering": [[a, b, sorted(set(n))[:3]] for (a, b), n in sorted(covering.items())],
            "cut": [[w, sorted(set(n))[:3]] for w, n in sorted(cut.items())],
            "weak": sorted(weak, key=lambda x: x[1]),
            "things": [[rule, what, by, sorted(set(n))[:3], len(set(n))] for (rule, what, by), n in sorted(things.items())]}


def _serve(folder: Path) -> tuple:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(folder))
    handler.log_message = lambda *a, **k: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]


def play(page: Path, form: dict, out: Path, *, size=(844, 390), wrong=False, shots=False, rounds=None,
         round_seconds=420) -> dict:
    from playwright.sync_api import sync_playwright
    out.mkdir(parents=True, exist_ok=True)
    srv, port = _serve(page.parent)
    url = f"http://127.0.0.1:{port}/{page.name}?fast=1"
    plan = answers(form)
    report = {"size": list(size), "wrong_first": wrong, "rounds": {}, "stuck": [], "missing": [], "errors": [],
              "shots": [], "seconds": {}}
    ns = rounds or [r["n"] for r in form.get("rounds") or []]
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            for R in list(ns) + (["ch"] if form.get("challenge") and rounds is None else []):
                pg = b.new_page(viewport={"width": size[0], "height": size[1]})
                errs = []
                pg.on("console", lambda m, e=errs: e.append(m.text) if m.type == "error" else None)
                pg.on("pageerror", lambda e, l=errs: l.append("PAGEERROR " + str(e)))
                pg.goto(url)
                pg.wait_for_selector(".card.title", timeout=30000)
                time.sleep(.6)
                if R == ns[0] and shots:
                    _shot(pg, out / "00_title.png", report)
                try:
                    _round(pg, R, plan, form, out, report, wrong=wrong, shots=shots, limit=round_seconds)
                except Exception as exc:          # a round the tester could not play is a finding, never a lost report
                    report["stuck"].append(f"round {R}: the play-tester stopped: {type(exc).__name__}: {str(exc)[:200]}")
                    report["rounds"].setdefault(str(R), {"ended": False})
                    try:
                        _shot(pg, out / f"r{R}_stopped.png", report)
                    except Exception:
                        pass
                report["errors"] += [f"round {R}: {e}" for e in errs[:10]]
                pg.close()
            b.close()
    finally:
        srv.shutdown()
    report["ok"] = not report["stuck"] and not report["errors"] and not report["missing"] and \
        all(v.get("ended") for v in report["rounds"].values())
    if shots:                                    # advice for the review; the game's pass stays as above
        report["eye"] = eye(out, report, size, form)
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return report


def _round(pg, R, plan, form, out: Path, report: dict, *, wrong: bool, shots: bool, limit: int) -> None:
    fr = pg.evaluate("(() => { const r = document.getElementById('frame').getBoundingClientRect(); return [r.left, r.top]; })()")

    def at(js):
        v = pg.evaluate(js)
        return None if v is None else (v[0] + fr[0], v[1] + fr[1])

    def item(k):
        v = pg.evaluate("""k => { const t = document.querySelector(`.tile[data-item="${CSS.escape(k)}"]`);
            if (t) { const r = t.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2, 1]; }
            const i = Khel.view.items().find(i => i.id === k); return i ? [i.x, i.y, 0] : null; }""", k)
        if v is None:
            return None
        return (v[0], v[1]) if v[2] else (v[0] + fr[0], v[1] + fr[1])

    def target(k):
        v = pg.evaluate("k => { const t = Khel.view.targets().find(t => t.id === k); return t ? [t.x, t.y] : null; }", k)
        return None if v is None else (v[0] + fr[0], v[1] + fr[1])

    def pad(k):
        v = pg.evaluate("""k => { const s = (Khel.run.spotList || []).find(s => s.id === k); if (!s) return null;
            const q = Khel.view.px(s.x, s.y); return [q.x, q.y]; }""", k)
        return None if v is None else (v[0] + fr[0], v[1] + fr[1])

    def drag(a, z):
        pg.mouse.move(*a)
        pg.mouse.down()
        for i in range(1, 13):
            pg.mouse.move(a[0] + (z[0] - a[0]) * i / 12, a[1] + (z[1] - a[1]) * i / 12)
            time.sleep(.02)
        time.sleep(.1)
        pg.mouse.up()

    def state():
        return pg.evaluate("""(() => { const r = Khel.run; return {want: !!r.want, key: r.cur && r.cur.key,
            level: r.cur && r.cur.level, end: !!document.querySelector('#screen .card.end'),
            ch: !!document.querySelector('#screen .card.chq'), eq: !!document.querySelector('#fx .eqgo:not([disabled])'),
            tryit: !!document.querySelector('#fx .tryit'),
            proof: document.querySelector('#fx .proof') ? ((r.cur && r.cur.proof) || '') : null}; })()""")

    def ready(tmax=60):
        t0 = time.time()
        while time.time() - t0 < tmax:
            s = state()
            if s.get("eq"):                              # a reaction waits for its arrow: tapped like a learner would
                report.setdefault("reactions", 0)
                report["reactions"] += 1
                if shots:                                # the reaction as the learner first sees it, for the review
                    name = f"r{R}_eq{report['reactions']}.png"
                    time.sleep(.3)
                    _shot(pg, out / name, report)
                try:
                    pg.click("#fx .eqgo:not([disabled])", timeout=3000)
                except Exception:                        # it played itself (a repeat) or was gone already
                    pass
                if shots:                                # and once the products have come
                    time.sleep(.5)
                    name = f"r{R}_eq{report['reactions']}_done.png"
                    _shot(pg, out / name, report)
                time.sleep(.2)
                continue
            if s.get("tryit"):                           # a what-if: guessed, now made to happen
                pg.click("#fx .tryit")
                time.sleep(.2)
                continue
            if s.get("proof") is not None:               # a debate's proof: the book's own sentence that settles it
                pg.click(f'#fx .proof [data-p="{s["proof"]}"]')
                time.sleep(.3)
                continue
            if s["want"] or s["end"] or s["ch"]:
                return s
            time.sleep(.15)
        return state()

    def fix(o):
        """A false statement marked false may ask for its right word: the tester picks it."""
        if pg.query_selector(f'.panel [data-sj="{o}"] .fxb'):
            w = pg.evaluate("o => { const x = Khel.run.panelSpec.order.find(y => y.id === o); return x && x.fix ? x.fix.right : null; }", o)
            b = pg.query_selector(f'.panel [data-sj="{o}"] .fxb[data-w="{w}"]') if w else None
            if b:
                b.click()
                time.sleep(.15)

    def do(acts) -> bool:
        for a in acts:
            k = a[0]
            if k == "drag":
                s, t = item(a[1]), target(a[2])
                if not s or not t:
                    report["missing"].append(f"round {R}: {a[1]!r} or {a[2]!r} not on the screen")
                    return False
                drag(s, t)
                ready(20)
            elif k == "opt":
                pg.click(f'.panel [data-o="{a[1]}"]')
            elif k == "multi":                           # a learner sees what is still ticked: only the changes are tapped
                ids = pg.eval_on_selector_all(".panel [data-o]", "els => els.map(e => e.dataset.o)")
                for o in ids:                            # the panel is drawn again after each tap: look each one up again
                    sel = pg.eval_on_selector(f'.panel [data-o="{o}"]', "e => e.classList.contains('sel')")
                    if (o in a[1]) != sel:
                        pg.click(f'.panel [data-o="{o}"]')
                        time.sleep(.15)
                pg.click(".panel .chk")
            elif k == "pads":
                x, y = pad(a[1]), pad(a[2])
                if not x or not y:
                    report["missing"].append(f"round {R}: pad {a[1]!r} or {a[2]!r} not on the screen")
                    return False
                drag(x, y)
            elif k == "gate":
                x = pad(a[1])
                if not x:
                    report["missing"].append(f"round {R}: pad {a[1]!r} not on the screen")
                    return False
                pg.mouse.click(*x)
            elif k == "basket":
                for it in a[1]:
                    if pg.query_selector(f'.tile[data-item="{it}"]'):
                        s, t = item(it), target(a[2])
                        if s and t:
                            drag(s, t)
                            ready(25)
                pg.click(".basket .mk")
            elif k in ("sling", "launcher"):
                if a[3]:                                     # load from the tray: a tap on the thing
                    pg.click(f'.tray .tile[data-item="{a[1]}"]')
                    time.sleep(.3)
                m, t = pg.evaluate("Khel.run.mech"), target(a[2])
                if not m or not t:
                    report["missing"].append(f"round {R}: the {k} or {a[2]!r} not on the screen")
                    return False
                if k == "sling":
                    L = (m["launch"]["x"] + fr[0], m["launch"]["y"] + fr[1])
                    drag(L, (L[0] - (t[0] - L[0]) / m["K"], L[1] - (t[1] - L[1]) / m["K"]))
                else:                                    # the gun: a touch moves the cross-hair, Chalao fires
                    pg.mouse.move(*t)
                    pg.mouse.down()
                    pg.mouse.up()
                    time.sleep(.12)
                    pg.click("#fx .fireBtn")
                ready(20)
            elif k == "conveyor":
                el = pg.query_selector(f'#fx .rider[data-item="{a[1]}"]')
                if not el:
                    report["missing"].append(f"round {R}: {a[1]!r} not on the belt")
                    return False
                el.click(force=True)
                ready(20)
            elif k == "sj":                                  # the true statement marked true, the others false
                for o in [a[1], *a[2]]:
                    b = pg.query_selector(f'.panel [data-sj="{o}"] [data-v="{"s" if o == a[1] else "j"}"]:not([disabled])')
                    if b:
                        b.click()
                        time.sleep(.15)
                        fix(o)
            elif k == "sjm":                                 # every row: the true ones true, the rest false
                for o in pg.eval_on_selector_all(".panel [data-sj]", "els => els.map(e => e.dataset.sj)"):
                    b = pg.query_selector(f'.panel [data-sj="{o}"] [data-v="{"s" if o in a[1] else "j"}"]:not([disabled])')
                    if b:
                        b.click()
                        time.sleep(.15)
                        fix(o)
            elif k == "sjbad":
                pg.click(f'.panel [data-sj="{a[1]}"] [data-v="s"]')
            elif k == "catch":
                for it in a[1]:
                    el = pg.query_selector(f'#fx .float[data-item="{it}"]')
                    if not el:
                        report["missing"].append(f"round {R}: floating {it!r} not on the screen")
                        return False
                    el.click(force=True)
                    ready(20)
                if len(a) < 3:                               # a wrong tap is the whole try
                    pg.click(".basket .mk")
            elif k == "balance":
                for it, n in a[1].items():
                    for _ in range(n):
                        pg.click(f'.scale .row1[data-k="{it}"] .pl')
                        time.sleep(.08)
                if len(a) < 3:
                    pg.click(".scale .mk")
        return True

    if R != "ch":
        plan = answers(form, R)
    t0 = time.time()
    try:
        pg.click(f'[data-r="{R}"]', timeout=10000)
    except Exception:          # job kh6: the click started round 3 but the tester waited 30 s on it; start it once if not
        pg.evaluate("r => { if (document.querySelector('#screen .card.title')) document.querySelector(`[data-r=\"${r}\"]`)?.click(); }", str(R))
    tag = f"r{R}" if R != "ch" else "c"
    if R != "ch":
        seen = {}
        while time.time() - t0 < limit:
            s = ready()
            if s["end"]:
                break
            if not s["want"]:
                continue
            key = s["key"]
            n = seen.get(key, 0)
            seen[key] = n + 1
            if n == 0 and shots:
                name = f"{tag}_{len(seen):02d}_{key}.png"
                _shot(pg, out / name, report)
            right, wrongs = plan.get(key, (None, []))
            if right is None:
                report["stuck"].append(f"round {R}: question {key!r} is not in the form")
                break
            acts = wrongs[n] if wrong and n < len(wrongs) else right
            time.sleep(.3)
            do(acts)
            time.sleep(.5)
            if wrong and n < len(wrongs) and shots:
                time.sleep(.6)
                name = f"{tag}_{len(seen):02d}_{key}_wrong.png"
                _shot(pg, out / name, report)
            if n > STUCK_TRIES:
                report["stuck"].append(f"round {R}: question {key!r} not passed after {n} tries")
                break
        time.sleep(1.2)
        ended = bool(state()["end"])
        if shots:
            _shot(pg, out / f"{tag}_end.png", report)
        res = json.loads(pg.evaluate("JSON.stringify(Khel.run.res)") or "{}")
        report["rounds"][str(R)] = {"ended": ended, "res": res.get(str(R)) or res.get(R) or {}}
    else:
        n, qs = 0, form.get("challenge") or []
        while time.time() - t0 < limit:
            s = ready(60)
            if s["end"]:
                break
            if not s["ch"]:
                time.sleep(.2)
                continue
            n += 1
            if shots:
                _shot(pg, out / f"c_{n:02d}.png", report)
            text = pg.inner_text(".chq")
            if pg.query_selector(".chq .seq"):
                q = next((q for q in qs if q.get("t") == "order"), {})
                for t in q.get("items") or []:
                    el = pg.query_selector(f'.chq [data-t="{t}"]:not([disabled])')
                    if el:
                        el.click()
                        time.sleep(.2)
            else:
                q = next((q for q in qs if q.get("t") in ("pick", "blank") and str(q.get("p") or "").split("____")[0][:40].strip()
                          and str(q.get("p")).split("____")[0][:40].strip() in text), None)
                if q is None and "🔁" in text:                 # a round's mistake asked again: not in the form; any pick
                    pg.click(".chq [data-i]")
                    time.sleep(2.6)
                    continue
                if q is None:
                    report["stuck"].append(f"challenge: question {n} not found in the form")
                    break
                pick = q["o"][q["a"]]
                for el in pg.query_selector_all(".chq [data-i]"):
                    if el.inner_text().strip() == pick:
                        el.click()
                        break
            time.sleep(2.6)
        time.sleep(1)
        ended = bool(state()["end"])
        if shots:
            _shot(pg, out / "c_end.png", report)
        miss = json.loads(pg.evaluate("JSON.stringify(Khel.store.get('miss', []))") or "[]")
        report["rounds"]["ch"] = {"ended": ended, "asked": n, "miss": miss}
        if miss:
            report["stuck"].append(f"challenge: answered rightly but missed {miss}")
    report["seconds"][str(R)] = round(time.time() - t0, 1)


def play_parallel(page: Path, form_path: Path, out: Path, *, size=(844, 390), wrong=False, shots=False) -> dict:
    """Every round and the challenge played at once, each in its own browser (job kh2 spent 20 of its 66 minutes playing
    one part after another), and one report written as ``play`` writes it."""
    form = json.loads(form_path.read_text(encoding="utf-8"))
    parts = [str(r["n"]) for r in form.get("rounds") or []] + (["ch"] if form.get("challenge") else [])
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    procs = {p: subprocess.Popen([sys.executable, "-B", str(Path(__file__).resolve()), str(page), "--form", str(form_path),
                                  "--out", str(out / f".part-{p}"), "--size", f"{size[0]}x{size[1]}", "--rounds", p,
                                  *(["--wrong"] if wrong else []), *(["--shots"] if shots else [])],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True) for p in parts}
    report = {"size": list(size), "wrong_first": wrong, "rounds": {}, "stuck": [], "missing": [], "errors": [], "shots": [],
              "seconds": {}, "parallel": True}
    for p, proc in procs.items():
        _, err = proc.communicate()
        part = out / f".part-{p}"
        rep = part / "report.json"
        if not rep.exists():
            report["stuck"].append(f"part {p}: no report ({(err or '').strip().splitlines()[-1:] or ['?']})")
            continue
        got = json.loads(rep.read_text(encoding="utf-8"))
        report["rounds"].update(got.get("rounds") or {})
        report["seconds"].update(got.get("seconds") or {})
        for k in ("stuck", "missing", "errors"):
            report[k] += got.get(k) or []
        if got.get("reactions"):
            report["reactions"] = report.get("reactions", 0) + got["reactions"]
        for name in got.get("shots") or []:
            if (part / name).exists() and not (out / name).exists():
                shutil.move(str(part / name), str(out / name))
                report["shots"].append(name)
                if name in (got.get("words") or {}):
                    report.setdefault("words", {})[name] = got["words"][name]
                if name in (got.get("scene") or {}):
                    report.setdefault("scene", {})[name] = got["scene"][name]
        shutil.rmtree(part, ignore_errors=True)
    report["seconds"]["all"] = round(time.time() - t0, 1)
    report["shots"].sort()
    report["ok"] = not report["stuck"] and not report["errors"] and not report["missing"] and len(report["rounds"]) == len(parts) \
        and all(v.get("ended") for v in report["rounds"].values())
    if shots:
        report["eye"] = eye(out, report, size, form)
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", type=Path)
    ap.add_argument("--form", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--size", default="844x390")
    ap.add_argument("--wrong", action="store_true")
    ap.add_argument("--shots", action="store_true")
    ap.add_argument("--rounds", help="comma-separated round numbers, or ch for the challenge (default: all, and the challenge)")
    ap.add_argument("--parallel", action="store_true", help="play the rounds and the challenge at once")
    args = ap.parse_args(argv)
    form = json.loads(args.form.read_text(encoding="utf-8"))
    w, h = (int(v) for v in args.size.lower().split("x"))
    if args.parallel and not args.rounds:
        rep = play_parallel(args.page.resolve(), args.form.resolve(), args.out, size=(w, h), wrong=args.wrong, shots=args.shots)
        print(json.dumps({k: rep[k] for k in ("ok", "stuck", "missing", "errors", "seconds")}, ensure_ascii=False))
        return 0 if rep["ok"] else 1
    rounds = [x if x == "ch" else int(x) for x in args.rounds.split(",")] if args.rounds else None
    rep = play(args.page.resolve(), form, args.out, size=(w, h), wrong=args.wrong, shots=args.shots, rounds=rounds)
    print(json.dumps({k: rep[k] for k in ("ok", "stuck", "missing", "errors", "seconds")}, ensure_ascii=False))
    return 0 if rep["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
