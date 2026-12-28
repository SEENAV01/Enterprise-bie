"""BIE writes a heading's shared model itself (stage saancha, register 2.9 for 2.2): names in, ids out, every fault told."""
import argparse
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for one in (str(ROOT), str(ROOT / "tools")):
    if one not in sys.path:
        sys.path.insert(0, one)

import codex_vm  # noqa: E402
import vm_claude_saancha as vs  # noqa: E402
from bie.brain import saancha  # noqa: E402
from bie.brain.saancha import likho  # noqa: E402
if str(ROOT / "tests") not in sys.path:
    sys.path.insert(0, str(ROOT / "tests"))
import claude_gati  # noqa: E402


def setUpModule():          # Claude's models of 2.1 and 2.2 (tests/claude_gati.py)
    claude_gati.start()


def tearDownModule():
    claude_gati.stop()


def in_names(model: dict) -> dict:
    """A model of ids said in names, as a writer writes one."""
    t, p = ({i: v["naam"] for i, v in model[k].items()} for k in ("cheezein", "jagahen"))

    def side(d):
        return {f"{t[k.split('@')[0]]}@{p[k.split('@')[1]]}": n for k, n in d.items()}
    return {"schema": likho.DRAFT, "naam": model["naam"], "srot": "NCERT", "had": "raftaar nahi",
            "jagahen": {v["naam"]: ({"beech": [p[b] for b in v["beech"]]} if v.get("beech") else {}) for v in model["jagahen"].values()},
            "cheezein": {v["naam"]: {k: v[k] for k in v if k != "naam"} for v in model["cheezein"].values()},
            "shuru": side(model["shuru"]), "nateeja": list(side({k: 1 for k in model["nateeja"]})),
            "kadam": [dict({k: s[k] for k in ("naam", "kitab", "kehna")}, kaun=t[s["kaun"]], leta=side(s["leta"]), deta=side(s["deta"]),
                           electron={"se": t[s["electron"]["se"]], "ko": t[s["electron"]["ko"]], "n": s["electron"]["n"]} if s.get("electron") else {})
                      for s in model["kadam"]],
            "kitab": [dict({k: f[k] for k in f if k not in ("cheez", "shuru", "kadam")}, cheez=next(iter(side({f["cheez"]: 1}))),
                           **({"kadam": next(s["naam"] for s in model["kadam"] if s["id"] == f["kadam"])} if f.get("kadam") else {}),
                           **({"shuru": side(f["shuru"])} if f.get("shuru") else {})) for f in model["kitab"]],
            "agar": [dict({k: q[k] for k in ("sawaal", "kyun")}, band=[t[x] for x in q.get("band") or []], bina=[t[x] for x in q.get("bina") or []])
                     for q in model["agar"]]}


ETS = saancha.lao("shwasan_ets")
ITEMS = {i: {"content": f"item {i}", "ncert_section": "12.4.2", "ncert_title": "ETS"}
         for i in {s["kitab"] for s in ETS["kadam"]} | {f["kahan"] for f in ETS["kitab"]}}


