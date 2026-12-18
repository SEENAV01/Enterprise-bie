"""Encrypted, versioned backups of the data bank's private index, to places Navin controls (Navin, 17 December 2026).

His decision (17 December 2026, card and notes): a separate private GitHub repository for encrypted data bank
backups, approved for the current encrypted index and manifest only. In his words: "Do not hardcode GitHub as BIE's
permanent backup or data storage infrastructure. Keep the backup mechanism provider-independent, portable and
configurable"; "The master decryption key remains exclusively under my control. Never expose it to AI agents, GitHub
Secrets, application logs or the VM"; "protect historical backups against accidental deletion or replacement";
"Maintain versioned backups, integrity verification, rollback and an isolated restore test"; "Preserve the ability to
maintain multiple independent backups"; no paid service, nothing destructive.

How it keeps those promises:
- **The key.** Files are sealed with age (X25519, https://age-encryption.org/v1) to *recipients*: public locks
  (``age1…``). The machine holds only those. The master key (``AGE-SECRET-KEY-1…``) is made and kept by Navin, in
  his browser (the vault page); this tool refuses any configuration that holds one. A backup is opened only in his
  browser (restore test) or handed over to a new machine's own lock from there.
- **What is sealed.** Only the bank's ``index.jsonl`` and ``MANIFEST.json`` (his approved scope), plus a sealed
  ``CHECK.json`` with their plain hashes and record count. In the clear: ``meta.json`` with each sealed file's hash
  and size, and the ledger. Nothing else is ever written to a backup place.
- **Versions.** Every backup is a new folder ``versions/<UTC time>-<hash>/``; nothing is replaced or deleted, ever:
  there is no delete code. ``LEDGER.jsonl`` lists every version; the machine keeps its own ledger too.
- **Integrity.** age refuses a changed file. ``verify`` checks, for every place, that every version the machine's
  ledger knows is still there with the same sealed bytes: a version deleted or replaced is reported, never hidden.
- **Places.** A place is a *target* in ``config.json``: ``git`` (any git remote over SSH, today Navin's private
  ``bie-vault`` repository with a deploy key that can reach only it) and ``folder`` (any local or mounted path:
  another disk, a mounted Drive or object store). Several targets give several independent backups; a new kind of
  place is a new class with ``put``, ``files`` and ``name``, and nothing else in BIE changes.
- **Portability.** Each place also gets ``README.md`` and ``restore.html`` (the vault page): a place alone, with the
  master key, is enough to restore anywhere.

    python3 tools/bank_backup.py setup  --home DIR --name vault --url git@github.com:OWNER/REPO.git --recipient age1…
    python3 tools/bank_backup.py backup --home DIR --bank DIR/data_bank --out RUN_FOLDER
    python3 tools/bank_backup.py verify --home DIR --out RUN_FOLDER
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ("index.jsonl", "MANIFEST.json")          # the approved scope: the bank's index and manifest only
SEALED = tuple(f"{n}.age" for n in FILES) + ("CHECK.json.age",)
PLAIN = ("meta.json",)
PLACE_FILES = ("LEDGER.jsonl", "README.md", "restore.html")
RECIPIENT = re.compile(r"^age1[0-9a-z]{58}$")
SECRET = re.compile(r"AGE-SECRET-KEY-", re.I)
GIT_URL = re.compile(r"^git@[a-z0-9.-]+:[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\.git$")
NAME = re.compile(r"^[a-z][a-z0-9-]{0,30}$")
VERSION = re.compile(r"^\d{8}T\d{6}Z-[0-9a-f]{12}$")
HEX = re.compile(r"^[0-9a-f]{64}$")
# GitHub's published SSH host key fingerprints (docs.github.com, "GitHub's SSH key fingerprints"); a git target on
# github.com is reached only when the key the host shows matches
HOST_FINGERPRINTS = {"github.com": {"SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU"}}
# the vault page: next to this file when installed for the vault user (deployment/codex-vm/bie-vault-setup), else in the
# repository
PAGE = next((p for p in (Path(__file__).with_name("restore.html"), ROOT / "tools" / "vault" / "restore.html")
             if p.exists()), ROOT / "tools" / "vault" / "restore.html")
MAX_BANK = 512 * 1024 * 1024                    # a tar of the index and manifest larger than this is refused
README = """# BIE vault: encrypted backups of the data bank

