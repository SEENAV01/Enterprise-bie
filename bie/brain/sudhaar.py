"""Lines whose picture did not tell them, shown anew by BIE itself (1 January 2027).

Why. "Film ko mute karke bhi verify karna" (Navin, 30 December 2026). BIE has one who does just that (``mook``): he hears nothing, does not know the lines, and writes what he sees. On a film of a heading BIE had never met he understood 15 of 41 lines,
and of the other 26 he said in one sentence each what he took the picture for. That went into a report, and the film went out as it was. So now what he says goes back to BIE's maker: for these lines alone he writes anew what happens, in the
fixed form (``chhaya_film.KARO_VERBS``, ``tasveer_karo.KRIYA``), from the state at the beginning to the state at the end; code checks it and does exactly that, on the same pictures, with the same voice. Then the same eyes look again. A line that
they understand less than before is put back as it was.

What code does here: it chooses the lines, writes the one message that holds all the maker needs (he reads no code and no other file), checks what he wrote, puts it in, and holds the two looks against each other. No subject is known here."""
from __future__ import annotations

import json
import re

from . import chhaya_film, tasveer_karo

SCHEMA = "bie.sudhaar/1"
DARJA = {"sahi": 2, "adhoora": 1, "ulta": 0}
TARAF = re.compile(r"(?i)^(zyada|kam)( wali taraf)?$")
BINA = ("badlo", "ghoome", "ruke", "formula", "sawaal")      # words of the form that a painted picture has no use for, or that BIE says itself


def kaun(dekha: dict, film: dict) -> list:
    """The lines that are shown anew: those that he took for something else or saw half of, on a painted picture. A world that code plays from a model (a chain, a stage, a scale) is mended in its model and not here."""
    bure, out, n = {int(r["n"]): r for r in (dekha or {}).get("lines") or [] if r.get("haal") in ("ulta", "adhoora")}, [], 0
    for shot in film.get("shots") or []:
        kind = (shot.get("visual") or {}).get("type")
        mine = kind in ("photo", "cutaway") and not any(shot.get(k) for k in ("ghatna", "patri", "vastu", "whole"))
        for _ in shot.get("sentences") or []:
            n += 1
            if mine and n in bure:
                out.append(n)
    return out


def haalaten(maps: dict, pictures: dict) -> dict:
    """{a world: the drawn states of its picture}, from the pictures that there are: a grid's four frames, or what the maps and the shots name with the same stem."""
    have = {tasveer_karo.naam_haalat(x) for x in pictures}
    out = {}
    for world, w in (maps.get("worlds") or {}).items():
        name = tasveer_karo.naam_haalat((w or {}).get("picture"))
        m = tasveer_karo.STATE.match(name)
        stem = m.group(1) if m else name
        mine = sorted((x for x in have if (k := tasveer_karo.STATE.match(x)) and k.group(1) == stem), key=lambda x: int(tasveer_karo.STATE.match(x).group(2)))
        out[world] = mine if len(mine) > 1 else []
    return out


