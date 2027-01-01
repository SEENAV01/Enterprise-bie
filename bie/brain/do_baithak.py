"""A heading's script in two sittings (1 January 2027; NIYAM S-26, register in SEEKH_LOG).

Why. The writer of production needs about 15 to 25 million tokens and 37 to 41 minutes for one heading (jobs ph4, ph5, n3, n4), for a script of some 28 thousand tokens: it looks for its heading in the chapter's file 40 to 50 times, reads BIE's code to learn
the form, and mends after the self-check in up to 40 small edits, and each of these 120 to 160 turns reads everything again. The earlier few-turns way ("lean", 20 December) cost a fifth of it on 2.1 and lost a step in teaching (7.5 and 7.0 against 8.1 and
8.2, read blind), and on 2.3 it was not cheap. Navin's condition (25 December): the quality of the new writer, and a cost cut as dramatic as on 2.1.

What is other here. The writer thinks as deeply as before (same model, same effort, the same memory and skill), but it looks for nothing and mends nothing alone:

1. ``pehli``: one message holds all it needs: the rules of the form, his words, what was learnt, the passed example, the heading's lines with their bases, the heading before it as it is spoken, and what the next one will ask. It thinks the heading through and writes it once.
2. Code checks it (``studio_script.problems``). Two readers read it cold, in one call of another AI: a learner with a weak base, and a teacher of the exam. They name the places where the one is lost and the other winces: what the reviewers of Chapters 2, 11
   and 12 kept finding and code could not.
3. ``doosri``: the same writer, in the same sitting, gets both lists at once and writes only the points that it mends. What it leaves it says why: a reader's wish never stands over a rule that Navin has decided.

No subject is known here."""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import chapter_file, studio_script

SCHEMA = "bie.do-baithak/1"
KITNE = 14                                         # findings of the readers at the most: more are mended into patchwork
PHIR = 2                                           # so often what code still finds goes back
SKILL = Path(__file__).resolve().parents[2] / ".claude" / "skills" / "bie-script-writer"

PEHLI = """{rules}

You are working in one sitting, and everything you need stands in this message. Open no other file, search nothing, run nothing: each turn of yours reads all of this again, and that is what a script has cost until now. Spend that on thinking.

{skill}

HIS WORDS (Navin, who owns BIE)

{baatein}

OLD LINES BESIDE THE PASSED ONES, AND WHAT EACH PAIR TEACHES

{jode}

WHAT EARLIER WRITERS LEARNT (newest last)

{yaadein}

{namuna}A WHOLE HEADING THAT HE PASSED, AS IT IS SPOKEN ({bench_naam}): hear the way from it, never take its words or pictures

{bench}

WHAT OUTSIDE READERS KEEP FINDING IN HEADINGS LIKE THIS ONE

{brief}

THE CHAPTER'S HEADINGS IN THE BOOK'S ORDER

{suchi}

WHAT THE HEADINGS BEFORE THIS ONE HAVE TAUGHT

{pehle}

THIS HEADING IN THE CHAPTER FILE (the book's lines, their ids, terms, why steps, what must come first)

{card}

{register}IDEAS FROM THE TEACHING PLAN (use what serves)

{ideas}

{exercise}
NOW: heading {number} {title}
Its items (each in exactly one point's teaches):
{items}
Terms the chapter opens here: {terms}
The next heading: {next_title}

Think it through before the first line is written, in this order:
1. Where is this learner when the heading begins, and at which lines will he be lost, or take the line for something else? Those lines are the heading; the others are short.
2. One running picture that carries the whole heading, tried against every line: where does it fail, and is that said? Its own numbers must come out right.
3. The order of the questions: before each thing that could be guessed, the learner guesses first; the answer comes only when he can follow it.
4. Every number with its unit and its sign, every sum worked out once by yourself; every claim true at that very instant and in that very case, not only mostly.
5. Each line of the book taught, each label of a figure met once, each term named on the idea just told; the exam's traps at their place.
6. What a teacher who knows more than the book would add here, and what he would leave out.

Then write the heading whole, once, as one JSON object of this form, into {work}/part.json (one Write), and reply DONE:
{form}"""

REGISTER = """WHAT BIE'S READING OF THE WHOLE BOOK FOUND IN THIS HEADING
Teach an error right and keep the book's own word for the exam; meet a trap head on; keep a qualifier; give a dated figure today's value with its year; never tell the learner that the book is wrong.

{rows}

"""

