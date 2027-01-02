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
OUT_DIR/look.json (per line: start, end, outside, under, ghost, moving, still, covering, crossed, hidden, places, copies,
contrast; and the problems, words that stand out too little from their ground among them), the same shape as the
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
  const words = [], wordg = [], wordc = [], wordl = [];
  document.querySelectorAll('#stage .pin,#stage .flab,#stage .bigw,#stage .qcard,#stage svg text,#stage g.skformula').forEach(e => {
    const r = e.getBoundingClientRect(), f = e.classList.contains('skformula'), t = f ? 'formula' : (e.textContent || '').trim();
    if (t.length < 2 || !r.width || !r.height || !shown(e) || e.closest('[data-mol]') || sprites.some(g => g.contains(e))) return;
    words.push([t.slice(0, 40)].concat(R(r))); const sg = e.closest('g.skg'); wordg.push(sg ? sg.dataset.id || '' : '');
    // a name card (a pin, an arrow's label, the question card) lies on its own dark card above every stroke: a line
    // that passes under it leaves it readable (Navin, 12 December 2026, on k18's L15: "teer mitochondria word ko dhak
    // nhi rha aur teer ka purpose bhi satisfy ho rha hai")
    wordc.push(e.matches('.pin,.flab,.qcard') ? 1 : 0);
    // the letters' own colour (an SVG word's fill, else its CSS colour): which side of its ground the ink lies on
    const cs = getComputedStyle(e); wordl.push(e instanceof SVGElement ? cs.fill : cs.color); });
  // the form's arrows and lines as drawn (``data-stroke``), points along each in screen pixels
  const strokes = [];
  document.querySelectorAll('#stage g.skg path[data-stroke]').forEach(p => { if (!shown(p)) return;
    let n = 0; try { n = p.getTotalLength(); } catch (e) { return; } const m = p.getScreenCTM(); if (!n || !m) return;
    const pts = []; for (let i = 0; i <= 40; i++) { const q = p.getPointAtLength(n * i / 40);
      pts.push([Math.round(m.a * q.x + m.c * q.y + m.e), Math.round(m.b * q.x + m.d * q.y + m.f)]); }
    strokes.push([p.closest('g.skg').dataset.id || '', pts]); });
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
  // what each move is (its kind, when it was born on the page's clock, and whether it is a flow: one that loops, a crowd
  // that mills about, or a trip held to go again and again through its line), for the place checks (part 6, step 4)
  const kinds = {};
  (typeof actors !== 'undefined' ? actors : []).forEach((a, i) => { if (a.kind === 'move' && a.items) kinds[i] = [a.what || '', Math.round(a.born || 0), a.loop || a.crowd || a.until ? 1 : 0]; });
  // the marks a line draws that stand on the picture: icons, bubbles, written marks, clouds, rings, measures (not its
  // arrows and lines, which are strokes, nor a lit area's outline)
  const marks = [];
  document.querySelectorAll('#stage g.skg').forEach(g => { const k = g.dataset.kind || '';
    if (!k || ['arrow', 'line', 'area', 'steps', 'shake', 'sparkle', 'burst', 'text', 'formula'].includes(k) || !shown(g)) return;
    const body = k === 'bubble' ? g.querySelector('rect') : g;      // a bubble's body, not its tail to the speaker
    const r = (body || g).getBoundingClientRect(); if (r.width && r.height) marks.push([g.dataset.id || '', k].concat(R(r))); });
  const st = document.getElementById('stage');
  // a thing of a card is changing now (bie/brain/vastu.py): a dot on its way along a number line, a bar that shrinks. Read
  // from what is drawn: a bar tied to a hidden chord moved for ten seconds and was called still (job ph23-a, 2.2e line 5)
  let badal = 0;
  if (typeof TH !== 'undefined' && TH) TH.order.forEach(it => { if (!it.g || (it.now.dikhe != null && it.now.dikhe <= 0)) return;
    const d = it.g.innerHTML; if (it._seen !== undefined && it._seen !== d) badal = 1; it._seen = d;
    if (it.pop || (Object.keys(it.tw).length && it.g.querySelector('foreignObject'))) badal = 1; });        // a wall moved in a picture is not in the drawing's text
  // a chain's world is drawn on one canvas: it says itself whether anything in the eye's reach has gone somewhere (bie/brain/khel/ghatna_film.js)
  if (typeof GH !== 'undefined' && GH && GH.ho && GH.f != null && GH.G.badla(GH.f)) badal = 1;
  // so many of a thing that come, go or react with each other, a flame that grows small, a living thing that moves: small in the frame, and what the line is about (11.10.4 b, lines 1, 6 and 34, 1 January 2027)
  const ginti = JSON.stringify([(typeof DHER !== 'undefined' ? DHER : []).map(h => [h.key, h.items.map(o => Math.round(4 * o.getAttribute('opacity'))), (h.stars || [h.star]).map(q => Math.round(2 * q.getAttribute('opacity')))]), (typeof LAU !== 'undefined' ? LAU : []).map(h => Math.round(4 * h.glow.getAttribute('rx'))), (typeof RAFT !== 'undefined' ? RAFT : []).map(h => h.items.map(o => Math.round(2 * o.getAttribute('opacity'))))]);
  if (window.__ginti !== undefined && window.__ginti !== ginti || (typeof JEEV !== 'undefined' && JEEV.length)) badal = 1; window.__ginti = ginti;
  // and what its line tells of, as it lies in the picture now (a canvas has no elements to be measured)
  const gawah = typeof GH !== 'undefined' && GH && GH.ho && GH.f != null && GH.G.gawah ? {f: GH.f, ...GH.G.gawah(GH.f)} : null;
  // a world's picture that is cut to fill its frame: how much of its width or height is gone, while what stands on it is placed by the whole of it
  let kata = 0; const im0 = w && w.querySelector(':scope>img'); if (im0 && im0.naturalWidth && im0.clientHeight && getComputedStyle(im0).objectFit === 'cover') { const q = im0.clientWidth / im0.clientHeight / (im0.naturalWidth / im0.naturalHeight); kata = Math.round((1 - Math.min(q, 1 / q)) * 1000) / 10; }
  // the names written on that canvas now
  const likhe = typeof GH !== 'undefined' && GH && GH.ho && GH.f != null && GH.G.likhe ? [...new Set(GH.G.likhe().map(l => String(l[0])))] : null;
  return {words, wordg, wordc, wordl, strokes, movers, parts: ps, things, kinds, marks, badal, gawah, likhe, kata, world: R(W),
          stage: st ? R(st.getBoundingClientRect()) : null}; }"""
# one call a step: animations to film time, then the state and the screen checks
STEP_JS = """() => { (""" + ANIM_JS + """)(); const s = window.BIEFilm.state(), a = window.BIEFilm.audit();
  return {t: performance.now(), shot: s.shot, k: s.sentence, playing: s.playing, outside: a.outside, ghost: a.ghost,
          under: (__UNDER__)(), see: (""" + SEE_JS + """)()}; }"""
COVER_S = 0.8               # two words covering each other this long in a line are reported: real collisions lasted 0.9
                            # to 7.8 s; the golden's question card met a fading map word for 0.6 s (line 7)


# The page's own clock, stopped. Playwright takes the moment to stop at in SECONDS. Until 1 January 2027 it was given the page's milliseconds,
# so the clock was sent to the year 58,900 and every timer that was waiting went there with it. On a quick machine the page then lived on in
# that year and nothing was seen of it; on the studio's slow one the page's running clock could write its own "now" back in the same moment,
# and the timers that were waiting (the player's drawing loop, and the watch that starts it again) lay 56,000 years ahead and never rang: the
# words went on and no thing was drawn. All four looks that stood still (bi9-d twice, bi10-f, ph35-a) began at 0.7 s, all fifty that moved
# at 1.79e15 ms; the MP4s with an empty stage have the same cause.
AAGE_S = 2.0                # the stop is set this far ahead, so that the running clock is not past it when the word arrives


def ghadi_rok(tab, aage: float = AAGE_S) -> None:
    """The page's clock stopped a moment ahead of now; from here it moves only when a tool moves it."""
    for aur in (1, 3, 10):                            # a page that is busy for longer than that has gone past the moment
        try:
            return tab.clock.pause_at(tab.evaluate("() => Date.now()") / 1000 + aage * aur)
        except Exception as exc:  # noqa: BLE001
            if "past" not in str(exc) or aur == 10:
                raise


