"""Reading the printed page by code, before any AI reads it (Navin, 21 November 2026: "book ko dekh bhi sake book
understanding ke liye ... jisse book achhe se samjh aati hai"; his card the same evening: "Mukabla nahi, BIE banao").

The text layer (``bie.document_intelligence.real_pdf_text_runtime``) gives one block per printed line, in top-then-left
order, and stays the pipeline's source anchor (its block ids). The Chapter 11 audit (NCERT Class 11 Biology,
Photosynthesis, 21 November 2026) found what that order loses on a real book, and this module puts it right from the
glyphs themselves (pdfplumber: every character with its place and size), with no AI:

1. Subscripts and superscripts. The small "2" of CO2 is printed a little lower than its line, so the text layer makes it
   a line of its own ("2 2 2 2" under an equation) and leaves "CO )" behind: 19 lines of the chapter lost their CO2 or
   H2O, 19 the 3 and 4 of C3 and C4. Each small digit or sign goes back after the glyph it follows, written as a
   subscript or superscript (CO₂, C₄, H⁺, NADP⁺); a line that was only such marks is absorbed into its line.
2. Two columns on one line. Where printed lines hold two columns (the unit page's chapter list beside its paragraph,
   the In and Out of a table), they are cut at the white gutter that at least ``GUTTER_LINES`` lines share. A table
   keeps its rows (cells joined by " | "); two text columns are read one after the other, and a side column of short
   entries (a list beside a paragraph) is an ``aside`` read after the paragraph.
3. Figure words in the text. A word of a drawn figure (the Z scheme's "Photosystem II", "LHC", "NADPH") that shares a
   line with the running text is cut off and kept as a ``label``: the figure's words, never part of a sentence. Figures
   are found from the page's own drawing (curves, rects, rules and picture pieces), leaving out the running-head band,
   page frames and the pictures many pages repeat (watermark, background).

Every piece has a kind: ``text`` (running text), ``heading`` (a numbered section heading such as "11.6.1 Splitting of
Water", or a title in large type), ``equation`` (a line with an arrow), ``caption``, ``table``, ``aside``, ``label`` or
``running`` (the running head and the edition line at the foot). What the reader did to a page is in
``PageReading.notes``. A page whose lines do not match the text layer's blocks one to one is left as the layer gave it.
"""
from __future__ import annotations

import hashlib
import io
import math
import os
import re
import shutil
import statistics
from collections import Counter
from dataclasses import dataclass, field

MARKS = set("0123456789+-−–")
MARK_LETTERS = set("nxi")      # (CH₂O)ₙ, Pᵢ: a small letter, only on a line of marks
SUB = str.maketrans("0123456789+-−–nxi", "₀₁₂₃₄₅₆₇₈₉₊₋₋₋ₙₓᵢ")
SUP = str.maketrans("0123456789+-−–nxi", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁻ⁿˣⁱ")
SMALL = 0.86            # a mark is at most this share of its line's type size (7.6 under 9.1; 6.1 under 10.5)
MARK_SPACE = 1.0        # points of white after a mark that are a word space (the glyphs around a mark nearly touch)
MARK_NEAR = 25.0        # points: a mark's height is judged against the full glyphs this close to it
GAP = 12.0              # points of white inside a line that may be a gutter (a justified word space stays under ~7)
JUSTIFIED = 1.3         # word spaces within this ratio of each other on a line are a justified line's stretched spaces
STRETCH = 2.5           # type sizes: a justified line's word space is never wider than this (a gutter or a cell gap is)
GUTTER_LINES = 3        # lines that must share a gutter before a line is cut there
ASIDE_WIDTH = 0.33      # share of the page width: a side column narrower than this can be an aside (two text columns are wider)
TABLE_CELL = 30         # characters: a row whose every cell is this short is a table row
LABEL_CHARS = 45        # a cut-off piece inside a figure longer than this, in the text's type size, is still text
LINE_LABEL_CHARS = 25   # the same for a whole line ("⊳ Example 3.1 Rain is falling vertically with" is text)
FIGURE_PAD = 12.0       # points around a figure's drawing where its labels sit
FIGURE_JOIN = 20.0      # drawing parts closer than this are one figure
FORMULA_BOX = 36.0      # points: a drawn box lower than this is the band behind an equation (Chapter 11, pages 5 and 9)
CAPITALS = 1.3          # a title's big capitals are at least this much larger than its small capitals
CAPITAL_SPACE = 2.5     # points of white between a big capital and a small one that are a word space
CAPTION_GAP = 8.0       # points between a caption's lines
ARROW_WORD = 12         # characters: a word printed over an equation's arrow ("Light") belongs to that arrow
PRIVATE = re.compile(r"[\ue000-\uf8ff]")   # a font's private glyphs (the extender of a long arrow): no text
HEAD_SHARE, FOOT_SHARE = 0.14, 0.92     # the running head sits above 14% of the page, the edition line below 92%
CAPTION = re.compile(r"^(?:Figure|Fig\.|Table)\s+[0-9]")
ARROW = re.compile(r"[→⟶⇌]")
LIST_MARK = re.compile(r"^\s*(?:[•●▪◦■□➢➤✓\-–*]|\(?(?:[0-9]{1,2}|[ivx]{1,4}|[a-h])[.)])\s*$")
KINDS = ("text", "heading", "equation", "caption", "table", "aside", "label", "running")
SECTION = re.compile(r"^\d{1,2}(?:\.\d{1,2}){1,3}\.?\s+\S")      # "11.6.1 Splitting of Water", "11.2 EARLY EXPERIMENTS"
TITLE = 1.25            # a line this much larger than the text is a title ("CHAPTER 11", "PLANT PHYSIOLOGY")
HEADING_CHARS = 90
# The parts of a chapter after its sections (NCERT prints them in capitals): their lines are summary or exercises, not teaching.
ZONES = {"SUMMARY": "summary", "EXERCISES": "exercise", "EXERCISE": "exercise", "QUESTIONS": "exercise",
         "POINTS TO PONDER": "points_to_ponder"}
SECTION_NUMBER = re.compile(r"^\d{1,2}(?:\.\d{1,2}){1,3}\.?$")


def _upper_share(text: str) -> float:
    letters = [c for c in text if c.isalpha()]
    return sum(c.isupper() for c in letters) / len(letters) if letters else 0.0


@dataclass
class Glyph:
    text: str
    x0: float
    x1: float
    top: float
    bottom: float
    size: float
    space_after: bool = False
    mark: bool = False          # a subscript or superscript put back by the reader
    source: str = ""            # the line a glyph came from, when two lines were joined (small capitals)
    font: str = ""              # the glyph's font (a Symbol font's letters are its own signs: "m" is µ)
    lead: bool = False          # a mark that stands before its symbol (a nuclide's ¹⁴₆ of ¹⁴₆C), not after it

    @property
    def middle(self):
        return (self.top + self.bottom) / 2


@dataclass
class Line:
    id: str
    text: str
    glyphs: list
    x0: float
    top: float
    x1: float
    bottom: float
    changed: bool = False

    @property
    def size(self):
        return statistics.median(g.size for g in self.glyphs) if self.glyphs else 0.0

    @property
    def middle(self):
        return (self.top + self.bottom) / 2


@dataclass(frozen=True)
class Piece:
    id: str
    text: str
    box: tuple              # (x0, top, x1, bottom) as fractions of the page, like the text layer's boxes
    kind: str = "text"


@dataclass
class PageReading:
    number: int
    pieces: list
    absorbed: dict          # {block id of a marks-only line: block id of the line it went back into}
    notes: list
    repaired: bool = True
    bold: list = field(default_factory=list)   # [(piece id, term)]: the words the book prints in bold inside its text


def _glyphs(chars, text: str) -> list:
    """The line's glyphs (pdfplumber leaves spaces out of a line's chars), each knowing whether the line's text has a
    space after it."""
    every = [Glyph(c["text"], float(c["x0"]), float(c["x1"]), float(c["top"]), float(c["bottom"]), float(c["size"]),
                   font=str(c.get("fontname") or "")) for c in chars if str(c["text"]).strip()]
    at = 0
    for glyph in every:
        found = text.find(glyph.text, at)
        if found < 0:
            continue                    # a glyph the line's text does not hold: the rest still find their spaces
        at = found + len(glyph.text)
        glyph.space_after = text[at:at + 1] == " "
    # a glyph printed twice on itself (Chemistry's appendix: the "fi" of "defined"; a prelim page's "CCoovveerr") is
    # one glyph: read twice it gave "defifined", and every space after it was lost; the one kept takes the space
    out = []
    for glyph in every:
        if out and out[-1].text == glyph.text and abs(out[-1].x0 - glyph.x0) < 0.2 and abs(out[-1].top - glyph.top) < 0.2:
            out[-1].space_after = out[-1].space_after or glyph.space_after
            continue
        out.append(glyph)
    return out


def text_of(glyphs) -> str:
    """The glyphs as text: in order along the line; a space where the printed line had one, none before a put-back mark
    and one after it where white follows (CO₂ and, CO₂), C₆H₁₂O₆)."""
    ordered = sorted(glyphs, key=lambda g: g.x0)
    out = []
    for a, b in zip(ordered, ordered[1:] + [None]):
        out.append(PRIVATE.sub("", a.text))
        if b is None:
            break
        if b.mark:
            if b.lead and not a.mark and a.text not in "([{" and b.x0 - a.x1 > MARK_SPACE:
                out.append(" ")                 # "example, ¹⁴C": the white before a nuclide stays
            continue
        if a.mark:
            # a letter written after "_" runs on into the next letter ("A_zk" for A_z k̂): a space keeps them apart
            if b.x0 - a.x1 > MARK_SPACE or (a.text[:1] in "_^" and b.text[:1].isalnum()):
                out.append(" ")
        elif a.source != b.source:
            if b.x0 - a.x1 > CAPITAL_SPACE:
                out.append(" ")
        elif a.space_after:
            out.append(" ")
    return "".join(out).strip()


def page_lines(page, number: int) -> list:
    """The page's lines exactly as the text layer builds them (same pdfplumber calls, same order, same ids)."""
    raw = page.within_bbox(page.bbox).dedupe_chars().extract_text_lines(strip=True, return_chars=True)
    rows = []
    for index, line in enumerate(raw):
        text = str(line.get("text", "")).strip()
        if text:
            rows.append((float(line["top"]), float(line["x0"]), float(line["bottom"]), float(line["x1"]), text, index,
                         line.get("chars") or []))
    rows.sort(key=lambda r: r[:6])
    return [Line(f"p{number:04d}-b{n:04d}", text, _glyphs(chars, text), x0, top, x1, bottom)
            for n, (top, x0, bottom, x1, text, _, chars) in enumerate(rows, 1)]


# --- 0. a Symbol font's letters (2d i, the reading guards; Raasta 2d, Navin, 10 December 2026)
# A Symbol font with no map to Unicode gives its glyphs as the Latin letters they sit on: the Cell chapter's "0.3 µm" came
# out as "0.3 mm" (a thousandfold error), physics' θ as q, chemistry's Δ as D (36 findings of the 62 khakas). A glyph of a
# font named Symbol that comes out as an ASCII letter or sign is read as the sign the Symbol encoding puts there; a
# Symbol font that maps its glyphs (α, β, µ) is left as it is.
SYMBOL_FONT = re.compile(r"(?i)symbol")
SYMBOL = dict(zip("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
                  "αβχδεφγηιϕκλμνοπθρστυϖωξψζΑΒΧΔΕΦΓΗΙϑΚΛΜΝΟΠΘΡΣΤΥςΩΞΨΖ"))
SYMBOL.update({"-": "−", "*": "∗", "@": "≅", "\\": "∴", "^": "⊥", "~": "∼", "'": "∋"})
SYMBOL["m"] = "µ"       # the micro sign, as the book's mapped fonts print it ("3 to 5 µm"), not the Greek letter
# the Symbol encoding's upper half, where a font puts it into the private-use area as U+F0xx
SYMBOL_HIGH = {0xA2: "′", 0xA3: "≤", 0xA5: "∞", 0xAB: "↔", 0xAC: "←", 0xAD: "↑", 0xAE: "→", 0xAF: "↓", 0xB0: "°",
               0xB1: "±", 0xB2: "″", 0xB3: "≥", 0xB4: "×", 0xB5: "∝", 0xB6: "∂", 0xB7: "•", 0xB8: "÷", 0xB9: "≠",
               0xBA: "≡", 0xBB: "≈", 0xBC: "…", 0xC4: "⊗", 0xC5: "⊕", 0xC6: "∅", 0xD1: "∇", 0xD6: "√", 0xD7: "⋅",
               0xDB: "⇔", 0xDE: "⇒", 0xE5: "∑", 0xF2: "∫"}
# A text font may put its glyphs at U+F000 + their ASCII code (Physics 7's Bookman: 18,192 such glyphs, the chapter's
# whole text, all dropped as private glyphs). A maths font's (MathB) private glyphs stay unread, as before.
MATHS_FONT = re.compile(r"(?i)math|mt-?extra|wingding|dingbat|zapf")
# A bullet font's glyph comes out as the letter it sits on (the khakas: Biology 10's "l Chromosomal material
# condenses ..." for its ●, read aloud as "l"; Physics' "u Example 5.1" for its ▶; Physics 2's "∆tg0" for ∆t→0;
# Chemistry 5's "∆Hy" for ∆H⦵): a Wingdings, Webdings or Zapf Dingbats glyph is the sign its font draws there. Every
# entry was seen on the page image (BIE's survey of the 94 files, 15 December 2026: 248 glyphs that came out as
# letters, five shapes); one the table lacks is left as it was.
DINGBAT_FONT = re.compile(r"(?i)wingding|webding|dingbat|zapf")
DINGBATS = {"wingdings": {"l": "●", "q": "❑", "à": "→"},
            "wingdings3": {"u": "▶", "t": "▶", "g": "→", "Ž": "→"},
            "webdings": {"y": "⦵"}}


def _dingbat(text: str, font: str) -> str | None:
    family = re.sub(r"[^a-z0-9]", "", font.split("+")[-1].lower()).replace("regular", "")
    low = chr(ord(text) - 0xF000) if 0xF020 <= ord(text) <= 0xF0FF else text
    return DINGBATS.get(family, {}).get(low)


def own_sign(text: str, font: str) -> str | None:
    """A glyph's own text where its font hid it (a Symbol font's Latin letter, a private-use U+F0xx, a bullet font's
    letter), else None."""
    if len(text) != 1:
        return None
    if DINGBAT_FONT.search(font):
        return _dingbat(text, font)
    code = ord(text)
    symbol = bool(SYMBOL_FONT.search(font))
    if 0xF020 <= code <= 0xF0FF:
        low = code - 0xF000
        if symbol:
            return SYMBOL.get(chr(low)) or SYMBOL_HIGH.get(low) or (chr(low) if low < 0x7F else None)
        if not MATHS_FONT.search(font) and low < 0x7F:
            return chr(low)
        return None
    if symbol and text in SYMBOL:
        return SYMBOL[text]
    return None


# --- 0a. glyphs with no text at all (2d i: broken font maps; Navin, 10 December 2026)
# A TrueType font embedded with no map to Unicode gives each glyph as its number, "(cid:72)": Chemistry 8 (organic
# chemistry, 65,612 such glyphs: the whole chapter) and parts of Chemistry 4, 7 and 9 read as "(cid:72)(cid:82)..."
# and the khaka could only say "the chapter read as nearly empty; OCR route". These fonts number their glyphs in the
# standard Macintosh order of the TrueType spec (glyph 3 the space, 36 "A", 124 "ö", 183 "’"), so the number is read
# as that glyph. A font is read this way only when what it gives reads as text (mostly letters, vowels in a word's
# share); a run of one glyph four times or more, touching, is a drawn shape's pieces (Chemistry 9's arrows). A Symbol
# font numbered so reads its letters as Symbol's Greek (Chemistry 8's "σ and π bonds"), its bracket pieces and a maths
# font's numbered glyphs stay as they are.
MAC_GLYPHS = '\x00\x00\x00 !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~ÄÅÇÉÑÖÜáàâäãåçéèêëíìîïñóòôöõúùûü†°¢£§•¶ß®©™´¨≠ÆØ∞±≤≥¥µ∂∑∏π∫ªºΩæø¿¡¬√ƒ≈∆«»…\xa0ÀÃÕŒœ–—“”‘’÷◊ÿŸ⁄¤‹›ﬁﬂ‡·‚„‰ÂÊÁËÈÍÎÏÌÓÔ\uf8ffÒÚÛÙıˆ˜¯˘˙˚¸˝˛ˇŁłŠšŽž¦ÐðÝýÞþ−×¹²³½¼¾₣ĞğİŞşĆćČčđ'
CID = re.compile(r"^\(cid:(\d+)\)$")
CID_FONT_MIN, CID_LETTERS, CID_VOWELS, CID_RUN, CID_MAPPED = 8, 0.6, (0.25, 0.55), 4, 20


def _cid_sign(text: str, font: str = "") -> str:
    m = CID.match(text)
    if not m:
        return ""
    n = int(m.group(1))
    sign = MAC_GLYPHS[n] if n < len(MAC_GLYPHS) else "\x00"
    if SYMBOL_FONT.search(font):
        # a Symbol font numbered the same way puts the Symbol encoding's sign there ("σ and π bonds", "(δ+)", the
        # bullet), never a bracket's pieces (codes from 0xE0: those stay)
        if sign == " ":
            return sign
        code = ord(sign) if len(sign) == 1 and sign != "\x00" else 0
        if code < 0x80:
            return SYMBOL.get(sign, "\x00") if sign.isalpha() else "\x00"
        return SYMBOL_HIGH.get(n + 29, "\x00") if n + 29 < 0xE0 else "\x00"
    return sign


def _one_copy(line: Line) -> None:
    """A numbered glyph printed eight times over itself (Chemistry 8's outlined text: the same "(cid:70)" at the same
    place) is one glyph; the spaces are found again on the line's text, which the copies had thrown out of step."""
    if not any(CID.match(g.text) for g in line.glyphs):
        return
    kept = []
    for g in line.glyphs:
        if kept and g.text == kept[-1].text and abs(g.x0 - kept[-1].x0) < 0.5 and abs(g.top - kept[-1].top) < 0.5:
            continue
        kept.append(g)
    at = 0
    for g in kept:
        g.space_after = False
        found = line.text.find(g.text, at)
        if found < 0:
            break
        at = found + len(g.text)
        g.space_after = line.text[at:at + 1] == " "
    line.glyphs = kept


def cid_letters(lines: list) -> int:
    """Read numbered glyphs ("(cid:72)") of a text font as the glyphs of the standard Macintosh order, where the
    font's glyphs then read as text; the number of glyphs so read."""
    by_font, mapped = {}, Counter()
    base = lambda font: font.split("+")[-1]          # one font in several subsets: its mapped letters count for all
    for line in lines:
        _one_copy(line)
    for line in lines:
        for g in line.glyphs:
            sign = _cid_sign(g.text, g.font)
            if sign and not MATHS_FONT.search(g.font):
                by_font.setdefault(g.font, []).append(sign)
            elif not sign and g.text.isalpha():
                mapped[base(g.font)] += 1
    good = set()
    for font, signs in by_font.items():
        text = [c for c in signs if c not in "\x00 \xa0"]
        letters = [c for c in text if c.isalpha()]
        vowels = sum(1 for c in letters if c.lower() in "aeiouáàâäãåéèêëíìîïóòôöõúùûü")
        whole = len(signs) >= CID_FONT_MIN and text and len(letters) >= CID_LETTERS * len(text) and \
            CID_VOWELS[0] * len(letters) <= vowels <= CID_VOWELS[1] * len(letters)
        # a font that maps most of its letters and numbers only some (Chemistry 4: "(cid:83)ositi(cid:89)e" is
        # "positive"): its numbered glyphs are the plain letters and signs its map left out
        partial = mapped[base(font)] >= CID_MAPPED and \
            sum(1 for c in text if c.isascii() and c.isprintable()) >= 0.9 * len(text)
        symbol = SYMBOL_FONT.search(font) and text and sum(1 for c in signs if c != "\x00") >= 0.5 * len(signs)
        if whole or (text and partial) or symbol:
            good.add(font)
    count = 0
    for line in lines:
        gs, kept, hit = line.glyphs, [], False
        texts, drawn, start = [g.text for g in gs], set(), 0
        for i in range(1, len(texts) + 1):          # runs of one numbered glyph touching, read before any is changed
            if i == len(texts) or texts[i] != texts[start] or gs[i - 1].space_after:
                if i - start >= CID_RUN and CID.match(texts[start]):
                    drawn.update(range(start, i))
                start = i
        for i, g in enumerate(gs):
            sign = _cid_sign(g.text, g.font) if g.font in good else ""
            if not sign or sign == "\x00" or i in drawn:
                kept.append(g)
                continue
            hit = True
            count += 1
            if sign in (" ", "\xa0"):
                if kept:
                    kept[-1].space_after = True
                continue
            g.text = sign
            kept.append(g)
        if hit:
            line.glyphs = kept
            line.changed = True
            line.text = text_of(kept)
    return count


def symbol_signs(lines: list) -> int:
    """Read the glyphs a font hid as their own signs (``own_sign``); the number of glyphs so read. A hidden space
    (U+F020) becomes the space after the glyph before it."""
    count = 0
    for line in lines:
        hit = False
        kept = []
        for g in line.glyphs:
            sign = own_sign(g.text, g.font)
            if sign is None:
                kept.append(g)
                continue
            hit = True
            count += 1
            if sign == " ":
                if kept:
                    kept[-1].space_after = True
                continue
            g.text = sign
            kept.append(g)
        if hit:
            line.glyphs = kept
            line.changed = True
            line.text = text_of(line.glyphs)
    return count


# --- 0b. arrows drawn, not printed (2d i: chemistry notation; Navin, 10 December 2026)
# Chemistry's equilibrium arrow is drawn as two filled half-arrows, one above the other, in the gap between an
# equation's two sides; the text layer has no glyph for it, so "N₂ (g) + 3H₂ (g) ⇌ 2NH₃ (g)" read as "N₂ (g)+3H₂ (g)
# 2NH₃ (g)" (Chemistry 6, page 7). A pair of short, flat, filled dark shapes with a pointed outline (half-arrows),
# stacked a few points apart, in a gap of a line whose both sides read as chemistry, is read as ⇌ there. The first
# pass also took a figure's leader lines and green shading for arrows (Biology 4, 5 and 8): those are strokes or
# coloured four-point boxes, and their lines are labels, not equations.
ARROW_WIDTH, ARROW_HEIGHT, ARROW_STACK, ARROW_POINTS = (6.0, 40.0), 4.5, (1.5, 8.0), 6
CHEMISTRY = re.compile(r"[A-Z][a-z]?[\d₀-₉]|\((?:g|l|s|aq)\)|[⁺⁻]|\b(?:[A-Z][a-z]?){2,}\b|\be[⁻-]")


def _dark(colour) -> bool:
    """A fill colour near black, in grey, RGB or CMYK."""
    c = colour if isinstance(colour, (list, tuple)) else (colour,) if colour is not None else ()
    c = [float(v) for v in c if isinstance(v, (int, float))]
    if len(c) == 1:
        return c[0] <= 0.3
    if len(c) == 3:
        return max(c) <= 0.3
    if len(c) == 4:
        return c[3] >= 0.7 and max(c[:3]) <= 0.3
    return False


def drawn_arrows(page, lines: list) -> int:
    """Put ⇌ into each line where a drawn equilibrium arrow sits between its words; the number put in."""
    shapes = []
    for o in list(getattr(page, "curves", []) or []):
        x0, x1, top, bottom = float(o["x0"]), float(o["x1"]), float(o["top"]), float(o["bottom"])
        if ARROW_WIDTH[0] <= x1 - x0 <= ARROW_WIDTH[1] and bottom - top <= ARROW_HEIGHT and o.get("fill") and \
                len(o.get("pts") or []) >= ARROW_POINTS and _dark(o.get("non_stroking_color")):
            shapes.append((x0, x1, top, bottom))
    pairs, used = [], set()
    for i, a in enumerate(shapes):
        for j in range(i + 1, len(shapes)):
            b = shapes[j]
            if i in used or j in used:
                continue
            overlap = min(a[1], b[1]) - max(a[0], b[0])
            apart = abs((a[2] + a[3]) / 2 - (b[2] + b[3]) / 2)
            if overlap >= 0.7 * min(a[1] - a[0], b[1] - b[0]) and ARROW_STACK[0] <= apart <= ARROW_STACK[1]:
                pairs.append((min(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3])))
                used |= {i, j}
    count = 0
    for x0, x1, top, bottom in pairs:
        mid = (top + bottom) / 2
        for line in lines:
            if not line.glyphs or not line.top - 2 <= mid <= line.bottom + 2:
                continue
            ordered = sorted(line.glyphs, key=lambda g: g.x0)
            left = [g for g in ordered if g.x1 <= x0 + 1]
            right = [g for g in ordered if g.x0 >= x1 - 1]
            if not left or not right or any(x0 < (g.x0 + g.x1) / 2 < x1 for g in ordered):
                continue        # an arrow stands in a gap between the line's words, never on them or at its end
            if not (CHEMISTRY.search(text_of(left)) and CHEMISTRY.search(text_of(right))):
                continue        # both sides of an equation read as chemistry (a label beside a figure does not)
            left[-1].space_after = True
            arrow = Glyph("⇌", x0, x1, top, bottom, line.size, space_after=True, font="drawn")
            line.glyphs = ordered + [arrow]
            line.text = text_of(line.glyphs)
            line.changed = True
            count += 1
            break
    return count


