"""The course studio on Navin's Codex machine (VM job section ``studio``; Navin, 18 November 2026).

    python -B tools/vm_studio.py --stage questions --source <chapter PDF: https URL or file> --out <folder>
           [--pages 1-30] [--course "Class 11 Geography, NCERT level"] [--language Hinglish] [--max-rounds 3]

Stage ``questions`` (``bie.brain.studio``): the chapter's student questions, pillars and per-question film and game plan,
checked by code against every teachable block of the chapter; Navin says yes to the list before the films are made.
The maker is Codex on the ChatGPT plan (read-only, no shell, no files: the chapter text goes in the message), so no
rupees are billed; the plan's usage is read before and after.

Writes ``questions.json``, ``QUESTIONS.md`` (the list for Navin), ``record.json`` (rounds and problems) and
``SUMMARY.json`` (what the job runner reports).

    python -B tools/vm_studio.py --stage films --from-run <questions run: folder or https URL> --source <same PDF> --out <folder>
           [--videos q01,q02]

Stage ``films`` (``bie.brain.studio_film``), after Navin's yes to the question list: per question the maker writes the film
(shots, sentences, pins, arrows, effects, diagram SVG), Codex image_gen makes each photo shot's picture through the plan,
Kokoro speaks every sentence (``bie.brain.studio_voice``), and ``bie/brain/studio_player.html`` turns it into one film that
plays in a phone browser (``films/<qid>.html``), with ``films/<qid>.json`` (the film without media) and ``FILMS.md``.
The films run keeps a copy of ``questions.json``, so the later stages read one run.

    python -B tools/vm_studio.py --stage games --from-run <films run (or questions run)> --source <same PDF> --out <folder>
           [--videos q01,q02]

Stage ``games`` (``bie.brain.studio_game``): one game stage per question (an SVG scene and one to five rounds whose every
choice visibly does something), checked by code; ``GAME.html`` is the whole chapter's game for a phone browser (pillars
as worlds), with ``games/<qid>.json`` and ``GAMES.md``. When the from-run has films, each stage gets the film's takeaway
lines and its first picture as the stage's banner.

    python -B tools/vm_studio.py --stage book --from-run <films run> --source <same PDF> --out <folder> [--videos q01,q02]

    python -B tools/vm_studio.py --stage pyq --source <chapter PDF> --pyqs <questions JSON: https URL or file> --out <folder>

Stage ``pyq`` (``bie.brain.studio_pyq``, Navin, 19 November 2026): the PYQ lab. Each question (a PYQ, a question-book
question or an exercise question: id, exam, question, options, answer index, origin) becomes a visual investigation of its
concept in five stages, driven by one science model (``bie.brain.pyq_models``) that code checks; ``PYQ.html`` plays all of
the chapter's investigations on a phone, with ``pyq/<qid>.json`` and ``PYQS.md`` (question-level evidence and the
chapter-level reach kept apart).

    python -B tools/vm_studio.py --stage dub --from-run <films run> --source <same PDF> --language ta,te,ml,mr,en --out <folder>

Stage ``dub`` (``bie.brain.studio_dub``, Navin, 21 November 2026): autodub. Each finished film of the from-run is said
again in each language (the screen lines, title and everyday labels in that language, technical terms in English), checked
by code line by line; ``dub/<lang>/<qid>.html`` plays it with the same pictures and motion, voiced when the machine has
that language's voice engine, with ``dub/<lang>/<qid>.json`` and ``DUB.md``.

    python -B tools/vm_studio.py --stage script --from-run <naksha run (or understand run)> --out <folder>

Stage ``script`` (``bie.brain.studio_script``, Navin, 22 November 2026): the whole chapter's script in one teacher's words,
heading by heading, each heading checked by code before the next (``script.json``, ``SCRIPT.md``, ``SCRIPT.html``).

Stage ``book`` (``bie.brain.studio_book``): the Living Book. Per question the maker writes the note cards (together they
cover every point), a class moment with Asha, Dev and the Teacher, a "yaad rakho" line and a check question; code adds
the film's picture with its pins, its diagram and its takeaway lines. ``BOOK.html`` is the chapter's notes for a phone
browser, linking each question to ``films/<qid>.html`` and ``GAME.html#<qid>`` of the same course folder.

    python -B tools/vm_studio.py --stage student --from-run <script run> --chapter-map <naksha run> --out <folder> [--videos h11-6-3]
    python -B tools/vm_studio.py --stage reviewer --from-run <script run> --chapter-map <naksha run> --out <folder> [--videos h11-6-3]

Stages ``student`` and ``reviewer`` (``bie.brain.studio_student``, design v2 padav 2a, 4 December 2026): the 10th-pass
review's layers after BIE's code checks. The AI student reads only the script, answers one book question per teachable
item and the book's exercises, cites its lines (code sends back answers whose words are not in them), and a grader that
sees the book's answer judges each one (``STUDENT.md``, ``student.json``); the blind reviewer reads each heading's book
items and script, never Claude's review, and lists wrong, misleading, unclear and missing lines, each quoted exactly
(``REVIEW.md``, ``review.json``).
"""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import studio  # noqa: E402

STAGES = ("questions", "naksha", "script", "films", "games", "book", "pyq", "dub",
          "free",   # Codex ka khula namuna (Navin, 1 December 2026): tools/vm_free_film.py, no BIE film rules
          "scenes",   # the scene planner (Navin, 1 December 2026): bie/brain/dikhana.py, a plan.json for the films stage
          "student",  # the AI student (design v2, padav 2a): bie/brain/studio_student.py, STUDENT.md
          "reviewer",  # the blind second reviewer of a script (design v2, padav 2a): REVIEW.md
          "tasveer")  # the games that need a picture of their own (29 December 2026): tools/vm_khel_tasveer.py
# Pictures one film may ask the image service for: its shots' pictures first, then a big change's state pictures (rule
# E2) and the redraw of a speck-sized part, only from what the later shots leave (job p4, 30 November 2026: 11.6.3f drew
# 5 state pictures in s4 and s5 under the old limit of 12, and s8 to s10 were left as black screens).
MAX_IMAGES_PER_FILM = 16
MAX_SPECK_REDRAWS = 2       # a film draws at most this many pictures again for a part the size of a speck (rule E2)
# A picture the image service did not hand back is asked for again (11.6.2's film, f3: one failed try, "codex exec finished
# but no generated image was found", left the gulel shot a black screen with only its labels; Navin saw it).
IMAGE_TRIES = 3
MAX_COLOUR_REDRAWS = 3      # a film draws at most this many pictures again for a wrong colour (24 November 2026)
PLAYER = ROOT / "bie" / "brain" / "studio_player.html"
GAME_PLAYER = ROOT / "bie" / "brain" / "studio_game_player.html"
BOOK_PLAYER = ROOT / "bie" / "brain" / "studio_book_player.html"
PYQ_PLAYER = ROOT / "bie" / "brain" / "studio_pyq_player.html"
MAX_PDF_BYTES = 120 * 1024 * 1024


def read_pdf(source: str) -> bytes:
    if source.startswith("https://"):
        import urllib.request
        request = urllib.request.Request(source, headers={"user-agent": "bie-studio/1"})
        with urllib.request.urlopen(request, timeout=180) as response:
            data = response.read(MAX_PDF_BYTES + 1)
    else:
        data = Path(source).read_bytes()
    if len(data) > MAX_PDF_BYTES:
        raise ValueError("the PDF is larger than 120 MB")
    if not data.startswith(b"%PDF"):
        raise ValueError("the source is not a PDF")
    return data


def vision_part(path, width: int = 1280) -> dict:
    """The picture as an image message part for a vision call (JPEG, at most ``width`` px wide)."""
    import base64
    import io
    from PIL import Image
    image = Image.open(path).convert("RGB")
    if image.width > width:
        image = image.resize((width, round(image.height * width / image.width)))
    buffer = io.BytesIO()
    image.save(buffer, "JPEG", quality=88)
    return {"type": "image", "media_type": "image/jpeg", "data": base64.b64encode(buffer.getvalue()).decode("ascii")}


PICHHE = "pichhe.json"            # a run that made one thing of another run anew names that run here: whatever it does not hold itself is read there
_PICHHE: dict = {}


def _yahin(source: str, name: str, limit: int) -> bytes:
    if source.startswith("https://"):
        import urllib.request
        url = source.rstrip("/") + "/" + name
        with urllib.request.urlopen(urllib.request.Request(url, headers={"user-agent": "bie-studio/1"}), timeout=120) as r:
            return r.read(limit)
    return (Path(source) / name).read_bytes()


def pichhe(source: str) -> str:
    """The run beside this one that it goes on from (``PICHHE``: {"run": its folder's name}), or ""."""
    if source not in _PICHHE:
        try:
            run = str(json.loads(_yahin(source, PICHHE, 10_000).decode("utf-8")).get("run") or "")
        except Exception:                            # nearly every run holds all of its own
            run = ""
        base, _, own = source.rstrip("/").rpartition("/")
        _PICHHE[source] = f"{base}/{run}" if base and re.fullmatch(r"[A-Za-z0-9_-]{1,120}", run) and run != own else ""
    return _PICHHE[source]


def read_bytes(source: str, name: str, limit: int = 40 * 1024 * 1024, door: int = 12) -> bytes:
    """A file of a run; where the run does not hold it, of the run it goes on from (at most ``door`` back: three were too few on 1 January 2027, when a
    fourth run of the notes stood between a film and its world, and the film was made without it, job bi10-d)."""
    import urllib.error
    try:
        return _yahin(source, name, limit)
    except (FileNotFoundError, urllib.error.HTTPError) as exc:
        if getattr(exc, "code", 404) != 404 or door < 1 or name == PICHHE or not (back := pichhe(source)):
            raise
        return read_bytes(back, name, limit, door - 1)


def read_json(source: str, name: str) -> dict:
    return json.loads(read_bytes(source, name, 20 * 1024 * 1024).decode("utf-8"))


def maybe_json(source: str, name: str):
    try:
        return read_json(source, name)
    except Exception:                                # a film that was not made: the later stage works without it
        return None


def kept_pictures(source: str) -> list:
    """The picture cupboard (almaari): ``library.json`` in the from-run folder lists kept pictures, each with an id, its
    scale, what it shows, its labelled places and its file under ``library/`` in the same folder."""
    found = maybe_json(source, "library.json") if source else None
    out = []
    for e in (found or {}).get("pictures") or [] if isinstance(found, dict) else []:
        file = str(e.get("file") or "") if isinstance(e, dict) else ""
        if e.get("id") and file.startswith("library/") and ".." not in file and file.endswith((".png", ".jpg", ".webp")):
            out.append({"id": str(e["id"]), "type": str(e.get("type") or "cutaway"), "scale": str(e.get("scale") or ""),
                        "shows": str(e.get("shows") or ""), "places": [p for p in e.get("places") or [] if isinstance(p, dict)][:8],
                        "file": file, "set": str(e.get("set") or "")})
    return out


def cupboard(args) -> list:
    """The pictures a film may take again: the cupboard named by the job (``--library``) first, then any cupboard kept in
    the from-run folder; one id once. Navin, 24 November 2026: the first 11.6.3b film's real dam "almari mein bhi thi
    hamare paas", yet the remake drew a new one, because the cupboard lived only beside the script run it came from."""
    out, seen = [], set()
    for source in (getattr(args, "library", "") or "", args.from_run):
        for entry in kept_pictures(source) if source else []:
            if entry["id"] not in seen:
                seen.add(entry["id"])
                out.append(dict(entry, source=source))
    return out


def draw(client, prompt: str, target, reference=None):
    """The image service's picture for ``prompt``, asked up to IMAGE_TRIES times; the last failure when none came.
    ``reference``: a picture the new one edits (a state of the same picture)."""
    for attempt in range(IMAGE_TRIES):
        try:
            if reference is not None:
                try:
                    return client.generate_image(prompt, target, reference=reference)
                except TypeError:                # an image service that cannot edit draws the picture afresh
                    pass
            return client.generate_image(prompt, target)
        except Exception:
            if attempt == IMAGE_TRIES - 1:
                raise


def image_uri(path, width: int = 1600) -> str:
    """The picture as a WebP data URI, at most ``width`` px wide (the film is one file that works offline)."""
    import base64
    import io
    from PIL import Image
    image = Image.open(path if not isinstance(path, (bytes, bytearray)) else io.BytesIO(path)).convert("RGB")
    if image.width > width:
        image = image.resize((width, round(image.height * width / image.width)))
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", quality=82)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


_SOUNDS = {}


