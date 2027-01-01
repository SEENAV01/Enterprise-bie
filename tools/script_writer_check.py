"""BIE's checks on one heading of a chapter script, for the script writer's self-check (Navin, 26 November 2026: script
writing moved from Codex to Claude; `.claude/skills/bie-script-writer`). Prints BIE's own problems
(`studio_script.problems`, with the earlier headings of the same script as what was taught before), the voice measures
the gold standard is measured by, with ``--before`` how much the heading grew since an earlier version (fix rounds that
add sentences are patching), and the number, ledger, name, dated-fact and fact registers' findings (``bie.brain.ank``,
``bie.brain.hisaab``, ``bie.brain.naam``, ``bie.brain.taaza``, ``bie.brain.tathya``) in what the heading says and shows
and in the book's own text for it, with what BIE's code found in the chapter's own text (``kitab_jaanch.by_code``),
and the words the book prints in bold in the heading (its key terms) with where the script says each.

    python3 tools/script_writer_check.py --script script.json --chapter chapter_map.json --heading 11.6.3 \
        [--part new/11.6.3.json] [--before old_script.json] [--json out.json]

``--part``: the heading written into a file of its own (one part, BIE's script format), checked as if it stood in its
place in the script (the per-heading way of a script job, ``tools/vm_claude.py`` LAYOUT).

The problems are advice for the writer to weigh; BIE's script stage still runs its own checks on what is handed over.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import ank, barabar, gawah, hisaab, jeev, kadam, kitab_jaanch, kitne, naam, paimana, rasayan, sach, shabd, studio_script, taaza, tathya  # noqa: E402

GROWTH = 0.15                 # a heading that grew more than this since its last version was probably patched


def voice(part: dict) -> dict:
    """The gold standard's measures: sentences, words per sentence, questions, the share spoken to the learner and the
    share going on the way a teacher talks, and sentences per listed fact (of every kind)."""
    said = [s for p in part.get("points") or [] for s in studio_script.sentences(p)]
    if not said:
        return {"sentences": 0}
    words = [len(s.split()) for s in said]
    facts = [f for f in part.get("facts") or [] if isinstance(f, dict)]
    return {"sentences": len(said), "words_per_sentence": round(statistics.mean(words), 1),
            "questions": sum(s.rstrip().endswith("?") for s in said),
            "talk_share": round(sum(bool(studio_script.TALK.search(s)) for s in said) / len(said), 2),
            "flow_share": round(sum(bool(studio_script.FLOW.search(s)) for s in said) / len(said), 2),
            "sentences_per_fact": round(len(said) / len(facts), 1) if facts else None}


def numbers(text: str, book: bool = False) -> list:
    """The number engine's and the ledger engine's findings, in reading order. A book's text layer loses the subscripts
    formulas need and breaks displayed equations across lines, so for the book formulas are not checked, an equation
    counts only when it fills its line, and the written working (``bie.brain.kadam``) is done again only for the script."""
    found = ank.check(text, formulas=not book) + hisaab.check(text, whole_lines=book) + ([] if book else kadam.check(text))
    return [{"kind": f["kind"], "says": f["says"], "why": f["why"], **({"minor": True} if f.get("minor") else {})}
            for f in sorted(found, key=lambda f: f["start"])]


def check(script: dict, chapter: dict, number: str, before: dict | None = None) -> dict:
    heads = studio_script.headings(chapter)
    order = [h["number"] for h in heads]
    if number not in order:
        raise SystemExit(f"heading {number} is not in the chapter file ({', '.join(order)})")
    n = order.index(number)
    part = next((p for p in script.get("parts") or [] if p.get("section") == number), None)
    if part is None:
        raise SystemExit(f"heading {number} is not in the script")
    earlier = [p for p in script.get("parts") or [] if p.get("section") in order[:n]]
    later = studio_script.later_terms(heads, n)
    out = {"heading": number, "problems": studio_script.problems(part, heads[n], chapter, earlier, later),
           "voice": voice(part),
           "book_figure": [{"point": pid, "line": k, "why": why, "says": text}
                           for pid, k, why, text in studio_script.book_figure_lines(part)]}
    # what the reading of the whole book found wrong, loose or tricky in this heading's section (Raasta 2d, half A)
    # and what BIE's code finds in the chapter's own text (part 4: misprints, facts, references to cut items)
    code = kitab_jaanch.code_of(chapter)
    out["jaanch"] = kitab_jaanch.for_heading(kitab_jaanch.register(code, chapter), number, heads[n].get("title") or "")
    # numbers, units, constants and equations, by code (bie.brain.ank and bie.brain.hisaab; registers R2 and R3): in what
    # the heading says and shows, and in the book's own text for this heading
    said = "\n".join(line for p in part.get("points") or [] for line in (p.get("says") or []) + [p.get("screen") or ""])
    out["numbers"] = numbers(said)
    # how much of the written working was done again by code, and which lines have working that no rule could read
    out["working"] = {"read": len(kadam.workings(said)), "not_read": [line[:160] for line in kadam.unread(said)]}
    book = "\n".join(str((chapter.get("items") or {}).get(i, {}).get("content", "")) for i in heads[n].get("items") or [])
    out["book_numbers"] = numbers(book, book=True)
    # names and terms (bie.brain.naam; register R6): misprinted names, renamed places, confused terms, and a synonym
    # said where the chapter has its own word
    whole = "\n".join(str(v.get("content", "")) for v in (chapter.get("items") or {}).values())
    # and the scientific names (bie.brain.jeev; GBIF Backbone Taxonomy): an old name, a binomial in the wrong case
    # and the chemical names (bie.brain.rasayan; OPSIN): a name the parser cannot read, a formula beside a name
    out["names"] = [{k: f[k] for k in ("kind", "says", "why")} for f in naam.check(said, book=whole) + jeev.check(said)
                    + rasayan.check(said)]
    out["book_names"] = [{k: f[k] for k in ("kind", "says", "why")} for f in naam.check(book) + jeev.check(book)]
    # dated facts (bie.brain.taaza; register R4): a value the book gives as current that has changed since
    out["dated"] = [{k: f[k] for k in ("kind", "says", "why")} for f in taaza.check(said)]
    out["book_dated"] = [{k: f[k] for k in ("kind", "says", "why")} for f in taaza.check(book)]
    # facts, claims, qualifiers, history, sensitive words and misconceptions (bie.brain.tathya; registers R5, R7, R10,
    # R11, R12, R16, R18): a book error copied into what the heading says, and the book's own for this heading
    out["facts"] = [{k: f[k] for k in ("kind", "says", "why")} for f in tathya.check(said)]
    out["book_facts"] = [{k: f[k] for k in ("kind", "says", "why")} for f in tathya.check(book) + paimana.check(book)]
    # settled science (bie.brain.sach, 17 December 2026; mutation testing R2): a change put on the wrong side of the
    # membrane, a charge lost, a look-alike molecule, line by line in what the heading says
    lines = [line for p in part.get("points") or [] for line in (p.get("says") or []) + [p.get("screen") or ""]]
    # lines to look at again (20 December 2026, from the outside reviews of Chapters 11 and 12): not problems
    out["look_again"] = {kind: [{"point": pid, "line": n, "says": line[:140], "why": why} for pid, n, line, why in rows]
                         for kind, rows in studio_script.look_again(part.get("points") or []).items() if rows}
    # Hinglish in the words a student knows (bie.brain.shabd; rule S-21, Navin, 27 December 2026): a word with a second
    # meaning or too bookish, and a science word of the line's own English that its Hinglish does not say
    terms = [t.get("term") or "" for p in part.get("points") or [] for t in p.get("terms") or [] if isinstance(t, dict)]
    words = shabd.look(part.get("points") or [], terms)
    if words:
        out["look_again"]["shabd"] = [{"point": pid, "line": n, "says": line[:140], "why": why} for pid, n, line, why in words]
    # a scale whose "more" can be read two ways (bie.brain.paimana, 31 December 2026: "greater redox potential"): the wrong end is a fault, an unsaid way is looked at again
    whole = [(p.get("id"), n, str(line)) for p in part.get("points") or [] for n, line in enumerate(p.get("says") or [], 1)]
    scales = paimana.check("\n".join(line for *_, line in whole))
    ways = [f for f in scales if f["kind"] != "ulta"]
    if ways:
        out["look_again"]["paimana"] = [{"point": pid, "line": n, "says": f["says"][:140], "why": f["why"]} for f in ways for pid, n, line in [next((x for x in whole if f["says"] in x[2]), ("", 0, ""))]]
    beside = shabd.beside(part)
    if beside:
        out["look_again"]["shabd beside the lines"] = [{"point": where, "line": 0, "says": text[:140], "why": why}
                                                       for where, text, why in beside]
    # a number or a name that nothing beside the line vouches for (bie.brain.gawah, 31 December 2026)
    unsaid = gawah.look(part, chapter, earlier)
    if unsaid:
        out["look_again"]["gawah"] = [{"point": pid, "line": n, "says": line[:140], "why": why} for pid, n, line, why in unsaid]
    out["science"] = [{"says": line[:120], "why": why} for line in lines for why in sach.claims(line)
                      + sach.bare_charges(line) + [f"untrue as it is written: {q}" for q in barabar.jhooth(line)]] + [{"says": f["says"][:120], "why": f["why"]} for f in scales if f["kind"] == "ulta"]
    # a number this heading says, against what its own lines list, count on or subtract (bie.brain.kitne, 30 December 2026): "teen hisson" and two are listed
    spoken = [str(line) for p in part.get("points") or [] for line in p.get("says") or []]
    out["ginti"] = [{"says": spoken[i][:120], "why": why} for i, why in kitne.lines(spoken)]
    # the book's bold words (16 December 2026): each key term the book prints in bold in this heading's own text, said
    # here, said in an earlier heading, or not said yet (kitab_jaanch.bold_for_heading; the reader keeps them)
    facts = "\n".join(json.dumps(f, ensure_ascii=False) for f in part.get("facts") or [])
    told = "\n".join(line for p in earlier for pt in p.get("points") or [] for line in (pt.get("says") or []) + [pt.get("screen") or ""])
    out["bold"] = [{"term": term, "where": "here" if kitab_jaanch.taught(term, said + "\n" + facts)
                    else "before" if kitab_jaanch.taught(term, told) else "missing"}
                   for term in kitab_jaanch.bold_for_heading(chapter, number)]
    old = next((p for p in (before or {}).get("parts") or [] if p.get("section") == number), None)
    if old is not None:
        was, now = voice(old).get("sentences") or 0, out["voice"].get("sentences") or 0
        grew = (now - was) / was if was else 0.0
        out["growth"] = {"before": was, "now": now, "share": round(grew, 2), "patching": grew > GROWTH}
    return out


def with_part(script: dict, part: dict, chapter: dict) -> dict:
    """The script with ``part`` in the place of the heading it names (or added in the chapter's heading order)."""
    if not isinstance(part, dict) or not isinstance(part.get("section"), str):
        raise SystemExit("--part: one part of the script (a JSON object with its \"section\")")
    order = {h["number"]: n for n, h in enumerate(studio_script.headings(chapter))}
    parts = [p for p in script.get("parts") or [] if p.get("section") != part["section"]] + [part]
    return dict(script, parts=sorted(parts, key=lambda p: order.get(p.get("section"), len(order))))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--script", required=True)
    parser.add_argument("--chapter", required=True, help="the chapter map (chapter_map.json)")
    parser.add_argument("--heading", required=True)
    parser.add_argument("--part", default="", help="the heading in a file of its own, checked in its place in the script")
    parser.add_argument("--before", default="", help="an earlier version of the script, to see how much the heading grew")
    parser.add_argument("--json", default="", help="also write the result here")
    args = parser.parse_args(argv)
    read = lambda path: json.loads(Path(path).read_text(encoding="utf-8"))  # noqa: E731
    script, chapter = read(args.script), read(args.chapter)
    if args.part:
        part = read(args.part)
        if part.get("section") != args.heading:
            raise SystemExit(f"--part: the file holds heading {part.get('section')!r}, not {args.heading!r}")
        script = with_part(script, part, chapter)
    result = check(script, chapter, args.heading, read(args.before) if args.before else None)
    v = result["voice"]
    print(f"{result['heading']}: {v.get('sentences')} sentences, {v.get('words_per_sentence')} words each, "
          f"{v.get('questions')} questions, {v.get('talk_share')} spoken to the learner, {v.get('flow_share')} going on, "
          f"{v.get('sentences_per_fact')} sentences per fact (gold standard: about 15 words, a quarter "
          "spoken to the learner, about 2.4 sentences per fact)")
    if "growth" in result:
        g = result["growth"]
        print(f"grew {g['before']} -> {g['now']} sentences ({g['share']:+.0%})"
              + ("; that is patching: write the grown blocks again as one flow" if g["patching"] else ""))
    print(f"{len(result['problems'])} problems (advice to weigh; fix by rewording, not adding):")
    for line in result["problems"]:
        print(" -", line)
    if result["book_figure"]:
        print(f"{len(result['book_figure'])} lines send the learner to the book's figure (rule S-10: walk BIE's own figure "
              "as \"is figure\", name the parts, never the book's colours or printed labels):")
        for row in result["book_figure"]:
            print(f" - {row['point']} line {row['line']} ({', '.join(row['why'])}): {row['says']}")
    if result.get("jaanch"):
        print(f"{len(result['jaanch'])} items from the reading of the whole book for this heading's section (each kind "
              "as the skill says: an error taught right with the book's word kept for the exam, S-14; a trap met head on; "
              "a qualifier kept; never \"the book is wrong\"):")
        for it in result["jaanch"]:
            print(f" - [{it['kind']}] {it['label']}: {it['text']}")
    if result.get("numbers"):
        print(f"{len(result['numbers'])} number problems in what this heading says or shows (numbers, units, constants, "
              "equations; fix each, the engine counted them):")
        for f in result["numbers"]:
            print(f" - [{f['kind']}{', minor' if f.get('minor') else ''}] {f['why']}")
    if (result.get("working") or {}).get("not_read"):
        print(f"written working done again by code: {result['working']['read']}; not read by any rule ({len(result['working']['not_read'])} lines): check these by hand:")
        for line in result["working"]["not_read"]:
            print("  -", line)
    if result.get("book_numbers"):
        print(f"{len(result['book_numbers'])} number problems in the book's own text for this heading (say the right value, "
              "never copy the book's slip; a lost superscript is the text layer's, read the page):")
        for f in result["book_numbers"]:
            print(f" - [{f['kind']}{', minor' if f.get('minor') else ''}] {f['why']}")
    if result.get("names"):
        print(f"{len(result['names'])} name problems in what this heading says or shows (spellings, renamed places, "
              "confused terms, the book's own word first):")
        for f in result["names"]:
            print(f" - [{f['kind']}] {f['why']}")
    if result.get("book_names"):
        print(f"{len(result['book_names'])} name problems in the book's own text for this heading (never copy them):")
        for f in result["book_names"]:
            print(f" - [{f['kind']}] {f['why']}")
    for key, what in (("dated", "dated facts in what this heading says (say the current value too)"),
                      ("book_dated", "dated facts in the book's own text for this heading (keep the book's value for "
                                     "the exam, S-14, and say the current one)"),
                      ("facts", "facts, claims, qualifiers, history, sensitive words or misconceptions in what this "
                                "heading says (a book error copied: say the right science)"),
                      ("book_facts", "facts, claims, qualifiers, history, sensitive words or misconceptions in the book's "
                                     "own text for this heading (teach it right, keep the book's word for the exam, S-14; "
                                     "a hurtful word is replaced; never say the book is wrong)"),
                      ("science", "lines that go against settled science (wrong side of the membrane, a lost charge; "
                                  "bie.brain.sach)"),
                      ("ginti", "numbers that this heading's own lines do not hold (a list, a count or a difference that "
                                "comes to another number; bie.brain.kitne)")):
        if result.get(key):
            print(f"{len(result[key])} {what}:")
            for f in result[key]:
                print(f" - '{f['says']}': {f['why']}")
    if result.get("look_again"):
        print("lines to look at again (not problems; what the outside reviewers of Chapters 11 and 12 kept finding): change "
              "a line only where it is truly overstated or needless, in the same write as the problems' fixes:")
        for kind, rows in result["look_again"].items():
            for row in rows:
                print(f" - [{kind}] {row['point']} line {row['line']}: '{row['says']}': {row['why']}")
    if result.get("bold"):
        missing = [b["term"] for b in result["bold"] if b["where"] == "missing"]
        print(f"{len(result['bold'])} words the book prints in bold in this heading (its key terms); "
              f"{len(missing)} not said here or before" + (": " + "; ".join(missing) if missing else "")
              + " (teach each by its name; the learner meets it in the exam)")
    if args.json:
        Path(args.json).write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