CHITTHI = """One film of BIE is ready, and one who hears nothing and has not read its lines has looked at it. Of {kitne} lines its picture did not tell him what the line says. Write for each of these lines anew what happens on the screen. Code does exactly what you write, on the same painted picture, under the same voice. The words of the voice stay as they are, and no new picture is drawn.

Look first at these pictures with the Read tool, all in one message. Lines cross them every 10 percent: a place is [percent from the left, percent from the top]. Open nothing else; all else that you need stands here.
{tasveerein}

What he must be able to tell from the picture alone, with the sound off:
1. How it is as the line begins, what happens, and how it is at its end. "The raw material becomes less" is five that stand there, and four of them go. "It is stopped" is one that comes, reaches the shut way and turns back. "It becomes weaker" is the drawn state before and the drawn state after.
2. Exactly the thing that is spoken of, and no other. "Stomata" are the pore with both its guard cells, not one cell; leaves that droop are the leaves, not the pot. When the map has no such place, give it in "jagah": its middle, and how far it reaches to the sides and up and down ("ghera"), read from the ruler.
3. Nothing that the line does not say. What he took for something else is written beside each line: do not do that again. What an earlier line left standing and this one does not speak of is not there.
4. What is written is English, whatever the voice speaks. A word stands on the thing that it names, and says what it is ("wilt = droop" on the leaf that hangs). A word that stands for nothing in the picture is not written. No more than two words on one line. A thing that no one knows by sight (a cell, an enzyme, a molecule's plain bead) has its name by it. What is lit says in a word or two why it is lit ("closed"). Two arrows from one place go clearly two ways.
5. Each thing happens on its own word ("shabd": a word of that very line). The cause is seen before what comes of it.
6. What is right in science: the thing that goes, its way, and what becomes of it. Nothing is made where the line says that none is made.
At most six things on a line, and rather two that are plain. A line that says nothing that can be seen (a greeting, a turn to the next thing) gets the one thing that it speaks of, lit. When a line cannot be shown with these words on this picture, leave it out and say why in "nahi".

The words of the form (each thing that happens is one of these, with "shabd"):
{kriya}
   Beside them: "rahe": 1, it stays for the next lines too (else it goes as the next line begins); with teer also "mota": 1, 2 or 3 (how much goes that way) and "kata": 1 (nothing goes that way); with likho also "kaata": the word of the line on which these words are struck out.

The pictures' own names ("at"), where each stands, and the states that are drawn:
{duniya}

Small things that BIE draws itself, and which may go, stand in numbers or react: {cheezein}.

The lines, shot by shot. "LIKHO" are those that you write. The others stay as they are; what was seen on them is told so that yours fit between them.
{lines}

Write {work}/sudhaar.json:
{{"schema": "{schema}", "jagah": {{"<world>": {{"<a name of your own>": {{"at": [x, y], "ghera": [to the sides, up and down]}}}}}}, "lines": {{"<line number>": [{{"<word of the form>": ..., "shabd": "<a word of the line>"}}, ...]}}, "nahi": {{"<line number>": "<why>"}}}}
Reply in one line."""

PHIR_SE = """Code has read {work}/sudhaar.json and cannot do these {kitne} as they stand:
{galti}
Mend them in the file (the same form, the same lines; the other lines stay as they are). Reply in one line."""


def _kriya() -> str:
    words = {**{k: v for k, v in chhaya_film.KARO_VERBS.items() if k not in BINA}, **tasveer_karo.KRIYA}
    return "\n".join(f"   - {k}: {v}" for k, v in words.items())


def _pal(rows) -> str:
    return "; ".join(f"on \"{p.get('shabd')}\": {p.get('dikhe')}" for p in rows or [] if p.get("dikhe"))