Every folder in `versions/` is one backup of BIE's private data bank index, sealed with age
(https://age-encryption.org/v1) to Navin's public lock. Only his master key opens them; it is never stored here, on
BIE's machines or in any GitHub secret.

- `versions/<time>-<hash>/index.jsonl.age`, `MANIFEST.json.age`: the bank's index and manifest, sealed.
- `CHECK.json.age`: their hashes and record count, sealed. `meta.json`: the sealed files' hashes, in the clear.
- `LEDGER.jsonl`: every version, one line each. Nothing here is ever replaced or deleted.
- `restore.html`: open it in a browser, choose one version's files and the master key: it opens and checks them on
  the device, offline (restore test), or re-seals them to a new machine's own lock (hand-over).
"""


class BackupError(Exception):
    pass


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


# ---- sealing ------------------------------------------------------------------------------------------------------

def recipients_of(home: Path) -> list:
    path = home / "backup" / "recipients.txt"
    lines = [x.strip() for x in path.read_text(encoding="utf-8").splitlines() if x.strip() and not x.startswith("#")]
    if any(SECRET.search(x) for x in lines):
        raise BackupError("recipients.txt holds a master key: only public locks (age1…) belong on a machine")
    bad = [x for x in lines if not RECIPIENT.match(x)]
    if bad or not lines:
        raise BackupError("recipients.txt: one or more public locks (age1…), nothing else")
    return lines


def version_name(made_at: float, index_age: bytes) -> str:
    """A version's name, rebuilt from what it records: its UTC time to the second and its sealed index's digest."""
    return time.strftime("%Y%m%dT%H%M%SZ", time.gmtime(made_at)) + "-" + sha(index_age)[:12]


def _is_time(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and 1.5e9 < v < 4.1e9


def meta_problems(raw: bytes, files: dict | None = None) -> tuple:
    """(meta, problems) for one version's meta.json, held to the same rules as the vault page's RULES.meta: valid
    JSON, every required field whole and of its type, exactly the sealed files, and (given the files) the version's
    name rebuilt from its recorded time and its sealed index's digest (Astra, 17 December 2026: a missing version or a
    changed name passed, and a truncated file raised instead of failing)."""
    try:
        meta = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return None, ["meta.json is not valid JSON"]
    if not isinstance(meta, dict):
        return None, ["meta.json is not an object"]
    out = []
    need = {"schema": lambda v: v == "bie.vault-version/1", "version": lambda v: isinstance(v, str) and VERSION.match(v),
            "made_at": _is_time, "recipients": lambda v: isinstance(v, list) and v and all(
                isinstance(x, str) and RECIPIENT.match(x) for x in v), "files": lambda v: isinstance(v, dict)}
    for k, ok in need.items():
        if k not in meta:
            out.append(f'meta.json: "{k}" is missing')
        elif not ok(meta[k]):
            out.append(f'meta.json: "{k}" is wrong')
    if isinstance(meta.get("files"), dict):
        if sorted(meta["files"]) != sorted(SEALED):
            out.append(f"meta.json files: exactly {sorted(SEALED)}")
        else:
            for n in SEALED:
                f = meta["files"][n]
                if not (isinstance(f, dict) and isinstance(f.get("sha256"), str) and HEX.match(f["sha256"]) and
                        isinstance(f.get("bytes"), int) and not isinstance(f.get("bytes"), bool) and f["bytes"] >= 1):
                    out.append(f"meta.json files.{n}: not a whole record")
    if not out and files is not None and "index.jsonl.age" in files and \
            version_name(meta["made_at"], files["index.jsonl.age"]) != meta["version"]:
        out.append("meta.json: the version's name is not its recorded time and sealed index digest")
    return (meta if not out else None), out


def seal(bank: Path, recipients: list, made_at: float | None = None) -> tuple:
    """(version id, {file name: bytes}) for one backup of the bank folder: the index and manifest sealed, a sealed
    check of their plain hashes, and meta.json with the sealed files' hashes."""
    plain = {n: (bank / n).read_bytes() for n in FILES}
    index = plain["index.jsonl"]
    records = check_bank(plain)                    # before anything is sealed: a bank that does not hold is refused
    import pyrage
    from pyrage import x25519
    locks = [x25519.Recipient.from_str(r) for r in recipients]
    made_at = time.time() if made_at is None else made_at
    check = {"schema": "bie.vault-check/1", "index_sha256": sha(index), "index_bytes": len(index), "records": records,
             "manifest_sha256": sha(plain["MANIFEST.json"]), "made_at": made_at}
    out = {f"{n}.age": pyrage.encrypt(plain[n], locks) for n in FILES}
    out["CHECK.json.age"] = pyrage.encrypt(json.dumps(check, sort_keys=True).encode("utf-8"), locks)
    version = version_name(made_at, out["index.jsonl.age"])
    meta = {"schema": "bie.vault-version/1", "version": version, "made_at": made_at, "recipients": recipients,
            "files": {n: {"sha256": sha(b), "bytes": len(b)} for n, b in sorted(out.items())},
            "format": "age v1 (X25519)", "tool": "tools/bank_backup.py"}
    out["meta.json"] = json.dumps(meta, indent=1, sort_keys=True).encode("utf-8")
    for n, b in out.items():                       # never a plain index into a backup place
        if n != "meta.json" and not b.startswith(b"age-encryption.org/v1"):
            raise BackupError(f"{n} is not sealed")
    return version, out