DOOSRI = """Your heading was read by BIE's code and, cold, by two readers who know nothing of how it was made: a learner with a weak base, and a teacher of the exam.

{code}{padhne}

Mend it now, in one go. First see what the findings have in common: one missing step early on is often the cause of three of them. A finding is a symptom; you decide the cure, and it is most often a better line in place of a weak one, not one line more.
Leave a finding where the reader is wrong, or where it asks against a rule that Navin has decided (the answer opens with its question's words; the recap of three or four sentences; the opening question again at the end and its answer; the figure is BIE's own; no caution lines), and say so.
Read nothing again and open no file. Write {work}/badlav.json with one Write and reply DONE:
{{"points": [every point that you change, whole, with its id as it is], "naye": [{{"ke_baad": "<the id of the point before it>", "point": {{...}}}}], "hatao": ["<the id of a point that goes>"], "facts": [facts that are new or changed, with their ids],
 "jawab": [{{"n": <the finding's number>, "kiya": "badla" or "chhoda", "kyun": "<a few words>"}}], "seekh": ["<up to three short lines for the next writer: what this heading taught you that is not in your memory yet>"]}}
Everything that you do not name stays word for word."""

AUR = """BIE's code still finds this in your heading:
{problems}

Mend only that, in the same form: {work}/badlav.json with one Write, then reply DONE. Where a finding would harm the lesson, leave it and say why in "jawab"."""

PADHNE = """Two people read the script below, which a teacher will speak over a film, line by line. You are both of them, one after the other. Neither knows how it was made.

THE LEARNER: {learner}. His base is weak: he forgets what last year taught, takes a word in the sense he knows from home, and stops when one step is missing. He has this page of the book open and did not understand it.
THE TEACHER: twenty years of teaching this subject for {exam}. He knows more than the book, hears every false or half-true claim, and knows the questions in which this learner will lose marks.

Read it once as each. Then name the places that matter most, at the most {kitne}, the worst first: fewer when there are fewer. Name a place only if you can say what happens there to the learner. Kinds:
- "science": false, or true only in a case that is not said (an instant taken for a stretch, a sign, a unit, a count, a cause the wrong way round, a picture whose own physics is wrong)
- "kadam": a step is missing, and the learner cannot get from the line before to this one
- "shabd": a word is used before it was opened, or in two senses
- "misaal": the everyday picture misleads, breaks off, or a second one comes where the first would have done
- "sawaal": something he could have guessed is told before he was asked, or a question holds its answer
- "kitab": something of the book's page, or a label of its figure, is not taught; or the exam's word for it is never said
- "bhram": a true line from which he will take a wrong idea
- "ubaau": here he stops listening (a list, a repetition, three definitions in a row), and what would hold him

It is spoken in Hinglish (the words of the science in English, the rest in Hindi): do not ask for other words, other grammar, fewer questions or a caution. That each heading begins with a short recap and ends with its opening question answered, and that an answer repeats the words of its question, is the school's way: leave it.
"kahan": the line's number as it stands below. "kya_hota_hai": what goes wrong there for him, in one sentence. "chahiye": what would have to be there instead, in one sentence, the thing and not the wording.
"mazboot": the three things that must not be lost, each with its line.

THE BOOK'S PAGE
{kitab}

WHAT EARLIER HEADINGS OPENED: {khula}

THE SCRIPT OF {number} {title}
{lines}"""
KINDS = ("science", "kadam", "shabd", "misaal", "sawaal", "kitab", "bhram", "ubaau")
FORM = {"type": "object", "additionalProperties": False, "required": ["jagahen", "mazboot"], "properties": {
    "jagahen": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["kahan", "kaun", "kism", "kya_hota_hai", "chahiye"], "properties": {
        "kahan": {"type": "string"}, "kaun": {"type": "string", "enum": ["learner", "teacher"]}, "kism": {"type": "string", "enum": list(KINDS)}, "kya_hota_hai": {"type": "string"}, "chahiye": {"type": "string"}}}},
    "mazboot": {"type": "array", "items": {"type": "string"}}}}


# ---- what the writer is given ---------------------------------------------------------------------------------------------------
def card(chapter: dict, heading: dict) -> str:
    """This heading's own block of the chapter file."""
    title = "Summary" if heading["number"] == studio_script.RECAP else (" ".join(x for x in (heading["number"], heading["title"]) if x) or "Opening")
    for block in re.split(r"(?m)^(?=## )", chapter_file.markdown(chapter)):
        if block.startswith("## ") and block.splitlines()[0][3:].strip() == title:
            return block.strip()
    return "\n".join(f"- {i}: {(chapter.get('items') or {}).get(i, {}).get('content', '')}" for i in heading["items"])


