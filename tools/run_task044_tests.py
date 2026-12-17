"""Task 044 offline test lane: the Codex maker route (fake codex executable: success, schema error, plan-limit
stop, sign-in missing), its cost-guard preflight and the private-machine job runner — plus the Task 043, 039 and
038 lanes it builds on. No network, no keys, no ChatGPT sign-in.

Writes a producer-lane receipt ({"summary", "results"}) that tools/ci_failure_annotation.py can read.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from run_task038_tests import AFFECTED, NEW as TASK038, run_file  # noqa: E402
from run_task039_tests import NEW as TASK039  # noqa: E402
from run_task043_tests import NEW as TASK043  # noqa: E402

# the VM runner's image and look sections (Task 046 one-shot; PR #77 added the file but no lane ran it)
# and the one-time voice upload page (P1-D voice, Navin 5 November 2026)
# and the course studio (Navin, 18 November 2026): VM job section "studio", stage "questions"
NEW = ("tests/test_task044_codex.py", "tests/test_task046_vm_image.py", "tests/test_task046_vm_voice.py",
       "tests/test_studio_questions.py", "tests/test_studio_films.py", "tests/test_studio_games.py",
       "tests/test_studio_book.py", "tests/test_studio_pyq.py", "tests/test_studio_dub.py",
       "tests/test_brain_reading.py",      # BIE's code reader (Navin, 21 November 2026: "book ko dekh bhi sake")
       "tests/test_studio_naksha.py",      # the chapter file and the teaching naksha ("Naksha pehle")
       "tests/test_studio_script.py",      # the chapter's script ("poore chapter ki ek script")
       "tests/test_look_test.py",          # cutaway styles and the look test ("visuals asli banane the")
       "tests/test_film_parts.py",         # a picture's parts that move (routeS: "AI tasveer + SAM 2")
       "tests/test_aatma.py",              # aatma ki almaari: a passed film's ways, kept without its subject's words
       "tests/test_script_writer.py",      # the script writer's skill and self-check ("hubahu tumhare jaisi script")
       # the books' registers the writer's self-check runs (Raasta 2d ii; part 4, 11 December 2026: none ran in CI before)
       "tests/test_ank.py", "tests/test_hisaab.py", "tests/test_naam.py", "tests/test_taaza.py",
       "tests/test_kitab_jaanch.py", "tests/test_tathya.py", "tests/test_mel.py",
       "tests/test_jeev.py",             # the scientific names, GBIF Backbone Taxonomy (part 5)
       "tests/test_rasayan.py",          # the chemical names through OPSIN (16 December 2026)
       "tests/test_data_bank.py",        # the data bank's index, one record per run (16 December 2026)
       "tests/test_bank_backup.py",      # its encrypted, versioned backups to places Navin controls (17 December 2026)
       "tests/vault/test_bank_backup_seal.py",  # their sealing and places: needs pyrage, which this lane installs and
                                                # the canonical gates' pinned profiles do not carry
       "tests/vault/test_vault_page_browser.py",  # the shipped vault page in a real offline browser: key, key file,
                                                  # restore, handover, broken versions (Astra, 18 December 2026)
       "tests/test_sach.py",             # settled science on films and the mutation test (17 December 2026; ran only
                                         # locally before)
       "tests/test_gyaan.py",            # claims checked against knowledge kept as data (17 December 2026)
       "tests/test_band.py",             # Class 12 NCERT held back for the Unseen Chapter Challenge (16 December 2026)
       "tests/test_vm_tesseract.py",     # the VM's own tesseract, unpacked without root (Navin, 11 December 2026)
       "tests/test_mutation_heldout.py", # the frozen-checker mutation test, held-out mistakes (17 December 2026, 12:15)
       "tests/test_screen_words.py",     # words a phone can read, in their thing's colour (part 6)
       "tests/test_studio_marks.py",     # a symbol's small letters drawn small on every screen (A_y, 16 December 2026)
       "tests/test_kriya_kosh.py",       # a line's verb says how its thing moves (part 6, step 2)
       "tests/test_bhaav.py",            # feelings at a few turns, said in a thing's own voice (part 6, step 3)
       "tests/test_jagah.py",            # one placement engine: true places, nothing hidden, no heap (part 6, step 4)
       "tests/test_khel.py",             # the section's game on the film's picture, its checks and page (part 6, step 5)
       "tests/test_khel_world.py",       # the game's world built by code from the film's picture and the brain's points
       "tests/test_vm_claude_khel.py")   # stage khel of the Claude maker: plan, check, world, page, play, review


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    rows = [run_file(path) for path in NEW + TASK043 + TASK039 + TASK038 + AFFECTED]
    totals = {key: sum(row[key] for row in rows) for key in ("tests", "failures", "errors", "skips")}
    passed = totals["failures"] == totals["errors"] == 0 and all(row["tests"] > 0 for row in rows)
    summary = {"lane": "task044", "passed": passed, **totals, "files": len(rows), "evidence_kind": "TECHNICAL_TEST",
               "product_accepted": False}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"summary": summary, "results": rows}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
