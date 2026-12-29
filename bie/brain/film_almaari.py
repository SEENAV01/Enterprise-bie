"""BIE's film cupboard (almaari), part 1: colours, marks, formulas and hand-drawn lines that any film may use.

Navin, 3 December 2026, 12:32: "yeh hara rango ka code hua ... aur bhi kayi basic cheejen effects, tools, code, jo
kahi na kahi videos mein use honge hi ... achhe se sochke yeh sab ki libraries bhi jod do" (and 13:03, "Haan kar do",
to part 1). Until now a film could draw a sketch in five named styles and move a molecule in six named colours; the
11.6.3c script asked for green arrows and BIE had none. Part 1 gives every film:

- **colours**: any colour by name (English or Hinglish: "green", "hara", "narangi") or as "#rrggbb", on a sketch, a
  moving thing, a big word and a count's beads (``resolve``);
- **marks** (nishaan): 74 clean icons (a tick, a cross, a clock, a bulb, a lock, a flame ...) from Lucide (ISC), by
  their name or a Hinglish one ("sahi", "galat", "ghadi"), drawn as a sketch of kind ``icon``; a ring (``ring``) round
  a thing;
- **formulas**: a chemical equation or a formula in TeX with mhchem (``\\ce{2H2O -> O2 + 4H+ + 4e-}``), drawn when
  the film is built by MathJax (Apache-2.0) into a self-contained SVG; no MathJax code goes into the film;
- **hand-drawn lines**: ``hand: true`` on a line, an arrow, a measure, steps, a ring or a cloud draws it with rough.js
  (MIT), as if by hand.

What goes into a film page is only what that film uses (Navin, 12:40: "kya kahan lagega yeh to film bante waqt hi decide
ho jata hai"): the icons it names, the formulas it writes, and rough.js only when a sketch is hand-drawn. Every file and
package is pinned, with its licence, in ``bie/brain/almaari/LICENCES.json``.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).with_name("almaari")
LEDGER = json.loads((HERE / "LICENCES.json").read_text(encoding="utf-8"))
ICON_FILE = json.loads((HERE / "icons.json").read_text(encoding="utf-8"))
ICONS = ICON_FILE["icons"]
ICON_ALIASES = ICON_FILE["aliases"]
ICON_TAGS = {"path": ("d",), "circle": ("cx", "cy", "r"), "line": ("x1", "y1", "x2", "y2"),
             "rect": ("x", "y", "width", "height", "rx", "ry")}
MATHJAX = "3.2.2"                    # mathjax-full, Apache-2.0, pinned (LICENCES.json)
HEX = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
# one name, many spellings: the colour a script or a planner names, in English or Hinglish
PALETTE = {
    "red": "#e0453a", "laal": "#e0453a", "lal": "#e0453a",
    "green": "#3fa34d", "hara": "#3fa34d", "hari": "#3fa34d", "hare": "#3fa34d",
    "dark green": "#1f6b32", "gehra hara": "#1f6b32", "lime": "#9bd23c",
    "blue": "#3b82d6", "neela": "#3b82d6", "neeli": "#3b82d6", "neele": "#3b82d6",
    "sky": "#5fc2ef", "aasmani": "#5fc2ef", "navy": "#1d3f7a",
    "yellow": "#f5d03b", "peela": "#f5d03b", "peeli": "#f5d03b", "peele": "#f5d03b",
    "orange": "#f08a2b", "narangi": "#f08a2b", "amber": "#e8a33d",
    "pink": "#ee6fae", "gulabi": "#ee6fae", "magenta": "#d63aa8",
    "purple": "#8e5bd0", "baingani": "#8e5bd0", "violet": "#7b3fb5",
    "brown": "#8b5a2b", "bhura": "#8b5a2b", "bhure": "#8b5a2b", "copper": "#b5652a", "rust": "#b5532a",
    "teal": "#1f8a8a", "cyan": "#26b5c9",
    "grey": "#8c8f93", "gray": "#8c8f93", "sleti": "#8c8f93",
    "black": "#1d1d1f", "kaala": "#1d1d1f", "kaali": "#1d1d1f",
    "white": "#f6f6f2", "safed": "#f6f6f2",
    "gold": "#e8b948", "sunehra": "#e8b948", "silver": "#c3c7cc", "chandi": "#c3c7cc",
    "cream": "#f3e7c9", "maroon": "#7d1f2b", "olive": "#7a8a2e",
}
# the six named colours the player always had: kept as names (its moving things have their own three-shade looks)
LEGACY = ("gold", "green", "blue", "red", "white", "purple")
HAND_KINDS = ("line", "steps", "arrow", "measure", "ring", "cloud")
NEW_KINDS = ("icon", "ring", "formula")


def resolve(colour) -> str | None:
    """A colour as "#rrggbb", or None when it is not a colour."""
    text = str(colour or "").strip()
    if HEX.match(text):
        if len(text) == 4:
            text = "#" + "".join(c * 2 for c in text[1:])
        return text.lower()
    return PALETTE.get(text.lower())


def for_player(colour, keep_legacy: bool = True):
    """What the player gets: a legacy name as it is (its own looks), anything else as "#rrggbb"."""
    if not colour:
        return colour
    if keep_legacy and str(colour) in LEGACY:
        return colour
    return resolve(colour) or colour


def icon_name(name) -> str | None:
    text = str(name or "").strip().lower()
    text = ICON_ALIASES.get(text, text)
    return text if text in ICONS else None


def icon_svg(name) -> str:
    """The icon's inside as SVG elements on a 24 x 24 box: only the four plain shapes and their geometry."""
    real = icon_name(name)
    if not real:
        return ""
    parts = []
    for tag, attrs in ICONS[real]:
        if tag not in ICON_TAGS:
            continue
        kept = " ".join(f'{k}="{_number_or_path(k, attrs[k])}"' for k in ICON_TAGS[tag] if k in attrs)
        parts.append(f"<{tag} {kept}/>")
    return "".join(parts)


