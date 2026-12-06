#!/usr/bin/env python3
"""The chhaya's rough storyboard (kacchi chitra-rekha): one small frame per teacher line, drawn by BIE's code from the
chhaya alone, with the line and one plain sentence of what is seen under it.

Navin, 6 December 2026, 09:26: "Abhi sirf shuruati testing aur bharosa banane ke liye (jaise 11.7.2 Calvin Cycle par)
mujhe kacchi chitra-rekha (storyboard) aur har line ka ek seedha vaakya saath mein dikhao, taaki bina poori film banaye
mujhe turant dikh jaye ki visual mein golden jaisi jaan hai ya nahi. Lekin jab BIE pakka ho jaye, tab mujhe har video
ki Chhaya check nahi karni."

A frame is not a picture of the film: it draws the line's world (its scale sets the ground), its things (a shape from
each thing's real shape, in its colour key), the thing that goes moving along its route (``raasta``), the change after
the line (``badlaav``), the line's action (``kriya``) as a mark, and what keeps moving behind the world's lines
(``peeche_chalti``). Above the frames: the life meter set beside Navin's golden 11.6.3a, the almaari (what BIE already
draws by code), the new saanche the lines asked for, BIE's check, and the time and tokens.

    python3 tools/chhaya_board.py --run <run folder with chhaya.json and SUMMARY.json> --out board.html
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import chhaya, film_almaari  # noqa: E402

W, H = 320, 200
DARK = {"kan", "anu", "koshika", "sharir", "dharti", "antariksh"}
GROUND = {"kan": ("#0c1630", "#1d2d57"), "anu": ("#0f1c33", "#20385d"), "koshika": ("#0e2a29", "#1f4c47"),
          "sharir": ("#2a1616", "#53302b"), "roz": ("#f6eedc", "#e6d4ae"), "lab": ("#eef2f5", "#d3dde5"),
          "bhoo": ("#ece2c9", "#cdbd92"), "dharti": ("#0d283a", "#2c5e79"), "antariksh": ("#05060f", "#1b1e3b"),
          "abstract": ("#f4f4f2", "#dededa")}
MOTION, FLOW = "#ff5a1f", "#3d9bff"
MORE_COLOURS = {"dhoosar": "#8c8f93", "taamba": "#b5652a", "bhoora": "#8b5a2b", "sunhera": "#e8b948",
                "hara-neela": "#1f8a8a", "jamuni": "#8e5bd0", "gehra neela": "#1d3f7a"}
SHAPES = (("band", r"membrane|jhilli|parat|deewaar|wall|patti\b"),
          ("person", r"insaan|vaigyanik|aadmi|aurat|log\b|person|scientist|bachch|calvin|teacher|haath"),
          ("sun", r"roshni|suraj|sun\b|light|lamp|kiran"),
          ("flask", r"nali|tube|flask|beaker|botal|bottle|bartan|jar\b|chlorella"),
          ("leaf", r"patta|patti|leaf|chloroplast|organelle|koshika|cell\b"),
          ("blob", r"enzyme|protein|machine|complex|pump|synthase|rubisco|engine|factory|kaarkhana"),
          ("dot", r"molecule|anu\b|atom|gola|gol\b|ion\b|electron|proton|kan\b|carbon|co₂|co2|bead|moti"))
KAAM_SHORT = {"samjhaana": "samjhaana", "yaad": "yaad", "daava": "daava", "sawaal": "sawaal ?", "jawab": "jawab",
              "kyun": "kyun", "naya shabd": "naya shabd", "matlab": "matlab", "galatfahmi": "galat soch ✕",
              "misaal": "misaal", "kahani": "kahani", "prayog": "prayog", "kareeb se": "kareeb se", "niyam": "niyam",
              "ishaara": "ishaara", "exam": "exam"}


def esc(text) -> str:
    return html.escape(str(text if text is not None else ""), quote=True)


def short(text, n: int) -> str:
    text = re.sub(r"\s+", " ", str(text or "")).strip()
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


def colour(thing: dict) -> str:
    """The thing's colour key as a screen colour: the first colour word of its ``rang``, else one from its name."""
    words = re.findall(r"[#\w-]+", str(thing.get("rang") or "").lower())
    for i in range(len(words)):
        for pair in (" ".join(words[i:i + 2]), words[i]):
            hit = MORE_COLOURS.get(pair) or film_almaari.resolve(pair)
            if hit:
                return hit
    hue = zlib.crc32(str(thing.get("naam") or "").encode()) % 360
    return f"hsl({hue} 62% 58%)"


