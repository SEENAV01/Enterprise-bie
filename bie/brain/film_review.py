"""The per-line review page of a film (the review of 1 December 2026, task A6): every line of the film with three frames
of what the screen shows while it is spoken, the line itself and what the scene plan said the screen would show.

Navin, 1 December 2026: the faults of jobs p4 and g1 (SAM cuts in the wrong place, a panel over a third of the picture, a
story shown whole from its first line) were found only when Claude looked at every line; "kya fayda hua tumse batcheet
karne ka jab tumhe sahi galat ka hi anubhav na ho". So looking at every line becomes a BIE step, not a habit:

1. ``capture``: the film page is opened in a headless browser (Playwright, Apache-2.0) and, for every line, the player's
   test hook ``window.BIEFilm.state().go(shot, line)`` jumps to it; frames are taken at fixed offsets into the line.
2. ``page``: one HTML page, line by line: the number, the line, the plan's screen line and the frames, so a person (Navin,
   Claude) or a viewer model can judge each line on its own.
3. ``sheets``: the same as contact sheets (JPEG, six lines each) for a quick look on a phone.

The frames are of BIE's own film; nothing is fetched from outside.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

OFFSETS = (0.7, 2.4, 4.2)          # seconds into a line: as it starts, its middle, its end (most lines last 3 to 6 s)
VIEW = {"width": 1280, "height": 720}


def film_data(page_text: str) -> dict:
    """The player data (``const F=...;const NS=``) of a BIE film page."""
    start = page_text.index("const F=") + len("const F=")
    return json.loads(page_text[start:page_text.index(";const NS=", start)])


def lines_of(data: dict) -> list:
    """[(number from 1, shot index, line index in the shot, shot id, text)] in playing order."""
    out, n = [], 0
    for i, shot in enumerate(data.get("shots") or []):
        for k, sentence in enumerate(shot.get("sentences") or []):
            n += 1
            out.append((n, i, k, str(shot.get("id") or i), str(sentence.get("text") or "")))
    return out


def capture(page: Path, out: Path, offsets=OFFSETS, browser=None) -> list:
    """Frames of every line of the film ``page`` into ``out``: [{n, shot, k, id, text, frames: [file names], dur}]."""
    data = film_data(Path(page).read_text(encoding="utf-8"))
    rows = lines_of(data)
    durations = {(i, k): float(s.get("dur") or 0) for i, shot in enumerate(data.get("shots") or [])
                 for k, s in enumerate(shot.get("sentences") or [])}
    out.mkdir(parents=True, exist_ok=True)
    owned = browser is None
    if owned:
        from playwright.sync_api import sync_playwright
        play = sync_playwright().start()
        browser = play.chromium.launch()
    result = []
    try:
        tab = browser.new_page(viewport=VIEW)
        tab.goto(Path(page).resolve().as_uri())
        tab.wait_for_timeout(2500)
        for n, i, k, sid, text in rows:
            tab.evaluate("([i, k]) => window.BIEFilm.state().go(i, k)", [i, k])
            dur = durations.get((i, k)) or max(offsets)
            frames, waited = [], 0.0
            for offset in offsets:
                at = min(offset, max(0.3, dur - 0.2))
                if at > waited:
                    tab.wait_for_timeout(int((at - waited) * 1000))
                    waited = at
                name = f"{n:03d}-{len(frames)}.jpg"
                tab.screenshot(path=str(out / name), type="jpeg", quality=62)
                frames.append(name)
            result.append({"n": n, "shot": i, "k": k, "id": sid, "text": text, "frames": frames, "dur": round(dur, 2)})
    finally:
        if owned:
            browser.close()
            play.stop()
    return result


def page(rows: list, title: str, plan_notes: dict | None = None) -> str:
    """The review page: each line with its frames and the plan's screen line (``plan_notes``: {"n": note})."""
    notes = plan_notes or {}
    parts = [f"<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
             f"<title>{html.escape(title)}</title><style>body{{font:15px system-ui,sans-serif;margin:16px;background:#f6f4ee;"
             "color:#1d1d1b}h1{font-size:20px}.l{background:#fff;border-radius:10px;padding:10px 12px;margin:0 0 14px;"
             "box-shadow:0 1px 4px rgba(0,0,0,.08)}.t{font-weight:650}.p{color:#5a5a52;margin:4px 0 8px}.f{display:flex;gap:6px;"
             "flex-wrap:wrap}.f img{width:32%;min-width:220px;border-radius:6px}</style>",
             f"<h1>{html.escape(title)}</h1><p>Har line: uske teen frame (shuru, beech, aakhir) aur plan ne screen par kya "
             "kaha tha. Claude ki jaanch ke liye, BIE output ka hissa nahi.</p>"]
    for row in rows:
        note = str(notes.get(str(row["n"])) or "")
        if "ON SCREEN:" in note:
            note = note.split("ON SCREEN:", 1)[1].split(" TOOLS:", 1)[0].strip()
        parts.append(f"<div class=l id=l{row['n']}><div class=t>{row['n']}. [{html.escape(row['id'])}] "
                     f"{html.escape(row['text'])}</div>"
                     + (f"<div class=p>Plan: {html.escape(note)}</div>" if note else "")
                     + "<div class=f>" + "".join(f"<img loading=lazy src='{html.escape(f)}'>" for f in row["frames"])
                     + "</div></div>")
    return "\n".join(parts) + "\n"


def sheets(rows: list, folder: Path, per: int = 6, width: int = 1450) -> list:
    """Contact sheets of the frames, ``per`` lines each: the file names written."""
    from PIL import Image, ImageDraw, ImageFont
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    except OSError:
        font = ImageFont.load_default()
    tile = (width - 20) // 3
    tall = int(tile * 9 / 16)
    names = []
    for start in range(0, len(rows), per):
        chunk = rows[start:start + per]
        sheet = Image.new("RGB", (width, len(chunk) * (tall + 34)), (255, 255, 255))
        draw = ImageDraw.Draw(sheet)
        for j, row in enumerate(chunk):
            y = j * (tall + 34)
            draw.text((6, y + 6), f"L{row['n']} [{row['id']}] {row['text']}"[:150], fill=(0, 0, 0), font=font)
            for c, name in enumerate(row["frames"][:3]):
                with Image.open(folder / name) as frame:
                    sheet.paste(frame.convert("RGB").resize((tile, tall)), (5 + c * (tile + 5), y + 30))
        name = f"sheet{start // per}.jpg"
        sheet.save(folder / name, quality=70)
        names.append(name)
    return names


def review(page_path: Path, out: Path, title: str = "", plan_notes: dict | None = None) -> dict:
    """Frames, page and sheets of one film: {"lines", "page", "sheets"}."""
    rows = capture(Path(page_path), out)
    (out / "review.html").write_text(page(rows, title or Path(page_path).stem, plan_notes), encoding="utf-8")
    (out / "lines.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"lines": len(rows), "page": "review.html", "sheets": sheets(rows, out)}