class Names(unittest.TestCase):
    def test_the_example_the_writer_learns_from_holds(self):
        items = {i: {} for i in ("p006-i4", "p006-i7")}
        model, wrong = likho.bano(vs.EXAMPLE, "1.2", items)
        self.assertEqual(wrong, [])
        self.assertEqual(saancha.agar(model, band=model["agar"][0]["band"])["ruke"], [s["id"] for s in model["kadam"]])

    def test_a_model_in_names_gets_the_ids_every_output_uses(self):
        model, wrong = likho.bano(in_names(ETS), "12.4.2", ITEMS)
        self.assertEqual(wrong, [])
        self.assertIn("anu.nadh", model["cheezein"])
        self.assertIn("anu.atp", model["cheezein"])
        self.assertEqual(saancha.chalao(model)["ghatna"].__len__(), saancha.chalao(ETS)["ghatna"].__len__())
        self.assertEqual(likho.mel(ETS, model), {"kadam": [6, 6], "kam": [], "naye": [], "ginti": [6, 6]})

    def test_empty_and_loaded_carriers_of_one_name_stay_two_things(self):
        model, wrong = likho.bano(in_names(ETS), "12.4.2", ITEMS)
        self.assertEqual(len(model["cheezein"]), len(ETS["cheezein"]))
        cyt = [i for i, v in model["cheezein"].items() if v["naam"].startswith("Cytochrome c")]
        self.assertEqual(len(cyt), 2)

    def test_each_fault_is_told_in_the_writers_words(self):
        d = in_names(ETS)
        faults = {
            "write it as": lambda x: x["kadam"][0]["leta"].update({"NADPH@Matrix": 1}),
            "is not a book item": lambda x: x["kadam"][0].update(kitab="p099-i1"),
            "atoms are not kept": lambda x: x["kadam"][5]["deta"].pop("H₂O@Matrix"),
            "at least 2 what-ifs": lambda x: x.update(agar=[]),
            "kehna are both due": lambda x: x["kadam"][1].update(kehna=""),
            "the book says": lambda x: x["kitab"][4].pop("farak"),
            "is missing or not": lambda x: x.pop("shuru"),
        }
        for words, fault in faults.items():
            x = copy.deepcopy(d)
            fault(x)
            wrong = likho.bano(x, "12.4.2", ITEMS)[1]
            self.assertTrue(any(words in w for w in wrong), (words, wrong))

    def test_how_far_two_models_agree(self):
        less = copy.deepcopy(ETS)
        less["kadam"][3]["leta"]["koshika.cytochrome-c@koshika.intermembrane-space"] = 1
        got = likho.mel(ETS, less)
        self.assertEqual(got["kadam"], [5, 6])
        self.assertEqual((got["kam"], got["naye"]), (["UQH₂ se cytochrome c"], ["UQH₂ se cytochrome c"]))


class Stage(unittest.TestCase):
    JOB = {"job": codex_vm.JOB_SCHEMA, "id": "m1-saancha-1242", "section": "studio", "stage": "saancha", "maker": "claude",
           "from_run": "https://example.org/run", "videos": "h12-4-2"}

    def test_the_job_form(self):
        job = codex_vm.validate(self.JOB)
        cmd = codex_vm.argv(job, Path("/tmp/out"), python="py")
        self.assertEqual(cmd[2:4], [str(ROOT / "tools" / "vm_claude.py"), "saancha"])
        for bad in (dict(self.JOB, maker="codex"), dict(self.JOB, videos="h12-4-2,h12-3"), dict(self.JOB, videos="/etc"),
                    {k: v for k, v in self.JOB.items() if k != "from_run"}):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)

    def test_the_writer_is_told_what_is_wrong_and_never_sees_the_first_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            run_dir, out = Path(tmp) / "run", Path(tmp) / "out"
            run_dir.mkdir()
            other = {"p001-i1": {"content": "another heading's line", "ncert_section": "12.1"}}
            (run_dir / "chapter_map.json").write_text(json.dumps({"items": dict(ITEMS, **other)}), encoding="utf-8")
            cmds = []

            def writer(cmd, **kw):
                cmds.append(cmd)
                draft = in_names(ETS)
                if len(cmds) == 1:
                    draft["kadam"][4]["deta"]["H₂O@Matrix"] = 1               # one water from an O₂
                (out / "work" / "likha.json").write_text(json.dumps(draft, ensure_ascii=False), encoding="utf-8")
                return argparse.Namespace(returncode=0, stderr="", stdout=json.dumps({"result": "DONE", "session_id": "s", "num_turns": 2}))
            args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h12-4-2")
            got = vs.run_saancha(args, run=writer, binary="claude")
            self.assertEqual((got["status"], got["rounds"], got["error"]), ("ok", 2, None), got)
            self.assertEqual(got["mel"], {"shwasan_ets": {"kadam": [6, 6], "kam": [], "naye": [], "ginti": [6, 6]}})
            self.assertNotIn("another heading's line", cmds[0][2])
            self.assertIn("atoms are not kept", cmds[1][2])
            refused = cmds[0][cmds[0].index("--disallowedTools") + 1:]
            self.assertIn(f"Read(/{ROOT / 'bie/brain/saancha/shwasan_ets.json'})", refused)
            allowed = cmds[0][cmds[0].index("--allowedTools") + 1:cmds[0].index("--disallowedTools")]
            self.assertFalse([a for a in allowed if a.startswith("Bash")])
            self.assertEqual(saancha.jaanch(json.loads((out / "saancha.json").read_text(encoding="utf-8"))), [])
            self.assertTrue((out / "saancha.html").is_file())
            self.assertFalse((out / "work").exists())