def kind(thing: dict) -> str:
    text = f"{thing.get('naam') or ''} {thing.get('asli_shakal') or ''}".lower()
    for name, pattern in SHAPES:
        if re.search(pattern, text):
            return name
    return "box"


def shape(k: str, fill: str, line: str) -> str:
    """One thing's shape, centred on 0,0."""
    if k == "dot":
        return (f'<circle r="13" fill="{fill}" stroke="{line}" stroke-width="1.5"/>'
                f'<circle cx="-4" cy="-4" r="4" fill="#fff" opacity=".45"/>')
    if k == "blob":
        return (f'<path d="M-24 -6 C-24 -20 -8 -20 0 -14 C8 -22 26 -18 24 -2 C24 14 10 18 0 14 C-10 20 -24 12 -24 -6Z" '
                f'fill="{fill}" stroke="{line}" stroke-width="1.5"/><circle cx="6" cy="-4" r="4" fill="{line}" opacity=".35"/>')
    if k == "person":
        return (f'<circle cy="-14" r="7" fill="{fill}" stroke="{line}" stroke-width="1.5"/>'
                f'<path d="M-12 14 C-12 0 -6 -4 0 -4 C6 -4 12 0 12 14Z" fill="{fill}" stroke="{line}" stroke-width="1.5"/>')
    if k == "sun":
        rays = "".join(f'<line x1="0" y1="-15" x2="0" y2="-21" transform="rotate({a})" stroke="{fill}" stroke-width="2.5" '
                       f'stroke-linecap="round"/>' for a in range(0, 360, 45))
        return f'{rays}<circle r="11" fill="{fill}" stroke="{line}" stroke-width="1.5"/>'
    if k == "flask":
        return (f'<path d="M-6 -18 H6 V-6 L16 14 H-16 L-6 -6Z" fill="{fill}" stroke="{line}" stroke-width="1.5"/>'
                f'<path d="M-11 6 H11" stroke="#fff" opacity=".5"/>')
    if k == "leaf":
        return (f'<ellipse rx="28" ry="15" fill="{fill}" stroke="{line}" stroke-width="1.5"/>'
                f'<path d="M-18 0 H18 M-10 -6 V6 M0 -8 V8 M10 -6 V6" stroke="{line}" opacity=".45"/>')
    return f'<rect x="-14" y="-14" width="28" height="28" rx="7" fill="{fill}" stroke="{line}" stroke-width="1.5"/>'


def label(x: float, y: float, text: str, ink: str, ground: str, size: int = 12, weight: int = 600) -> str:
    return (f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" font-size="{size}" font-weight="{weight}" fill="{ink}" '
            f'stroke="{ground}" stroke-width="4" paint-order="stroke">{esc(text)}</text>')


def _same(a: str, b: str) -> bool:
    return chhaya._key(a) == chhaya._key(b)