# --- 0f. roots and fractions drawn with strokes (2d i, part 3; Navin, 11 December 2026: the books first)
# A root sign and a fraction's bar are drawn, not typed: the text layer has the radicand and the two halves of a fraction
# but no √ and no bar. Physics 5 read "the speed at the bottom is 2gh" for √(2gh) and "K = m v.v = mv²" with "1" and "2"
# on lines of their own for K = ½ m v·v = ½ mv² (the khakas: √ and ½ lost, 14 findings with the degree signs). A root
# is a drawn path that rises to a flat stroke over glyphs; the glyphs under the stroke get "√(" and ")" (one glyph: "√").
# A fraction is a short drawn rule with glyphs just above and just below it, centred on it and as wide as it, beside a
# line at its height: the two halves leave their own lines and stand in that line as "½" or "(a)/(b)".
ROOT_BAR = 4.0              # points: the shortest flat stroke over a radicand
ROOT_RISE = 3.0             # points: the stroke into the flat one rises at least this much
ROOT_MEET = 0.8             # points: separate strokes of one root sign meet within this
ROOT_TALL = 30.0            # points: a root's rising stroke is no taller than this (a figure's lines are)
ROOT_START = 3.0            # points: a radicand starts this close after the bar's start (strokes only)
ROOT_COVER = 0.7            # the radicand's glyphs fill this share of the bar at least (strokes only)
FRACTION_BAR = (3.0, 80.0)  # points: a fraction's rule is this wide
FRACTION_GAP = 6.0          # points: the halves stand at most this far above and below the rule
FRACTION_FIT = (4.0, 3.0)   # points: the rule is as wide as the wider half to this, and each half centred on it to this
FRACTION_BESIDE = 30.0      # points: the line the fraction belongs to has a glyph this close to the rule
VULGAR = {("1", "2"): "½", ("1", "3"): "⅓", ("2", "3"): "⅔", ("1", "4"): "¼", ("3", "4"): "¾", ("1", "5"): "⅕",
          ("1", "6"): "⅙", ("1", "8"): "⅛", ("3", "8"): "⅜", ("5", "8"): "⅝", ("7", "8"): "⅞"}


def _wrap(text: str) -> str:
    """A fraction's half as it stands inline: in brackets when it is more than one word or holds a sign."""
    return text if re.fullmatch(r"[\w.′²³⁰-⁹₀-₉]+", text) else f"({text})"


def root_strokes(page) -> list:
    """(the rising stroke's foot, the bar's start, the bar's end) of each drawn root sign: a curve that ends in its flat
    stroke, or separate strokes (Physics 6's √2 sin(ωt + π/4) is drawn as four lines: a tick, a stroke down, a stroke
    up and the bar; 16 December 2026)."""
    out = []
    for c in list(getattr(page, "curves", []) or []):
        pts = c.get("pts") or []
        if len(pts) >= 3:
            out.append((tuple(pts[-3]), tuple(pts[-2]), tuple(pts[-1]), False))
    segs = [tuple(map(tuple, o["pts"])) for o in list(getattr(page, "lines", []) or []) if len(o.get("pts") or []) == 2]
    for p, q in segs:
        if abs(p[1] - q[1]) > 0.6 or abs(q[0] - p[0]) < ROOT_BAR:
            continue
        left, right = sorted((p, q))
        for a, b in segs:
            high, low = (a, b) if a[1] < b[1] else (b, a)
            if (abs(high[0] - left[0]) <= ROOT_MEET and abs(high[1] - left[1]) <= ROOT_MEET and low[0] < left[0]
                    and ROOT_RISE < low[1] - left[1] <= ROOT_TALL):
                out.append((low, left, right, True))
                break
    return out


def drawn_roots(page, lines: list) -> int:
    """Put √ before each radicand a drawn root sign covers; the number put in."""
    count = 0
    flat = [(float(o["x0"]), float(o["x1"]), (float(o["top"]) + float(o["bottom"])) / 2)
            for o in list(getattr(page, "lines", []) or []) + list(getattr(page, "rects", []) or [])
            if float(o["bottom"]) - float(o["top"]) <= 1.2]
    for before, (x1, y1), (x2, y2), strokes in root_strokes(page):
        if abs(y2 - y1) > 0.6 or x2 - x1 < ROOT_BAR or not (before[1] > y1 + ROOT_RISE and before[0] < x1):
            continue
        if strokes and any(y1 + 2 < y < before[1] and min(b, x2) - max(a, x1) > 0.5 * (x2 - x1) for a, b, y in flat):
            continue        # a fraction under the bar (v = √(T/µ)): the reader puts in only a numerator's root; left as read
        for line in lines:
            under = sorted((g for g in line.glyphs if x1 - 0.5 <= (g.x0 + g.x1) / 2 <= x2 + 0.5 and y1 - 1 <= g.top <= y1 + 5),
                           key=lambda g: g.x0)
            if not under or any(g.text in ("√", "√(") for g in line.glyphs if g.x1 <= under[0].x0 + 0.1 and g.x0 >= x1 - 8):
                continue
            first, last = under[0], under[-1]
            if strokes and (first.x0 - x1 > ROOT_START or last.x1 - first.x0 < ROOT_COVER * (x2 - x1)):
                break       # a root of separate strokes whose radicand is not all under its bar (a fraction): left as read
            whole = len(under) > 1 and not re.fullmatch(r"\d+", text_of(under))
            after = sorted((g for g in line.glyphs if g.x0 >= last.x1 - 0.1 and g is not last), key=lambda g: g.x0)
            gap = (after[0].x0 - last.x1) if after else 0.0
            added = [Glyph("√(" if whole else "√", first.x0 - 0.02, first.x0 - 0.01, first.top, first.bottom, first.size,
                           font="drawn")]
            if whole:
                added.append(Glyph(")", last.x1 + 0.01, last.x1 + 0.02, last.top, last.bottom, last.size,
                                   space_after=last.space_after or gap > 1.5, font="drawn"))
                last.space_after = False
            elif gap > 1.5:
                last.space_after = True
            line.glyphs = line.glyphs + added
            line.text = text_of(line.glyphs)
            line.changed = True
            count += 1
            break
    return count


def drawn_fractions(page, lines: list) -> dict:
    """Put each drawn fraction into the line at its height as "½" or "(a)/(b)", taking its halves out of their own lines;
    {id of a line left empty: id of the line it went into}."""
    rules = []
    for o in list(getattr(page, "lines", []) or []) + list(getattr(page, "rects", []) or []):
        x0, x1, top, bottom = float(o["x0"]), float(o["x1"]), float(o["top"]), float(o["bottom"])
        if bottom - top <= 1.2 and FRACTION_BAR[0] <= x1 - x0 <= FRACTION_BAR[1]:
            rules.append((x0, x1, (top + bottom) / 2))
    absorbed = {}
    for a, b, y in sorted(rules, key=lambda r: (r[2], r[0])):
        middle = (a + b) / 2

        def half(above):
            found = [(g, l) for l in lines for g in l.glyphs if a - 1 <= (g.x0 + g.x1) / 2 <= b + 1
                     and (y - FRACTION_GAP <= g.bottom <= y + 0.5 if above else y - 0.5 <= g.top <= y + FRACTION_GAP)]
            if len({l.id for _, l in found}) != 1:
                return []
            line = found[0][1]                # a half's marks go with it: the ᵢ under Bohr's n hangs below the window
            taken = {id(g) for g, _ in found}
            return found + [(m, line) for m in line.glyphs if m.mark and id(m) not in taken
                            and (m.middle < y if above else m.middle > y) and any(
                                _touches(m, g) or (g.mark and abs(m.x0 - g.x0) <= 0.6) for g, _ in found)]
        top, low = half(True), half(False)
        if not top or not low:
            continue
        spans = [(min(g.x0 for g, _ in h), max(g.x1 for g, _ in h)) for h in (top, low)]
        wide = max(s[1] - s[0] for s in spans)
        if abs((b - a) - wide) > FRACTION_FIT[0] or any(abs((s[0] + s[1]) / 2 - middle) > FRACTION_FIT[1] for s in spans):
            continue
        halves = {top[0][1].id, low[0][1].id}
        taken = {id(g) for h in (top, low) for g, _ in h}
        # a half's own line is the home only where it reaches across the bar with glyphs of its own beside it (Physics
        # 3, page 17: tanθ = A_y/Aₓ, the Aₓ in the equation's line); a table's row ends above its rule
        home = [l for l in lines if l.glyphs and l.top - 1 <= y <= l.bottom + 1
                and (l.id not in halves or l.top < y - 2 and l.bottom > y + 2)
                and any((abs(g.x1 - a) <= FRACTION_BESIDE or abs(g.x0 - b) <= FRACTION_BESIDE) and id(g) not in taken
                        for g in l.glyphs)]
        if not home:
            continue                      # a rule between a table's rows, or a fraction standing alone: left as it is
        line = min(home, key=lambda l: min(min(abs(g.x1 - a), abs(g.x0 - b)) for g in l.glyphs))
        up, down = text_of([g for g, _ in top]), text_of([g for g, _ in low])
        text = VULGAR.get((up, down)) or f"{_wrap(up)}/{_wrap(down)}"
        for h in (top, low):
            source = h[0][1]
            taken = {id(g) for g, _ in h}
            source.glyphs = [g for g in source.glyphs if id(g) not in taken]
            source.text = text_of(source.glyphs) if source.glyphs else ""
            if not source.glyphs:
                absorbed[source.id] = line.id
        left = [g for g in line.glyphs if g.x1 <= a + 1]
        if left:
            max(left, key=lambda g: g.x1).space_after = True
        line.glyphs = line.glyphs + [Glyph(text, a, b, line.top, line.bottom, line.size, space_after=True, font="drawn")]
        line.text = text_of(line.glyphs)
        line.changed = True
    return absorbed