def chitthi(asked: list, dekha: dict, film: dict, chhaya: dict, maps: dict, states: dict, english: dict, pal: dict, tasveer, work, flips: dict | None = None) -> str:
    """The one message to the maker. ``tasveer(name)``: where a picture with its ruler lies, or ""; ``pal``: {line: what the form wants seen, word by word}; ``flips``: flips.json's lines, the drawn states that stand on each line now."""
    by, seen, want = {int(r["n"]): r for r in dekha.get("lines") or []}, dekha.get("dekha") or {}, {int(r.get("n") or 0): r for r in chhaya.get("lines") or []}
    lines, worlds, n = [], [], 0
    for shot in film.get("shots") or []:
        count = len(shot.get("sentences") or [])
        here, n = list(range(n + 1, n + count + 1)), n + count
        if not set(here) & set(asked):
            continue
        world = str(want.get(here[0], {}).get("duniya") or shot.get("place") or "")
        if world not in worlds:
            worlds.append(world)
        lines.append(f"\n## {world}")
        for i, (k, s) in enumerate(zip(here, shot["sentences"])):
            state = [tasveer_karo.naam_haalat(x) for x in (flips or {}).get(f"{shot.get('id')}|{i}") or []]
            state = list(dict.fromkeys([state[0], state[-1]])) if state else []
            text, saw = str(s.get("roman") or ""), str((seen.get(str(k)) or {}).get("dekha") or "")
            if k not in asked:
                lines.append(f"{k}. \"{text}\" · stays{'; the picture is ' + ' → '.join(state) if state else ''}; seen: {saw}")
                continue
            en = english.get(text) or ""
            lines.append(f"{k}. LIKHO \"{text}\"" + (f"\n   in English: {en}" if en else "") + f"\n   the form wants: {_pal(pal.get(str(k)) or pal.get(k)) or str(want.get(k, {}).get('dekhna') or '')}"
                         + (f"\n   the picture is now: {' → '.join(state)}" if state else "") + f"\n   seen: {saw}\n   why that does not tell it: {by[k]['kyun']}")
    at = {chhaya_film.norm(k): v for k, v in (maps.get("worlds") or {}).items()}
    duniya, pics = [], []
    for world in worlds:
        w, drawn = at.get(chhaya_film.norm(world)) or {}, states.get(world) or next((v for k, v in states.items() if chhaya_film.norm(k) == chhaya_film.norm(world)), [])
        names = {str(k): [round(float(c)) for c in chhaya_film.points_of(v)[0]] for k, v in (w.get("at") or {}).items() if chhaya_film.points_of(v)}
        names = {k: v for k, v in names.items() if not TARAF.match(k)}      # (two sides that every map is asked for, and that mean nothing on most)
        names.update({str(p.get("name") or p.get("id")): chhaya_film.karo_point(w, p.get("name") or p.get("id")) for p in w.get("parts") or []})
        duniya.append(f"- {world}: " + ", ".join(f"{k} {json.dumps([round(c) for c in v])}" for k, v in names.items() if v)
                      + (f"\n  drawn states, in order: {', '.join(drawn)} (it stands at {tasveer_karo.naam_haalat(w.get('picture'))} unless a line changes it)" if drawn else ""))
        for name in drawn or [tasveer_karo.naam_haalat(w.get("picture"))]:
            if path := tasveer(name):
                pics.append(f"- {path}  ({world}{': state ' + name if drawn else ''})")
    small = [str(v.get("naam")) for v in chhaya.get("vastu_kosh") or [] if tasveer_karo.kya(v.get("naam"), {chhaya_film.norm(v.get("naam")): v})[0]]
    return CHITTHI.format(kitne=len(asked), tasveerein="\n".join(pics), kriya=_kriya(), duniya="\n".join(duniya), cheezein=", ".join(dict.fromkeys(small)) or "none", lines="\n".join(lines).strip(), work=work, schema=SCHEMA)


def galti(form, asked: list, maps: dict, chhaya: dict, lines: list, states: dict) -> list:
    """What code cannot do in what he wrote; a line that he left out with a reason is no fault."""
    if not isinstance(form, dict) or not isinstance(form.get("lines"), dict):
        return ["the file holds no \"lines\""]
    left = {int(k) for k in form.get("nahi") or {} if str(k).isdigit()} if isinstance(form.get("nahi"), dict) else set()
    out = [f"line {k}: it is not one of the lines asked for" for k in form["lines"] if not str(k).isdigit() or int(k) not in asked]
    out += chhaya_film.karo_problems({"jagah": form.get("jagah"), "lines": form["lines"]}, chhaya_film.clean_part_ids(maps), chhaya, lines, sirf=set(asked) - left, haalatein=states)
    for k, entries in form["lines"].items():
        out += [f"line {k}: {v} has no use here" for e in entries if isinstance(e, dict) for v in BINA if v in e] if isinstance(entries, list) else []
    return out


