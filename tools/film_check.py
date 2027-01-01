"""BIE's checks on a film form, for the film maker's self-check (Navin, 2 December 2026, 22:47: "yess for the claude film
step"; `.claude/skills/bie-scene-planner`). Prints BIE's own problems with the form (`studio_film.problems` against the
heading's question, `dream_problems` for the newer tools), the script's lines the form does not say in order, the
galti-suchi's faults a form already shows (``film_faults.carrier_snaps``: a carrier that goes back while a later line
points at where it left its rider; ``film_faults.equation_faults``: an equation written on the screen that does not
balance), and the shape of the pictures file, and notes the maker decides on (a single trip that will repeat). It only reads; BIE's film
stage still runs its own checks on what is handed over.

    python3 tools/film_check.py --film film.json --question question.json [--pictures pictures.json] [--json out.json]

Exit status 0 when nothing is found, 1 otherwise.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import kitne, sach, studio_film  # noqa: E402
sys.path.insert(0, str(ROOT / "tools"))
import film_faults  # noqa: E402

PICTURE_ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,40}$")
# Navin, 3 December 2026, on the VM film of 11.6.3a: "Yeh sab khilone jaise bane aisa kyu". Its pictures of proteins, a
# membrane, an atom and a chloroplast were asked as "a museum science model ... simple clear shapes"; the golden asked
# for "a photoreal structural-biology cutaway ... each protein in its true structural shape". The museum look stays for
# an analogy or a story model (a dam, a lab bench).
MOLECULAR = re.compile(r"(?i)\b(proteins?|photosystems?|atp synthase|cytochrome|ferredoxin|plastoquinone|plastocyanin|"
                       r"lipid|bilayer|thylakoids?|enzymes?|ribosomes?|dna|rna|atoms?|molecules?|chloroplasts?|"
                       r"mitochondri\w*|organelles?|nucleus|grana|stroma|lumen)\b")
TOY_LOOK = re.compile(r"(?i)\b(museum|diorama|simple (clear )?shapes|toys?|miniatures?|plastic)\b")
# A model the story's people are thinking about, on their bench, may be a museum model (the golden's d-dio-lab: a 1950s
# lab diorama beside a glass-cased membrane model, line 12)
STORY_MODEL = re.compile(r"(?i)\b(lab(oratory)?|bench|scientists?|desk)\b")
# an analogy's own everyday thing (a model railway, a workshop's conveyor, a dam) keeps its model look too
ANALOGY_MODEL = re.compile(r"(?i)\b(model railway|railway|train|factory|workshop|conveyor|dam|bucket|slope)\b")
# "nothing glossy or plastic", "never a museum model": the look is ruled out, not asked for
RULED_OUT = re.compile(r"(?i)\b(?:no|not|nothing|never|without|nor)\b[^.;:()]*$")


def toy_look(prompt: str):
    """The toy or museum look a prompt asks for (a match), or None: a look it rules out is not asked for."""
    return next((m for m in TOY_LOOK.finditer(prompt or "") if not RULED_OUT.search(prompt[:m.start()])), None)


CARD_SHARE = 0.25       # the golden film of 11.6.3a puts a word card on 9 of its 48 lines; the VM film on 29


def said_in_order(film: dict, question: dict) -> list:
    """The script's lines the form does not say, word for word and in order (rule B8)."""
    want = [str(x.get("roman") or "").strip() for x in question.get("teacher_lines") or []]
    said = [str(s.get("roman") or "").strip() for sh in film.get("shots") or [] for s in sh.get("sentences") or []]
    if said == want:
        return []
    out = []
    for n, (a, b) in enumerate(zip(want, said), 1):
        if a != b:
            out.append(f"line {n}: the form says {b[:60]!r} where the script says {a[:60]!r}")
            break
    if len(said) != len(want):
        out.append(f"the form has {len(said)} lines; the script has {len(want)}")
    return out