def chal_raha(tab, ms: int = 200) -> bool:
    """Whether the player's drawing loop goes with the clock (``nabz``, its last beat). A page from before it had one is believed."""
    beat = "() => typeof nabz === 'undefined' ? null : nabz"
    pehle = tab.evaluate(beat)
    tab.clock.run_for(ms)
    return pehle is None or tab.evaluate(beat) > pehle


# the pictures of the page opened (decoded), told to the page and not waited for inside it
KHOLO_JS = ("sel => { window.__khuli = 0; Promise.all([...document.querySelectorAll(sel)].filter(i => i.decode).map(i => i.decode().catch(() => 0)))"
            ".then(() => { window.__khuli = 1; }); }")


def tasveerein_kholo(tab, sel: str, frame=None, hadd: float = 20.0) -> bool:
    """Every picture of the page opened. ``frame`` makes the browser take a frame, where its frames are under our own hand: the studio machine's
    browser (Chromium 131) opens a picture only with its next frame, and a page that was asked to wait for its pictures with no frame coming
    waited for ever. Each half of each MP4 stood so for four minutes before it was taken again with screenshots (found 1 January 2027, with
    that very browser on the workspace; the newer one opens them without a frame)."""
    tab.evaluate(KHOLO_JS, sel)
    end = time.monotonic() + hadd
    while not tab.evaluate("() => window.__khuli"):
        if time.monotonic() > end:
            return False
        if frame:
            frame()
        else:
            time.sleep(0.01)
    return True