def frame(row: dict, world: dict, things: dict, uid: str) -> str:
    """The SVG frame of one line."""
    scale = world.get("scale") or "abstract"
    g0, g1 = GROUND.get(scale, GROUND["abstract"])
    dark = scale in DARK
    ink, ground = ("#f3f1ec", g0) if dark else ("#17181b", g0)
    line = "#0b0c0e" if not dark else "#e9e6df"
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(row.get("dekhna"))}" xmlns="http://www.w3.org/2000/svg">',
             f'<defs><linearGradient id="{uid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{g0}"/>'
             f'<stop offset="1" stop-color="{g1}"/></linearGradient><marker id="{uid}a" viewBox="0 0 10 10" refX="8" '
             f'refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" '
             f'fill="{MOTION}"/></marker></defs>', f'<rect width="{W}" height="{H}" fill="url(#{uid}g)"/>']
    names = [n for n in row.get("cheezein") or [] if n in things][:4]
    bands = [n for n in names if kind(things[n]) == "band"]
    solid = [n for n in names if n not in bands]
    for i, n in enumerate(bands[:1]):
        parts.append(f'<rect x="0" y="138" width="{W}" height="12" fill="{colour(things[n])}" opacity=".85"/>'
                     f'<rect x="0" y="138" width="{W}" height="12" fill="none" stroke="{line}" stroke-opacity=".4"/>')
        parts.append(f'<text x="{W - 8}" y="134" text-anchor="end" font-size="11" font-weight="600" fill="{ink}" '
                     f'stroke="{ground}" stroke-width="4" paint-order="stroke">{esc(short(n, 22))}</text>')
    flow = str(world.get("peeche_chalti") or "").strip()
    if flow:
        wave = "M0 160 C40 153 80 167 120 160 S200 153 240 160 S300 167 320 160"
        parts.append(f'<path d="{wave}" fill="none" stroke="{FLOW}" stroke-width="2" stroke-dasharray="3 5" opacity=".7"/>')
        for k in range(3):
            parts.append(f'<circle r="3.5" fill="{FLOW}"><animateMotion dur="6s" begin="{-2 * k}s" repeatCount="indefinite" '
                         f'path="{wave}"/></circle>')
    trip = [p.strip() for p in str(row.get("raasta") or "").split("→") if p.strip()]
    verb = row.get("kriya") or ""
    loop = len(trip) >= 3 and _same(trip[0], trip[-1])
    focus = (W / 2, 88)
    if len(trip) >= 2:
        stations = trip[:-1] if loop else trip
        k = len(stations)
        if loop:
            import math
            pts = [(160 + 108 * math.cos(math.pi + 2 * math.pi * i / k), 104 + 30 * math.sin(math.pi + 2 * math.pi * i / k))
                   for i in range(k)]
            path = "M52 104 A108 30 0 1 1 268 104 A108 30 0 1 1 52 104"
        else:
            pts = [(50 + i * (220 / (k - 1)), 116 if i % 2 == 0 else 98) for i in range(k)]
            path = f"M{pts[0][0]:.0f} {pts[0][1]:.0f}" + "".join(
                f" Q{(a[0] + b[0]) / 2:.0f} {min(a[1], b[1]) - 22:.0f} {b[0]:.0f} {b[1]:.0f}" for a, b in zip(pts, pts[1:]))
        mover = solid[0] if solid else (names[0] if names else "")
        carrier = solid[1] if mover and verb == "le jaana" and len(solid) > 1 else ""
        others = [n for n in solid if n not in (mover, carrier)]
        at_station = {}
        for n in others:                       # a thing the route goes to stands at its station ("RuBisCO ki jagah")
            key = chhaya._norm(n)
            for i, name in enumerate(stations):
                place = chhaya._norm(name)
                if key and place and (key in place or place in key) and i not in at_station.values():
                    at_station[n] = i
                    break
        for n, i in at_station.items():
            parts.append(f'<g transform="translate({pts[i][0]:.0f} {pts[i][1]:.0f}) scale(.9)">'
                         f'{shape(kind(things[n]), colour(things[n]), line)}</g>')
        parts.append(f'<path d="{path}" fill="none" stroke="{MOTION}" stroke-width="2.5" stroke-dasharray="6 5" '
                     f'marker-end="{"" if loop else f"url(#{uid}a)"}"/>')
        for (x, y), name in zip(pts, stations):
            parts.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{ground}" stroke="{MOTION}" stroke-width="2"/>')
            parts.append(label(x, y + 20, short(name, 14), ink, ground, 12, 500))
        if mover:
            m = things[mover]
            body = shape(kind(m), colour(m), line)
            if carrier:
                body = f'<g transform="translate(0 16) scale(.8)">{shape(kind(things[carrier]), colour(things[carrier]), line)}</g>' + body
            end = pts[0] if loop else pts[-1]
            parts.append(f'<g opacity=".3" transform="translate({end[0]:.0f} {end[1]:.0f})">{shape(kind(m), colour(m), line)}</g>')
            parts.append(f'<g>{body}{label(0, -20, short(mover, 18), ink, ground)}<animateMotion '
                         f'dur="{4.5 if loop else 3.2}s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.8;1" '
                         f'calcMode="linear" path="{path}"/></g>')
            focus = (pts[0][0], pts[0][1])
        rest = [n for n in others if n not in at_station][:3]
        for i, n in enumerate(rest):                # three across the top, 80 apart; a label stays inside its own 80
            x = W - 40 - i * 80
            parts.append(f'<g transform="translate({x} 20) scale(.6)">{shape(kind(things[n]), colour(things[n]), line)}</g>')
            parts.append(label(x, 44, short(n, 10), ink, ground, 11, 500))
    else:
        k = len(solid)
        xs = [W / 2] if k == 1 else [52 + i * ((W - 104) / (k - 1)) for i in range(k)]
        two_rows = k >= 4                             # neighbours' labels sit on two rows, so each has twice the room
        room = (W - 104) / (k - 1) * (2 if two_rows else 1) if k > 1 else W
        chars = max(6, min(16, int(room / 7)))
        for i, (x, n) in enumerate(zip(xs, solid)):
            parts.append(f'<g transform="translate({x:.0f} 88)">{shape(kind(things[n]), colour(things[n]), line)}</g>')
            parts.append(label(x, 124 + (16 if two_rows and i % 2 else 0), short(n, chars), ink, ground))
        if solid:
            focus = (xs[0], 88)
    parts.append(mark(verb, focus, solid, ink, ground, uid))
    change = str(row.get("badlaav") or "").strip()
    if change:
        parts.append(f'<rect x="0" y="{H - 30}" width="{W}" height="30" fill="{ground}" opacity=".82"/>')
        parts.append(f'<text x="10" y="{H - 10}" font-size="12" font-weight="600" fill="{ink}">✦ {esc(short(change, 46))}</text>')
    parts.append("</svg>")
    return "".join(parts)


