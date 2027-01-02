"""The film watched by one who hears nothing and does not know what it says (31 December 2026).

Why. "Film ko mute karke bhi verify karna" (Navin, 30 December 2026). Claude did, line by line, on film b of 11.7.2, found three weak places and told them; Navin watched it without its sound the same evening and was at a loss at three others: STABLE over the wrong
molecule, water that came and went, a COOH without its hydrogen. Whoever has read the lines sees in a picture what he knows is meant. So the one who looks must not know them: a fresh reader gets the pictures alone, no subtitle, and writes what he sees, which thing
each large word names to him, and what he would ask. Only then is he given the lines, and says of each whether the picture told it, told half of it, or told something else.

What code does: it picks each line's pictures (the moments that differ most, so that what comes for half a second is among them), cuts the subtitle off, lays them out, writes both questions, and reads the answers. It is a look and no gate: what he finds is written
into the run's report for whoever judges the film, and holds nothing back. No subject is known here."""
from __future__ import annotations

import json
import re
from pathlib import Path

SCHEMA = "bie.mook/1"
EK_ME = 3                                       # pictures in a row: a name of 33 px on a screen of 1280 is still read
ZYADA = 6                                       # of one line, at the most
KAM = 2
ROWS = 5                                        # rows on a sheet
SUB = 0.8                                       # the stage is this much of the height; the subtitle is below it
FARAK = 9.0                                     # how much a picture must differ from those chosen, in the sixteenth of it where it differs most, 0 to 255
HAAL = ("sahi", "adhoora", "ulta")


def _blocks(path: Path):
    from PIL import Image
    im = Image.open(path).convert("L")
    return im.crop((0, 0, im.width, int(SUB * im.height))).resize((160, 72))


def chuno(frames: list, zyada: int = ZYADA) -> list:
    """Of one line's pictures those to be looked at, in time: first the states in which it rests (their last picture, the longest rests first), then, one by one, of what passes between them the picture that is most unlike all that are chosen, while it is unlike enough. What it is
    unlike in may be small, a name that comes: two pictures are held against each other block by block."""
    from PIL import ImageChops, ImageStat
    if len(frames) <= KAM:
        return list(frames)
    small = [_blocks(f) for f in frames]
    def farak(a, b) -> float:
        d = ImageChops.difference(a, b)
        return max(ImageStat.Stat(d.crop((x, y, x + 20, y + 18))).mean[0] for y in range(0, 72, 18) for x in range(0, 160, 20))
    rests = [[0]]
    for i in range(1, len(frames)):
        rests[-1].append(i) if farak(small[i], small[rests[-1][-1]]) < FARAK else rests.append([i])
    got = [r[-1] for r in sorted(rests, key=len, reverse=True) if len(r) > 1][:zyada - 1] or [len(frames) - 1]
    door = [min(farak(s, small[g]) for g in got) for s in small]
    while len(got) < zyada:
        i = max(range(len(frames)), key=lambda k: door[k])
        if door[i] < FARAK:
            break
        got.append(i)
        door = [min(d, farak(s, small[i])) for d, s in zip(door, small)]
    if len(got) < KAM:
        got = [0, *got] if got[0] else [0, len(frames) - 1]
    return [frames[i] for i in sorted(got)]


def patre(frames: Path, out: Path) -> list:
    """The sheets: for each line of a looked-at film ("<line>-<second>.jpg", ``tools/film_look.py``) its chosen pictures without the subtitle, each under its line's number and its second. [the sheets, in order]."""
    from PIL import Image, ImageDraw, ImageFont
    by: dict = {}
    for f in sorted(Path(frames).glob("*.jpg")):
        n, _, sec = f.stem.partition("-")
        if n.isdigit() and re.fullmatch(r"\d+(?:\.\d+)?", sec):
            by.setdefault(int(n), []).append(f)
    rows = []
    for n, fs in sorted(by.items()):
        fs = sorted(fs, key=lambda f: float(f.stem.partition("-")[2]))
        fs = chuno(fs[1:] if len(fs) > 3 else fs)                        # (in a line's first picture the one before it is still going out)
        rows += [(n, fs[i:i + EK_ME]) for i in range(0, len(fs), EK_ME)]
    if not rows:
        return []
    with Image.open(rows[0][1][0]) as im:
        W, H = im.size
    h, patti, font, made = int(SUB * H), 20, None, []
    try:
        font = ImageFont.load_default(16)
    except TypeError:                            # an older Pillow has its one small letter
        font = ImageFont.load_default()
    Path(out).mkdir(parents=True, exist_ok=True)
    for k in range(0, len(rows), ROWS):
        part = rows[k:k + ROWS]
        sheet = Image.new("RGB", (W * EK_ME, (h + patti) * len(part)), "white")
        d = ImageDraw.Draw(sheet)
        for r, (n, fs) in enumerate(part):
            for c, f in enumerate(fs):
                x, y = c * W, r * (h + patti)
                sheet.paste(Image.open(f).convert("RGB").crop((0, 0, W, h)), (x, y + patti))
                d.text((x + 6, y + 1), f"{n}   ·   {float(f.stem.partition('-')[2]):.1f} s", fill="black", font=font)
        made.append(Path(out) / f"patra-{k // ROWS + 1:02d}.jpg")
        sheet.save(made[-1], quality=88)
    return made


