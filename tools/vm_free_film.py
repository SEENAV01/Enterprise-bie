"""Codex ka khula namuna: a heading's script lines made into a film by Codex with none of BIE's film rules (a check).

Navin, 1 December 2026, after the golden film of 11.6.3 part a: "ek demo hum codex par bina pabandiyon ke bhi laga ke
dekhte hai just script ke hisab se video bane ... wo kisi badlav ke liye nhi just dekhne ke liye hai ki agar codex ko khula
chhode to wo kaisi video banata hai". So the maker gets the script's lines, their seconds and Navin's one goal ("script ke
hisab se usme hone wali ghatnayein, cheejen, kriya, processes, mechanism, physics process jitne jeevant tarike se dikha
sako, bina galti ke aur precision ke saath") and decides everything else:

1. ``plan``: the maker plans the film and asks for up to ``MAX_PICTURES`` pictures in its own words (any style).
2. The image service draws them (the films stage's ``draw``), through the ChatGPT plan.
3. ``code``: the maker sees the pictures and writes the film as one HTML fragment (HTML, CSS, SVG, canvas, JavaScript)
   that a 1600 x 900 stage runs in time with the voice; a script that does not parse is sent back (``node --check``,
   when the machine has node) up to ``MAX_CODE_ROUNDS`` times.
4. ``page``: the fragment goes into a shell page that plays the same voice as BIE's film of these lines (``voice_from``,
   the lines' audio and seconds taken from that film's page), shows each line under the stage, and blocks every outside
   load (a content security policy), so the page works offline and reaches nothing.

The page is labelled as Codex's free sample. It is not BIE output and never goes into ``tests/fixtures/passed_outputs/``;
it is a measure of what the maker does unguided, set beside BIE's film of the same lines.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

MAX_PICTURES = 12
MAX_CODE_ROUNDS = 3
ID = re.compile(r"^[a-z][a-z0-9_]{0,30}$")
LABEL = "Codex ka khula namuna (BIE ke film niyam ke bina) · Claude ka check, BIE output nahi"
GOAL = ("script ke hisab se usme hone wali ghatnayein, cheejen, kriya, processes, mechanism, physics process jitne jeevant "
        "tarike se dikha sako, bina galti ke aur precision ke saath")

PLAN_SCHEMA = {"type": "object", "additionalProperties": False, "required": ["idea", "scenes", "pictures"], "properties": {
    "idea": {"type": "string"},
    "scenes": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["lines", "shows"],
                                          "properties": {"lines": {"type": "array", "items": {"type": "integer"}},
                                                         "shows": {"type": "string"}}}},
    "pictures": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                            "required": ["id", "prompt", "for_lines"],
                                            "properties": {"id": {"type": "string"}, "prompt": {"type": "string"},
                                                           "for_lines": {"type": "array", "items": {"type": "integer"}}}}}}}

PLAN_INSTRUCTIONS = """You are making a short animated teaching film entirely your own way.
Viewers: {course}. A teacher's voice says the lines below in Hinglish, one after another (line number, seconds, words).
The only goal, in the words of the course's owner: "{goal}". In English: show the events, things, actions, processes,
mechanisms and physical processes the lines speak of, as lively as you can, without mistakes and with precision.
Nobody else fixes anything: you decide the scenes, what each shows, the style (photoreal, illustrated, cutaway, 2D,
3D-looking, diagrams, story scenes with people), the camera, the motion and whether words appear on screen.

This is step 1 of 2. Plan the film and ask for the pictures you need: at most {max_pictures}, each drawn by an image model
from your prompt alone (it sees nothing else; it draws readable text badly, so put words in your code, not in pictures;
no recognisable real person). Picture ids: lowercase letters, digits and _. In step 2 you will see the pictures and write
the code (HTML, CSS, SVG, canvas, JavaScript) that plays them with motion in time with the voice; anything you can draw in
code you need not ask a picture for.
Answer JSON: {{"idea": your plan in a few sentences, "scenes": [{{"lines": [line numbers], "shows": what the screen shows
and how it moves}}], "pictures": [{{"id", "prompt", "for_lines": [line numbers]}}]}}.

Heading: {title}
Lines:
{lines}"""

CODE_INSTRUCTIONS = """This is step 2 of 2. Your plan was:
{plan}

