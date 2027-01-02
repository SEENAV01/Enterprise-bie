"""What people wrongly think stands in a cloud, and the cloud breaks on the word that denies it (1 January 2027; NIYAM TG-201).

"Aksar hum sochte hain ki shuru ki speed ko time se guna kar do: 20 × 4 = 80 m" stood on a film's board like any other working: who looked at it without the voice learned it. The form has said
it all along ("soch ka badal: ...", and on the next line "badal ✕ se toote"), and code wrote the words as a label. Now a line of measures that tells a wrong thought has the thought over its
picture in a cloud, in the form's own short words or else in the line's; it stays until the word that denies it and breaks there; what the thought had written on a board is struck out on that word.
What is only supposed ("agar a bhi zero ho jaata, toh ball ruki reh jaati") stands in a cloud too, for its line; it is no wrong thought, and nothing breaks it.
Nothing here knows of a subject: it goes by "sochte", "samajh lete", "agar ... hota", and by the form's own "badal"."""
from __future__ import annotations

import re

from . import vastu

SOCHTE = re.compile(r"(?i)\b(?:aksar|log|hum|kai)\b[^.;]*?\b(sochte|samajhte|samajh\s+lete|maan\s+lete)\b(?:\s+hain)?(?:\s+ki)?")
BADAL = re.compile(r"(?i)\bbadal\b[^:;]*:\s*([^,;]{2,60})")
AGAR = re.compile(r"(?i)\b(agar\b[^;:.?]*?\b(?:hota|hoti|hote|jaata|jaati|jaate|rehta|rehti|rehte|deta|deti|dete|karta|karti|karte)\b)[^;:.?]*?\b(?:toh|to)\b[^;.?]*\b\w+(?:ta|ti|te)\s*(?:[.!]|$)")      # "agar chhat na hoti, toh paani andar aata": what is not so, and what would come of it
INKAAR = re.compile(r"(?i)\b(?:aisa|yeh|woh)\s+(?:\w+\s+){0,2}?nahi\b|\bgalat\b|\bsach\s+nahi\b|\bsahi\s+nahi\b|\bkoi\s+matlab\s+nahi\b")
LAMBAI = 48                                              # letters of a thought that can be read at a glance


def khayal(row: dict, text: str) -> str:
    """The thought in few words: what the form puts into its cloud, else what the line says people think; "" when neither is short enough."""
    said = [m.group(1).strip(" .“”\"'") for p in row.get("pal") or [] for m in [BADAL.search(str(p.get("dikhe") or ""))] if m]
    if said:
        whole = " ".join(said)
        return whole if len(whole) <= LAMBAI else said[0] if len(said[0]) <= LAMBAI else ""
    m = SOCHTE.search(text)
    if not m:
        return ""
    after = text[m.end():].strip(" :,")
    if re.match(r"(?i)samajh|maan", m.group(1)):         # "log is curve ko gaadi ka raasta samajh lete hain"
        after = re.sub(r"(?i)^(?:aksar|log|hum|kai)\b\s*(?:log\b\s*)?", "", text[m.start():m.start(1)]).strip()
    after = re.split(r"[:;.]|,\s*par\b", after)[0].strip(" ,")
    return after if 3 < len(after) <= LAMBAI else ""


def kadiyan(soch: str, text: str, shabd: str = "") -> list:
    """[[link, the line's word on which it comes], ...] of a thought that is a chain ("paani kam → kachcha maal kam → photosynthesis kam"), when the line says its links one after the other; [] else. The whole chain stood
    there before any of it was said (11.10.4 b, line 5), and the screen was still while it was read out."""
    links = [q.strip() for q in str(soch).split("→")]
    if len(links) < 2 or not all(links):
        return []
    at, out = max(0, text.lower().find(shabd.lower())) if shabd else 0, []
    for q in links:
        root = re.sub(r"(?i)[aeiou]+$", "", q.split()[0].lower())          # "kachcha maal" is said as "kachche maal"
        found = re.search(rf"(?i)(?<!\w){re.escape(root)}\w{{0,3}}(?!\w)", text[at:]) if len(root) > 2 else None
        if not found:
            return []
        out.append([q if not out else "→ " + q, found.group(0)])
        at += found.end()
    return [[q + (" " if i < len(out) - 1 else ""), w] for i, (q, w) in enumerate(out)]


def galat_soch(row: dict, text: str) -> bool:
    """The line tells what people wrongly think. A question is no thought yet; the form's own cloud counts, whatever the words."""
    return "?" not in text and bool(SOCHTE.search(text) or any(BADAL.search(str(p.get("dikhe") or "")) for p in row.get("pal") or []))


def inkaar(n: int, sab: dict, texts: list) -> tuple | None:
    """(the line, the word) where the thought of line n is denied: on itself, or on one of the two after it; None when nobody denies it there."""
    for k in range(n, n + 3):
        text = texts[k - 1] if 0 < k <= len(texts) else ""
        broke = next((p for p in (sab.get(k) or {}).get("pal") or [] if k != n and p.get("kriya") == "tootna" and re.search(r"(?i)\b(?:soch|badal)\b", str(p.get("dikhe") or ""))), None)
        if broke:
            return k, str(broke.get("shabd") or "")
        m = SOCHTE.search(text) if k == n else None
        said = INKAAR.search(text, m.end() if m else 0)
        if said:                                         # "Par aisa nahi hai": it breaks as the line begins, before what is true moves in under it
            return k, text.split()[0].strip(".,;:?!'’‘") if k != n and len(text[:said.start()].split()) < 3 else said.group(0)
    return None


