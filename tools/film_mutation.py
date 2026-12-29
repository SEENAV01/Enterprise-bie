"""Educational mutation testing of BIE's films (research direction R2; Navin, 17 December 2026).

Navin's decisions of 17 December 2026 (ROADMAP, "Agreed on 17 December 2026", points 9 and 15): controlled mistakes are
put into isolated copies of approved outputs, and BIE's own checks are measured on them: what they find, what they
miss and what they flag that is not wrong, by kind of mistake. The originals are never touched.

Every film Navin passed and that is locked in ``tests/fixtures/passed_outputs/code_form/`` is copied, one mistake at a
time, in nine kinds:

- ``direction``: a moving electron, proton or molecule runs its road backwards;
- ``sign``: a charge is lost on the screen (H⁺ shown as H, e⁻ as e, NADP⁺ as NADP);
- ``labels_swapped``: two names in one picture trade places;
- ``out_of_step``: the picture of one line plays under the next line's words;
- ``molecule``: the wrong molecule on the screen or in the words (O₂ for CO₂, NADH for NADPH, ADP for ATP);
- ``compartment``: the wrong side of the membrane in the words (lumen for stroma);
- ``quantity``: a number in the words or on the screen changed, or a crowd's count changed;
- ``prerequisite``: the line that first names a thing later lines use is dropped;
- ``pointer``: a name points at another thing in the picture;
- ``neutral``: a change that makes nothing wrong (a name moved by a hair, a move a little slower), to count false
  alarms.

A mistake in the spoken words is put into the script too (the question's teacher lines, and for a dropped line the
chhaya), as if the script had been written wrong: the film's words are checked word for word against the script (rule
B8), so a mistake in the film's words alone is always caught; that case is the separate kind ``words_drift``.

The checks run on each copy are the ones a film meets before Navin sees it: ``film_check`` (the film rules), the
chhaya's own exam (``sawaal_banao.judge``) and the text checks of the words and names on the screen (``hisaab``,
``rasayan``, ``ank``). A mistake is caught when a check reports something the original did not.

    python -B tools/film_mutation.py [--out report.json] [--per-kind N]
"""
from __future__ import annotations

import argparse
import copy
import gzip
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)

KINDS = ("direction", "sign", "labels_swapped", "out_of_step", "molecule", "compartment", "quantity", "prerequisite",
         "pointer", "words_drift", "neutral")
PASSED = ROOT / "tests" / "fixtures" / "passed_outputs" / "code_form"
SACH = True          # False measures the checks as they were before ``bie.brain.sach`` (the "before" column)

# the things whose road has a direction that the science fixes
MOVERS = re.compile(r"(?i)^(e-|e⁻|electron|h\+|h⁺|proton|h2o|h₂o|water|paani|nadp\+|nadp⁺|o2|o₂|co2|co₂|pq|pqh2)$")
SIGNS = (("H⁺", "H"), ("H+", "H"), ("e⁻", "e"), ("e-", "e"), ("NADP⁺", "NADP"), ("NADP+", "NADP"))
MOLECULES = (("NADPH", "NADH"), ("CO₂", "O₂"), ("O₂", "CO₂"), ("CO2", "O2"), ("O2", "CO2"), ("ATP", "ADP"),
             ("H₂O", "H₂O₂"))
PLACES = (("lumen", "stroma"), ("stroma", "lumen"), ("Lumen", "Stroma"), ("Stroma", "Lumen"))
NUMBER_WORDS = (("ek", "do"), ("do", "teen"), ("teen", "chaar"), ("chaar", "teen"), ("paanch", "chhe"),
                ("chhe", "saat"), ("aath", "saat"), ("das", "nau"))
VISUAL = ("moves", "pins", "reacts", "words", "sketch", "unsketch", "acts", "effects", "sounds", "grows", "fuses",
          "cycles", "arrows", "focus")


def load(path: Path) -> dict:
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return json.load(f)


