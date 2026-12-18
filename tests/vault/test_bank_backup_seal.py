"""Sealing and places of the data bank's encrypted backups (tools/bank_backup.py; Navin, 17 December 2026): sealed to a
public lock only, only the master key opens it, versions never replaced or deleted, every place verified.

These tests need pyrage (age encryption), which the canonical gates' pinned profiles do not carry, so they live
outside the folders those gates collect and run in the task044 lane, where pyrage 1.4.0 is installed
(tools/run_task044_tests.py; tests/test_bank_backup.py checks that they stay there)."""
import hashlib
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import bank_backup  # noqa: E402
import pyrage  # noqa: E402
from pyrage import x25519  # noqa: E402

INDEX = "".join(json.dumps({"schema": "bie.data-bank/2", "id": f"vm-r{i}-brain-studio"}) + "\n" for i in range(5))


def bank(folder: Path, index: str = INDEX) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.jsonl").write_text(index, encoding="utf-8")
    (folder / "MANIFEST.json").write_text(json.dumps({"schema": "bie.data-bank-manifest/2", "records": 5,
                                                      "sha256": hashlib.sha256(index.encode()).hexdigest()}),
                                          encoding="utf-8")
    return folder


def home_with(tmp: Path, targets: list, lock: str) -> Path:
    home = tmp / "home"
    (home / "backup").mkdir(parents=True)
    (home / "backup" / "config.json").write_text(json.dumps({"targets": targets}), encoding="utf-8")
    (home / "backup" / "recipients.txt").write_text(lock + "\n", encoding="utf-8")
    return home


class Sealing(unittest.TestCase):
    def setUp(self):
        self.key = x25519.Identity.generate()            # a test key, standing in for Navin's (never on a machine)
        self.lock = str(self.key.to_public())

    def test_only_the_index_and_manifest_are_sealed_and_only_the_master_key_opens_them(self):
        with tempfile.TemporaryDirectory() as d:
            version, files = bank_backup.seal(bank(Path(d) / "bank"), [self.lock], made_at=1797480000.0)
            self.assertEqual(sorted(files), ["CHECK.json.age", "MANIFEST.json.age", "index.jsonl.age", "meta.json"])
            self.assertTrue(version.startswith("20261217T"))
            self.assertEqual(pyrage.decrypt(files["index.jsonl.age"], [self.key]).decode(), INDEX)
            check = json.loads(pyrage.decrypt(files["CHECK.json.age"], [self.key]))
            self.assertEqual((check["records"], check["index_sha256"]), (5, hashlib.sha256(INDEX.encode()).hexdigest()))
            meta = json.loads(files["meta.json"])
            self.assertEqual(meta["files"]["index.jsonl.age"]["sha256"],
                             hashlib.sha256(files["index.jsonl.age"]).hexdigest())
            self.assertNotIn(b"vm-r0", files["meta.json"])                   # nothing of the index in the clear
            other = x25519.Identity.generate()
            with self.assertRaises(pyrage.DecryptError):
                pyrage.decrypt(files["index.jsonl.age"], [other])

    def test_a_manifest_that_does_not_match_its_index_is_not_sealed(self):
        with tempfile.TemporaryDirectory() as d:
            b = bank(Path(d) / "bank")
            (b / "index.jsonl").write_text(INDEX + "{}\n", encoding="utf-8")
            with self.assertRaises(bank_backup.BackupError):
                bank_backup.seal(b, [self.lock])


