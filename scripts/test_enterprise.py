"""Run every imported and new enterprise test against the canonical bie tree.

Historical ZIP contents are immutable. Tests are loaded with unique module names
so identically named files in different batches do not replace each other.

BIE's own tests (tests/test*.py) run a file to a process, several at once
(31 December 2026: one after another they had grown to more than half of the
gate's time, and a slow machine cut the gate off at its 75 minutes with nothing
wrong). The sealed families run as they always have: one after another, in this
process. What is counted, and what a failure does, is the same.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse, hashlib, importlib.util, io, json, os, subprocess, sys, tempfile, time, traceback, unittest

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'bie'
sys.dont_write_bytecode=True
# Working imports are normalized to bie.*; historical snapshots never enter sys.path.
sys.path.insert(0, str(ROOT))
# DIR contract tests intentionally share task-qualified fixture modules.  Only
# the active canonical test fixture directory is importable; ZIP snapshots are
# never placed on sys.path.
sys.path.insert(0, str(ROOT/'tests/director'))

WORKERS=max(1,min(4,(os.cpu_count() or 1)-1))


def run_file(path):
    """One test file, in this process: its row of the results."""
    rel=path.relative_to(ROOT).as_posix()
    if path.is_relative_to(ROOT / "tests/audio"):
        name='.'.join(path.relative_to(ROOT).with_suffix('').parts)
    else:
        name='bie_test_'+hashlib.sha256(rel.encode()).hexdigest()[:20]
    log=io.StringIO()
    try:
        spec=importlib.util.spec_from_file_location(name,path)
        module=importlib.util.module_from_spec(spec)
        if path.is_relative_to(ROOT / "tests/compiler"):
            module.__package__ = "tests.compiler"
        if path.is_relative_to(ROOT / "tests/audio"):
            module.__package__ = "tests.audio"
        sys.modules[name]=module
        spec.loader.exec_module(module)
        suite=unittest.defaultTestLoader.loadTestsFromModule(module)
        result=unittest.TextTestRunner(stream=log,verbosity=1).run(suite)
        item={'path':rel,'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skipped':len(result.skipped),'passed':result.wasSuccessful() and result.testsRun>0}
    except Exception:
        item={'path':rel,'tests':0,'failures':0,'errors':1,'skipped':0,'passed':False}
        log.write(traceback.format_exc())
    if not item['passed']:
        item['log']=log.getvalue();print(rel+' FAILED')
    return item


def run_apart(path):
    """The same row from a process of the file's own."""
    rel=path.relative_to(ROOT).as_posix()
    with tempfile.TemporaryDirectory() as folder:
        output=Path(folder)/'row.json'
        done=subprocess.run([sys.executable,'-B',str(Path(__file__).resolve()),'--file',rel,'--output',str(output)],cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace')
        try:
            row=json.loads(output.read_text())['results'][0]
            if not row['passed']:print(rel+' FAILED')
            return row
        except (OSError,ValueError,LookupError):                     # the process died before it could write its row
            print(rel+' FAILED')
            return {'path':rel,'tests':0,'failures':0,'errors':1,'skipped':0,'passed':False,'log':f'exit {done.returncode}\n'+(done.stdout or '')[-6000:]}


def run_all(paths,workers=WORKERS):
    """Every file's row, in the order of ``paths``."""
    apart=[p for p in paths if p.parent==ROOT/'tests'] if workers>1 else []
    rows={p:run_file(p) for p in paths if p not in set(apart)}
    with ThreadPoolExecutor(max_workers=max(1,workers)) as pool:
        rows.update(zip(apart,pool.map(run_apart,apart)))
    return [rows[p] for p in paths]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',default='validation/enterprise_tests.json')
    parser.add_argument('--batch',help='Optional single original batch directory name')
    parser.add_argument('--file',help='One test file of the tree, by itself')
    parser.add_argument('--workers',type=int,default=WORKERS,help="How many of BIE's own test files run at once (1: one after another)")
    args=parser.parse_args()
    paths=sorted((ROOT/'tests/imported').glob('*/tests/**/test*.py'))
    if args.batch:paths=[p for p in paths if p.relative_to(ROOT/'tests/imported').parts[0]==args.batch]
    paths += sorted((ROOT/'tests').glob('test*.py'))
    if not args.batch:
        paths += sorted((ROOT/'tests/reasoning').rglob('test*.py'))
        paths += sorted((ROOT/'tests/pedagogy').rglob('test*.py'))
        paths += sorted((ROOT/'tests/director').rglob('test*.py'))
        paths += sorted((ROOT/'tests/assembly').rglob('test*.py'))
        for family in ('visual_intelligence', 'animation_intelligence', 'scene_ir', 'compiler', 'post_dir', 'audio'):
            paths += sorted((ROOT/'tests'/family).rglob('test*.py'))
    if args.file:paths=[p for p in paths if p.relative_to(ROOT).as_posix()==args.file];args.workers=1
    if not paths:raise SystemExit('No tests discovered')
    results=[];start=time.monotonic()
    if not args.batch and not args.file and (ROOT/'manifests/game_section15_adoption.json').exists():
        from game_section15_gate import read_bound_result
        game_manifest=json.loads((ROOT/'manifests/game_section15_adoption.json').read_text())
        game_paths=set(game_manifest['test_paths'])
        paths=[p for p in paths if p.relative_to(ROOT).as_posix() not in game_paths]
        output=Path(args.output)
        if not output.is_absolute():output=ROOT/output
        game_output=output.parent/'game-section15'
        command=[sys.executable,'-B',str(ROOT/'scripts/game_section15_gate.py'),str(game_output)]
        if os.environ.get('BIE_GAME_CI_SUPERVISOR')=='1':
            command=['sudo','env','PATH='+os.environ['PATH'],'PYTHONDONTWRITEBYTECODE=1',*command]
        completed=subprocess.run(command,cwd=ROOT)
        game_rows=read_bound_result(game_output)
        if completed.returncode and all(r['passed'] for r in game_rows):raise RuntimeError('GAME_SUPERVISOR_EXIT_STATUS')
        results.extend(game_rows)
    results.extend(run_all(paths,args.workers))
    summary={'scope':'Canonical enterprise regression and integration tests; no production or real-book acceptance claimed',
             'python':sys.version.split()[0],'test_files':len(results),
             'tests_run':sum(r['tests'] for r in results),'failed_files':sum(not r['passed'] for r in results),
             'failures':sum(r['failures'] for r in results),'errors':sum(r['errors'] for r in results),
             'skipped':sum(r['skipped'] for r in results),'duration_seconds':round(time.monotonic()-start,3),
             'passed':all(r['passed'] for r in results)}
    output=Path(args.output)
    if not output.is_absolute():output=ROOT/output
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps({'summary':summary,'results':results},indent=2)+'\n')
    print(json.dumps(summary,indent=2))
    return 0 if summary['passed'] else 1

if __name__=='__main__':
    raise SystemExit(main())