def agar(text: str) -> tuple:
    """(what the line only supposes, in its own words, the word it begins on) when it tells what would be if something were not as it is; ("", "") for a condition that can come true ("agar paani girta hai, toh ...") and for one too long to be read."""
    m = AGAR.search(text)
    if not m:
        return "", ""
    words = m.group(1) if len(m.group(1)) <= LAMBAI else re.split(r"(?i),|\s+aur\s+", m.group(1))[0].strip()
    return (words[0].upper() + words[1:], m.group(1).split()[0]) if len(words) <= LAMBAI else ("", "")


def lagao(lines: dict, baaki: dict, rows: list, sab: list, texts: list, duniya: dict) -> None:
    """A world's measuring lines with their thoughts in clouds: {"soch": words, "shabd"} on the line that tells it, {"soch_toot": 1, "shabd"} on the word that denies it, where that line is of this world
    too. ``rows``: the form's lines of this world; ``sab``: all of them. A thought that nobody denies has no cloud: it may be true. What the form wanted inside the cloud and code could not draw is said by the cloud's words."""
    all_, here = {int(r["n"]): r for r in sab}, {int(r["n"]) for r in rows}
    for row in rows:
        n = int(row["n"])
        text, own = texts[n - 1] if 0 < n <= len(texts) else "", lines.get(str(n))
        where = inkaar(n, all_, texts) if own and galat_soch(row, text) else None
        if not where:
            words, start = agar(text)
            if own and words and not any(e.get("soch") for e in own):      # "a = 0 m/s²" stood by the ball with the box beside it saying −10: nothing on the screen said that it was only supposed (2.4 g line 21, by the one who watched without the voice)
                own.append({"soch": words, "shabd": start})
            continue
        label = next((e for e in own if str(e.get("likho") or "").startswith("“")), None)
        words = khayal(row, text) or (str(label["likho"]).strip("“”? ") if label else "")
        if not words:
            continue
        there = lines.get(str(where[0])) if where[0] in here else None
        m = SOCHTE.search(text)
        start = m.group(1) if m else str((row.get("pal") or [{}])[0].get("shabd") or "")
        own[:] = [e for e in own if e is not label and not (e.get("likho") and words.lower() in str(e["likho"]).lower())]
        likhe = {(e["badlo"], int(k[1])) for e in own if e.get("badlo") in duniya and duniya[e["badlo"]] == "naap.board" for k, v in (e.get("maan") or {}).items() if re.fullmatch(r"p[1-8]", k) and str(v).strip()}
        own.append({"soch": words, "shabd": start, "rahe": 1} if there and where[0] != n else {"soch": words, "shabd": start})
        inside = tuple(repr(p.get("shabd")) for p in row.get("pal") or [] if re.search(r"(?i)\b(?:badal|soch)\b", str(p.get("dikhe") or "")))
        if baaki.get(n):
            baaki[n] = [w for w in baaki[n] if not (inside and w.startswith(inside))]
            if not baaki[n]:
                del baaki[n]
        if not there:                                    # another picture comes with the line that denies it, and the cloud goes with this one
            continue
        if where[0] != n:                                # "teer wali soch ✕ se toote": the cross is for the thought; on an arrow that stood there before it, it struck out what is true (2.4 i line 15)
            thought = {p.get("cheez") for p in (all_[where[0]].get("pal") or []) if re.search(r"(?i)\b(?:soch|badal)\b", str(p.get("dikhe") or ""))}
            came = {e["badlo"] for e in own if e.get("badlo") and (e.get("maan") or {}).get("dikhe") == 1}
            there[:] = [e for e in there if not (e.get("kaato") and str(e["kaato"]).split(":")[0] in thought - came and e.get("shabd") == where[1])]
        there.append({"soch_toot": 1, "shabd": where[1]})
        for board, p in sorted(likhe):                   # what the thought had written is struck out with it
            if not any(e.get("badlo") == board and (e.get("maan") or {}).get("dikhe") == 0 for e in there):
                there.append({"badlo": board, "maan": {"kata": p}, "shabd": where[1]})


def jagah(words: str, free, bhara: list = ()) -> tuple:
    """(the cloud's two corners, and its tail where there is room for one; where its words stand) for a thought over a picture, in per cent of it. ``free(wide, high, places)``: where something of that
    size has room; ``bhara``: the boxes of what stands in the picture, in its own unit."""
    wide, high = vastu.lambai(words) * 2.1 * 1.12 + 7, 8.4 * vastu.HIGH / 100 + 2
    x, y = free(wide, high, [[50, 11], [32, 11], [68, 11], [60, 11], [40, 11], [72, 20], [28, 20], [50, 20], [72, 34], [28, 34], [72, 60], [28, 60]])
    x = min(max(x, wide / 2 + 2), 98 - wide / 2)
    top = max(y - 5.2, 3.2)
    box = [[round(x - wide / 2 + 1.9, 1), round(top, 1)], [round(x + wide / 2 - 1.9, 1), round(top + 9.2, 1)]]
    for tx in (x - wide / 2 + 6, x + wide / 2 - 6, x):
        low, high_ = (top + 10) * vastu.HIGH / 100, (top + 19) * vastu.HIGH / 100
        if not any(b[0] < tx + 2.6 and b[2] > tx - 2.6 and b[1] < high_ and b[3] > low for b in bhara):
            box.append([round(tx, 1), round(top + 12, 1)])
            break
    return box, [round(x, 1), round(top + 5.4, 1)]
