"""BIE's istemal register: what BIE has built and whether its production uses it (Navin, 21 December 2026, 12:11:
"kya fayda hai kitabon wale kaam se courses se ... aur bhi jo baaki kaam kiye jab wo use hi na kare system jab unki
jarurat ho").

Code, not memory, answers it, in two ways:

1. What ran. Every VM studio job records the BIE functions its own process ran (``Trace``: Python's ``sys.monitoring``,
   each function counted on its first call and then left alone, so the job runs at full speed) and publishes them as
   ``ISTEMAL.json`` in its run folder. The register reads those files: a function that ran in a real job is used; a
   module none of whose functions ran in any recorded job is built but not used.
2. What could run. From the VM's job runner (``tools/codex_vm.py``) and each studio stage's entry it follows every Python
   import, every program a file runs and every data file it names. This over-counts (on 21 December nearly every
   bie/brain file was reachable from every stage), so it is kept only as a second column.

    python -B tools/istemal.py                                 # the register as markdown on stdout
    python -B tools/istemal.py --runs RUN_DIR ... --out docs/roadmap/ISTEMAL.md --json istemal.json
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = {                                    # stage name: its entry files
    "script": ["tools/vm_claude.py"],
    "chhaya": ["tools/vm_claude_tags.py"],
    "saancha": ["tools/vm_claude_saancha.py"],
    "film": ["tools/vm_claude_film.py"],
    "game": ["tools/vm_claude_khel.py"],
    "studio": ["tools/vm_studio.py"],          # notes (book), pyq, dub, films (Codex) and the older studio stages
    "runner": ["tools/codex_vm.py"],           # the VM's job runner: everything any job reaches
}
CODE_DIRS = ("bie", "tools", "scripts")
DATA_SUFFIXES = (".json", ".md", ".html", ".mjs", ".js", ".txt", ".csv")
SKIP_PARTS = {"__pycache__", "node_modules", "fixtures"}
RUN_FILE = "ISTEMAL.json"
ENV = "BIE_ISTEMAL_DIR"          # the job's out folder, for the programs it starts


class Trace:
    """The BIE functions this process runs, each recorded on its first call (``sys.monitoring``, Python 3.12+: the call
    event is switched off for a function once it is seen, so tracing costs one callback a function). Code outside the
    repository and its tests is not recorded. Where ``sys.monitoring`` is missing it records nothing and says so."""

    def __init__(self, root: Path = ROOT):
        self.root = str(Path(root).resolve()) + "/"
        self.seen = set()
        self.tool = None

    def start(self) -> bool:
        m = getattr(sys, "monitoring", None)
        if m is None:
            return False
        tool = next((t for t in (4, 3, 2) if m.get_tool(t) is None), None)
        if tool is None:                          # every spare tool id taken (a debugger and a profiler at once)
            return False
        m.use_tool_id(tool, "bie-istemal")
        root, seen = self.root, self.seen

        def on_start(code, offset):
            name = code.co_filename
            if name.startswith(root) and "/tests/" not in name:
                seen.add((name[len(root):], code.co_qualname))
            return m.DISABLE
        m.register_callback(tool, m.events.PY_START, on_start)
        m.set_events(tool, m.events.PY_START)
        self.tool = tool
        return True

    def stop(self) -> dict:
        m = getattr(sys, "monitoring", None)
        if m is not None and self.tool is not None:
            m.set_events(self.tool, 0)
            m.register_callback(self.tool, m.events.PY_START, None)
            m.free_tool_id(self.tool)
            self.tool = None
        ran = {}
        for rel, qual in sorted(self.seen):
            ran.setdefault(rel, []).append(qual)
        return {"schema": "bie.istemal-run/1", "how": "sys.monitoring" if m is not None else "none: Python < 3.12",
                "python": sys.version.split()[0], "ran": ran}

    def write(self, folder: Path, name: str = "", **about) -> Path | None:
        """``ISTEMAL.json`` (or ``name``) in ``folder`` (a run's out folder), with ``about`` (stage, entry); never stops
        the job."""
        try:
            target = Path(folder) / (name or RUN_FILE)
            target.write_text(json.dumps(dict(self.stop(), **about), indent=1), encoding="utf-8")
            return target
        except Exception:                          # the register is a record; a job never fails for it
            return None


def traced(main) -> int:
    """A VM job's process: its ``main`` run with its functions recorded, and ``ISTEMAL.json`` left in its ``--out``
    folder (the runner publishes that folder whole), with the stage it ran (``--stage X``, or the first argument). The
    programs the job starts (the eyes, the look, the render) inherit ``BIE_ISTEMAL_DIR`` and leave their own
    ``ISTEMAL-<program>-<pid>.json`` beside it."""
    import os
    argv = sys.argv[1:]
    value = lambda flag: next((argv[i + 1] for i, a in enumerate(argv[:-1]) if a == flag), "") or \
        next((a.split("=", 1)[1] for a in argv if a.startswith(flag + "=")), "")
    parent = os.environ.get(ENV, "")
    out = "" if parent else value("--out")
    if out:
        os.environ[ENV] = str(Path(out).resolve())
    trace = Trace()
    trace.start()
    try:
        return main()
    finally:
        entry = Path(sys.argv[0]).name
        if parent:
            if Path(parent).is_dir():
                trace.write(Path(parent), name=f"ISTEMAL-{Path(entry).stem}-{os.getpid()}.json", entry=entry)
        elif out and Path(out).is_dir():
            trace.write(Path(out), stage=value("--stage") or (argv[0] if argv and not argv[0].startswith("-") else ""),
                        entry=entry)


def files() -> dict:
    """{repo-relative path: Path} of the code and the data BIE may run."""
    out = {}
    for top in CODE_DIRS:
        for path in (ROOT / top).rglob("*"):
            if path.is_file() and not (set(path.relative_to(ROOT).parts) & SKIP_PARTS) and \
                    (path.suffix == ".py" or path.suffix in DATA_SUFFIXES):
                out[str(path.relative_to(ROOT))] = path
    return out


def module_names(rel: str) -> list:
    """The names a Python file is imported by: bie.brain.naam; tools.vm_claude and vm_claude (tools is on the path)."""
    parts = rel[:-3].split("/")
    if parts[-1] == "__init__":
        parts = parts[:-1]
    names = [".".join(parts)]
    if parts[0] in ("tools", "scripts") and len(parts) == 2:
        names.append(parts[1])
    return names


def imports(path: Path, rel: str) -> set:
    """The module names a Python file imports, anywhere in it."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    except SyntaxError:
        return set()
    package = rel[:-3].split("/")[:-1]
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            out |= {a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                base = ".".join(package[:len(package) - node.level + 1] + ([base] if base else []))
            out.add(base)
            out |= {f"{base}.{a.name}" for a in node.names}
        elif isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "import_module" and node.args and \
                isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
            out.add(node.args[0].value)
    return out


NAMED = re.compile(r"[\w./-]+\.(?:py|json|md|html|mjs|js|txt|csv)\b")


def named_files(path: Path) -> set:
    """File names a file mentions in its text (a program it runs, a data file it reads)."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return set()
    return {m.group(0).split("/")[-1] for m in NAMED.finditer(text)}


def graph(all_files: dict) -> tuple:
    by_module, by_basename = {}, {}
    for rel in all_files:
        if rel.endswith(".py"):
            for name in module_names(rel):
                by_module[name] = rel
        by_basename.setdefault(rel.split("/")[-1], []).append(rel)
    edges = {}
    for rel, path in all_files.items():
        if not rel.endswith((".py", ".mjs", ".js", ".html")):
            continue
        out = set()
        if rel.endswith(".py"):
            for name in imports(path, rel):
                while name:
                    if name in by_module:
                        out.add(by_module[name])
                        break
                    name = name.rpartition(".")[0]
        for base in named_files(path):
            for target in by_basename.get(base, []):
                # a data or program file named by its bare name is taken only from code's own folders
                out.add(target)
        out.discard(rel)
        edges[rel] = out
    return edges


def reach(edges: dict, starts: list) -> set:
    seen, todo = set(), [s for s in starts]
    while todo:
        rel = todo.pop()
        if rel in seen:
            continue
        seen.add(rel)
        todo.extend(edges.get(rel, ()))
    return seen


def doc_line(path: Path) -> str:
    if path.suffix != ".py":
        return ""
    try:
        doc = ast.get_docstring(ast.parse(path.read_text(encoding="utf-8", errors="replace"))) or ""
    except SyntaxError:
        return ""
    return " ".join(doc.split())[:150]


def defined(path: Path) -> list:
    """The functions a file defines at its top level and on its classes ("f", "Writer.shots"), as ``co_qualname`` names
    them; functions inside functions are counted with the one they are in."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    except SyntaxError:
        return []
    out = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out.append(node.name)
        elif isinstance(node, ast.ClassDef):
            out += [f"{node.name}.{x.name}" for x in node.body if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef))]
    return out


