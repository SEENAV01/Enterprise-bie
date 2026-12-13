"""BIE's play-tester for a section's game page (bie.khel/1): plays every round and the challenge in a real browser with
real mouse drags and taps, the way a learner would, and writes what happened.

    python -B tools/khel_play.py GAME.html --form khel.json --out DIR [--size 844x390] [--wrong] [--shots]

The right answers come from the form itself (a drag's ``right``, the ``ok`` options, an arrow's or gate's ``right``, a
basket's ``need``, the challenge's ``items`` order and ``a``). ``--wrong`` first answers each question wrongly once (a
wrong thing, place, option or pad the form gives a reason for), to walk the help ladder. ``--shots`` saves a picture of
every question as it is first asked, of each wrong try, and of each round's end, for the review step.

``report.json`` holds, per round, the ladder each question was answered on (``Khel.run.res``), the questions that got
stuck, the challenge's misses, the page's console errors, and the seconds each round took. A game passes when every
round ends, nothing is stuck and the console is clean (exit code 0).
"""
from __future__ import annotations

import argparse
import functools
import http.server
import json
import sys
import threading
import time
from pathlib import Path

STUCK_TRIES = 6


def answers(form: dict) -> dict:
    """{question key: (right action, [wrong actions])} from the form's beats."""
    out = {}
    for b in form.get("beats") or []:
        kind, key = b.get("ask"), b.get("key")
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
        elif kind == "basket":
            act = [("basket", list(b.get("need") or []), b.get("at"))]
            decoy = next(iter(b.get("decoys") or {}), None)
            wrong = [[("drag", decoy, b.get("at"))]] if decoy else []          # one decoy dropped: one miss
        else:
            continue
        out[key] = (act, wrong[:1])
    return out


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
                    pg.screenshot(path=str(out / "00_title.png"))
                    report["shots"].append("00_title.png")
                try:
                    _round(pg, R, plan, form, out, report, wrong=wrong, shots=shots, limit=round_seconds)
                except Exception as exc:          # a round the tester could not play is a finding, never a lost report
                    report["stuck"].append(f"round {R}: the play-tester stopped: {type(exc).__name__}: {str(exc)[:200]}")
                    report["rounds"].setdefault(str(R), {"ended": False})
                    try:
                        pg.screenshot(path=str(out / f"r{R}_stopped.png"))
                        report["shots"].append(f"r{R}_stopped.png")
                    except Exception:
                        pass
                report["errors"] += [f"round {R}: {e}" for e in errs[:10]]
                pg.close()
            b.close()
    finally:
        srv.shutdown()
    report["ok"] = not report["stuck"] and not report["errors"] and not report["missing"] and \
        all(v.get("ended") for v in report["rounds"].values())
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
            ch: !!document.querySelector('#screen .card.chq')}; })()""")

    def ready(tmax=60):
        t0 = time.time()
        while time.time() - t0 < tmax:
            s = state()
            if s["want"] or s["end"] or s["ch"]:
                return s
            time.sleep(.15)
        return state()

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
        return True

    t0 = time.time()
    pg.click(f'[data-r="{R}"]')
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
                pg.screenshot(path=str(out / name))
                report["shots"].append(name)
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
                pg.screenshot(path=str(out / name))
                report["shots"].append(name)
            if n > STUCK_TRIES:
                report["stuck"].append(f"round {R}: question {key!r} not passed after {n} tries")
                break
        time.sleep(1.2)
        ended = bool(state()["end"])
        if shots:
            pg.screenshot(path=str(out / f"{tag}_end.png"))
            report["shots"].append(f"{tag}_end.png")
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
                pg.screenshot(path=str(out / f"c_{n:02d}.png"))
                report["shots"].append(f"c_{n:02d}.png")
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
            pg.screenshot(path=str(out / "c_end.png"))
            report["shots"].append("c_end.png")
        miss = json.loads(pg.evaluate("JSON.stringify(Khel.store.get('miss', []))") or "[]")
        report["rounds"]["ch"] = {"ended": ended, "asked": n, "miss": miss}
        if miss:
            report["stuck"].append(f"challenge: answered rightly but missed {miss}")
    report["seconds"][str(R)] = round(time.time() - t0, 1)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", type=Path)
    ap.add_argument("--form", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--size", default="844x390")
    ap.add_argument("--wrong", action="store_true")
    ap.add_argument("--shots", action="store_true")
    ap.add_argument("--rounds", help="comma-separated round numbers (default: all, and the challenge)")
    args = ap.parse_args(argv)
    form = json.loads(args.form.read_text(encoding="utf-8"))
    w, h = (int(v) for v in args.size.lower().split("x"))
    rounds = [int(x) for x in args.rounds.split(",")] if args.rounds else None
    rep = play(args.page.resolve(), form, args.out, size=(w, h), wrong=args.wrong, shots=args.shots, rounds=rounds)
    print(json.dumps({k: rep[k] for k in ("ok", "stuck", "missing", "errors", "seconds")}, ensure_ascii=False))
    return 0 if rep["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