# --- 2e. equations printed as drawings (Navin, 15 December 2026, on a card: "Math reader banao")
# Chemistry 2 draws Einstein's, Balmer's and Rydberg's equations (2.7)-(2.9) and Chemistry 6 its (6.39)-(6.40): the text
# layer has their numbers and nothing beside them, so a page read "is given by the equation 2.7. (2.7) where m is the
# mass". Where an equation's number stands alone at its column's right and the column to its left is drawn, not
# written, BIE's mathematics reader (``bie.brain.ganit``, pix2tex) reads the drawing and the equation stands before its
# number in that line ("hν = hν₀ + ½mₑv² (2.7)"); the page's notes say so, to be checked on the page image.
EQUATION_NUMBER = re.compile(r"^\(\d{1,2}\.\d{1,2}[a-z]?\)$")
EQUATION_DPI = (200, 240, 160, 280, 320)   # each drawing read at these sizes, in this order (see _read_drawing)
# a reading with a known slip is set aside: letters inside a number ("1O9,677"), LaTeX words left over, ∇ for a v, a
# fraction over itself ("dt/dt" for Physics 6's dl/dt = τ)
EQUATION_SLIP = re.compile(r"\d[OoΘ]|[OoΘ]\d|,G|displaystyle|large|\bcal|stackrel|boldmath|arrow|∇|~|\b(\w+)/\1\b")
EQUATION_GREY = 170         # 0-255: lighter is the page's watermark or a box's tint, not ink
EQUATION_REACH = 60.0      # points above and below the number the drawing may reach (a stacked fraction, a sum)
EQUATION_INK = 40          # dark pixels at EQUATION_DPI: fewer is white space, not a drawing
EQUATION_GAP = 5.0         # points of white rows that end an equation's band of ink


def _number_run(line):
    """The glyphs of an equation number standing between gaps in its line ("(2.7)" at a column's right, the other
    column's words after it), or None."""
    ordered = sorted(line.glyphs, key=lambda g: g.x0)
    runs, current = [], ordered[:1]
    for a, b in zip(ordered, ordered[1:]):
        if b.x0 - a.x1 > 8:
            runs.append(current)
            current = []
        current.append(b)
    runs.append(current)
    return next((run for run in runs if run and EQUATION_NUMBER.match(text_of(run))), None)


def _drawing(page, box, glyphs, dpi=None, middle=None):
    """The box's drawing at ``dpi``, black on white: the text layer's glyphs whited out, the faint watermark and tints
    dropped (grey above EQUATION_GREY is white), and, given the number's ``middle``, only the band of ink rows around
    it (a white gap of EQUATION_GAP points ends the band: Chemistry 6 draws two forms of one equation one over the
    other); None where there is too little ink to be a drawing."""
    from PIL import ImageDraw
    image = page.crop(box).to_image(resolution=dpi or EQUATION_DPI[0]).original.convert("L")
    scale = image.width / (box[2] - box[0])
    paint = ImageDraw.Draw(image)
    for g in glyphs:
        if g.x1 > box[0] and g.x0 < box[2] and g.bottom > box[1] and g.top < box[3]:
            paint.rectangle([(g.x0 - box[0]) * scale - 1, (g.top - box[1]) * scale - 1,
                             (g.x1 - box[0]) * scale + 1, (g.bottom - box[1]) * scale + 1], fill=255)
    image = image.point(lambda v: 255 if v > EQUATION_GREY else 0)
    if middle is not None:
        w, h = image.size
        data = image.tobytes()
        inked = [data[y * w:(y + 1) * w].count(0) > 0 for y in range(h)]
        at = min(max(int((middle - box[1]) * scale), 0), h - 1)
        gap = max(1, int(EQUATION_GAP * scale))
        top = bottom = at
        white = 0
        while top > 0 and white < gap:
            top -= 1
            white = 0 if inked[top] else white + 1
        white = 0
        while bottom < h - 1 and white < gap:
            bottom += 1
            white = 0 if inked[bottom] else white + 1
        image = image.crop((0, top, w, bottom + 1))
    if image.histogram()[0] < EQUATION_INK:
        return None
    return image


def _read_drawing(page, box, glyphs, reader, middle=None):
    """The equation drawn in the box, "" where nothing is drawn, or None: read at each of EQUATION_DPI (the model slips on different glyphs at
    different sizes: Balmer's 109,677 read "10Θ,677" at 200 dpi and "1O O,G TT" at 280), a reading with a known slip
    (letters inside a number, a word of LaTeX left over, ∇ for a v) set aside, and the reading most of the rest agree on
    taken; no reading at all where none agrees with another."""
    from .ganit import readable
    readings = Counter()
    first = {}
    for dpi in EQUATION_DPI:
        try:
            image = _drawing(page, box, glyphs, dpi, middle)
            if image is None:
                return ""                 # white space beside the number: nothing drawn there
            text = readable(reader(image)).rstrip(" .,")
        except Exception:                 # a drawing the reader cannot read: the page keeps what it had
            return None
        if text and re.search(r"[=⇌→<>≤≥≈]", text) and not EQUATION_SLIP.search(text):
            key = re.sub(r"\s+", "", text)
            readings[key] += 1
            first.setdefault(key, text)
            if readings[key] >= 2:        # two sizes agree: the rest need not be read
                return first[key]
    return None


def drawn_equations(page, lines: list, reader, unread=None) -> list:
    """Read each equation drawn beside a lone equation number into that number's line (at its column's left edge, so
    it stays in the number's column when the line is cut); the equations read."""
    found = []
    unread = [] if unread is None else unread
    divide = None
    for line in lines:
        run = _number_run(line) if len(line.glyphs) else None
        if not run or not getattr(reader, "available", True):
            continue
        number = run[0]
        right = number.x0 - 3
        if divide is None:
            divide = column_divide([l for l in lines if l.glyphs]) or ()
        near = [l for l in lines if l is not line and l.glyphs and abs(l.middle - line.middle) <= EQUATION_REACH * 2]
        if divide and number.x0 > divide[1]:
            left = divide[1] + 1
        else:
            starts = [min(g.x0 for g in l.glyphs if g.x0 < right) for l in near if any(g.x0 < right - 40 for g in l.glyphs)]
            if not starts:
                continue
            left = min(starts)
        column = [l for l in near if any(left - 2 <= g.x0 <= right for g in l.glyphs)]
        above = [l for l in column if l.bottom <= line.middle]
        below = [l for l in column if l.top >= line.middle]
        # from the line above's middle to the line below's: a fraction's halves reach past their neighbours' edges,
        # and the neighbours' own glyphs are whited out of the picture (they are text, read already)
        top = max(max((l.middle for l in above), default=line.middle - EQUATION_REACH), line.middle - EQUATION_REACH)
        bottom = min(min((l.middle for l in below), default=line.middle + EQUATION_REACH), line.middle + EQUATION_REACH)
        if bottom - top < 6 or right - left < 30:
            continue
        inner = [l for l in column if top + 2 < l.middle < bottom - 2] + [line]   # its own line's words too
        written = [g for l in inner for g in l.glyphs if left <= (g.x0 + g.x1) / 2 <= right]
        if len(written) > 2:              # the equation is in the text layer: read already
            continue
        text = _read_drawing(page, (left, top, right, bottom), [g for l in lines for g in l.glyphs], reader,
                             number.middle)
        if text is None:
            unread.append(text_of(run))
            continue
        if not text:
            continue
        line.glyphs = line.glyphs + [Glyph(text, left, left + 0.01, number.top, number.bottom, number.size,
                                           space_after=True, font="drawn")]
        line.text = text_of(line.glyphs)
        line.changed = True
        found.append(text)
    return found


# --- 1. subscripts and superscripts

# --- 0c. letters printed as digits in chemistry (2d i: chemistry notation; Navin, 10 December 2026)
# The liquid's state symbol is printed with the digit one in two chemistry chapters: "H₂O(1)", "C₂H₅OH(1)", "½Br₂ (1)"
# (Chemistry 5, pages 13-17; Chemistry 9, pages 9-10), so a script read "water (1)" and no state could be checked; and
# an alcohol's ending "-ol" as "-01" ("2-Methylpropane-2-01", Chemistry 9, page 10). "(1)" right after a formula, on a
# line that writes other states or an arrow, is "(l)"; "-01" closing a name after its locant is "-ol". An equation's
# number "(1)" after a sum, "–(1)(8.3)" and "(1 bar)" stay.
FORMULA_TOKEN = re.compile(r"^[\d½]*(?:[A-Z][a-z]?[\d₀-₉]*|\([A-Za-z\d₀-₉]+\)[\d₀-₉]*)+$")
STATE_LINE = re.compile(r"\((?:g|s|aq|l)\)|[→⟶⇌]")


def state_letters(lines: list) -> int:
    """Read the digit one of a liquid's state symbol, and the 0 and 1 of an "-ol" ending, as letters; the number of
    glyphs so read."""
    count = 0
    for line in lines:
        gs, hit = line.glyphs, False
        chemistry = bool(STATE_LINE.search(line.text))
        for i, g in enumerate(gs):
            if chemistry and g.text == "1" and 0 < i < len(gs) - 1 and gs[i - 1].text == "(" and gs[i + 1].text == ")" \
                    and not gs[i - 1].space_after and not g.space_after:
                # a font's unread glyph ("(cid:31)", Chemistry 9's drawn arrows) parts words like a space
                before = re.sub(r"\(cid:\d+\)", " ", text_of(gs[max(0, i - 12):i - 1])).rstrip().split()
                if before and FORMULA_TOKEN.match(before[-1]):
                    g.text, hit = "l", True
                    count += 1
            elif g.text == "(1)" and chemistry and i:                       # one glyph for the whole symbol
                before = text_of(gs[max(0, i - 6):i]).rstrip().split()
                if before and FORMULA_TOKEN.match(before[-1]):
                    g.text, hit = "(l)", True
                    count += 1
            elif g.text == "0" and i >= 3 and i + 1 < len(gs) and gs[i + 1].text == "1" and gs[i - 1].text == "-" \
                    and gs[i - 2].text.isdigit() and not g.space_after and \
                    (i + 2 == len(gs) or gs[i + 1].space_after or not gs[i + 2].text.isalnum()):
                word = text_of(gs[max(0, i - 24):i - 1]).split()
                if word and re.search(r"[a-z]{3,}-?\d*(?:,\d+)*-?$", word[-1]):
                    g.text, gs[i + 1].text, hit = "o", "l", True
                    count += 2
        if hit:
            line.changed = True
            line.text = text_of(gs)
    return count


# --- 3. degree signs printed as a small raised "o" or zero (2d i, the reading guards: 14 findings)
# Physics and geography print the degree as a small raised letter o or digit 0 after the number: "angle of 180o",
# "between 0o and 90o", "4oC", "freezing point (00C)", "latitudes 350 and 400 N" (Physics 1, chapters 3, 5 and 6, its
# appendix and answers; Physics 2, chapters 2, 6 and 7; Geography 1, 5; Geography 2, 7, 9, 10 and 11). A script read
# "350" for 35° and "00C" for 0°C. A small raised o or 0 (or the superscript ⁰ the reader made of it) that touches a
# number is a degree when a temperature letter, a compass letter, a space, a sign or the line's end follows it, or a
# word, when the number is a plain angle of one to three digits; an equation's garbled subscripts ("9.8ov", "212oo",
# "120oyyyy") stay.
DEGREE_SHAPES = {"o", "0", "O", "º", "⁰"}
DEGREE_GAP = 3.0        # points: a degree sign sits at most this far after its number
DEGREE_AFTER = set(",.;:)]–-−=")      # never "/": geography's salinity "33o/oo" is per mille


def degree_signs(lines: list) -> int:
    """Read a small raised o or 0 printed after a number as the degree sign; the number of glyphs so read."""
    count = 0
    for line in lines:
        gs = sorted(line.glyphs, key=lambda g: g.x0)
        hit = False
        for i, g in enumerate(gs):
            if i == 0 or g.text not in DEGREE_SHAPES:
                continue
            prev = gs[i - 1]
            # the text layer may set a space before a small glyph a hair away ("17 ⁰C", Physics 2, chapter 5): the gap
            # decides, not its space
            if not prev.text.isdigit() or prev.mark or g.x0 - prev.x1 > DEGREE_GAP:
                continue
            if g.text != "º" and not g.mark:
                height = prev.bottom - prev.top
                if g.size > SMALL * prev.size + 0.05 or g.middle >= prev.middle - 0.15 * height:
                    continue                    # a full-size o or 0 on the line: part of the word or number
            elif g.mark and g.text != "⁰":
                continue
            run = i - 1
            while run > 0 and gs[run - 1].text.isdigit() and not gs[run - 1].mark and not gs[run - 1].space_after:
                run -= 1
            digits = i - run
            before = gs[run - 1].text if run > 0 else ""
            nxt = gs[i + 1] if i + 1 < len(gs) else None
            after = gs[i + 2] if i + 2 < len(gs) else None
            # a put-back mark has no space of its own: the white after it is the space
            spaced = g.space_after or (g.mark and nxt is not None and nxt.x0 - g.x1 > MARK_SPACE)
            if nxt is not None and nxt.text.isdigit():
                continue                        # "v o = 1 o 5 m s-1": an equation's garbled subscript
            if prev.space_after and (nxt is None or nxt.text not in ("C", "F", "K")):
                continue                        # set apart from its number, only a temperature's: "37 oC"
            if nxt is None or spaced or nxt.text in DEGREE_AFTER or nxt.text in ("C", "F", "K"):
                pass
            elif nxt.text in ("N", "S", "E", "W") and (nxt.space_after or after is None or not after.text.islower()):
                pass
            elif nxt.text.isalpha() and nxt.text.islower() and nxt.text != "o" and digits <= 3 and before != "." \
                    and not (after is not None and after.text == nxt.text):
                pass                            # "19owith", "600after", "sin900or": the word was run on
            else:
                continue
            g.text, g.mark, g.space_after, hit = "°", False, spaced, True
            prev.space_after = False            # "17 ⁰C" is 17°C
            count += 1
        if hit:
            line.changed = True
            line.text = text_of(line.glyphs)
    return count


# --- nuclides (2d i): a nuclide's mass number and atomic number stand before its symbol, one over the other (¹⁴₆C,
# ³⁵₁₇Cl). The marks come back as glyphs in the order of their x, so the two numbers interleave ("₁³₇⁵ Cl" for ³⁵₁₇Cl,
# "¹₆² C" for ¹²₆C; Chemistry 2, pages 7 and 41), and the white before them was lost ("example,¹⁴C"). A run of put-back
# digits standing right before an element's symbol is read as its mass number (the raised ones) and then its atomic
# number (the lowered ones), against the symbol.
ELEMENTS = set("""H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr
Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl
Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og D T""".split())
RAISED, LOWERED = set("⁰¹²³⁴⁵⁶⁷⁸⁹"), set("₀₁₂₃₄₅₆₇₈₉")
NUCLIDE_GAP = 4.0       # points: the last number of a nuclide stands at most this far before its symbol


def nuclides(lines: list) -> int:
    """Put a nuclide's numbers in order before its symbol (mass number, then atomic number, then the symbol); the
    number of nuclides so read."""
    count = 0
    for line in lines:
        gs = sorted(line.glyphs, key=lambda g: g.x0)
        hit = False
        for i, g in enumerate(gs):
            if g.mark or not g.text.isupper() or len(g.text) != 1:
                continue
            symbol = g.text + (gs[i + 1].text if i + 1 < len(gs) and gs[i + 1].text.islower() and not gs[i + 1].mark
                               and len(gs[i + 1].text) == 1 else "")
            if symbol not in ELEMENTS and g.text not in ELEMENTS:
                continue
            run = i
            while run > 0 and gs[run - 1].mark and gs[run - 1].text in RAISED | LOWERED:
                run -= 1
            marks = gs[run:i]
            if not marks or g.x0 - max(m.x1 for m in marks) > NUCLIDE_GAP:
                continue
            raised = [m for m in marks if m.text in RAISED]
            if not raised:
                continue                        # lowered digits alone before a capital: an earlier formula's (H₂O)
            lowered = [m for m in marks if m.text in LOWERED]
            if any(not any(min(m.x1, r.x1) - max(m.x0, r.x0) > 0.3 * (m.x1 - m.x0) for r in raised) for m in lowered):
                continue                        # a nuclide's numbers stand one over the other; "C₂²H" is C₂ and a mark
            if len(raised) == len(marks) and (marks[-1].space_after or g.x0 - marks[-1].x1 > MARK_SPACE):
                continue                        # a mass number alone stands against its symbol ("10¹¹ Nm²": a power)
            if run > 0:
                prev = gs[run - 1]
                # by the white on the page, not the text layer's space ("C 2 H" is C₂H: the layer spaces every mark)
                if prev.mark or (prev.text not in "([{" and marks[0].x0 - prev.x1 <= 1.5):
                    continue                    # the marks of what stands before ("kg⁻¹ K⁻¹", "10¹¹", x²A)
            order = raised + [m for m in marks if m.text in LOWERED]
            start, step = marks[0].x0, (g.x0 - 0.2 - marks[0].x0) / len(order)
            for k, m in enumerate(order):
                m.x0, m.x1, m.lead = start + k * step, start + (k + 0.9) * step, k == 0
            for m in order:
                m.space_after = False
            count += 1
            hit = True
        if hit:
            line.changed = True
            line.text = text_of(line.glyphs)
    return count


def _marks_only(line: Line, body: float) -> bool:
    return (bool(line.glyphs) and all(g.text in MARKS or g.text in MARK_LETTERS for g in line.glyphs)
            and any(g.text in MARKS for g in line.glyphs) and line.size <= SMALL * body + 0.05)


def _touches(mark: Glyph, glyph: Glyph) -> bool:
    """The mark begins where the glyph ends, and the two overlap in height (the 2 of CO₂ hangs from its O)."""
    return -1.5 <= mark.x0 - glyph.x1 <= 3 and glyph.bottom >= mark.top - 1 and glyph.top <= mark.bottom + 1