The pictures you asked for are attached, in this order: {order}.
Now write the film as ONE HTML fragment (a <style>, markup and a <script>), which is put inside a <div id="stage"> of
exactly 1600 x 900 px (scaled to the screen). It is played like this:
- the voice says the lines one after another; at the start of line i (0-based) the page calls window.onLine(i, seconds);
- on every animation frame it calls window.onTime(i, t, seconds), t being the seconds into line i;
- window.IMG.<id> is each picture as a data URL; window.LINES[i] is {{"text", "seconds"}};
- the line's words are shown under the stage already; you need not show them;
- the viewer may jump to any line, so onLine(i) must set up line i's scene by itself (it must not depend on having played
  line i-1 first).
Use only HTML, CSS, SVG, canvas and plain JavaScript in the fragment: no outside files, fonts, libraries or network (all are
blocked). Define window.onLine and window.onTime in your script. Make the film as lively and precise as you can; you
decide everything. Answer with the fragment only, no explanation, no code fences.

Lines:
{lines}"""

FIX_PROMPT = ("Your script does not run; the JavaScript parser said:\n{errors}\nAnswer with the whole fragment again, "
              "corrected, and nothing else.")


def line_table(lines: list) -> str:
    return "\n".join(f"{n}. ({row['seconds']:.1f} s) {row['text']}" for n, row in enumerate(lines, 1))


def plan_messages(lines: list, title: str, course: str = "", max_pictures: int = MAX_PICTURES) -> list:
    return [{"role": "system", "content": PLAN_INSTRUCTIONS.format(course=course or "school students", goal=GOAL,
                                                                    max_pictures=max_pictures, title=title,
                                                                    lines=line_table(lines))},
            {"role": "user", "content": "Plan the film now."}]


def parse_plan(text, max_pictures: int = MAX_PICTURES) -> dict:
    """The maker's plan, checked only for what the tool needs: unique picture ids, prompts of plain text, at most
    ``max_pictures`` pictures (extra ones dropped). Raises ValueError on an unreadable answer."""
    data = json.loads(text) if isinstance(text, str) else text
    if not isinstance(data, dict):
        raise ValueError("the plan is not a JSON object")
    pictures, seen = [], set()
    for p in data.get("pictures") or []:
        pid = str((p or {}).get("id") or "").strip().lower()
        prompt = str((p or {}).get("prompt") or "").strip()
        if not ID.match(pid) or pid in seen or not 20 <= len(prompt) <= 4000 \
                or re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", prompt):
            continue
        seen.add(pid)
        pictures.append({"id": pid, "prompt": prompt, "for_lines": [int(n) for n in p.get("for_lines") or []
                                                                    if isinstance(n, int)]})
    return {"idea": str(data.get("idea") or ""), "scenes": data.get("scenes") or [], "pictures": pictures[:max_pictures]}


def code_messages(lines: list, plan: dict, pictures: list) -> list:
    """The code call: the plan, the drawn pictures attached (``pictures``: [(id, image part)]) and the playing contract."""
    order = ", ".join(pid for pid, _ in pictures) or "(none: draw everything in code)"
    text = CODE_INSTRUCTIONS.format(plan=json.dumps(plan, ensure_ascii=False, indent=1), order=order, lines=line_table(lines))
    content = [{"type": "text", "text": text}] + [part for _, part in pictures]
    return [{"role": "system", "content": "You write self-contained animated HTML films."},
            {"role": "user", "content": content}]


FENCE = re.compile(r"^```[a-zA-Z]*\s*|\s*```\s*$")


def fragment(text: str) -> str:
    """The maker's fragment without code fences or a whole-document wrapper (the shell page gives the document)."""
    text = FENCE.sub("", str(text or "").strip())
    body = re.search(r"<body[^>]*>(.*)</body>", text, re.S | re.I)
    if body:
        heads = "".join(re.findall(r"<style[^>]*>.*?</style>", text.split("<body", 1)[0], re.S | re.I))
        text = heads + body.group(1)
    return re.sub(r"</?(?:html|head|!doctype)[^>]*>", "", text, flags=re.I).strip()


def scripts(text: str) -> list:
    return re.findall(r"<script[^>]*>(.*?)</script>", text, re.S | re.I)


def js_errors(text: str, node: str | None = None) -> list:
    """Parse errors in the fragment's scripts (``node --check``), or [] when the machine has no node or none are found.
    A fragment without a script, or without window.onLine, is an error of its own."""
    found = []
    code = scripts(text)
    if not code:
        return ["the fragment has no <script>"]
    if "onLine" not in "".join(code):
        found.append("the script does not define window.onLine")
    node = node or shutil.which("node")
    if not node or not Path(node).exists():
        return found
    with tempfile.TemporaryDirectory(prefix="bie-free-") as folder:
        for n, body in enumerate(code, 1):
            path = Path(folder) / f"script-{n}.js"
            path.write_text(body, encoding="utf-8")
            done = subprocess.run([node, "--check", str(path)], capture_output=True, text=True, timeout=60)
            if done.returncode != 0:
                found.append(f"script {n}: " + (done.stderr or "").strip().replace(str(path), f"script-{n}.js")[-700:])
    return found