# ---- what is asked of him ------------------------------------------------------------------------------------------------
DEKHO = """You are a learner. A film for your class runs with its sound off, and there are no subtitles. You see only its pictures. They are on these sheets; open them one after another with the Read tool, and open nothing else, no other file and no folder:
{patre}
Each picture has the number of its part of the film above it, and its second. The pictures of one part follow each other from left to right, and go on in the next row while the number is the same. There are {kitne} parts.

Go by the pictures alone. Do not say what the subject teaches; say what you see. For each part write:
- "dekha": what happens, in one sentence: what moves, comes, goes, joins, breaks, changes, and from what to what. When nothing happens: "khada".
- "naam": for each word that stands large on the picture, or that is lit, which thing in the picture you take it to name.
- "sawaal": what you would ask the teacher here, each in one short sentence with the second: a thing that comes or goes and you cannot see why or what it did; a word that seems to name another thing than it may be meant for; a part that is named or lit, and something of it that you cannot find; an arrow whose from or to you cannot tell. Only what really puzzles you: [] is a good answer.

Write {work}/mook.json: {{"1": {{"dekha": "...", "naam": {{"<the word>": "<the thing>"}}, "sawaal": []}}, "2": ...}} with every part's number. Then reply DONE."""

MILAO = """Now you are told what the teacher says in each part of that film:
{lines}

Hold what you wrote against it, part by part. Do not mend what you wrote; you saw what you saw.
- "sahi": the pictures told what the line says; or the line says nothing that can be seen (a greeting, a question, a word on what comes next).
- "adhoora": the main thing that the line says is not to be seen.
- "ulta": the pictures told you something else than the line says, or a word stood over another thing than the line means; or something happened on them that the line does not speak of, and it made you ask.

Write {work}/mook-milaan.json with only the parts that are not "sahi": {{"7": {{"haal": "ulta", "kab": <the second>, "kyun": "<one sentence: what you took it for, and what in the picture made you>"}}}}; {{}} when all are. Then reply DONE."""


def dekho(sheets: list, kitne: int, work: Path) -> str:
    return DEKHO.format(patre="\n".join(f"- {p}" for p in sheets), kitne=kitne, work=work)


def milao(lines: list, work: Path) -> str:
    return MILAO.format(lines="\n".join(f"{n}. {x}" for n, x in enumerate(lines, 1)), work=work)


def parkho(dekha, milaan, kitne: int) -> dict:
    """What he wrote, as the report keeps it: {"schema", "dekha": {n: {...}}, "lines": [{"n", "haal", "kab", "kyun", "dekha", "sawaal"}] of the lines whose picture did not tell them, "sawaal": [{"n", "kya"}] what he asked before he knew the lines, "bina": [the lines of which he wrote
    nothing]}. What is in no form that was asked for is left out."""
    mine = {int(k): v for k, v in (dekha or {}).items() if str(k).isdigit() and 0 < int(k) <= kitne and isinstance(v, dict)} if isinstance(dekha, dict) else {}
    poochha = [{"n": n, "kya": str(q)[:300]} for n, v in sorted(mine.items()) for q in (v.get("sawaal") if isinstance(v.get("sawaal"), list) else []) if str(q).strip()]
    lines = []
    for k, v in sorted(((int(k), v) for k, v in milaan.items() if str(k).isdigit() and isinstance(v, dict)), key=lambda x: x[0]) if isinstance(milaan, dict) else []:
        if v.get("haal") in HAAL[1:] and 0 < k <= kitne and str(v.get("kyun") or "").strip():
            kab = v.get("kab")
            lines.append({"n": k, "haal": v["haal"], "kab": kab if isinstance(kab, (int, float)) and not isinstance(kab, bool) else None, "kyun": str(v["kyun"])[:400], "dekha": str(mine.get(k, {}).get("dekha") or "")[:300]})
    return {"schema": SCHEMA, "dekha": {str(n): v for n, v in sorted(mine.items())}, "lines": lines, "sawaal": poochha, "bina": [n for n in range(1, kitne + 1) if n not in mine]}


def saar(got: dict) -> dict:
    """The few words of it for the run's summary."""
    return {"ulta": [r["n"] for r in got["lines"] if r["haal"] == "ulta"], "adhoora": [r["n"] for r in got["lines"] if r["haal"] == "adhoora"], "sawaal": len(got["sawaal"]), **({"bina": got["bina"]} if got["bina"] else {})}


def bahumat(looks: list, kitne: int) -> dict:
    """What several who do not know of each other say of one film (``parkho`` of each): a line is not understood when more than half of those who looked at it say that its picture told half of it, or something else. {"schema", "samjhe", "kul", "na_samjhe": [n], "har_ek":
    [how many each understood], "lines": [{"n", "kaun": how many did not, "kyun": [what each said]}]}."""
    nahi = [{int(r["n"]): str(r.get("kyun") or "") for r in g.get("lines") or []} for g in looks]
    dekhi = [set(range(1, kitne + 1)) - set(g.get("bina") or []) for g in looks]
    rows = [{"n": n, "kaun": sum(n in x for x in nahi), "kyun": [x[n] for x in nahi if n in x]} for n in range(1, kitne + 1) if any(n in x for x in nahi)]
    bad = [r["n"] for r in rows if 2 * r["kaun"] > sum(r["n"] in d for d in dekhi)]
    return {"schema": "bie.mook-teen/1", "samjhe": kitne - len(bad), "kul": kitne, "na_samjhe": bad, "har_ek": [kitne - len(x) for x in nahi], "lines": rows}


def padho(path: Path):
    """A file that he wrote, or None."""
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
