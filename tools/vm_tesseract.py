"""Tesseract on the VM without root (Navin, 11 December 2026, card: "BIE khud laaye"): the page reader reads words printed
as pictures with tesseract (``bie.brain.reading.ocr_reader``, PR #402); the GitHub live runs install it with apt
(PR #404), but the VM's ``bie`` user cannot. So the job runner fetches Ubuntu's own packages with ``apt-get download``
(apt checks each file against the archive's signed lists, as an install would), unpacks them with ``dpkg-deb -x`` into
``BIE_HOME/tools/tesseract`` and writes a small wrapper that points the program at its own libraries and language data.
Nothing is installed system-wide, nothing needs sudo, and a machine that already has tesseract uses its own.

    python3 tools/vm_tesseract.py [--home BIE_HOME]       prints the program to use, or why there is none

``ensure(home, run)`` returns ``{"tesseract": path or "", ...}``; the runner gives the path to each job as
``BIE_TESSERACT``. Tesseract is Apache-2.0; its English data (tesseract-ocr-eng) is Apache-2.0 too.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import shutil
import subprocess
from pathlib import Path

PACKAGES = ("tesseract-ocr", "tesseract-ocr-eng", "tesseract-ocr-osd")
WRAPPER = """#!/bin/sh
# BIE's tesseract, unpacked without root by tools/vm_tesseract.py
D="{root}"
export LD_LIBRARY_PATH="{libs}${{LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}}"
export TESSDATA_PREFIX="{tessdata}"
exec "$D/usr/bin/tesseract" "$@"
"""


def needed(run=subprocess.run) -> list:
    """The packages tesseract needs that this machine does not have installed, itself included."""
    done = run(["apt-cache", "depends", "--recurse", "--no-recommends", "--no-suggests", "--no-conflicts",
                "--no-breaks", "--no-replaces", "--no-enhances", *PACKAGES], capture_output=True, text=True, timeout=120)
    names = []
    for line in (done.stdout or "").splitlines():
        name = line.strip()
        if name and not line.startswith(" ") and not name.startswith("<") and name not in names:
            names.append(name)
    out = []
    for name in names:
        state = run(["dpkg-query", "-W", "-f=${db:Status-Abbrev}", name], capture_output=True, text=True, timeout=30)
        if not (state.returncode == 0 and (state.stdout or "").startswith("ii")):
            out.append(name)
    return out


def _works(path: str, run=subprocess.run) -> str:
    try:
        done = run([path, "--version"], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    text = (done.stdout or "") + (done.stderr or "")
    return text.splitlines()[0].strip() if done.returncode == 0 and "tesseract" in text.lower() else ""


def ensure(home: Path, run=subprocess.run, which=shutil.which, unpack: bool = True) -> dict:
    """The tesseract this machine can use: the system's, else BIE's own unpacked copy, made once (only with ``unpack``:
    the runner unpacks on the VM itself, never in a test or a CI runner)."""
    system = which("tesseract")
    if system and _works(system, run):
        return {"tesseract": system, "how": "system", "version": _works(system, run)}
    folder = Path(home) / "tools" / "tesseract"
    wrapper = folder / "tesseract"
    if wrapper.exists() and _works(str(wrapper), run):
        return {"tesseract": str(wrapper), "how": "unpacked earlier", "version": _works(str(wrapper), run)}
    if not unpack:
        return {"tesseract": "", "how": "none"}
    debs, root = folder / "debs", folder / "root"
    shutil.rmtree(folder, ignore_errors=True)
    debs.mkdir(parents=True)
    root.mkdir(parents=True)
    try:
        wanted = needed(run)
        if not wanted:
            return {"tesseract": "", "how": "failed", "error": "apt knows no tesseract packages here"}
        got = run(["apt-get", "download", *wanted], cwd=debs, capture_output=True, text=True, timeout=1800)
        if got.returncode != 0:
            return {"tesseract": "", "how": "failed", "error": f"apt-get download: {(got.stderr or '')[-300:]}"}
        for deb in sorted(debs.glob("*.deb")):
            run(["dpkg-deb", "-x", str(deb), str(root)], check=True, capture_output=True, timeout=300)
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        return {"tesseract": "", "how": "failed", "error": f"{type(exc).__name__}: {str(exc)[:300]}"}
    libs = ":".join(sorted(glob.glob(str(root / "usr" / "lib" / "*-linux-gnu"))) + [str(root / "usr" / "lib")])
    tessdata = next(iter(sorted(glob.glob(str(root / "usr" / "share" / "tesseract-ocr" / "*" / "tessdata")))), "")
    if not (root / "usr" / "bin" / "tesseract").exists() or not tessdata:
        return {"tesseract": "", "how": "failed", "error": "the unpacked packages hold no tesseract or no language data"}
    wrapper.write_text(WRAPPER.format(root=root, libs=libs, tessdata=tessdata), encoding="utf-8")
    wrapper.chmod(0o755)
    shutil.rmtree(debs, ignore_errors=True)
    version = _works(str(wrapper), run)
    if not version:
        return {"tesseract": "", "how": "failed", "error": "the unpacked tesseract does not run"}
    return {"tesseract": str(wrapper), "how": "unpacked now", "version": version, "packages": len(wanted)}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--home", default=os.environ.get("BIE_HOME") or "/var/lib/bie")
    args = parser.parse_args(argv)
    print(json.dumps(ensure(Path(args.home)), ensure_ascii=False))     # run by hand: unpacks
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