def picture_problems(pictures: dict, film: dict) -> list:
    """The pictures file: {"pictures": [{"id", "prompt", "grid"}], "shots": {shot id: picture id or "<id>-<frame>"}}.
    Every shot that is not the same picture again (same_as) or a 3D scene has one; a grid's frames are <id>-1..4."""
    out = []
    items = pictures.get("pictures") if isinstance(pictures, dict) else None
    if not isinstance(items, list) or not items:
        return ["pictures: a list of {id, prompt, grid}"]
    names = set()
    for p in items:
        pid = str((p or {}).get("id") or "")
        if not PICTURE_ID.match(pid):
            out.append(f"picture {pid!r}: an id of lower-case letters, digits and dashes")
            continue
        if pid in names:
            out.append(f"picture {pid}: named twice")
        names.add(pid)
        if p.get("by") == "code":                        # a ground made by code for a world of things: no one draws it
            continue
        if len(str(p.get("prompt") or "")) < 40:
            out.append(f"picture {pid}: its prompt is too short to draw from")
        molecular, toy = MOLECULAR.search(str(p.get("prompt") or "")), toy_look(str(p.get("prompt") or ""))
        if molecular and toy and not STORY_MODEL.search(str(p.get("prompt") or "")) and \
                not ANALOGY_MODEL.search(str(p.get("prompt") or "")):
            out.append(f"picture {pid}: it draws {molecular.group(0)!r} as {toy.group(0)!r}, which makes toys; draw "
                       "molecules, membranes and organelles as a photoreal structural-biology cutaway, each part in its "
                       "true structural shape and texture, from a three-quarter oblique view (keep the museum look for "
                       "an analogy or a story model, such as a dam or a lab bench)")
        if p.get("grid"):
            names.update(f"{pid}-{k}" for k in (1, 2, 3, 4))
        names.update(f"{pid}-{k}" for k in p.get("haalat") or [])      # the states of one picture (bie/brain/chitra_haalat.py)
    shots = pictures.get("shots") if isinstance(pictures.get("shots"), dict) else {}
    for shot in film.get("shots") or []:
        visual = shot.get("visual") or {}
        # a manch shot draws its own plate and movers (bie/brain/manch.py): every review of jobs ph18 and ph19 named
        # "no picture in pictures.json" for it
        if (visual.get("same_as") or "").strip() or visual.get("scene3d") or visual.get("type") == "manch" or shot.get("ghatna"):      # a chain's shot stands on its game's picture
            continue
        name = shots.get(shot.get("id"))
        if not name:
            out.append(f"shot {shot.get('id')}: no picture in pictures.json")
        elif name not in names:
            out.append(f"shot {shot.get('id')}: picture {name!r} is not in the list")
    # the pictures of a shot's visual.steps, in order, and the photos with the 2.5D camera
    steps_of = {s.get("id"): (s.get("visual") or {}).get("steps") or [] for s in film.get("shots") or []}
    for sid, listed in (pictures.get("states") or {}).items():
        if sid not in steps_of:
            out.append(f"states {sid}: no such shot")
        elif not isinstance(listed, list) or len(listed) != len(steps_of[sid]):
            out.append(f"states {sid}: one picture for each of its {len(steps_of[sid])} visual.steps")
        else:
            out += [f"states {sid}: picture {n!r} is not in the list" for n in listed if n not in names]
    out += [f"depth {sid}: no picture for this shot" for sid in pictures.get("depth") or [] if sid not in shots]
    return out


def showing_problems(film: dict) -> list:
    """Words on cards against things shown: the golden film of 11.6.3a puts a word card on 9 of its 48 lines and shows
    the rest (a move, a sketch, a part acting, a bubble); the VM film put one on 29 (3 December 2026). A card is for a
    name, a year or a new term."""
    lines = [s for sh in film.get("shots") or [] for s in sh.get("sentences") or []]
    carded = sum(1 for s in lines if any((p or {}).get("card") for p in s.get("pins") or []))
    if lines and carded / len(lines) > CARD_SHARE:
        return [f"word cards on {carded} of {len(lines)} lines (more than {round(CARD_SHARE * 100)} %): show a line's idea "
                "in the picture (a move, a sketch, a part acting, a bubble) and keep cards for names, years and new terms"]
    return []


def line_seconds(roman: str) -> float:
    """About how long the voice takes to say a line: 0.31 s a word and 1.4 s more (film A of 11.6.3c, 45 lines, within
    1.1 s); the build knows the real length."""
    return 0.307 * len(re.findall(r"\S+", roman or "")) + 1.44