def prepare(kept: dict) -> dict:
    """The film's context as ``vm_claude_film.code_form`` builds it: maps with clean part ids, the chhaya with the
    plan's fixes and close-ups, the question and the pictures."""
    from bie.brain import chhaya_film
    maps = chhaya_film.clean_part_ids(kept.get("maps") or {"worlds": {}})
    shadow = kept["chhaya"]
    if kept.get("fixes"):
        shadow, _ = chhaya_film.apply_fixes(shadow, kept["fixes"])
    shadow = chhaya_film.close_ups(shadow, maps)
    return {"maps": maps, "chhaya": shadow, "question": kept["question"], "pictures": kept.get("pictures")}


def _texts(sentence: dict) -> list[str]:
    """What a line puts on the screen and in the ear: its words, names, written words and moving things' names."""
    out = [str(sentence.get("roman") or "")]
    out += [str(p.get("label") or "") for p in sentence.get("pins") or []]
    out += [str(w.get("text") or "") for w in sentence.get("words") or []]
    out += [str(m.get("label") or "") for m in sentence.get("moves") or []]
    return [t for t in out if t.strip()]


def findings(film: dict, ctx: dict) -> set[str]:
    """Everything BIE's checks report on a film, as comparable strings."""
    import film_check
    from bie.brain import ank, hisaab, rasayan, sach, sawaal_banao
    found: set[str] = set()
    checked = film_check.check(film, ctx["question"], ctx["pictures"])
    for k, v in checked.items():
        if isinstance(v, list) and (SACH or k != "science"):
            found |= {f"film_check.{k}: {x}" for x in v}
    if SACH:                                          # the science checks that need the picture's areas
        found |= {f"sach.picture: {x}" for x in sach.picture(film, ctx["maps"])}
    try:
        exam = sawaal_banao.judge(film, ctx["maps"], ctx["chhaya"])
        found |= {f"exam: {x}" for x in exam["failed"]}
    except Exception as exc:                          # a broken film can break the exam: that is a finding too
        found.add(f"exam: error {type(exc).__name__}")
    for shot in film.get("shots") or []:
        for n, sentence in enumerate(shot.get("sentences") or []):
            for text in _texts(sentence):
                for name, fn in (("hisaab", hisaab.check), ("rasayan", rasayan.check), ("ank", ank.check)):
                    try:
                        got = fn(text)
                    except Exception:                 # a checker that cannot read a text says nothing about it
                        got = []
                    for g in got or []:
                        what = g.get("kind") or g.get("rule") or g.get("message") or g.get("why") or ""
                        found.add(f"{name}: {shot.get('id')}.{n}: {what}: {text[:60]}")
    return found


def _sub_once(text: str, old: str, new: str) -> str | None:
    """``text`` with the first ``old`` (as a whole token) replaced by ``new``, or None."""
    m = re.search(r"(?<![\w⁺⁻₂])" + re.escape(old) + r"(?![\w⁺⁻₂])", text)
    if not m:
        return None
    return text[:m.start()] + new + text[m.end():]


def _each_sentence(film: dict):
    for i, shot in enumerate(film.get("shots") or []):
        for j, sentence in enumerate(shot.get("sentences") or []):
            yield i, j, shot, sentence


def _script_words(ctx: dict, k: int, new: str) -> dict:
    """The context with the script's k-th teacher line (0-based) said as ``new``: a mistake made in the script."""
    out = dict(ctx)
    q = copy.deepcopy(ctx["question"])
    lines = q.get("teacher_lines") or []
    if 0 <= k < len(lines):
        lines[k]["roman"] = new
    out["question"] = q
    return out


