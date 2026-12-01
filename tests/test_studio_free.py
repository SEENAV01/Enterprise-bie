"""Codex ka khula namuna (tools/vm_free_film.py): a film made by the maker with none of BIE's film rules (a check)."""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import codex_vm  # noqa: E402
import vm_free_film as free  # noqa: E402
import vm_studio  # noqa: E402

LINES = [{"roman": "Pani toota aur electron nikla.", "note": "x"}, {"roman": "Electron NADP+ tak gaya.", "note": "y"}]
PLAN = {"idea": "One membrane, the electron runs.", "scenes": [{"lines": [1, 2], "shows": "membrane"}],
        "pictures": [{"id": "membrane", "prompt": "A thylakoid membrane cutaway, photoreal, lumen below.", "for_lines": [1, 2]},
                     {"id": "Bad Id", "prompt": "never drawn because its id is not lowercase", "for_lines": []}]}
FRAGMENT = ("<style>#s{color:red}</style><div id='s'></div><script>window.onLine=function(i,s){};"
            "window.onTime=function(i,t,s){};</script>")


class FakeClient:
    def __init__(self, answers):
        self.answers, self.calls = list(answers), []

    def chat(self, *, model, messages, schema=None):
        self.calls.append({"messages": messages, "schema": schema})
        return {"content": self.answers.pop(0), "usage": {"input_tokens": 10, "output_tokens": 5}}


def fake_draw(client, prompt, target):
    from PIL import Image
    Image.new("RGB", (64, 36), (20, 90, 80)).save(target)
    return {"file": target.name}


class PlanAndFragment(unittest.TestCase):
    def test_plan_keeps_good_pictures_only(self):
        plan = free.parse_plan(json.dumps(PLAN))
        self.assertEqual([p["id"] for p in plan["pictures"]], ["membrane"])

    def test_plan_caps_pictures(self):
        many = dict(PLAN, pictures=[{"id": f"p{n}", "prompt": "a picture prompt long enough", "for_lines": []}
                                    for n in range(20)])
        self.assertEqual(len(free.parse_plan(many)["pictures"]), free.MAX_PICTURES)

    def test_plan_prompt_carries_navins_goal_and_every_line(self):
        lines = [{"text": "a", "seconds": 2.0}, {"text": "b", "seconds": 3.5}]
        text = free.plan_messages(lines, "11.6.3")[0]["content"]
        self.assertIn(free.GOAL, text)
        self.assertIn("2. (3.5 s) b", text)

    def test_fragment_drops_fences_and_document_wrapper(self):
        raw = "```html\n<!doctype html><html><head><style>a{}</style></head><body><div>x</div><script>1</script></body></html>\n```"
        out = free.fragment(raw)
        self.assertTrue(out.startswith("<style>a{}</style>"))
        self.assertNotIn("<body", out)
        self.assertIn("<script>1</script>", out)

    def test_missing_script_or_online_is_an_error(self):
        self.assertEqual(free.js_errors("<div></div>", node="/no/node"), ["the fragment has no <script>"])
        self.assertEqual(free.js_errors("<script>var a=1;</script>", node="/no/node"),
                         ["the script does not define window.onLine"])

    @unittest.skipUnless(shutil.which("node"), "node not on this machine")
    def test_node_finds_a_syntax_error(self):
        errors = free.js_errors("<script>window.onLine=function(i){ if (</script>")
        self.assertTrue(any("script 1" in e for e in errors))
        self.assertEqual(free.js_errors(FRAGMENT), [])


class ThePage(unittest.TestCase):
    def test_page_blocks_outside_loads_and_carries_voice_and_label(self):
        lines = [{"text": "a", "seconds": 2.0, "audio": "data:audio/mpeg;base64,AAA"}]
        html = free.page(FRAGMENT, lines, {"membrane": "data:image/webp;base64,BBB"}, "t")
        self.assertIn("Content-Security-Policy", html)
        self.assertIn("default-src 'none'", html)
        self.assertIn(free.LABEL, html)
        self.assertIn("data:audio/mpeg;base64,AAA", html)
        # the pictures and lines are defined before the maker's script runs
        self.assertLess(html.index("window.IMG="), html.index(FRAGMENT))

    def test_voice_lines_read_from_a_bie_film_page(self):
        data = {"shots": [{"sentences": [{"text": "one", "dur": 2.5, "audio": "data:a"}, {"text": "two", "dur": 1.0}]}]}
        page = "<script>const F=" + json.dumps(data) + ";const NS=1;</script>"
        self.assertEqual(free.voice_lines(page), [{"text": "one", "seconds": 2.5, "audio": "data:a"},
                                                   {"text": "two", "seconds": 1.0, "audio": ""}])