class ALongMessage(unittest.TestCase):
    def test_a_message_longer_than_a_command_takes_reaches_the_writer_whole(self):
        """Job ph31-a, 28 December 2026: the form of a heading of 463 lines was longer than one word of a command may be."""
        import os
        import vm_claude
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp) / "claude"
            fake.write_text(f"#!{sys.executable}\nimport json, sys\nargs = sys.argv[1:]\n"
                            "said = args[1] if args[1] != '--model' else sys.stdin.read()\n"
                            "print(json.dumps({'result': [len(said), args[-1], args[1][:7]], 'session_id': 's'}))\n", encoding="utf-8")
            fake.chmod(0o755)
            for long in (10, 200_000):
                got = vm_claude.call_writer([str(fake), "-p", "क" * long, "--model", "opus"], dict(os.environ))["result"]
                self.assertEqual(got[:2], [long, "opus"])
                self.assertEqual(got[2] == "--model", long > 10)


class MotionModel(unittest.TestCase):
    """A Physics heading about motion: BIE's writer writes its gati model (Navin, 25 December 2026, 19:07)."""
    COURSE = "NEET / JEE + Class 11 Physics (NCERT), Chapter 2: Motion in a Straight Line"

    def test_the_writer_writes_the_motion_checked_by_code_and_compared(self):
        from bie.brain.saancha import gati
        theirs = gati.lao("keph102_2_1")
        with tempfile.TemporaryDirectory() as tmp:
            run_dir, out = Path(tmp) / "run", Path(tmp) / "out"
            run_dir.mkdir()
            items = {"p001-i4": {"content": "Motion is common to everything in the universe.", "ncert_section": "2.1",
                                 "ncert_title": "Introduction"}}
            (run_dir / "chapter_map.json").write_text(json.dumps({"items": items}), encoding="utf-8")
            points = [{"id": f"2.1-k{k}", "says": [f"Line {n} of k{k}." for n in range(1, 13)]} for k in (6, 8)]
            (run_dir / "script.json").write_text(json.dumps({"parts": [{"section": "2.1", "points": points}]}), encoding="utf-8")
            cmds = []

            def writer(cmd, **kw):
                cmds.append(cmd)
                draft = copy.deepcopy(theirs)
                if len(cmds) == 1:
                    draft["likha"][2]["kitna"] = "25"                    # the engine reaches the far end at 20 s, not 25
                    draft["likha"][3]["kahan"] = "2.1-k8 line 40"          # no such line
                else:
                    draft["likha"] = draft["likha"][1:]                   # a fact the held model has is left out
                (out / "work" / "gati.json").write_text(json.dumps(draft, ensure_ascii=False), encoding="utf-8")
                return argparse.Namespace(returncode=0, stderr="", stdout=json.dumps({"result": "DONE", "session_id": "s", "num_turns": 2}))
            args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h2-1", course=self.COURSE)
            got = vs.run_saancha(args, run=writer, binary="claude")
            self.assertEqual((got["status"], got["kind"], got["rounds"], got["error"]), ("ok", "gati", 2, None), got)
            self.assertEqual(got["mel"]["keph102_2_1"]["facts"], [5, 6])
            self.assertEqual(got["milao"], {"keph102_2_1": [6, 6]})           # and comes back in (gati.milao)
            self.assertEqual(len(json.loads((out / "gati-likha.json").read_text(encoding="utf-8"))["likha"]), len(theirs["likha"]) - 1)
            self.assertIn("2.1-k6", cmds[0][2])                             # the script's points, numbered
            self.assertIn("line 9: Line 9 of k6.", cmds[0][2])
            self.assertIn("motion gives 20", cmds[1][2])
            self.assertIn("point 2.1-k8 has lines 1 to 12", cmds[1][2])
            refused = cmds[0][cmds[0].index("--disallowedTools") + 1:]
            self.assertIn(f"Read(/{ROOT / 'bie/brain/saancha/gati_namune/keph102_2_1.json'})", refused)
            self.assertEqual(gati.jaanch(json.loads((out / "gati.json").read_text(encoding="utf-8"))), [])
            self.assertFalse((out / "work").exists())

    def test_a_true_model_that_leaves_out_the_scripts_own_car_is_asked_about_once(self):
        likha = lambda kya, kitna, unit, line, **ask: {"kya": kya, "kitna": kitna, "ikai": unit, "kahan": f"2.4-k1 line {line}", "nikalo": ask}
        draft = {"schema": "bie.gati/1", "heading": ["2.4"], "ikai": {"x": "m", "t": "s", "v": "m/s", "a": "m/s²"}, "cheezein": {"gend": {"naam": "Gend"}},
                 "gati": {"gend": [{"t": [0, 5], "x0": "25", "v0": "20", "a": "-10"}]}, "kitab": [],
                 "likha": [likha("zameen tak", "5", "s", 1, kab="gend", x=0)]}
        with tempfile.TemporaryDirectory() as tmp:
            run_dir, out = Path(tmp) / "run", Path(tmp) / "out"
            run_dir.mkdir()
            (run_dir / "chapter_map.json").write_text(json.dumps({"items": {"p1": {"content": "A ball is thrown.", "ncert_section": "2.4"}}}), encoding="utf-8")
            says = ["Gend 5 s mein zameen par.", "Gaadi brake ke baad 40 m chali.", "Earth ki radius 6400 km hai."]
            (run_dir / "script.json").write_text(json.dumps({"parts": [{"section": "2.4", "points": [{"id": "2.4-k1", "says": says}]}]}), encoding="utf-8")
            tasks = []

            def writer(cmd, **kw):
                tasks.append(cmd[2])
                if len(tasks) == 2:
                    draft["cheezein"]["gaadi"] = {"naam": "Gaadi"}
                    draft["gati"]["gaadi"] = [{"t": [0, 4], "x0": "0", "v0": "20", "a": "-5"}]
                    draft["likha"].append(likha("rukne tak", "40", "m", 2, ucchtam="gaadi"))
                (out / "work" / "gati.json").write_text(json.dumps(draft, ensure_ascii=False), encoding="utf-8")
                return argparse.Namespace(returncode=0, stderr="", stdout=json.dumps({"result": "DONE", "session_id": "s", "num_turns": 2}))
            got = vs.run_saancha(argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h2-4", course=self.COURSE), run=writer, binary="claude")
        self.assertEqual((got["status"], got["rounds"], got["problems"], got["error"]), ("ok", 2, [], None))
        self.assertIn("- 2.4-k1 line 2: 40 m", tasks[1])
        self.assertIn("Leave the ones that are nobody's motion", tasks[1])
        self.assertEqual([s["chhoote"] for s in got["steps"]], [2, 1])
        self.assertEqual(got["chhoote"], {"2.4-k1 line 3": ["6400 km"]})                     # told once; nobody's motion is left as it is

    def test_only_a_physics_motion_heading_takes_this_way(self):
        self.assertTrue(vs.is_motion(self.COURSE, "Introduction"))
        self.assertFalse(vs.is_motion("NEET + Class 11 Biology (NCERT), Chapter 12: Respiration in Plants", "ETS"))
        self.assertFalse(vs.is_motion("Class 11 Physics, Chapter 1: Units and Measurement", "Introduction"))

    def test_the_example_the_writer_learns_from_holds(self):
        from bie.brain.saancha import gati
        self.assertEqual(gati.jaanch(vs.GATI_EXAMPLE), [])


if __name__ == "__main__":
    unittest.main()
