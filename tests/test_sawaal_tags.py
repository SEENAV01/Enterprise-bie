"""The sawaal-suchi and stage tags (design v2, padav 2; Navin, 5 December 2026, 18:34: "Shuru karo"): the closed lists,
a heading's tags checked against them, a film read back into the same words, a writer's tags compared with a film, and
the stage that has BIE's writer tag a heading with its golden held back. Offline: Claude is a stand-in."""
import argparse
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import codex_vm  # noqa: E402
import vm_claude_tags  # noqa: E402
from bie.brain import patra, sawaal  # noqa: E402
from tests.test_vm_claude_film import chapter, parts  # noqa: E402

NAMUNA = sawaal.NAMUNA_TAGS / "11.6.3c.json"


def tiny_tags(lines):
    return {"schema": sawaal.SCHEMA, "film": "h1",
            "vastu_kosh": [{"naam": "PQ", "asli_shakal": "chhalla aur poonch", "rang": "amber", "hilte_hisse": "tairta hai",
                            "duniya": "Membrane", "scale": "anu", "asli_naap": "1 nm"},
                           {"naam": "H⁺", "asli_shakal": "proton", "rang": "sunehra", "hilte_hisse": "chalta hai",
                            "duniya": "Membrane", "scale": "kan", "asli_naap": "bahut chhota"}],
            "duniya": [{"naam": "Membrane", "scale": "anu", "jagahen": ["stroma", "lumen"],
                        "cheezon_ki_jagah": "upar stroma, neeche lumen", "misaal_ka_mel": ""}],
            "lines": [{"n": 1, "kaam": ["daava"], "shape": "kram", "duniya": "Membrane", "cheezein": ["PQ", "H⁺"],
                       "kriya": "le jaana", "shabd": "le jaata", "raasta": "stroma → lumen", "badlaav": "",
                       "dekhna": "PQ H⁺ ko stroma se lumen le jaaye"},
                      {"n": 2, "kaam": "sawaal", "shape": "ek baat", "duniya": "Membrane", "cheezein": ["H⁺"],
                       "kriya": "bas dikhana", "shabd": "kahan", "raasta": "", "badlaav": "",
                       "dekhna": "lumen mein H⁺, sawaal khula"}][:len(lines)]}


class Lists(unittest.TestCase):
    def test_the_lists_are_closed_named_and_hold_no_golden_answer(self):
        lists = sawaal.load()
        self.assertEqual([len(sawaal.names(lists, k)) for k in ("kaam", "shape", "scale", "kriya")], [19, 15, 10, 17])
        for name in ("exam", "dhoondhna"):              # Claude's decisions of 5 December, 16:43, Navin delegated
            self.assertIn(name, sawaal.names(lists, "kaam") + sawaal.names(lists, "kriya"))
        self.assertTrue(any("asli naap" in f for f in lists["vastu_kosh"]))
        self.assertEqual([f["khana"] for f in lists["line"]],
                         ["kaam", "shape", "duniya", "cheezein", "kriya + shabd", "raasta", "badlaav", "hisaab",
                          "dekhna zaroori", "naya"])   # daave were asked from 18 December (B) and taken out the same day
        # (Navin's card); hisaab from 21 December: what a line breaks or joins, which the film code draws for any chapter
        self.assertTrue(any(f.startswith("smiles") for f in lists["vastu_kosh"]))
        self.assertNotIn("golden", sawaal.LISTS_PATH.read_text(encoding="utf-8").lower())   # a writer under test reads it

    def test_a_line_is_not_called_samjhaana_when_its_job_has_a_name(self):
        # 27 December 2026: on a Physics film 25 of 42 lines could only be called samjhaana; three jobs were missing
        def said(text, *kaam):
            return " ".join(sawaal.kaam_problems([{"n": 1, "kaam": list(kaam)}], [text]))
        self.assertIn("hisaab", said("Toh y = 3 × 4 = 12 metre.", "samjhaana"))
        self.assertIn("hisaab", said("30 bata 6, yaani 5 metre har second.", "samjhaana"))
        self.assertEqual(said("Toh y = 3 × 4 = 12 metre.", "hisaab"), "")
        self.assertEqual(said("Patti mein 3 parat hain.", "samjhaana"), "")
        self.assertEqual(said("Chaar mein se ek gaya, teen bache.", "samjhaana"), "")       # code cannot tell this one; the writer names it
        self.assertIn("sthiti", said("Upar ki direction ko plus lo.", "samjhaana"))
        self.assertIn("sthiti", said("Jis pal gend chali, wahi t = 0 hai.", "matlab"))
        self.assertEqual(said("Upar ki direction ko plus lo.", "sthiti"), "")
        self.assertEqual(said("t = 0 par gola kahan tha?", "sawaal"), "")               # a moment named, not a zero being set (2.2f, lines 4, 6, 10)
        rows = [{"n": n, "kaam": ["samjhaana"]} for n in range(1, 13)]
        self.assertIn("12 of 12 lines are only samjhaana", " ".join(sawaal.kaam_problems(rows, ["Patti hari hai."] * 12)))
        for row in rows[:6]:
            row["kaam"] = ["kyun"]
        self.assertEqual(sawaal.kaam_problems(rows, ["Patti hari hai."] * 12), [])

    def test_what_the_first_blind_test_taught_the_lists(self):
        # job tg1, 5 December 2026: the golden asked its questions by an action (Pᵢ tries and falls back, the ball tries
        # the slope), never by a card; ten golden lines kept H⁺ or the dam's water flowing behind them
        lists = sawaal.load()
        ask = [k for k in lists["kaam"] if k["naam"] == "sawaal"][0]["code"]
        self.assertIn("chaal", ask)
        self.assertFalse(ask.startswith("card"))
        self.assertIn("peeche chalti cheez", [f["khana"] for f in lists["duniya"]])