def runs_of(folders) -> list:
    """The recorded runs: each folder's ``ISTEMAL.json``, its stage from the file or from the run's SUMMARY.json."""
    out = []
    for folder in folders or []:
        folder = Path(folder)
        try:
            rec = json.loads((folder / RUN_FILE).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for child in sorted(folder.glob("ISTEMAL-*.json")):     # the programs the job started
            try:
                for rel, quals in (json.loads(child.read_text(encoding="utf-8")).get("ran") or {}).items():
                    rec.setdefault("ran", {}).setdefault(rel, [])
                    rec["ran"][rel] = sorted(set(rec["ran"][rel]) | set(quals))
            except (OSError, ValueError):
                continue
        try:
            summary = json.loads((folder / "SUMMARY.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            summary = {}
        out.append({"run": rec.get("job") or folder.name, "stage": rec.get("stage") or summary.get("stage") or "?",
                    "ran": rec.get("ran") or {}, "status": summary.get("status") or "",
                    "steps": summary.get("times") or {}, "review": summary.get("review") or ""})
    return out


def register(runs=()) -> dict:
    all_files = files()
    edges = graph(all_files)
    stages = {name: reach(edges, entries) for name, entries in STAGES.items()}
    ran = {}                                       # file: {function: stages it ran in}
    for r in runs:
        for rel, quals in r["ran"].items():
            for q in quals:
                ran.setdefault(rel, {}).setdefault(q.split(".<locals>")[0], set()).add(r["stage"])
    rows = []
    for rel, path in sorted(all_files.items()):
        if not rel.endswith(".py") or rel.endswith("__init__.py"):
            continue
        fns = defined(path)
        here = ran.get(rel, {})
        rows.append({"file": rel, "lines": sum(1 for _ in path.open(encoding="utf-8", errors="replace")),
                     "stages": [name for name, seen in stages.items() if name != "runner" and rel in seen],
                     "runner": rel in stages["runner"], "doc": doc_line(path), "functions": len(fns),
                     "ran": sorted(f for f in fns if f in here),
                     "ran_in": sorted(set().union(*here.values())) if here else []})
    data = [{"file": rel, "stages": [n for n, s in stages.items() if n != "runner" and rel in s],
             "runner": rel in stages["runner"]}
            for rel in sorted(all_files) if rel.startswith("bie/brain/") and rel.endswith(".json")]
    return {"schema": "bie.istemal/2", "runs": [{k: r.get(k) for k in ("run", "stage", "status", "steps", "review")}
                                                for r in runs],
            "modules": rows, "data": data}


def markdown(reg: dict) -> str:
    rows = reg["modules"]
    runs = reg.get("runs") or []
    groups = (("bie/brain (the new brain)", [r for r in rows if r["file"].startswith("bie/brain/")]),
              ("tools", [r for r in rows if r["file"].startswith("tools/")]),
              ("the older bie packages", [r for r in rows if r["file"].startswith("bie/")
                                         and not r["file"].startswith("bie/brain/")]))
    out = ["# BIE istemal register", "",
           "Made by `python -B tools/istemal.py` (Navin, 21 December 2026: what BIE has built is worth something only when "
           "production uses it). **Ran** means a recorded run's own process called it (each VM studio job writes "
           "`ISTEMAL.json`); **reachable** means a stage's code could reach it by imports and file names, which "
           "over-counts. Read this before building anything new: reuse what runs, wire in or retire what does not.", ""]
    if runs:
        stages = sorted({r["stage"] for r in runs})
        out.append(f"Recorded runs: {len(runs)} ({', '.join(stages)}): " + ", ".join(r["run"] for r in runs[:20]) +
                   (" ..." if len(runs) > 20 else ""))
        out.append("")
    for title, group in groups:
        reached = sum(1 for r in group if r["runner"])
        line = f"- {title}: {len(group)} files; {reached} reachable"
        if runs:
            line += (f"; {sum(1 for r in group if r['ran'])} ran in a recorded run; functions: "
                     f"{sum(len(r['ran']) for r in group)} of {sum(r['functions'] for r in group)} ran")
        out.append(line)
    brain = groups[0][1]
    if any(r.get("steps") for r in runs):
        out += ["", "## The steps each recorded run took (minutes)", "", "| Run | Stage | Status | Steps |", "|---|---|---|---|"]
        for r in runs:
            steps = ", ".join(f"{k} {v:g}" for k, v in (r.get("steps") or {}).items())
            if r.get("review"):
                steps += f"; review: {r['review']}"
            out.append(f"| {r['run']} | {r['stage']} | {r.get('status') or ''} | {steps} |")
    if runs:
        out += ["", "## bie/brain files that never ran in a recorded run", "",
                "Built (most with tests). In the runs recorded here no function of theirs was called. Each needs a "
                "decision: the stage that needs it calls it, or it is retired.", "",
                "| File | Lines | Functions | Reachable from | What it is |", "|---|---|---|---|---|"]
        for r in brain:
            if not r["ran"]:
                out.append(f"| `{r['file'].split('/', 2)[2]}` | {r['lines']} | {r['functions']} | "
                           f"{', '.join(r['stages']) or ('runner' if r['runner'] else 'nothing')} | {r['doc'][:100]} |")
        out += ["", "## bie/brain files that ran", "", "| File | Lines | Functions ran | Ran in | What it is |",
                "|---|---|---|---|---|"]
        for r in brain:
            if r["ran"]:
                out.append(f"| `{r['file'].split('/', 2)[2]}` | {r['lines']} | {len(r['ran'])} of {r['functions']} | "
                           f"{', '.join(r['ran_in'])} | {r['doc'][:100]} |")
        out += ["", "## tools that ran", "", "| File | Functions ran | Ran in |", "|---|---|---|"]
        for r in groups[1][1]:
            if r["ran"]:
                out.append(f"| `{r['file']}` | {len(r['ran'])} of {r['functions']} | {', '.join(r['ran_in'])} |")
    out += ["", "## Not reachable by any production job", "",
            "No stage's code even reaches these by imports or file names.", "", "| File | Lines | What it is |",
            "|---|---|---|"]
    for r in rows:
        if not r["runner"] and (r["file"].startswith("bie/brain/") or r["file"].startswith("tools/")):
            out.append(f"| `{r['file']}` | {r['lines']} | {r['doc'][:110]} |")
    unused_data = [d for d in reg["data"] if not d["runner"]]
    out += ["", "## Data files in bie/brain no production code names", ""]
    out += [f"- `{d['file']}`" for d in unused_data] or ["- none"]
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--runs", nargs="*", default=[], help="run folders that hold an ISTEMAL.json")
    parser.add_argument("--out", default="")
    parser.add_argument("--json", default="")
    args = parser.parse_args(argv)
    reg = register(runs_of(args.runs))
    text = markdown(reg)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    if args.json:
        Path(args.json).write_text(json.dumps(reg, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