def likho(form: dict, bure: list, asked: list, karo: dict) -> tuple:
    """(karo.json with his lines in it, the lines that are in it). A line that code still cannot do (``bure``: what ``galti`` says) is left as the film has it."""
    bad = {int(m.group(1)) for x in bure for m in [re.match(r"line (\d+)", str(x))] if m}
    mine = {str(k): v for k, v in (form.get("lines") or {}).items() if str(k).isdigit() and int(k) in asked and int(k) not in bad and v}
    places = {}
    for src in (karo.get("jagah") or {}, form.get("jagah") or {}):
        for w, names in src.items():
            places.setdefault(w, {}).update(names if isinstance(names, dict) else {})
    return {**karo, "schema": chhaya_film.KARO, "duniya": karo.get("duniya") or {}, "lines": {**(karo.get("lines") or {}), **mine}, **({"jagah": places} if places else {})}, sorted(int(k) for k in mine)


def darja(dekha: dict, n: int) -> str:
    return next((r["haal"] for r in (dekha or {}).get("lines") or [] if int(r["n"]) == n), "sahi")


def tulna(pehle: dict, baad: dict, badli: list, kul: int) -> dict:
    """The two looks held against each other: {"pehle", "baad": how many lines each way, "behtar", "waisi", "wapas": of the lines that were shown anew those understood better, as well, and worse; "aur": other lines that are understood worse than before}."""
    gino = lambda d: {h: sum(darja(d, n) == h for n in range(1, kul + 1)) for h in DARJA}
    upar = lambda n: DARJA[darja(baad, n)] - DARJA[darja(pehle, n)]
    return {"pehle": gino(pehle), "baad": gino(baad), "behtar": [n for n in badli if upar(n) > 0], "waisi": [n for n in badli if upar(n) == 0], "wapas": [n for n in badli if upar(n) < 0],
            "aur": [n for n in range(1, kul + 1) if n not in badli and upar(n) < 0]}


def wapas(karo: dict, pehle: dict, lines: list) -> dict:
    """karo.json with these lines as they were before."""
    was = pehle.get("lines") or {}
    return {**karo, "lines": {**{k: v for k, v in (karo.get("lines") or {}).items() if int(k) not in lines}, **{str(n): was[str(n)] for n in lines if str(n) in was}}}


def na_samjhi(dekha: dict, teen: dict | None = None) -> list:
    """The lines of a film that were not understood at its last look: by most of the three who counted it (``teen``: its mook-teen.json), or where there were no three, by the one (``dekha``). A film that goes on from it has them written anew by the code of today, also
    those that the maker had shown anew: he too was not understood (11.10.4 b, lines 3 and 39, twice; 2 January 2027)."""
    if isinstance((teen or {}).get("na_samjhe"), list):
        return sorted({int(n) for n in teen["na_samjhe"]})
    return sorted({int(r["n"]) for r in (dekha or {}).get("lines") or [] if r.get("haal") in ("ulta", "adhoora")})


def purani_lines(karo: dict, chhaya: dict, badli_bol: list) -> dict:
    """Of the form of the run that this film goes on from, the lines on painted pictures that stay: those whose words are still the same (``badli_bol``: the lines that were worded anew, and those that are to be written anew: ``na_samjhi``)."""
    coded = {chhaya_film.norm(k) for k in karo.get("duniya") or {}}
    mine = {int(r.get("n") or 0) for r in chhaya.get("lines") or [] if chhaya_film.norm(r.get("duniya")) not in coded and not str(r.get("duniya") or "").startswith(chhaya_film.APNI)} - {int(n) for n in badli_bol}
    lines = {k: v for k, v in (karo.get("lines") or {}).items() if str(k).isdigit() and int(k) in mine}
    said = json.dumps(lines, ensure_ascii=False)                          # a place that only a line written anew had named goes with it: the maker's "paani ki jagah" moved the water that code had put at "Paani ki jagah" (11.10.4 b, line 4)
    return {"lines": lines, "jagah": {w: {n: v for n, v in at.items() if json.dumps(str(n), ensure_ascii=False) in said} for w, at in (karo.get("jagah") or {}).items() if isinstance(at, dict)}}