def mark(verb: str, focus: tuple, solid: list, ink: str, ground: str, uid: str) -> str:
    """The line's action as a mark on its first thing."""
    x, y = focus
    if verb == "chamakna":
        return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="none" stroke="#ffd34d" stroke-width="3">'
                f'<animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    if verb == "ghoomna":
        return (f'<g><path d="M{x + 24:.0f} {y:.0f} A24 24 0 1 1 {x:.0f} {y - 24:.0f}" fill="none" stroke="{MOTION}" '
                f'stroke-width="2.5" marker-end="url(#{uid}a)"/><animateTransform attributeName="transform" type="rotate" '
                f'from="0 {x:.0f} {y:.0f}" to="360 {x:.0f} {y:.0f}" dur="3s" repeatCount="indefinite"/></g>')
    if verb == "failna":
        return "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="none" stroke="{MOTION}" stroke-width="2">'
                       f'<animate attributeName="r" values="6;48" dur="2.4s" begin="{-0.8 * i}s" repeatCount="indefinite"/>'
                       f'<animate attributeName="opacity" values=".9;0" dur="2.4s" begin="{-0.8 * i}s" '
                       f'repeatCount="indefinite"/></circle>' for i in range(3))
    if verb == "tootna":
        bits = "".join(f'<circle r="3" fill="{MOTION}"><animateMotion dur="1.8s" repeatCount="indefinite" '
                       f'path="M{x:.0f} {y:.0f} l{dx} {dy}"/></circle>' for dx, dy in ((26, -18), (-24, -14), (4, 26)))
        return f'<path d="M{x - 10:.0f} {y - 16:.0f} l8 10 l-6 6 l10 10" fill="none" stroke="{ink}" stroke-width="2.5"/>' + bits
    if verb == "judna" and len(solid) >= 1:
        return (f'<g><text x="{x + 34:.0f}" y="{y - 18:.0f}" font-size="22" font-weight="800" fill="{MOTION}" stroke="{ground}" '
                f'stroke-width="4" paint-order="stroke">+</text><animate attributeName="opacity" values="1;.3;1" dur="1.4s" '
                f'repeatCount="indefinite"/></g>')
    if verb == "ginna":
        return "".join(f'<circle cx="{20 + 14 * i}" cy="20" r="5" fill="{MOTION}"><animate attributeName="opacity" '
                       f'values="0;0;1;1" keyTimes="0;{0.2 * i:.1f};{0.2 * i + 0.01:.2f};1" dur="2.4s" '
                       f'repeatCount="indefinite"/></circle>' for i in range(4))
    if verb == "bharna-khaali":
        return (f'<rect x="{W - 22}" y="56" width="12" height="80" rx="3" fill="none" stroke="{ink}" stroke-width="1.5"/>'
                f'<rect x="{W - 20}" width="8" fill="{FLOW}"><animate attributeName="height" values="4;76;76" dur="3s" '
                f'repeatCount="indefinite"/><animate attributeName="y" values="132;60;60" dur="3s" repeatCount="indefinite"/></rect>')
    if verb == "mitna":
        return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="20" fill="{ground}"><animate attributeName="opacity" values="0;.85;.85" '
                f'dur="2.4s" repeatCount="indefinite"/></circle>')
    if verb == "khulna-band":
        return (f'<path d="M{x - 26:.0f} {y - 16:.0f} q-8 16 0 32 M{x + 26:.0f} {y - 16:.0f} q8 16 0 32" fill="none" '
                f'stroke="{MOTION}" stroke-width="3"><animateTransform attributeName="transform" type="scale" values="1;1.12;1" '
                f'dur="1.6s" repeatCount="indefinite" additive="sum"/></path>')
    if verb == "pakadna-chhodna":
        return (f'<path d="M{x + 30:.0f} {y - 10:.0f} q-12 10 0 20" fill="none" stroke="{MOTION}" stroke-width="3">'
                f'<animateTransform attributeName="transform" type="translate" values="10 0;0 0;10 0" dur="1.8s" '
                f'repeatCount="indefinite"/></path>')
    if verb == "roop badalna":
        return (f'<path d="M{x + 22:.0f} {y:.0f} C{x + 44:.0f} {y - 22:.0f} {x + 66:.0f} {y - 22:.0f} {x + 82:.0f} {y:.0f}" '
                f'fill="none" stroke="{MOTION}" stroke-width="2.5" marker-end="url(#{uid}a)"/>'
                f'<text x="{x + 96:.0f}" y="{y + 5:.0f}" font-size="18" fill="{MOTION}">✦</text>')
    if verb == "dhoondhna":
        return (f'<g><circle r="11" fill="none" stroke="{ink}" stroke-width="2.5"/><line x1="8" y1="8" x2="17" y2="17" '
                f'stroke="{ink}" stroke-width="3"/><animateMotion dur="4s" repeatCount="indefinite" '
                f'path="M60 90 C120 60 200 120 260 90 C200 60 120 120 60 90"/></g>')
    if verb == "naapna":
        ticks = "".join(f'<line x1="{60 + 20 * i}" y1="150" x2="{60 + 20 * i}" y2="{144 if i % 2 else 140}" stroke="{ink}"/>'
                        for i in range(11))
        return f'<line x1="60" y1="150" x2="260" y2="150" stroke="{ink}" stroke-width="1.5"/>{ticks}'
    if verb in ("dikhna", "bas dikhana"):
        return (f'<g transform="translate(18 18)" opacity=".85"><path d="M-10 0 Q0 -8 10 0 Q0 8 -10 0Z" fill="none" '
                f'stroke="{ink}" stroke-width="1.5"/><circle r="2.5" fill="{ink}"/></g>')
    return ""


