"""A film page again from today's form, with the old page's own pictures, cut parts, voice, English and sounds (part 6,
step 4: how a placing fix is seen on a passed film here, frame by frame, before the VM makes the film again).

usage: [BIE_KOKORO_DIR=...] python3 tools/page_again.py REPO OLD.html FORM.json NEW.html

FORM.json is the form today's code writes (vm_claude_film.code_form's film.json); OLD.html the page a run made of the
same chhaya. A thing's or a person's voice the old page lacks is made here (Kokoro, studio_voice.side_say); with no
Kokoro, that line plays without it."""
import json
import sys
from pathlib import Path

repo, old, form, new = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
sys.path.insert(0, str(repo))
from bie.brain import studio_film, studio_voice  # noqa: E402

text = old.read_text(encoding="utf-8")
start = text.index("const F=") + len("const F=")
data = json.loads(text[start:text.index(";const NS=", start)])
film = json.loads(form.read_text(encoding="utf-8"))
images, audio, parts, english, steps, depths, tweens, voices = {}, {}, {}, {}, {}, {}, {}, {}
said = {}
for shot in data["shots"]:
    sid = shot["id"]
    images[sid] = shot.get("img") or ""
    if shot.get("parts"):
        parts[sid] = shot["parts"]
    if shot.get("steps"):
        steps[sid] = shot["steps"]
    if shot.get("depth"):
        depths[sid] = shot["depth"]
    if shot.get("tweens"):
        tweens[sid] = shot["tweens"]
    for k, s in enumerate(shot.get("sentences") or []):
        audio[(sid, k)] = {"uri": s.get("audio") or "", "dur": s.get("dur") or 0}
        if s.get("en"):
            english[(sid, k)] = s["en"]
        for v in s.get("voices") or []:
            said[(v.get("who"), v.get("text"))] = {"uri": v.get("audio") or "", "dur": v.get("dur") or 1.0}
made = 0
for shot in film["shots"]:
    for k, s in enumerate(shot.get("sentences") or []):
        for i, v in enumerate(s.get("voices") or []):
            got = said.get((v.get("who"), v.get("text")))
            if not got:
                try:
                    got = studio_voice.side_say(v["text"], v["who"])
                    made += 1
                except Exception as exc:                       # no Kokoro here: the line plays without that voice
                    print("no voice:", v.get("who"), v.get("text"), type(exc).__name__)
                    continue
            voices[(shot["id"], k, i)] = {"uri": got["uri"], "dur": got["dur"]}
page = studio_film.player_data(film, images=images, audio=audio, chapter=data.get("chapter") or "",
                               question={"question": data.get("question") or "", "id": data.get("qid") or ""},
                               tint=data.get("tint") or "#2c6e87", parts=parts, english=english, steps=steps,
                               sounds=data.get("sound"), depths=depths, tweens=tweens, voices=voices)
new.write_text(studio_film.html(page, (repo / "bie/brain/studio_player.html").read_text(encoding="utf-8")), encoding="utf-8")
print(json.dumps({"shots": len(page["shots"]), "lines": sum(len(s["sentences"]) for s in page["shots"]),
                  "voices made": made, "KB": new.stat().st_size // 1024}))