def _script_without(ctx: dict, k: int) -> dict:
    """The context with the script's k-th line (0-based) never written: gone from the teacher lines and the chhaya,
    the later lines numbered on."""
    out = dict(ctx)
    q = copy.deepcopy(ctx["question"])
    if 0 <= k < len(q.get("teacher_lines") or []):
        del q["teacher_lines"][k]
    shadow = copy.deepcopy(ctx["chhaya"])
    rows = []
    for r in shadow.get("lines") or []:
        n = int(r["n"])
        if n == k + 1:
            continue
        if n > k + 1:
            r["n"] = n - 1
        rows.append(r)
    shadow["lines"] = rows
    out["question"], out["chhaya"] = q, shadow
    return out


def mutants(film: dict, ctx: dict | None = None):
    """(kind, where, mutated copy, context or None) for every mistake of every kind this film can carry; a context is
    given when the mistake is the script's too."""
    def fresh():
        return copy.deepcopy(film)
    line_no = {(i, j): n for n, (i, j, _, _) in enumerate(_each_sentence(film))}

    def at(f, i, j):
        return f["shots"][i]["sentences"][j]

    for i, j, shot, s in _each_sentence(film):
        where = f"{shot.get('id')}.{j}"
        # direction: a road with a direction run backwards
        for k, m in enumerate(s.get("moves") or []):
            pts = m.get("points") or []
            if MOVERS.match(str(m.get("what") or "")) and len(pts) >= 2 and pts[0] != pts[-1]:
                f = fresh()
                f_m = at(f, i, j)["moves"][k]
                f_m["points"] = list(reversed(pts))
                yield "direction", f"{where} move {k} ({m.get('what')})", f, None
        # sign and molecule: in the words on the screen, the names and the moving things
        for field, items in (("pins", "label"), ("words", "text"), ("moves", "what"), ("moves", "label")):
            for k, item in enumerate(s.get(field) or []):
                text = str(item.get(items) or "")
                for kind, table in (("sign", SIGNS), ("molecule", MOLECULES)):
                    for old, new in table:
                        got = _sub_once(text, old, new)
                        if got is not None:
                            f = fresh()
                            at(f, i, j)[field][k][items] = got
                            yield kind, f"{where} {field} {k} {items}: {old} → {new}", f, None
                            break
        roman = str(s.get("roman") or "")
        n_line = line_no[(i, j)]
        made_drift = False
        for kind, table in (("sign", SIGNS), ("molecule", MOLECULES), ("compartment", PLACES),
                            ("quantity", NUMBER_WORDS)):
            for old, new in table:
                got = _sub_once(roman, old, new)
                if got is not None:
                    f = fresh()
                    at(f, i, j)["roman"] = got
                    if ctx is not None:               # the script said it wrong too
                        yield kind, f"{where} words (script too): {old} → {new}", f, _script_words(ctx, n_line, got)
                    if not made_drift:                # the film's words alone differ from the script
                        made_drift = True
                        yield "words_drift", f"{where} words only: {old} → {new}", copy.deepcopy(f), None
                    break
        # quantity: a coefficient or a number in the words, and a crowd's count
        m = re.search(r"(?<![\w.])(\d+)(?![\d.])", roman)
        if m and ctx is not None:
            f = fresh()
            got = roman[:m.start()] + str(int(m.group(1)) + 1) + roman[m.end():]
            at(f, i, j)["roman"] = got
            yield "quantity", f"{where} words (script too): {m.group(1)} → {int(m.group(1)) + 1}", f, _script_words(
                ctx, n_line, got)
        for k, mv in enumerate(s.get("moves") or []):
            if int(mv.get("count") or 0) >= 3:
                f = fresh()
                at(f, i, j)["moves"][k]["count"] = 1
                yield "quantity", f"{where} move {k} count {mv.get('count')} → 1", f, None
        # labels swapped: two different names in one picture trade places
        pins = s.get("pins") or []
        pair = next(((a, b) for a in range(len(pins)) for b in range(a + 1, len(pins))
                     if pins[a].get("label") and pins[b].get("label") and pins[a]["label"] != pins[b]["label"]), None)
        if pair:
            f = fresh()
            fp = at(f, i, j)["pins"]
            fp[pair[0]]["label"], fp[pair[1]]["label"] = fp[pair[1]]["label"], fp[pair[0]]["label"]
            yield "labels_swapped", f"{where} pins {pair}", f, None
        # pointer: a name points at another thing in the picture
        things = (shot.get("frame") or {}).get("things") or []
        for k, p in enumerate(pins):
            if not p.get("label") or p.get("card") or p.get("bubble"):
                continue
            x, y = float(p.get("x") or 0), float(p.get("y") or 0)
            far = [t for t in things if len(t) == 4 and not (t[0] <= x <= t[2] and t[1] <= y <= t[3])
                   and abs((t[0] + t[2]) / 2 - x) + abs((t[1] + t[3]) / 2 - y) > 20]
            if far:
                t = far[0]
                f = fresh()
                at(f, i, j)["pins"][k]["x"], at(f, i, j)["pins"][k]["y"] = round((t[0] + t[2]) / 2, 1), round(
                    (t[1] + t[3]) / 2, 1)
                yield "pointer", f"{where} pin {k} ({p.get('label')})", f, None
                break
        # out of step: this line's picture under the next line's words
        sentences = shot.get("sentences") or []
        if j + 1 < len(sentences):
            nxt = sentences[j + 1]
            if any(s.get(v) not in (None, [], {}) for v in VISUAL) or any(nxt.get(v) not in (None, [], {})
                                                                         for v in VISUAL):
                if json.dumps([s.get(v) for v in VISUAL]) != json.dumps([nxt.get(v) for v in VISUAL]):
                    f = fresh()
                    a, b = at(f, i, j), at(f, i, j + 1)
                    for v in VISUAL:
                        a[v], b[v] = copy.deepcopy(nxt.get(v)), copy.deepcopy(s.get(v))
                        if a[v] is None:
                            del a[v]
                        if b[v] is None:
                            del b[v]
                    yield "out_of_step", f"{where} ↔ {shot.get('id')}.{j + 1}", f, None
        # neutral: nothing wrong is made
        if pins:
            f = fresh()
            fp = at(f, i, j)["pins"][0]
            fp["x"] = round(float(fp.get("x") or 0) + 0.3, 1)
            yield "neutral", f"{where} pin 0 moved by 0.3 %", f, None
        if s.get("moves"):
            f = fresh()
            fm = at(f, i, j)["moves"][0]
            fm["ms"] = int(int(fm.get("ms") or 1000) * 1.05)
            yield "neutral", f"{where} move 0 five percent slower", f, None
    # prerequisite: the line that first names a thing later lines use is dropped
    names = []
    for name in ((ctx or {}).get("chhaya") or {}).get("vastu_kosh") or []:
        n = str(name.get("naam") if isinstance(name, dict) else name).strip()
        if len(n) >= 3:
            names.append(n)
    seen: set[str] = set()
    order = list(_each_sentence(film))
    for idx, (i, j, shot, s) in enumerate(order):
        roman = str(s.get("roman") or "").lower()
        new = [n for n in names if n.lower() not in seen and re.search(r"(?<!\w)" + re.escape(n.lower()) + r"(?!\w)",
                                                                       roman)]
        seen |= {n.lower() for n in new}
        later = " ".join(str(x[3].get("roman") or "").lower() for x in order[idx + 1:])
        used = [n for n in new if re.search(r"(?<!\w)" + re.escape(n.lower()) + r"(?!\w)", later)]
        if used and len(shot.get("sentences") or []) > 1 and ctx is not None:
            f = fresh()
            del f["shots"][i]["sentences"][j]
            yield "prerequisite", f"{shot.get('id')}.{j} first names {', '.join(used[:3])}", f, _script_without(ctx, idx)