def bola(part: dict) -> str:
    """A heading as it is spoken: each line with its number (the point, the line in it)."""
    rows = []
    for p in part.get("points") or []:
        rows += [f"{p.get('id')}.{n} {' '.join(str(s).split())}" for n, s in enumerate(p.get("says") or [], 1)]
    return "\n".join(rows)


def pehle_ka(parts: list, heads: list, number: str) -> str:
    """What was taught before this heading: the last one whole, as it is spoken (this one's recap stands on it); of the others their question and the terms they opened."""
    order = [h["number"] for h in heads]
    before = [p for p in parts if p.get("section") in order[:order.index(number)]]
    if not before:
        return "(nothing yet: this is the chapter's first heading)"
    out = []
    for p in before[:-1]:
        terms = [t.get("term") for q in p.get("points") or [] for t in q.get("terms") or [] if t.get("term")]
        out.append(f"{p.get('section') or 'Opening'}: {p.get('goal') or ''}" + (f"\n  opened: {', '.join(dict.fromkeys(terms))}" if terms else "") + (f"\n  its picture: {p['misaal']}" if p.get("misaal") else ""))
    last = before[-1]
    return "\n".join([*out, "", f"THE HEADING JUST BEFORE, {last.get('section') or 'Opening'}, AS IT IS SPOKEN", bola(last), f"(left open: {last['bridge']})" if last.get("bridge") else ""]).strip()


def khula(parts: list, heads: list, number: str) -> str:
    order = [h["number"] for h in heads]
    terms = [t.get("term") for p in parts if p.get("section") in order[:order.index(number)] for q in p.get("points") or [] for t in q.get("terms") or []]
    return ", ".join(dict.fromkeys(t for t in terms if t)) or "(none)"


def register_ka(registers: dict, heading: dict) -> str:
    """What BIE's reading of the book found in this very heading (``kitab_jaanch.register``): its errors, traps, qualifiers, misprints."""
    rows = [x for part in (registers or {}).get("sections") or [] if heading["number"] in (part.get("numbers") or []) for x in part.get("items") or []]
    rows += ((registers or {}).get("by_code") or {}).get("headings", {}).get(heading["number"]) or []
    return "\n".join(f"- {x.get('label') or x.get('kind') or ''}: {str(x.get('text') or '').strip()}" for x in rows if isinstance(x, dict) and x.get("text"))


def skill_ka(text: str) -> str:
    """The skill's own teaching of how a heading is written, without its words on files, memory and the self-check, which BIE does here."""
    a, b = text.find("## The one rule under all the others"), text.find("## Self-check before handing")
    return text[a if a >= 0 else 0:b if b > 0 else None].strip()


def pehli(chapter: dict, heading: dict, parts: list, *, course: dict, work, naksha: dict | None = None, language: str = "Hinglish", skill: Path = SKILL, register: str = "") -> str:
    """The first sitting's message. ``parts``: the script so far; the heading itself is written from nothing."""
    heads = studio_script.headings(chapter)
    n = [h["number"] for h in heads].index(heading["number"])
    nxt = heads[n + 1] if n + 1 < len(heads) else None
    others = [p for p in parts if p.get("section") != heading["number"]]
    whole = studio_script.messages(chapter, heading, [p for p in others if p.get("section") in [h["number"] for h in heads[:n]]], course=course, naksha=naksha, language=language, next_title=" ".join(x for x in (nxt["number"], nxt["title"]) if x) if nxt else "")
    user = whole[1]["content"]
    cut = lambda a, b="": user[user.index(a) + len(a):user.index(b) if b else None].strip()
    read = lambda name: (skill / "references" / name).read_text(encoding="utf-8").strip()
    bench_name = next((b for b in ("benchmark-11.6.2.json", "benchmark-11.7.2.json") if heading["number"] not in b or "11.6" not in str(heading["number"]) and "11.7" not in str(heading["number"])), "benchmark-11.6.2.json")
    if heading["number"] == "11.6.2":                                            # never the example while its own heading is written
        bench_name = "benchmark-11.7.2.json"
    bench = json.loads(read(bench_name))
    bench = bench if bench.get("points") else next(iter(bench.get("parts") or []), {})
    return PEHLI.format(
        rules=whole[0]["content"], skill=skill_ka((skill / "SKILL.md").read_text(encoding="utf-8")), baatein=read("navin-ki-baatein.md"), jode=read("jode.md"), yaadein=read("yaadein.md"),
        namuna=studio_script.namuna(chapter, heading), bench_naam=bench_name[10:-5], bench=bola(bench) or json.dumps(bench, ensure_ascii=False)[:20000], brief=studio_script.teacher_brief(heading, chapter),
        suchi="\n".join(f"- {h['number'] or 'Opening'} {h['title']}" + (" (this one)" if h is heading or h["number"] == heading["number"] else "") for h in heads),
        pehle=pehle_ka(others, heads, heading["number"]), card=card(chapter, heading), register=REGISTER.format(rows=register) if register else "", ideas=studio_script.plan_ideas(naksha, heading["number"]),
        exercise="THE CHAPTER'S EXERCISES" + cut("THE CHAPTER'S EXERCISES", "NOW WRITE THE SCRIPT OF THIS HEADING").join(("", "\n\n")) if "THE CHAPTER'S EXERCISES" in user else "",
        number=heading["number"] or "(the opening)", title=heading["title"], items=cut("Its items (each in exactly one point's teaches):\n", "Terms the chapter opens here:"),
        terms=cut("Terms the chapter opens here:", "The next heading:"), next_title=cut("The next heading:"), work=work, form=json.dumps(studio_script.SCHEMA, ensure_ascii=False))