class Check(unittest.TestCase):
    def test_good_tags_pass_and_every_break_is_named(self):
        lines = ["PQ H⁺ ko stroma se lumen tak le jaata hai.", "Socho, yeh H⁺ kahan se aaya?"]
        self.assertEqual(sawaal.check(tiny_tags(lines), lines), [])
        bad = tiny_tags(lines)
        bad["lines"][0].update(kaam=["padhana"], shabd="udta", raasta="", cheezein=["NADPH"])
        bad["lines"][1]["kriya"] = "aana-jaana"
        bad["vastu_kosh"][0]["scale"] = "bahut chhota"
        found = "\n".join(sawaal.check(bad, lines))
        for part in ("line 1: kaam", "line 1: shabd 'udta' is not in the line", "line 1: kriya le jaana needs raasta",
                     "line 1: 'NADPH' is not in the vastu-kosh", "line 2: kriya aana-jaana needs raasta",
                     "vastu_kosh PQ: scale"):
            self.assertIn(part, found)
        short = tiny_tags(lines)
        short["lines"] = short["lines"][:1]
        self.assertIn("lines missing: [2]", sawaal.check(short, lines))

    def test_a_line_that_says_something_is_made_shows_the_making(self):
        lines = ["Is raaste mein ATP ke saath NADPH bhi banta hai.", "Aage hum dekhenge ki ATP kis tareeke se banta hai."]
        tags = tiny_tags(["x", "y"])
        tags["vastu_kosh"].append(dict(tags["vastu_kosh"][1], naam="NADPH"))
        tags["lines"] = [dict(n=1, kaam=["daava"], shape="ek baat", duniya="Membrane", cheezein=["NADPH"], kriya="dikhna",
                              shabd="NADPH", raasta="", badlaav="", dekhna="NADPH dikhe"),
                         dict(n=2, kaam=["ishaara"], shape="ek baat", duniya="Membrane", cheezein=["NADPH"], kriya="dikhna",
                              shabd="Aage", raasta="", badlaav="", dekhna="khula sawaal")]
        found = sawaal.check(tags, lines)
        self.assertEqual(len(found), 1)                          # the look ahead of line 2 makes nothing yet
        self.assertIn("line 1: the line says something is made", found[0])
        tags["lines"][0].update(kriya="judna", badlaav="NADP⁺ aur H⁺ judkar NADPH")
        self.assertEqual(sawaal.check(tags, lines), [])

    def test_a_line_that_fits_no_list_name_asks_for_a_new_saancha_and_the_script_stays(self):
        # Navin, 6 December 2026: "script nahi badlegi, BIE ko uske liye naya saancha ya tareeka seekhna hoga"
        lines = ["PQ H⁺ ko le jaata hai", "H⁺ kahan jaata hai?"]
        tags = tiny_tags(lines)
        tags["lines"][0]["naya"] = "membrane ke andar tairne ka saancha"
        self.assertEqual(sawaal.check(tags, lines), [])
        tags["lines"][0]["naya"] = ["list"]
        self.assertTrue(any("naya must be a sentence" in p for p in sawaal.check(tags, lines)))
        tags["lines"][0]["naya"] = "bahut " * 31
        self.assertTrue(any("naya longer" in p for p in sawaal.check(tags, lines)))

    def test_the_example_of_film_a_passes_the_check(self):
        tags = json.loads(NAMUNA.read_text(encoding="utf-8"))
        self.assertEqual(len(tags["lines"]), 45)
        self.assertEqual(sawaal.check(tags, [row["says"] for row in tags["lines"]]), [])

    def test_the_example_of_the_golden_film_passes_the_check_and_is_held_from_its_own_heading(self):
        golden = sawaal.NAMUNA_TAGS / "11.6.3a.json"
        tags = json.loads(golden.read_text(encoding="utf-8"))
        self.assertEqual(len(tags["lines"]), 48)
        self.assertEqual(sawaal.check(tags, [row["says"] for row in tags["lines"]]), [])
        self.assertIn(golden, vm_claude_tags.held("h11-6-3a"))
        self.assertNotIn(golden, vm_claude_tags.held("h11-6-3c"))      # for 11.6.3c it is the level to learn
        flows = [w["naam"] for w in tags["duniya"] if w.get("peeche_chalti")]
        self.assertIn("Baandh", flows)