def _host(mark: Glyph, lines: list):
    """The line a mark belongs to: among the lines it sits beside, one with a glyph ending just where the mark begins
    (the O of CO₂), else the nearest."""
    best, distance, touching = None, None, False
    for line in lines:
        height = line.bottom - line.top
        if not (line.x0 - 3 <= mark.x0 <= line.x1 + 3) or not (line.top - 0.5 * height <= mark.middle <= line.bottom + 0.5 * height):
            continue
        if mark.size > SMALL * line.size + 0.05:
            continue
        d = abs(mark.middle - line.middle)
        touches = any(_touches(mark, g) and not g.mark for g in line.glyphs)
        if (touches and not touching) or (touches == touching and (distance is None or d < distance)):
            best, distance, touching = line, d, touches
    return best


def _as_mark(glyph: Glyph, lower: bool) -> Glyph:
    text = glyph.text.translate(SUB if lower else SUP)
    if text in LETTER_MARKS:                 # a letter Unicode has no small form of: Bohr's n_f
        text = ("_" if lower else "^") + text
    return Glyph(text, glyph.x0, glyph.x1, glyph.top, glyph.bottom, glyph.size, mark=True)


# Bohr's 1/nᵢ² − 1/n_f² (Chemistry 2, page 20; 15 December 2026): the small i and f under each n stand in the text
# layer's line of whatever runs at their height in the other column ("magnitude of velocity of electron i f"), so the
# sum read "1/n² − 1/n²" and a sentence ended in letters it never had. A small i, f, n, x, y, z or digit that
# touches a full glyph of another line from its lower right (a y, z or digit hanging at least LETTER_DROP below
# it: a small capital stands on the line; Chemistry 5's V_f, whose f hangs no lower, is why i, f, n and x do not
# need it), and has no glyph of its own size beside it in its own line, is that glyph's subscript, where that glyph
# ends a symbol of at most three (E, ∆H, mV) and the letter is not printed on another glyph (a figure's scrap).
LETTER_MARKS = set("fhjklmpstyz")    # SUB maps n, x and i; these stay letters, written n_f, A_y
# y, z and the digits too (Physics 3, 15 December 2026): a component's A_y, F_z, and the 1 and 2 of vectors A₁
# and A₂ in a line of their own beside a hat (ɵ) and other scraps, where attach_marks (marks-only lines) does not look
STRAY_MARKS = set("ifnxyz0123456789")
STRAY_LETTERS = set("ifnx")         # Bohr's own: taken as before; the others must hang LETTER_DROP below their symbol
HATS = set("ɵˆ^˜¯")                # a unit vector's hat (MTExtra's ɵ) over the next symbol: not a figure's glyph


def _symbol_run(line, glyph) -> int:
    """How many glyphs the word ending at ``glyph`` has: a subscript hangs from a symbol (E, ∆H, mV, CₓH), never from
    the end of a running word ("energy status of thee", a figure's n beside it)."""
    ordered = sorted((g for g in line.glyphs if not g.mark), key=lambda g: g.x0)
    at = next(i for i, g in enumerate(ordered) if g is glyph)
    run = 1
    while at > 0 and not ordered[at - 1].space_after and glyph.x0 - ordered[at - 1].x1 <= 2.0:
        at, glyph, run = at - 1, ordered[at - 1], run + 1
    return run


def stray_subscripts(lines: list, body: float) -> dict:
    """Move each small letter subscript the text layer put in another line to the glyph it hangs from; returns {id of a
    line left empty: id of the line its letters went to}."""
    absorbed = {}
    for line in lines:
        keep = []
        for g in line.glyphs:
            host = None
            # a neighbour of its own size makes it a word; a hat (ɵ) set over the next symbol does not
            alone = not any(o is not g and (-3 <= g.x0 - o.x1 <= 1.5 or -1.5 <= o.x0 - g.x1 <= 3)
                            and abs(o.middle - g.middle) <= o.bottom - o.top and abs(o.size - g.size) <= 0.5
                            for o in line.glyphs)
            # a small letter printed on another glyph is a figure's scrap ("thee" + a graph's n), not a subscript
            on_glyph = any(q is not g and not q.mark and q.text not in HATS and q.x0 - 0.5 <= g.x0 < q.x1 - 0.5
                           and q.top < g.bottom
                           and g.top < q.bottom for l in lines for q in l.glyphs)
            if g.text in STRAY_MARKS and g.size <= SMALL * body + 0.05 and not g.mark and alone and not on_glyph:
                host = next((other for other in lines if other is not line and any(
                    not o.mark and o.size > g.size / SMALL - 0.05 and _touches(g, o) and g.middle > o.middle
                    and g.top > o.top and (g.text in STRAY_LETTERS or g.bottom >= o.bottom + LETTER_DROP)
                    and _symbol_run(other, o) <= 3
                    for o in other.glyphs)), None)
            if host is None:
                keep.append(g)
                continue
            host.glyphs.append(_as_mark(g, True))
            host.changed = True
            absorbed.setdefault(line.id, host.id)
        if len(keep) != len(line.glyphs):
            line.glyphs = keep
            line.changed = True
            if keep:
                line.text = text_of(keep)
                absorbed.pop(line.id, None)
    for line in lines:
        if line.changed and line.glyphs:
            line.text = text_of(line.glyphs)
    return absorbed


# A component's small letter in its own line (Physics 3, page 17; 15 December 2026): the text layer keeps the x and y of
# Aₓ and A_y as plain letters a little apart ("A x = A cos θ, A y =A sin θ", "∆v = ∆v x i+∆v y j"), so the writer read a
# symbol and a word. A run of lower-case letters at most SMALL of the glyph before it, that begins within LETTER_GAP of
# that glyph, reaches at least LETTER_DROP below its lower edge and starts well under its top, hangs from it as its
# subscript, where that glyph is a letter or ∆ ending a symbol of at most three (A, ∆v, mV). Unicode has small n, x and
# i; any other letter is written after "_" (A_y, ∆v_z, v_av), as Bohr's n_f is.
LETTER_GAP = 2.2         # points: an italic v's subscript can stand 2 points off; a word space is about 2.7
LETTER_DROP = 1.0        # points: a subscript's lower edge stands this far below its symbol's; small capitals' never do


def letter_subscripts(lines: list) -> int:
    """Each small lowered letter run of a line back as the subscript of the symbol it hangs from; returns how many."""
    count = 0
    for line in lines:
        ordered = sorted(line.glyphs, key=lambda g: g.x0)
        runs, i = [], 0
        while i < len(ordered):
            host = ordered[i - 1] if i else None
            g = ordered[i]
            if (host is None or host.mark or g.mark or not (host.text.isalpha() or host.text in "∆Δ")
                    or not g.text.isascii() or not g.text.islower() or len(g.text) != 1
                    or g.size > SMALL * host.size + 0.05 or not (-1.5 <= g.x0 - host.x1 <= LETTER_GAP)
                    or g.bottom < host.bottom + LETTER_DROP or g.top < host.top + 0.25 * (host.bottom - host.top)
                    or _symbol_run(line, host) > 3):
                i += 1
                continue
            run = [g]
            while i + len(run) < len(ordered):
                nxt = ordered[i + len(run)]
                if (nxt.mark or not nxt.text.isascii() or not nxt.text.islower() or len(nxt.text) != 1
                        or abs(nxt.size - g.size) > 0.2 or abs(nxt.bottom - g.bottom) > 0.5
                        or nxt.x0 - run[-1].x1 > LETTER_GAP):
                    break
                run.append(nxt)
            runs.append(run)
            i += len(run)
        for run in runs:
            letters = "".join(g.text for g in run)
            text = letters.translate(SUB) if all(c in "nxi" for c in letters) and len(letters) == 1 else "_" + letters
            mark = Glyph(text, run[0].x0, run[-1].x1, min(g.top for g in run), max(g.bottom for g in run), run[0].size,
                         mark=True, font=run[0].font)
            line.glyphs = [g for g in line.glyphs if not any(g is r for r in run)] + [mark]
            line.changed = True
            count += 1
    for line in lines:
        if line.changed and line.glyphs:
            line.text = text_of(line.glyphs)
    return count


# Underlines that carry meaning (the khakas: Chemistry 7's exercises 7.1 and 7.2 ask for "the underlined elements",
# Physics 1's significant figures name "the underlined zeroes" and "the underlined digit", and ± is printed as a plus
# with a rule under it). The text layer has no underline: it is a drawn rule. A rule at most UNDERLINE_WIDE long and
# UNDERLINE_THICK thick that runs through the lower part of a run of glyphs' boxes (between their baseline and their
# boxes' lower edge) and that they cover is their underline: each glyph gets a combining low line (P̲, 0̲0̲), an
# underlined plus is ± and an underlined tilde ≃. A table's rule between rows lies below its row's boxes, and a
# fraction's bar has its lower half centred just under it: neither is an underline.
UNDERLINE_THICK = 1.2      # points
UNDERLINE_WIDE = 80.0      # points: a word or two; a table's or a box's rule is longer
UNDERLINE_IN = (0.3, 3.0)  # points: how far above the glyphs' lower edge the rule runs
UNDERLINE_COVER = 0.7      # share of the rule's length the glyphs above it cover
LOW_LINE = "̲"


# A word the book prints in bold inside a line of its text is a key term (Biology's "tap root system", Chemistry's
# "heterogeneous mixture", Physics' "instantaneous velocity"); the script must teach every one of its heading's
# (Navin's books, 16 December 2026). A line all in bold is a heading or a box, not a term; a numbered or labelled run
# ("1. Carboxylation", "Example 2.1", "Fig. 2.6", "Answer") is a heading of its own; a run of more than six words is
# a bold sentence. A term the line's end cuts ("region of meristematic" / "activity") is joined with the next line's
# bold start.
BOLD_FONT = re.compile(r"(?i)bold|demi|black|heavy")
BOLD_LABEL = re.compile(r"(?i)^(?:\(?[ivx]+\)|\(?[a-h]\)|\d+(?:\.\d+)*\.?(?=\s|$)|example|answer|solution|sol\.|fig(?:ure)?s?\b|"
                        r"table|chapter|unit|box|note|exercises?|activity|summary|points to ponder|reprint|step|case|hint|given|where\b)")
BOLD_WORDS = 6
BOLD_EMPHASIS = re.compile(r"(?i)^(?:with|under|over|by|in|on|at|from|to|into|for|and|but|is|are|was|not)\b")   # a phrase
BOLD_JOIN = (-2.0, 1.2)     # the next line's top below this line's bottom, in the type's size, for a cut term
BOLD_BETWEEN = set("()-–/'’‘")
BOLD_GUTTER = 1.6      # a gap wider than this, in the type's size, is a column's gutter inside a line


def _bold(g) -> bool:
    return bool(BOLD_FONT.search(g.font.split("+")[-1])) if g.font and g.font != "drawn" else False


def _bold_runs(part: list) -> list:
    """[(first, last)] glyph index runs of bold type in a stretch of a line (its glyphs in reading order); a mark put
    back right on a bold symbol and a bracket or dash between bold letters belong to the run (C₃ pathway, Photosystem II
    (PS II))."""
    runs, start = [], None
    for i, g in enumerate(part):
        before = part[i - 1] if i else None
        attached = before is not None and g.mark and g.x0 - before.x1 < 1.5
        inside = (_bold(g) and not g.mark) or (start is not None and (
            attached or (g.text in BOLD_BETWEEN and i + 1 < len(part) and _bold(part[i + 1]))))
        if inside and start is None:
            start = i
        elif not inside and start is not None:
            runs.append((start, i - 1))
            start = None
    if start is not None:
        runs.append((start, len(part) - 1))
    return runs


def _term(text: str) -> str:
    """The run as a term: no line punctuation at its ends, no bracket it does not both open and close."""
    text = " ".join(text.split()).strip(" ,.;:•·–-")
    for a, b in ("()", "[]", "‘’", "“”"):
        while text.startswith(a) and text.count(a) > text.count(b):
            text = text[1:].lstrip()
        while text.endswith(b) and text.count(b) > text.count(a):
            text = text[:-1].rstrip()
        if text.startswith(a) and text.endswith(b) and text.count(a) == text.count(b) == 1:
            text = text[1:-1]
        if a in "([" and text.count(a) > text.count(b):
            text += b                   # "complexes (LHC" where the closing bracket was not set in bold
    return text.strip(" ,.;:")


def bold_terms(lines: list, parts_of: dict, pid_of, skip=frozenset()) -> list:
    """[(piece id, term)] of the words printed in bold inside lines of text (see BOLD_FONT above). Each line's part is
    read in stretches between column gaps (a two-column line the reader kept whole has two), so that a term cut by a
    stretch's end goes on at the start of the stretch below it, and a stretch all in bold (a heading, a box, a bold
    sentence's further lines) gives none and ends the term above it."""
    units = []                                  # (piece id, glyphs, runs, all bold, x0, top, bottom, size)
    for line in lines:
        if line.id in skip:
            continue
        for k, part in enumerate(parts_of.get(line.id) or []):
            glyphs = sorted(part, key=lambda g: (g.x0, g.mark))
            plain = [g for g in glyphs if not g.mark] or glyphs
            size = statistics.median(g.size for g in plain)
            stretches = [[glyphs[0]]]
            for a, b in zip(glyphs, glyphs[1:]):
                if b.x0 - a.x1 > BOLD_GUTTER * size and not b.mark:
                    stretches.append([b])
                else:
                    stretches[-1].append(b)
            for st in stretches:
                letters = [g for g in st if g.text.isalpha()]
                if not letters:
                    continue
                every = all(_bold(g) for g in letters)
                units.append((pid_of(line.id, k), st, [] if every else _bold_runs(st), every, st[0].x0,
                              min(g.top for g in st), max(g.bottom for g in st), size))

    def below(u):
        """The stretch that goes on from this one: the nearest just under it that starts where it starts."""
        near = [(v[5] - u[6], v) for v in units if v is not u and abs(v[4] - u[4]) < 2 * u[7]
                and BOLD_JOIN[0] * u[7] <= v[5] - u[6] <= BOLD_JOIN[1] * u[7]]
        return min(near, key=lambda item: item[0])[1] if near else None

    under = {id(u): below(u) for u in units}
    over = {id(v): u for u in units for v in [under[id(u)]] if v is not None}

    def runs_on(a, b):
        """Whether stretch ``a`` reaches about as far right as ``b``: a line of running text, not a short heading."""
        return a[1][-1].x1 >= b[1][-1].x1 - 2 * b[7]

    found = []
    for u in units:
        pid, glyphs, runs, every = u[:4]
        for first, last in runs:
            above = over.get(id(u))
            if first == 0 and above is not None and ((above[3] and runs_on(above, u))
                                                     or (above[2] and above[2][-1][1] == len(above[1]) - 1)):
                continue                        # the end of a term (or of a bold sentence) begun on the line above
            pieces = [text_of(glyphs[first:last + 1])]
            if last == len(glyphs) - 1 and under[id(u)] is not None:
                nxt = under[id(u)]
                if nxt[3] and runs_on(nxt, u):
                    continue                    # a bold sentence that goes on in a whole bold line
                if nxt[2] and nxt[2][0][0] == 0:
                    if nxt[2][0][1] == len(nxt[1]) - 1 and under[id(nxt)] is not None and under[id(nxt)][2] \
                            and under[id(nxt)][2][0][0] == 0:
                        continue                # bold over three lines: a sentence, not a term
                    pieces.append(text_of(nxt[1][:nxt[2][0][1] + 1]))
            whole = _term(" ".join(pieces))
            # a list of bold words is a list of terms ("secondary, tertiary"); "thalamus or receptacle" stays one
            for term in ([whole] if re.search(r"\d,\d", whole) else [_term(w) for w in whole.split(", ")]):
                term = re.sub(r"^[₀-₉⁰-⁹⁺⁻]+\s+", "", term)       # a formula's mark before a bold word is the formula's
                term = re.sub(r"(?i)^(?:a|an|the)\s+", "", term)   # "a mixture" is the term "mixture"
                if bold_term_ok(term):
                    found.append((pid, term))
    return found


def bold_term_ok(term: str) -> bool:
    """Whether a bold run is a term: a word of three letters or more, at most six words, no label ("Example 2.1",
    "Case II", "Hint"), no capitals-only heading of two words or more, no phrase that opens with a little word."""
    words = term.split()
    return (any(sum(c.isalpha() for c in w) >= 3 for w in words) and len(words) <= BOLD_WORDS
            and not BOLD_LABEL.match(term) and not (len(words) > 1 and term.isupper()) and not BOLD_EMPHASIS.match(term))


def underlines(page, lines: list) -> int:
    """Mark each underlined glyph; returns how many."""
    count = 0
    for o in list(getattr(page, "lines", []) or []) + list(getattr(page, "rects", []) or []):
        x0, x1, top, bottom = float(o["x0"]), float(o["x1"]), float(o["top"]), float(o["bottom"])
        if bottom - top > UNDERLINE_THICK or not 1.5 <= x1 - x0 <= UNDERLINE_WIDE:
            continue
        y = (top + bottom) / 2
        under = [(g, l) for l in lines for g in l.glyphs if g.text.strip() and not g.mark
                 and g.x0 >= x0 - 1.5 and g.x1 <= x1 + 1.5 and UNDERLINE_IN[0] <= g.bottom - y <= UNDERLINE_IN[1]]
        if not under or sum(g.x1 - g.x0 for g, _ in under) < UNDERLINE_COVER * (x1 - x0):
            continue
        # a fraction's bar can run through its upper half's descenders (Physics 6's PV/T, √(m/k)): its lower half
        # stands centred just under it as one run of glyphs, with white on both sides (the next line of running text
        # has none; a pair of brackets of the next line is no run)
        near = [g for l in lines for g in l.glyphs if g.text.strip() and not g.mark and -0.5 <= g.top - y <= FRACTION_GAP]
        below = sorted((g for g in near if x0 - 1.5 <= (g.x0 + g.x1) / 2 <= x1 + 1.5), key=lambda g: g.x0)
        if below:
            lo, hi = below[0].x0, max(g.x1 for g in below)
            alone = not any(g not in below and (lo - 4 <= g.x1 <= lo + 0.5 or hi - 0.5 <= g.x0 <= hi + 4) for g in near)
            run = all(b.x0 - a.x1 <= 2.5 for a, b in zip(below, below[1:]))
            if alone and run and abs((lo + hi) / 2 - (x0 + x1) / 2) <= FRACTION_FIT[1]:
                continue
        for g, line in under:
            if LOW_LINE in g.text or g.text in "±≃":
                continue
            g.text = {"+": "±", "~": "≃", "∼": "≃"}.get(g.text, g.text + LOW_LINE)
            line.changed = True
            count += 1
    for line in lines:
        if line.changed and line.glyphs:
            line.text = text_of(line.glyphs)
    return count


