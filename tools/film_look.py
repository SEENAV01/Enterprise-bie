"""Look at a BIE film without playing it (Navin, 3 December 2026, 19:33: "scene planner ko pata hai kis frame par cheej
hilni hai to seedha wahan pahuncho na yaar dekhne ke liye ... jaanch ka kaam ke liye video chalane ki jarurat hi na pade";
19:04: "html par 2 se 3 minute mein yeh jaanch ho jaaye to maja aa jaaye").

``film_watch`` plays the film in a browser at its real speed and records it: about 7.5 minutes for a 5-minute film, twice
in each film stage (film A of 11.6.3c: 17.5 of its 78 minutes). The film is a page that runs on its own clock, so this
tool runs that clock itself instead (Playwright's clock: timers, animation frames and ``performance.now``), with the
voice replaced by a wait of the voice's own length, and takes the screen every half second of film time. CSS animations
and transitions are set to the same film time. The same screen checks run on every frame (text outside the frame or
under the subtitle, a moving part gone see-through), and a frame that does not change for a long stretch is reported.
The galti-suchi's detectors (``film_faults``, 4 December 2026) run on what each step records: words covering words, a
moving thing hidden under a word, a place's name sitting on a moving thing, a part's place still showing it after it
left (a copy left behind), and a line whose form moves something while the screen hardly changes.

Out: OUT_DIR/frames/<line>-<second>.jpg (the film stage's frames, named as ``vm_claude_film.frames_of`` names them) and
OUT_DIR/look.json (per line: start, end, outside, under, ghost, moving, still, covering, hidden, places, copies; and the
problems), the same shape as the
watcher's watch.json, so the review reads it the same way. No sound and no MP4: the MP4 is made only when one is wanted
(``film_watch``).

With --steps, OUT_DIR/steps.json keeps what each step saw (words, moving things, parts, in screen pixels), line by line:
the record a detector's test is made from.

Usage: python tools/film_look.py FILM.html OUT_DIR [--every 0.5] [--steps]
"""
from __future__ import annotations

import argparse
import io
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

VIEW = {"width": 1280, "height": 720}
EVERY = 0.5                 # film seconds between frames (the film stage's frames are twice a second)
STEP_MS = 100               # the clock jumps in steps this long (each step: due timers once, one animation frame), and
                            # CSS animations are set to film time after each. Playing it frame by frame (run_for) costs
                            # about the film's own length (0.75-1 s a film second: the player's work each frame); the
                            # camera's moves and every timed tween land the same either way, only the eased follow of a
                            # pushed part and the light's glow ease at 10 steps a second instead of 60
STILL_S = 3.5               # as the watcher: a line still this long is reported
MOVE_DIFF = 1.5             # mean grey change (0-255) between two frames that counts as movement

# The voice: each clip waits its own length on the page's clock instead of playing (the line's `dur`), then the player
# goes on exactly as after a spoken clip.
SILENT_JS = """() => { const len = new Map();
  F.shots.forEach(s => (s.sentences || []).forEach(t => { if (t.audio) len.set(t.audio, +t.dur || 3); }));
  BIEVoice.play = (a, o) => { setTimeout(() => { o && o.done && o.done(); }, (len.get(a) || 3) * 1000); };
  BIEVoice.prefetch = () => {}; window.__bieLookT0 = performance.now(); return len.size; }"""
# CSS animations and transitions run on the browser's own time, not the page's clock: each is paused when first seen and
# set to the film time since then
ANIM_JS = """() => { const now = performance.now();
  for (const a of document.getAnimations()) {
    if (a.__bieT0 === undefined) { a.__bieT0 = now - (a.currentTime || 0); try { a.pause(); } catch (e) {} }
    try { a.currentTime = Math.max(0, now - a.__bieT0); } catch (e) {} }
  return document.getAnimations().length; }"""
