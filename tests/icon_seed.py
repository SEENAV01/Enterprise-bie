"""Puts the icons the canvas tests draw into BIE's asset cache before they run, so the tests need no network (GitHub's
raw server refused them for over a minute on CI, 25 December 2026; tests/fixtures/icon_cache/README.md)."""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent / "fixtures" / "icon_cache"


def seed() -> int:
    from bie.toolbox import sources
    cache, n = sources.cache_dir(), 0
    for f in sorted(HERE.glob("*.svg")):
        dest = cache / f.name
        if not dest.exists() or dest.stat().st_size == 0:
            shutil.copyfile(f, dest)
            n += 1
    return n