def attach_marks(lines: list, body: float) -> dict:
    """Every small digit or sign back after the glyph it follows; returns {marks-only line id: host line id}."""
    hosts = [line for line in lines if not _marks_only(line, body)]
    host_ids = {line.id for line in hosts}
    for line in hosts:                                   # marks the text layer left inside their own line
        full = [g for g in line.glyphs if g.text not in MARKS]
        if not full:
            continue
        size = statistics.median(g.size for g in full)
        height = statistics.median(g.bottom - g.top for g in full)
        moved = []
        for i, g in enumerate(line.glyphs):
            if g.text not in MARKS or g.size > SMALL * size + 0.05:
                continue
            # the middle of the glyphs around the mark: two columns on one printed line can stand at different heights
            near = [o for o in full if abs((o.x0 + o.x1) / 2 - (g.x0 + g.x1) / 2) <= MARK_NEAR]
            middle = statistics.median(o.middle for o in near) if len(near) >= 2 else statistics.median(o.middle for o in full)
            if abs(g.middle - middle) > 0.15 * height:
                touching = any(_touches(g, o) for o in line.glyphs if o is not g)
                other = None if touching else _host(g, [h for h in hosts if h is not line])
                if other is not None and any(_touches(g, o) for o in other.glyphs):
                    moved.append(i)          # the 2 of a CO on the line above, grouped with a side column's line
                    other.glyphs.append(_as_mark(g, g.middle > other.middle))
                    other.changed = True
                else:
                    line.glyphs[i] = _as_mark(g, g.middle > middle)
                line.changed = True
        for i in reversed(moved):
            del line.glyphs[i]
    absorbed = {}
    for line in lines:
        if line.id in host_ids:
            continue
        placed = [(g, _host(g, hosts)) for g in line.glyphs]
        if not any(host for _, host in placed):
            continue                                       # a page number or a year: not the marks of a line
        for g, host in placed:
            if host is not None:
                host.glyphs.append(_as_mark(g, g.middle > host.middle))
                host.changed = True
        line.glyphs = [g for g, host in placed if host is None]
        if not line.glyphs:
            absorbed[line.id] = next(host.id for _, host in placed if host is not None)
        else:
            line.text = text_of(line.glyphs)
    for line in lines:
        if line.changed and line.glyphs:
            line.text = text_of(line.glyphs)
    return absorbed


def join_capitals(lines: list) -> dict:
    """A title set in small capitals ("C 11" over "HAPTER", "P H P" over "HOTOSYNTHESIS IN IGHER LANTS") comes from
    the text layer as two lines, the big capitals and the small ones; they are one line ("CHAPTER 11",
    "PHOTOSYNTHESIS IN HIGHER PLANTS"). Returns {small-capitals line id: line id it joined}."""
    absorbed = {}
    for big in lines:
        if not big.glyphs or big.id in absorbed or not all(g.text.isupper() or g.text.isdigit() for g in big.glyphs):
            continue
        for small in lines:
            if small is big or not small.glyphs or small.id in absorbed or big.size < CAPITALS * small.size:
                continue
            if any(g.text.isalpha() and not g.text.isupper() for g in small.glyphs):
                continue
            if not (small.top >= big.top - 2 and small.bottom <= big.bottom + 2) or small.x1 < big.x0 - 3 or small.x0 > big.x1 + 3:
                continue
            for g in big.glyphs:
                g.source = g.source or big.id
            for g in small.glyphs:
                g.source = small.id
            big.glyphs += small.glyphs
            big.x0, big.x1 = min(big.x0, small.x0), max(big.x1, small.x1)
            big.changed = True
            small.glyphs = []
            absorbed[small.id] = big.id
        if big.changed:
            big.text = text_of(big.glyphs)
    return absorbed


# --- 3. figures (found first: a figure's words decide where a line is cut)

def _union(boxes) -> tuple:
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


def repeated_pictures(pdf) -> set:
    """Picture boxes that sit at the same place on at least three pages (a watermark, a page background)."""
    seen = Counter()
    for page in pdf.pages:
        for box in {tuple(round(float(i[k])) for k in ("x0", "top", "x1", "bottom")) for i in page.images}:
            seen[box] += 1
    return {box for box, count in seen.items() if count >= 3}


def figure_regions(page, repeated=frozenset()) -> list:
    """Boxes (x0, top, x1, bottom in points, ruled) of the page's figures: its curves, rects, rules and picture pieces,
    clustered, leaving out the running-head band, page frames and pictures many pages repeat. ``ruled`` is True for a
    box drawn only with straight rules and frames: a table."""
    width, height = float(page.width), float(page.height)
    objs, drawn = [], []
    for kind in ("curves", "rects", "lines", "images"):
        for o in getattr(page, kind):
            box = (float(o["x0"]), float(o["top"]), float(o["x1"]), float(o["bottom"]))
            if box[3] <= HEAD_SHARE * height or box[1] >= FOOT_SHARE * height:
                continue
            if kind == "images" and (tuple(round(v) for v in box) in repeated
                                     or (box[2] - box[0]) * (box[3] - box[1]) > 0.5 * width * height):
                continue
            if (box[2] - box[0]) > 0.8 * width or (box[3] - box[1]) > 0.8 * height:
                continue
            objs.append((box, kind in ("curves", "images")))
    clusters = []
    for box, curved in objs:
        near = [c for c in clusters if box[0] <= c[0][2] + FIGURE_JOIN and c[0][0] <= box[2] + FIGURE_JOIN
                and box[1] <= c[0][3] + FIGURE_JOIN and c[0][1] <= box[3] + FIGURE_JOIN]
        count = 1 + sum(c[1] for c in near)
        clusters = [c for c in clusters if c not in near] + [
            (_union([box] + [c[0] for c in near]), count, curved or any(c[2] for c in near))]
    out = []
    for box, count, curved in clusters:
        area = (box[2] - box[0]) * (box[3] - box[1])
        if box[3] - box[1] < FORMULA_BOX:
            continue                     # the tinted band behind an equation, not a figure
        if (count >= 3 and area >= 1500) or area >= 4000:
            out.append(box + (not curved,))     # (x0, top, x1, bottom, ruled): only straight rules and boxes is a table
    return out


def _inside(box, regions, pad: float = FIGURE_PAD, ruled=None) -> bool:
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    return any(r[0] - pad <= cx <= r[2] + pad and r[1] - pad <= cy <= r[3] + pad for r in regions
               if ruled is None or bool(r[4] if len(r) > 4 else False) == ruled)


# --- 2. gutters

def _gaps(line: Line) -> list:
    """The wide white gaps inside the line, leaving out the one after a list mark ("•   Living", "1.   Parenchyma")."""
    ordered = sorted(line.glyphs, key=lambda g: g.x0)
    spaces = [b.x0 - a.x1 for a, b in zip(ordered, ordered[1:]) if b.x0 - a.x1 > 1.0]

    def stretched(width):               # a justified line's word spaces: two more as wide on the line, none very wide
        return width <= STRETCH * line.size and sum(1 for w in spaces if width / JUSTIFIED <= w <= width * JUSTIFIED) >= 3

    gaps = [(a.x1, b.x0) for a, b in zip(ordered, ordered[1:]) if b.x0 - a.x1 >= GAP and not stretched(b.x0 - a.x1)]
    if gaps and (LIST_MARK.match(text_of([g for g in ordered if g.x1 <= gaps[0][0] + 0.01]))
                 or SECTION_NUMBER.match(text_of([g for g in ordered if g.x1 <= gaps[0][0] + 0.01]))):
        gaps = gaps[1:]                 # "11.5   WHAT IS LIGHT REACTION?": a heading's number, not a column
    return gaps


# A table printed without rules (15 December 2026): its rows were cut only at their widest gaps, so a cell held several
# columns' numbers ("435.8 414 389 464 569 293 | 318 339 ... | H" in Chemistry 5's Table 5.3(a), "λ (nm) | 500 450
# 400" in Chemistry 2). The columns are where every row of the block is white: a band of white down all the rows, at
# least RIVER wide, parts one column from the next.
RIVER = 3.5              # points: narrower white is a word space inside a cell
RIVER_ROWS = 3           # rows a block needs before its columns are trusted
# only a grid of figures (a first try on every row of the 94 files cut index pages, contents and matching lists into
# empty cells): its cells short and most of them numbers or a dash
RIVER_CELL = 12
RIVER_NUMBERS = 0.7
RIVER_NUMBER = re.compile(r"^[−–-]?\d[\d.,]*$|^[−–-]$")


def river_cells(rows: list) -> list:
    """``rows``: each row's glyphs; per row its cells' texts, one per column of the block (a column a row leaves empty
    is ""), or [] where the rows share no white band beyond the ones their parts had."""
    spans = sorted((g.x0, g.x1) for row in rows for g in row if g.text.strip())
    if not spans:
        return []
    columns, (a, b) = [], spans[0]
    for x0, x1 in spans[1:]:
        if x0 - b >= RIVER:
            columns.append((a, b))
            a, b = x0, x1
        else:
            b = max(b, x1)
    columns.append((a, b))
    if len(columns) < 2:
        return []
    out = []
    for row in rows:
        cells = []
        for a, b in columns:
            inside = [g for g in row if a - 0.01 <= (g.x0 + g.x1) / 2 <= b + 0.01]
            cells.append(text_of(sorted(inside, key=lambda g: g.x0)) if inside else "")
        out.append(cells)
    return out


def gutters(lines: list) -> list:
    """[(x0, x1)]: the white bands inside lines that at least ``GUTTER_LINES`` lines share (a sweep along the page,
    one point at a time)."""
    cover = Counter()
    for line in lines:
        for a, b in _gaps(line):
            cover.update(range(math.ceil(a), math.floor(b) + 1))
    bands, start = [], None
    for x in range(0, (max(cover) + 2) if cover else 0):
        if cover.get(x, 0) >= GUTTER_LINES and start is None:
            start = x
        elif cover.get(x, 0) < GUTTER_LINES and start is not None:
            if x - 1 - start >= 2:
                bands.append((float(start), float(x - 1)))
            start = None
    return bands


def _cut(glyphs, edges) -> list:
    parts = [[] for _ in range(len(edges) + 1)]
    for g in glyphs:
        parts[sum(1 for e in edges if (g.x0 + g.x1) / 2 > e)].append(g)
    return [p for p in parts if p]


# --- 2b. the column divide and the page's bands (2d i, the layout reader; Navin, 11 December 2026: "kitabo wala kaam")
# Two-column pages were read by cutting each line at any white the lines shared, and the right column began where most of
# its lines started. An indented list in the right column moved that start past the column's own edge ("diversity." of
# Geography 2, chapter 1, page 6, went into the left column), and a run of answer options below the columns joined them (the
# exercise "(iii) Which type of volcanic eruptions ..." of Geography 2, chapter 3, was read inside the right column). Now the divide
# is the white the most lines share beside column text, a line is cut there only when no ink crosses it, and the page is
# read in bands: the columns of a band one after the other, a line of text across the divide ends the band. Tables,
# boxes, captions and a figure's words stand across the columns without ending them: the book's columns run on around
# them (Table 11.2 of Geography 2, chapter 11, sits between the two halves of the left column's paragraph on Af climate).
COLUMN_RUN = 15         # characters: a run of a line this long beside a wide gap is column text (a table's cells are shorter)
DIVIDE_SHARE = 0.8      # the divide is where at least this share of the most-shared white lies
DROP_CAP = 2.0          # a single capital this much larger than the text opens the chapter's first word
CHAPTER_TITLE = 1.5     # a line with capitals this much larger than the text is a chapter's title (small capitals around them)
PAGE_NUMBER = re.compile(r"^[\divxlc]+(?:\s*[-–]\s*[\divxlc]+)?$")
ASIDE_RUN = 4           # characters: a side column's entries ("Chapter 11") are short runs
COLUMN_NEAR = 30.0      # points up or down: a line crossing a divide counts against it only this close to the columns
COLUMN_INDENT = 15.0    # points: a column's paragraphs start this far in from its edge, at most
COLUMN_REACH = 40.0     # points: the white just beside a run of column text where a divide can lie
BOX_LINE = 0.6          # share of a ruled box's width: a line of one run this long inside it is the box's text, not a cell


def _runs(line: Line) -> list:
    """The line's glyphs split at its wide white gaps (``_gaps``), left to right."""
    return _cut(line.glyphs, [(a + b) / 2 for a, b in _gaps(line)])


def column_divide(lines: list, run: int = COLUMN_RUN):
    """(x0, x1) in points: the white between the page's two text columns, or None for a page of one column. Swept along
    the page one point at a time: at each point, the runs of column text that end just before it and those that start just
    after it (the smaller count of the two sides), less the lines with ink there; the divide is the band where that is
    highest. The two columns' lines need not share a baseline, and an indented list or a box in the right column leaves
    white past the column's edge, but the column's own lines have ink there. A page counts as two columns only when the
    right column's lines start at one edge (centred equations and numbers at the margin do not) and, for text columns,
    the left column's justified lines end at one edge (a table's short rows beside paragraph ends are no column)."""
    ends, starts, ink, edges, rims = Counter(), Counter(), Counter(), Counter(), Counter()
    beside = {"end": {}, "start": {}}       # x: the heights of the column lines whose white reaches it from each side

    def reach(xs, line, side):
        for x in xs:
            beside[side].setdefault(x, []).append(line.middle)
        return xs

    for line in lines:
        runs = _runs(line)
        for k, piece in enumerate(runs):
            if len(text_of(piece)) < run:
                continue
            x0, x1 = min(g.x0 for g in piece), max(g.x1 for g in piece)
            after = min(g.x0 for g in runs[k + 1]) if k + 1 < len(runs) else math.inf
            before = max(g.x1 for g in runs[k - 1]) if k else -math.inf
            # the white beside the run: all of it up to the line's next run, or a reach where the line ends here
            ends.update(reach(range(math.ceil(x1), math.floor(after if after < math.inf else x1 + COLUMN_REACH) + 1),
                              line, "end"))
            starts.update(reach(range(math.ceil(before if before > -math.inf else x0 - COLUMN_REACH), math.floor(x0) + 1),
                                line, "start"))
            edges[round(x0)] += 1
            rims[round(x1)] += 1

    def near(heights, y):
        return heights is not None and any(abs(h - y) <= COLUMN_NEAR for h in heights)

    for line in lines:            # ink counts only among column lines (a table or a box below them crosses no column)
        covered = {x for g in line.glyphs for x in range(math.floor(g.x0) + 1, math.ceil(g.x1))}
        ink.update(x for x in covered if near(beside["end"].get(x), line.middle) and near(beside["start"].get(x), line.middle))
    score = {x: min(ends[x], starts[x]) - ink.get(x, 0) for x in ends if x in starts}
    if not score or max(score.values()) < GUTTER_LINES:
        return None
    peak = max(score.values())
    start = end = min(x for x, value in score.items() if value == peak)
    while score.get(start - 1, -1) >= DIVIDE_SHARE * peak:
        start -= 1
    while score.get(end + 1, -1) >= DIVIDE_SHARE * peak:
        end += 1
    if max(sum(edges.get(x + d, 0) for d in range(int(COLUMN_INDENT) + 1))
           for x in range(int(end), int(end + COLUMN_REACH) + 1)) < GUTTER_LINES:
        return None                 # no column edge (its lines and indented first lines): centred lines, not a column
    if run >= COLUMN_RUN and max(sum(rims.get(x + d, 0) for d in (-1, 0, 1))
                                 for x in range(int(start - COLUMN_REACH), int(start) + 1)) < GUTTER_LINES:
        return None                 # the left column's justified lines end at one edge; short lines alone are no column
    return (float(start), float(end))


# --- 2c. ruled tables cell by cell (2d i, the layout reader: "Tables missing or scrambled", 25 findings)
# A table's text came out line by line across its columns: Table 6.1 of Geography 1, chapter 6, lists the disasters of each kind down
# its columns ("Blizzards | Earthquakes | Floods | Plants and" was read as a row), Table 11.2 of Geography 2, chapter 11, puts three
# climates in each ruled group, and Table 5.3 of Chemistry 5 is a triangle of bond enthalpies. The table's drawn rules
# give its cells (pdfplumber's table finder, "lines" strategy); each glyph goes to the cell it stands in, and a ruled row
# is split into the rows its columns line up on when they are records: every column with more than one line has the
# same number of lines that line up with another column's, or one column of short keys has a line for each ("H", "C",
# "Si" of a bond table). A column of lists (Table 6.1) stays one cell.
TABLE_RULES = {"vertical_strategy": "lines", "horizontal_strategy": "lines"}
ROW_LINE = 1.5          # points: lines of two cells whose feet lie this close share a row
TABLE_KEY = 6           # characters: a key column's entries ("Si", "1.", "Af") are this short


def ruled_tables(page, regions) -> list:
    """[(x0, top, x1, bottom, [[cell box or None]])]: the tables drawn with rules that stand in the page's figure regions
    (a page frame or a running head's rule is no table; a table beside a photograph shares its region)."""
    if not regions:
        return []
    out = []
    try:
        found = page.find_tables(TABLE_RULES)
    except Exception:                    # a damaged drawing: the page is read without its tables
        return []
    for table in found:
        box = tuple(float(v) for v in table.bbox)
        rows = [list(row.cells) for row in table.rows]
        if len(rows) < 2 or max(len(r) for r in rows) < 2:
            continue
        if not _inside(box, regions, pad=FIGURE_PAD):
            continue
        out.append(box + (rows,))
    return out