def _number_or_path(key: str, value) -> str:
    text = str(value)
    allowed = r"[0-9eE.,\- MmLlHhVvCcSsQqTtAaZz]+" if key == "d" else r"-?[0-9.]+"
    if not re.fullmatch(allowed, text):
        raise ValueError(f"icon attribute {key}={text!r} is not plain geometry")
    return text


def sketches(film_or_data: dict):
    """Every sketch item of a film form or of the player's data."""
    for shot in film_or_data.get("shots") or []:
        for sentence in shot.get("sentences") or []:
            for item in sentence.get("sketch") or []:
                yield item


def formulas(film_or_data: dict) -> list:
    return sorted({str(it.get("text") or "") for it in sketches(film_or_data) if it.get("kind") == "formula"
                   and str(it.get("text") or "").strip()})


def problems(film: dict) -> list:
    """The cupboard's own checks on a form: real colours, known icons, a formula's text, hand only where it draws."""
    out = []
    for n, shot in enumerate(film.get("shots") or [], 1):
        sid = shot.get("id") or f"shot {n}"
        for k, sentence in enumerate(shot.get("sentences") or [], 1):
            where = f"{sid} sentence {k}"
            things = [("sketch", it) for it in sentence.get("sketch") or []] + \
                [("move", m) for m in sentence.get("moves") or []] + [("word", w) for w in sentence.get("words") or []] + \
                [("bead", g) for key in ("groups", "then") for g in (sentence.get("count") or {}).get(key) or []]
            for what, item in things:
                if item.get("colour") and not resolve(item["colour"]):
                    out.append(f"{where}: {what} colour {item['colour']!r} is not a colour: a name ({', '.join(sorted(set(PALETTE))[:12])} "
                               "...) or #rrggbb")
            for item in sentence.get("sketch") or []:
                kind = item.get("kind")
                if kind == "icon" and not icon_name(item.get("icon")):
                    out.append(f"{where}: icon {item.get('icon')!r} is not in BIE's icons (for example "
                               f"{', '.join(list(ICONS)[:10])}, or sahi, galat, ghadi, bulb, aag)")
                if kind == "formula" and not str(item.get("text") or "").strip():
                    out.append(f"{where}: a formula needs its text (TeX, chemistry as \\ce{{...}})")
                if item.get("hand") and kind not in HAND_KINDS:
                    out.append(f"{where}: hand draws a {', '.join(HAND_KINDS)}, not a {kind}")
                if item.get("size") is not None and not (isinstance(item["size"], (int, float)) and 1 <= item["size"] <= 30):
                    out.append(f"{where}: a sketch's size is 1 to 30 (percent of the picture's width)")
    return out