class TheRun(unittest.TestCase):
    def test_free_film_made_from_plan_pictures_and_code(self):
        client = FakeClient([json.dumps(PLAN), FRAGMENT])
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder)
            summary = {}
            args = types.SimpleNamespace(voice_from="", course="NEET")
            free.run(args, client, "m", out, summary, draw=fake_draw, node="/no/node",
                     questions=[{"id": "h11-6-3a", "teacher_lines": LINES, "heading": {"title": "11.6.3"}}])
            html = (out / "free" / "h11-6-3a.html").read_text(encoding="utf-8")
            self.assertIn("window.onLine", html)
            self.assertIn('"membrane": "data:image/webp', html)
            row = summary["free"][0]
            self.assertEqual((row["pictures_asked"], row["pictures_drawn"], row["code_rounds"]), (1, 1, 1))
            self.assertEqual(summary["status"], "ok")
            # the code call sees the drawn picture, and the plan call no BIE film rule
            self.assertEqual(sum(1 for p in client.calls[1]["messages"][1]["content"] if p.get("type") == "image"), 1)
            self.assertNotIn("dikhaya", client.calls[0]["messages"][0]["content"].lower())

    def test_the_films_come_from_film_list_as_the_films_stage_takes_them(self):
        # job free1 (1 December 2026): run() iterated film_list's (plan, questions) pair and stopped on KeyError 'id'
        from unittest import mock
        client = FakeClient([json.dumps(PLAN), FRAGMENT])
        q = {"id": "h11-6-3a", "teacher_lines": LINES, "heading": {"title": "11.6.3"}}
        with tempfile.TemporaryDirectory() as folder, \
                mock.patch.object(vm_studio, "film_list", return_value=({"questions": [q]}, [q])):
            summary = {}
            free.run(types.SimpleNamespace(voice_from="", course="NEET"), client, "m", Path(folder), summary,
                     draw=fake_draw, node="/no/node")
            self.assertEqual([r["qid"] for r in summary["free"]], ["h11-6-3a"])
            self.assertEqual(summary["status"], "ok")

    def test_a_script_without_online_is_sent_back(self):
        client = FakeClient([json.dumps(PLAN), "<div>no script</div>", FRAGMENT])
        with tempfile.TemporaryDirectory() as folder:
            summary = {}
            free.run(types.SimpleNamespace(voice_from=""), client, "m", Path(folder), summary, draw=fake_draw,
                     node="/no/node", questions=[{"id": "q", "teacher_lines": LINES}])
            self.assertEqual(summary["free"][0]["code_rounds"], 2)
            self.assertIn("has no <script>", client.calls[2]["messages"][-1]["content"])


class TheJob(unittest.TestCase):
    def test_job_takes_the_free_stage_and_a_voice_source(self):
        job = codex_vm.validate({"job": codex_vm.JOB_SCHEMA, "id": "free-1", "section": "studio", "stage": "free",
                                 "from_run": "https://raw.githubusercontent.com/x/y/z/run",
                                 "voice_from": "https://raw.githubusercontent.com/x/y/z/g1", "videos": "h11-6-3a"})
        cmd = codex_vm.argv(job, Path("/tmp/out"), "python3")
        self.assertIn("--voice-from", cmd)
        self.assertEqual(cmd[cmd.index("--stage") + 1], "free")

    def test_voice_source_must_be_https(self):
        with self.assertRaises(codex_vm.JobError):
            codex_vm.validate({"job": codex_vm.JOB_SCHEMA, "id": "free-2", "section": "studio", "stage": "free",
                               "from_run": "https://raw.githubusercontent.com/x/y/z/run", "voice_from": "/etc/passwd"})

    def test_studio_accepts_the_stage(self):
        self.assertIn("free", vm_studio.STAGES)


if __name__ == "__main__":
    unittest.main()