def khol(browser, page: Path, tries: int = 3, frame=None):
    """(its context, the film's page) open and ready to play, silent, on a clock that only the tool moves, with its drawing loop seen to go
    with that clock; a page whose loop does not is closed and opened afresh, and after ``tries`` of them it is an error. ``frame``: (context,
    page) → what makes that page's browser take a frame (``tasveerein_kholo``)."""
    for _ in range(tries):
        ctx = browser.new_context(viewport=VIEW)
        tab = ctx.new_page()
        tab.clock.install()
        tab.goto(Path(page).resolve().as_uri() + "#cinema")
        tab.wait_for_function("document.readyState === 'complete' && !!window.BIEFilm", timeout=120000)
        tasveerein_kholo(tab, "img", frame(ctx, tab) if frame else None)
        ghadi_rok(tab)
        tab.evaluate(SILENT_JS)
        tab.clock.run_for(300)
        if chal_raha(tab):
            return ctx, tab
        ctx.close()
    raise RuntimeError(f"the film's page does not move on its clock, opened {tries} times")


def drives(before, after) -> bool:
    """Something small moved between two frames of a road scene: at least one pixel in 2,500 changed clearly."""
    from PIL import ImageChops
    a, b = (x.convert("L").resize((640, 360)) for x in (before, after))
    seen = ImageChops.difference(a, b).histogram()
    return sum(seen[25:]) >= 640 * 360 / 2500


