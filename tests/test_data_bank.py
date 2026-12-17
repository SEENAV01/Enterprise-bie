"""The data bank's index (books part 5; tools/data_bank.py): one record per run, its verdict, its use, kept private."""
import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import data_bank  # noqa: E402

SUMMARY = {"schema": "bie.studio-run/1", "section": "studio", "stage": "film", "status": "needs_fix", "brain": "claude",
           "model": "opus, effort xhigh", "maker": "claude", "cost": {"total_inr": 0.0}, "minutes": 18.3,
           "usage": {"input_tokens": 0, "output_tokens": 0}, "problems": ["9 shots cut instead of diving", "x"],
           "film": "h11-6-3b",
           "chhaya": {"from": "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs/"
                              "vm-ch4-chhaya-1163-six-story-brain-studio"},
           "resumed": {"from": "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs/"
                               "vm-k17-film-1163b-k16-seekh-brain-studio"},
           "tools": {"python": "/var/lib/bie/voice-venv/bin/python"}}
FILES = [("SUMMARY.json", "a" * 40, 11818), ("film.mp4", "b" * 40, 15536336), ("pictures/baandh.png", "c" * 40, 90000),
         ("film.html", "d" * 40, 5360177)]


class OneRecordPerRun(unittest.TestCase):
    def test_a_run_becomes_one_clean_record(self):
        r = data_bank.record("vm-k18-film-1163b-k17-frame-brain-studio", FILES, SUMMARY)
        self.assertEqual(r["schema"], "bie.data-bank/2")
        self.assertEqual(r["where"], "blindtest-results:runs/vm-k18-film-1163b-k17-frame-brain-studio")
        self.assertEqual((r["what"]["stage"], r["what"]["subject"], r["status"], r["problems"]), ("film", "h11-6-3b",
                                                                                                  "needs_fix", 2))
        self.assertEqual((r["maker"]["brain"], r["cost_inr"], r["minutes"]), ("claude", 0.0, 18.3))
        self.assertEqual(r["came_from"], ["vm-ch4-chhaya-1163-six-story-brain-studio",
                                          "vm-k17-film-1163b-k16-seekh-brain-studio"])     # the chain back
        self.assertEqual(r["files"]["by_kind"], {"film": 1, "data": 1, "page": 1, "picture": 1})
        self.assertEqual(r["content"][0], {"path": "SUMMARY.json", "blob": "a" * 40, "bytes": 11818})
        self.assertNotIn("/var/lib/bie", json.dumps(r))      # the summary's other fields (paths, logins) stay out

    def test_no_run_is_for_training_until_navin_decides_and_a_voice_is_marked(self):
        r = data_bank.record("vm-kh6-khel-118-v2-brain-studio", FILES + [("voices/l1.wav", "e" * 40, 9000)], None)
        self.assertEqual(r["use"]["training"], "no")
        self.assertEqual((r["status"], r["what"]["section"]), ("no summary", "studio"))
        self.assertTrue(any("Navin's own" in m for m in r["marks"]))
        self.assertTrue(any("fake provider" in m for m in data_bank.record("x", [], {"fake": True})["marks"]))


