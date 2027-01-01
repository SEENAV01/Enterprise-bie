"""What follows a right form is done at once where one piece does not need another, and the heading's pictures are drawn in the same job (tools/vm_claude_tags.py, ``Saath`` and ``tasveer_kaam``; 1 January 2027). Offline: Claude and Codex are plain objects here."""
import json
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import vm_claude_film  # noqa: E402
import vm_claude_parchi  # noqa: E402
import vm_claude_tags as vt  # noqa: E402
import vm_khel_tasveer as vk  # noqa: E402
from tests import test_sawaal_tags  # noqa: E402


class AtOnce(unittest.TestCase):
    def test_what_does_not_wait_goes_on_together_and_what_waits_comes_after(self):
        milo, kram, summary = threading.Barrier(2, timeout=5), [], {}
        saath = vt.Saath(summary, 3)
        saath.kaam("a", lambda: (milo.wait(), None)[1])                    # each waits for the other: one after the other they would never end
        saath.kaam("b", lambda: (milo.wait(), time.sleep(.05), kram.append("b"))[2] or {"b": 1})
        saath.kaam("c", lambda: kram.append("c") or {"c": 1}, ("a", "b", "never asked for"))
        saath.khatm()
        self.assertEqual((kram, summary["b"], summary["c"]), (["b", "c"], {"b": 1}, {"c": 1}))
        self.assertNotIn("a", summary)                                   # it had nothing to say
        self.assertEqual(set(summary["samay"]), {"a", "b", "c"})

    def test_what_goes_wrong_in_one_stops_no_other(self):
        for saath_hon in (1, 3):
            summary = {}
            saath = vt.Saath(summary, saath_hon)
            saath.kaam("gehra", lambda: (_ for _ in ()).throw(SystemExit("the writer stopped at the plan's limit: x")))
            saath.kaam("panna", lambda: {"texts": 2}, ("gehra",))
            saath.khatm()
            self.assertIn("plan's limit", summary["gehra"]["error"])
            self.assertEqual(summary["panna"], {"texts": 2})

    def test_one_after_the_other_when_one_sitting_is_allowed(self):
        kram, summary = [], {}
        saath = vt.Saath(summary, 1)
        for n in "abc":
            saath.kaam(n, lambda n=n: kram.append(n) or {"n": n})
        saath.khatm()
        self.assertEqual(kram, ["a", "b", "c"])


class TheWholeJob(unittest.TestCase):
    """A run of the stage with the work after the form replaced by plain functions that note when they begin and end."""

    def chalao(self, videos):
        pal, taala = [], threading.Lock()

        def nakli(naam, der=.02):
            def karo(*a, **k):
                with taala:
                    pal.append((naam, "shuru"))
                time.sleep(der)
                with taala:
                    pal.append((naam, "khatm"))
                return {"naam": naam}
            return karo
        stage = test_sawaal_tags.Stage("test_a_filling_with_nothing_wrong_costs_no_writer")
        with mock.patch.multiple(vt, gehra_kaam=nakli("gehra", .08), shabd_kaam=nakli("shabd"), parda_kaam=nakli("parda"), panna_kaam=nakli("panna"), shak_kaam=nakli("shak"), chitra_kaam=nakli("chitra"), dabbe_kaam=nakli("dabbe"),
                                 tasveer_kaam=nakli("tasveer")), mock.patch.object(vm_claude_parchi, "likho", nakli("khel")):
            _, summary, _, _ = stage._again(lambda film: None, videos)
        return pal, summary

    def test_each_waits_for_what_it_reads_and_for_nothing_else(self):
        pal, summary = self.chalao("h11-6,khel,k4,tasveer")
        self.assertEqual((summary["status"], summary["films"]), ("ok", ["h11-6"]), summary.get("error"))
        kab = {x: i for i, x in enumerate(pal)}
        for pehle, baad in (("khel", "parda"), ("shabd", "parda"), ("gehra", "panna"), ("parda", "panna"), ("gehra", "shak"), ("khel", "chitra"), ("chitra", "dabbe"), ("dabbe", "tasveer")):
            self.assertLess(kab[(pehle, "khatm")], kab[(baad, "shuru")], (pehle, baad))
        self.assertLess(kab[("chitra", "shuru")], kab[("gehra", "khatm")])       # the pictures are ordered while the notes are still being read
        self.assertEqual(summary["tasveer"], {"naam": "tasveer"})
        self.assertTrue({"khel", "gehra", "shabd", "parda", "panna", "chitra", "dabbe", "tasveer", "shak"} <= set(summary["samay"]))

    def test_pictures_are_drawn_here_only_when_they_are_asked_for(self):
        pal, summary = self.chalao("h11-6,khel,k4")
        self.assertNotIn(("tasveer", "shuru"), pal)
        self.assertNotIn("tasveer", summary)