def cells(tags: dict, texts: list, film_no: int) -> str:
    worlds = {w.get("naam"): w for w in tags.get("duniya") or []}
    things = {t.get("naam"): t for t in tags.get("vastu_kosh") or []}
    out, last = [], None
    for row in sorted(tags.get("lines") or [], key=lambda r: r.get("n") or 0):
        n = row.get("n") or 0
        world = worlds.get(row.get("duniya")) or {}
        new_world = row.get("duniya") != last
        last = row.get("duniya")
        live = chhaya.happening(row)
        kaam = row.get("kaam")
        kaam = [kaam] if isinstance(kaam, str) else (kaam or [])
        chips = "".join(f'<span class="chip">{esc(KAAM_SHORT.get(k, k))}</span>' for k in kaam)
        chips += f'<span class="chip verb">{esc(row.get("kriya"))}: “{esc(row.get("shabd"))}”</span>'
        new = str(row.get("naya") or "").strip()
        text = texts[n - 1] if 0 < n <= len(texts) else ""
        out.append(
            f'<article class="cell" data-still="{0 if live else 1}" data-naya="{1 if new else 0}">'
            f'<div class="frame">{frame(row, world, things, f"f{film_no}l{n}")}</div>'
            f'<p class="where"><b>#{n}</b> {esc(row.get("duniya"))}{" · nayi duniya" if new_world else ""}'
            f'{"" if live else " · <i>kuch nahi hilta</i>"}</p>'
            f'<p class="see">{esc(row.get("dekhna"))}</p><p class="say">{esc(text)}</p><div class="chips">{chips}</div>'
            + (f'<p class="new">Naya saancha chahiye: {esc(new)}</p>' if new else "") + "</article>")
    return "".join(out)


def meter(label_text: str, now: float, gold: float, unit: str, note: str) -> str:
    top = max(now, gold, 1)
    return (f'<div class="meter"><p class="mlabel">{esc(label_text)}</p>'
            f'<div class="bar"><span style="width:{100 * now / top:.0f}%"></span><b>{esc(unit.format(now))}</b></div>'
            f'<div class="bar gold"><span style="width:{100 * gold / top:.0f}%"></span><b>{esc(unit.format(gold))}</b></div>'
            f'<p class="mnote">{esc(note)}</p></div>')