def look(page: Path, out: Path, every: float = EVERY, limit_s: float = 3600.0, steps: bool = False, har_frame: bool = False) -> dict:
    """Run the film on its own clock and keep a frame every ``every`` film seconds, with the screen checks."""
    from playwright.sync_api import sync_playwright
    from PIL import Image, ImageChops, ImageStat
    import film_faults
    sys.path.insert(0, str(ROOT))
    from bie.brain import barabar
    import film_watch
    out = Path(out)
    frames = out / "frames"
    frames.mkdir(parents=True, exist_ok=True)
    started = time.time()
    rows, kept = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        ctx, tab = khol(browser, page)                # from here the page's time moves only when this tool moves it
        step_js = STEP_JS.replace("__UNDER__", film_watch.UNDER_JS)
        tab.evaluate("() => window.BIEFilm.play()")
        t0 = tab.evaluate("() => performance.now()")
        film_t, next_shot = 0.0, 0.0
        while film_t < limit_s:
            tab.clock.run_for(STEP_MS) if har_frame else tab.clock.fast_forward(STEP_MS)      # every animation frame of the step, as film_render plays them (slower), where a jump had left the page standing still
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
        galti = tab.evaluate("() => window.BIEGalti || []")      # a step of the page's loop that failed on the way: the film went on without it
        data = tab.evaluate("() => F.shots.map(s => ({id: s.id, place: s.place || '', manch: s.type === 'manch' && !!s.stage || !!s.patri, sentences: (s.sentences || []).map(t => ({text: t.text || '', "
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
    lines, problems = [], [f"a step of the page failed while the film played: {g}" for g in galti]
    order = {}
    for n, (e, end) in enumerate(zip(starts, ends), 1):
        a = max(0.0, sec(e["t"]))
        here = [r for r in rows if a <= r["film_t"] < end]
        outside = sorted({x for r in here for x in r["outside"]})
        under = sorted({x for r in here for x in r.get("under") or [] if x and x not in outside})
        ghost = sorted({x for r in here for x in r["ghost"]})
        shot = data[e["shot"]] if e.get("shot") is not None and e["shot"] < len(data) else {"id": "?", "sentences": []}
        text = (shot["sentences"][e["k"]] if e["k"] < len(shot["sentences"]) else {}).get("text", "")
        lines.append({"n": n, "shot": shot["id"], "place": shot.get("place") or "", "k": e["k"], "start": round(a, 2),
                      "start_pt": round(e["t"]), "end": round(end, 2), "text": text,
                      "outside": outside, "under": under, "ghost": ghost})
        order[n] = (a, end)
    # frames, named <line>-<second>.jpg, and motion per line from the frames themselves
    prev = scene = None
    # the road scene is painted on a canvas: its car and its graph's dot are no words, marks or cards of the page, and a
    # small car changes too little of the frame, so ten lines of a driving car were called still (jobs ph24-a and ph24-b);
    # and so were the lines of a car on its rail (bie/brain/patri.py; job bi6-h)
    roads = {line["n"] for line in lines if any(s["id"] == line["shot"] and s.get("manch") for s in data)}
    still = {n: [0.0, 0.0] for n in order}            # (current still run, longest) per line
    # a small thing on its way (a dot along a number line, its number counting) is movement a learner follows, though it
    # changes too little of the whole frame for MOVE_DIFF (Claude's preview of 2.2b's limit lines, 26 December 2026)
    changing = [r["film_t"] for r in rows if (r.get("see") or {}).get("badal")]
    # a mark, a word or a stroke that comes or goes is something to see too: a line whose rings, arrows and names came one
    # after another was called still for 7 of its 7.5 s (job ph23-b, 2.2c, line 14)
    shown = [(r["film_t"], tuple(json.dumps([[str(x[0]) for x in (r.get("see") or {}).get(k) or [] if isinstance(x, list) and x]
                                             for k in ("words", "strokes", "marks")]))) for r in rows]
    changing += [b[0] for a, b in zip(shown, shown[1:]) if a[1] != b[1]]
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
            if diff >= MOVE_DIFF or any(t - every < c <= t for c in changing) or \
                    (n in roads and scene is not None and drives(scene, im)):
                moving[n][0] += 1
                still[n][0] = 0.0
            else:
                still[n][0] += every
                still[n][1] = max(still[n][1], still[n][0])
        prev, scene = small, im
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
        runs, best = {}, {}
        for see in here:                 # an arrow or a line through a word (job b2 continued, L30-L33)
            cards = see.get("wordc") or [0] * len(see.get("words") or [])
            groups = see.get("wordg") or [""] * len(cards)
            open_ = [(w, g) for w, g, c in zip(see.get("words") or [], groups, cards) if not c]
            now = set(film_faults.strokes_through_words([w for w, _ in open_], [g for _, g in open_],
                                                        [q for q in see.get("strokes") or [] if not str(q[0]).endswith("~k")]))      # (a word that the line denies is struck out: ``tasveer_karo``)
            runs = {k: runs.get(k, 0.0) + step_s for k in now}
            for k, v in runs.items():
                best[k] = max(best.get(k, 0.0), v)
        line["crossed"] = [list(k) for k, v in sorted(best.items()) if v + 1e-6 >= COVER_S]
        line["hidden"] = [list(x) for x in film_faults.hidden_long(
            [film_faults.hidden_movers(see.get("words") or [], see.get("movers") or []) for see in here], step_s)]
        line["places"] = [list(x) for x in film_faults.hidden_long(
            [film_faults.place_on_movers(see.get("words") or [], see.get("movers") or [], see.get("parts") or [])
             for see in here], step_s)]
        line["copies"] = []
        # how big the line looks on each screen a child may watch on (film_faults.SCREENS)
        line["sizes"] = film_faults.screen_sizes(here, VIEW["width"])     # each step gives its frame's own width
        # what a told world tells of: is it in the picture, whole, and is its name there? (what the eyes found in film 11.6 V2 with the sound off, and no list had: 31 December 2026)
        line["unseen"] = film_faults.told_unseen([see["gawah"] for see in here if see.get("gawah")], line["text"])
        line["jhooth"] = list(dict.fromkeys(q for t in dict.fromkeys(str(w[0]) for see in here for w in see.get("words") or []) for q in barabar.jhooth(t)))
        line["jhalak"] = []
        cut = sorted(see.get("kata") or 0 for see in here)
        line["cut"] = cut[len(cut) // 2] if cut else 0
    # a name that came and was gone before it could be read, on the canvas of a told world or of molecules: shot by shot, for a name may stand over the end of its line
    for shot in sorted({r["shot"] for r in rows if r["shot"] is not None}):
        here = [r for r in rows if r["shot"] == shot]
        for name, long, at in film_faults.jhalak([(r.get("see") or {}).get("likhe") for r in here], step_s):
            n = next((k for k, (a, b) in order.items() if a <= here[at]["film_t"] < b), None)
            if n is not None:
                lines[n - 1]["jhalak"].append([name, long])
    # a copy left behind: over the whole film, shot by shot (a part leaves on one line and was at home on the one before)
    track = [(im, see.get("world") or [0, 0, 0, 0], see.get("parts") or [], shot) for t, shot, _, im, see in kept]
    for pid, diff, index in film_faults.copies_left(track):
        t = kept[index][0]
        n = next((k for k, (a, b) in order.items() if a <= t < b), None)
        if n is not None:
            lines[n - 1]["copies"].append([pid, diff])
    # how well each word stands out from its ground, on the full-size frames (film_faults.word_contrast)
    seen = {n: [] for n in order}
    for t, _, _, im, see in kept:
        n = next((k for k, (a, b) in order.items() if a <= t < b), None)
        words = (see.get("words") or []) if n is not None else []
        if n is not None and lines[n - 1]["k"] == 0 and n > 1 and t - order[n][0] < 0.7:
            continue                        # the picture before is still fading out: its words are not this line's
        for w, ink in zip(words, see.get("wordl") or [None] * len(words)):
            box = film_faults.contrast_box(w[1:5], im.width, im.height)
            if box:
                seen[n].append((w[0], film_faults.word_contrast(im.crop(box), ink)))
    for line in lines:
        line["contrast"] = [list(x) for x in film_faults.weak_words(seen[line["n"]])]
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
        for w, sid in line.get("crossed") or []:
            problems.append(f"{where}: the stroke {sid} runs through the word '{w}'")
        for word, s in line["hidden"]:
            problems.append(f"{where}: a moving thing stays hidden under '{word}' for {s} s")
        for word, s in line["places"]:
            problems.append(f"{where}: the place name '{word}' sits on a moving thing for {s} s")
        for said in line["unseen"]:
            problems.append(f"{where}: {said}")
        for said in line["jhooth"]:                      # "20 m/s = 40 m" stood over a car's bar, and every check on its place and its size had passed it (1 January 2027)
            problems.append(f"{where}: untrue as it is written: {said}")
        for name, long in line["jhalak"]:
            problems.append(f"{where}: '{name}' comes and is gone in {long:g} s: nobody can read it, nor see what it does")
        if line["cut"] >= film_faults.CUT:
            problems.append(f"{where}: its picture is cut to fill the frame: {line['cut']:g} % of it is gone, and what stands on it stands beside its place")
        for pid, diff in line["copies"]:
            problems.append(f"{where}: a copy of part {pid} is left at its place after it moved (change {diff})")
        problems += unseen_of.get(n, [])
    # words that stand out too little from their ground stop the film (Navin, 16 December 2026, his card: "Pehle ginti
    # theek, phir rokne wali galti", once the player's counts stood on their own dark card); every word under
    # WORD_CONTRAST_GOOD stays in its line's "contrast" with its ratio
    for line in lines:
        weak = [(w, r) for w, r in line["contrast"] if r < film_faults.WORD_CONTRAST]
        if weak:
            problems.append(f"line {line['n']} ({line['shot']}): words that stand out too little from their ground "
                            f"(under {film_faults.WORD_CONTRAST:g}:1): " + ", ".join(f"'{w}' {r:g}:1" for w, r in weak))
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
    try:                                              # the sheets for one who hears nothing and does not know the lines (bie/brain/mook.py)
        from bie.brain import mook
        mook.patre(frames, out / "mook")
    except Exception as exc:                          # the look stands without them
        print(f"no sheets for the silent look: {type(exc).__name__}: {exc}", file=sys.stderr)
    if steps:
        kept_steps = {line["n"]: [{"t": r["film_t"], "pt": round(r["t"]), "see": r.get("see") or {}} for r in rows
                                  if order[line["n"]][0] <= r["film_t"] < order[line["n"]][1]] for line in lines}
        (out / "steps.json").write_text(json.dumps(kept_steps, ensure_ascii=False), encoding="utf-8")
    return report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("page")
    ap.add_argument("out")
    ap.add_argument("--every", type=float, default=EVERY)
    ap.add_argument("--steps", action="store_true", help="keep what each step saw in OUT_DIR/steps.json")
    ap.add_argument("--har-frame", action="store_true", help="play every animation frame of each step: slower, for a page that stood still when its clock jumped")
    args = ap.parse_args(argv)
    report = look(Path(args.page), Path(args.out), every=args.every, steps=args.steps, har_frame=args.har_frame)
    print(json.dumps({k: report[k] for k in ("seconds", "frames", "minutes", "problems")}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    import istemal                       # what ran, for BIE's istemal register, when a VM job started this program
    raise SystemExit(istemal.traced(main))
