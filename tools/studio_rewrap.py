#!/usr/bin/env python3
"""Play a finished studio film in today's player, with the film rules decided since it was made.

    python3 tools/studio_rewrap.py --page <film .html> --out <new page .html> [--english <dub/en/<qid>.json> ...]

The page is a film BIE made earlier (a question's film or a heading's whole film). Its player data is read back from the
page and laid again with ``studio_film.finish_for_player`` (Navin's film rules of 29 November 2026: the light on the part
the voice names and the camera's slight turn (F1, F2), the whole picture for two far places named at once, each name's
short form for the small letters it keeps on its structure (G2), the think question's clock (H3) and the question
pauses of C4 and H3), then written with the current player (``bie/brain/studio_player.html``: full screen, names that
stay on their structures, the names of a picture kept when the film comes back to it). No AI call, nothing new drawn or
said: the pictures, voice, moves and words are the film's own.

``--english`` gives BIE's autodub of the same films into English (``tools/vm_studio.py --stage dub --language en``): each
line's English is shown under the film while the voice stays Hinglish (Navin, 29 November 2026: "neeche jo subtitles
likhe aa rahe hai wo english mein ho"). A heading's whole film takes the dub of each of its parts.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import studio_film  # noqa: E402

PLAYER = ROOT / "bie" / "brain" / "studio_player.html"


def film_data(page: str) -> dict:
    """The player data written into a film page (``const F={...}``)."""
    at = page.find("const F=")
    if at < 0:
        raise ValueError("not a BIE film page: no player data")
    data, _ = json.JSONDecoder().raw_decode(page, at + len("const F="))
    if not isinstance(data, dict) or not isinstance(data.get("shots"), list):
        raise ValueError("not a BIE film page: the player data has no shots")
    return data


def english_lines(records: list) -> dict:
    """{shot id: [English line per sentence]} from autodub records; a heading's part names its shots "<qid>-<shot id>"
    in the whole film, so each shot is known both ways."""
    out = {}
    for record in records:
        film = record.get("film") or {}
        qid = (record.get("question") or {}).get("id") or ""
        if record.get("language") not in (None, "en"):
            raise ValueError(f"an English subtitle needs the English dub, not {record.get('language')!r}")
        for shot in film.get("shots") or []:
            lines = [str(s.get("roman") or "").strip() for s in shot.get("sentences") or []]
            out[str(shot.get("id"))] = lines
            if qid:
                out[f"{qid}-{shot.get('id')}"] = lines
    return out


def rewrap(page: str, template: str, *, english: dict | None = None) -> tuple:
    """(the new page, how many lines got their English)."""
    data = studio_film.finish_for_player(film_data(page))
    given = 0
    for shot in data.get("shots") or []:
        lines = (english or {}).get(str(shot.get("id"))) or []
        for k, sentence in enumerate(shot.get("sentences") or []):
            if k < len(lines) and lines[k]:
                sentence["en"] = lines[k]
                given += 1
    return studio_film.html(data, template), given


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--page", required=True, help="a film page BIE made (.html)")
    parser.add_argument("--out", required=True, help="where the new page goes (.html)")
    parser.add_argument("--english", nargs="*", default=[], help="autodub records in English (dub/en/<qid>.json)")
    args = parser.parse_args(argv)
    records = [json.loads(Path(p).read_text(encoding="utf-8")) for p in args.english]
    page, given = rewrap(Path(args.page).read_text(encoding="utf-8"), PLAYER.read_text(encoding="utf-8"),
                         english=english_lines(records))
    Path(args.out).write_text(page, encoding="utf-8")
    print(json.dumps({"out": args.out, "english_lines": given}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