# ---- the two readers ------------------------------------------------------------------------------------------------------------
def padhne(part: dict, chapter: dict, heading: dict, parts: list, course: dict) -> str:
    items = chapter.get("items") or {}
    kitab = "\n".join(f"- {' '.join(str(items.get(i, {}).get('content') or '').split())}" for i in heading["items"])
    return PADHNE.format(learner=course.get("learners") or "a student of this class", exam=course.get("exam") or "the school's examination", kitne=KITNE, kitab=kitab, khula=khula(parts, studio_script.headings(chapter), heading["number"]),
                         number=heading["number"], title=heading["title"], lines=bola(part))


def parkho(got, part: dict) -> tuple:
    """([the findings that name a line of this script], [its three strengths]) of the readers' answer."""
    have, out = {f"{p.get('id')}.{n}" for p in part.get("points") or [] for n in range(1, len(p.get("says") or []) + 1)}, []
    for q in (got or {}).get("jagahen") or [] if isinstance(got, dict) else []:
        at = re.search(r"[\w.]*-k\d+(?:\.\d+)?", str(q.get("kahan") or ""))
        name = at.group(0) if at else ""
        name = name if name in have else f"{name}.1" if f"{name}.1" in have else ""
        if name and q.get("kism") in KINDS and str(q.get("kya_hota_hai") or "").strip():
            out.append(dict(q, kahan=name))
    return out[:KITNE], [str(x) for x in (got or {}).get("mazboot") or []][:3] if isinstance(got, dict) else []


def doosri(problems: list, found: list, strong: list, work) -> str:
    code = "WHAT CODE FOUND (the form, the book's lines, the way of speaking)\n" + "\n".join(f"- {p}" for p in problems[:40]) + "\n\n" if problems else ""
    people = "WHAT THE READERS FOUND\n" + "\n".join(f"{n}. {q['kahan']} ({q['kaun']}, {q['kism']}): {q['kya_hota_hai']} What is wanted: {q['chahiye']}" for n, q in enumerate(found, 1)) if found else "The readers found nothing that holds anyone up."
    if strong:
        people += "\n\nWhat they would not lose: " + "; ".join(strong)
    return DOOSRI.format(code=code, padhne=people, work=work)


def milao(part: dict, badlav: dict) -> tuple:
    """(the heading with the changed points in their places, what could not be placed). Everything not named stays as it was."""
    out, bad = json.loads(json.dumps(part)), []
    points = out.get("points") or []
    at = {p.get("id"): k for k, p in enumerate(points)}
    for p in badlav.get("points") or []:
        if not isinstance(p, dict) or p.get("id") not in at:
            bad.append(f"points: {p.get('id') if isinstance(p, dict) else p!r} is no point of this heading (a new one goes into naye)")
        elif not p.get("says"):
            bad.append(f"{p['id']}: it has no lines")
        else:
            points[at[p["id"]]] = {**points[at[p["id"]]], **p}
    for q in badlav.get("naye") or []:
        p, after = (q or {}).get("point"), (q or {}).get("ke_baad")
        k = next((i for i, x in enumerate(points) if x.get("id") == after), None)
        if not isinstance(p, dict) or not p.get("says") or k is None or any(x.get("id") == p.get("id") for x in points):
            bad.append(f"naye: {(p or {}).get('id')!r} after {after!r} could not be placed")
        else:
            points.insert(k + 1, p)
    gone = {str(x) for x in badlav.get("hatao") or []}
    out["points"] = [p for p in points if p.get("id") not in gone]
    facts = {f.get("id"): f for f in badlav.get("facts") or [] if isinstance(f, dict) and f.get("id")}
    out["facts"] = [facts.pop(f.get("id"), f) for f in out.get("facts") or []] + list(facts.values())
    used = {u for p in out["points"] for u in p.get("uses") or []}
    out["facts"] = [f for f in out["facts"] if f.get("id") in used or f.get("id") not in {u for p in part.get("points") or [] if p.get("id") in gone for u in p.get("uses") or []}]
    return out, bad