def story_tweens(stepped_paths: dict, out: Path, python: str = "", n: int = 12) -> dict:
    """{shot id: [[in-between frame data URI, ...] per step]} for the stories told in photo frames (tools/film_tween.py,
    FILM, in the parts environment); {} when it cannot run, and the frames cross-fade as before."""
    import subprocess
    done = {}
    for sid, frames in stepped_paths.items():
        frames = [str(f) for f in frames]
        if len(frames) < 2:
            continue
        try:
            made = json.loads(subprocess.run([python or sys.executable, str(Path(__file__).with_name("film_tween.py")),
                                              str(out / sid), str(n)] + frames, capture_output=True, text=True, check=True,
                                             timeout=7200).stdout.strip().splitlines()[-1])
        except Exception:
            continue
        done[sid] = [[image_uri(Path(f), 960) for f in made.get(f"{a}|{b}") or []] for a, b in zip(frames, frames[1:])]
    return done


def scene_clips(film: dict, seconds: dict, out: Path, three: str, python: str = "", fps: int = 12) -> tuple:
    """Render every shot's 3D scene (visual.scene3d) line by line (tools/film_3d.py): ({(shot id, k): {frames, fps,
    overlay}}, {shot id: first frame path for the shot's picture}); ({}, {}) when it cannot run."""
    import subprocess
    from bie.brain import studio_film
    segments = []
    for shot in film.get("shots") or []:
        if str((shot.get("visual") or {}).get("scene3d") or "").strip():
            mine = {k: v for (sid, k), v in seconds.items() if sid == shot.get("id")}
            segments += [dict(seg, shot=shot.get("id")) for seg in studio_film.scene_segments(shot, mine, fps=fps)]
    if not segments:
        return {}, {}
    spec = out / "scene3d.json"
    out.mkdir(parents=True, exist_ok=True)
    text = json.dumps({"three": three, "segments": segments}, sort_keys=True)
    kept = out / "scene3d.done.json"            # the same scenes as the last render: its frames are used again
    try:
        done = json.loads(kept.read_text(encoding="utf-8")) if kept.exists() else {}
    except ValueError:
        done = {}
    if done.get("spec") == text and all(Path(f).exists() for fs in done.get("made", {}).values() for f in fs):
        made = done["made"]
    else:
        spec.write_text(text, encoding="utf-8")
        try:
            made = json.loads(subprocess.run([python or sys.executable, str(Path(__file__).with_name("film_3d.py")), str(spec),
                                              str(out)], capture_output=True, text=True, check=True,
                                             timeout=7200).stdout.strip().splitlines()[-1])
        except Exception:
            return {}, {}
        kept.write_text(json.dumps({"spec": text, "made": made}), encoding="utf-8")
    clips, firsts = {}, {}
    for seg in segments:
        files = made.get(seg["id"]) or []
        if not files:
            continue
        clips[(seg["shot"], seg["k"])] = {"frames": [image_uri(Path(f), 960) if not seg["overlay"] else _alpha_uri(Path(f))
                                                     for f in files], "fps": seg["fps"], "overlay": seg["overlay"]}
        if not seg["overlay"]:
            firsts.setdefault(seg["shot"], Path(files[0]))
    return clips, firsts


def _alpha_uri(path: Path) -> str:
    """A frame with transparency as a WebP data URI (an overlay: a 3D person over a photo)."""
    import base64
    return "data:image/webp;base64," + base64.b64encode(Path(path).read_bytes()).decode("ascii")


def depth_maps(paths: dict, states: dict, out: Path, python: str = "") -> dict:
    """{shot id: [depth map data URI per frame]} for the photos of a film (tools/film_depth.py, run with the parts
    environment's Python); {} when it cannot run, and the film plays without its 2.5D camera."""
    import subprocess
    wanted = {sid: [Path(p) for p in (states.get(sid) or [paths[sid]])] for sid in paths}
    files = sorted({str(p) for ps in wanted.values() for p in ps})
    if not files:
        return {}
    try:
        done = json.loads(subprocess.run([python or sys.executable, str(Path(__file__).with_name("film_depth.py")), str(out)] + files,
                                         capture_output=True, text=True, check=True, timeout=1800).stdout.strip().splitlines()[-1])
    except Exception:
        return {}
    return {sid: [image_uri(Path(done[str(p)]), 480) for p in ps if str(p) in done] for sid, ps in wanted.items()}


def film_sounds() -> dict | None:
    """The film's sounds and music for the player, made once per run (bie.brain.film_sound); None without ffmpeg."""
    if "made" not in _SOUNDS:
        try:
            from bie.brain import film_sound
            _SOUNDS["made"] = film_sound.player_sounds()
        except Exception:
            _SOUNDS["made"] = None
    return _SOUNDS["made"]