def page(bundle: dict, summary: dict | None = None, reference: dict | None = None) -> str:
    """The whole storyboard page of a chhaya bundle (``bie.chhaya/1``)."""
    films = bundle.get("films") or {}
    tags_list = [f["tags"] for f in films.values()]
    j = chhaya.jaan(tags_list)
    g = chhaya.golden_jaan()
    kosh = tags_list[0] if tags_list else {}
    shelf = chhaya.almaari(kosh)
    code = [s for s in shelf if s["kind"] == "code"]
    painted = [s for s in shelf if s["kind"] == "picture"]
    new_things = [s for s in shelf if s["kind"] == "naya"]
    asked = chhaya.naye({k: f["tags"] for k, f in films.items()})
    problems = bundle.get("problems") or []
    heading = bundle.get("heading") or ""
    title = bundle.get("title") or ""
    summary = summary or {}
    usage = summary.get("usage") or {}
    lines = j["lines"] or 1
    cost = ""

    def cost_row(name, n, minutes, tin, tout):
        n = n or 1
        return (f'<tr><td>{esc(name)}</td><td>{n}</td><td>{float(minutes or 0):.1f} min</td>'
                f'<td>{60 * float(minutes or 0) / n:.1f} s</td><td>{tin / 1e5:.1f} lakh</td><td>{tout / 1e3:.0f} hazaar</td>'
                f'<td>{tin / n / 1e3:.1f} + {tout / n / 1e3:.2f} hazaar</td></tr>')
    if summary:
        cost = cost_row("Yeh chhaya", j["lines"], summary.get("minutes"), usage.get("input_tokens", 0),
                        usage.get("output_tokens", 0))
    if reference:
        cost += cost_row(reference.get("label") or "", reference.get("lines"), reference.get("minutes"),
                         reference.get("input", 0), reference.get("output", 0))
    sections = "".join(
        f'<section class="film"><h2>{esc(fid)} <span>{esc(f.get("title") or "")} · {len(f["tags"].get("lines") or [])} lines'
        f'</span></h2><div class="grid">{cells(f["tags"], f.get("lines") or [], i)}</div></section>'
        for i, (fid, f) in enumerate(films.items()))
    shelf_rows = "".join(f'<li class="{s["kind"]}"><b>{esc(s["naam"])}</b><span>{esc(s["where"])}</span></li>' for s in shelf)
    asked_rows = "".join(f'<li><b>{esc(a["film"])} #{a["n"]}</b> {esc(a["naya"])}</li>' for a in asked) or \
        "<li>Koi nahi: har line aaj ke saanchon mein baith gayi.</li>"
    check_rows = "".join(f"<li>{esc(p)}</li>" for p in problems[:40]) or "<li>0 galti: har line suchi ke naamon mein.</li>"
    data = {"lines": j["lines"], "happening": j["happening"]}
    return (TEMPLATE.replace("{{TITLE}}", esc(f"Chhaya {heading}".strip()))
            .replace("{{HEADING}}", esc(heading)).replace("{{SUBTITLE}}", esc(title))
            .replace("{{FINDING}}", esc(f"{j['lines']} lines mein se {j['happening']} mein kuch chalta, banta ya badalta "
                                         f"dikhta hai ({j['happening_percent']}%); aapke golden 11.6.3a mein "
                                         f"{g['happening_percent']}%."))
            .replace("{{FILMS}}", str(len(films))).replace("{{LINES}}", str(j["lines"]))
            .replace("{{PROBLEMS}}", str(len(problems))).replace("{{NAYE}}", str(len(asked)))
            .replace("{{METERS}}", meter("Lines jinmein kuch hota dikhe", j["happening_percent"], g["happening_percent"],
                                         "{:.0f}%", f"{j['trips']} safar, {j['changes']} badlaav")
                     + meter("Duniya jinke peeche kuch chalta rahe", 100 * j["worlds_flowing"] / max(j["worlds"], 1),
                             100 * g["worlds_flowing"] / max(g["worlds"], 1), "{:.0f}%",
                             f"{j['worlds_flowing']} / {j['worlds']} duniya (golden {g['worlds_flowing']} / {g['worlds']})")
                     + meter("Sawaal chaal se (card nahi)", 100 * j["asks_by_action"] / max(j["asks"], 1),
                             100 * g["asks_by_action"] / max(g["asks"], 1), "{:.0f}%",
                             f"{j['asks_by_action']} / {j['asks']} sawaal (golden {g['asks_by_action']} / {g['asks']})")
                     + meter("Misaal, kahani, prayog ki lines", 100 * (j["misaal"] + j["kahani"] + j["prayog"]) / lines,
                             100 * (g["misaal"] + g["kahani"] + g["prayog"]) / max(g["lines"], 1), "{:.0f}%",
                             f"misaal {j['misaal']}, kahani {j['kahani']}, prayog {j['prayog']}"))
            .replace("{{SHELF_COUNTS}}", esc(f"{len(code)} cheezein BIE code se banata hai, {len(painted)} ki tasveer "
                                             f"pehle bani hai, {len(new_things)} nayi"))
            .replace("{{SHELF}}", shelf_rows).replace("{{ASKED}}", asked_rows).replace("{{CHECK}}", check_rows)
            .replace("{{COST}}", cost or '<tr><td colspan="7">Samay ka hisaab is run mein nahi</td></tr>')
            .replace("{{SECTIONS}}", sections).replace("{{DATA}}", json.dumps(data)))