# A word the printer cut at a line's end (15 December 2026): Biology 4's Table 4.2 read "Organi-sation", "Coelo-mate",
# "Platyhelm-inthes", Biology 2's "Hetero-trophic", and the writer's book text kept them. The book itself tells a cut
# from a real hyphen: the whole word printed elsewhere in it ("organisation" 21 times), and the hyphened form never in
# a line's middle, mean a cut; "Organ-system" (never "organsystem") and "free-living" (printed so mid-line) keep theirs.
CUT_WORD = re.compile(r"([A-Za-z]+)-$")
WORD = re.compile(r"[A-Za-z]{3,}")
HYPHENED = re.compile(r"\b([A-Za-z]+-[A-Za-z]+)\b")


def book_words(texts) -> tuple:
    """(whole words, hyphened words) of a book's printed lines, lower case: what tells a printer's cut from a hyphen."""
    whole, hyphened = set(), set()
    for text in texts:
        whole.update(w.lower() for w in WORD.findall(text or ""))
        hyphened.update(w.lower() for w in HYPHENED.findall(text or ""))
    return whole, hyphened


def mend_cut(left: str, right: str, words=None) -> str:
    """``left`` (ending in a hyphen) and the next line ``right`` (starting with a small letter) joined; the hyphen goes
    where ``words`` (``book_words``) show the printer cut a word there, and stays otherwise."""
    m, first = CUT_WORD.search(left), re.match(r"[a-z]+", right)
    if words and m and first:
        whole, hyphened = words
        joined, kept = m.group(1) + first.group(0), f"{m.group(1)}-{first.group(0)}"
        if joined.lower() in whole and kept.lower() not in hyphened:
            return left[:-1] + right
    return left + right


def _cell_text(lines: list, words=None) -> str:
    """A cell's lines joined: a word cut at a line's end by a hyphen joins the next line without a space (and without
    the hyphen where the book shows it was the printer's cut, ``mend_cut``)."""
    out = ""
    for text in lines:
        if not out:
            out = text
        elif out.endswith("-") and text[:1].islower():
            out = mend_cut(out, text, words)
        else:
            out += " " + text
    return out


def _words(glyphs) -> list:
    """The glyphs in words, left to right: a word ends where the printed line had a space or the white is a word space."""
    words, current = [], []
    for g in sorted(glyphs, key=lambda g: g.x0):
        if current and (current[-1].space_after or g.x0 - current[-1].x1 > 1.0):
            words.append(current)
            current = []
        current.append(g)
    return words + ([current] if current else [])


def table_rows(cells: list, head: bool = False) -> list:
    """The records of one ruled row: ``cells`` is per cell its lines [(foot, text, ...)] down the cell; each record is per
    cell the lines that belong to it. The row's records when its columns line up (see the section's note), else the
    one record of whole cells. A table's head is one record ("Sl." over "No." is one heading, "Sl. No.")."""
    def lined(i, foot):
        return any(abs(foot - item[0]) <= ROW_LINE for j, cell in enumerate(cells) if j != i for item in cell)

    counts = [sum(1 for item in cell if lined(i, item[0])) for i, cell in enumerate(cells)]
    k = max(counts, default=0)
    records = k >= 2 and sum(1 for c in counts if c == k) >= 2 and all(c in (0, 1, k) for c in counts)
    keys = k >= 2 and any(c == k and len(cell) == k and all(len(item[1]) <= TABLE_KEY for item in cell)
                          for c, cell in zip(counts, cells))
    later = [item[1] for i, cell in enumerate(cells) if counts[i] == k
             for item in [it for it in cell if lined(i, it[0])][1:]]
    wrapped = later and sum(1 for t in later if t[:1].islower() or t[:1] in "([") * 2 >= len(later)
    if head or wrapped or not (records or keys):     # a row whose cells wrap ("Present in" / "some") is one record
        return [[list(cell) for cell in cells]]
    first = next(i for i, c in enumerate(counts) if c == k)
    anchors = [item[0] for item in cells[first] if lined(first, item[0])]
    rows = [[[] for _ in cells] for _ in anchors]
    for i, cell in enumerate(cells):
        at = 0
        for item in cell:
            near = min(range(len(anchors)), key=lambda a: abs(anchors[a] - item[0]))
            if abs(anchors[near] - item[0]) <= ROW_LINE and lined(i, item[0]):
                at = near
            rows[at][i].append(item)
    return [row for row in rows if any(row)]


def side_divide(lines: list, width: float):
    """The divide beside a side column of short entries (a unit page's or a chapter's list of contents beside its first
    paragraph), or None. Found like a column divide from runs of a few characters; then the side's entries are the runs
    that stop short of the text's edge, and the divide is kept only when one stack of them (a line or two apart) is
    short and narrow, at least three of them starting at one edge (the rest wrapped under them), beside at least three
    runs of column text, and no line crosses the white between the widest entry and the text."""
    found = column_divide(lines, ASIDE_RUN)
    if not found:
        return None
    low, high = _divide_core(found)
    runs = [(min(g.x0 for g in run), max(g.x1 for g in run), len(text_of(run)), line.top, line.bottom,
             bool(PAGE_NUMBER.match(text_of(run)))) for line in lines for run in _runs(line)]

    def stack(entries):                 # the longest run of entries one under the other, a line or two apart
        best, current = [], []
        for r in sorted(entries, key=lambda r: r[3]):
            if current and r[3] - current[-1][3] > COLUMN_NEAR:
                current = []
            current.append(r)
            best = max(best, current, key=len)
        return best

    for side in ("l", "r"):
        text = [r for r in runs if r[2] >= COLUMN_RUN and (r[0] >= low if side == "l" else r[1] <= high)]
        if not text:
            continue
        edge = min(r[0] for r in text) if side == "l" else max(r[1] for r in text)
        entries = stack([r for r in runs if (r[1] < edge - 1 if side == "l" else r[0] > edge + 1)])
        if len(entries) < GUTTER_LINES:
            continue
        if sum(r[5] for r in entries) * 2 >= len(entries):
            continue                    # a contents page's numbers: each belongs to its line ("Interior of the Earth | 21")
        start = Counter(round(r[0]) for r in entries).most_common(1)[0][1]
        if (statistics.median(r[2] for r in entries) > TABLE_CELL or start < GUTTER_LINES
                or max(r[1] for r in entries) - min(r[0] for r in entries) > ASIDE_WIDTH * width):
            continue
        top, bottom = entries[0][3], entries[-1][4]
        if sum(1 for r in text if r[4] >= top and r[3] <= bottom) < GUTTER_LINES:
            continue
        # the white runs from the side's widest word to the text's edge: an entry may run up to the text with only a
        # word space between ("Structural Organisation in could be boredom")
        near = [l for l in lines if l.bottom >= top and l.top <= bottom]
        words = [(min(g.x0 for g in w), max(g.x1 for g in w)) for l in near for w in _words(l.glyphs)]
        if side == "l":
            white = (max([x1 for x0, x1 in words if x1 < edge - 2] + [max(r[1] for r in entries)]), edge)
        else:
            white = (edge, min([x0 for x0, x1 in words if x0 > edge + 2] + [min(r[0] for r in entries)]))
        if white[1] - white[0] >= 2 and not any(side_of(l.glyphs, white) == "across" for l in near):
            return white
    return None


# --- 5. words printed as pictures (2d i, part 2: tables, equations and a figure's words drawn as a picture or as
# outlines; Navin, 11 December 2026: the books first). The text layer has none of them: Physics 8's Table 8.1 (the
# Young's moduli of nine materials) is drawn as outlines, Chemistry 2's Table 2.6 (electronic configurations) and
# Chemistry 6's Ksp table are pictures, and the kidney's parts in Biology 16 are words on its picture. Each figure region
# is read by OCR (tesseract, through the QA section's runner, `bie/qa/native_quality_v2/documents.py`), and only the
# words no text-layer glyph covers are kept: under a "Table" caption they are rows, else the figure's words. OCR can
# misread a superscript or a dash, so such rows say where they came from (the page's notes) and the page image stays the
# check; a power of ten whose small digits OCR took for a sign is written "10^?" ("1.03 x 10^?"), never a wrong number. Where tesseract is not installed, the page is read as before and its notes say so.
OCR_DPI = 200
OCR_CONFIDENCE = 60.0       # per cent: a word OCR is less sure of is left out
LABEL_CONFIDENCE = 75.0     # per cent: a figure's word, where a drawing's strokes are often read as letters
OCR_COVERED = 2.0           # points around a text-layer glyph: an OCR word whose middle falls there is already read
OCR_COLUMN_GAP = 8.0        # points of white that every row of a picture table leaves between two columns
PICTURE_BLOCK = 9000        # block numbers from here on name words read from a page's pictures ("p0004-b9001")
TABLE_CAPTION = re.compile(r"(?i)^table\s+[0-9]")
UNREAD_POWER = re.compile(r"([x×]\s*10)[°º*”\"’']")   # "1.03 x 10°": OCR took the small 3 for a degree sign
TABLE_CAPTION_GAP = 40.0    # points between a table's caption and the picture under it
# A table's small digits (15 December 2026, the VM's OCR proof): read at one resolution, OCR slips on a table's figures
# ("9A" for Bone's 9.4 in Physics 8's Table 8.1, "-601,70" for -601.70, "107" for 10⁻⁷ in Chemistry 6's Ksp table), and
# each resolution slips on different words. A table picture is read twice more, and a word is changed only where both
# other reads see one word in the same place, agree on it and are surer of it; never a sign dropped, a word's letters
# and digits lost, a stray mark brought in, or a formula unmade ("MnS" stays). On the 94 files: 35 words changed, each
# checked against the page image: 32 right, 3 neither better nor worse, 0 wrong.
OCR_VOTE_DPI = (300, 400)
VOTE_MARKS = set(".,;:()[]{}+-−–×*/'’\"”°%^|=<>")
SIGNS = "+-−–"
OCR_FORMULA = re.compile(r"^((?:[A-Z][a-z]?[0-9]*)+)(\([a-z]{1,3}\))?[.,;:)]?$")


def ocr_reader():
    """A function (page, box, dpi=OCR_DPI) -> [(text, confidence %, x0, top, x1, bottom)] that reads the box of the page
    by OCR, or None where tesseract is not installed (``BIE_TESSERACT`` names another binary). It says ``votes``: a
    table picture is read at ``OCR_VOTE_DPI`` too (``vote_words``)."""
    found = os.environ.get("BIE_TESSERACT") or shutil.which("tesseract")
    if not found:
        return None
    path = os.path.realpath(found)
    from bie.qa.native_quality_v2.documents import OCRRunner

    with open(path, "rb") as binary:
        runner = OCRRunner(executable=path, executable_sha256=hashlib.sha256(binary.read()).hexdigest())

    def words(page, box, dpi=None):
        image = page.crop(box).to_image(resolution=dpi or OCR_DPI).original.convert("L")
        png = io.BytesIO()
        image.save(png, format="PNG")
        read, _ = runner.run(png.getvalue())
        scale = image.width / (box[2] - box[0])
        return [(w["text"], w["confidence_ppm"] / 10000, box[0] + w["box"][0] / scale, box[1] + w["box"][1] / scale,
                 box[0] + w["box"][2] / scale, box[1] + w["box"][3] / scale) for w in read]
    words.votes = True
    return words


def _middle_in(word, other) -> bool:
    x, y = (word[2] + word[4]) / 2, (word[3] + word[5]) / 2
    return other[2] <= x <= other[4] and other[3] <= y <= other[5]


def _formula(text: str) -> bool:
    """A chemical formula of the periodic table's symbols ("MnS", "AgCl", "PCl5(s)")."""
    m = OCR_FORMULA.match(text)
    return bool(m) and all(s in ELEMENTS for s in re.findall(r"[A-Z][a-z]?", m.group(1)))


def _fair_vote(base: str, voted: str) -> bool:
    """Whether another read's word may stand for OCR's first: no sign dropped or added, no letter or digit lost beyond
    one, no mark brought in that a page's table does not print, no formula made into a non-formula."""
    if (base[:1] in SIGNS) != (voted[:1] in SIGNS):
        return False
    if sum(c.isalnum() for c in voted) < sum(c.isalnum() for c in base) - 1:
        return False
    if any(not c.isalnum() and c not in VOTE_MARKS and not c.isspace() for c in voted):
        return False
    return not (_formula(base) and not _formula(voted))


def vote_words(base: list, others: list) -> tuple:
    """(words, changed): ``base``'s OCR words, each replaced by the other reads' word where both see exactly one word in
    its place (each middle inside the other's box, and no other base word's middle inside it), agree on it, are surer of it
    than the first read and the change is fair (``_fair_vote``); changed lists (first, voted)."""
    claims = {}
    for i, w in enumerate(base):
        for k, read in enumerate(others):
            for j, o in enumerate(read):
                if _middle_in(w, o):     # a wider word that covers two of the first read's words is neither's
                    claims.setdefault((k, j), []).append(i)
    out, changed = [], []
    for i, w in enumerate(base):
        picks = []
        for k, read in enumerate(others):
            here = [j for j, o in enumerate(read) if _middle_in(o, w) and _middle_in(w, o)]
            picks.append(read[here[0]] if len(here) == 1 and claims.get((k, here[0])) == [i] else None)
        if (len(picks) >= 2 and all(picks) and len({p[0] for p in picks}) == 1 and picks[0][0] != w[0]
                and min(p[1] for p in picks) > w[1] and _fair_vote(w[0], picks[0][0])):
            changed.append((w[0], picks[0][0]))
            w = (picks[0][0],) + tuple(w[1:])
        out.append(w)
    return out, changed


def _picture_lines(words) -> list:
    """OCR words in lines down the picture, each line's words left to right (a line: middles within 0.6 of a word)."""
    words = sorted(words, key=lambda w: (w[3] + w[5]) / 2)
    high = statistics.median(w[5] - w[3] for w in words)
    lines, current = [], []
    for w in words:
        if current and (w[3] + w[5]) / 2 - statistics.mean((c[3] + c[5]) / 2 for c in current) > 0.6 * high:
            lines.append(current)
            current = []
        current.append(w)
    return [sorted(line, key=lambda w: w[2]) for line in lines + [current]]


def picture_rows(words) -> list:
    """A picture table's rows "cell | cell": its lines, cut where every line leaves white (the columns)."""
    cover = set()
    for w in words:
        cover.update(range(math.floor(w[2]), math.ceil(w[4]) + 1))
    left, right = math.floor(min(w[2] for w in words)), math.ceil(max(w[4] for w in words))
    cuts, start = [], None
    for x in range(left, right + 1):
        if x not in cover and start is None:
            start = x
        elif x in cover and start is not None:
            if x - start >= OCR_COLUMN_GAP:
                cuts.append((start + x) / 2)
            start = None
    rows = []
    for line in _picture_lines(words):
        cells = [[] for _ in range(len(cuts) + 1)]
        for w in line:
            cells[sum(1 for c in cuts if (w[2] + w[4]) / 2 > c)].append(w[0])
        text = " | ".join(" ".join(c) for c in cells).strip()
        rows.append((UNREAD_POWER.sub(r"\1^?", text), line))
    return rows


def picture_words(page, lines, regions, ocr, changed=None) -> list:
    """[(kind, text, box in points, caption line id or None)]: the words of the page's figure regions that the text
    layer does not have, as table rows under a "Table" caption, else as the figure's words. A table's words are put to
    the vote of two more reads where the reader ``votes`` (``vote_words``); ``changed`` collects what the vote changed."""
    glyphs = [(g.x0 - OCR_COVERED, g.top - OCR_COVERED, g.x1 + OCR_COVERED, g.bottom + OCR_COVERED)
              for l in lines for g in l.glyphs]
    out = []
    for region in regions:
        box = (max(0.0, region[0] - FIGURE_PAD), max(0.0, region[1] - FIGURE_PAD),
               min(float(page.width), region[2] + FIGURE_PAD), min(float(page.height), region[3] + FIGURE_PAD))
        try:
            found = ocr(page, box)
        except Exception:                # a picture OCR cannot read: the page keeps what the text layer gave
            continue
        new = [w for w in found if w[1] >= OCR_CONFIDENCE and any(c.isalnum() for c in w[0])
               and not any(b[0] <= (w[2] + w[4]) / 2 <= b[2] and b[1] <= (w[3] + w[5]) / 2 <= b[3] for b in glyphs)]
        if not new:
            continue
        caption = next((l for l in lines if TABLE_CAPTION.match(l.text) and box[1] - TABLE_CAPTION_GAP <= l.bottom <= box[1] + 2 * FIGURE_PAD
                        and l.x0 < box[2] and l.x1 > box[0]), None)
        if caption is not None and getattr(ocr, "votes", False):
            try:                         # the other reads keep every word: a word OCR is less sure of still votes
                others = [ocr(page, box, dpi=dpi) for dpi in OCR_VOTE_DPI]
            except Exception:
                others = []
            if others:
                new, moved = vote_words(new, others)
                if changed is not None:
                    changed.extend(moved)
        if caption is not None:
            for text, line in picture_rows(new):
                out.append(("table", text, _union([w[2:6] for w in line]), caption.id))
        else:                            # a figure's words: OCR's specks and scraps of a drawing are left out
            words = [w for w in new if w[1] >= LABEL_CONFIDENCE and _wordlike(w[0])]
            for line in _picture_lines(words) if words else []:
                out.append(("label", " ".join(w[0] for w in line), _union([w[2:6] for w in line]), None))
    return out


def _wordlike(text: str) -> bool:
    """A figure's word read by OCR: three letters or more and mostly letters ("Glomerulus", "Henle's"), or a number of
    two digits or more ("105", "8.5")."""
    letters = sum(c.isalpha() for c in text)
    digits = sum(c.isdigit() for c in text)
    return (letters >= 3 and letters >= 0.75 * len(text)) or (digits >= 2 and digits + text.count(".") == len(text))