# ---- places ---------------------------------------------------------------------------------------------------------

class FolderTarget:
    """Any local or mounted folder (another disk, a mounted Drive or object store, a removable drive)."""

    def __init__(self, name: str, path: str, **_):
        self.name, self.root = name, Path(path)

    def files(self, version: str) -> dict:
        d = self.root / "versions" / version
        return {p.name: p.read_bytes() for p in d.iterdir()} if d.is_dir() else {}

    def versions(self) -> list:
        d = self.root / "versions"
        return sorted(p.name for p in d.iterdir()) if d.is_dir() else []

    def put(self, version: str, files: dict, ledger_line: dict) -> None:
        d = self.root / "versions" / version
        if d.exists():
            raise BackupError(f"{self.name}: version {version} is already there; a version is never replaced")
        for n, b in files.items():
            _write(d / n, b)
        _extras(self.root)
        with open(self.root / "LEDGER.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(ledger_line, sort_keys=True) + "\n")


class GitTarget:
    """Any git remote over SSH (today Navin's private bie-vault on GitHub), through a key that reaches only it.
    Only adds files and commits; never forces, never deletes, and refuses a remote that lost a known version."""

    def __init__(self, name: str, url: str, ssh_key: str, work: str, known_hosts: str, **_):
        if not GIT_URL.match(url):
            raise BackupError(f"{name}: a git target is an SSH url like git@host:owner/repo.git")
        self.name, self.url, self.key, self.work, self.hosts = name, url, ssh_key, Path(work), known_hosts
        self.pinned = self.UNREAD                   # the remote's own commit that reads come from (read_remote)

    def _env(self) -> dict:
        env = {k: v for k, v in os.environ.items() if k in ("PATH", "LANG", "LC_ALL", "HOME")}
        env["GIT_SSH_COMMAND"] = (f"ssh -i {self.key} -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes "
                                  f"-o UserKnownHostsFile={self.hosts}")
        env.update(GIT_AUTHOR_NAME="BIE backup", GIT_AUTHOR_EMAIL="bie-backup@localhost",
                   GIT_COMMITTER_NAME="BIE backup", GIT_COMMITTER_EMAIL="bie-backup@localhost")
        return env

    def _git(self, *args, check: bool = True) -> subprocess.CompletedProcess:
        run = subprocess.run(["git", "-C", str(self.work), *args], capture_output=True, text=True, env=self._env())
        if check and run.returncode:
            raise BackupError(f"{self.name}: git {args[0]} failed: {(run.stderr or run.stdout)[-300:]}")
        return run

    UNREAD = object()

    def _init(self) -> None:
        if not (self.work / ".git").exists():
            self.work.mkdir(parents=True, exist_ok=True)
            self._git("init", "-q")
            self._git("remote", "add", "origin", self.url)

    def tip(self):
        """The commit the remote itself advertises for main, or None when it has no main. A query that fails is a
        failure, never "no main" (Astra, 18 December 2026: fail closed on remote verification errors)."""
        self._init()
        run = self._git("ls-remote", "--heads", "origin", "refs/heads/main", check=False)
        if run.returncode:
            raise BackupError(f"{self.name}: the remote could not be asked for main: {(run.stderr or '')[-200:]}")
        line = run.stdout.strip()
        if not line:
            return None
        commit = line.split()[0]
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            raise BackupError(f"{self.name}: the remote answered something that is not a commit")
        return commit

    def read_remote(self):
        """Pin every read to the commit the remote advertises now, fetched and read from git's objects by that id,
        never from this machine's working copy (Astra, 18 December 2026: a warm checkout passed verification after
        the remote was emptied or its main renamed). Returns the commit, or None when the remote has no main."""
        commit = self.tip()
        self.pinned = commit
        if commit is None:
            return None
        self._git("fetch", "-q", "--no-tags", "origin", "+refs/heads/main:refs/remotes/origin/main")
        if self._git("rev-parse", "refs/remotes/origin/main").stdout.strip() != commit:
            raise BackupError(f"{self.name}: main moved during the read-back; run verify again")
        self._git("cat-file", "-e", commit + "^{commit}")
        return commit

    def sync(self) -> None:
        """The working copy for writing, at the remote's main. With no main on the remote, only a machine that has
        never held a copy may start one: a cached copy is never pushed to recreate missing history."""
        commit = self.tip()
        if commit:
            self._git("fetch", "-q", "--no-tags", "origin", "+refs/heads/main:refs/remotes/origin/main")
            self._git("checkout", "-q", "-B", "main", "refs/remotes/origin/main")
            self._git("reset", "-q", "--hard", "refs/remotes/origin/main")
        elif self._git("rev-parse", "-q", "--verify", "HEAD", check=False).returncode == 0:
            raise BackupError(f"{self.name}: the remote has no main, but this machine holds an earlier copy; "
                              "nothing is pushed from a cache (check the remote first)")
        else:
            self._git("checkout", "-q", "-B", "main")

    def _tree(self) -> dict:
        """{version: [file names]} under versions/ at the pinned commit."""
        if self.pinned is None:
            return {}
        run = subprocess.run(["git", "-C", str(self.work), "ls-tree", "-r", "-z", "--name-only", self.pinned, "--",
                              "versions"], capture_output=True, env=self._env())
        if run.returncode:
            raise BackupError(f"{self.name}: the pinned commit could not be read")
        out = {}
        for path in filter(None, run.stdout.decode("utf-8").split("\0")):
            parts = path.split("/")
            if len(parts) == 3:
                out.setdefault(parts[1], []).append(parts[2])
        return out

    def files(self, version: str) -> dict:
        if self.pinned is self.UNREAD:                                     # the working copy, while writing
            d = self.work / "versions" / version
            return {p.name: p.read_bytes() for p in d.iterdir()} if d.is_dir() else {}
        out = {}
        for name in self._tree().get(version, []):
            run = subprocess.run(["git", "-C", str(self.work), "cat-file", "blob", f"{self.pinned}:versions/{version}/{name}"],
                                 capture_output=True, env=self._env())
            if run.returncode:
                raise BackupError(f"{self.name}: {version}/{name} could not be read at the pinned commit")
            out[name] = run.stdout
        return out

    def versions(self) -> list:
        if self.pinned is self.UNREAD:
            d = self.work / "versions"
            return sorted(p.name for p in d.iterdir()) if d.is_dir() else []
        return sorted(self._tree())

    def put(self, version: str, files: dict, ledger_line: dict) -> None:
        self.sync()
        d = self.work / "versions" / version
        if d.exists():
            raise BackupError(f"{self.name}: version {version} is already there; a version is never replaced")
        for n, b in files.items():
            _write(d / n, b)
        _extras(self.work)
        with open(self.work / "LEDGER.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(ledger_line, sort_keys=True) + "\n")
        self._git("add", "--", "versions", "LEDGER.jsonl", "README.md", "restore.html")
        self._git("commit", "-q", "-m", f"Backup {version}")
        push = self._git("push", "-q", "origin", "main", check=False)      # never --force
        if push.returncode:
            raise BackupError(f"{self.name}: push refused ({push.stderr[-200:]}); nothing was forced")
        mine = self._git("rev-parse", "HEAD").stdout.strip()
        try:                                                                # read back what the remote now holds
            if self.read_remote() != mine:
                raise BackupError(f"{self.name}: the remote's main is not the commit just pushed")
            if self.files(version) != files:
                raise BackupError(f"{self.name}: version {version} reads back different from what was sealed")
        finally:
            self.pinned = self.UNREAD


KINDS = {"folder": FolderTarget, "git": GitTarget}


def _extras(root: Path) -> None:
    """The place's own README and restore page, so the place alone is enough to restore."""
    if not (root / "README.md").exists():
        _write(root / "README.md", README.encode("utf-8"))
    if PAGE.exists() and (not (root / "restore.html").exists() or (root / "restore.html").read_bytes() != PAGE.read_bytes()):
        _write(root / "restore.html", PAGE.read_bytes())


def config_of(home: Path) -> dict:
    path = home / "backup" / "config.json"
    text = path.read_text(encoding="utf-8")
    if SECRET.search(text):
        raise BackupError("config.json holds a master key: refused")
    cfg = json.loads(text)
    for t in cfg.get("targets") or []:
        if t.get("kind") not in KINDS or not NAME.match(str(t.get("name") or "")):
            raise BackupError(f"unknown target {t.get('name')!r} of kind {t.get('kind')!r}")
    return cfg


def _is_count(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v >= 1


def check_bank(plain: dict) -> int:
    """The bank's index and manifest, strictly: every record a whole object, the manifest an object whose hash and
    count match the index. Missing, null, malformed or mistyped fails (nothing is sealed). Returns the record count."""
    index = plain["index.jsonl"]
    try:
        lines = [json.loads(x) for x in index.decode("utf-8").splitlines() if x.strip()]
        manifest = json.loads(plain["MANIFEST.json"])
    except (UnicodeDecodeError, ValueError) as exc:
        raise BackupError(f"the bank does not parse: {exc}") from None
    if not lines:
        raise BackupError("the bank's index is empty: nothing sealed")
    bad = [i for i, r in enumerate(lines) if not (isinstance(r, dict) and isinstance(r.get("id"), str) and r["id"]
                                                    and str(r.get("schema") or "").startswith("bie.data-bank/"))]
    if bad:
        raise BackupError(f"{len(bad)} index records are not whole (first at line {bad[0] + 1}): nothing sealed")
    if not isinstance(manifest, dict):
        raise BackupError(f"the bank's manifest must be an object, not {type(manifest).__name__}: nothing sealed")
    if not str(manifest.get("schema") or "").startswith("bie.data-bank-manifest/"):
        raise BackupError("the bank's manifest has no data-bank schema: nothing sealed")
    if manifest.get("sha256") != sha(index):
        raise BackupError("the bank's manifest does not match its index: nothing sealed")
    if not _is_count(manifest.get("records")) or manifest["records"] != len(lines):
        raise BackupError("the bank's manifest count does not match its index: nothing sealed")
    if "bytes" in manifest and manifest["bytes"] != len(index):
        raise BackupError("the bank's manifest size does not match its index: nothing sealed")
    return len(lines)


def targets_of(cfg: dict) -> list:
    return [KINDS[t["kind"]](**t) for t in cfg.get("targets") or []]


# ---- the jobs -----------------------------------------------------------------------------------------------------

def _ledger(home: Path) -> list:
    """The machine's own record of every version made, strictly: a broken line stops the job, never skips it."""
    path = home / "backup" / "ledger.jsonl"
    if not path.exists():
        return []
    out = []
    for i, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            line = json.loads(raw)
        except ValueError:
            raise BackupError(f"ledger line {i} does not parse") from None
        files = line.get("files") if isinstance(line, dict) else None
        ok = (isinstance(line, dict) and VERSION.match(str(line.get("version") or "")) is not None
              and isinstance(line.get("made_at"), (int, float)) and not isinstance(line.get("made_at"), bool)
              and isinstance(files, dict) and sorted(files) == sorted(SEALED + PLAIN)
              and all(isinstance(v, str) and HEX.match(v) for v in files.values())
              and isinstance(line.get("places"), list) and all(isinstance(x, str) and NAME.match(x)
                                                                for x in line["places"])
              and isinstance(line.get("index_sha256"), str) and HEX.match(line["index_sha256"]) is not None)
        if not ok:
            raise BackupError(f"ledger line {i} is not a whole version record")
        out.append(line)
    return out


def _summary(out, summary: dict) -> dict:
    if out is None:                                  # the vault user's wrapper: the summary goes to stdout only
        return summary
    out.mkdir(parents=True, exist_ok=True)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    return summary


def bank_from_tar(stream, into: Path) -> Path:
    """The bank's index and manifest handed over on stdin as a tar (the runner's user cannot be read by the vault
    user, nor the other way round): exactly the two files, regular, no paths, within the size limit."""
    import io
    import tarfile
    data = stream.read(MAX_BANK + 1)
    if len(data) > MAX_BANK:
        raise BackupError("the bank handed over is too large")
    into.mkdir(parents=True, exist_ok=True)
    os.chmod(into, 0o700)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as tar:
        members = tar.getmembers()
        if sorted(m.name for m in members) != sorted(FILES) or not all(m.isfile() for m in members):
            raise BackupError("the bank handed over must hold index.jsonl and MANIFEST.json only")
        for m in members:
            _write(into / m.name, tar.extractfile(m).read())
    return into


def backup(home: Path, bank: Path, out: Path, made_at: float | None = None) -> dict:
    """Seal the bank's index and manifest once and put the same version into every configured place; numbers only
    are published."""
    os.umask(0o077)
    summary = {"schema": "bie.vault-backup/1", "section": "backup", "action": "backup", "status": "failed",
               "cost": {"total_inr": 0.0}, "error": None}
    try:
        cfg = config_of(home)
        index_sha = sha((bank / "index.jsonl").read_bytes())
        known = _ledger(home)
        if known and known[-1].get("index_sha256") == index_sha and set(known[-1].get("places") or []) >= {
                t["name"] for t in cfg.get("targets") or []}:
            summary.update(status="ok", unchanged=True, version=known[-1]["version"], places={},
                           versions_known=len(known), error=None,
                           verification="not run: nothing changed, so no version was made; run verify")
            return _summary(out, summary)                # the bank has not changed: no new version
        version, files = seal(bank, recipients_of(home), made_at)
        line = {"version": version, "made_at": json.loads(files["meta.json"])["made_at"],
                "files": {n: sha(b) for n, b in sorted(files.items())}}
        done = {}
        for t in targets_of(cfg):
            try:
                t.put(version, files, line)
                done[t.name] = "ok"
            except (BackupError, OSError) as exc:
                done[t.name] = f"failed: {str(exc)[:200]}"
        if any(v == "ok" for v in done.values()):
            with open(home / "backup" / "ledger.jsonl", "a", encoding="utf-8") as f:
                f.write(json.dumps(dict(line, places=sorted(k for k, v in done.items() if v == "ok"),
                                        index_sha256=index_sha), sort_keys=True) + "\n")
        ok = bool(done) and all(v == "ok" for v in done.values())
        summary.update(status="ok" if ok else "failed", version=version, places=done,
                       sealed={n: {"sha256": sha(b), "bytes": len(b)} for n, b in sorted(files.items())},
                       versions_known=len(_ledger(home)), error=None if ok else "a place failed: see places")
    except (BackupError, OSError, ValueError) as exc:
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    return _summary(out, summary)


def verify(home: Path, out: Path) -> dict:
    """Every configured place against the machine's own ledger, in both directions (Astra, 17 December 2026). The
    answer is exactly one of:

    - ``unconfigured``: no backup place is configured;
    - ``empty``: places are configured, no version was ever made and none is found (first-time setup);
    - ``failed``: a version the ledger put into a place is missing there, or its bytes changed;
    - ``incomplete``: versions were made, but some configured place holds none of them that verifies;
    - ``unverified``: a place holds something the ledger does not know (or the ledger is empty while a place holds
      versions): kept as it is, never deleted, never trusted;
    - ``ok``: every version the ledger put into every place is there with the same bytes, and nothing unknown.

    This is hash matching of the sealed files only. Whether a version can actually be restored needs the master key and
    is checked offline (``restore_check``, the vault page); a machine-to-machine disaster recovery is not tested here."""
    summary = {"schema": "bie.vault-verify/2", "section": "backup", "action": "verify", "status": "failed",
               "verified": False, "cost": {"total_inr": 0.0}, "error": None}
    try:
        cfg, ledger = config_of(home), _ledger(home)
        targets = targets_of(cfg)
        if not targets:
            summary.update(status="unconfigured", places={}, versions_known=len(ledger), verified_versions=0,
                           error="no backup place is configured")
            return _summary(out, summary)
        report = {}
        for t in targets:
            if isinstance(t, GitTarget):
                t.read_remote()              # from the remote's own advertised commit; a failed query fails closed
            expected = [line for line in ledger if t.name in (line.get("places") or [])]
            present = set(t.versions())
            missing, changed, verified = [], [], []
            for line in expected:
                got = t.files(line["version"])
                if not got:
                    missing.append(line["version"])
                elif {n: sha(b) for n, b in sorted(got.items())} != line["files"]:
                    changed.append(line["version"])
                else:
                    verified.append(line["version"])
            unknown = sorted(present - {line["version"] for line in expected})
            report[t.name] = {"expected": len(expected), "present": len(present), "verified": verified,
                              "missing": missing, "changed": changed, "unknown": unknown}
        if any(r["missing"] or r["changed"] for r in report.values()):
            status, error = "failed", "a version is missing or changed in a place: see places"
        elif not ledger and all(r["present"] == 0 for r in report.values()):
            status, error = "empty", None
        elif not ledger or any(r["unknown"] for r in report.values()):
            status, error = "unverified", "a place holds versions this machine's ledger does not know: kept, not trusted"
        elif any(not r["verified"] for r in report.values()):
            status, error = "incomplete", "a configured place holds no version that verifies yet"
        else:
            status, error = "ok", None
        summary.update(status=status, verified=status == "ok", places=report, versions_known=len(ledger),
                       verified_versions=sum(len(r["verified"]) for r in report.values()), error=error,
                       scope="sealed files' hashes against the ledger; restore needs the master key (offline)")
    except (BackupError, OSError, ValueError) as exc:
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    return _summary(out, summary)


def restore_check(files: dict, identities: list, plain_bank: dict | None = None) -> dict:
    """Open one version with a key and check it whole, as the vault page does: every mandatory structure strict, every
    hash and count, and (when the original bank is given, in a test) byte for byte against it. Offline only: the
    machine never holds a master key; tests use a throwaway key and dummy records."""
    import pyrage
    problems = []
    names = set(SEALED + PLAIN)
    if set(files) != names:
        return {"ok": False, "problems": [f"files must be exactly {sorted(names)}"]}
    meta, bad = meta_problems(files["meta.json"], files)
    if meta is None:
        return {"ok": False, "problems": bad}
    for n in SEALED:
        want = meta["files"].get(n)
        if not isinstance(want, dict) or want.get("sha256") != sha(files[n]) or want.get("bytes") != len(files[n]):
            problems.append(f"{n}: not the file this version recorded")
    try:
        plain = {n: pyrage.decrypt(files[n], identities) for n in SEALED}
    except pyrage.DecryptError:
        return {"ok": False, "problems": problems + ["the key does not open this version"]}
    try:
        check = json.loads(plain["CHECK.json.age"].decode("utf-8"))
    except ValueError:
        check = None
    need = {"schema": str, "index_sha256": str, "index_bytes": int, "records": int, "manifest_sha256": str,
            "made_at": (int, float)}
    if not isinstance(check, dict) or check.get("schema") != "bie.vault-check/1" or any(
            not isinstance(check.get(k), t) or isinstance(check.get(k), bool) for k, t in need.items()):
        problems.append("CHECK is not a whole object")
        check = None
    index, manifest_raw = plain["index.jsonl.age"], plain["MANIFEST.json.age"]
    try:
        bank = {"index.jsonl": index, "MANIFEST.json": manifest_raw}
        records = check_bank(bank)
    except BackupError as exc:
        problems.append(str(exc))
        records = None
    if check is not None:
        if check["index_sha256"] != sha(index) or check["index_bytes"] != len(index):
            problems.append("the index is not the one CHECK recorded")
        if check["manifest_sha256"] != sha(manifest_raw):
            problems.append("the manifest is not the one CHECK recorded")
        if records is not None and check["records"] != records:
            problems.append("CHECK's count is not the index's")
        if check["made_at"] != meta.get("made_at"):
            problems.append("CHECK and meta.json are from different versions")
    if plain_bank is not None and (index != plain_bank["index.jsonl"] or manifest_raw != plain_bank["MANIFEST.json"]):
        problems.append("the restored bytes differ from the original bank")
    return {"ok": not problems, "problems": problems, "records": records, "index_sha256": sha(index),
            "manifest_sha256": sha(manifest_raw)}


def fingerprint(public_line: str) -> str:
    """An SSH public key's SHA256 fingerprint, as ssh-keygen -l prints it."""
    import base64
    blob = base64.b64decode(public_line.split()[1] if not public_line.startswith("ssh-") else public_line.split()[1])
    return "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode().rstrip("=")


def make_key(path: Path, comment: str) -> str:
    """A new ed25519 key pair for one place (private half 0600), with ssh-keygen where the machine has it, else the
    cryptography library; returns the public line."""
    if not path.exists():
        if not shutil_which("ssh-keygen"):
            try:
                import cryptography  # noqa: F401
            except ImportError as exc:
                raise BackupError("making a key needs ssh-keygen (openssh-client) or the cryptography library") from exc
        if shutil_which("ssh-keygen"):
            subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", comment, "-f", str(path)], check=True)
        else:
            from cryptography.hazmat.primitives import serialization
            from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
            k = Ed25519PrivateKey.generate()
            _write(path, k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.OpenSSH,
                                         serialization.NoEncryption()))
            pub = k.public_key().public_bytes(serialization.Encoding.OpenSSH, serialization.PublicFormat.OpenSSH)
            _write(Path(str(path) + ".pub"), pub + b" " + comment.encode() + b"\n")
        os.chmod(path, 0o600)
    return Path(str(path) + ".pub").read_text(encoding="utf-8").strip()


def shutil_which(name: str):
    from shutil import which
    return which(name)


def _host_of(url: str) -> str:
    return url.split("@", 1)[1].split(":", 1)[0]


def pin_host(host: str, known_hosts: Path, scan=None) -> str:
    """The host's SSH key, written to our own known_hosts only if its fingerprint is the published one."""
    if scan is None and not shutil_which("ssh-keyscan"):
        raise BackupError("pinning the host needs ssh-keyscan (openssh-client)")
    scan = scan or (lambda h: subprocess.run(["ssh-keyscan", "-t", "ed25519", h], capture_output=True, text=True,
                                             timeout=30).stdout)
    lines = [x for x in scan(host).splitlines() if x.strip() and not x.startswith("#")]
    want = HOST_FINGERPRINTS.get(host)
    for line in lines:
        parts = line.split()
        if len(parts) < 3:
            continue
        fp = fingerprint(" ".join(parts[1:3]))
        if want is None or fp in want:
            _write(known_hosts, (line + "\n").encode("utf-8"))
            return fp
    raise BackupError(f"{host}: its SSH key is not the published one; not trusted")


def setup(home: Path, name: str, url: str, recipient: str, out: Path, scan=None) -> dict:
    """A git place and the public lock, written once: the place's own deploy key is made here (its public half is
    published for Navin to add to that repository, write access to it alone), the host's key pinned."""
    os.umask(0o077)
    summary = {"schema": "bie.vault-setup/1", "section": "backup", "action": "setup", "status": "failed",
               "cost": {"total_inr": 0.0}, "error": None}
    try:
        if SECRET.search(recipient) or not RECIPIENT.match(recipient):
            raise BackupError("the lock must be a public age1… line; a master key never comes to a machine")
        if not NAME.match(name) or not GIT_URL.match(url):
            raise BackupError("a place: a short name and an SSH url like git@github.com:owner/repo.git")
        base = home / "backup"
        for d in (base, base / "keys", base / "work"):
            d.mkdir(parents=True, exist_ok=True)
            os.chmod(d, 0o700)
        key = base / "keys" / f"{name}_ed25519"
        public = make_key(key, f"bie-backup-{name}")
        hosts = base / f"known_hosts_{name}"
        host_fp = pin_host(_host_of(url), hosts, scan)
        cfg_path = base / "config.json"
        cfg = json.loads(cfg_path.read_text(encoding="utf-8")) if cfg_path.exists() else {"targets": []}
        cfg["targets"] = [t for t in cfg.get("targets") or [] if t.get("name") != name] + [
            {"name": name, "kind": "git", "url": url, "ssh_key": str(key), "work": str(base / "work" / name),
             "known_hosts": str(hosts)}]
        _write(cfg_path, json.dumps(cfg, indent=1).encode("utf-8"))
        rec_path = base / "recipients.txt"
        old = rec_path.read_text(encoding="utf-8").split() if rec_path.exists() else []
        _write(rec_path, ("\n".join(dict.fromkeys(old + [recipient])) + "\n").encode("utf-8"))
        summary.update(status="ok", place=name, url=url, host_fingerprint=host_fp, deploy_key=public,
                       deploy_key_fingerprint=fingerprint(public), recipients=len(recipients_of(home)),
                       next="add deploy_key to the repository's Deploy keys, with write access to it alone")
    except (BackupError, OSError, ValueError, subprocess.SubprocessError) as exc:
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    return _summary(out, summary)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("setup")
    for k in ("--home", "--name", "--url", "--recipient"):
        s.add_argument(k, required=True)
    s.add_argument("--out", help="a run folder for SUMMARY.json; without it the summary goes to stdout")
    b = sub.add_parser("backup")
    b.add_argument("--home", required=True)
    b.add_argument("--bank", help="the bank's folder; or --stdin-bank")
    b.add_argument("--stdin-bank", action="store_true", help="the index and manifest as a tar on stdin")
    b.add_argument("--out", help="a run folder for SUMMARY.json; without it the summary goes to stdout")
    v = sub.add_parser("verify")
    v.add_argument("--home", required=True)
    v.add_argument("--out")
    a = ap.parse_args(argv)
    out = Path(a.out) if getattr(a, "out", None) else None
    if a.cmd == "setup":
        got = setup(Path(a.home), a.name, a.url, a.recipient, out)
    elif a.cmd == "backup":
        if a.stdin_bank:
            import tempfile
            with tempfile.TemporaryDirectory(dir=str(Path(a.home))) as tmp:
                try:
                    bank = bank_from_tar(sys.stdin.buffer, Path(tmp) / "bank")
                except (BackupError, OSError, ValueError) as exc:
                    got = {"schema": "bie.vault-backup/1", "action": "backup", "status": "failed",
                           "error": f"{type(exc).__name__}: {str(exc)[:300]}"}
                else:
                    got = backup(Path(a.home), bank, out)
        elif a.bank:
            got = backup(Path(a.home), Path(a.bank), out)
        else:
            ap.error("backup: --bank DIR or --stdin-bank")
    else:
        got = verify(Path(a.home), out)
    if out is None:
        print(json.dumps(got, ensure_ascii=False, indent=1))
    else:
        print(json.dumps({k: got.get(k) for k in ("action", "status", "version", "places", "error")}, ensure_ascii=False))
    return 0 if got["status"] in ("ok", "empty") else 1          # first-time setup is an explicit, healthy "empty"


if __name__ == "__main__":
    raise SystemExit(main())
