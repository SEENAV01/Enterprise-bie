"""The bridge: BIE's own toolbox blocks inside a film (Raasta 2a, ROADMAP "Agreed on 9 December 2026").

BIE's old toolbox (``bie/brain/video/blocks/toolbox/``, Task 046a) holds demo-proven blocks: a graph drawn from its
equation, a chart, a wave, an ECG, a timeline, orbits, a map, a beam. They are React components written for Remotion and
were never joined to the film line (chhaya_film → studio_film → studio_player.html), so a film could not draw a graph.
The khaka readiness count (``docs/vision/khaka/TAIYAARI.md``) put this bridge first: 8 of 62 chapters ready today, 30
with it.

How it works:
* ``bie/brain/video/preview/main-bridge.tsx`` bundles the blocks that need only React, D3 and KaTeX with the small
  Remotion shim, and gives the player ``window.BIEBlocks.mount(el, name, data, {fps})`` → ``{seek, unmount}``;
* the bundle is built once (``build``) and kept in the almaari as ``bie-bridge.js`` with its licences and the hash of the
  sources it was built from, so a VM needs no npm packages and CI sees when it is out of date;
* a film sentence may carry ``block`` = {"name", "data", "box": [x0, y0, x1, y1] (percent of the frame), "on": word}:
  the player opens a panel there on the word and the block grows with the film's own time; the film page carries the
  bundle only when a sentence has a block (``film_almaari.with_libs``).
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PREVIEW = ROOT / "bie" / "brain" / "video" / "preview"
TOOLBOX = ROOT / "bie" / "brain" / "video" / "blocks" / "toolbox"
ALMAARI = ROOT / "bie" / "brain" / "almaari"
BUNDLE = ALMAARI / "bie-bridge.js"
LEDGER_NAME = "bie-bridge"
BAND_TOP = 82.0                      # where the subtitle band begins (chhaya_film.BAND_TOP)

# the blocks in the bundle and what their data must hold (the block's own code reads these keys)
BLOCKS = {
    "function_graph": ("x", "y"),
    "equation_steps": ("steps",),
    "xy_lines": ("series",),
    "wave": (),
    "signal_trace": (),
    "timeline_build": ("events",),
    "network_graph": ("nodes", "links"),
    "orbits": ("bodies",),
    "sky_dome": (),
    "beam_load": ("x", "deflection_m", "moment_Nm", "length", "at"),
    "heat_plate": (),
    "india_map": (),
}
# the files the bundle is built from: a change to any of them means the bundle must be built again
SOURCES = [PREVIEW / "main-bridge.tsx", PREVIEW / "remotion-lite.tsx", PREVIEW / "build.mjs", PREVIEW / "bridge-css.css",
           ROOT / "bie" / "brain" / "video" / "blocks" / "registry.ts", ROOT / "bie" / "brain" / "video" / "blocks" / "index.tsx",
           TOOLBOX / "common.tsx"] + [TOOLBOX / f"{n}.tsx" for n in ("maths", "charts", "signals", "timeline", "graphs",
                                                                      "astro", "mechanics", "maps")]
PACKAGES = ("react", "react-dom", "d3", "katex", "esbuild")


def sources_sha256() -> str:
    h = hashlib.sha256()
    for p in SOURCES:
        h.update(p.relative_to(ROOT).as_posix().encode() + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()


def ledger_entry() -> dict:
    ledger = json.loads((ALMAARI / "LICENCES.json").read_text(encoding="utf-8"))
    return next((x for x in ledger["libraries"] if x.get("name") == LEDGER_NAME), {})


def needs_bridge(data: dict) -> bool:
    """Whether a film's player data has a block anywhere (only then does the page carry the bundle)."""
    return any(t.get("block") for s in data.get("shots") or [] for t in s.get("sentences") or [])


def code() -> str:
    """The bundle's code with its licence line, ready to go inside a film page."""
    entry = ledger_entry()
    return (f"/*! {LEDGER_NAME} {entry.get('version', '')}: {entry.get('licence', '')}; {entry.get('copyright', '')} */\n"
            + BUNDLE.read_text(encoding="utf-8").replace("</", "<\\/"))