def _divide_core(divide) -> tuple:
    """The part of the divide that ink of either column never reaches (at least a point wide)."""
    low, high = divide[0] + 0.5, divide[1] - 0.5
    if high - low < 1.0:
        middle = (divide[0] + divide[1]) / 2
        low, high = middle - 0.5, middle + 0.5
    return low, high


def side_of(glyphs, divide) -> str:
    """"l", "r", "both" (ink on each side, none in the divide) or "across" (ink in the divide)."""
    low, high = _divide_core(divide)
    if any(g.x0 < high and g.x1 > low for g in glyphs):
        return "across"
    left, right = any(g.x1 <= low for g in glyphs), any(g.x0 >= high for g in glyphs)
    return "both" if left and right else ("l" if left else "r")


def _extent(glyphs) -> tuple:
    return (min(g.x0 for g in glyphs), min(g.top for g in glyphs), max(g.x1 for g in glyphs), max(g.bottom for g in glyphs))


def _running_key(text: str) -> str:
    """A head or foot line without its numbers: "PHOTOSYNTHESIS IN HIGHER PLANTS 139" and "... 141" are one running head;
    a line of only numbers (a page number, the edition "2024-25") has the empty key."""
    return re.sub(r"[^a-z]+", " ", text.lower()).strip()


def running_texts(pdf) -> set:
    """The keys of head and foot lines that repeat on at least three pages (running heads, book and part names)."""
    seen = Counter()
    for number, page in enumerate(pdf.pages, 1):
        height = float(page.height)
        keys = {_running_key(l.text) for l in page_lines(page, number)
                if l.top < HEAD_SHARE * height or l.top > FOOT_SHARE * height}
        seen.update(k for k in keys if k)
    return {k for k, count in seen.items() if count >= 3}


# --- 6. text printed sideways (2d i; found by part 4's reference check, 11 December 2026)
# A caption or a label printed at a right angle (Chemistry 3's periodic tables, "Fig. 3.2 Long form of the Periodic
# Table ..."; Geography's "Figure 1.2: Location of India in the Eastern World") comes out of the text layer as scraps
# of one or two letters ("B", "IIV"), and the chapter seemed to lack its figure. Its glyphs are read along their own
# baseline, bottom to top or top to bottom as each glyph's matrix turns it; the lines they make stand as the page's
# caption (Fig., Table) or as a figure's label, and the scraps go.
SIDEWAYS_BLOCK = 8000       # block numbers from here on name lines printed sideways ("p0006-b8001")
SIDE_LINE = 0.4             # glyphs whose baselines differ less than this share of their size stand on one line
SIDE_SPACE = 0.25           # white along the line, as a share of the size, that is a space between words
SIDE_BREAK = 3.0            # white this many sizes long ends a line
SIDE_JOIN = 2.0             # a caption's next line stands within this many sizes of it


def sideways(page) -> list:
    """The page's lines printed sideways: [(text, (x0, top, x1, bottom), kind, chars)] in reading order; ``kind`` is
    "caption" for a figure's or a table's caption, else "label"."""
    chars = [c for c in page.chars if not c.get("upright", True) and str(c["text"]).strip() and c.get("matrix")]
    groups: list = []
    for c in sorted(chars, key=lambda c: (c["matrix"][1] > 0, c["matrix"][4])):
        up = c["matrix"][1] > 0                 # turned anticlockwise: read from the bottom up
        size = float(c.get("size") or abs(c["matrix"][1]) or 1.0)
        g = next((g for g in groups if g["up"] == up and abs(g["x"] - c["matrix"][4]) <= SIDE_LINE * size), None)
        if g is None:
            g = {"up": up, "x": c["matrix"][4], "size": size, "chars": []}
            groups.append(g)
        g["chars"].append(c)
    runs = []
    for g in groups:
        cs = sorted(g["chars"], key=lambda c: -float(c["top"]) if g["up"] else float(c["top"]))
        run, text = [cs[0]], str(cs[0]["text"])
        for a, b in zip(cs, cs[1:]):
            gap = (float(a["top"]) - float(b["bottom"])) if g["up"] else (float(b["top"]) - float(a["bottom"]))
            if gap > SIDE_BREAK * g["size"]:
                runs.append((g, run, text))
                run, text = [b], str(b["text"])
                continue
            text += (" " if gap > SIDE_SPACE * g["size"] else "") + str(b["text"])
            run.append(b)
        runs.append((g, run, text))
    out = []
    for g, run, text in sorted(runs, key=lambda r: (r[0]["x"] if r[0]["up"] else -r[0]["x"])):
        box = (min(float(c["x0"]) for c in run), min(float(c["top"]) for c in run),
               max(float(c["x1"]) for c in run), max(float(c["bottom"]) for c in run))
        last = out[-1] if out else None
        if last and last[2] == "caption" and abs(box[0] - last[1][2]) <= SIDE_JOIN * g["size"] \
                and box[1] < last[1][3] and box[3] > last[1][1]:
            out[-1] = (last[0] + " " + text, (min(last[1][0], box[0]), min(last[1][1], box[1]), max(last[1][2], box[2]),
                                              max(last[1][3], box[3])), "caption", last[3] + run)
            continue
        out.append((text.strip(), box, "caption" if CAPTION.match(text.strip()) else "label", run))
    return [r for r in out if len(r[0]) >= 2]