class FilmDid(unittest.TestCase):
    def test_a_film_sentence_in_the_lists_words(self):
        drift = {"roman": "x", "moves": [{"what": "H+", "points": [[50, 50], [55, 52], [50, 50]], "loop": True}]}
        self.assertFalse(sawaal.film_did(drift)["trip"])                    # H⁺ drifting in the lumen goes nowhere
        flow = {"roman": "x", "moves": [{"what": "H+", "points": [[33, 14], [37, 51]], "loop": True}]}
        self.assertTrue(sawaal.film_did(flow)["trip"])                      # a flow along the book's arrow
        carried = sawaal.film_did({"roman": "x", "moves": [{"what": "H+", "points": [[39, 44], [42, 54]], "by": "pq"}]})
        self.assertEqual(carried["kriya"], ["le jaana"])
        broken = sawaal.film_did({"roman": "Par aisa nahi hai.", "unsketch": [{"id": "g", "how": "shatter", "on": "nahi"}]})
        self.assertEqual((broken["kriya"], broken["change"], broken["kaam_signs"]), (["tootna"], True, ["galatfahmi"]))
        cleared = sawaal.film_did({"roman": "x", "unsketch": [{"id": "g", "how": "fade", "on": ""}]})
        self.assertEqual((cleared["kriya"], cleared["change"]), (["bas dikhana"], False))   # only clears the screen
        card = sawaal.film_did({"roman": "x", "pins": [{"label": "Do raaste", "card": True}]})
        self.assertTrue(card["card"])
        self.assertIn("sawaal", card["kaam_signs"])
        counted = sawaal.film_did({"roman": "x", "count": {"groups": [{"n": 2, "label": "H⁺"}]}})
        self.assertEqual((counted["kriya"], counted["change"]), (["ginna"], True))

    def test_a_worlds_background_flow_is_not_a_lines_trip(self):
        flow = {"what": "H+", "points": [[5, 84], [95, 85]], "loop": True}
        film = {"shots": [{"id": "S1", "place": "Membrane", "visual": {"type": "cutaway"}, "sentences": [
            {"roman": "Ise chemiosmotic kehte hain.", "moves": [flow], "words": [{"text": "CHEMIOSMOTIC", "do": "show"}]},
            {"roman": "Ab is shabd ko todo.", "moves": [flow], "words": [{"text": "CHEMI", "do": "split"}]}]}]}
        lines = [s["roman"] for s in film["shots"][0]["sentences"]]
        tags = tiny_tags(lines)
        for row, word in zip(tags["lines"], ("chemiosmotic", "shabd")):
            row.update(kaam=["naya shabd"], kriya="dikhna", shabd=word, raasta="", badlaav="", cheezein=["H⁺"])
        result = sawaal.compare(tags, film)
        self.assertEqual(result["score"]["line"]["percent"], 100.0)         # the big words are the lines' own action
        self.assertEqual(result["lines"][0]["film"]["background"], ["H+"])
        self.assertEqual(result["score"]["background"]["agree"], 0)          # the writer did not name the flow
        tags["duniya"][0]["peeche_chalti"] = "H⁺ membrane ke aar-paar behte rahein"
        self.assertEqual(sawaal.compare(tags, film)["score"]["background"]["percent"], 100.0)
        spun = sawaal.film_did({"roman": "x", "acts": [{"part": "cf1", "do": "spin"}, {"part": "gend", "do": "push"}]})
        self.assertFalse(spun["change"])                                    # a spin or a push leaves no new state

    def test_tags_compared_with_a_film_line_by_line(self):
        lines = ["PQ H⁺ ko stroma se lumen tak le jaata hai.", "Socho, yeh H⁺ kahan se aaya?"]
        film = {"shots": [{"id": "S1", "place": "Membrane", "visual": {"type": "cutaway"}, "sentences": [
            {"roman": lines[0], "moves": [{"what": "H+", "points": [[40, 10], [42, 60]], "by": "pq"}]},
            {"roman": lines[1], "pins": [{"label": "Kahan se?", "card": True}]}]}]}
        result = sawaal.compare(tiny_tags(lines), film)
        self.assertEqual(result["score"]["line"]["percent"], 100.0)
        self.assertEqual(result["score"]["card"], {"agree": 1, "of": 1, "percent": 100.0})
        self.assertEqual(result["score"]["duniya"]["percent"], 100.0)
        moved = tiny_tags(lines)
        moved["lines"][0].update(kriya="dikhna", raasta="")
        worse = sawaal.compare(moved, film)
        self.assertEqual(worse["score"]["line"]["agree"], 1)
        self.assertFalse(worse["lines"][0]["agree"]["raasta"])


