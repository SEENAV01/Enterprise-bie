"""The readiness check before a chapter's films: its golden-film ideas against BIE's kits today, and its chhaya's lines
swept for kits BIE lacks (bie/brain/taiyaari.py).

    python3 tools/taiyaari_check.py --chapter keph102 [--tags tags-h2-1a.json ...] [--json out.json]
    python3 tools/taiyaari_check.py --book kebo1 [--json out.json]      a whole book (or a subject: keph): what it needs, what BIE has, what to build first

Prints a short report in Hinglish (what can be shown now, what is missing, which kit unlocks most) and exits 0; the
check decides nothing by itself: it tells BIE and Navin, before the films, what will be missing."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import taiyaari  # noqa: E402


def report(chapter: str, tag_files: list) -> dict:
    out = {"chapter": taiyaari.chapter(chapter), "films": []}
    for f in tag_files:
        rows = json.loads(Path(f).read_text(encoding="utf-8")).get("lines") or []
        name = Path(f).stem.replace("tags-", "")
        out["films"].append(dict(taiyaari.lines(rows, film=name), film=name))
    return out


def text(r: dict) -> str:
    c = r["chapter"]
    if not c.get("read"):
        return f"{c['chapter']}: {c['ideas']} ideas, abhi kits mein padhe nahi gaye."
    out = [f"{c['chapter']}: {c['ideas']} ideas. Aaj dikha sakte: {c['showable']} (9 December ko {c['showable_on_9_december']}); "
           f"kachche: {c['weak']}; aadhe: {c['partly']}; nahi: {c['not']}.", "Kami wale kits (pehle woh jo akele sabse zyada ideas kholte hain):"]
    for k in c["missing_kits"]:
        out.append(f"  - {k['naam']} [{k['state']}]: {k['ideas']} ideas mein chahiye, akele {k['alone_unlocks']} kholega")
    for f in r["films"]:
        def kinds(state):
            return ", ".join(f"{k['id']} {len(k['lines'])}" for k in f["by_kit"] if k["state"] == state) or "koi nahi"
        out.append(f"Film {f['film']}: {f['lines']} lines; {f['lines_missing']} ko aisa kit chahiye jo nahi hai ({kinds('nahi')}); "
                   f"{f['lines_half']} aur ko aadha kit ({kinds('aadha')})")
    return "\n".join(out)


def book_text(b: dict) -> str:
    s, naam = b["states"], {k["id"]: k["naam"] for k in b["missing_kits"]}
    out = [f"{b['book']}: {len(b['chapters'])} chapter, {b['ideas']} ideas. Aaj poore: {s['hai']}; kachche (film dikhati hai, bina awaaz samajh nahi aata): {s['kachcha']}; aadhe: {s['aadha']}; nahi: {s['nahi']}."]
    by = [c["chapter"] for c in b["chapters"] if c["by"] == "label"]
    if by:
        out.append(f"{len(by)} chapter ke ideas ek-ek karke nahi, unke 9 December ke label se padhe gaye (mota hisaab).")
    out.append("Jo chahiye aur poora nahi:")
    out += [f"  - {k['naam']} [{k['state']}]: {k['ideas']} ideas, {len(k['chapters'])} chapter" for k in b["missing_kits"]]
    out.append("Banane ka kram (har kadam ke baad kitne ideas poore):")
    out += [f"  {n}. {naam[o['id']]}: {o['whole']} / {b['ideas']}" for n, o in enumerate(b["order"], 1)]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    what = ap.add_mutually_exclusive_group(required=True)
    what.add_argument("--chapter")
    what.add_argument("--book")
    ap.add_argument("--tags", nargs="*", default=[])
    ap.add_argument("--json", default="")
    args = ap.parse_args(argv)
    bad = taiyaari.problems()
    if bad:
        print("\n".join(bad))
        return 2
    r = taiyaari.book(args.book) if args.book else report(args.chapter, args.tags)
    if args.json:
        Path(args.json).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(book_text(r) if args.book else text(r))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