def read_page(page, number: int, blocks, *, repeated=frozenset(), running_texts=frozenset(), ocr=None,
              math=None, words=None) -> PageReading:
    """The page read by code. ``blocks`` are the text layer's (id, text[, box]) for this page. Pieces keep every id, add
    ``<id>.2`` (``.3`` ...) for the further parts of a cut line, and leave out absorbed marks-only lines. With ``ocr``
    (see ``ocr_reader``), the words of the page's pictures that the text layer lacks are added as pieces numbered from
    ``PICTURE_BLOCK``."""
    width, height = float(page.width), float(page.height)
    lines = page_lines(page, number)
    if [(l.id, l.text) for l in lines] != [(b[0], b[1]) for b in blocks]:
        return PageReading(number, [Piece(b[0], b[1], tuple(b[2]) if len(b) > 2 else (0, 0, 1, 1)) for b in blocks], {},
                           ["text layer and characters differ: page kept as the text layer gave it"], repaired=False)

    def norm(box):
        return (round(box[0] / width, 4), round(box[1] / height, 4), round(box[2] / width, 4), round(box[3] / height, 4))

    sideway = sideways(page)             # text printed sideways: its scraps leave the lines; its lines come back below
    scraps = []
    if sideway:
        turned = {(round(float(c["x0"]), 1), round(float(c["top"]), 1)) for *_, run in sideway for c in run}
        scraps = [l for l in lines if l.glyphs and all((round(g.x0, 1), round(g.top, 1)) in turned for g in l.glyphs)]
        lines = [l for l in lines if l not in scraps]

    sizes = Counter(round(g.size, 1) for line in lines for g in line.glyphs)
    body = sizes.most_common(1)[0][0] if sizes else 10.0
    notes = []
    # a font's hidden glyphs first: Chemistry 6's Bookman puts its subscript digits in the private-use area too, and a
    # mark is found only once its digit is read ("H O(l) ⇌ H O (vap)" over a line "2 2" was H₂O ⇌ H₂O)
    numbered = cid_letters(lines)
    signs = symbol_signs(lines)
    absorbed = attach_marks(lines, body)
    strays = stray_subscripts(lines, body)
    absorbed.update(strays)
    letter_subscripts(lines)
    underlined = underlines(page, lines)
    if underlined:
        notes.append(f"{underlined} underlined glyphs kept (a line under each, P̲; an underlined plus read as ±)")
    capitals = join_capitals(lines)
    absorbed.update(capitals)
    if capitals:
        notes.append(f"{len(capitals)} titles in small capitals joined")
    lines = [l for l in lines if l.glyphs]
    starts = Counter(round(l.x0) for l in lines if abs(l.size - body) <= 0.3)
    margins = [x for x, count in starts.items() if count >= 3]
    marked = sum(1 for l in lines if l.changed)
    if marked:
        notes.append(f"{marked} lines got back their subscripts or superscripts ({len(absorbed)} marks-only lines absorbed)")
    if signs:
        notes.append(f"{signs} glyphs a font hid read as their own signs (Symbol m → µ, q → θ, D → Δ; private-use "
                     "letters; a bullet font's l → ●)")
    if numbered:
        notes.append(f"{numbered} numbered glyphs of a font with no text map read in the standard Macintosh order")
    arrows = drawn_arrows(page, lines)
    if arrows:
        notes.append(f"{arrows} equilibrium arrows drawn as two half-arrows read as ⇌")
    roots = drawn_roots(page, lines)
    if roots:
        notes.append(f"{roots} root signs drawn as strokes read as √")
    halves = drawn_fractions(page, lines)
    if halves:
        absorbed.update(halves)
        lines = [l for l in lines if l.glyphs]
    fractions = sum(1 for l in lines for g in l.glyphs if g.font == "drawn" and ("/" in g.text or g.text in VULGAR.values()))
    if fractions:
        notes.append(f"{fractions} fractions drawn with a bar read inline (½, (a)/(b))")
    if math is not None:
        unread = []
        drawn = drawn_equations(page, lines, math, unread)
        if drawn:
            notes.append(f"{len(drawn)} equations drawn without text read by the mathematics reader (pix2tex): "
                         + "; ".join(drawn[:3]) + (" …" if len(drawn) > 3 else "") + ": check them against the page image")
        if unread:
            notes.append(f"{len(unread)} equations drawn without text that the mathematics reader could not read "
                         f"({', '.join(unread)}): read them on the page image")
    letters = state_letters(lines)
    if letters:
        notes.append(f"{letters} letters printed as digits read as letters (the liquid's (l), an alcohol's -ol)")
    degrees = degree_signs(lines)
    if degrees:
        notes.append(f"{degrees} degree signs printed as a small raised o or 0 read as °")
    nuclei = nuclides(lines)
    if nuclei:
        notes.append(f"{nuclei} nuclides read with their mass and atomic numbers in order before the symbol (³⁵₁₇Cl)")
    running = {l.id for l in lines if (l.top < HEAD_SHARE * height or l.top > FOOT_SHARE * height)
               and (_running_key(l.text) in running_texts or not _running_key(l.text))}
    regions = figure_regions(page, repeated)
    body_lines = [l for l in lines if l.id not in running]
    bands = gutters(body_lines)
    divide = column_divide(body_lines) or side_divide(body_lines, width)
    split = (divide[0] + divide[1]) / 2 if divide else None

    # Cut each line at a shared gutter, where one side of a gap is a figure's and the other is not, and at the column
    # divide when no ink crosses it (the white there can be narrower than a gutter's: a justified line ends close to it).
    parts_of = {}
    for line in lines:
        if line.id in running:
            parts_of[line.id] = [line.glyphs]
            continue
        cuts = []
        for a, b in _gaps(line):
            middle = (a + b) / 2
            left = [g for g in line.glyphs if (g.x0 + g.x1) / 2 < middle]
            right = [g for g in line.glyphs if (g.x0 + g.x1) / 2 > middle]
            if any(min(b, gb) - max(a, ga) >= 2 for ga, gb in bands) or (
                    _inside(_extent(left), regions) != _inside(_extent(right), regions)):
                cuts.append(middle)
        if divide and side_of(line.glyphs, divide) == "both":
            cuts = [c for c in cuts if not divide[0] - 2 <= c <= divide[1] + 2] + [split]
        parts_of[line.id] = _cut(line.glyphs, sorted(cuts)) if cuts else [line.glyphs]

    # Ruled tables cell by cell: each glyph of a part inside a table's rules goes to the cell it stands in (or the nearest
    # one); the table's records stand where its first part was read, each one piece "cell | cell", the other parts' ids
    # absorbed into their record. A caption inside the frame stays the caption.
    def pid_of(line_id, k):
        return line_id if k == 0 else f"{line_id}.{k + 1}"

    grids, consumed, table_pieces = ruled_tables(page, regions), {}, {}
    rank = {pid_of(line.id, k): (n, k) for n, line in enumerate(lines) for k in range(len(parts_of[line.id]))}
    for t, grid in enumerate(grids):
        boxes = [(r, c, box) for r, row in enumerate(grid[4]) for c, box in enumerate(row) if box]
        if not boxes:
            continue
        placed = {}                   # (row, cell) -> {part id: [glyphs]}
        for line in body_lines:
            for k, part in enumerate(parts_of[line.id]):
                if (line.id, k) in consumed or not _inside(_extent(part), [grid[:4]], pad=2.0) or CAPTION.match(text_of(part)):
                    continue
                for word in _words(part):      # a whole word to one cell: a rule drawn into "Homo" does not split it
                    cx = (min(g.x0 for g in word) + max(g.x1 for g in word)) / 2
                    cy = statistics.median((g.top + g.bottom) / 2 for g in word)
                    r, c, _ = min(boxes, key=lambda b: (0 if b[2][0] <= cx <= b[2][2] and b[2][1] <= cy <= b[2][3] else 1,
                                                        abs((b[2][0] + b[2][2]) / 2 - cx) + abs((b[2][1] + b[2][3]) / 2 - cy)))
                    placed.setdefault((r, c), {}).setdefault(pid_of(line.id, k), []).extend(word)
                consumed[(line.id, k)] = t
        pieces_here, used, head = [], set(), True
        for r, row in enumerate(grid[4]):
            cells = [sorted(((max(g.bottom for g in gl), text_of(gl), pid, gl) for pid, gl in placed.get((r, c), {}).items()),
                            key=lambda item: (item[0], rank[item[2]])) for c in range(len(row))]
            if not any(cells):
                continue
            records, head = table_rows(cells, head), False
            for record in records:
                ids = sorted({item[2] for cell in record for item in cell}, key=rank.get)
                text = " | ".join(_cell_text([item[1] for item in cell], words) for cell in record)
                free = [i for i in ids if i not in used]
                if not free:                  # every line of it already names a record: it joins the last one
                    last = pieces_here[-1]
                    pieces_here[-1] = Piece(last.id, last.text + " " + text, last.box, "table")
                    continue
                pid = free[0]
                used.add(pid)
                glyphs = [g for cell in record for item in cell for g in item[3]]
                pieces_here.append(Piece(pid, text, norm(_extent(glyphs)), "table"))
                for other in ids:
                    if other not in used:
                        absorbed.setdefault(other, pid)
        if pieces_here:
            first = min((key for key, tt in consumed.items() if tt == t), key=lambda key: rank[pid_of(*key)])
            table_pieces[first] = pieces_here
            notes.append(f"a ruled table read cell by cell ({len(pieces_here)} rows)")
    for key, value in list(absorbed.items()):
        if value is not None and any(p.id == key for ps in table_pieces.values() for p in ps):
            del absorbed[key]
    grid_ids = {p.id for ps in table_pieces.values() for p in ps}

    # the right column's own edge is a margin too: its lines' parts start there (a worked example beside a figure)
    part_starts = Counter(round(min(g.x0 for g in part)) for line in body_lines for part in parts_of[line.id][1:]
                          if abs(statistics.median(g.size for g in part) - body) <= 0.3)
    margins = margins + [x for x, count in part_starts.items() if count >= GUTTER_LINES and x not in margins]

    def kind_of(glyphs, text, line_id, whole=False):
        if line_id in running:
            return "running"
        box = _extent(glyphs)
        size = statistics.median(g.size for g in glyphs)
        small = size < 0.95 * body
        if CAPTION.match(text) and size <= body - 0.2:
            return "caption"
        if ARROW.search(text):
            return "equation"
        if whole and text.strip() in ZONES:
            return "heading"
        if whole and len(text) <= HEADING_CHARS and (size >= TITLE * body or max(g.size for g in glyphs) >= CHAPTER_TITLE * body or (
                SECTION.match(text) and (size > body + 0.4 or _upper_share(text) >= 0.6))):
            return "heading"
        ruled = [r for r in regions if len(r) > 4 and r[4] and _inside(box, [r], pad=2.0)]
        if ruled and not (box[2] - box[0]) >= BOX_LINE * (ruled[0][2] - ruled[0][0]):
            return "table"           # a line across most of its ruled box is the box's text (a worked example)
        at_margin = not small and any(abs(box[0] - m) <= 2 for m in margins) and (whole or len(text) > LINE_LABEL_CHARS)
        if _inside(box, regions, ruled=False) and not at_margin and (
                small or len(text) <= (LINE_LABEL_CHARS if whole else LABEL_CHARS)):
            return "label"
        return "text"

    entries = []                # (line, piece, side box)
    for line in lines:
        parts = parts_of[line.id]
        if any((line.id, k) in consumed for k in range(len(parts))):
            for k, glyphs in enumerate(parts):
                if (line.id, k) in table_pieces:
                    entries += [(line, piece) for piece in table_pieces[(line.id, k)]]
                elif (line.id, k) not in consumed:
                    text = text_of(glyphs)
                    entries.append((line, Piece(pid_of(line.id, k), text, norm(_extent(glyphs)), kind_of(glyphs, text, line.id))))
            continue
        texts = [line.text] if len(parts) == 1 else [text_of(p) for p in parts]
        if len(parts) >= 2 and all(len(t) <= TABLE_CELL for t in texts) and line.id not in running:
            entries.append((line, Piece(line.id, " | ".join(texts), norm(_extent(line.glyphs)), "table")))
            continue
        for k, (glyphs, text) in enumerate(zip(parts, texts)):
            pid = line.id if k == 0 else f"{line.id}.{k + 1}"
            entries.append((line, Piece(pid, text, norm(_extent(glyphs)), kind_of(glyphs, text, line.id, len(parts) == 1))))
    rows = [i for i, (line, piece) in enumerate(entries) if piece.kind == "table" and len(parts_of[line.id]) > 1
            and " | " in piece.text and piece.id not in grid_ids]
    order_of = {line.id: k for k, line in enumerate(body_lines)}

    def beside_column_text(line):
        """Is the line cut only at the divide, with a line of column text just above or below it ("Dykes" beside a
        paragraph's last words "called sills.")?"""
        if not divide or len(parts_of[line.id]) != 2 or side_of(line.glyphs, divide) != "both":
            return False
        k = order_of.get(line.id)
        near = [body_lines[j] for j in (k - 1, k + 1) if k is not None and 0 <= j < len(body_lines)]
        return any(abs(other.top - line.top) <= 2.5 * body and side_of(other.glyphs, divide) != "across"
                   and any(len(text_of(p)) > TABLE_CELL for p in parts_of[other.id]) for other in near)

    for i in reversed(rows):            # a row of short cells with no such row next to it is one line, not a table
        line, piece = entries[i]
        if beside_column_text(line):
            parts = parts_of[line.id]    # the two columns' short ends: their parts, not a table row
            entries[i:i + 1] = [(line, Piece(line.id if k == 0 else f"{line.id}.{k + 1}", text_of(p), norm(_extent(p)),
                                             kind_of(p, text_of(p), line.id))) for k, p in enumerate(parts)]
            continue
        if any(j in rows and abs(entries[j][0].top - line.top) <= 40 for j in (i - 1, i + 1)):
            continue
        if _inside(_extent(line.glyphs), regions, ruled=True):
            continue
        if any(min(b, gb) - max(a, ga) >= 2 for a, b in _gaps(line) for ga, gb in bands):
            parts = parts_of[line.id]    # two columns that happen to be short here: their parts, not a table row
            entries[i:i + 1] = [(line, Piece(line.id if k == 0 else f"{line.id}.{k + 1}", text_of(p), norm(_extent(p)),
                                             kind_of(p, text_of(p), line.id))) for k, p in enumerate(parts)]
            continue
        parts_of[line.id] = [line.glyphs]
        entries[i] = (line, Piece(line.id, line.text, norm(_extent(line.glyphs)), kind_of(line.glyphs, line.text, line.id, True)))

    # rows of a table printed without rules, one under the next: their cells by the white bands all of them share
    unruled = [i for i, (line, piece) in enumerate(entries) if piece.kind == "table" and " | " in piece.text
               and piece.id not in grid_ids and "." not in piece.id.rsplit("-b", 1)[-1]]
    blocks, current = [], []
    for i in unruled:
        line = entries[i][0]
        if current and (i != current[-1] + 1 or line.top - entries[current[-1]][0].bottom > 1.5 * body):
            blocks.append(current)
            current = []
        current.append(i)
    blocks.append(current)
    for block in blocks:
        if len(block) < RIVER_ROWS:
            continue
        cells = river_cells([entries[i][0].glyphs for i in block])
        if not cells or len(cells[0]) <= max(entries[i][1].text.count(" | ") + 1 for i in block):
            continue                     # no more columns than the rows' own parts: as they were
        filled = [c for row in cells for c in row if c]
        if any(len(c) > RIVER_CELL for c in filled) or sum(1 for c in filled if RIVER_NUMBER.match(c)) < RIVER_NUMBERS * len(filled):
            continue                     # words, not a grid of figures: an index, a contents page, a matching list
        for i, row in zip(block, cells):
            line, piece = entries[i]
            entries[i] = (line, Piece(piece.id, " | ".join(row).strip(), piece.box, "table"))

    # The page in bands: a line of text across the divide (or a title) ends a band; inside a band the left column is read,
    # then the right one. Tables, boxes, captions and a figure's words do not end a band (the columns run on around them):
    # one that stands across the divide is read in the left column, at its place down the page. A side of short entries
    # beside longer text is an aside, read after the text.
    flow = [e for e in entries if e[1].kind != "running"]
    out = []

    def across(piece):
        low, high = _divide_core(divide)
        return piece.box[0] * width < high and piece.box[2] * width > low

    def floats(piece):
        return piece.kind in ("table", "caption", "label") or _inside(
            (piece.box[0] * width, piece.box[1] * height, piece.box[2] * width, piece.box[3] * height), regions, pad=2.0)

    def ends_band(line, piece):
        if across(piece) and not floats(piece):
            return True
        big = line.size >= TITLE * body or max(g.size for g in line.glyphs) >= CHAPTER_TITLE * body
        return len(parts_of[line.id]) == 1 and big and piece.kind in ("text", "heading")

    groups, current = [], []
    for entry in flow:
        if divide and ends_band(*entry):
            if current:
                groups.append(current)
            groups.append([entry])
            current = []
        else:
            current.append(entry)
    if current:
        groups.append(current)
    for group in groups:
        if not divide or len(group) == 1:
            out += [piece for _, piece in group]
            continue
        left = [i for i, (_, piece) in enumerate(group) if across(piece) or (piece.box[0] + piece.box[2]) / 2 * width < split]
        right = [i for i in range(len(group)) if i not in left]
        for idx in (left, right):          # a side that is mostly a figure's words: its short words are the figure's too
            kinds = [group[i][1].kind for i in idx]
            if kinds and kinds.count("label") * 2 >= len(kinds):
                for i in idx:
                    line, piece = group[i]
                    if piece.kind == "text" and len(piece.text) <= LABEL_CHARS:
                        group[i] = (line, Piece(piece.id, piece.text, piece.box, "label"))
        texts = {side: [group[i][1] for i in idx if group[i][1].kind == "text"] for side, idx in (("l", left), ("r", right))}
        order = left + right
        if texts["l"] and texts["r"]:
            def narrow(ps):
                return (max(p.box[2] for p in ps) - min(p.box[0] for p in ps)) <= ASIDE_WIDTH
            short = {side: statistics.median(len(p.text) for p in ps) <= TABLE_CELL and narrow(ps)
                     for side, ps in texts.items()}
            if short["l"] and not short["r"]:
                order = right + left
            for side, idx in (("l", left), ("r", right)):
                if short[side] and not short["r" if side == "l" else "l"]:
                    for i in idx:
                        line, piece = group[i]
                        if piece.kind == "text":
                            group[i] = (line, Piece(piece.id, piece.text, piece.box, "aside"))
            notes.append(f"two columns read one after the other ({len(left)} + {len(right)} lines)")
        out += [group[i][1] for i in order]
    pieces = [e[1] for e in entries if e[1].kind == "running" and e[0].top < HEAD_SHARE * height] + out + [
        e[1] for e in entries if e[1].kind == "running" and e[0].top >= HEAD_SHARE * height]
    pieces = [Piece(p.id, PRIVATE.sub("", p.text).strip(), p.box, p.kind) for p in pieces]
    merged = []
    for piece in pieces:       # "Light" printed over the arrow of the equation under it: CO₂ + H₂O —Light→ ...
        if (merged and piece.kind == "equation" and merged[-1].kind in ("text", "label")
                and len(merged[-1].text) <= ARROW_WORD and " " not in merged[-1].text
                and -14 / height <= piece.box[1] - merged[-1].box[3] <= 14 / height
                and merged[-1].box[0] >= piece.box[0] and merged[-1].box[2] <= piece.box[2]):
            word = merged.pop()
            absorbed[word.id] = piece.id
            piece = Piece(piece.id, ARROW.sub(lambda m: f"—{word.text}{m.group(0)}", piece.text, count=1), piece.box,
                          piece.kind)
        merged.append(piece)
    size_of = {}
    for line in lines:
        for k, part in enumerate(parts_of[line.id]):
            size_of[line.id if k == 0 else f"{line.id}.{k + 1}"] = statistics.median(g.size for g in part)
    for caption in [p for p in merged if p.kind == "caption"]:     # a caption's further lines are the caption
        current = caption
        while True:
            below = [p for p in merged if p is not current and p.kind in ("text", "aside", "label")
                     and -2 <= (p.box[1] - current.box[3]) * height <= CAPTION_GAP
                     and (caption.box[0] * width - 12 <= p.box[0] * width <= caption.box[2] * width)
                     and p.box[2] * width <= caption.box[2] * width + 12
                     and abs(size_of.get(p.id, 0) - size_of.get(caption.id, 0)) <= 0.3]
            if not below:
                break
            nxt = below[0]
            at = merged.index(current)
            joined = Piece(current.id, current.text + " " + nxt.text,
                           (current.box[0], current.box[1], max(current.box[2], nxt.box[2]), nxt.box[3]), "caption")
            merged[at] = joined
            merged.remove(nxt)
            absorbed[nxt.id] = current.id
            current = joined
    for cap in [p for p in merged if len(p.text) == 1 and p.text.isupper() and size_of.get(p.id, 0) >= DROP_CAP * body]:
        at = merged.index(cap)           # a drop capital: "T" over "he ocean water is dynamic" is "The ocean water ..."
        if at + 1 < len(merged) and merged[at + 1].kind == "text" and merged[at + 1].text[:1].islower() \
                and merged[at + 1].box[1] <= cap.box[3] and merged[at + 1].box[0] >= cap.box[0]:
            nxt = merged[at + 1]
            merged[at] = Piece(nxt.id, cap.text + nxt.text, (cap.box[0], min(cap.box[1], nxt.box[1]), nxt.box[2], nxt.box[3]),
                               "text")
            del merged[at + 1]
            absorbed[cap.id] = nxt.id
    for heading in [p for p in merged if p.kind == "heading"]:      # a heading set on two lines is one heading
        at = merged.index(heading)
        if at + 1 < len(merged):
            nxt = merged[at + 1]
            if (nxt.kind == "text" and _upper_share(nxt.text) >= 0.8 and len(nxt.text) <= 60
                    and -2 <= (nxt.box[1] - heading.box[3]) * height <= 6
                    and abs(size_of.get(nxt.id, 0) - size_of.get(heading.id, 0)) <= 0.3):
                merged[at] = Piece(heading.id, heading.text + " " + nxt.text,
                                   (heading.box[0], heading.box[1], max(heading.box[2], nxt.box[2]), nxt.box[3]), "heading")
                del merged[at + 1]
                absorbed[nxt.id] = heading.id
    if ocr is not None and regions:      # words printed as pictures: a table's rows under its caption, else figure words
        # the scraps of sideways text still cover their place: OCR must not read them again as a picture's words
        voted = []
        found = picture_words(page, [l for l in lines if l.id not in running] + scraps, regions, ocr, changed=voted)
        after = {}                       # a caption's id: the last piece put under it
        for k, (kind, text, box, caption) in enumerate(found):
            piece = Piece(f"p{number:04d}-b{PICTURE_BLOCK + k + 1:04d}", text, norm(box), kind)
            anchor = after.get(caption, caption)
            at = next((i for i, p in enumerate(merged) if p.id == anchor), None) if caption else None
            merged.insert(at + 1, piece) if at is not None else merged.append(piece)
            if caption:
                after[caption] = piece.id
        if found:
            rows = sum(1 for kind, *_ in found if kind == "table")
            notes.append(f"{len(found)} lines of words printed as pictures read by OCR ({rows} table rows, "
                         f"{len(found) - rows} figure lines): check them against the page image")
        if voted:
            notes.append(f"{len(voted)} table words taken from two more OCR reads that agreed: "
                         + ", ".join(f"{a!r} → {b!r}" for a, b in voted[:6]) + (" …" if len(voted) > 6 else ""))
    if sideway:
        for k, (text, box, kind, _) in enumerate(sideway):
            merged.append(Piece(f"p{number:04d}-b{SIDEWAYS_BLOCK + k + 1:04d}", text, norm(box), kind))
        for scrap in scraps:
            absorbed[scrap.id] = f"p{number:04d}-b{SIDEWAYS_BLOCK + 1:04d}"
        notes.append(f"{len(sideway)} lines printed sideways read along their own baseline "
                     f"({sum(1 for r in sideway if r[2] == 'caption')} captions; {len(scraps)} scraps of them left out)")
    labels = [p for p in merged if p.kind == "label"]
    rest = [p for p in merged if p.kind != "label"]
    at = next((i + 1 for i, p in enumerate(rest) if p.kind == "caption"), None)
    if at is None:
        at = len(rest) - sum(1 for p in rest if p.kind == "running" and p.box[1] >= HEAD_SHARE)
    pieces = rest[:at] + labels + rest[at:]
    from .hisaab import check as balance_check      # an equation as read that does not balance: a sign or a number lost
    for finding in balance_check("\n".join(p.text for p in pieces if p.kind != "running"), whole_lines=True):
        notes.append(f"{finding['why']} (as read; check it on the page image)")
    for kind, words in (("label", "figure words kept out of the text"), ("table", "table rows kept as rows"),
                        ("equation", "equations"), ("aside", "side-column lines")):
        count = sum(1 for p in pieces if p.kind == kind)
        if count:
            notes.append(f"{count} {words}")
    # the words printed in bold inside the text: the page's key terms, kept with the piece they stand in
    kinds = {p.id: p.kind for p in pieces}
    bold = []
    for pid, term in bold_terms(lines, parts_of, pid_of, skip=running):
        home = pid
        while home in absorbed and absorbed[home] and home not in kinds:
            home = absorbed[home]
        if kinds.get(home) in ("text", "aside", "equation") and (home, term) not in bold:
            bold.append((home, term))
    if bold:
        notes.append(f"{len(bold)} words printed in bold kept as the page's key terms")
    return PageReading(number, pieces, absorbed, notes, bold=bold)


def read(pdf_bytes: bytes, blocks_by_page: dict, *, ocr="auto", math="auto") -> dict:
    """{page number: PageReading}; ``blocks_by_page`` is {page: [(id, text, box)]} from the text layer. ``ocr``: "auto"
    reads the pages' pictures where tesseract is installed (``BIE_PICTURE_OCR=0`` turns it off), None never does.
    ``math``: "auto" reads equations drawn without text where the mathematics reader's checked files are on the
    machine (``bie.brain.ganit``; nothing is downloaded here; ``BIE_GANIT=0`` turns it off), None never does."""
    import pdfplumber

    if ocr == "auto":
        ocr = ocr_reader() if os.environ.get("BIE_PICTURE_OCR", "1") != "0" else None
    if math == "auto":
        from .ganit import LazyReader
        math = LazyReader()
    out = {}
    words = book_words(str(block[1]) for blocks in blocks_by_page.values() for block in blocks)
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        repeated, heads = repeated_pictures(pdf), running_texts(pdf)
        for number, blocks in blocks_by_page.items():
            out[number] = read_page(pdf.pages[number - 1], number, blocks, repeated=repeated, running_texts=heads, ocr=ocr,
                                    math=math, words=words)
    return out


COMBINING = re.compile(r"[\u0300-\u036f]")      # marks printed over or under a letter (an underline: S̲U̲M̲)


def _plain_marks(text: str) -> str:
    return COMBINING.sub("", text)


def _section_key(number: str) -> tuple:
    return tuple(int(part) for part in number.rstrip(".").split("."))


def _missed_heading(text: str, current: str) -> bool:
    """Is this text-or-table block a heading the reader did not mark? A zone's name alone (SUMMARY, EXERCISES), or a
    numbered title in capitals that comes after the current section of the same chapter."""
    if text in ZONES:
        return True
    if not SECTION.match(text) or len(text) > HEADING_CHARS or _upper_share(text) < 0.8:
        return False
    number = text.split()[0].rstrip(".")
    if not current:
        return False                          # the opening's contents list is no heading; the first comes marked
    try:
        new, old = _section_key(number), _section_key(current)
    except ValueError:
        return False
    return new[0] == old[0] and new > old


def chapter_structure(pages) -> dict:
    """The chapter's printed structure from the reader's headings, by code: ``headings`` in reading order (the numbered
    sections "11.6", "11.6.1" ... and the zones SUMMARY, EXERCISES) and ``of_block``: {block id: {"section", "title",
    "zone"}} for every block (section "" before the first numbered heading: the unit page, the chapter's opening;
    zone "body", "summary", "exercise" or "points_to_ponder")."""
    current = {"section": "", "title": "", "zone": "body"}
    headings, of_block = [], {}
    for page in pages:
        blocks = list(page.blocks)
        for at, block in enumerate(blocks):
            kind = getattr(block, "kind", "text") or "text"
            text = " ".join(_plain_marks((block.text or "").replace("|", " ") if kind == "table" else (block.text or "")).split())
            if kind in ("text", "table") and _missed_heading(text, current["section"]):
                # A heading the reader took for a table or plain text (Physics keph102, 24 December 2026: "2.4 KINEMATIC
                # EQUATIONS FOR" in widely spaced capitals read as three cells, its title going on in the next block;
                # "S̲U̲M̲M̲A̲R̲Y̲" underlined letter by letter): only capitals, short, and for a section, numbered after the
                # one before it in the same chapter. Its title takes the next block too when that goes on in capitals.
                kind = "heading"
                nxt = blocks[at + 1] if at + 1 < len(blocks) else None
                more = " ".join(_plain_marks(getattr(nxt, "text", "") or "").split()) if nxt is not None else ""
                if SECTION.match(text) and more and len(text) + len(more) < HEADING_CHARS and _upper_share(more) >= 0.8 \
                        and not SECTION.match(more) and more not in ZONES:
                    text = f"{text} {more}"
            if kind == "heading" and SECTION.match(text):
                number = text.split()[0].rstrip(".")
                current = {"section": number, "title": text[len(text.split()[0]):].strip(), "zone": "body"}
                headings.append({"block_id": block.id, "page": page.number, "number": number, "title": current["title"],
                                 "level": number.count("."), "zone": "body"})
            elif kind == "heading" and text in ZONES:
                current = {"section": current["section"], "title": text.title(), "zone": ZONES[text]}
                headings.append({"block_id": block.id, "page": page.number, "number": "", "title": text.title(), "level": 0,
                                 "zone": ZONES[text]})
            if kind != "running":
                of_block[block.id] = dict(current)
    return {"headings": headings, "of_block": of_block}