def player_part(data: dict, rendered: dict | None = None) -> dict:
    """The cupboard's part of the player's data: the icons and formulas this film uses, nothing else."""
    icons = {}
    for it in sketches(data):
        if it.get("kind") == "icon" and icon_name(it.get("icon")):
            icons[icon_name(it.get("icon"))] = icon_svg(it.get("icon"))
    out = {}
    if icons:
        out["icons"] = icons
    drawn = {t: svg for t, svg in (rendered or {}).items() if isinstance(svg, str) and svg.startswith("<svg")}
    if drawn:
        out["formulas"] = drawn
    return out


def needs_rough(data: dict) -> bool:
    return any(it.get("hand") and it.get("kind") in HAND_KINDS for it in sketches(data))


LIB_MARK = "/*__ALMAARI__*/"


def with_libs(page: str, data: dict) -> str:
    """The film page with the libraries its sketches need, and only those, put in at the cupboard's mark."""
    code = []
    if needs_rough(data):
        lib = next(x for x in LEDGER["libraries"] if x["name"] == "roughjs")
        code.append(f"/*! rough.js {lib['version']} ({lib['licence']}) {lib['copyright']} */\n"
                    + (HERE / lib["file"]).read_text(encoding="utf-8").replace("</", "<\\/"))
    from . import film_bridge
    if film_bridge.needs_bridge(data):            # BIE's toolbox blocks (a graph from its equation ...): Raasta 2a
        code.append(film_bridge.code())
    kinds = [s["ghatna"]["g"]["duniya"] for s in data.get("shots") or [] if s.get("ghatna")]
    if kinds:                                     # a chain's world, drawn by its game's own stage
        from . import ghatna_film
        code.append(ghatna_film.code(kinds))
    return page.replace(LIB_MARK, "\n".join(code), 1) if LIB_MARK in page else page


def ensure_mathjax(folder: Path, run=subprocess.run) -> str:
    """MathJax for formulas in ``folder``/node_modules/mathjax-full, installed once with npm: its folder, or
    "missing: ..." (formulas then cannot be drawn and the build says so)."""
    package = Path(folder) / "node_modules" / "mathjax-full" / "package.json"

    def version():
        try:
            return json.loads(package.read_text(encoding="utf-8")).get("version")
        except (OSError, ValueError):
            return None
    if version() != MATHJAX:
        try:
            Path(folder).mkdir(parents=True, exist_ok=True)
            run(["npm", "install", "--prefix", str(folder), "--no-audit", "--no-fund", "--save-exact",
                 f"mathjax-full@{MATHJAX}"], check=True, timeout=900, capture_output=True)
        except Exception as exc:
            return f"missing: {type(exc).__name__}: {str(exc)[:120]}"
    return str(Path(folder)) if version() == MATHJAX else "missing: mathjax-full not installed"


def render_formulas(texts, folder, run=subprocess.run) -> dict:
    """{tex: svg} for each formula, drawn by MathJax in ``folder`` (where ``ensure_mathjax`` put it); a formula that
    cannot be drawn maps to {"error": ...}."""
    texts = [t for t in texts if str(t).strip()]
    if not texts:
        return {}
    if str(folder).startswith("missing") or not (Path(folder) / "node_modules" / "mathjax-full").is_dir():
        return {t: {"error": f"MathJax is not installed here ({folder})"} for t in texts}
    done = run(["node", str(HERE / "formula.cjs")], input=json.dumps(list(texts)), capture_output=True, text=True,
               timeout=300, cwd=str(folder), env={"NODE_PATH": str(Path(folder) / "node_modules"), "PATH": _path()})
    try:
        out = json.loads(done.stdout or "{}")
    except ValueError:
        out = {}
    result = {}
    for t in texts:
        svg = out.get(t)
        error = MJX_ERROR.search(svg) if isinstance(svg, str) else None
        result[t] = {"error": error.group(1)} if error else svg if isinstance(svg, str) else \
            (svg or {"error": (done.stderr or "no answer")[-200:]})
    return result


MJX_ERROR = re.compile(r'data-mjx-error="([^"]*)"')      # MathJax draws a formula it cannot read as a red error box


def _path() -> str:
    import os
    return os.environ.get("PATH", "/usr/bin:/bin")