class TrainingOrganisation(unittest.TestCase):
    """Navin, 17 December 2026: training eligibility per source and category (his lawyer's scope covers his own
    material, BIE's outputs, the AI-written parts and the NCERT book's parts), separate collections, and no information
    leaking between training and independent evaluation."""

    def test_each_run_is_in_exactly_one_collection(self):
        self.assertEqual(data_bank.record("vm-k18-film-1163b-k17-frame-brain-studio", FILES, SUMMARY)["collection"],
                         "visual")
        script = dict(SUMMARY, stage="script", chhaya=None, resumed=None)
        self.assertEqual(data_bank.record("vm-c3-script-brain-studio", FILES, script)["collection"], "teaching")
        self.assertEqual(data_bank.record("vm-fx8-photosynthesis-ch11-final-brain-studio", FILES, script)["collection"],
                         "correction")
        self.assertEqual(data_bank.record("vm-ab2-film-brain-studio", FILES, script)["collection"], "preference")
        self.assertEqual(data_bank.record("vm-demo-x-brain-studio", FILES, script)["collection"], "research")
        self.assertEqual(data_bank.record("vm-ocr2-kech102-ganit-brain-understand", [], {"section": "understand"})
                         ["collection"], "scientific")
        for r in (data_bank.record("vm-k18-film-1163b-k17-frame-brain-studio", FILES, SUMMARY),):
            self.assertIn(r["collection"], data_bank.COLLECTIONS)

    def test_eligible_is_not_verified_and_a_voice_or_a_failure_stays_out(self):
        r = data_bank.record("vm-k18-film-1163b-k17-frame-brain-studio", FILES, SUMMARY)
        e = r["use"]["eligible"]
        self.assertIn("lawyer", e["scope"])
        self.assertEqual(e["covers"], ["ai_written", "bie_output"])
        self.assertFalse(e["verified"])                          # no verdict of Navin's: eligible, not verified
        self.assertFalse(e["may_enter_a_set"])
        self.assertTrue(any("not checked clean" in x for x in e["kept_out_by"]))
        clean = dict(SUMMARY, status="ok", problems=[])
        passed = {"result": "passed", "by": "Navin", "words": "paas hai film"}
        r = data_bank.record("vm-b2-film-1163d-brain-studio", FILES, clean, passed)
        self.assertTrue(r["use"]["eligible"]["may_enter_a_set"])
        self.assertIn("navin", r["use"]["eligible"]["covers"])
        self.assertEqual(r["use"]["training"], "no")              # eligible is still not used: training is later
        voiced = data_bank.record("vm-b2-film-1163d-brain-studio", FILES + [("v.wav", "e" * 40, 9)], clean, passed)
        self.assertFalse(voiced["use"]["eligible"]["may_enter_a_set"])

    def test_no_file_is_shared_between_training_and_evaluation(self):
        a = data_bank.record("vm-k18-film-1163b-k17-frame-brain-studio", FILES, SUMMARY)
        b = dict(data_bank.record("vm-k19-film-brain-studio", [("film.mp4", "b" * 40, 1)], SUMMARY),
                 collection="evaluation")
        self.assertEqual(data_bank.leaks([a, b]), ["b" * 40])
        b["content"] = [{"path": "film.mp4", "blob": "f" * 40, "bytes": 1}]
        self.assertEqual(data_bank.leaks([a, b]), [])
        self.assertEqual(data_bank.summary([a, b])["leaks"], 0)


class NavinsVerdicts(unittest.TestCase):
    def test_a_locked_output_gives_its_runs_his_words(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.json.gz").write_bytes(gzip.compress(json.dumps({
                "source": "VM job k18-film-1163b-k17-frame (blindtest-results:runs/vm-k18-film-1163b-k17-frame-"
                          "brain-studio): the form by code from the chhaya of job ch4",
                "accepted": "Navin, 10 December 2026, 19:02: 'film b behtar hai passed'"}).encode()))
            (Path(d) / "b.json.gz").write_bytes(gzip.compress(json.dumps({"passed": {
                "what": "BIE's own game of NCERT Biology 11.8 (job kh6, Rs 0)", "when": "2026-12-14", "who": "Navin",
                "words": "yeh game passed hai"}}).encode()))
            (Path(d) / "c.json").write_text(json.dumps({"source": "job3"}))            # no verdict: not linked
            got = data_bank.verdicts(Path(d), runs=["vm-kh6-khel-118-v2-brain-studio", "vm-ch4-chhaya-1163-six-story-"
                                                    "brain-studio", "vm-kh60-other-brain-studio"])
        self.assertEqual(sorted(got), ["vm-k18-film-1163b-k17-frame-brain-studio", "vm-kh6-khel-118-v2-brain-studio"])
        self.assertIn("film b behtar hai passed", got["vm-k18-film-1163b-k17-frame-brain-studio"]["words"])
        self.assertEqual(got["vm-kh6-khel-118-v2-brain-studio"]["words"], "Navin, 2026-12-14: 'yeh game passed hai'")

    def test_the_real_locked_outputs_name_their_runs(self):
        got = data_bank.verdicts(runs=["vm-kh6-khel-118-v2-brain-studio"])
        for run in ("vm-k18-film-1163b-k17-frame-brain-studio", "vm-b2-film-1163d-fresh2-brain-studio",
                    "vm-kh6-khel-118-v2-brain-studio", "vm-studio-photosynthesis-q14-learned-brain-studio"):
            self.assertEqual(got[run]["by"], "Navin", run)
        self.assertNotIn("vm-ch4-chhaya-1163-six-story-brain-studio", got)              # k18's input, not k18