TEMPLATE = """<title>{{TITLE}}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap" rel="stylesheet">
<style>
/* VOICE everyday work: a review sheet Navin reads on a tablet
   IDEA a director's storyboard pad: numbered panels, the line under each, motion in marker orange
   PICTURE the panels themselves, drawn by BIE from the chhaya; above them the life meter beside the golden
   COLOUR white paper, near-black ink, marker orange for what moves, sky blue for what keeps flowing behind
   TYPE Archivo wide 800 for heads, Archivo for text
   LAYOUT title and key counts in one row, meters in a band, then three panels a row (two at 720px, one on a phone) */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#121316);--ink:light-dark(#15171a,#eceae5);--soft:light-dark(#5b5f66,#a7abb2);--rule:light-dark(#e3e3e0,#2c2e33);--card:light-dark(#ffffff,#1a1b1f);--mo:#ff5a1f;--fl:#3d9bff;--gold:light-dark(#b98a1e,#e2b64a)}
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Archivo,system-ui,sans-serif;overflow-x:clip}
.band{padding-block:clamp(20px,3vw,40px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1240px;margin:0 auto}
.top{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:24px;align-items:end;border-bottom:3px solid var(--ink);padding-bottom:18px}
h1{font-size:clamp(34px,5vw,52px);line-height:1.05;letter-spacing:-.02em;font-weight:800;font-stretch:112%;margin:0 0 8px}
.sub{color:var(--soft);margin:0}
.finding{font-size:clamp(18px,2.2vw,22px);font-weight:600;margin:14px 0 0;max-width:60ch}
.counts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.counts div{border-left:3px solid var(--mo);padding-left:10px}
.counts b{display:block;font-size:30px;font-weight:800;font-stretch:112%;line-height:1}
.counts span{font-size:13px;color:var(--soft)}
.meters{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px 28px;margin-top:22px}
.mlabel{font-weight:700;margin:0 0 6px}
.bar{position:relative;height:22px;background:color-mix(in srgb,var(--ink) 8%,transparent);border-radius:4px;margin-bottom:4px;display:flex;align-items:center}
.bar span{position:absolute;inset:0 auto 0 0;background:var(--mo);border-radius:4px}
.bar.gold span{background:var(--gold)}
.bar b{position:relative;margin-left:auto;padding-right:8px;font-size:13px}
.mnote{font-size:13px;color:var(--soft);margin:4px 0 0}
.key{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px;color:var(--soft);margin-top:16px}
.key i{display:inline-block;width:14px;height:4px;border-radius:2px;vertical-align:middle;margin-right:6px}
.tools{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0}
button{font:600 14px Archivo,sans-serif;padding:10px 14px;min-height:44px;border-radius:8px;border:1.5px solid var(--ink);background:var(--card);color:var(--ink);cursor:pointer}
button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.film h2{font-size:24px;font-weight:800;font-stretch:112%;letter-spacing:-.01em;margin:8px 0 14px;border-top:1px solid var(--rule);padding-top:18px}
.film h2 span{font-size:15px;font-weight:500;color:var(--soft);font-stretch:100%}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.cell{background:var(--card);border:1px solid var(--rule);border-radius:10px;overflow:hidden;display:flex;flex-direction:column}
.cell[hidden]{display:none}
.frame svg{display:block;width:100%;height:auto}
.cell p{margin:0;padding:0 12px}
.where{font-size:13px;color:var(--soft);padding-top:10px!important}
.where i{color:var(--mo);font-style:normal;font-weight:700}
.see{font-weight:700;padding-top:4px!important}
.say{font-size:14px;color:var(--soft);padding-top:6px!important}
.chips{display:flex;flex-wrap:wrap;gap:6px;padding:10px 12px 12px}
.chip{font-size:13px;border:1px solid var(--rule);border-radius:999px;padding:2px 9px}
.chip.verb{border-color:var(--mo)}
.new{background:color-mix(in srgb,var(--mo) 14%,transparent);font-size:14px;font-weight:600;padding:8px 12px!important}
.lists{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.cost{margin-top:22px}
.cost h3{font-size:18px;margin:0}
.lists h3{font-size:18px;margin:0 0 6px}
.lists ul{list-style:none;margin:0;padding:0;font-size:14px}
.lists li{padding:6px 0;border-bottom:1px solid var(--rule);display:grid;gap:2px}
.lists li span{color:var(--soft);font-size:13px}
.lists li.code b{color:var(--fl)}
.lists li.naya b{color:var(--mo)}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:14px;margin-top:8px}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--rule);white-space:nowrap}
th{font-size:13px;color:var(--soft);font-weight:600}
details{margin-top:6px}
@media(max-width:1000px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.lists{grid-template-columns:minmax(0,1fr)}}
@media(max-width:640px){.top{grid-template-columns:minmax(0,1fr)}.grid{grid-template-columns:minmax(0,1fr)}table{font-size:13px}th,td{padding:6px 4px}}
</style>
<header class="band"><div class="wrap">
<div class="top"><div><h1>Chhaya {{HEADING}}</h1><p class="sub">{{SUBTITLE}} · kacchi chitra-rekha, BIE ke code ne chhaya se banayi · script nahi badli</p></div>
<div class="counts"><div><b>{{FILMS}}</b><span>films</span></div><div><b>{{LINES}}</b><span>lines</span></div><div><b>{{PROBLEMS}}</b><span>code ki galti</span></div><div><b>{{NAYE}}</b><span>naye saanche</span></div></div></div>
<p class="finding">{{FINDING}}</p>
<div class="meters">{{METERS}}</div>
<div class="cost"><h3>Samay aur token</h3><div class="scroll"><table><thead><tr><th></th><th>Lines</th><th>Samay</th><th>Har line</th><th>Token andar</th><th>Token bahar</th><th>Token har line</th></tr></thead><tbody>{{COST}}</tbody></table></div><p class="mnote">Samay: BIE ke writer ka likhne ka samay (VM ki taiyari alag). Token andar mein woh bhi hai jo AI har baari dobara padhta hai.</p></div>
<div class="key"><span><i style="background:var(--mo)"></i>yeh chhaya</span><span><i style="background:var(--gold)"></i>golden 11.6.3a</span><span><i style="background:var(--mo);height:2px"></i>narangi: jo chalta hai, uska raasta</span><span><i style="background:var(--fl);height:2px"></i>neela: peeche chalti cheez</span><span>✦ badlaav (baad ki haalat)</span></div>
<div class="tools"><button id="all" aria-pressed="true">Sab lines</button><button id="still" aria-pressed="false">Sirf jinmein kuch nahi hilta</button><button id="naya" aria-pressed="false">Naya saancha</button><button id="pause" aria-pressed="false">Chalna roko</button></div>
</div></header>
<main class="band"><div class="wrap">{{SECTIONS}}</div></main>
<footer class="band"><div class="wrap lists">
<div><h3>Almaari</h3><p class="mnote">{{SHELF_COUNTS}}. Pehle bani tasveer niyam D8 se sirf seekhne ke liye hai, copy nahi.</p><details><summary>Har cheez</summary><ul>{{SHELF}}</ul></details></div>
<div><h3>Naye saanche</h3><ul>{{ASKED}}</ul><h3 style="margin-top:18px">BIE ki jaanch</h3><ul>{{CHECK}}</ul></div>
</div></footer>
<script>
{
const DATA={{DATA}};
const cells=[...document.querySelectorAll('.cell')];
const btns={all:document.getElementById('all'),still:document.getElementById('still'),naya:document.getElementById('naya')};
const show=(k)=>{for(const [n,b] of Object.entries(btns))b.setAttribute('aria-pressed',String(n===k));for(const c of cells){c.hidden=k==='still'?c.dataset.still!=='1':k==='naya'?c.dataset.naya!=='1':false;}};
for(const [n,b] of Object.entries(btns))b.addEventListener('click',()=>show(n));
const pause=document.getElementById('pause');
const svgs=[...document.querySelectorAll('.frame svg')];
const setPaused=(p)=>{pause.setAttribute('aria-pressed',String(p));pause.textContent=p?'Chalne do':'Chalna roko';for(const s of svgs){try{p?s.pauseAnimations():s.unpauseAnimations();}catch(e){}}};
pause.addEventListener('click',()=>setPaused(pause.getAttribute('aria-pressed')!=='true'));
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)setPaused(true);
document.documentElement.dataset.lines=String(DATA.lines);
}
</script>
"""


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--run", required=True, help="a run folder holding chhaya.json (and SUMMARY.json)")
    parser.add_argument("--out", required=True)
    parser.add_argument("--reference", default="", help="JSON: {label, minutes, input, output, lines} to set the cost beside")
    args = parser.parse_args(argv)
    run = Path(args.run)
    bundle = json.loads((run / "chhaya.json").read_text(encoding="utf-8"))
    summary = json.loads((run / "SUMMARY.json").read_text(encoding="utf-8")) if (run / "SUMMARY.json").exists() else None
    reference = json.loads(args.reference) if args.reference else None
    Path(args.out).write_text(page(bundle, summary, reference), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