def problems(film: dict) -> list:
    """What is wrong with a film form's blocks: a name the bundle does not have, data without the keys its block reads,
    or a panel outside the frame or over the subtitles."""
    out = []
    for shot in film.get("shots") or []:
        for k, s in enumerate(shot.get("sentences") or [], 1):
            b = s.get("block")
            if not b:
                continue
            where = f"{shot.get('id') or 'shot'} sentence {k}"
            name = b.get("name")
            if name not in BLOCKS:
                out.append(f"{where}: block {name!r} is not one the film's bridge can draw ({', '.join(sorted(BLOCKS))})")
                continue
            data = b.get("data")
            if not isinstance(data, dict):
                out.append(f"{where}: block {name!r} has no data")
                continue
            missing = [key for key in BLOCKS[name] if key not in data]
            if missing:
                out.append(f"{where}: block {name!r} data lacks {', '.join(missing)}")
            box = b.get("box") or [8, 8, 92, 72]
            if len(box) != 4 or not (0 <= box[0] < box[2] <= 100 and 0 <= box[1] < box[3] <= BAND_TOP):
                out.append(f"{where}: block {name!r} box {box} must lie in the frame above the subtitles (y up to {BAND_TOP:g})")
            elif (box[2] - box[0]) < 30 or (box[3] - box[1]) < 25:
                out.append(f"{where}: block {name!r} box {box} is too small to read (at least 30 x 25 percent)")
    return out


def build(node_path: str = "", out: Path | None = None, run=subprocess.run) -> dict:
    """Build the bundle with esbuild (packages from NODE_PATH, pinned as of tools/npm_before.txt) and put it in the
    almaari with its ledger entry: the hash of the sources and of the bundle, and the packages' versions."""
    tries = [node_path, *os.environ.get("NODE_PATH", "").split(os.pathsep), "/opt/npm-tools/node_modules"]
    node_path = next((p for p in tries if p and all((Path(p) / q / "package.json").exists() for q in PACKAGES)), "")
    if not node_path:
        raise FileNotFoundError(f"no node_modules with {', '.join(PACKAGES)} (tried {tries})")
    work = Path(out or (ROOT / ".bridge-build"))
    work.mkdir(parents=True, exist_ok=True)
    run(["node", str(PREVIEW / "build.mjs"), str(work), "--bridge"], check=True, env={**os.environ, "NODE_PATH": node_path},
        capture_output=True, timeout=600)
    shutil.copyfile(work / "bridge.js", BUNDLE)
    (PREVIEW / "bridge-css.gen.ts").unlink(missing_ok=True)
    versions = {p: json.loads((Path(node_path) / p / "package.json").read_text(encoding="utf-8"))["version"] for p in PACKAGES}
    ledger_path = ALMAARI / "LICENCES.json"
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    entry = {"name": LEDGER_NAME, "version": "1",
             "licence": "MIT", "licences": {"react": "MIT", "react-dom": "MIT", "katex": "MIT", "d3": "ISC",
                                             "blocks": "BIE's own code"},
             "source": "bie/brain/video/preview/main-bridge.tsx built by bie/brain/film_bridge.build (esbuild)",
             "file": BUNDLE.name, "sha256": hashlib.sha256(BUNDLE.read_bytes()).hexdigest(),
             "sources_sha256": sources_sha256(), "packages": versions,
             "where": "inside a film page, only when a sentence draws a toolbox block (sentence block)",
             "copyright": "Copyright (c) Meta Platforms, Inc. and affiliates (React); Mike Bostock (D3); Khan Academy and "
                          "other contributors (KaTeX)"}
    ledger["libraries"] = [x for x in ledger["libraries"] if x.get("name") != LEDGER_NAME] + [entry]
    ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return entry


if __name__ == "__main__":
    print(json.dumps(build(), indent=2))
