"""A place or a mover that BIE has drawn once is not drawn again (bie/brain/manch_chitra, tools/manch_rakho.py)."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import manch  # noqa: E402


class TheShelf(unittest.TestCase):
    def test_every_picture_on_it_is_the_one_on_record_and_was_asked_with_todays_words(self):
        said = json.loads((manch.SHELF / "kahan_se.json").read_text(encoding="utf-8"))
        files = {p.stem for p in manch.SHELF.glob("*.webp")}
        self.assertEqual(files, set(said))
        for pid, one in said.items():
            self.assertEqual(hashlib.sha256((manch.SHELF / f"{pid}.webp").read_bytes()).hexdigest(), one["sha256"], pid)
            self.assertTrue(one["job"] and one["prompt"], pid)
            self.assertEqual(manch.rakha(pid, manch.prompts([pid])["prompts"][0]["prompt"]), manch.SHELF / f"{pid}.webp", pid)
        self.assertIsNone(manch.rakha("car-red", "another car"))
        self.assertIsNone(manch.rakha("nahi-hai", ""))

    def test_a_film_orders_only_what_is_not_there(self):
        import vm_claude_film
        asked = []

        def image_run(prompts, out, client=None):
            from PIL import Image
            asked.extend(p["id"] for p in prompts["prompts"])
            (out / "images").mkdir(parents=True)
            for p in prompts["prompts"]:
                Image.new("RGB", (32, 18)).save(out / "images" / f"{p['id']}.png")
            return {"status": "ok"}
        mine = {"id": "s1-khet", "prompt": "A field."}
        with tempfile.TemporaryDirectory() as tmp:
            got = vm_claude_film.draw([mine, *manch.prompts(["car-red"])["prompts"]], Path(tmp) / "pictures", image_run=image_run)
            self.assertEqual((asked, got["failed"], got["kept"]), (["s1-khet"], [], ["car-red"]))
            self.assertEqual(got["made"], {"car-red": ["car-red.png"], "s1-khet": ["s1-khet.png"]})
            self.assertTrue((Path(tmp) / "pictures" / "car-red.png").exists())
        with tempfile.TemporaryDirectory() as tmp:
            got = vm_claude_film.draw(manch.prompts(["car-red", "ball-red"])["prompts"], Path(tmp) / "pictures", image_run=mock.Mock(side_effect=AssertionError("nothing is to be drawn")))
            self.assertEqual(set(got["made"]), {"car-red", "ball-red"})

    def test_what_is_kept_says_what_it_was_asked_with(self):
        import manch_rakho
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            run, shelf = Path(tmp) / "vm-naya-a-brain-image", Path(tmp) / "shelf"
            (run / "images").mkdir(parents=True)
            Image.new("RGB", (64, 36), (20, 90, 40)).save(run / "images" / "plate-x.png")
            (run / "prompts.json").write_text(json.dumps({"prompts": [{"id": "plate-x", "prompt": "A field."}]}), encoding="utf-8")
            with mock.patch.object(manch, "SHELF", shelf):
                self.assertEqual(manch_rakho.rakho(run, []), ["plate-x"])
                self.assertEqual(json.loads((shelf / "kahan_se.json").read_text(encoding="utf-8"))["plate-x"]["job"], "naya-a")
                self.assertEqual(manch.rakha("plate-x", "A field."), shelf / "plate-x.webp")
                self.assertIsNone(manch.rakha("plate-x", "A field with a well."))


if __name__ == "__main__":
    unittest.main()