def asli(kind: str, where: str, film: dict, maps: dict) -> bool:
    """Whether a learner would be taught something wrong by this change (30 December 2026). A road run backwards inside one place shows the same jostling; "ek" is
    most often an article ("ek fark" is not one difference); and an endless stream of seven dots is no count. Those are still made, and counted apart."""
    if kind not in ("direction", "quantity"):
        return True
    from bie.brain import sach
    shot_id, j = where.split(" ")[0].rsplit(".", 1)
    shot = next(s for s in film["shots"] if str(s.get("id")) == shot_id)
    s = shot["sentences"][int(j)]
    roman = str(s.get("roman") or "")
    if kind == "quantity" and "words" in where:
        return "ek →" not in where or bool(re.search(r"(?i)\b(?:sirf|keval|bas)\s+ek\b|\bek\s+aur\b", roman))
    m = s["moves"][int(re.search(r"move (\d+)", where)[1])]
    if kind == "quantity":
        return not m.get("loop") and bool(re.search(r"(?i)\b(?:bahut|zyada|bheed|jama|kai|saare|dher|itne|ginti|do|teen|chaar|\d+)\b", roman))
    a, b = m["points"][0], m["points"][-1]
    areas = {k: v for k, v in (sach._world(maps, shot).get("areas") or {}).items() if isinstance(v, dict) and float(v.get("share") or 0) < 35}
    at = [{k for k, v in areas.items() if sach._inside(p, v)} for p in (a, b)]
    return at[0] != at[1] or not at[0] and abs(a[0] - b[0]) + abs(a[1] - b[1]) >= 20


