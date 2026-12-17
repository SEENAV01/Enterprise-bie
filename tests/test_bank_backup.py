"""Encrypted, versioned backups of the data bank (tools/bank_backup.py; Navin, 17 December 2026): sealed to a public
lock only, never a master key on the machine, versions never replaced or deleted, every place verified, any kind of
place behind one small interface."""
import hashlib
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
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

    def test_a_master_key_is_refused_on_the_machine(self):
        with tempfile.TemporaryDirectory() as d:
            home = home_with(Path(d), [], str(self.key))                    # the secret key in place of the lock
            with self.assertRaises(bank_backup.BackupError):
                bank_backup.recipients_of(home)
            (home / "backup" / "config.json").write_text(json.dumps({"targets": [], "x": str(self.key)}))
            with self.assertRaises(bank_backup.BackupError):
                bank_backup.config_of(home)
            out = bank_backup.setup(home, "vault", "git@github.com:o/r.git", str(self.key), Path(d) / "out")
            self.assertEqual(out["status"], "failed")
            self.assertNotIn("AGE-SECRET-KEY", json.dumps(out))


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


class Setup(unittest.TestCase):
    def test_setup_makes_the_places_own_key_pins_the_host_and_publishes_only_public_lines(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            host_line = "example.org " + bank_backup.make_key(tmp / "host", "test-host").rsplit(" ", 1)[0]
            lock = str(x25519.Identity.generate().to_public())
            home = tmp / "home"
            out = bank_backup.setup(home, "vault", "git@example.org:navin/bie-vault.git", lock, tmp / "out",
                                    scan=lambda h: host_line)
            self.assertEqual(out["status"], "ok", out)
            self.assertTrue(out["deploy_key"].startswith("ssh-ed25519 "))
            key = home / "backup" / "keys" / "vault_ed25519"
            self.assertEqual(stat.S_IMODE(os.stat(key).st_mode), 0o600)
            self.assertNotIn("PRIVATE KEY", (tmp / "out" / "SUMMARY.json").read_text())
            cfg = json.loads((home / "backup" / "config.json").read_text())
            self.assertEqual([t["name"] for t in cfg["targets"]], ["vault"])
            self.assertEqual(bank_backup.recipients_of(home), [lock])

    def test_github_is_trusted_only_with_its_published_fingerprint(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            fake = "github.com " + bank_backup.make_key(tmp / "fake", "test-fake").rsplit(" ", 1)[0]
            with self.assertRaises(bank_backup.BackupError):
                bank_backup.pin_host("github.com", tmp / "hosts", scan=lambda h: fake)
            self.assertFalse((tmp / "hosts").exists())


class ThePage(unittest.TestCase):
    def test_the_restore_page_needs_no_network(self):
        page = bank_backup.PAGE.read_text(encoding="utf-8")
        self.assertIn("age-encryption 0.3.1", page)
        for word in ("fetch(", "XMLHttpRequest", "<script src=", "localStorage", "sendBeacon", "WebSocket"):
            self.assertNotIn(word, page, word)


if __name__ == "__main__":
    unittest.main()