def voice_lines(page: str) -> list:
    """Each line's voice from a BIE film page of the same lines: [{"text", "seconds", "audio"}] in order."""
    start = page.index("const F=") + len("const F=")
    data = json.loads(page[start:page.index(";const NS=", start)])
    return [{"text": str(s.get("text") or ""), "seconds": float(s.get("dur") or 0), "audio": s.get("audio") or ""}
            for shot in data.get("shots") or [] for s in shot.get("sentences") or []]


SHELL = """<!doctype html><html lang="hi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data: blob:; media-src data: blob:;
style-src 'unsafe-inline'; script-src 'unsafe-inline'; font-src data:">
<title>__TITLE__</title>
<script>window.IMG=__IMG__;window.LINES=__LINES__;</script>
<style>
html,body{margin:0;height:100%;background:#0d1012;color:#eef;font:15px system-ui,sans-serif;overflow:hidden}
#wrap{position:absolute;inset:0 0 86px 0;display:flex;align-items:center;justify-content:center}
#stage{position:relative;width:1600px;height:900px;transform-origin:center center;overflow:hidden;background:#000}
#bar{position:absolute;left:0;right:0;bottom:0;height:86px;display:flex;align-items:center;gap:12px;padding:0 14px;
background:#14181b;box-sizing:border-box}
#line{flex:1;font-size:16px;line-height:1.35}
#tag{position:fixed;top:6px;left:8px;font-size:11px;color:#9ab;z-index:9;background:#0d1012cc;padding:2px 6px;border-radius:4px}
button{font:600 14px system-ui;padding:8px 14px;border-radius:999px;border:0;background:#2f7d6b;color:#fff}
#n{font-variant-numeric:tabular-nums;color:#9ab;min-width:58px}
</style></head><body>
<div id="tag">__LABEL__</div>
<div id="wrap"><div id="stage">__FRAGMENT__</div></div>
<div id="bar"><button id="play">Chalao</button><span id="n"></span><div id="line"></div></div>
<audio id="voice" preload="auto"></audio>
<script>
(function(){var AUDIO=__AUDIO__,stage=document.getElementById('stage'),au=document.getElementById('voice'),
line=document.getElementById('line'),num=document.getElementById('n'),btn=document.getElementById('play'),
cur=-1,t0=0,playing=false,timer=null;
function fit(){var w=innerWidth,h=innerHeight-86,s=Math.min(w/1600,h/900);stage.style.transform='scale('+s+')';}
addEventListener('resize',fit);fit();
function safe(f,a){try{if(typeof f==='function')f.apply(null,a);}catch(e){console.error(e);}}
function go(i){if(i<0||i>=LINES.length){playing=false;btn.textContent='Phir se';return;}
cur=i;t0=performance.now();line.textContent=LINES[i].text;num.textContent=(i+1)+' / '+LINES.length;
safe(window.onLine,[i,LINES[i].seconds]);clearTimeout(timer);
if(playing&&AUDIO[i]){au.src=AUDIO[i];au.play().catch(function(){timer=setTimeout(next,LINES[i].seconds*1000);});}
else if(playing){timer=setTimeout(next,LINES[i].seconds*1000);}}
function next(){if(playing)go(cur+1);}
au.addEventListener('ended',next);
btn.onclick=function(){if(playing){playing=false;au.pause();clearTimeout(timer);btn.textContent='Chalao';return;}
playing=true;btn.textContent='Roko';go(cur<0||cur>=LINES.length-1?0:cur);};
(function frame(){if(cur>=0){safe(window.onTime,[cur,(performance.now()-t0)/1000,LINES[cur].seconds]);}
requestAnimationFrame(frame);})();
window.FILM={go:function(i){go(i);},state:function(){return {line:cur};}};
go(0);})();
</script></body></html>"""


def page(frag: str, lines: list, images: dict, title: str) -> str:
    """The playable page: the maker's fragment on the stage, the voice line by line, outside loads blocked."""
    def js(value):
        return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")
    return (SHELL.replace("__TITLE__", title.replace("<", "")).replace("__LABEL__", LABEL)
            .replace("__IMG__", js(images)).replace("__LINES__", js([{"text": r["text"], "seconds": r["seconds"]} for r in lines]))
            .replace("__AUDIO__", js([r.get("audio") or "" for r in lines])).replace("__FRAGMENT__", frag))