# ---- the whole of it ------------------------------------------------------------------------------------------------------------
def likho(ask, client, chapter: dict, heading: dict, parts: list, *, course: dict, work, naksha: dict | None = None, language: str = "Hinglish", model: str = "", reader=None, register: str = "") -> tuple:
    """(the heading's part, a record of how it came). ``ask(words, sitting)`` -> (sitting, its use): one turn of the writer, who writes into ``work``; ``client``: the other AI that reads (None: only code reads)."""
    from .studio import parse
    work = Path(work)
    heads = studio_script.headings(chapter)
    order = [h["number"] for h in heads]
    n = order.index(heading["number"])
    earlier, later = [p for p in parts if p.get("section") in order[:n]], studio_script.later_terms(heads, n)
    check = lambda part: studio_script.problems(part, heading, chapter, earlier, later)
    record: dict = {"schema": SCHEMA, "heading": heading["number"], "baithak": []}

    def padho(name: str):
        path = work / name
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return {"_galti": f"{name}: {str(exc)[:160]}"}
        finally:
            path.unlink(missing_ok=True)
    for name in ("part.json", "badlav.json"):
        (work / name).unlink(missing_ok=True)
    sitting, used = ask(pehli(chapter, heading, parts, course=course, work=work, naksha=naksha, language=language, register=register), "")
    part = padho("part.json")
    if part.get("_galti"):                               # not written, or no JSON: once more in the same sitting
        sitting, more = ask(f"{part['_galti']}. Write {work}/part.json whole, one JSON object of the form given, and reply DONE.", sitting)
        part, used = padho("part.json"), {k: (used or {}).get(k, 0) + (more or {}).get(k, 0) for k in {*(used or {}), *(more or {})}}
        if part.get("_galti"):
            raise SystemExit("the writer wrote no part: " + part["_galti"])
    part = studio_script.repair(dict(part, section=heading["number"]), heading, earlier)
    problems = check(part)
    record["baithak"].append({"n": 1, "use": used, "code": problems, "lines": sum(len(p.get("says") or []) for p in part.get("points") or [])})
    record["pehla"] = json.loads(json.dumps(part))
    found, strong = [], []
    if client is not None:
        try:
            said = (reader or (lambda words: client.chat(model=model, messages=[{"role": "user", "content": words}], schema=FORM).get("content", "")))(padhne(part, chapter, heading, parts, course))
            found, strong = parkho(parse(said) if isinstance(said, str) else said, part)
        except Exception as exc:                         # the other AI is away: code alone has read it
            record["padhne_galti"] = f"{type(exc).__name__}: {str(exc)[:200]}"
    record.update(padhne=found, mazboot=strong)
    task = doosri(problems, found, strong, work) if problems or found else ""
    for turn in range(1 + PHIR):
        if not task:
            break
        sitting, used = ask(task, sitting)
        got = padho("badlav.json")
        if got.get("_galti"):
            new, bad = part, [got["_galti"]]
        else:
            new, bad = milao(part, got)
            new = studio_script.repair(new, heading, earlier)
        after = check(new)
        record["baithak"].append({"n": turn + 2, "use": used, "code": after, "galti": bad, "jawab": got.get("jawab") or [], "badle": [p.get("id") for p in got.get("points") or [] if isinstance(p, dict)], "naye": len(got.get("naye") or [])})
        record["seekh"] = [*record.get("seekh", []), *[str(x)[:400] for x in got.get("seekh") or []]][:6]
        if turn and len(after) > len(problems):          # a mending that made more than it mended is not taken
            break
        part, problems = new, after
        left = [*bad, *after]
        task = AUR.format(problems="\n".join(f"- {x}" for x in left[:40]), work=work) if left else ""
    record["code"] = problems
    return part, record