def run(per_kind: int | None = None, paths=None) -> dict:
    """Every locked film, every kind of mistake: made, caught, missed, and which check caught it."""
    report = {"schema": "bie.film-mutation/1", "films": {}, "kinds": {k: {"made": 0, "caught": 0, "asli": 0, "asli_caught": 0} for k in KINDS}}
    for path in sorted(paths or PASSED.glob("*.json.gz")):
        kept = load(path)
        original = copy.deepcopy(kept["film"])
        ctx = prepare(kept)
        base = findings(kept["film"], ctx)
        per = {k: {"made": 0, "caught": 0, "asli": 0, "asli_caught": 0, "missed": [], "by": {}} for k in KINDS}
        for kind, where, film, ctx2 in mutants(kept["film"], ctx):
            if per_kind is not None and per[kind]["made"] >= per_kind:
                continue
            per[kind]["made"] += 1
            new = findings(film, ctx2 or ctx) - base
            real = asli(kind, where, kept["film"], ctx["maps"])
            per[kind]["asli"] += real
            per[kind]["asli_caught"] += bool(real and new)
            if new:
                per[kind]["caught"] += 1
                for x in new:
                    by = x.split(":", 1)[0]
                    per[kind]["by"][by] = per[kind]["by"].get(by, 0) + 1
                if kind == "neutral":
                    per[kind]["missed"].append({"where": where, "flagged": sorted(new)[:3]})
            elif kind != "neutral":
                per[kind]["missed"].append(where)
        if kept["film"] != original:                   # the original is never touched
            raise AssertionError(f"{path.name}: the original film changed")
        report["films"][path.name] = {"baseline": len(base), "kinds": per}
        for k in KINDS:
            for n in ("made", "caught", "asli", "asli_caught"):
                report["kinds"][k][n] += per[k][n]
    return report


def summary(report: dict) -> str:
    lines = ["kind            made  caught  rate   of the real ones (asli)"]
    for k, v in report["kinds"].items():
        rate = f"{100 * v['caught'] / v['made']:.0f} %" if v["made"] else "-"
        label = "false alarms" if k == "neutral" else ""
        real = f"{v['asli_caught']} of {v['asli']}" if v["asli"] != v["made"] else ""
        lines.append(f"{k:15s} {v['made']:5d} {v['caught']:7d}  {rate:>5s} {label or real}")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path)
    ap.add_argument("--per-kind", type=int)
    a = ap.parse_args(argv)
    report = run(a.per_kind)
    if a.out:
        a.out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(summary(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