class DrawnInTheSameJob(unittest.TestCase):
    def kaam(self, tmp, before="", run=None, cannot=()):
        work, out = tmp / "out" / "work", tmp / "out"
        work.mkdir(parents=True)
        (work / "chitra.json").write_text(json.dumps({"pictures": [{"id": "khet", "world": "Khet", "prompt": "a field", "need": {}, "haalat": [{"naam": "hara"}, {"naam": "sookha", "hai": "dry"}]}]}), encoding="utf-8")
        (work / "soch.json.adha").write_text("half", encoding="utf-8")
        dekha = {}

        def nakli(args, client, model, into, said, look=None):
            source = Path(args.from_run)
            dekha.update(files=sorted(p.relative_to(source).as_posix() for p in source.rglob("*") if p.is_file()), course=args.course, client=client, model=model, into=into)
            said.update(status="ok", chitra={"ordered": 1, "drawn": 1})
        with mock.patch.object(vm_claude_film, "cannot_draw", return_value=list(cannot)), mock.patch.object(vk, "run", run or nakli):
            got = vt.tasveer_kaam(work, out, "Class 11 Biology", before, client="codex", model="m")
        self.assertFalse((out / "tasveer-se").exists())
        return got, dekha, out

    def test_the_step_reads_this_runs_own_orders(self):
        with tempfile.TemporaryDirectory() as tmp:
            got, dekha, out = self.kaam(Path(tmp))
        self.assertEqual(got, {"status": "ok", "chitra": {"ordered": 1, "drawn": 1}})
        self.assertEqual((dekha["files"], dekha["course"], dekha["client"], dekha["model"], dekha["into"]), (["chitra.json"], "Class 11 Biology", "codex", "m", out))

    def test_what_an_earlier_run_drew_is_laid_before_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(tmp) / "old"
            (old / "chitra").mkdir(parents=True)
            (old / "chitra-maps.json").write_text('{"worlds": {}}', encoding="utf-8")
            from bie.brain import chitra_haalat
            for name in ("khet", chitra_haalat.naam("khet", 2), "other"):
                (old / "chitra" / f"{name}.jpg").write_bytes(b"jpg")
            _, dekha, _ = self.kaam(Path(tmp), str(old))
        self.assertEqual(dekha["files"], sorted(["chitra.json", "chitra-maps.json", "chitra/khet.jpg", f"chitra/{chitra_haalat.naam('khet', 2)}.jpg"]))

    def test_no_picture_asked_for_is_no_fault_and_a_codex_that_cannot_draw_is_said(self):
        def kuchh_nahi(*a, **k):
            raise RuntimeError("the run has no slip that asks for a picture (khel-dhaara.json)")
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.kaam(Path(tmp), run=kuchh_nahi)[0], {"status": "ok", "ordered": 0})
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.kaam(Path(tmp), cannot=["not signed in"])[0], {"status": "stopped: codex cannot draw", "problems": ["not signed in"]})


if __name__ == "__main__":
    unittest.main()