def turned_picture(path, target, colours=None) -> Path:
    """The picture turned a quarter round clockwise and laid on a 16:9 frame of the same height (Navin's dream film, 2
    December 2026: the membrane stands up like a dam wall, its lumen on the left, the stroma on the right). The empty
    sides are filled with the colours of the picture's own bottom (now left) and top (now right) edges, fading in, so the
    lumen and the stroma go on to the frame's edges. The same proteins as in the picture lying down: one picture, turned
    (rule D8)."""
    from PIL import Image, ImageFilter
    image = Image.open(path).convert("RGB")
    upright = image.transpose(Image.Transpose.ROTATE_270)          # clockwise: the top goes right, the bottom left
    height = image.height
    width = round(height * 16 / 9)
    if upright.height != height:
        upright = upright.resize((round(upright.width * height / upright.height), height))
    left_colour = colours[0] if colours else _edge_colour(upright, "left")
    right_colour = colours[1] if colours else _edge_colour(upright, "right")
    frame = Image.new("RGB", (width, height), left_colour)
    x0 = (width - upright.width) // 2
    middle = x0 + upright.width // 2                               # behind each faded edge, its own side's colour
    frame.paste(Image.new("RGB", (width - middle, height), right_colour), (middle, 0))
    # soften the joins: the turned picture's edges fade into the filled sides
    mask = Image.new("L", upright.size, 255)
    edge = max(8, upright.width // 5)
    for i in range(edge):
        v = round(255 * i / edge)
        for x in (i, upright.width - 1 - i):
            mask.paste(v, (x, 0, x + 1, upright.height))
    frame.paste(upright, (x0, 0), mask.filter(ImageFilter.GaussianBlur(2)))
    target = Path(target)
    frame.save(target)
    return target


def _edge_colour(image, side: str) -> tuple:
    """The median colour of a picture's left or right strip (5 % of its width)."""
    from PIL import ImageStat
    w = max(1, image.width // 50)
    box = (0, 0, w, image.height) if side == "left" else (image.width - w, 0, image.width, image.height)
    return tuple(int(v) for v in ImageStat.Stat(image.crop(box)).median)


def naksha(args, client, model, out: Path, summary: dict):
    """Stage ``naksha`` (Navin, 21 November 2026): from Section 1's chapter map (``from_run``: an understand run) BIE
    writes the chapter file and asks for the two naksha, shape A (films by student question inside each heading) and
    shape B (one heading, one film), each checked by code; their films become this run's questions (a01..., b01...)."""
    from bie.brain import chapter_file, studio_naksha
    chapter = read_json(args.from_run, "chapter_map.json")
    course = dict(chapter.get("course") or {})
    for pair in filter(None, (part.strip() for part in (args.course or "").split(";"))):
        if "=" in pair:
            key, value = pair.split("=", 1)
            course[key.strip()] = value.strip()
    (out / "chapter_map.json").write_text(json.dumps(chapter, ensure_ascii=False), encoding="utf-8")   # for the script stage
    (out / "CHAPTER.md").write_text(chapter_file.markdown(chapter), encoding="utf-8")
    (out / "SAMAJH.html").write_text(chapter_file.html(chapter), encoding="utf-8")
    (out / "chapter_file.json").write_text(json.dumps(chapter_file.build(chapter), ensure_ascii=False, indent=1), encoding="utf-8")
    records, usage = [], {"input_tokens": 0, "output_tokens": 0}
    for shape in studio_naksha.SHAPES:
        record = studio_naksha.plan(client, model, chapter, shape, course=course, language=args.language,
                                    max_rounds=args.max_rounds)
        records.append(record)
        for key in usage:
            usage[key] += record["usage"].get(key, 0)
    (out / "naksha.json").write_text(studio_naksha.dump({r["shape"]: r["answer"] for r in records}), encoding="utf-8")
    (out / "record.json").write_text(studio_naksha.dump(records), encoding="utf-8")
    questions = [q for r in records if isinstance(r.get("answer"), dict) for q in studio_naksha.questions(chapter, r["answer"])]
    plan = {"chapter_title": (chapter.get("map") or {}).get("chapter_title") or course.get("title", ""), "naksha": True,
            "questions": questions}
    (out / "questions.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "NAKSHA.md").write_text(studio_naksha.markdown(chapter, records), encoding="utf-8")
    (out / "NAKSHA.html").write_text(studio_naksha.html(chapter, records), encoding="utf-8")
    left = [p for r in records for p in r["problems"]]
    summary.update(status="ok" if not left else "needs_fix", usage=usage, model=model,
                   shapes={r["shape"]: {"films": len((r.get("answer") or {}).get("films") or []), "rounds": len(r["rounds"]),
                                        "problems": r["problems"][:10],
                                        "minutes": sum(f.get("minutes") or 0 for f in (r.get("answer") or {}).get("films") or [])}
                           for r in records},
                   coverable=len(studio_naksha.coverable(chapter)))


def script(args, client, model, out: Path, summary: dict):
    """Stage ``script`` (Navin, 22 November 2026: "poore chapter ki ek script, phir video ke tukde"): from a naksha run (its
    ``chapter_map.json`` and, as ideas, its ``naksha.json``) or an understand run, the whole chapter's script, heading by
    heading, each heading checked by code before the next; saved after every heading so a stopped run keeps its work."""
    from bie.brain import studio_script
    # one heading written again (Navin, 25 November 2026): from_run is the earlier script run whose other headings stay,
    # chapter_map the naksha run it was written from, videos the headings to write again ("h11-6-3")
    only = [v.strip() for v in (args.videos or "").split(",") if v.strip()]
    chapter_run = getattr(args, "chapter_map", "") or ""
    base = chapter_run if only and chapter_run else args.from_run
    chapter = read_json(base, "chapter_map.json")
    plans = maybe_json(base, "naksha.json")
    earlier = None
    if only:
        old = maybe_json(args.from_run, "script.json") if chapter_run else None
        if not isinstance(old, dict) or not old.get("parts"):
            raise SystemExit("script with videos: from_run is the earlier script run (its script.json) and chapter_map the "
                             "naksha run it was written from")
        earlier = old["parts"]
    course = dict(chapter.get("course") or {})
    for pair in filter(None, (part.strip() for part in (args.course or "").split(";"))):
        if "=" in pair:
            key, value = pair.split("=", 1)
            course[key.strip()] = value.strip()

    (out / "chapter_map.json").write_text(json.dumps(chapter, ensure_ascii=False), encoding="utf-8")   # for the films
    if isinstance(plans, dict):
        (out / "naksha.json").write_text(json.dumps(plans, ensure_ascii=False), encoding="utf-8")

    def save(record):
        (out / "script.json").write_text(studio_script.dump({"chapter_title": (chapter.get("map") or {}).get("chapter_title", ""),
                                                             "parts": record["parts"]}), encoding="utf-8")
        (out / "record.json").write_text(studio_script.dump({"rounds": record["rounds"], "problems": record["problems"],
                                                             "usage": record["usage"]}), encoding="utf-8")
        (out / "SCRIPT.md").write_text(studio_script.markdown(chapter, record), encoding="utf-8")
        (out / "SCRIPT.html").write_text(studio_script.html(chapter, record), encoding="utf-8")

    record = studio_script.write(client, model, chapter, course=course, naksha=plans if isinstance(plans, dict) else None,
                                 language=args.language, max_rounds=args.max_rounds, on_part=save, only=only or None,
                                 earlier=earlier)
    save(record)
    if only:
        summary["rewritten"] = only
    summary.update(status="ok" if not record["problems"] else "needs_fix", usage=record["usage"], model=model,
                   script=studio_script.counts(chapter, record["parts"]),
                   rounds={r["section"] or "opening": len(r["rounds"]) for r in record["rounds"]},
                   problems={k: v[:5] for k, v in record["problems"].items()})


PARTS_WORKER = ROOT / "tools" / "picture_parts_worker.py"
PARTS_TIMEOUT = 900
# LaMa's runtime in the cutting environment (the review of 1 December 2026, task A4): onnxruntime (MIT) added to the voice
# environment once, beside its pins, without rebuilding it; its model is checked by sha256 in picture_parts.LamaFiller.
PARTS_EXTRAS = ("onnxruntime==1.20.1",)


def env_root(python: str) -> Path:
    """The environment a python belongs to: the folder above its ``bin``. The link is not followed: a venv's python is a
    link to the system's (cf1 on 2 December 2026: following it put the marker in /usr and stopped the film after 63
    minutes of the maker's work)."""
    import os
    return Path(os.path.abspath(python)).parent.parent


def ensure_parts_extras(python: str, run=None) -> dict:
    """``PARTS_EXTRAS`` in the cutting environment, installed once (a marker beside the python); a failed install leaves
    the old fill and is reported, never stops the film."""
    import subprocess
    marker = env_root(python) / ".bie-parts-extras"
    want = json.dumps(list(PARTS_EXTRAS))
    try:
        if marker.exists() and marker.read_text(encoding="utf-8") == want:
            return {"installed": False}
    except OSError:
        pass
    try:
        (run or subprocess.run)([python, "-m", "pip", "install", "-q", *PARTS_EXTRAS], check=True, timeout=1200)
    except Exception as exc:
        return {"installed": False, "error": f"{type(exc).__name__}: {str(exc)[:120]}"}
    try:
        marker.write_text(want, encoding="utf-8")
    except OSError as exc:                               # installed, only not marked: the next film installs again
        return {"installed": True, "marker": f"{type(exc).__name__}: {str(exc)[:120]}"}
    return {"installed": True}


def parts_env() -> dict:
    """The environment the parts' models run in: their own Hugging Face cache (``$BIE_HOME/parts-models``, where the
    cutter's SAM 2.1 lives), read by the parts worker and by the eyes (``bie.brain.aankh.sam_cutter``; job k15: the eyes
    looked in the default cache, found no SAM and grew every area)."""
    import os
    return dict(os.environ, HF_HOME=str(Path(os.environ.get("BIE_HOME") or "/var/lib/bie") / "parts-models"),
                HF_HUB_DISABLE_TELEMETRY="1")


def parts_python():
    """The python that can cut parts: BIE_PARTS_PYTHON, else the studio machine's voice environment (torch and
    transformers at tools/vm_voice.py's pinned versions; the first voice job made it). None when neither is here: the film
    then plays uncut and its report says so; it never installs torch by itself."""
    import os
    named = os.environ.get("BIE_PARTS_PYTHON")
    if named:
        return named if Path(named).exists() else None
    python = Path(os.environ.get("BIE_HOME") or "/var/lib/bie") / "voice-venv" / "bin" / "python"
    return str(python) if python.exists() else None


def layer_uri(path, scale: float = 1.0) -> str:
    """A cut part as a data URI that keeps its transparency (WEBP with alpha), at the scale its picture is shown."""
    import base64
    import io
    from PIL import Image
    image = Image.open(path).convert("RGBA")
    if scale < 1:
        image = image.resize((max(1, round(image.width * scale)), max(1, round(image.height * scale))))
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", quality=85)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def image_width(path, default: int = 1600) -> int:
    """A picture's width, the file closed after reading it."""
    if not path:
        return default
    from PIL import Image
    with Image.open(path) as image:
        return image.width


BENDS = ("open", "tight", "grab", "loose")


def bend_of(path, box, toward, scale: float = 1.0) -> dict | None:
    """A part that opens or closes, drawn bending about its hinge (bie/brain/part_bend.py); None when it has no clear
    hinge or could not be drawn (the part keeps its stiff jaw)."""
    from bie.brain import part_bend
    try:
        return part_bend.bend_layer(path, box, toward, scale)
    except Exception:                                   # a part that cannot be drawn bending still plays
        return None


def spin_of(path, scale: float = 1.0, seen: str = "") -> dict | None:
    """A spinning part seen from the side, drawn turning (bie/brain/part_spin.py); None for a wheel facing us (the player
    turns it in the picture's plane) or if the frames could not be drawn (the part keeps its old way). ``seen``: the
    director's "side" or "front" for the part, else the view is guessed from its pixels."""
    from bie.brain import part_spin
    try:
        return part_spin.spin_layer(path, scale, seen=seen)
    except Exception:                                   # a part that cannot be drawn turning still plays
        return None


def apply_plates(plates: dict, images: dict, stepped: dict) -> None:
    """Each plate (the picture with its moving parts taken out and filled) takes its picture's place: a shot's own
    picture, or the n-th state picture of a story told in frames ("<shot id>~<n>")."""
    for key, path in plates.items():
        sid, _, state = str(key).partition("~")
        if state.isdigit() and sid in stepped and int(state) < len(stepped[sid]):
            stepped[sid][int(state)] = image_uri(path)
        elif not state:
            images[sid] = image_uri(path)
            if sid in stepped and stepped[sid]:
                stepped[sid][0] = images[sid]


def patch_plates(film: dict, plates: dict, layers: dict, folder: Path) -> dict:
    """A big part on grass, sky or a wall leaves a smear where the filler guessed what lay behind it (the dream film's
    slope: a ghost of the hands stayed when they pushed the ball up). A part whose ``fill_from`` names an offset [dx, dy]
    (percent of the picture) has the place under it copied from that clean place of the same plate instead, its edge
    feathered. Returns the plates, the patched ones as new files."""
    import base64
    import io
    from PIL import Image, ImageFilter
    offsets = {}
    for shot in film.get("shots") or []:
        for part in (shot.get("visual") or {}).get("parts") or []:
            off = part.get("fill_from") if isinstance(part, dict) else None
            if isinstance(off, list) and len(off) == 2 and any(off):
                offsets[(shot.get("id"), part.get("id"))] = (float(off[0]), float(off[1]))
    out = dict(plates)
    for key, path in plates.items():
        sid, _, state = str(key).partition("~")
        mine = [l for l in (layers.get(sid) or []) if (sid, l.get("id")) in offsets
                and int(l.get("state") or 0) == (int(state) if state.isdigit() else 0)]
        if not mine:
            continue
        plate = Image.open(path).convert("RGB")
        W, H = plate.size
        for layer in mine:
            dx, dy = offsets[(sid, layer["id"])]
            cut = Image.open(io.BytesIO(base64.b64decode(str(layer["img"]).split(",", 1)[1]))).convert("RGBA")
            b = layer["box"]
            box = (round(b[0] / 100 * W), round(b[1] / 100 * H), round(b[2] / 100 * W), round(b[3] / 100 * H))
            mask = Image.new("L", (W, H), 0)
            mask.paste(cut.split()[3].resize((max(1, box[2] - box[0]), max(1, box[3] - box[1]))), box[:2])
            mask = mask.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(9))
            shifted = plate.transform((W, H), Image.Transform.AFFINE, (1, 0, dx / 100 * W, 0, 1, dy / 100 * H),
                                      resample=Image.Resampling.BILINEAR)
            plate = Image.composite(shifted, plate, mask)
        target = Path(folder) / f"{key}-patched.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        plate.save(target)
        out[key] = target
    return out


def cut_parts(film: dict, placed: dict, paths: dict, folder: Path, *, python=None, run=None, extras=None, states=None):
    """Cut every acted part of the film's pictures (bie/brain/picture_parts.py, in the voice environment, the model loaded
    once per film). Returns ({shot id: [{id, img, box, centre}]}, {shot id: plate path}, report); a part that was not
    found or not cut cleanly is named in the report's problems and plays uncut. A part of a state (``state`` n > 0, a
    frame of a story told in pictures) is cut from that state's picture (``states``: {shot id: [picture paths]}); its
    layer carries the state, and the plate of that frame is keyed "<shot id>~<n>"."""
    import os
    import subprocess
    from PIL import Image
    from bie.brain import studio_film
    report = {"wanted": 0, "cut": 0, "problems": [], "stops": [], "parts": {}, "reused": {}}
    shots, first, again = [], {}, {}
    for shot in film.get("shots") or []:
        sid = shot.get("id")
        acted = studio_film.acted_parts(shot)
        if not acted:
            continue
        report["wanted"] += len(acted)
        wanted = studio_film.part_requests(shot, (placed.get(sid) or {}).get("parts") or {})
        missing = [p.get("id") for p in acted if p.get("id") not in {w["id"] for w in wanted}]
        if missing:
            report["problems"].append(f"{sid}: parts not found in the picture: {', '.join(map(str, missing))}")
        frames = (states or {}).get(sid) or []
        for state in sorted({int(w.get("state") or 0) for w in wanted}):
            image = paths.get(sid) if state == 0 else (frames[state] if state < len(frames) else None)
            mine = [w for w in wanted if int(w.get("state") or 0) == state]
            if not image:
                report["problems"].append(f"{sid}: parts of state {state} not cut (no picture of that state)")
                continue
            # I2 (Navin, 29 November 2026): the same picture again with the same parts is cut once and its cuts reused
            import hashlib
            row_id = sid if state == 0 else f"{sid}~{state}"
            key = (hashlib.sha1(Path(image).read_bytes()).hexdigest(), tuple(sorted((w["id"], bool(w["moves"])) for w in mine)))
            if key in first:
                again[row_id] = first[key]
                continue
            first[key] = row_id
            shots.append({"id": row_id, "image": str(image), "parts": mine})
    if not shots:
        return {}, {}, report
    own = python is None                              # the machine's own cutting environment: LaMa's runtime is added once
    python = python or parts_python()
    if not python:
        report["problems"].append("parts not cut: the cutting environment (torch and transformers) is not on this machine")
        return {}, {}, report
    if own or extras:
        got = (extras or ensure_parts_extras)(python)
        if got.get("error"):
            report["problems"].append(f"LaMa not installed ({got['error']}); plates use the old fill")
    folder.mkdir(parents=True, exist_ok=True)
    request, result_path = folder / "request.json", folder / "result.json"
    request.write_text(json.dumps({"threads": os.cpu_count(), "out": str(folder), "shots": shots}, indent=1), encoding="utf-8")
    env = parts_env()
    try:
        (run or subprocess.run)([python, "-B", str(PARTS_WORKER), "--request", str(request), "--result", str(result_path)],
                                env=env, timeout=PARTS_TIMEOUT, check=False)
    except subprocess.TimeoutExpired:
        pass
    result = json.loads(result_path.read_text(encoding="utf-8")) if result_path.exists() else {"error": "the cutter wrote no result"}
    if result.get("error"):
        report["problems"].append(f"parts not cut: {str(result['error'])[:160]}")
    report["fill"] = result.get("fill")
    layers, plates = {}, {}
    spinning = {(shot.get("id"), a.get("part")) for shot in film.get("shots") or [] for s in shot.get("sentences") or []
                for a in s.get("acts") or [] if a.get("do") == "spin"}
    seen = {(shot.get("id"), part.get("id")): str(part.get("seen") or "") for shot in film.get("shots") or []
            for part in (shot.get("visual") or {}).get("parts") or [] if isinstance(part, dict)}
    # E2 (Navin, 28 November 2026): a part that opens or closes bends its own pixels about its hinge (bie/brain/part_bend.py)
    bending = {}
    for shot in film.get("shots") or []:
        for s in shot.get("sentences") or []:
            for a in s.get("acts") or []:
                if a.get("do") in BENDS and len(a.get("toward") or []) == 2:
                    bending.setdefault((shot.get("id"), a.get("part")), list(a["toward"]))
    for row in result.get("shots") or []:
        row_id = row.get("id")
        sid, _, state = str(row_id).partition("~")      # a state's parts come back as "<shot id>~<n>"
        state = int(state) if state.isdigit() else 0
        if row.get("error"):
            report["problems"].append(f"{row_id}: parts not cut ({str(row['error'])[:120]})")
            continue
        width = image_width(paths.get(sid))
        scale = min(1.0, 1600 / max(1, width))
        for got in row.get("layers") or []:
            report["parts"][f"{sid}.{got.get('id')}"] = {k: got.get(k) for k in ("area", "score", "box", "problems")}
            if any("speck" in str(p) for p in got.get("problems") or []):
                # E2 (Navin, 28 November 2026): a part the size of a speck cannot be seen moving (11.6.2a s6, the bond at
                # 0.03 % of the picture), so the film stops on it rather than playing a move nobody sees
                report["stops"].append(f"{sid}: part {got.get('id')} is a speck in its picture "
                                       f"({'; '.join(got['problems'])}); the film is not ready (rule E2)")
            elif got.get("problems"):
                report["problems"].append(f"{sid}: part {got.get('id')} not cut cleanly ({'; '.join(got['problems'])})")
            elif got.get("file") and Path(got["file"]).exists():
                layer = {"id": got["id"], "img": layer_uri(got["file"], scale), "box": got["box"], "centre": got.get("centre"),
                         **({"state": state} if state else {})}
                if (sid, got["id"]) in spinning:
                    spin = spin_of(got["file"], scale, seen.get((sid, got["id"]), ""))
                    if spin:
                        layer["spin"] = spin
                    report["parts"][f"{sid}.{got['id']}"]["turns"] = spin["axis"] if spin else "facing"
                elif (sid, got["id"]) in bending:
                    bend = bend_of(got["file"], got["box"], bending[(sid, got["id"])], scale)
                    if bend:
                        layer["bend"] = bend
                    report["parts"][f"{sid}.{got['id']}"]["bends"] = bool(bend)
                layers.setdefault(sid, []).append(layer)
                report["cut"] += 1
        if row.get("plate") and Path(row["plate"]).exists():
            plates[row_id] = Path(row["plate"])
    for row_id, source in again.items():                # the same picture again: its cuts, not a second cutting
        sid = row_id.partition("~")[0]
        if source.partition("~")[0] in layers and row_id == sid:
            layers[sid] = copy.deepcopy(layers[source])
            report["cut"] += len(layers[sid])
        if source in plates:
            plates[row_id] = plates[source]
        for name, row in list(report["parts"].items()):
            if name.startswith(f"{source}."):
                report["parts"][f"{sid}.{name.split('.', 1)[1]}"] = dict(row)
        report["reused"][row_id] = source
    return layers, plates, report


def recolour(client, model, shot: dict, before: dict, nxt, saved: Path, look: str, style, placed: dict):
    """Draw a picture once more when it paints a part in another colour than the film gave it (r4 of 11.6.3b, 24
    November 2026: CF₀ amber in the film, blue in one picture). The redraw is placed afresh from the shot as it was
    before placement, and kept only when fewer parts are wrongly coloured; else the first picture stays and the
    report names the colour. Returns (picture, placement, problems, usage, drawn)."""
    from bie.brain import picture_colours, studio_film
    wrong = picture_colours.colour_problems(shot, saved, look)
    if not wrong:
        return saved, placed, [], {}, 0
    again = saved.with_name(f"{saved.stem}-rang.png")
    try:
        done = client.generate_image(studio_film.image_prompt(before, look, style) + picture_colours.recolour_note(wrong),
                                     again)
        again = again.with_name(done["file"]) if isinstance(done, dict) and done.get("file") else again
        if not again.exists():
            raise FileNotFoundError(again.name)
        trial = copy.deepcopy(before)
        placed_again = studio_film.place(client, model, trial, nxt, vision_part(again))
        left = picture_colours.colour_problems(trial, again, look)
    except Exception as exc:                 # the first picture stays; the report says the redraw failed
        return saved, placed, [p["text"] + f" (the redraw failed: {str(exc)[:80]})" for p in wrong], {}, 1
    usage = placed_again.get("usage") or {}
    if len(left) < len(wrong):
        shot.clear()
        shot.update(trial)
        return again, placed_again, [p["text"].replace("is drawn again", "was drawn again and kept") for p in left], usage, 1
    return saved, placed, [p["text"].replace("is drawn again with its colours written out",
                                             "was drawn again but the redraw was no better, so the first stays")
                           for p in wrong], usage, 1


def speck_parts(report: dict) -> dict:
    """{shot id: [part ids]} of the parts the cutter found the size of a speck (rule E2), from cut_parts' report."""
    out = {}
    for name, row in (report.get("parts") or {}).items():
        if "." in name and any("speck" in str(p) for p in (row or {}).get("problems") or []):
            sid, part = name.split(".", 1)
            out.setdefault(sid, []).append(part)
    return out


def enlarge(client, model, shot: dict, before: dict, nxt, saved: Path, ids: list, look: str, style, earlier=()):
    """Draw a shot's picture once more with the parts that came out the size of a speck drawn large (rule E2), and place
    it afresh from the shot as it was before placement. Returns ((picture, placement) or None, usage, why it failed)."""
    from bie.brain import studio_film
    named = [p for p in (before.get("visual") or {}).get("parts") or [] if isinstance(p, dict) and p.get("id") in ids]
    names = ", ".join(str(p.get("name") or p.get("id")) + (f" ({p['looks']})" if p.get("looks") else "") for p in named) \
        or ", ".join(ids)
    note = (f" IMPORTANT: {names} must be drawn large, near the front and plainly visible, filling at least about a "
            "tenth of the picture: it moves in this shot, and a tiny one cannot be seen moving.")
    again = saved.with_name(f"{saved.stem}-bada.png")
    try:
        done = client.generate_image(studio_film.image_prompt(before, look, style) + note, again)
        again = again.with_name(done["file"]) if isinstance(done, dict) and done.get("file") else again
        if not again.exists():
            raise FileNotFoundError(again.name)
        trial = copy.deepcopy(before)
        placed = studio_film.place(client, model, trial, nxt, vision_part(again), earlier)
    except Exception as exc:                 # the first picture stays; the stop says the redraw failed
        return None, {}, f"the redraw with it large failed: {str(exc)[:80]}"
    shot.clear()
    shot.update(trial)
    return (again, placed), placed.get("usage") or {}, ""


def hearer():
    """faster-whisper's small model as the listener (``uchharan.listen``), or None when this machine has none."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return None
    model = WhisperModel("small", device="cpu", compute_type="int8")

    def hear(path):
        segments, _ = model.transcribe(str(path), language="hi", beam_size=5)
        return " ".join(s.text.strip() for s in segments)
    return hear


def said_words(client, model, film: dict, args, voice, state: dict, usage: dict, out: Path, *, hear=None) -> None:
    """Voice step 2 (Navin, 30 November 2026: clear Hindi and English words, Indian accent, and no hour of list work per
    chapter): the film's English and science words that BIE's list lacks are spelled by the maker once, heard by the
    listener when this machine has one, and kept for the whole run (``films/uchharan.json``); the voice then says them
    the chapter's way, in Roman lines and in the Devanagari voice lines (``uchharan.respell``)."""
    import tempfile
    from bie.brain import uchharan
    romans = [s.get("roman") or "" for shot in film.get("shots") or [] for s in shot.get("sentences") or []]
    new = [w for w in uchharan.terms(romans) if w.lower() not in {k.lower() for k in state["words"]}]
    if new:
        try:
            reply = client.chat(model=model, messages=uchharan.messages(new, getattr(args, "course", "")), schema=uchharan.SCHEMA)
            for key in usage:
                usage[key] += int((reply.get("usage") or {}).get(key) or 0)
            table = uchharan.parse(reply.get("content", ""), new)
        except Exception as exc:                        # the film is voiced with BIE's own list; the record says so
            table = {}
            state.setdefault("problems", []).append(f"spellings not written ({str(exc)[:100]})")
        if table:
            if state["listener"] is None:
                state["listener"] = hear or hearer() or False
            if state["listener"]:
                folder = Path(tempfile.mkdtemp(prefix="bie-uchharan-"))

                def say(text, folder=folder):
                    import wave
                    import numpy as np
                    samples, rate = voice.render(text)
                    path = folder / f"w{len(list(folder.iterdir()))}.wav"
                    with wave.open(str(path), "wb") as out_wav:     # the standard library: no soundfile needed
                        out_wav.setnchannels(1)
                        out_wav.setsampwidth(2)
                        out_wav.setframerate(int(rate))
                        out_wav.writeframes((np.clip(np.asarray(samples, dtype="float32"), -1, 1) * 32767).astype("<i2").tobytes())
                    return path
                try:
                    state["heard"].update(uchharan.listen(table, say, state["listener"]))
                except Exception as exc:                # unheard, the maker's best spelling is used
                    state.setdefault("problems", []).append(f"spellings not heard ({str(exc)[:100]})")
            state["words"].update(table)
    state["choice"] = uchharan.chosen(state["words"], state["heard"])
    engine = getattr(voice, "engine", None)
    if engine is not None and isinstance(getattr(engine, "words", None), dict):
        engine.words.update(uchharan.words_for_voice(state["choice"]))
    (out / "films").mkdir(exist_ok=True)
    (out / "films" / "uchharan.json").write_text(json.dumps(
        {"words": state["words"], "heard": state["heard"], "listener": bool(state["listener"]),
         "problems": state.get("problems", [])}, ensure_ascii=False, indent=1), encoding="utf-8")


def golden_plan(source: str) -> dict:
    """Navin's golden screen plan (1 December 2026: "in 6 shots par aapki raaye aur mere comments aur pichhle message ka mera
    vision milake golden output banwao"): {"brief", "look", "parts": {film id: {line number: what the screen shows}}}."""
    if not source:
        return {}
    if source.startswith("https://"):
        import urllib.request
        with urllib.request.urlopen(urllib.request.Request(source, headers={"user-agent": "bie-studio/1"}), timeout=120) as r:
            return json.loads(r.read(4 * 1024 * 1024).decode("utf-8"))
    return json.loads(Path(source).read_text(encoding="utf-8"))


def with_golden_plan(questions: list, source: str) -> list:
    """Each planned film's lines carry their GOLDEN PLAN in the line's note (the director follows a NOTE), and the film
    carries the plan's brief and colours (``question["golden"]``: the checks that stopped good showing are off for it)."""
    plan = golden_plan(source)
    parts = plan.get("parts") or {}
    out = []
    for q in questions:
        notes = parts.get(q.get("id")) or {}
        if notes:
            q = dict(q, golden={"brief": plan.get("brief") or "", "look": plan.get("look") or ""})
            q["teacher_lines"] = [dict(line, note=" · ".join(x for x in (str(line.get("note") or "").strip(),
                                                                             "GOLDEN PLAN: " + str(notes[str(n)]).strip()
                                                                             if str(notes.get(str(n)) or "").strip() else "") if x))
                                  for n, line in enumerate(q.get("teacher_lines") or [], 1)]
        out.append(q)
    return out


def scenes(args, client, model, pages, out: Path, summary: dict):
    """The scene planner (bie/brain/dikhana.py): each wanted film's screen, line by line, with a way of showing from BIE's
    book of ways, checked by code and mended by the maker; ``plan.json`` is the films stage's ``--plan``."""
    from bie.brain import dikhana
    _, questions = film_list(args, pages)
    folder = out / "scenes"
    folder.mkdir(parents=True, exist_ok=True)
    usage, rows, merged = {"input_tokens": 0, "output_tokens": 0}, [], {"about": "", "brief": "", "look": "", "parts": {}}
    for q in questions:
        texts = [str(x.get("roman") or "") for x in q.get("teacher_lines") or []]
        title = (q.get("heading") or {}).get("title") or q.get("question") or q["id"]
        convo, plan, found, rounds = dikhana.messages(texts, title, args.course), {}, ["no answer"], 0
        for rounds in range(1, args.max_rounds + 1):
            reply = client.chat(model=model, messages=convo, schema=dikhana.schema())
            for key in usage:
                usage[key] += int((reply.get("usage") or {}).get(key) or 0)
            try:
                plan = dikhana.parse(reply.get("content", ""))
                found = dikhana.problems(plan, len(texts), texts)
            except ValueError as exc:
                plan, found = {}, [f"the answer is not JSON ({str(exc)[:80]})"]
            if not found:
                break
            convo = convo + [{"role": "assistant", "content": reply.get("content", "")},
                             {"role": "user", "content": dikhana.PROBLEMS_PROMPT + "\n- ".join(found)}]
        (folder / f"{q['id']}.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
        (folder / f"{q['id']}.md").write_text(dikhana.page(plan, texts, title), encoding="utf-8")
        if plan:
            one = dikhana.to_plan(plan, q["id"], texts)
            merged["parts"].update(one["parts"])
            merged["brief"] = (merged["brief"] + "\n" + one["brief"]).strip()
            merged["look"] = merged["look"] or one["look"]
            merged["about"] = one["about"]
        rows.append({"qid": q["id"], "lines": len(texts), "shots": len(plan.get("shots") or []), "rounds": rounds,
                     "problems": found, "ways": sorted({str(r.get("way")) for r in plan.get("lines") or []})})
    (out / "plan.json").write_text(json.dumps(merged, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "SCENES.md").write_text("# Scene plans\n\n" + "\n".join(
        f"- **{r['qid']}** · {r['lines']} lines · {r['shots']} shots · rounds {r['rounds']} · ways {', '.join(r['ways'])}"
        + (f" · kamiyan: {len(r['problems'])}" if r["problems"] else "") for r in rows) + "\n", encoding="utf-8")
    summary.update(scenes=rows, usage=usage, model=model,
                   status="ok" if rows and not any(r["problems"] for r in rows) else ("needs_fix" if rows else "failed"))


def review_film(page: Path, folder: Path, question: dict, reviewer=None) -> str:
    """The film's per-line review page (bie/brain/film_review.py) when this machine has Playwright's Chromium: its path
    under films/, else why not. A review that fails never stops the film."""
    try:
        if reviewer is None:
            from bie.brain import film_review
            reviewer = film_review.review
        notes = {str(n): str(line.get("note") or "").split("GOLDEN PLAN:", 1)[-1].strip()
                 for n, line in enumerate(question.get("teacher_lines") or [], 1)}
        got = reviewer(page, folder, str((question.get("heading") or {}).get("title") or question.get("id") or ""), notes)
        return f"review/{folder.name}/{got.get('page', 'review.html')} ({got.get('lines', 0)} lines)"
    except Exception as exc:                        # no browser here, or it failed: the film stands, the row says why
        return f"no review page ({type(exc).__name__}: {str(exc)[:80]})"


def film_list(args, pages=None) -> tuple:
    """The films a films (or free) stage makes: (the question plan, the wanted questions with Navin's golden plan)."""
    wanted = [q.strip() for q in (args.videos or "").split(",") if q.strip()]
    script = maybe_json(args.from_run, "script.json")
    if isinstance(script, dict) and script.get("parts"):
        # a script run (Navin, 22 November 2026): one film per heading, its narration the script's lines; the chapter map
        # and the plan come from the script run, else from --chapter-map (the naksha run the script was written from)
        base = args.chapter_map or args.from_run
        from bie.brain import studio_script
        plans = maybe_json(base, "naksha.json")
        plan = studio_script.film_questions(script, read_json(base, "chapter_map.json"),
                                            plans if isinstance(plans, dict) else None, wanted)
    else:
        plan = read_json(args.from_run, "questions.json")
    if pages and not plan.get("naksha"):            # an older question list: the unit's opening page moves to its overview
        plan = studio.with_unit_overview(plan, pages)
    # a script's films come already chosen: a heading asked for by its film id ("h11-6-3") brings all its parts
    questions = [q for q in plan.get("questions") or [] if not wanted or plan.get("script") or q.get("id") in wanted]
    questions = with_golden_plan(questions, getattr(args, "plan", "") or "")
    return plan, questions


def films(args, client, model, pages, out: Path, summary: dict, *, voice_maker=None):
    from bie.brain import studio_film, studio_voice
    plan, questions = film_list(args, pages)
    blocks = studio.all_blocks(pages) if pages else {}
    terms = frozenset(studio.chapter_terms(pages)) if pages else frozenset()
    voice, why = (voice_maker or studio_voice.make)()
    summary["voice"] = studio_voice.name() if voice else f"no voice ({why})"
    template = PLAYER.read_text(encoding="utf-8")
    (out / "films").mkdir(exist_ok=True)
    (out / "questions.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    rows, usage, played = [], {"input_tokens": 0, "output_tokens": 0}, {}
    made_films = {}                                 # film id -> (film, book lines): a heading's parts checked together
    spoken_words = {"words": {}, "heard": {}, "choice": {}, "listener": None}   # voice step 2: the chapter's own words
    def one(q):
        q = dict(q)
        ids = [i for p in q.get("points") or [] for i in p.get("block_ids") or []]
        q["source_text"] = "\n".join(f"[{i}] {blocks[i]}" for i in dict.fromkeys(ids) if i in blocks)
        if pages:                                   # every book line taught, checked sentence by sentence (20 Nov 2026)
            q["book_lines"] = studio.book_lines(pages, ids)
            q["chapter_terms"] = terms
        q["other_questions"] = [] if q.get("naksha") else [f"{o.get('id')}: {o.get('question')}" for o in plan.get("questions") or []
                                                           if o.get("id") != q.get("id")]
        # the teacher's own script (Navin, 20 November 2026): teacher/<qid>.json in the from-run folder holds his lines
        # (and notes) and the earlier film; the film is made again with his lines as its narration
        teacher = None if q.get("script_lines") else maybe_json(args.from_run, f"teacher/{q['id']}.json")
        if isinstance(teacher, dict) and teacher.get("lines"):
            q["teacher_lines"] = [{"roman": str(x.get("roman") or ""), "note": str(x.get("note") or "")}
                                  for x in teacher["lines"] if isinstance(x, dict)]
            q["earlier_film"] = teacher.get("film") if isinstance(teacher.get("film"), dict) else {}
        q["library"] = cupboard(args)
        section = (q.get("heading") or {}).get("section") or ""
        q["earlier_parts"] = [(i, m[0]) for i, m in made_films.items() if section and m[2] == section]
        record = studio_film.write(client, model, q, course=args.course, language=args.language,
                                   chapter=plan.get("chapter_title", ""), max_rounds=args.max_rounds, look=getattr(args, "look", "") or None)
        for key in usage:
            usage[key] += record["usage"].get(key, 0)
        film = record.get("film") if isinstance(record.get("film"), dict) else {}
        images, audio, made, files, placed, kept, paths, redrawn, stepped = {}, {}, 0, {}, {}, 0, {}, 0, {}
        reused = 0                                  # shots that showed an earlier shot's picture again (rule D8)
        step_paths = {}                             # each stepped shot's state pictures, for the parts of a state
        befores = {}                                # each drawn shot as it was before placement, for a later redraw
        shots = film.get("shots") or []
        for number, shot in enumerate(shots):
            if (shot.get("visual") or {}).get("type") in ("photo", "cutaway") and made < MAX_IMAGES_PER_FILM \
                    and hasattr(client, "generate_image"):
                target = out / "films" / "img" / f"{q['id']}-{shot.get('id')}.png"
                target.parent.mkdir(parents=True, exist_ok=True)
                try:
                    entry = {e["id"]: e for e in q.get("library") or []}.get(((shot.get("visual") or {}).get("library") or "").strip())
                    saved, fresh = None, False
                    same = str((shot.get("visual") or {}).get("same_as") or "").strip()
                    if same and paths.get(same) and not entry:
                        # rule D8 (one picture per place): the same place again is the earlier shot's picture, not a new
                        # drawing (job g1, 1 December 2026: one membrane came back as four different pictures)
                        saved, reused = paths[same], reused + 1
                        if (shot.get("visual") or {}).get("turn") == 90:   # the same membrane stood up like a dam wall
                            saved = turned_picture(saved, target.with_name(target.stem + "-turned.png"))
                    elif entry:                      # a kept picture from the cupboard (Navin, 21 November 2026)
                        try:
                            target.write_bytes(read_bytes(entry.get("source") or args.from_run, entry["file"]))
                            saved, kept = target, kept + 1
                        except Exception as exc:
                            record["problems"] = record["problems"] + [f"{shot.get('id')}: kept picture {entry['id']} not read "
                                                                       f"({str(exc)[:80]}); a new one was drawn"]
                    if saved is None:
                        done = draw(client, studio_film.image_prompt(shot, film.get("look", ""),
                                                                     getattr(args, "look", "") or None), target)
                        saved = target.with_name(done["file"]) if isinstance(done, dict) and done.get("file") else target
                        saved = saved if saved.exists() else target
                        made, fresh = made + 1, True
                    # the labels go where the picture really shows their structure (Navin's Q14 review, 20 Nov 2026)
                    nxt = shots[number + 1] if number + 1 < len(shots) else None
                    before = copy.deepcopy(shot)
                    placed[shot.get("id")] = studio_film.place(client, model, shot, nxt, vision_part(saved),
                                                               studio_film.earlier_parts(film, shot, placed))
                    befores[shot.get("id")] = (before, nxt)
                    for key in usage:
                        usage[key] += int((placed[shot.get("id")].get("usage") or {}).get(key) or 0)
                    # each part in the colour the film gave it (24 November 2026): one redraw, kept only when better
                    if fresh and redrawn < MAX_COLOUR_REDRAWS:
                        saved, placed[shot.get("id")], said, more, drawn = recolour(
                            client, model, shot, before, nxt, saved, film.get("look", ""),
                            getattr(args, "look", "") or None, placed[shot.get("id")])
                        redrawn += drawn
                        record["problems"] = record["problems"] + said
                        for key in usage:
                            usage[key] += int(more.get(key) or 0)
                    images[shot.get("id")] = image_uri(saved)
                    files[shot.get("id")] = saved.name
                    paths[shot.get("id")] = saved
                    # E2 (Navin, 28 November 2026): a big change of shape, one picture per state, played on the word
                    states = (shot.get("visual") or {}).get("steps") or []
                    later = sum(1 for s in shots[number + 1:] if (s.get("visual") or {}).get("type") in ("photo", "cutaway"))
                    if 3 <= len(states) <= 5 and made + len(states) - 1 + later > MAX_IMAGES_PER_FILM:
                        record["problems"] = record["problems"] + [
                            f"{shot.get('id')}: its change of shape plays on one picture; its {len(states) - 1} state "
                            f"pictures would leave the later shots without a picture (at most {MAX_IMAGES_PER_FILM} "
                            "pictures a film)"]
                    elif 3 <= len(states) <= 5:
                        drawn_steps, step_files = [image_uri(saved)], [saved]
                        for k in range(1, len(states)):
                            step = target.with_name(f"{target.stem}-haal{k}.png")
                            done = draw(client, studio_film.step_prompt(shot, film.get("look", ""),
                                                                        getattr(args, "look", "") or None, k), step,
                                        reference=saved)     # an edit of the shot's own picture, the same objects
                            step = step.with_name(done["file"]) if isinstance(done, dict) and done.get("file") else step
                            made += 1
                            if not step.exists():
                                record["problems"] = record["problems"] + [f"{shot.get('id')}: state {k + 1} of its change "
                                                                           "of shape not drawn; the picture stays as it is"]
                                drawn_steps = []
                                break
                            drawn_steps.append(image_uri(step))
                            step_files.append(step)
                        if drawn_steps:
                            stepped[shot.get("id")] = drawn_steps
                            step_paths[shot.get("id")] = step_files
                except Exception as exc:             # one failed picture does not stop the film; the report names it
                    record["problems"] = record["problems"] + [f"{shot.get('id')}: image not made ({str(exc)[:120]})"]
            if voice and number == 0:          # the chapter's own words, made and heard once before this film is voiced
                said_words(client, model, film, args, voice, spoken_words, usage, out)
            for k, sentence in enumerate(shot.get("sentences") or []):
                if voice:
                    try:
                        from bie.brain import uchharan
                        audio[(shot.get("id"), k)] = voice.say(uchharan.respell(sentence.get("voice") or sentence.get("roman") or "",
                                                                                spoken_words["choice"]))
                    except Exception as exc:         # a line left unvoiced is timed by its text; the report names it
                        record["problems"] = record["problems"] + [f"{shot.get('id')} sentence {k + 1}: not voiced "
                                                                   f"({type(exc).__name__}: {str(exc)[:80]})"]
        # the parts that move, cut out of their pictures (Navin's routeS choice, 23 November 2026)
        layers, plates, cut_report = cut_parts(film, placed, paths, out / "films" / "parts" / q["id"], states=step_paths)
        # E2: a part the size of a speck stops the film; first its picture is drawn once more with the part large (job p4,
        # 30 November 2026: 11.6.3g s2, a lamp at 0.03 % of the picture, stopped the film with no way to mend it)
        specks, tried, changed = speck_parts(cut_report), {}, set()
        if specks and hasattr(client, "generate_image"):
            for sid, ids in specks.items():
                shot = next((s for s in shots if s.get("id") == sid), None)
                if shot is None or sid not in befores or len(tried) >= MAX_SPECK_REDRAWS or made >= MAX_IMAGES_PER_FILM:
                    continue
                before, nxt = befores[sid]
                got, more, failed = enlarge(client, model, shot, before, nxt, paths[sid], ids, film.get("look", ""),
                                            getattr(args, "look", "") or None, studio_film.earlier_parts(film, shot, placed))
                made += 1
                tried[sid] = failed or "drawn again with it large, still a speck"
                for key in usage:
                    usage[key] += int(more.get(key) or 0)
                if got:
                    paths[sid], placed[sid] = got
                    images[sid], files[sid] = image_uri(paths[sid]), paths[sid].name
                    changed.add(sid)
            if changed:
                layers, plates, cut_report = cut_parts(film, placed, paths, out / "films" / "parts" / q["id"], states=step_paths)
                cut_report["stops"] = [f"{stop} ({tried[stop.split(':', 1)[0]]})" if stop.split(":", 1)[0] in tried else stop
                                       for stop in cut_report.get("stops", [])]
            cut_report["speck_redraws"] = {sid: sid not in speck_parts(cut_report) for sid in tried}
        record["problems"] = cut_report.get("stops", []) + record["problems"] + cut_report["problems"]
        apply_plates(patch_plates(film, plates, layers, out / "films" / "parts" / q["id"]), images, stepped)
        # a shot that needs a picture and has none plays as a black screen with its labels: said first, by name
        dark = studio_film.missing_pictures(film, images)
        record["problems"] = [f"{sid}: no picture, so this shot is a black screen with only its labels (the film is "
                              f"not ready)" for sid in dark] + record["problems"]
        photos = {s.get("id"): paths[s.get("id")] for s in film.get("shots") or []
                  if (s.get("visual") or {}).get("type") == "photo" and s.get("id") in paths}
        depths = depth_maps(photos, {k: v for k, v in (step_paths or {}).items() if k in photos},
                            out / "films" / "depth" / q["id"], python=parts_python())
        data = studio_film.player_data(film, images=images, audio=audio, chapter=plan.get("chapter_title", ""), question=q,
                                       sounds=film_sounds(), depths=depths,
                                       tint=studio.subject_tint(args.course), parts=layers, steps=stepped)
        (out / "films" / f"{q['id']}.html").write_text(studio_film.html(data, template), encoding="utf-8")
        played[q["id"]] = data
        # task A6 (the review of 1 December 2026): every line's frames on one page, where this machine has a browser
        reviewed = review_film(out / "films" / f"{q['id']}.html", out / "films" / "review" / q["id"], q) \
            if getattr(args, "review", False) else ""
        covered = studio_film.coverage(film, q)
        made_films[q["id"]] = (film, q.get("book_lines") or [], section)
        (out / "films" / f"{q['id']}.json").write_text(json.dumps({"film": film, "problems": record["problems"],
                                                                   "rounds": record["rounds"], "images": files,
                                                                   "book_lines": q.get("book_lines") or [],
                                                                   "placement": placed, "parts": cut_report},
                                                                  ensure_ascii=False, indent=1),
                                                       encoding="utf-8")
        if cut_report["wanted"]:                    # I2: the record of every picture's cut parts, kept with the film
            (out / "films" / "parts" / q["id"]).mkdir(parents=True, exist_ok=True)
            (out / "films" / "parts" / q["id"] / "record.json").write_text(
                json.dumps(studio_film.parts_record(film, placed, cut_report), ensure_ascii=False, indent=1), encoding="utf-8")
        if cut_report["wanted"]:                    # Navin's page of the parts that move (a review page)
            (out / "films" / f"{q['id']}-hisse.html").write_text(
                studio_film.acts_page(film, cut_report, question=q, chapter=plan.get("chapter_title", "")), encoding="utf-8")
        if q.get("book_lines"):                     # Navin's NCERT-to-film page (a review page, never the learner's)
            (out / "films" / f"{q['id']}-ncert.html").write_text(
                studio_film.coverage_page(film, q, chapter=plan.get("chapter_title", "")), encoding="utf-8")
        seconds = sum(s["dur"] for shot in data["shots"] for s in shot["sentences"])
        rows.append({"qid": q["id"], "question": q.get("question"), "shots": len(film.get("shots") or []), "images": made,
                     "minutes": round(seconds / 60, 1), "rounds": len(record["rounds"]), "problems": record["problems"],
                     "book_lines": f"{covered['taught']}/{covered['total']}", "beyond": len(covered["beyond"]),
                     "points_moved": sum(p.get("moved", 0) for p in placed.values()),
                     "teacher_lines": len(q.get("teacher_lines") or []),
                     "kept_pictures": kept, "same_pictures": reused, "colour_redraws": redrawn, "black_shots": dark,
                     "review": reviewed,
                     "parts_cut": cut_report["cut"], "parts_wanted": cut_report["wanted"],
                     "not_in_picture": [m for p in placed.values() for m in p.get("missing", [])]})

    for q in questions:
        try:
            one(q)
        except Exception as exc:                    # one film that fails does not stop the others; its row says why
            if getattr(exc, "kind", None) == "plan_limit":
                raise
            rows.append({"qid": q.get("id"), "question": q.get("question"), "shots": 0, "images": 0, "minutes": 0, "rounds": 0,
                         "problems": [f"the film was not made: {type(exc).__name__}: {str(exc)[:200]}"], "book_lines": "0/0",
                         "beyond": 0, "points_moved": 0, "teacher_lines": 0, "kept_pictures": 0, "colour_redraws": 0,
                         "not_in_picture": [],
                         "failed": True})
    heading_book_lines(questions, made_films, rows, out)
    whole = whole_films(questions, played, rows, out, template)
    lines = ["# Filmein", "", f"Awaaz: {summary['voice']}", ""]
    for row in whole:
        lines.append(f"- **{row['qid']}** poori film ({row['title']}): hisse {', '.join(row['parts'])} · {row['shots']} shots · "
                     f"{row['minutes']} min" + (f" · nahi bane: {', '.join(row['missing'])}" if row["missing"] else ""))
    for row in rows:
        lines.append(f"- **{row['qid']}** {row['question']} · {row['shots']} shots · {row['images']} tasveerein · "
                     f"{row['minutes']} min · NCERT lines {row['book_lines']} · NCERT se bahar {row['beyond']} · "
                     f"tasveer dekhkar khiske points {row['points_moved']}"
                     + (f" · hilte hisse {row['parts_cut']}/{row['parts_wanted']}" if row.get("parts_wanted") else "")
                     + (f" · teacher ki {row['teacher_lines']} lines" if row.get("teacher_lines") else "")
                     + (f" · almaari se {row['kept_pictures']} tasveer" if row.get("kept_pictures") else "")
                     + (f" · {row['same_pictures']} shot pehle wali tasveer par (D8)" if row.get("same_pictures") else "")
                     + (f" · kamiyan: {len(row['problems'])}" if row["problems"] else ""))
    (out / "FILMS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    summary.update(films=rows, whole_films=whole, usage=usage, model=model,
                   status="ok" if rows and not any(r["problems"] for r in rows) else ("needs_fix" if any(not r.get("failed") for r in rows) else "failed"))


def heading_book_lines(questions: list, made: dict, rows: list, out: Path) -> None:
    """A heading cut into parts is checked as one film for its book lines: a line one part leaves untaught counts as
    taught when another part of the same heading teaches it (``studio_film.heading_lines``); the part's row and record
    then name where (``taught_in_other_part``) instead of a problem."""
    from bie.brain import studio_film
    groups = {}
    for q in questions:
        heading = q.get("heading") or {}
        if (heading.get("films") or 1) > 1 and q.get("id") in made:
            groups.setdefault(heading.get("section") or "", []).append(q["id"])
    by_id = {r.get("qid"): r for r in rows}
    for ids in groups.values():
        parts = [(i, made[i][0], made[i][1]) for i in ids]
        for qid, found in studio_film.heading_lines(parts).items():
            row = by_id[qid]
            gone = {f"book line B{f['line']} is not taught: " for f in found}
            row["problems"] = [p for p in row["problems"] if not any(str(p).startswith(g) for g in gone)]
            row["taught_in_other_part"] = found
            taught, total = (int(x) for x in row["book_lines"].split("/"))
            row["book_lines"] = f"{min(total, taught + len(found))}/{total}"
            path = out / "films" / f"{qid}.json"
            if path.exists():
                record = json.loads(path.read_text(encoding="utf-8"))
                record.update(problems=row["problems"], taught_in_other_part=found)
                path.write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")


def whole_films(questions: list, played: dict, rows: list, out: Path, template: str) -> list:
    """Each heading cut into parts also plays as one film, films/<heading film id>.html (Navin, 26 November 2026: "har
    heading ki ek poori film"), its parts' shots in order. A part that was not made is named, and the whole film plays
    the parts that were."""
    from bie.brain import studio_film, studio_script
    headings = {}
    for q in questions:
        heading = q.get("heading") or {}
        if (heading.get("films") or 1) > 1:
            headings.setdefault(heading.get("section") or "", []).append(q)
    made = []
    for section, parts in headings.items():
        have = [played[q["id"]] for q in parts if q.get("id") in played]
        if not have:
            continue
        fid = studio_script.film_id(section)
        title = " ".join(x for x in (section, (parts[0].get("heading") or {}).get("title") or "") if x)
        data = studio_film.joined(have, qid=fid, question=parts[0].get("question") or "", title=title)
        (out / "films" / f"{fid}.html").write_text(studio_film.html(data, template), encoding="utf-8")
        seconds = sum(s["dur"] for shot in data["shots"] for s in shot["sentences"])
        names = {q["id"] for q in parts}
        made.append({"qid": fid, "title": title, "parts": [q["id"] for q in parts if q.get("id") in played],
                     "missing": [q["id"] for q in parts if q.get("id") not in played], "shots": len(data["shots"]),
                     "minutes": round(seconds / 60, 1),
                     "problems": sum(len(r.get("problems") or []) for r in rows if r.get("qid") in names)})
    return made


def games(args, client, model, pages, out: Path, summary: dict):
    from bie.brain import studio_game
    plan = read_json(args.from_run, "questions.json")
    if pages:
        plan = studio.with_unit_overview(plan, pages)
    wanted = [q.strip() for q in (args.videos or "").split(",") if q.strip()]
    # the unit's overview is seen, not revised: no game stage of its own
    questions = [q for q in plan.get("questions") or [] if (not wanted or q.get("id") in wanted) and not q.get("overview")]
    blocks = studio.all_blocks(pages) if pages else {}
    (out / "games").mkdir(exist_ok=True)
    (out / "questions.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    stages, heroes, photos, rows, usage = [], {}, {}, [], {"input_tokens": 0, "output_tokens": 0}
    for q in questions:
        q = dict(q)
        ids = [i for p in q.get("points") or [] for i in p.get("block_ids") or []]
        q["source_text"] = "\n".join(f"[{i}] {blocks[i]}" for i in dict.fromkeys(ids) if i in blocks)
        made = maybe_json(args.from_run, f"films/{q['id']}.json") or {}
        film = made.get("film") if isinstance(made.get("film"), dict) else {}
        q["film_keys"] = "\n".join(f"- {s.get('key')}" for s in film.get("shots") or [] if s.get("key"))
        files = made.get("images") or {}
        q["film_photos"] = [studio_game.film_photo(shot) for shot in film.get("shots") or [] if shot.get("id") in files]
        for name in files.values():
            try:
                heroes[q["id"]] = image_uri(read_bytes(args.from_run, f"films/img/{name}"), 1200)
                break
            except Exception:
                continue
        record = studio_game.write(client, model, q, course=args.course, language=args.language,
                                   chapter=plan.get("chapter_title", ""), max_rounds=args.max_rounds)
        shot = (record.get("stage") or {}).get("photo_shot") if isinstance(record.get("stage"), dict) else None
        if shot in files:
            try:
                photos[(q["id"], shot)] = image_uri(read_bytes(args.from_run, f"films/img/{files[shot]}"), 1600)
            except Exception as exc:              # the stage still plays; the report says the photo is missing
                record["problems"] = record["problems"] + [f"film photo {shot} not read ({str(exc)[:80]})"]
        for key in usage:
            usage[key] += record["usage"].get(key, 0)
        stage = record.get("stage") if isinstance(record.get("stage"), dict) else None
        (out / "games" / f"{q['id']}.json").write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
        if stage and not record["problems"]:
            stages.append({"qid": q["id"], "stage": stage})
        rows.append({"qid": q["id"], "question": q.get("question"), "rounds": len((stage or {}).get("rounds") or []),
                     "look": (stage or {}).get("backdrop"),
                     "mechanics": sorted({r.get("mechanic") for r in (stage or {}).get("rounds") or []}),
                     "maker_rounds": len(record["rounds"]), "problems": record["problems"]})
    data = studio_game.player_data(stages, plan=plan, tint=studio.subject_tint(args.course), heroes=heroes, photos=photos)
    (out / "GAME.html").write_text(studio_game.html(data, GAME_PLAYER.read_text(encoding="utf-8")), encoding="utf-8")
    lines = ["# Game", "", f"{len(stages)} / {len(rows)} sawaalon ke stage bane (GAME.html).", ""]
    for row in rows:
        look = {"film_photo": "film ki photo par", "illustration": "illustration"}.get(row["look"], "")
        lines.append(f"- **{row['qid']}** {row['question']} · {row['rounds']} round · {', '.join(row['mechanics'])} · {look}"
                     + (f" · kamiyan: {len(row['problems'])}" if row["problems"] else ""))
    (out / "GAMES.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    summary.update(games=rows, stages=len(stages), usage=usage, model=model,
                   status="ok" if rows and len(stages) == len(rows) else ("needs_fix" if stages else "failed"))


def film_pictures(source: str, film: dict, width: int = 1200) -> dict:
    """{shot id: picture data URI} of a film made by the new film stage: ``pictures.json``'s shots name a picture (or a
    grid's frame) published as ``pictures/<name>.jpg``."""
    shots = ((maybe_json(source, "pictures.json") or {}).get("shots") or {}) if source else {}
    out = {}
    for shot in film.get("shots") or []:
        name = shots.get(shot.get("id"))
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", name):
            continue
        try:
            out[shot["id"]] = image_uri(read_bytes(source, f"pictures/{name.removesuffix('.png')}.jpg"), width)
        except Exception:
            continue
    return out


def script_points(script: dict, question: dict) -> list:
    """The script's own points of a film that teaches no book item (11.6.3a: the old belief, Mitchell's story, H⁺,
    diffusion and the dam prepare the heading, and the book's lines come in its later parts): each with its kind, what
    it adds, the usual confusion and its words, so the notes still have points to cover."""
    ids = list(dict.fromkeys(x.get("point") for x in question.get("teacher_lines") or [] if x.get("point")))
    by_id = {p.get("id"): p for part in script.get("parts") or [] for p in part.get("points") or [] if isinstance(p, dict)}
    out = []
    for i in ids:
        p = by_id.get(i)
        if not p:
            continue
        text = (p.get("outside_book") or p.get("screen") or "").strip()
        if (p.get("watch_out") or "").strip():
            text += f" Galatfahmi: {p['watch_out'].strip()}"
        words = "; ".join(f"{t.get('term')} = {t.get('meaning')}" for t in p.get("terms") or [] if t.get("term"))
        if words:
            text += f" Shabd: {words}"
        out.append({"kind": p.get("kind") or "explain", "point": text[:700], "script_point": i})
    return out


def heading_book(args, client, model, out: Path, summary: dict):
    """The Living Book of headings made by the new film stage (Navin, 3 December 2026: "golden namune ke notes living book
    wale notes kaise honge banake dikha do"). The question is read from the chapter run's script the way the film stage
    reads it, the book's text from the chapter map, and the film (its lines, its pinned picture, its takeaways) from
    ``--film-from``: a film stage run's folder or the golden film's (film.json, pictures.json, pictures/)."""
    from bie.brain import studio_book, studio_script
    base = args.chapter_map or args.from_run
    chapter = read_json(base, "chapter_map.json")
    naksha = maybe_json(base, "naksha.json")
    script = read_json(args.from_run, "script.json")
    wanted = [v.strip() for v in (args.videos or "").split(",") if v.strip()]
    plan = studio_script.film_questions(script, chapter, naksha, wanted=wanted or None)
    film = (maybe_json(args.film_from, "film.json") or {}) if args.film_from else {}
    images = film_pictures(args.film_from, film) if film else {}
    items = chapter.get("items") or {}
    (out / "book").mkdir(exist_ok=True)
    sections, rows, usage, pillars = [], [], {"input_tokens": 0, "output_tokens": 0}, {}
    for q in plan["questions"]:
        q = dict(q, course=args.course or "")
        heading = q.get("heading") or {}
        pillars.setdefault(q.get("pillar"), {"id": q.get("pillar"), "title": " ".join(
            x for x in (heading.get("section"), heading.get("title")) if x), "line": ""})
        taught = [p.get("item_id") for p in q.get("points") or [] if p.get("item_id") in items]
        q["source_text"] = "\n".join(f"[{i}] {items[i].get('content', '')}" for i in taught)
        if not q.get("points"):
            q["points"] = script_points(script, q)
        q["film_text"] = "\n".join(s.get("roman", "") for shot in film.get("shots") or [] for s in shot.get("sentences") or []) \
            or "\n".join(x.get("roman", "") for x in q.get("teacher_lines") or [])
        record = studio_book.write(client, model, q, course=args.course, language=args.language,
                                   chapter=plan.get("chapter_title", ""), max_rounds=args.max_rounds)
        for key in usage:
            usage[key] += record["usage"].get(key, 0)
        (out / "book" / f"{q['id']}.json").write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
        notes = record.get("notes") if isinstance(record.get("notes"), dict) else None
        if notes:
            sections.append({"qid": q["id"], "notes": notes, "figures": studio_book.film_figures(film, images),
                             "film_link": "", "game_link": ""})
        rows.append({"qid": q["id"], "question": q.get("question"), "cards": len((notes or {}).get("cards") or []),
                     "picture": bool(images), "maker_rounds": len(record["rounds"]), "problems": record["problems"]})
    plan = dict(plan, pillars=list(pillars.values()), big_question="")
    (out / "questions.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    data = studio_book.player_data(sections, plan=plan, tint=studio.subject_tint(args.course))
    (out / "BOOK.html").write_text(studio_book.html(data, BOOK_PLAYER.read_text(encoding="utf-8")), encoding="utf-8")
    lines = ["# Living Book", "", f"{len(sections)} / {len(rows)} headings ke notes bane (BOOK.html).", ""]
    for row in rows:
        lines.append(f"- **{row['qid']}** {row['question']} · {row['cards']} cards" + (" · film ki tasveer" if row["picture"] else "")
                     + (f" · kamiyan: {len(row['problems'])}" if row["problems"] else ""))
    (out / "BOOK.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    clean = sum(1 for r in rows if not r["problems"])
    summary.update(book=rows, sections=len(sections), usage=usage, model=model, film_from=args.film_from or "",
                   status="ok" if rows and clean == len(rows) else ("needs_fix" if sections else "failed"))


def book(args, client, model, pages, out: Path, summary: dict):
    from bie.brain import studio_book
    if getattr(args, "film_from", "") or (maybe_json(args.from_run, "questions.json") is None
                                          and maybe_json(args.from_run, "script.json") is not None):
        return heading_book(args, client, model, out, summary)
    plan = read_json(args.from_run, "questions.json")
    if pages:
        plan = studio.with_unit_overview(plan, pages)
    wanted = [q.strip() for q in (args.videos or "").split(",") if q.strip()]
    questions = [q for q in plan.get("questions") or [] if not wanted or q.get("id") in wanted]
    blocks = studio.all_blocks(pages) if pages else {}
    (out / "book").mkdir(exist_ok=True)
    (out / "questions.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    sections, rows, usage = [], [], {"input_tokens": 0, "output_tokens": 0}
    for q in questions:
        q = dict(q)
        ids = [i for p in q.get("points") or [] for i in p.get("block_ids") or []]
        q["source_text"] = "\n".join(f"[{i}] {blocks[i]}" for i in dict.fromkeys(ids) if i in blocks)
        made = maybe_json(args.from_run, f"films/{q['id']}.json") or {}
        film = made.get("film") if isinstance(made.get("film"), dict) else {}
        q["film_text"] = "\n".join(s.get("roman", "") for shot in film.get("shots") or [] for s in shot.get("sentences") or [])
        images = {}
        for sid, name in (made.get("images") or {}).items():
            try:
                images[sid] = image_uri(read_bytes(args.from_run, f"films/img/{name}"), 1200)
            except Exception:
                continue
        record = studio_book.write(client, model, q, course=args.course, language=args.language,
                                   chapter=plan.get("chapter_title", ""), max_rounds=args.max_rounds)
        for key in usage:
            usage[key] += record["usage"].get(key, 0)
        (out / "book" / f"{q['id']}.json").write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
        notes = record.get("notes") if isinstance(record.get("notes"), dict) else None
        if notes:
            sections.append({"qid": q["id"], "notes": notes, "figures": studio_book.film_figures(film, images),
                             "film_link": f"films/{q['id']}.html" if film else "", "game_link": f"GAME.html#{q['id']}"})
        rows.append({"qid": q["id"], "question": q.get("question"), "cards": len((notes or {}).get("cards") or []),
                     "picture": bool(images), "maker_rounds": len(record["rounds"]), "problems": record["problems"]})
    data = studio_book.player_data(sections, plan=plan, tint=studio.subject_tint(args.course))
    (out / "BOOK.html").write_text(studio_book.html(data, BOOK_PLAYER.read_text(encoding="utf-8")), encoding="utf-8")
    lines = ["# Living Book", "", f"{len(sections)} / {len(rows)} sawaalon ke notes bane (BOOK.html).", ""]
    for row in rows:
        lines.append(f"- **{row['qid']}** {row['question']} · {row['cards']} cards" + (" · film ki tasveer" if row["picture"] else "")
                     + (f" · kamiyan: {len(row['problems'])}" if row["problems"] else ""))
    (out / "BOOK.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    clean = sum(1 for r in rows if not r["problems"])
    summary.update(book=rows, sections=len(sections), usage=usage, model=model,
                   status="ok" if rows and clean == len(rows) else ("needs_fix" if sections else "failed"))


def dub(args, client, model, pages, out: Path, summary: dict, *, voice_maker=None):
    """Stage ``dub`` (Navin, 21 November 2026): the from-run's finished films said again in each language of
    ``--language`` (codes: ta, te, ml, mr, en; comma-separated), the screen lines and labels in that language with the
    technical terms in English, and the voice from the language's engine when this machine has one."""
    from bie.brain import studio_dub, studio_film, studio_voice
    # codes separated by commas or spaces (the VM's job check allows letters and spaces in "language": "ta te ml")
    languages = [x for x in (args.language or "").replace(",", " ").split() if x]
    unknown = [x for x in languages if x not in studio_dub.LANGUAGES]
    if not languages or unknown:
        raise ValueError(f"--language for dub: codes from {', '.join(studio_dub.LANGUAGES)} (got {args.language!r})")
    plan = read_json(args.from_run, "questions.json")
    wanted = [q.strip() for q in (args.videos or "").split(",") if q.strip()]
    questions = [q for q in plan.get("questions") or [] if not wanted or q.get("id") in wanted]
    known = frozenset(studio.chapter_terms(pages)) if pages else frozenset()
    template = PLAYER.read_text(encoding="utf-8")
    rows, usage = [], {"input_tokens": 0, "output_tokens": 0}
    voices = {}
    for language in languages:
        voices[language] = (voice_maker or studio_voice.make)(language=language)
    summary["voice"] = {x: (studio_voice.name(x) if v[0] else f"no voice ({v[1]})") for x, v in voices.items()}
    for q in questions:
        made = maybe_json(args.from_run, f"films/{q['id']}.json") or {}
        film = made.get("film") if isinstance(made.get("film"), dict) else None
        if not film:
            rows.append({"qid": q["id"], "language": "-", "lines": 0, "rounds": 0, "voice": "-",
                         "problems": ["the from-run has no film for this question"]})
            continue
        images = {}
        for shot_id, name in (made.get("images") or {}).items():
            try:
                images[shot_id] = image_uri(read_bytes(args.from_run, f"films/img/{name}"))
            except Exception:
                pass
        for language in languages:
            record = studio_dub.dub(client, model, film, q, language, course=args.course, known=known,
                                    max_rounds=args.max_rounds)
            for key in usage:
                usage[key] += record["usage"].get(key, 0)
            folder = out / "dub" / language
            folder.mkdir(parents=True, exist_ok=True)
            voice = voices[language][0]
            audio = {}
            if record["film"] and voice:
                for shot in record["film"].get("shots") or []:
                    for k, sentence in enumerate(shot.get("sentences") or []):
                        try:
                            audio[(shot.get("id"), k)] = voice.say(sentence.get("voice") or sentence.get("roman") or "")
                        except Exception as exc:     # timed by its text; the record names it
                            record["problems"] = list(record.get("problems") or []) + [
                                f"{shot.get('id')} sentence {k + 1}: not voiced ({type(exc).__name__}: {str(exc)[:80]})"]
            if record["film"]:
                data = studio_film.player_data(record["film"], images=images, audio=audio, chapter=plan.get("chapter_title", ""),
                                               question=record["question"], tint=studio.subject_tint(args.course))
                (folder / f"{q['id']}.html").write_text(studio_film.html(data, template), encoding="utf-8")
            (folder / f"{q['id']}.json").write_text(studio_dub.to_json({k: v for k, v in record.items() if k != "usage"}),
                                                    encoding="utf-8")
            rows.append({"qid": q["id"], "language": language, "lines": len(studio_dub.line_ids(film)),
                         "rounds": len(record["rounds"]), "problems": record["problems"],
                         "voice": studio_voice.name(language) if voice else "nahi (text se samay)",
                         "voiced_lines": len(audio)})
    (out / "DUB.md").write_text(studio_dub.markdown(rows), encoding="utf-8")
    (out / "questions.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    summary.update(dubs=rows, usage=usage, model=model,
                   status="ok" if rows and not any(r["problems"] for r in rows) else ("needs_fix" if any(not r.get("failed") for r in rows) else "failed"))


def read_pyqs(source: str) -> list:
    """The questions for the PYQ lab: a JSON list (or {"questions": [...]}) from an https URL or a file."""
    if source.startswith("https://"):
        import urllib.request
        with urllib.request.urlopen(urllib.request.Request(source, headers={"user-agent": "bie-studio/1"}), timeout=120) as r:
            data = json.loads(r.read(5 * 1024 * 1024).decode("utf-8"))
    else:
        data = json.loads(Path(source).read_text(encoding="utf-8"))
    items = data.get("questions") if isinstance(data, dict) else data
    out = []
    for n, item in enumerate(items or [], 1):
        if not isinstance(item, dict) or not item.get("question") or not isinstance(item.get("options") or [], list):
            raise ValueError(f"pyqs item {n}: needs question and options")
        answer = item.get("answer")
        out.append({"id": str(item.get("id") or f"pyq{n:02d}"), "exam": str(item.get("exam") or ""),
                    "origin": item.get("origin") if item.get("origin") in ("pyq", "practice", "exercise") else "pyq",
                    "question": str(item["question"]), "options": [str(o) for o in item.get("options") or []],
                    "answer": answer if isinstance(answer, int) and 0 <= answer < len(item.get("options") or []) else None})
    if not out:
        raise ValueError("the pyqs file has no questions")
    return out


def pyq(args, client, model, pages, out: Path, summary: dict, *, voice_maker=None):
    from bie.brain import studio_pyq, studio_voice
    questions = read_pyqs(args.pyqs)
    blocks, teach = studio.all_blocks(pages), studio.teachable(pages)
    text = studio.chapter_text(pages)
    voice, why = (voice_maker or studio_voice.make)()
    summary["voice"] = "kokoro hf_alpha" if voice else f"no voice ({why}); the player uses the browser's voice or captions"
    records, usage, audio = [], {"input_tokens": 0, "output_tokens": 0}, {}
    (out / "pyq").mkdir(exist_ok=True)
    for q in questions:
        record = studio_pyq.write(client, model, q, course=args.course, language=args.language, chapter_text=text,
                                  block_ids=set(blocks), max_rounds=args.max_rounds)
        for key in usage:
            usage[key] += record["usage"].get(key, 0)
        records.append(record)
        for stage in record["lesson"].get("stages") or []:
            for k, beat in enumerate(stage.get("beats") or []):
                if voice:
                    try:
                        audio[(q["id"], stage.get("key"), k)] = voice.say(beat.get("voice") or beat.get("say") or "")
                    except Exception as exc:         # timed by its text; the record names it
                        record["problems"] = list(record.get("problems") or []) + [
                            f"{stage.get('key')} beat {k + 1}: not voiced ({type(exc).__name__}: {str(exc)[:80]})"]
        saved = {k: v for k, v in record.items() if k != "model"}
        saved["model"] = {k: (sorted(v) if isinstance(v, set) else v) for k, v in record["model"].items() if k != "data"}
        (out / "pyq" / f"{q['id']}.json").write_text(json.dumps(saved, ensure_ascii=False, indent=1, default=str),
                                                     encoding="utf-8")
    title = args.course or "PYQ Lab"
    data = studio_pyq.player_data([r for r in records if r["lesson"]], title=title, tint=studio.subject_tint(args.course),
                                  audio=audio, voice=summary["voice"])
    (out / "PYQ.html").write_text(studio_pyq.html(data, PYQ_PLAYER.read_text(encoding="utf-8")), encoding="utf-8")
    cover = studio_pyq.coverage(records, set(teach))
    (out / "PYQS.md").write_text(studio_pyq.markdown(records, cover, title=title), encoding="utf-8")
    rows = [{"qid": r["question"]["id"], "kind": r["model"].get("kind"),
             "proved": (r["model"].get("answer_option") + 1) if r["model"].get("answer_option") is not None else None,
             "key": (r["question"]["answer"] + 1) if isinstance(r["question"].get("answer"), int) else None,
             "verified": r["model"].get("verified"), "rounds": len(r["rounds"]), "problems": r["problems"]} for r in records]
    summary.update(pyq=rows, coverage=cover["chapter"], usage=usage, model=model,
                   status="ok" if rows and not any(r["problems"] for r in rows) else ("needs_fix" if any(not r.get("failed") for r in rows) else "failed"))


def review_layers(args, client, model, out: Path, summary: dict):
    """Stages ``student`` and ``reviewer`` (design v2, padav 2a, the 10th-pass review after BIE's code checks): a script
    run's script (``--from-run``) and the chapter map it was written from (``--chapter-map``, else the script run), over
    the headings in ``--videos`` (all when none; the student then also takes the book's exercises)."""
    from bie.brain import studio_student
    script = read_json(args.from_run, "script.json")
    chapter = read_json(args.chapter_map or args.from_run, "chapter_map.json")
    wanted = [v.strip() for v in (args.videos or "").split(",") if v.strip()]
    title = script.get("chapter_title") or args.course or ""
    rounds = max(1, min(3, args.max_rounds))

    def log(message):
        print(message, flush=True)

    if args.stage == "student":
        record = studio_student.student(client, model, chapter, script, wanted, course=args.course, max_rounds=rounds,
                                        log=log)
        (out / "student.json").write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
        (out / "STUDENT.md").write_text(studio_student.student_markdown(record, title=title), encoding="utf-8")
        summary.update(score=record["score"]["chapter"], findings=record["score"]["findings"],
                       code_check=record["score"].get("code_check"), skipped=len(record.get("skipped") or []),
                       headings=record["score"]["headings"])
    else:
        record = studio_student.review(client, model, chapter, script, wanted, course=args.course, max_rounds=rounds,
                                       log=log)
        (out / "review.json").write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
        (out / "REVIEW.md").write_text(studio_student.review_markdown(record, title=title), encoding="utf-8")
        summary.update(counts=record["counts"], headings=len(record["headings"]))
    summary.update(problems=record["problems"], usage=record["usage"], model=model,
                   status="ok" if not record["problems"] else "needs_fix")


def run(args, *, client=None, load=None, voice_maker=None, read=None) -> dict:
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    summary = {"schema": "bie.studio-run/1", "section": "studio", "stage": args.stage, "status": "failed",
               "maker": "codex on the ChatGPT plan (read-only, no shell)", "cost": {"total_inr": 0.0}, "error": None}
    try:
        if client is None:
            from bie.model_gateway.live.codex_client import DEFAULT_MODEL, CodexExecClient
            client = CodexExecClient()
            model = args.model or DEFAULT_MODEL
        else:
            model = args.model or "fake"
        if load is None:
            from bie.brain.pages import load_pages
            load = load_pages
        summary["plan_usage_before"] = _usage(client)
        pages = []
        if args.source:
            source_hash, page_count, pages = load((read or read_pdf)(args.source), args.pages or None, with_images=False)
            summary.update(source_sha256=source_hash, page_count=page_count, pages_read=[p.number for p in pages])
        if args.stage in ("naksha", "script", "films", "games", "book", "pyq", "dub", "free", "scenes", "student",
                          "reviewer", "tasveer"):
            if args.stage == "tasveer":
                import vm_khel_tasveer
                vm_khel_tasveer.run(args, client, model, out, summary)
            elif args.stage in ("student", "reviewer"):
                review_layers(args, client, model, out, summary)
            elif args.stage == "free":
                import vm_free_film
                vm_free_film.run(args, client, model, out, summary)
            elif args.stage == "scenes":
                scenes(args, client, model, pages, out, summary)
            elif args.stage == "naksha":
                naksha(args, client, model, out, summary)
            elif args.stage == "script":
                script(args, client, model, out, summary)
            elif args.stage == "dub":
                dub(args, client, model, pages, out, summary, voice_maker=voice_maker)
            elif args.stage == "pyq":
                pyq(args, client, model, pages, out, summary, voice_maker=voice_maker)
            elif args.stage == "films":
                films(args, client, model, pages, out, summary, voice_maker=voice_maker)
            elif args.stage == "games":
                games(args, client, model, pages, out, summary)
            else:
                book(args, client, model, pages, out, summary)
            summary["plan_usage_after"] = _usage(client)
            raise _Done()
        record = studio.plan(client, model, pages, course=args.course, language=args.language,
                             max_rounds=args.max_rounds)
        (out / "record.json").write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
        if isinstance(record.get("answer"), dict):
            (out / "questions.json").write_text(json.dumps(record["answer"], ensure_ascii=False, indent=1), encoding="utf-8")
        (out / "QUESTIONS.md").write_text(studio.markdown(record), encoding="utf-8")
        answer = record.get("answer") or {}
        summary.update(status="ok" if not record["problems"] else "needs_fix", rounds=len(record["rounds"]),
                       problems=record["problems"], coverage={k: v for k, v in (record.get("coverage") or {}).items()
                                                              if k != "missing"},
                       questions=len(answer.get("questions") or []), pillars=len(answer.get("pillars") or []),
                       usage=record["usage"], model=model)
        summary["plan_usage_after"] = _usage(client)
    except _Done:
        pass
    except Exception as exc:                        # the runner publishes the folder either way; the error says why
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:400]}"
        kind = getattr(exc, "kind", None)
        if kind == "plan_limit":
            summary["stop_reason"] = "plan_limit"
    summary["minutes"] = round((time.time() - started) / 60, 1)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    return summary


class _Done(Exception):
    pass


def _usage(client):
    reader = getattr(client, "plan_usage", None)
    return reader() if callable(reader) else None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--stage", choices=STAGES, default="questions")
    parser.add_argument("--source", default="")
    parser.add_argument("--chapter-map", default="", help="films from a script run: the run whose chapter_map.json and "
                        "naksha.json the script was written from (when the script run does not keep them)")
    parser.add_argument("--from-run", default="", help="naksha: an understand run (chapter_map.json); films, games, book: the "
                        "earlier run (folder or https URL) with questions.json")
    parser.add_argument("--videos", default="", help="films, games, book: only these question ids, for example q01,q02")
    parser.add_argument("--library", default="", help="films: a picture cupboard (folder or https URL with library.json and "
                        "library/) whose kept pictures the film may take again")
    parser.add_argument("--look", default="", help="films: how the pictures are drawn (glossy, mixed, matte, structure, "
                        "close_up, overview, asli, asli_mixed; studio_film.FILM_STYLE when not given)")
    parser.add_argument("--pyqs", default="", help="pyq: the questions JSON (https URL or file)")
    parser.add_argument("--plan", default="", help="films: Navin's golden screen plan (https URL or file): a brief, a "
                        "colour line and, per film id, a note for each line number")
    parser.add_argument("--review", action="store_true", help="films: every line's frames on one review page "
                        "(bie/brain/film_review.py, where Playwright's Chromium is installed)")
    parser.add_argument("--film-from", default="", help="book: the film of the heading in --videos, made by the new film "
                        "stage (a film run's folder or https URL with film.json, pictures.json and pictures/)")
    parser.add_argument("--voice-from", default="", help="free: a films run (folder or https URL) whose films/<id>.html "
                        "speaks the same lines; its voice and seconds are used")
    parser.add_argument("--out", required=True)
    parser.add_argument("--pages", default="")
    parser.add_argument("--course", default="")
    parser.add_argument("--language", default="Hinglish", help="dub: the target language codes, for example 'ta te ml mr en'")
    parser.add_argument("--model", default="")
    parser.add_argument("--max-rounds", type=int, default=3)
    args = parser.parse_args(argv)
    args.max_rounds = max(1, min(6, args.max_rounds))
    if args.stage == "questions" and not args.source:
        parser.error("--source is needed for questions")
    if args.stage == "pyq" and not (args.source and args.pyqs):
        parser.error("--source and --pyqs are needed for pyq")
    if args.stage in ("naksha", "script", "films", "games", "book", "dub", "free", "scenes", "student",
                      "reviewer", "tasveer") and not args.from_run:
        parser.error(f"--from-run is needed for {args.stage}")
    summary = run(args)
    print(json.dumps({k: summary.get(k) for k in ("status", "questions", "coverage", "voice", "error")}, ensure_ascii=False))
    return 0 if summary["status"] in ("ok", "needs_fix") else 1


if __name__ == "__main__":
    import istemal                       # what this job ran, for BIE's istemal register (Navin, 21 December 2026)
    raise SystemExit(istemal.traced(main))