class ThePrivateBank(unittest.TestCase):
    def test_the_index_is_never_written_inside_the_public_repository(self):
        self.assertFalse(data_bank.outside_repo(ROOT / "tests" / "bank.jsonl"))
        self.assertTrue(data_bank.outside_repo(Path(tempfile.gettempdir()) / "bank.jsonl"))
        with self.assertRaises(SystemExit):
            data_bank.index(ROOT / "bank.jsonl")

    def test_the_summary_counts(self):
        records = [data_bank.record("a", FILES, SUMMARY), data_bank.record("b", [], None)]
        s = data_bank.summary(records)
        self.assertEqual((s["runs"], s["with_summary"], s["training_yes"], s["chained"]), (2, 1, 0, 1))
        self.assertEqual(s["by_kind"], {"film": 1, "other": 1})


COMMIT = "f3e8a0f79e3c7f15261fc521ddde4551b33428e4"
TREE = {"sha": COMMIT, "truncated": False, "tree": [
    {"path": "runs", "type": "tree", "sha": "t" * 40},
    {"path": "runs/vm-kh6-khel-118-v2-brain-studio/SUMMARY.json", "type": "blob", "sha": "a" * 40, "size": 120},
    {"path": "runs/vm-kh6-khel-118-v2-brain-studio/voices/l1.wav", "type": "blob", "sha": "b" * 40, "size": 9000},
    {"path": "runs/vm-x-brain-image/p.png", "type": "blob", "sha": "c" * 40, "size": 70},
    {"path": "README.md", "type": "blob", "sha": "d" * 40, "size": 5}]}


def fake_get(tree=TREE):
    calls = []

    def get(url):
        calls.append(url)
        if url.startswith("https://api.github.com/"):
            return json.dumps(tree).encode()
        if url.endswith("/SUMMARY.json"):
            return json.dumps(dict(SUMMARY, stage="khel", film="11.8")).encode()
        raise AssertionError(url)          # a picture, film or sound is never fetched
    return get, calls