# what the galti-suchi's detectors need from the screen, in screen pixels [x, y, w, h]: the words shown (pins, arrow
# labels, big words, the question card, the drawn scene's words of two or more letters, formulas; a word drawn faint,
# under half seen, is the scene's background), the moving things (each move's sprites; the letters drawn on a sprite or
# a molecule, the + of an H+, its "ATP" tag, are the thing's own, not words), and each cut part's
# box now and where it lies at home (its box less its own shift, the shift being a share of the world's box)
SEE_JS = """() => { const R = r => [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)];
  const shown = e => { let o = 1; for (let x = e; x && x.id !== 'stage'; x = x.parentElement) { const cs = getComputedStyle(x);
      if (cs.display === 'none' || cs.visibility === 'hidden') return false; o *= +cs.opacity; } return o >= .5; };
  const sprites = [];
  (typeof actors !== 'undefined' ? actors : []).forEach(a => { if (a.kind === 'move' && a.items) sprites.push(...a.items); });
  const words = [];
  document.querySelectorAll('#stage .pin,#stage .flab,#stage .bigw,#stage .qcard,#stage svg text,#stage g.skformula').forEach(e => {
    const r = e.getBoundingClientRect(), f = e.classList.contains('skformula'), t = f ? 'formula' : (e.textContent || '').trim();
    if (t.length < 2 || !r.width || !r.height || !shown(e) || e.closest('[data-mol]') || sprites.some(g => g.contains(e))) return;
    words.push([t.slice(0, 40)].concat(R(r))); });
  const movers = [];
  (typeof actors !== 'undefined' ? actors : []).forEach((a, i) => { if (a.kind !== 'move' || !a.items) return;
    a.items.forEach(g => { if (+(g.style.opacity || 0) < .5) return; const r = g.getBoundingClientRect();
      if (r.width) movers.push([i].concat(R(r))); }); });
  const w = document.getElementById('world'), W = w ? w.getBoundingClientRect() : {left: 0, top: 0, width: 1, height: 1};
  const ps = [];
  Object.values(typeof parts !== 'undefined' ? parts : {}).forEach(P => { const b = P.el && P.el.querySelector('.pb');
    if (!b) return; const r = b.getBoundingClientRect(), n = P.now || {};
    const dx = ((+n.tx || 0) + (+n.jx || 0)) / 100 * W.width, dy = ((+n.ty || 0) + (+n.jy || 0)) / 100 * W.height;
    ps.push([P.id, n.op == null ? 1 : +n.op, R(r), [Math.round(r.left - dx), Math.round(r.top - dy), Math.round(r.width),
             Math.round(r.height)]]); });
  // every thing in view a line may act on, for its size on each screen: the move sprites and the reacting molecules
  const things = [];
  (typeof actors !== 'undefined' ? actors : []).forEach(a => {
    const gs = a.kind === 'move' && a.items ? a.items : a.kind === 'react' ? [...(a.ins || []), ...(a.outs || [])].map(o => o.g) : [];
    // the thing's own body: a molecule's atoms and rings, a sprite's solid ball; not its glow, its "+" or its name tag
    gs.forEach(g => { if (!g || +(g.style.opacity || 0) < .5) return;
      const core = [...g.querySelectorAll('circle[fill^="url(#e-"],polygon,circle[fill^="url(#g-"]:not([opacity])')]
        .filter(e => !e.closest('.mtag')).map(e => e.getBoundingClientRect()).filter(r => r.width);
      const r = core.length ? {left: Math.min(...core.map(c => c.left)), top: Math.min(...core.map(c => c.top)),
                               right: Math.max(...core.map(c => c.right)), bottom: Math.max(...core.map(c => c.bottom))}
                            : g.getBoundingClientRect();
      const box = {left: r.left, top: r.top, width: r.right - r.left, height: r.bottom - r.top};
      if (box.width && r.right > 0 && r.bottom > 0 && r.left < innerWidth && r.top < innerHeight) things.push(R(box)); }); });
  const st = document.getElementById('stage');
  return {words, movers, parts: ps, things, world: R(W), stage: st ? R(st.getBoundingClientRect()) : null}; }"""
# one call a step: animations to film time, then the state and the screen checks
STEP_JS = """() => { (""" + ANIM_JS + """)(); const s = window.BIEFilm.state(), a = window.BIEFilm.audit();
  return {t: performance.now(), shot: s.shot, k: s.sentence, playing: s.playing, outside: a.outside, ghost: a.ghost,
          under: (__UNDER__)(), see: (""" + SEE_JS + """)()}; }"""
