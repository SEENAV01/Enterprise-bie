"""One colour key for a book (bie/brain/rang_kunji.py, register R14). Job b1 (11.6.3d): the chhaya's vastu_kosh had the
thylakoid membrane "gulabi", while the golden film of 11.6.3a and every 11.6.3 film draw it deep teal."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import rang_kunji as rk  # noqa: E402


class TheKey(unittest.TestCase):
    def test_the_key_is_the_golden_films_look_line(self):
        key = rk.book_key("biology-11")
        self.assertEqual(key["Thylakoid membrane"], "deep teal")
        self.assertEqual(key["PS II"], "forest green")
        self.assertEqual(key["FNR"], "violet")
        self.assertNotIn("stroma", key)                       # ivory: a colourless word is not a hue to keep
        self.assertEqual(rk.book_key("physics-11"), {})

    def test_a_look_line_read_by_code(self):
        self.assertEqual(rk.key_of("Membrane deep teal, stroma ivory; ATP synthase: CF0 ring amber, H+ gold-orange"),
                         {"Membrane": "deep teal", "CF0 ring": "amber", "H+": "gold-orange"})

    def test_the_golden_itself_has_no_conflict(self):
        film = json.loads((ROOT / "bie/brain/namuna_film/11.6.3a/film.json").read_text(encoding="utf-8"))
        pictures = {"pictures": [{"id": s["id"], "prompt": (s.get("visual") or {}).get("image_prompt", "")}
                                 for s in film["shots"]]}
        self.assertEqual(rk.problems(pictures), [])           # its diorama's "green" membrane is teal's neighbour


class TheChecks(unittest.TestCase):
    key = rk.book_key("biology-11")

    def test_a_prompt_that_fights_the_key(self):
        got = rk.check_prompt("A pink thylakoid membrane with a forest green PS II", self.key)
        self.assertEqual(got, [{"name": "Thylakoid membrane", "said": "pink", "key": "deep teal"}])

    def test_a_neighbouring_colour_is_the_same_colour(self):
        self.assertEqual(rk.check_prompt("a green thylakoid membrane, an orange stalk", self.key), [])

    def test_the_chhayas_kosh_in_hinglish(self):
        kosh = [{"naam": "Thylakoid membrane", "rang": "gulabi"}, {"naam": "H⁺", "rang": "sunehra-narangi, hari lakeer ke saath"},
                {"naam": "Lumen", "rang": "garam sunehra"}]
        self.assertEqual(rk.check_kosh(kosh, self.key), [{"name": "Thylakoid membrane", "said": "gulabi", "key": "deep teal"}])

    def test_code_swaps_the_wrong_colour_word(self):
        new, changes = rk.fix_prompt("16:9 cutaway: a pink thylakoid membrane runs across the picture.", self.key)
        self.assertEqual(new, "16:9 cutaway: a deep teal thylakoid membrane runs across the picture.")
        self.assertEqual(changes, [{"name": "Thylakoid membrane", "was": "pink", "now": "deep teal"}])
        self.assertEqual(rk.fix_prompt("a deep teal thylakoid membrane", self.key), ("a deep teal thylakoid membrane", []))

    def test_the_course_names_the_book(self):
        self.assertEqual(rk.book_of("NEET + Class 11 Biology (NCERT), Chapter 11: Photosynthesis in Higher Plants"),
                         "biology-11")
        self.assertEqual(rk.book_of("Class 11 Physics"), "")


class InTheFilmStage(unittest.TestCase):
    def test_the_pictures_are_fixed_before_drawing_and_the_kosh_reported(self):
        import vm_claude_film
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            pictures = {"pictures": [{"id": "thy", "prompt": "a pink thylakoid membrane across the picture", "grid": False}]}
            (work / "pictures.json").write_text(json.dumps(pictures))
            (work / "chhaya.json").write_text(json.dumps({"vastu_kosh": [{"naam": "Thylakoid membrane", "rang": "gulabi"}]}))
            got, report = vm_claude_film.colour_key(pictures, work, "NEET + Class 11 Biology")
            self.assertIn("deep teal thylakoid membrane", got["pictures"][0]["prompt"])
            self.assertIn("deep teal", json.loads((work / "pictures.json").read_text())["pictures"][0]["prompt"])
            self.assertEqual(report["book"], "biology-11")
            self.assertEqual(len(report["fixed"]), 1)
            self.assertEqual(report["kosh"][0]["said"], "gulabi")
            same, none = vm_claude_film.colour_key(pictures, work, "Class 11 Physics")
            self.assertEqual(none["fixed"], [])

    def test_film_check_names_it_for_the_maker(self):
        import film_check
        film = {"shots": []}
        pictures = {"pictures": [{"id": "thy", "prompt": "a pink thylakoid membrane", "grid": False}], "shots": {}}
        out = film_check.check(film, {"course": "Class 11 Biology", "teacher_lines": []}, pictures)
        self.assertTrue(any("R14" in p for p in out["pictures"]))


if __name__ == "__main__":
    unittest.main()