class Places(unittest.TestCase):
    def setUp(self):
        self.key = x25519.Identity.generate()
        self.lock = str(self.key.to_public())

    def test_two_independent_places_each_get_every_version_and_nothing_is_replaced(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            targets = [{"name": "usb", "kind": "folder", "path": str(tmp / "usb")},
                       {"name": "disk", "kind": "folder", "path": str(tmp / "disk")}]
            home, b = home_with(tmp, targets, self.lock), bank(tmp / "bank")
            first = bank_backup.backup(home, b, tmp / "out1", made_at=1797480000.0)
            self.assertEqual(first["status"], "ok", first)
            self.assertEqual(first["places"], {"usb": "ok", "disk": "ok"})
            again = bank_backup.backup(home, b, tmp / "out2", made_at=1797480500.0)     # nothing changed in the bank
            self.assertEqual((again["status"], again.get("unchanged")), ("ok", True))
            usb = bank_backup.FolderTarget("usb", str(tmp / "usb"))
            with self.assertRaises(bank_backup.BackupError):                           # a version is never replaced
                usb.put(first["version"], {"meta.json": b"{}"}, {})
            later = bank_backup.backup(home, bank(tmp / "bank", INDEX.replace("r4", "r9")), tmp / "out3",
                                       made_at=1797490000.0)
            self.assertEqual(later["status"], "ok")
            for place in ("usb", "disk"):
                self.assertEqual(len(list((tmp / place / "versions").iterdir())), 2)
                self.assertEqual(len((tmp / place / "LEDGER.jsonl").read_text().splitlines()), 2)
                self.assertTrue((tmp / place / "README.md").exists())
                self.assertEqual((tmp / place / "restore.html").read_bytes(), bank_backup.PAGE.read_bytes())
            public = (tmp / "out3" / "SUMMARY.json").read_text()
            self.assertNotIn("vm-r", public)                                  # numbers only, never the index
            ok = bank_backup.verify(home, tmp / "out4")
            self.assertEqual(ok["status"], "ok", ok)

    def test_a_deleted_or_replaced_version_is_found(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            home = home_with(tmp, [{"name": "usb", "kind": "folder", "path": str(tmp / "usb")}], self.lock)
            got = bank_backup.backup(home, bank(tmp / "bank"), tmp / "out", made_at=1797480000.0)
            v = tmp / "usb" / "versions" / got["version"]
            (v / "index.jsonl.age").write_bytes(b"age-encryption.org/v1\nchanged")
            self.assertEqual(bank_backup.verify(home, tmp / "o2")["places"]["usb"]["changed"], [got["version"]])
            for p in v.iterdir():
                p.unlink()
            v.rmdir()
            report = bank_backup.verify(home, tmp / "o3")
            self.assertEqual(report["status"], "failed")
            self.assertEqual(report["places"]["usb"]["missing"], [got["version"]])

    def test_a_backup_that_changed_nothing_is_not_a_verification(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            home = home_with(tmp, [{"name": "usb", "kind": "folder", "path": str(tmp / "usb")}], self.lock)
            b = bank(tmp / "bank")
            bank_backup.backup(home, b, tmp / "o1", made_at=1797480000.0)
            again = bank_backup.backup(home, b, tmp / "o2", made_at=1797480100.0)
            self.assertTrue(again["unchanged"])
            self.assertIn("not run", again["verification"])
            ok = bank_backup.verify(home, None)
            self.assertEqual((ok["status"], ok["verified"], ok["verified_versions"]), ("ok", True, 1))

    def test_an_offline_restore_gives_back_the_same_bytes_and_refuses_what_is_not_whole(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            b = bank(tmp / "bank")                                       # dummy records, a throwaway key
            original = {n: (b / n).read_bytes() for n in ("index.jsonl", "MANIFEST.json")}
            version, files = bank_backup.seal(b, [self.lock], made_at=1797480000.0)
            good = bank_backup.restore_check(files, [self.key], original)
            self.assertTrue(good["ok"], good)
            self.assertEqual((good["records"], good["index_sha256"]), (5, hashlib.sha256(INDEX.encode()).hexdigest()))
            other = x25519.Identity.generate()
            self.assertFalse(bank_backup.restore_check(files, [other])["ok"])          # not the master key
            null_check = dict(files, **{"CHECK.json.age": pyrage.encrypt(b"null", [self.key.to_public()])})
            meta = json.loads(files["meta.json"])
            meta["files"]["CHECK.json.age"] = {"sha256": hashlib.sha256(null_check["CHECK.json.age"]).hexdigest(),
                                               "bytes": len(null_check["CHECK.json.age"])}
            null_check["meta.json"] = json.dumps(meta).encode()
            got = bank_backup.restore_check(null_check, [self.key])
            self.assertFalse(got["ok"])
            self.assertIn("CHECK is not a whole object", got["problems"])
            changed = dict(original, **{"index.jsonl": original["index.jsonl"] + b" "})
            self.assertFalse(bank_backup.restore_check(files, [self.key], changed)["ok"])

    def test_restore_refuses_incomplete_or_inconsistent_metadata_with_a_reason(self):
        """Astra (17 December 2026): with the same sealed files, a meta.json without its version, or with a changed
        name, passed, and a cut-off one raised. Each must fail with a reason, never pass and never raise."""
        with tempfile.TemporaryDirectory() as d:
            b = bank(Path(d) / "bank")
            version, files = bank_backup.seal(b, [self.lock], made_at=1797480000.25)
            meta = json.loads(files["meta.json"])
            self.assertEqual(version, bank_backup.version_name(meta["made_at"], files["index.jsonl.age"]))
            stamp, digest = version.split("-")
            variants = {
                "no version": {k: v for k, v in meta.items() if k != "version"},
                "a later second in the name": dict(meta, version=stamp[:-3] + "59Z-" + digest),
                "another digest in the name": dict(meta, version=stamp + "-" + "0" * 12),
                "the time moved an hour": dict(meta, made_at=meta["made_at"] + 3600),
                "the time as text": dict(meta, made_at=str(meta["made_at"])),
                "no locks": dict(meta, recipients=[]),
                "a fourth file": dict(meta, files=dict(meta["files"], **{"extra.age": meta["files"]["CHECK.json.age"]})),
                "a file record without its size": dict(meta, files=dict(meta["files"], **{
                    "MANIFEST.json.age": {"sha256": meta["files"]["MANIFEST.json.age"]["sha256"]}})),
            }
            raw = {name: json.dumps(m).encode() for name, m in variants.items()}
            raw.update({"cut off": files["meta.json"][:40], "empty": b"", "a list": b"[]", "not UTF-8": b"\xff\xfe{}"})
            for name, meta_bytes in raw.items():
                with self.subTest(case=name):
                    got = bank_backup.restore_check(dict(files, **{"meta.json": meta_bytes}), [self.key])
                    self.assertFalse(got["ok"], name)
                    self.assertTrue(got["problems"], name)
            self.assertTrue(bank_backup.restore_check(files, [self.key])["ok"])

    def test_a_git_place_only_adds_and_reads_back_and_never_forces(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            remote = tmp / "vault.git"
            subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], check=True)
            t = bank_backup.GitTarget("vault", "git@github.com:o/r.git", str(tmp / "k"), str(tmp / "work"),
                                      str(tmp / "hosts"))
            t.url = str(remote)                                               # a local remote stands in for GitHub
            version, files = bank_backup.seal(bank(tmp / "bank"), [self.lock], made_at=1797480000.0)
            t.put(version, files, {"version": version})
            log = subprocess.run(["git", "-C", str(remote), "log", "--oneline", "main"], capture_output=True, text=True)
            self.assertEqual(len(log.stdout.splitlines()), 1)
            with self.assertRaises(bank_backup.BackupError):
                t.put(version, files, {"version": version})
            source = (ROOT / "tools" / "bank_backup.py").read_text(encoding="utf-8")
            self.assertNotIn("--force", source.replace('"never --force"', "").replace("never --force", ""))
            self.assertNotIn("rmtree", source)                                # no delete code at all
            self.assertNotIn("unlink", source)


class RemoteReadBack(unittest.TestCase):
    """Astra (18 December 2026): after a good backup, an emptied remote or a renamed main still verified ok because the
    machine's own checkout answered. Verification now reads only from the commit the remote advertises."""

    def setUp(self):
        self.key = x25519.Identity.generate()
        self.lock = str(self.key.to_public())
        self.d = tempfile.TemporaryDirectory()
        self.tmp = Path(self.d.name)
        self.remote = self.tmp / "vault.git"
        self.git("init", "-q", "--bare", "-b", "main", str(self.remote))
        self.home = home_with(self.tmp, [dict(name="vault", kind="git")], self.lock)

    def tearDown(self):
        self.d.cleanup()

    def git(self, *args):
        return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout

    def target(self, work: str = "work"):
        t = bank_backup.GitTarget("vault", "git@github.com:o/r.git", str(self.tmp / "k"), str(self.tmp / work),
                                  str(self.tmp / "hosts"))
        t.url = str(self.remote)                                              # a local remote stands in for GitHub
        return t

    def run_with(self, t, what, *args):
        from unittest.mock import patch
        with patch.object(bank_backup, "targets_of", return_value=[t]):
            return what(self.home, *args, self.tmp / "out")

    def test_a_first_install_is_empty_and_the_first_backup_reads_back_from_a_clean_copy(self):
        self.assertEqual(self.run_with(self.target(), bank_backup.verify)["status"], "empty")
        done = self.run_with(self.target(), bank_backup.backup, bank(self.tmp / "bank"))
        self.assertEqual(done["status"], "ok", done.get("error"))
        for work in ("work", "fresh-1", "fresh-2"):                          # the writer's copy, then clean ones
            got = self.run_with(self.target(work), bank_backup.verify)
            self.assertEqual((got["status"], got["verified"], got["verified_versions"]), ("ok", True, 1), work)

    def lose_main(self, case: str):
        t = self.target()
        self.assertEqual(self.run_with(t, bank_backup.backup, bank(self.tmp / "bank"))["status"], "ok")
        self.assertEqual(self.run_with(t, bank_backup.verify)["status"], "ok")
        if case == "emptied":
            self.remote.rename(self.tmp / "kept.git")
            self.git("init", "-q", "--bare", "-b", "main", str(self.remote))
        else:
            self.git("-C", str(self.remote), "branch", "-m", "main", "archive")
        self.assertFalse(self.git("ls-remote", "--heads", str(self.remote), "main").strip())
        got = self.run_with(t, bank_backup.verify)                             # the same warm working copy
        self.assertEqual((got["status"], got["verified"], got["verified_versions"]), ("failed", False, 0))
        self.assertEqual(got["places"]["vault"]["missing"], [bank_backup._ledger(self.home)[0]["version"]])
        again = self.run_with(t, bank_backup.backup, bank(self.tmp / "bank2", INDEX.replace("r4", "r9")))
        self.assertEqual(again["status"], "failed")                            # history is never recreated from a cache
        self.assertFalse(self.git("ls-remote", "--heads", str(self.remote), "main").strip())

    def test_an_emptied_remote_fails_even_with_a_warm_copy(self):
        self.lose_main("emptied")

    def test_a_renamed_main_fails_even_with_a_warm_copy(self):
        self.lose_main("renamed")

    def test_a_remote_that_cannot_be_asked_fails_closed(self):
        t = self.target()
        self.assertEqual(self.run_with(t, bank_backup.backup, bank(self.tmp / "bank"))["status"], "ok")
        self.remote.rename(self.tmp / "gone.git")                             # unreachable, not empty
        got = self.run_with(t, bank_backup.verify)
        self.assertEqual((got["status"], got["verified"]), ("failed", False))
        self.assertIn("could not be asked", got["error"])
        fresh = self.run_with(self.target("fresh"), bank_backup.verify)       # even on a first look from nothing
        self.assertEqual(fresh["status"], "failed")

    def test_a_cached_copy_is_never_pushed_to_an_empty_remote(self):
        t = self.target()
        self.assertEqual(self.run_with(t, bank_backup.backup, bank(self.tmp / "bank"))["status"], "ok")
        self.remote.rename(self.tmp / "kept.git")
        self.git("init", "-q", "--bare", "-b", "main", str(self.remote))
        version, files = bank_backup.seal(bank(self.tmp / "bank3", INDEX.replace("r1", "r7")), [self.lock],
                                          made_at=1797490000.0)
        with self.assertRaises(bank_backup.BackupError):
            t.put(version, files, {"version": version})
        self.assertFalse(self.git("ls-remote", "--heads", str(self.remote), "main").strip())

    def test_the_setup_fails_out_loud_when_its_last_read_check_fails(self):
        script = (ROOT / "deployment" / "codex-vm" / "bie-vault-setup").read_text(encoding="utf-8")
        tail = script[script.index("git ls-remote"):]
        self.assertIn("exit 1", tail[tail.index("else"):])


if __name__ == "__main__":
    unittest.main()