def run(args, client, model, out: Path, summary: dict, *, read=None, draw=None, image_uri=None, vision_part=None,
        questions=None, node=None) -> None:
    """The free sample of each wanted film: plan, pictures, code, page; the summary says what the maker did."""
    import vm_studio
    read = read or vm_studio.read_bytes
    draw = draw or vm_studio.draw
    image_uri = image_uri or vm_studio.image_uri
    vision_part = vision_part or vm_studio.vision_part
    # film_list gives (the question plan, the wanted questions): job free1 iterated the pair and stopped on KeyError 'id'
    questions = questions if questions is not None else vm_studio.film_list(args)[1]
    folder = out / "free"
    folder.mkdir(parents=True, exist_ok=True)
    usage, rows = {"input_tokens": 0, "output_tokens": 0}, []

    def add(reply):
        for key in usage:
            usage[key] += int((reply.get("usage") or {}).get(key) or 0)

    for q in questions:
        qid = q["id"]
        texts = [str(x.get("roman") or "") for x in q.get("teacher_lines") or []]
        voiced = []
        if getattr(args, "voice_from", ""):
            voiced = voice_lines(read(args.voice_from, f"films/{qid}.html").decode("utf-8"))
        if len(voiced) != len(texts):            # no voice of the same lines: each line timed by its words
            voiced = [{"text": t, "seconds": round(max(2.0, len(t.split()) / 2.4), 1), "audio": ""} for t in texts]
        lines = [dict(v, text=t or v["text"]) for t, v in zip(texts, voiced)]
        row = {"qid": qid, "lines": len(lines), "pictures_asked": 0, "pictures_drawn": 0, "code_rounds": 0,
               "problems": []}
        title = (q.get("heading") or {}).get("title") or q.get("question") or qid
        reply = client.chat(model=model, messages=plan_messages(lines, title, getattr(args, "course", "")),
                            schema=PLAN_SCHEMA)
        add(reply)
        plan = parse_plan(reply.get("content", ""))
        row["pictures_asked"] = len(plan["pictures"])
        images, parts = {}, []
        for p in plan["pictures"]:
            target = folder / "img" / f"{qid}-{p['id']}.png"
            target.parent.mkdir(parents=True, exist_ok=True)
            try:
                done = draw(client, p["prompt"], target)
                saved = target.with_name(done["file"]) if isinstance(done, dict) and done.get("file") else target
                if not saved.exists():
                    raise FileNotFoundError(saved.name)
                images[p["id"]] = image_uri(saved)
                parts.append((p["id"], vision_part(saved, 1024)))
            except Exception as exc:              # a picture not drawn: the maker is told it has none by that id
                row["problems"].append(f"picture {p['id']} not drawn ({str(exc)[:100]})")
        row["pictures_drawn"] = len(images)
        convo = code_messages(lines, plan, parts)
        frag, errors = "", ["no answer"]
        for number in range(1, MAX_CODE_ROUNDS + 1):
            reply = client.chat(model=model, messages=convo, schema=None)
            add(reply)
            frag = fragment(reply.get("content", ""))
            errors = js_errors(frag, node)
            row["code_rounds"] = number
            if not errors:
                break
            convo = convo + [{"role": "assistant", "content": reply.get("content", "")},
                             {"role": "user", "content": FIX_PROMPT.format(errors="\n".join(errors))}]
        row["problems"] += errors
        row["code_chars"] = len(frag)
        (folder / f"{qid}-plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
        (folder / f"{qid}-fragment.html").write_text(frag, encoding="utf-8")
        (folder / f"{qid}.html").write_text(page(frag, lines, images, f"{title} · Codex ka khula namuna"), encoding="utf-8")
        rows.append(row)
    lines_md = ["# Codex ka khula namuna", "", LABEL, ""]
    for row in rows:
        lines_md.append(f"- **{row['qid']}** · {row['lines']} lines · tasveerein {row['pictures_drawn']}/{row['pictures_asked']} "
                        f"· code rounds {row['code_rounds']}" + (f" · kamiyan: {len(row['problems'])}" if row["problems"] else ""))
    (out / "FREE.md").write_text("\n".join(lines_md) + "\n", encoding="utf-8")
    summary.update(free=rows, usage=usage, model=model,
                   status="ok" if rows and not any(r["problems"] for r in rows) else ("needs_fix" if rows else "failed"))