class ThePrivateCopy(unittest.TestCase):
    """Navin, 17 December 2026: the index copied once to the VM's private storage: index only, restricted access, no
    media, no credentials; integrity, record count and permissions verified."""

    def test_the_public_endpoints_give_the_same_runs_as_git_without_any_media(self):
        get, calls = fake_get()
        runs = data_bank.from_api(COMMIT, get=get)
        self.assertEqual([n for n, _, _ in runs], ["vm-kh6-khel-118-v2-brain-studio", "vm-x-brain-image"])
        self.assertEqual(runs[0][1], [("SUMMARY.json", "a" * 40, 120), ("voices/l1.wav", "b" * 40, 9000)])
        self.assertEqual(runs[0][2]["stage"], "khel")
        self.assertIsNone(runs[1][2])                                   # no summary: none asked for
        self.assertEqual(len(calls), 2)                                 # one listing, one summary; nothing else
        self.assertTrue(all("@" not in c and "token" not in c for c in calls))

    def test_a_cut_listing_or_a_loose_ref_is_refused(self):
        get, _ = fake_get(dict(TREE, truncated=True))
        with self.assertRaises(SystemExit):
            data_bank.from_api(COMMIT, get=get)
        for bad in ("main", "f3e8a0f", COMMIT.upper(), ""):
            with self.assertRaises(SystemExit):
                data_bank.from_api(bad, get=fake_get()[0])

    def test_the_copy_is_owner_only_read_back_and_publishes_only_numbers(self):
        import os
        import stat
        with tempfile.TemporaryDirectory() as d:
            dest, out = Path(d) / "home" / "data_bank", Path(d) / "runs" / "bank-1"
            got = data_bank.private(dest, out, COMMIT, get=fake_get()[0])
            self.assertEqual(got["status"], "ok", got)
            self.assertEqual((got["records"], got["checks"]["records_read_back"]), (2, 2))
            self.assertEqual(got["modes"], {"folder": "0700", "index": "0600", "manifest": "0600", "versions": "0700"})
            self.assertTrue(got["owner_only"] and got["owned_by_runner"])
            raw = (dest / "index.jsonl").read_bytes()
            import hashlib
            self.assertEqual(got["sha256"], hashlib.sha256(raw).hexdigest())
            self.assertEqual(stat.S_IMODE(os.stat(dest / "index.jsonl").st_mode), 0o600)
            self.assertEqual(sorted(p.name for p in out.iterdir()), ["SUMMARY.json"])
            public = (out / "SUMMARY.json").read_text(encoding="utf-8")
            self.assertNotIn("vm-kh6-khel", public)                     # no run, file or word of the index
            self.assertNotIn("blob", public)
            self.assertEqual(json.loads(public)["numbers"]["runs"], 2)
            self.assertEqual([p.name for p in dest.iterdir() if p.name.startswith(".")], [])   # no half-written file
            again = data_bank.private(dest, out, COMMIT, get=fake_get()[0])
            self.assertEqual((again["sha256"], again["replaced_sha256"]), (got["sha256"], None))

    def _old_copy(self, dest: Path, extra: bool = False) -> str:
        """A copy as the first job left it: schema 1 records (no collection, no eligibility), its manifest."""
        import hashlib
        records = data_bank.build(data_bank.from_api(COMMIT, get=fake_get()[0]))
        for r in records:
            r["schema"] = "bie.data-bank/1"
            r.pop("collection", None)
            r["use"].pop("eligible", None)
        if extra:
            records.append(dict(records[0], id="vm-gone-brain-studio"))
        text = data_bank.text_of(records)
        dest.mkdir(parents=True)
        (dest / "index.jsonl").write_text(text, encoding="utf-8")
        (dest / "MANIFEST.json").write_text(json.dumps({"schema": "bie.data-bank-manifest/1", "runs_commit": COMMIT,
                                                        "records": len(records), "made_at": 1797470700.0}),
                                            encoding="utf-8")
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    def test_a_refresh_keeps_the_working_index_builds_apart_and_can_be_rolled_back(self):
        """Navin, 17 December 2026: preserve the working index, build and validate the new one separately, keep
        rollback possible."""
        import hashlib
        with tempfile.TemporaryDirectory() as d:
            dest, out = Path(d) / "home" / "data_bank", Path(d) / "runs" / "bank-2"
            old = self._old_copy(dest)
            got = data_bank.private(dest, out, COMMIT, get=fake_get()[0])
            self.assertEqual(got["status"], "ok", got)
            self.assertEqual(got["replaced_sha256"], old)
            self.assertTrue(got["compared"]["ok"])
            self.assertEqual((got["compared"]["added"], got["compared"]["removed"], got["compared"]["runs_changed"]),
                             (0, 0, 0))
            self.assertIn("collection", got["compared"]["new_fields"])
            kept = {hashlib.sha256(p.read_bytes()).hexdigest() for p in (dest / "versions").iterdir()}
            self.assertEqual(kept, {old, got["sha256"]})            # the old and the new, both kept
            self.assertFalse((dest / "staging").exists())
            manifest = json.loads((dest / "MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual([h["sha256"] for h in manifest["history"]], [old, got["sha256"]])
            self.assertEqual(manifest["history"][0]["schema"], "bie.data-bank/1")
            back = data_bank.rollback(dest, old)
            self.assertEqual(back["status"], "ok")
            self.assertEqual(hashlib.sha256((dest / "index.jsonl").read_bytes()).hexdigest(), old)
            with self.assertRaises(SystemExit):
                data_bank.rollback(dest, "0" * 64)

    def test_a_refresh_that_would_change_the_runs_leaves_the_working_index_as_it_was(self):
        import hashlib
        with tempfile.TemporaryDirectory() as d:
            dest, out = Path(d) / "home" / "data_bank", Path(d) / "runs" / "bank-3"
            old = self._old_copy(dest, extra=True)                  # the same commit cannot lose a run
            got = data_bank.private(dest, out, COMMIT, get=fake_get()[0])
            self.assertEqual(got["status"], "failed")
            self.assertFalse(got["checks"]["refresh_changes_no_run"])
            self.assertEqual(got["compared"]["removed"], 1)
            self.assertEqual(hashlib.sha256((dest / "index.jsonl").read_bytes()).hexdigest(), old)
            self.assertIn("left as it was", got["error"])
            self.assertFalse((dest / "staging").exists())

    def test_the_copy_is_never_kept_in_the_repository_or_the_published_folder(self):
        with tempfile.TemporaryDirectory() as d:
            for dest, out in ((ROOT / "bank", Path(d) / "out"), (Path(d) / "x", Path(d) / "x"),
                              (Path(d) / "x" / "bank", Path(d) / "x")):
                with self.subTest(dest=str(dest)), self.assertRaises(SystemExit):
                    data_bank.private(dest, out, COMMIT, get=fake_get()[0])

    def test_a_failure_is_reported_not_hidden(self):
        def down(url):
            raise OSError("no network")
        with tempfile.TemporaryDirectory() as d:
            got = data_bank.private(Path(d) / "bank", Path(d) / "out", COMMIT, get=down)
            self.assertEqual(got["status"], "failed")
            self.assertIn("no network", got["error"])
            self.assertFalse((Path(d) / "bank" / "index.jsonl").exists())

if __name__ == "__main__":
    unittest.main()