def repeat_notes(film: dict) -> list:
    """Single trips that will repeat: a move much shorter than its line keeps going until the line ends
    (``studio_film.held``), so one electron hopping to PQ in 2.2 s of a 5.4 s line went two or three times and read as
    several electrons (film B of 11.6.3c). A trip that names where it goes (``to``) goes once; a flow may repeat. Notes,
    not problems: a line may mean a flow (the golden's thought-electron sliding down the chain)."""
    out = []
    n = 0
    for shot in film.get("shots") or []:
        for sentence in shot.get("sentences") or []:
            n += 1
            seconds = line_seconds(sentence.get("roman") or "")
            for move in sentence.get("moves") or []:
                if int(move.get("count") or 1) != 1 or move.get("loop") or move.get("by") or move.get("stay") or \
                        str(move.get("to") or "").strip() or move.get("what") in studio_film.KEEPS_COMING:
                    continue
                ms = max(800.0, float(move.get("ms") or 2400))
                if studio_film._path_length(move.get("points")) > 4 and ms < 0.6 * seconds * 1000:
                    out.append(f"line {n}: the {move.get('what')} trip ({ms / 1000:.1f} s) in a line of about "
                               f"{seconds:.1f} s will run {max(2, round(seconds * 1000 / ms))} times and read as that "
                               "many; if it is one trip, name where it goes in `to` (it then goes once), else leave it "
                               "as a flow")
    return out


def _key(text) -> str:
    return " ".join(str(text or "").split()).lower()


def with_said(film: dict, question: dict, folder) -> dict:
    """The film with each sentence's English (english.json) and chhaya kriya (chhaya.json) beside it, from the film's
    folder, so rule E8 reads a line's act in any language (Navin, 25 December 2026, 17:10). The film is not changed."""
    folder = Path(folder) if folder else None
    if not folder:
        return film
    def read(name):
        try:
            return json.loads((folder / name).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
    english = {_key(k): v for k, v in (read("english.json") or {}).items() if isinstance(v, str)} \
        if isinstance(read("english.json"), dict) else {}
    kriya = {}
    shadow = read("chhaya.json")
    lines = (shadow or {}).get("lines") if isinstance(shadow, dict) else None
    teacher = [x.get("roman") for x in question.get("teacher_lines") or []]
    for row in lines or []:
        if not isinstance(row, dict) or not row.get("kriya"):
            continue
        said = row.get("says")
        if not said:
            try:
                said = teacher[int(row.get("n")) - 1]
            except (TypeError, ValueError, IndexError):
                said = None
        if said:
            kriya[_key(said)] = str(row["kriya"])
    if not english and not kriya:
        return film
    film = copy.deepcopy(film)
    for shot in film.get("shots") or []:
        for sentence in shot.get("sentences") or []:
            k = _key(sentence.get("roman"))
            if k in english and not sentence.get("english"):
                sentence["english"] = english[k]
            if k in kriya and not sentence.get("kriya"):
                sentence["kriya"] = kriya[k]
    return film


def check(film: dict, question: dict, pictures: dict | None = None, folder=None) -> dict:
    film = with_said(film, question, folder)
    q = dict(question)
    q["chapter_terms"] = frozenset(q.get("chapter_terms") or [])
    out = {"problems": studio_film.problems(film, q), "dream_problems": studio_film.dream_problems(film),
           "lines": said_in_order(film, question), "showing": showing_problems(film),
           # the galti-suchi (4 December 2026): promises a form already shows broken
           "faults": film_faults.carrier_snaps(film) + film_faults.equation_faults(film),
           # sach (17 December 2026): the words and names challenged against settled science (bie/brain/sach.py)
           "science": sach.words(film, question),
           # kitne (30 December 2026): a number said, against what the same lines list, count on, subtract or show
           "ginti": kitne.film(film)}
    if pictures is not None:
        from bie.brain import rang_kunji
        # one colour key for the book (register R14): a picture asking another colour for a thing the book has drawn
        out["pictures"] = picture_problems(pictures, film) + rang_kunji.problems(
            pictures, None, rang_kunji.book_of(question.get("course") or ""))
    out["found"] = sum(len(v) for v in out.values() if isinstance(v, list))
    out["notes"] = repeat_notes(film)               # read and decided by the maker; not counted in "found"
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--film", required=True)
    ap.add_argument("--question", required=True)
    ap.add_argument("--pictures", default="")
    ap.add_argument("--json", default="")
    args = ap.parse_args(argv)
    film = json.loads(Path(args.film).read_text(encoding="utf-8"))
    question = json.loads(Path(args.question).read_text(encoding="utf-8"))
    pictures = json.loads(Path(args.pictures).read_text(encoding="utf-8")) if args.pictures else None
    result = check(film, question, pictures, folder=Path(args.film).resolve().parent)
    text = json.dumps(result, ensure_ascii=False, indent=1)
    if args.json:
        Path(args.json).write_text(text, encoding="utf-8")
    print(text)
    return 0 if not result["found"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