class Stage(unittest.TestCase):
    def setUp(self):
        from unittest import mock
        quiet = mock.patch.object(vm_claude_tags, "shabd_kaam", return_value={})      # the voice's words are asked after the form (tests/test_bolo_kosh.py): these tests count the form's calls
        self.shabd = quiet.start()
        self.addCleanup(quiet.stop)
        plain = mock.patch.object(vm_claude_tags, "chitra_kaam", return_value={})     # and the films' pictures (tests/test_chitra_suchi.py)
        self.chitra = plain.start()
        self.addCleanup(plain.stop)
        parda = mock.patch.object(vm_claude_tags, "parda_kaam", return_value={})      # and what is read on their screen, in English (tests/test_parda_bhasha.py)
        parda.start()
        self.addCleanup(parda.stop)
        panna = mock.patch.object(vm_claude_tags, "panna_kaam", return_value={})      # and on their notes' pages (tests/test_panna_bhasha.py)
        panna.start()
        self.addCleanup(panna.stop)
        shak = mock.patch.object(vm_claude_tags, "shak_kaam", return_value={})        # and the doubts of their learners (tests/test_shak.py)
        shak.start()
        self.addCleanup(shak.stop)
        gehra = mock.patch.object(vm_claude_tags, "gehra_kaam", return_value={})      # and the notes' answers (tests/test_kyun_gehra.py)
        self.gehra = gehra.start()
        self.addCleanup(gehra.stop)

    def test_the_job_form(self):
        good = {"job": codex_vm.JOB_SCHEMA, "id": "tg1-tags-1163a", "section": "studio", "stage": "tags",
                "maker": "claude", "from_run": "https://example.org/run", "videos": "h11-6-3a"}
        self.assertEqual(codex_vm.validate(good)["stage"], "tags")
        for bad in (dict(good, maker="codex"), {k: v for k, v in good.items() if k != "videos"},
                    {k: v for k, v in good.items() if k != "from_run"}):
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)
        cmd = codex_vm.argv(codex_vm.validate(good), Path("/tmp/out"), python="py")
        self.assertEqual(cmd[2:4], [str(ROOT / "tools" / "vm_claude.py"), "tags"])
        self.assertEqual(cmd[cmd.index("--videos") + 1], "h11-6-3a")
        self.assertNotIn("--brain", cmd)

    def test_a_tag_job_may_name_a_lighter_writer(self):
        # Navin, 6 December 2026, 01:33: "sasti jaanch kar lete hai tg2 ko halke model par dobara chala kar"
        good = {"job": codex_vm.JOB_SCHEMA, "id": "tg2s-tags-1163c", "section": "studio", "stage": "tags",
                "maker": "claude", "from_run": "https://example.org/run", "videos": "h11-6-3c", "writer_model": "sonnet",
                "effort": "high"}
        cmd = codex_vm.argv(codex_vm.validate(good), Path("/tmp/out"), python="py")
        self.assertEqual(cmd[cmd.index("--writer-model") + 1], "sonnet")
        self.assertEqual(cmd[cmd.index("--effort") + 1], "high")
        for bad in (dict(good, writer_model="gpt"), dict(good, effort="huge"),
                    dict(good, stage="script", videos="")):
            bad = {k: v for k, v in bad.items() if v != ""}
            with self.assertRaises(codex_vm.JobError):
                codex_vm.validate(bad)
        env = {"CLAUDE_CONFIG_DIR": "/var/lib/bie/claude", "BIE_HOME": "/var/lib/bie"}
        light = vm_claude_tags.command("task", Path("/w"), binary="claude", env=env, model="haiku", effort="medium")
        self.assertEqual(light[light.index("--model") + 1:light.index("--model") + 2], ["haiku"])
        self.assertEqual(light[light.index("--effort") + 1], "medium")
        usual = vm_claude_tags.command("task", Path("/w"), binary="claude", env=env)
        self.assertEqual(usual[usual.index("--model") + 1], "opus")             # the script writer's, when not named

    def test_the_writer_may_not_run_anything_and_never_sees_the_golden_or_its_own_example(self):
        env = {"CLAUDE_CONFIG_DIR": "/var/lib/bie/claude", "BIE_HOME": "/var/lib/bie"}
        work = Path("/var/lib/bie/out/work")
        hold = vm_claude_tags.held("h11-6-3a")
        cmd = vm_claude_tags.command("task", work, binary="claude", env=env, hold=hold)
        allowed = cmd[cmd.index("--allowedTools") + 1:cmd.index("--disallowedTools")]
        self.assertFalse([a for a in allowed if a.startswith("Bash")])
        self.assertIn(f"Write(/{work}/**)", allowed)
        refused = cmd[cmd.index("--disallowedTools") + 1:]
        for secret in ("/var/lib/bie/claude", "/var/lib/bie/codex", "/var/lib/bie/deploy_key", "/etc", "/root"):
            self.assertIn(f"Read(/{secret}/**)", refused)
        self.assertIn(f"Read(/{ROOT / 'bie' / 'brain' / 'namuna_film' / '11.6.3a'}/**)", refused)
        self.assertIn(f"Read(/{ROOT / '.claude/skills/bie-scene-planner/references/vyakaran.md'})", refused)
        self.assertNotIn(f"Read(/{NAMUNA})", refused)                    # another heading's example: the level to learn
        self.assertIn(f"Read(/{NAMUNA})", sum((["Read(/%s)" % p] for p in vm_claude_tags.held("h11-6-3c")), []))

    def _made(self, tmp: Path) -> tuple:
        """The stage run once over a small script, its writer played here: (summary, the messages, the calls, the run's folder)."""
        run_dir = tmp / "run"
        run_dir.mkdir()
        (run_dir / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
        (run_dir / "script.json").write_text(json.dumps({"chapter_title": "T", "parts": parts()}), encoding="utf-8")
        out = tmp / "out"
        calls, cmds = [], []

        def fake_run(cmd, **kw):
            task, work = cmd[2], out / "work"
            calls.append(task)
            cmds.append(cmd)
            films, points, film = {}, {}, None
            for row in (work / "lines.md").read_text(encoding="utf-8").splitlines():
                if row.startswith("== "):
                    film = row[3:].split(":", 1)[0]
                    films[film], points[film] = [], []
                elif row[:1].isdigit():
                    point, said = re.match(r"\d+\. (?:\[(.+?)\] )?(.*)", row).groups()
                    films[film].append(said)
                    points[film] += [point] if point and point not in points[film] else []
            kosh = {"schema": "bie.chhaya-kosh/1", "heading": "11.6", "vastu_kosh": [
                {"naam": "Patta", "asli_shakal": "hara patta", "rang": "hara", "hilte_hisse": "nahi", "duniya": "Bagicha",
                 "scale": "sharir", "asli_naap": "10 cm"}],
                "duniya": [{"naam": "Bagicha", "scale": "roz", "jagahen": ["ped"], "cheezon_ki_jagah": "beech mein ped",
                            "misaal_ka_mel": "", "peeche_chalti": ""}]}
            (work / "kosh.json").write_text(json.dumps(kosh, ensure_ascii=False), encoding="utf-8")
            if len(calls) > 1:                                 # what its things are made of, or why nothing opens up; forgotten once
                (work / "banavat.json").write_text(json.dumps({"schema": "bie.banavat-heading/1", "banavat": [], "nahi": "patta andar se nahi dikhta"}), encoding="utf-8")
            for fid, texts in films.items():
                rows = [{"n": n, "kaam": ["samjhaana"], "shape": "ek baat", "duniya": "Bagicha", "cheezein": ["Patta"],
                         "kriya": "bas dikhana", "shabd": text.split()[-1].strip(".?!"), "raasta": "", "badlaav": "",
                         "dekhna": "patta dikhe"} for n, text in enumerate(texts, 1)]
                if len(calls) == 1:
                    rows[0]["kaam"] = ["padhana"]          # the first answer breaks the list once
                if len(calls) == 2:
                    rows[0]["naya"] = "patte ki naso mein paani chadhne ka naya saancha"
                # the soch, written in the same sitting (27 December 2026); the first answer forgets its teaching points
                thought = {"schema": "bie.chhaya-soch/1", "film": fid, "lines": [
                    {"n": n, "ankahi": [], "kise": {w: "Patta aur ped" for w in ("dono", "wahi", "yahi", "usi", "isi")
                                                    if w in text.lower().split()},
                     "pal": [{"shabd": text.split()[-1].strip(".?!"), "cheez": "Patta", "kriya": "bas dikhana", "dikhe": f"patta {n} dikhe"}],
                     "maan": []} for n, text in enumerate(texts, 1)],
                    "baatein": [{"point": p, "shart": "", "kyun": [], "galat": [], "khel": {"nahi": "sirf jaanch ka namuna"},
                                 "notes": [{"khaana": "chitra", "kya": "ek patta"}]} for p in points[fid]]}
                # one sheet of rows for what the line does and what it means (28 December 2026)
                (work / f"film-{fid}.txt").write_text(patra.likho(rows, thought.pop("lines")), encoding="utf-8")
                if len(calls) > 1:
                    (work / f"soch-{fid}.json").write_text(json.dumps(thought, ensure_ascii=False), encoding="utf-8")
            return argparse.Namespace(returncode=0, stdout=json.dumps({"result": "DONE", "session_id": "s1",
                                                                        "num_turns": 3}), stderr="")
        args = argparse.Namespace(out=str(out), from_run=str(run_dir), chapter_map="", videos="h11-6", course="NEET")
        summary = vm_claude_tags.run_tags(args, run=fake_run, binary="claude")
        return summary, calls, cmds, out

    def test_the_stage_checks_the_writers_chhaya_and_gives_the_problems_back(self):
        # Navin, 6 December 2026: everything in one message, the heading's things once, one sheet per film
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            summary, calls, cmds, out = self._made(tmp)
            self.assertEqual(summary["status"], "ok", summary.get("error"))
            self.assertEqual(summary["rounds"], 2)
            self.assertEqual((self.shabd.call_count, summary["shabd"]), (1, {}))      # and once, when the form is right, what the voice and the subtitles want
            self.assertIn("samjhaana", calls[0])                          # the lists are in the message
            self.assertIn("do not look for other files", calls[0])
            # job ch3 (6 December 2026): six films at once put Mitchell's story in one world and showed "the experiments
            # proved him right" as photo frames; the lesson is in the message
            self.assertIn("never one world for the whole story", calls[0])
            self.assertIn("shows that experiment being done", calls[0])
            self.assertIn("11.6.3a", summary["example"])                  # the golden's chhaya is the example
            self.assertIn("kaam must be one or two", calls[1])
            self.assertIn("THE SOCH", calls[0])                           # one form for film, game and notes
            self.assertIn("pal chuno", calls[0])                          # the learner's moves are in the message
            self.assertIn("APNE AAP NAHI", calls[0])                      # and another heading's thinking as the example
            self.assertNotIn("MOTION MODEL", calls[0])                    # a heading with no motion is not told of one
            self.assertIn("soch-h11-6.json was not written", calls[1])
            self.assertIn("banavat.json was not written", calls[1])
            self.assertIn("Thylakoid membrane (Stroma, Lumen", calls[0])  # what BIE holds is not asked for again
            allowed = cmds[0][cmds[0].index("--allowedTools") + 1:cmds[0].index("--disallowedTools")]
            self.assertFalse([a for a in allowed if a.startswith(("Read(/" + str(ROOT) + "/**", "Glob", "Grep", "Bash"))])
            for name in ("tags.json", "lines.md", "chhaya.json", "board.html", "tags-h11-6.json", "soch.json", "banavat.json"):
                self.assertTrue((out / name).exists(), name)
            self.assertFalse((out / "work").exists())
            saved = json.loads((out / "SUMMARY.json").read_text(encoding="utf-8"))
            self.assertEqual((saved["stage"], saved["problems"], saved["films"]), ("tags", [], ["h11-6"]))
            self.assertIn("happening", saved["jaan"])
            board = (out / "board.html").read_text(encoding="utf-8")
            self.assertIn("<svg", board)
            self.assertIn("patta 1 dikhe", board)

    def test_a_few_rows_are_mended_in_a_short_sitting_of_their_own(self):
        """Job an1-a, 1 January 2027: the last three rows of 150 lines were mended in the long sitting, twice 315 thousand tokens."""
        from bie.brain import patra
        sheet = "3 | yaad | ek baat | Bagicha\n* hara | Patta | dikhna | patta dikhe\n\n12 | daava | ek baat | Bagicha\n- ek baat\n* giri | Patta | dikhna | patta\n"
        self.assertEqual([sheet[slice(*patra.khand(sheet, n))].split(" |")[0] for n in (3, 12)], ["3", "12"])
        self.assertIsNone(patra.khand(sheet, 1))
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "film-h1.txt").write_text(sheet, encoding="utf-8")
            (work / "soch-h1.json").write_text(json.dumps({"saamaan": {}, "baatein": [{"point": "k1", "kyun": [1]}, {"point": "k2", "kyun": [2]}]}), encoding="utf-8")
            texts = {"h1": ["a"] * 11 + ["Patti giri."]}
            found = ["film-h1.txt line 12: dekhna says nothing", "film-h1.txt line 12: ankahi is long", "soch-h1.json baat k2: kyun: 40 words, at most 30"]
            rows = vm_claude_tags.chhoti_rows(found, work, texts)
            self.assertEqual([(k, len(r[1]), r[2]) for k, r in rows.items()], [(("film-h1.txt", "12"), 2, "Patti giri."), (("soch-h1.json", "k2"), 1, "")])
            task = vm_claude_tags.chhoti_task(rows, work, "Bagicha")
            self.assertIn("== film-h1.txt 12 ==\nWRONG: film-h1.txt line 12: dekhna says nothing", task)
            self.assertNotIn("3 | yaad", task)
            # many, or one that needs the lists, or one of no row: the long sitting
            for other in (found * 3, ["film-h1.txt line 12: pal 1: 'Ped' is not in the vastu-kosh"], ["kosh.json: colour missing"], ["film-h1.txt line 40: x"], ["soch-h1.json baat k9: x"], []):
                self.assertEqual(vm_claude_tags.chhoti_rows(other, work, texts), {}, other)
            (work / "theek.txt").write_text("== film-h1.txt 12 ==\n12 | daava | ek baat | Bagicha\n* giri | Patta | dikhna | patta zameen par\n\n== film-h1.txt 3 ==\n3 | badla | x | y\n== soch-h1.json k2 ==\n{\"point\": \"k2\", \"kyun\": [3]}\n", encoding="utf-8")
            self.assertEqual(vm_claude_tags.chhoti_lagao(rows, work), 2)             # a row nobody asked for is not taken
            now = (work / "film-h1.txt").read_text(encoding="utf-8")
            self.assertTrue(now.startswith("3 | yaad | ek baat | Bagicha\n* hara"))
            self.assertIn("patta zameen par", now)
            self.assertNotIn("- ek baat", now)
            self.assertEqual(json.loads((work / "soch-h1.json").read_text())["baatein"], [{"point": "k1", "kyun": [1]}, {"point": "k2", "kyun": [3]}])
            self.assertFalse((work / "theek.txt").exists())
            for spoilt in ("", "== film-h1.txt 12 ==\n12 | a | b | c\n13 | d | e | f\n", "== soch-h1.json k2 ==\n{not json}\n"):
                (work / "theek.txt").write_text(spoilt, encoding="utf-8")
                self.assertEqual(vm_claude_tags.chhoti_lagao(rows, work), 0, spoilt)
            self.assertEqual((work / "film-h1.txt").read_text(encoding="utf-8"), now)

    def test_an_earlier_filling_is_mended_not_written_again(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            work = tmp / "w"
            work.mkdir()
            old = tmp / "old"
            old.mkdir()
            kosh = [{"naam": "Patta", "rang": "hara", "id": "patta"}]
            lines = [{"n": 1, "kaam": ["samjhaana"], "shape": "ek baat", "duniya": "Bagicha", "cheezein": ["Patta"], "kriya": "dikhna", "shabd": "hara", "raasta": "", "badlaav": "",
                      "dekhna": "patta dikhe"}]
            moment = {"n": 1, "ankahi": [], "kise": {}, "pal": [{"shabd": "hara", "cheez": "Patta", "kriya": "dikhna", "dikhe": "patta dikhe"}], "maan": []}
            films = {f: {"title": "", "lines": ["Patta hara hai."], "tags": {"heading": "11.6", "vastu_kosh": kosh, "duniya": [{"naam": "Bagicha"}],
                                                                             "lines": lines}} for f in ("h1a", "h1b")}
            (old / "chhaya.json").write_text(json.dumps({"films": films}), encoding="utf-8")
            (old / "soch.json").write_text(json.dumps({"films": {"h1a": {"film": "h1a", "lines": [moment], "baatein": []}}}), encoding="utf-8")

            def read(base, name):
                return json.loads((Path(base) / name).read_text(encoding="utf-8"))
            self.assertEqual(vm_claude_tags.pichhla(str(old), work, ["h1a", "h1b"], read), ["h1a"])       # h1b has no soch: it is not held
            _, parts, thought, wrong = vm_claude_tags.read_chhaya(work, ["h1a"])
            self.assertEqual((parts["h1a"]["lines"], thought["h1a"]["lines"], wrong), (lines, [moment], []))
            self.assertNotIn("id", json.loads((work / "kosh.json").read_text())["vastu_kosh"][0])          # code gives the ids again

    def _again(self, spoil, videos="h11-6", likha="patta theek dikhe", chhoti=None, cmds=None):
        """One filling made by the stage, spoiled by ``spoil``, then given back to the stage as ``chhaya``."""
        calls = []
        with tempfile.TemporaryDirectory() as tmp:
            first = self._made(Path(tmp))[3]
            soch_path = first / "soch.json"
            data = json.loads(soch_path.read_text(encoding="utf-8"))
            film = data["films"]["h11-6"]
            spoil(film)
            soch_path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

            def fake_run(cmd, **kwargs):
                task = cmd[cmd.index("-p") + 1]
                calls.append(task)
                work = Path(cmd[cmd.index("--add-dir") + 1])
                cmds.append(cmd) if cmds is not None else None
                if chhoti is not None and "theek.txt" in task:          # the short sitting
                    (work / "theek.txt").write_text(chhoti, encoding="utf-8")
                    return argparse.Namespace(returncode=0, stdout=json.dumps({"result": "DONE", "session_id": "kaun", "num_turns": 1}), stderr="")
                path = work / "film-h11-6.txt"
                rows = path.read_text(encoding="utf-8").splitlines()
                at = next(i for i, row in enumerate(rows) if row.startswith("*"))
                rows[at] = " | ".join([*rows[at].split(" | ")[:3], likha])
                path.write_text("\n".join(rows), encoding="utf-8")
                return argparse.Namespace(returncode=0, stdout=json.dumps({"result": "DONE", "session_id": "s2", "num_turns": 2}), stderr="")
            args = argparse.Namespace(out=str(Path(tmp) / "out2"), from_run=str(Path(tmp) / "run"), chapter_map="", videos=videos, course="NEET",
                                      chhaya=str(first))
            summary = vm_claude_tags.run_tags(args, run=fake_run, binary="claude")
            after = json.loads((Path(tmp) / "out2" / "soch.json").read_text(encoding="utf-8"))["films"]["h11-6"]
        return calls, summary, film, after

    def test_only_what_todays_checks_find_goes_back_to_the_writer(self):
        calls, summary, before, after = self._again(lambda film: film["lines"][0]["pal"][0].update(dikhe=""))
        self.assertEqual((summary["status"], len(calls), summary["sudhaar"]["problems"]), ("ok", 1, 1), summary.get("error"))
        self.assertIn("written already", calls[0])
        self.assertIn("film-h11-6.txt line 1", calls[0])
        self.assertNotIn("APNE AAP NAHI", calls[0].split("THE PROBLEMS:")[1])
        self.assertEqual(after["lines"][1:], before["lines"][1:])                       # the rest stands as it was

    def test_the_last_row_goes_to_a_short_sitting_and_when_that_fails_back_to_the_long_one(self):
        bura = lambda film: film["lines"][0]["pal"][0].update(dikhe="")
        row = {}
        self._again(lambda film: row.update(film["lines"][0]["pal"][0]))
        theek = f"== film-h11-6.txt 1 ==\n1 | samjhaana | ek baat | Bagicha\n* {row['shabd']} | Patta | bas dikhana | patta ab theek dikhe\n"
        cmds = []
        calls, summary, _, after = self._again(bura, likha="bahut " * 60, chhoti=theek, cmds=cmds)
        self.assertEqual((summary["status"], summary["problems"], [s["round"] for s in summary["steps"]]), ("ok", [], [0, "1 (a few rows)"]), summary.get("error"))
        self.assertNotIn("--resume", cmds[1])
        self.assertIn("THE TEACHER SAYS: ", calls[1])
        self.assertEqual(after["lines"][0]["pal"][0]["dikhe"], "patta ab theek dikhe")
        cmds.clear()
        calls, summary, _, _ = self._again(bura, likha="bahut " * 60, chhoti="", cmds=cmds)           # he wrote nothing: the long sitting goes on, and no other short one is tried
        self.assertEqual([s["round"] for s in summary["steps"]], [0, "1 (a few rows)", 2, 3])
        self.assertEqual(["s2" in c for c in cmds], [False, False, True, True])

    def test_what_code_cannot_draw_from_the_form_is_told_once(self):
        # 28 December 2026: the measuring worlds are drawn by code; the writer hears once what the form does not say, a maker gets the rest
        from unittest import mock
        from bie.brain import soch_karo
        from bie.brain.saancha import gati
        got = {"karo": {}, "bane": [1], "baaki": {2: ["'gap': say in tak the very line that is written on Board, not 'kuchh likha aaye'"]}, "naapne": 2}
        with mock.patch.object(soch_karo, "likho", return_value=got):
            with mock.patch.object(gati, "for_heading", return_value=None) as asked:
                def spoil(film):
                    film["kiska"] = {"Patta": ""}
                    asked.return_value = gati.lao("keph102_2_2")
                calls, summary, _, _ = self._again(spoil)
        self.assertEqual((summary["status"], len(calls)), ("ok", 1), summary.get("error"))
        self.assertIn("These lines it could not draw as you mean them", calls[0])
        self.assertIn("film-h11-6.txt line 2: 'gap': say in tak", calls[0])
        self.assertEqual(summary["karo"], {"h11-6": {"naapne": 2, "bane": 1, "baaki": {2: got["baaki"][2]}}})

    def test_a_right_form_made_worse_by_a_last_mending_is_put_back(self):
        # 11.6, 29 December 2026: asked once more for what code could not draw, the writer broke twelve lines; the rounds ran out, and three games were never asked
        from unittest import mock
        from bie.brain import soch_karo
        got = {"karo": {}, "bane": [1], "baaki": {2: ["'gap': say in tak the very line that is written on Board"]}, "naapne": 2}
        with mock.patch.object(soch_karo, "likho", return_value=got):
            calls, summary, before, after = self._again(lambda film: None, likha="bahut " * 60)
        self.assertEqual((summary["status"], summary["problems"], len(calls)), ("ok", [], vm_claude_tags.MAX_ROUNDS + 1), summary.get("error"))
        self.assertIn("dikhe", summary["wapas"][0])
        self.assertEqual(after, before)

    def test_a_thing_of_a_measuring_world_is_known_by_its_own_list(self):
        kosh = {"vastu_kosh": [{"naam": "Patta"}], "duniya": [{"naam": "Graph ki duniya"}]}
        thought = {"f": {"saamaan": {"Graph ki duniya": [{"naam": "Utaar ka teer", "card": "naap.teer"}, {"naam": "Patta", "card": "naap.dabba"}, {"naam": "Bina card", "card": "naap.nahi"}], "Koi aur": [{"naam": "X", "card": "naap.teer"}]}}}
        got = vm_claude_tags.saamaan_kosh(kosh, thought)
        self.assertEqual([t["naam"] for t in got["vastu_kosh"]], ["Patta", "Utaar ka teer"])
        self.assertTrue(all(got["vastu_kosh"][1][k] for k in ("asli_shakal", "rang", "hilte_hisse", "duniya", "scale", "asli_naap")))
        self.assertEqual(len(kosh["vastu_kosh"]), 1)
        self.assertIsNone(vm_claude_tags.saamaan_kosh(None, thought))

    def test_the_games_are_asked_for_by_a_word_beside_the_films(self):
        from unittest import mock
        import vm_claude_parchi
        with mock.patch.object(vm_claude_parchi, "likho", return_value={"points": 1, "bane": 1}) as wrote:
            calls, summary, _, _ = self._again(lambda film: None, "h11-6,khel,k4")
        self.assertEqual((summary["status"], summary["films"], summary["khel"], calls), ("ok", ["h11-6"], {"points": 1, "bane": 1}, []), summary.get("error"))
        self.assertEqual(wrote.call_args.kwargs["only"], ["k4"])
        self.assertIn("khel-duniya.html", vm_claude_tags.PUBLISH)

    def test_the_run_says_which_lines_no_motion_stands_behind(self):
        from unittest import mock
        import vm_claude_saancha
        with mock.patch.object(vm_claude_saancha, "is_motion", return_value=True), \
                mock.patch.object(vm_claude_saancha, "script_points", return_value={"11.6-k1": ["Patta 40 m door gira.", "Patta hara hai."]}):
            _, summary, _, _ = self._again(lambda film: None)
        self.assertEqual((summary["status"], summary["bina_gati"]), ("ok", {"lines": 1, "chhoote": {"11.6-k1 line 1": ["40 m"]}}))

    def test_codes_own_fault_never_costs_the_writers_run(self):
        # ph28, 28 December 2026: "IndexError" in code's drawing, after 18 minutes of writing, and the bundle was never written
        from unittest import mock
        from bie.brain import soch_karo
        from bie.brain.saancha import gati
        for broken in ({"side_effect": IndexError("list assignment index out of range")},
                       {"return_value": {"karo": {}, "bane": [], "baaki": {1: [f"{soch_karo.RUKA}: IndexError: x"]}, "naapne": 1}}):
            with mock.patch.object(soch_karo, "likho", **broken), mock.patch.object(gati, "for_heading", return_value=None) as asked:
                def spoil(film):
                    film["kiska"] = {"Patta": ""}
                    asked.return_value = gati.lao("keph102_2_2")
                calls, summary, _, after = self._again(spoil)
            self.assertEqual((summary["status"], summary["error"], len(calls)), ("ok", None, 0))      # nothing is asked of the writer for it
            self.assertIn("IndexError", summary["karo_error"]["h11-6"])
            self.assertTrue(after["lines"])

    def test_a_filling_with_nothing_wrong_costs_no_writer(self):
        calls, summary, before, after = self._again(lambda film: None)
        self.assertEqual((summary["status"], calls, summary["rounds"]), ("ok", [], 0), summary.get("error"))
        self.assertEqual(after, before)


if __name__ == "__main__":
    unittest.main()