COVER_S = 0.8               # two words covering each other this long in a line are reported: real collisions lasted 0.9
                            # to 7.8 s; the golden's question card met a fading map word for 0.6 s (line 7)


def look(page: Path, out: Path, every: float = EVERY, limit_s: float = 3600.0, steps: bool = False) -> dict:
    """Run the film on its own clock and keep a frame every ``every`` film seconds, with the screen checks."""
    from playwright.sync_api import sync_playwright
    from PIL import Image, ImageChops, ImageStat
    import film_faults
    import film_watch
    out = Path(out)
    frames = out / "frames"
    frames.mkdir(parents=True, exist_ok=True)
    started = time.time()
    rows, kept = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        ctx = browser.new_context(viewport=VIEW)
        tab = ctx.new_page()
        tab.clock.install()
        tab.goto(page.resolve().as_uri() + "#cinema")
        tab.wait_for_function("document.readyState === 'complete' && !!window.BIEFilm", timeout=120000)
        tab.evaluate("() => Promise.all([...document.images].map(i => i.decode ? i.decode().catch(() => 0) : 0))")
        # from here the page's time moves only when this tool moves it
        tab.clock.pause_at(tab.evaluate("() => Date.now()") + 50)
        tab.evaluate(SILENT_JS)
        tab.clock.run_for(500)
        step_js = STEP_JS.replace("__UNDER__", film_watch.UNDER_JS)
        tab.evaluate("() => window.BIEFilm.play()")
        t0 = tab.evaluate("() => performance.now()")
        film_t, next_shot = 0.0, 0.0
        while film_t < limit_s:
            tab.clock.fast_forward(STEP_MS)
            row = tab.evaluate(step_js)
            film_t = (row["t"] - t0) / 1000
            row["film_t"] = round(film_t, 3)
            rows.append(row)
            if film_t + 1e-6 >= next_shot:
                shot = tab.screenshot(type="jpeg", quality=85)
                im = Image.open(io.BytesIO(shot)).convert("RGB")
                kept.append((round(film_t, 2), row["shot"], row["k"], im, row.get("see") or {}))
                next_shot += every
            if not row["playing"] and film_t > 3:
                break
        events = tab.evaluate("() => window.BIEFilm.events")
        data = tab.evaluate("() => F.shots.map(s => ({id: s.id, sentences: (s.sentences || []).map(t => ({text: t.text || '', "
                            "dur: +t.dur || 0, moves: (t.moves || []).map(m => ({what: m.what || ''})), "
                            "acts: (t.acts || []).map(a => ({do: a.do || ''}))}))}))")
        ctx.close()
        browser.close()
    # lines: from the player's own line events, in film seconds
    starts = []
    for e in events:                                  # play() announces the first line twice
        if e.get("kind") == "line" and e.get("t", 0) >= t0 - 1 and not (starts and (starts[-1]["shot"], starts[-1]["k"])
                                                                          == (e.get("shot"), e.get("k"))):
            starts.append(e)
    sec = lambda t: (t - t0) / 1000
    ends = [sec(starts[i + 1]["t"]) for i in range(len(starts) - 1)] + [film_t]
    lines, problems = [], []
    order = {}
    for n, (e, end) in enumerate(zip(starts, ends), 1):
        a = max(0.0, sec(e["t"]))
        here = [r for r in rows if a <= r["film_t"] < end]
        outside = sorted({x for r in here for x in r["outside"]})
        under = sorted({x for r in here for x in r.get("under") or [] if x and x not in outside})
        ghost = sorted({x for r in here for x in r["ghost"]})
        shot = data[e["shot"]] if e.get("shot") is not None and e["shot"] < len(data) else {"id": "?", "sentences": []}
        text = (shot["sentences"][e["k"]] if e["k"] < len(shot["sentences"]) else {}).get("text", "")
        lines.append({"n": n, "shot": shot["id"], "k": e["k"], "start": round(a, 2), "end": round(end, 2), "text": text,
                      "outside": outside, "under": under, "ghost": ghost})
        order[n] = (a, end)
    # frames, named <line>-<second>.jpg, and motion per line from the frames themselves
    prev = None
    still = {n: [0.0, 0.0] for n in order}            # (current still run, longest) per line
    moving = {n: [0, 0] for n in order}
    for t, _, _, im, _ in kept:
        n = next((k for k, (a, b) in order.items() if a <= t < b), None)
        if n is None:
            continue
        im.resize((640, 360)).save(frames / f"{n:02d}-{t:06.1f}.jpg", quality=82)
        small = im.convert("L").resize((160, 90))
        if prev is not None:
            diff = ImageStat.Stat(ImageChops.difference(small, prev)).mean[0]
            moving[n][1] += 1
            if diff >= MOVE_DIFF:
                moving[n][0] += 1
                still[n][0] = 0.0
            else:
                still[n][0] += every
                still[n][1] = max(still[n][1], still[n][0])
        prev = small
    # the galti-suchi's detectors (film_faults)
    step_s = STEP_MS / 1000
    for line in lines:
        a, end = order[line["n"]]
        here = [r.get("see") or {} for r in rows if a <= r["film_t"] < end]
        runs, best = {}, {}
        for see in here:
            now = set(film_faults.covering_words(see.get("words") or []))
            runs = {k: runs.get(k, 0.0) + step_s for k in now}
            for k, v in runs.items():
                best[k] = max(best.get(k, 0.0), v)
        line["covering"] = [list(k) for k, v in sorted(best.items()) if v + 1e-6 >= COVER_S]
        line["hidden"] = [list(x) for x in film_faults.hidden_long(
            [film_faults.hidden_movers(see.get("words") or [], see.get("movers") or []) for see in here], step_s)]
        line["places"] = [list(x) for x in film_faults.hidden_long(
            [film_faults.place_on_movers(see.get("words") or [], see.get("movers") or [], see.get("parts") or [])
             for see in here], step_s)]
        line["copies"] = []
        # how big the line looks on each screen a child may watch on (film_faults.SCREENS)
        line["sizes"] = film_faults.screen_sizes(here, VIEW["width"])     # each step gives its frame's own width
    # a copy left behind: over the whole film, shot by shot (a part leaves on one line and was at home on the one before)
    track = [(im, see.get("world") or [0, 0, 0, 0], see.get("parts") or [], shot) for t, shot, _, im, see in kept]
    for pid, diff, index in film_faults.copies_left(track):
        t = kept[index][0]
        n = next((k for k, (a, b) in order.items() if a <= t < b), None)
        if n is not None:
            lines[n - 1]["copies"].append([pid, diff])
    unseen_of = {}
    for line in lines:
        line["moving"] = round(100 * moving[line["n"]][0] / max(1, moving[line["n"]][1]))
        line["still"] = round(still[line["n"]][1], 1)
    # the form's lines in the order they played (a line is its shot's k-th sentence)
    played_film = {"shots": [{"id": e.get("shot"), "sentences": [
        (data[e["shot"]]["sentences"][e["k"]] if e.get("shot") is not None and e["shot"] < len(data)
         and e["k"] < len(data[e["shot"]]["sentences"]) else {})]} for e in starts]}
    for text in film_faults.moves_unseen(played_film, lines):
        unseen_of.setdefault(int(text.split()[1]), []).append(text)
    for line in lines:
        n = line["n"]
        where = f"line {n} ({line['shot']})"
        if line["outside"]:
            problems.append(f"{where}: text outside the frame: {', '.join(line['outside'])}")
        if line["under"]:
            problems.append(f"{where}: text under the subtitle: {', '.join(line['under'])}")
        if line["ghost"]:
            problems.append(f"{where}: a moving part went see-through: {', '.join(line['ghost'])}")
        if line["still"] >= STILL_S:
            problems.append(f"{where}: the screen stays still for {line['still']} s")
        for a, b in line["covering"]:
            problems.append(f"{where}: words cover each other: {a} / {b}")
        for word, s in line["hidden"]:
            problems.append(f"{where}: a moving thing stays hidden under '{word}' for {s} s")
        for word, s in line["places"]:
            problems.append(f"{where}: the place name '{word}' sits on a moving thing for {s} s")
        for pid, diff in line["copies"]:
            problems.append(f"{where}: a copy of part {pid} is left at its place after it moved (change {diff})")
        problems += unseen_of.get(n, [])
    # the smallest screen (a phone held upright) in one problem a kind; every screen's sizes stay in each line's "sizes"
    for what, bar in (("thing", film_faults.THING_ARCMIN), ("word", film_faults.WORD_ARCMIN)):
        small = [(line["n"], got) for line in lines for screen, w, got in film_faults.too_small(line["sizes"])
                 if screen == "phone_upright" and w == what]
        judged = sum(1 for line in lines if line["sizes"][f"{what}_px"] is not None)
        if small:
            problems.append(f"on a phone held upright the line's {what} is under {bar:.0f}' on {len(small)} of {judged} "
                            f"lines: " + ", ".join(f"line {n} {got}'" for n, got in small))
    report = {"how": "film_look: the page's own clock, no playing, no recording", "seconds": round(film_t, 2),
              "lines": lines, "events": [dict(e, t=round(sec(e["t"]), 3)) for e in events if e.get("t", 0) >= t0],
              "problems": problems, "frames": len(list(frames.glob("*.jpg"))),
              "screens": {name: {"lines": sum(1 for l in lines if l["sizes"]["thing_px"] is not None),
                                 "thing_small": sum(1 for l in lines if (name, "thing") in
                                                    {(s, w) for s, w, _ in film_faults.too_small(l["sizes"])}),
                                 "word_small": sum(1 for l in lines if (name, "word") in
                                                   {(s, w) for s, w, _ in film_faults.too_small(l["sizes"])})}
                          for name in film_faults.SCREENS},
              "minutes": round((time.time() - started) / 60, 2)}
    (out / "look.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    if steps:
        kept_steps = {line["n"]: [{"t": r["film_t"], "see": r.get("see") or {}} for r in rows
                                  if order[line["n"]][0] <= r["film_t"] < order[line["n"]][1]] for line in lines}
        (out / "steps.json").write_text(json.dumps(kept_steps, ensure_ascii=False), encoding="utf-8")
    return report


def look_tall(page: Path, out: Path, every: float = 1.0, limit_s: float = 3600.0) -> dict:
    """Every screen, kadam 3 (9 December 2026): the film's tall.html (a phone held upright) on its own clock. Each line's
    sizes are measured in the close view (the things the line acts on, its names) and in the whole view (its names), each
    view being the phone's full width; the line's words under both are measured once. Writes OUT_DIR/look-tall.json and a
    frame of the whole tall page every ``every`` film seconds."""
    from playwright.sync_api import sync_playwright
    import film_faults
    import film_watch
    out = Path(out)
    frames = out / "frames-tall"
    frames.mkdir(parents=True, exist_ok=True)
    started = time.time()
    tall = page.with_name("tall.html")
    if not tall.exists():
        raise SystemExit(f"no tall page beside the film: {tall}")
    see_js = "() => { (" + ANIM_JS + ")(); return (" + SEE_JS + ")(); }"
    rows = []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        ctx = browser.new_context(viewport=film_watch.TALL)
        tab = ctx.new_page()
        tab.clock.install()
        tab.goto(tall.resolve().as_uri() + "#autoplay")
        tab.wait_for_function("document.readyState === 'complete' && !!window.BIEFilm && window.BIEFilm.ready()",
                              timeout=120000)
        whole = next(f for f in tab.frames if "view=whole" in f.url)
        close = next(f for f in tab.frames if "view=close" in f.url)
        for f in (whole, close):
            f.evaluate("() => Promise.all([...document.images].map(i => i.decode ? i.decode().catch(() => 0) : 0))")
        tab.clock.pause_at(tab.evaluate("() => Date.now()") + 50)
        whole.evaluate(SILENT_JS)
        tab.clock.run_for(500)
        tab.evaluate("() => window.BIEFilm.play()")
        t0 = whole.evaluate("() => performance.now()")
        sub_h = tab.evaluate("() => { const r = document.getElementById('tsub').getBoundingClientRect(); "
                             "return parseFloat(getComputedStyle(document.getElementById('tsub')).fontSize) || 0; }")
        film_t, next_shot = 0.0, 0.0
        while film_t < limit_s:
            tab.clock.fast_forward(STEP_MS)
            st = whole.evaluate("() => { const s = window.BIEFilm.state(); return {t: performance.now(), shot: s.shot, "
                                "k: s.sentence, playing: s.playing}; }")
            row = dict(st, whole=whole.evaluate(see_js), close=close.evaluate(see_js))
            film_t = (row["t"] - t0) / 1000
            row["film_t"] = round(film_t, 3)
            rows.append(row)
            if film_t + 1e-6 >= next_shot:
                tab.screenshot(path=str(frames / f"{len(rows):05d}-{film_t:06.1f}.jpg"), type="jpeg", quality=80)
                next_shot += every
            if not row["playing"] and film_t > 3:
                break
        browser.close()
    # lines: where the whole view's (shot, sentence) changes
    lines, last = [], None
    for r in rows:
        key = (r["shot"], r["k"])
        if key != last:
            lines.append({"n": len(lines) + 1, "shot": r["shot"], "k": r["k"], "rows": []})
            last = key
        lines[-1]["rows"].append(r)
    width = film_watch.TALL["width"]
    words_arcmin = round(film_faults.arcmin(sub_h * 1.35, "phone_upright", width), 1)   # a line of the words, its height
    out_lines, problems = [], []
    for line in lines:
        close_sizes = film_faults.screen_sizes([r["close"] for r in line["rows"]], width)
        whole_sizes = film_faults.screen_sizes([dict(r["whole"], things=[]) for r in line["rows"]], width)
        out_lines.append({"n": line["n"], "shot": line["shot"], "k": line["k"],
                          "close": {k: close_sizes[k] for k in ("thing_px", "word_px")} |
                                   {"arcmin": close_sizes["screens"]["phone_upright"]},
                          "whole": {"word_px": whole_sizes["word_px"],
                                    "arcmin": {"word": whole_sizes["screens"]["phone_upright"]["word"]}}})
    judged = [l for l in out_lines if l["close"]["arcmin"]["thing"] is not None]
    small = [l for l in judged if l["close"]["arcmin"]["thing"] < film_faults.THING_ARCMIN]
    names_small = [l for l in out_lines for v in (l["close"]["arcmin"]["word"], l["whole"]["arcmin"]["word"])
                   if v is not None and v < film_faults.WORD_ARCMIN]
    if small:
        problems.append(f"tall page: the close view's thing is under {film_faults.THING_ARCMIN:.0f}' on {len(small)} of "
                        f"{len(judged)} lines: " + ", ".join(f"line {l['n']} {l['close']['arcmin']['thing']}'" for l in small))
    if words_arcmin < film_faults.WORD_ARCMIN:
        problems.append(f"tall page: the line's words are {words_arcmin}' (at least {film_faults.WORD_ARCMIN:.0f}')")
    report = {"how": "film_look --tall: tall.html on its own clock, the close and the whole view measured",
              "seconds": round(film_t, 2), "lines": out_lines, "words_arcmin": words_arcmin, "problems": problems,
              "summary": {"lines": len(out_lines), "thing_lines": len(judged), "thing_small": len(small),
                          "names_small": len({l["n"] for l in names_small}), "words_arcmin": words_arcmin},
              "minutes": round((time.time() - started) / 60, 2)}
    (out / "look-tall.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("page")
    ap.add_argument("out")
    ap.add_argument("--every", type=float, default=EVERY)
    ap.add_argument("--steps", action="store_true", help="keep what each step saw in OUT_DIR/steps.json")
    ap.add_argument("--tall", action="store_true", help="measure the film's tall.html (a phone held upright) instead")
    args = ap.parse_args(argv)
    if args.tall:
        report = look_tall(Path(args.page), Path(args.out))
        print(json.dumps({k: report[k] for k in ("seconds", "summary", "minutes", "problems")}, ensure_ascii=False, indent=1))
        return 0
    report = look(Path(args.page), Path(args.out), every=args.every, steps=args.steps)
    print(json.dumps({k: report[k] for k in ("seconds", "frames", "minutes", "problems")}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
