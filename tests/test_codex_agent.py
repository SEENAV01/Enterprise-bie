"""Codex brought to the VM Claude's level for the film stage (Navin, 3 December 2026, 19:04: "codex Wale faisle mein
security oar meri haan hai tum use usi level par leke aao"). The brain test showed Codex had no eyes and checks of its
own; BIE now serves them turn after turn: LOOK at a picture or a frame, READ a text file, CHECK with film_check. Codex
stays read-only with no shell, so BIE opens only the work folder's pictures and frames and the repository's text."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import film_brain  # noqa: E402


class Asks(unittest.TestCase):
    def test_a_reply_asks_to_look_read_check_or_says_done(self):
        got = film_brain.asks("<<<LOOK frames/32-0207.2.jpg>>>\n<<<LOOK {work}/pictures/ruled/naav.jpg>>>\n"
                              "<<<READ bie/brain/studio_film.py>>> <<<CHECK>>>")
        self.assertEqual(got["looks"], ["frames/32-0207.2.jpg", "{work}/pictures/ruled/naav.jpg"])
        self.assertEqual(got["reads"], ["bie/brain/studio_film.py"])
        self.assertTrue(got["check"])
        self.assertFalse(got["done"])
        self.assertTrue(film_brain.asks("sab theek\n<<<DONE>>>")["done"])

    def test_the_step_message_offers_the_tools_only_to_an_agent(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "lines.md").write_text("1. x")
            agent = film_brain.step_message("plan", "Step 1 of 3.", work, agent=True)["content"][0]["text"]
            plain = film_brain.step_message("plan", "Step 1 of 3.", work)["content"][0]["text"]
        self.assertIn("<<<LOOK path>>>", agent)
        self.assertIn(f"up to {film_brain.TURNS} replies", agent)
        self.assertNotIn("<<<LOOK path>>>", plain)


class Serve(unittest.TestCase):
    def test_bie_serves_pictures_from_the_work_folder_and_text_from_the_repository_only(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "work"
            (work / "frames").mkdir(parents=True)
            (work / "pictures" / "ruled").mkdir(parents=True)
            Image.new("RGB", (64, 36)).save(work / "frames" / "32-0207.2.jpg")
            Image.new("RGB", (64, 36)).save(work / "pictures" / "ruled" / "naav.jpg")
            (work / "film.json").write_text(json.dumps({"shots": []}))
            secret = Path(tmp) / "bie.env"
            secret.write_text("GEMINI_API_KEY=abc")
            text, images = film_brain.serve(
                work, looks=["frames/32-0207.2.jpg", "{work}/pictures/ruled/naav.jpg", "frames", "../bie.env",
                             "/etc/passwd", "film.json"],
                reads=["film.json", "tools/film_check.py", "../bie.env", "/etc/passwd", ".git/config",
                       "bie/brain/namuna_film/11.6.3a/film.json"],
                hold=[ROOT / "bie" / "brain" / "namuna_film" / "11.6.3a"])
        self.assertEqual([label for label, _ in images], ["{work}/frames/32-0207.2.jpg", "{work}/pictures/ruled/naav.jpg"])
        self.assertIn("LOOK frames: a folder; its files (1): 32-0207.2.jpg", text)
        self.assertIn("LOOK ../bie.env: no such picture", text)
        self.assertIn("LOOK /etc/passwd: no such picture", text)
        self.assertIn("LOOK film.json: not a picture", text)
        self.assertIn('<file path="film.json">', text)
        self.assertIn('<file path="tools/film_check.py">', text)
        for refused in ("../bie.env", "/etc/passwd", ".git/config", "bie/brain/namuna_film/11.6.3a/film.json"):
            self.assertIn(f"READ {refused}: BIE cannot give this file", text)
        self.assertNotIn("GEMINI_API_KEY", text)

    def test_a_long_file_comes_in_parts_and_the_rest_is_asked_with_at(self):
        # test 2 (job cx5, 3 December 2026): film A's form was 74,483 characters; Codex asked twice in words for the
        # rest and got the first 60,000 again both times
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            body = "".join(f"{k:09d}\n" for k in range(13000))           # 130,000 characters
            (work / "film.json").write_text(body)
            first, _ = film_brain.serve(work, reads=["film.json"])
            more = film_brain.asks(first)["reads"]                        # the cut line is itself a READ to copy
            second, _ = film_brain.serve(work, reads=more)
            last, _ = film_brain.serve(work, reads=["film.json @120000"])
            past, _ = film_brain.serve(work, reads=["film.json @999999"])
        cut = film_brain.MAX_READ
        self.assertIn(f"cut by BIE at character {cut} of 130000", first)
        self.assertEqual(more, [f"film.json @{cut}"])
        self.assertIn(f'<file path="film.json" from="{cut}">\n{body[cut:cut + 30]}', second)
        self.assertIn(f"@{2 * cut}>>>", second)
        self.assertIn(body[-20:], last)
        self.assertNotIn("cut by BIE", last)
        self.assertIn('<file path="film.json" from="130000">', past)

    def test_a_frame_asked_in_another_spelling_is_the_same_frame(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "frames").mkdir()
            for name in ("25-0160.0.jpg", "25-0160.5.jpg", "26-0160.0.jpg"):
                Image.new("RGB", (8, 8)).save(work / "frames" / name)
            text, images = film_brain.serve(work, looks=["frames/25-160.0.jpg", "frames/25-160.5.jpg", "frames/25-161.jpg"])
        self.assertEqual([p.name for _, p in images], ["25-0160.0.jpg", "25-0160.5.jpg"])
        self.assertIn("LOOK frames/25-161.jpg: no such picture", text)

    def test_too_many_images_in_one_reply_wait_for_the_next(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            names = []
            for k in range(film_brain.MAX_LOOKS + 2):
                Image.new("RGB", (8, 8)).save(work / f"f{k}.jpg")
                names.append(f"f{k}.jpg")
            text, images = film_brain.serve(work, looks=names)
        self.assertEqual(len(images), film_brain.MAX_LOOKS)
        self.assertEqual(text.count("ask again in the next"), 2)

    def test_older_images_leave_the_conversation(self):
        img = {"type": "image", "media_type": "image/jpeg", "data": "AA"}
        msgs = [{"role": "system", "content": "s"}, {"role": "user", "content": [{"type": "text", "text": "a"}, img]},
                {"role": "assistant", "content": "b"}, {"role": "user", "content": [{"type": "text", "text": "c"}, img]}]
        thin = film_brain.thin(msgs)
        self.assertEqual(thin[1]["content"][1], {"type": "text", "text": film_brain.SEEN})
        self.assertEqual(thin[3]["content"][1], img)                   # the last turn keeps its images
        self.assertEqual(msgs[1]["content"][1], img)                   # the conversation itself is not changed


class Step(unittest.TestCase):
    def test_codex_looks_reads_checks_writes_and_ends_when_bie_finds_nothing(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "frames").mkdir()
            Image.new("RGB", (64, 36)).save(work / "frames" / "32-1.0.jpg")
            for name in ("lines.md", "question.json", "plan.md", "pictures.json", "placed.json", "flips.json",
                         "english.json", "watch.json", "build-report.json"):
                (work / name).write_text("{}" if name.endswith(".json") else "x")
            (work / "film.json").write_text(json.dumps({"shots": []}))
            seen = []
            replies = iter([
                "<<<LOOK frames/32-1.0.jpg>>>\n<<<READ tools/film_check.py>>>",
                "<<<FILE film.json>>>\n{\"shots\": [1]}\n<<<END>>>\n<<<CHECK>>>",
                "<<<FILE review.md>>>\nline 32: H atom on PQ\n<<<END>>>\n<<<DONE>>>"])

            def chat(messages):
                seen.append(messages)
                return {"content": next(replies), "usage": {"input_tokens": 10, "output_tokens": 2}}
            checks = iter([["dream_problems: S1: a bad ring"], [], []])
            real_find, real_check = film_brain.findings, film_brain.check_text
            film_brain.findings = lambda w: next(checks)
            film_brain.check_text = lambda w: "film_check found:\n- " + "\n- ".join(film_brain.findings(w))
            try:
                turns = film_brain.agent_step(chat, "the skill", "review", "Step 3 of 3.", work)
            finally:
                film_brain.findings, film_brain.check_text = real_find, real_check
        self.assertEqual([(t["turn"], t["looked"], t["read"], t["checked"], t["done"]) for t in turns],
                         [(1, 1, 1, False, False), (2, 0, 0, True, False), (3, 0, 0, False, True)])
        second = seen[1][-1]["content"]
        self.assertIn('<file path="tools/film_check.py">', second[0]["text"])
        self.assertEqual(second[1]["type"], "image")                   # the frame it asked for
        third = seen[2][-1]["content"]
        self.assertIn("BIE wrote film.json", third[0]["text"])
        self.assertIn("a bad ring", third[0]["text"])                  # its CHECK answered
        self.assertEqual(seen[2][3]["content"][1], {"type": "text", "text": film_brain.SEEN})   # the old frame left
        self.assertEqual(turns[-1]["found"], 0)


if __name__ == "__main__":
    unittest.main()
