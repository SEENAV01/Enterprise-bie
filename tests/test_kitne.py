"""Kitne (30 December 2026): a number a lesson says, against what the same lesson lists, counts on, subtracts or shows. The sentences here are our own."""
import gzip
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import kitne  # noqa: E402


class OneLine(unittest.TestCase):
    RIGHT = ("Mughal darbaar ke do bade kaam the: insaaf karna, aur lagaan tay karna.",
             "Iske teen hisse hain: jad, tana aur patti.",
             "Do graph milte hain: ek seedhi rekha, jo barabar chaal dikhati hai, aur ek mudi rekha, jo badalti chaal dikhati hai.",
             "Do raaste hain: graphically, yaani graph se, aur numerically, yaani table se.",
             "Kul nau seats thi: chaar purani party ki, aur paanch nayi party ki.",
             "Do jagah paani milta hai: nadiyon se, ya zameen ke neeche se.",
             "Teen shartein yaad rakho: raasta seedha, cheez chhoti, aur sirf chaal ka bayaan, wajah nahi.",
             "Chaar guna karo: ab bulbule 18 hain, yaani teen zyada.")
    WRONG = (("Mughal darbaar ke teen bade kaam the: insaaf karna, aur lagaan tay karna.", "lists 2"),
             ("Iske paanch hisse hain: jad, tana aur patti.", "lists 2 or 3"),
             ("Kul das seats thi: chaar purani party ki, aur paanch nayi party ki.", "= 9"),
             ("Do rang milte hain: laal, peela, neela aur hara.", "lists 3 or 4"))

    def test_a_right_line_is_left_alone(self):
        for line in self.RIGHT:
            with self.subTest(line=line):
                self.assertEqual(kitne.lines([line]), [])

    def test_a_wrong_count_or_sum_is_told(self):
        for line, why in self.WRONG:
            with self.subTest(line=line):
                got = kitne.lines([line])
                self.assertEqual(len(got), 1, got)
                self.assertIn(why, got[0][1])


class AcrossLines(unittest.TestCase):
    def test_a_counting_ends_where_it_said(self):
        rows = ["Is kranti ke {} kaaran the.", "Pehla kaaran tha mehenga anaaj.", "Doosra kaaran tha zyada lagaan.", "Teesra, raja ka apna kharcha."]
        for n, bad in (("teen", False), ("chaar", True), ("do", True)):
            self.assertEqual(bool(kitne.lines([rows[0].format(n), *rows[1:]])), bad, n)
        self.assertEqual(kitne.lines(["Baaki do kaaran baad mein.", *rows[1:]]), [])           # "the other two" counts something else
        self.assertEqual(kitne.lines([rows[0].format("chaar"), "Unhe hum agle hisse mein padhenge."]), [])       # not counted here: nothing to say

    def test_a_difference_is_the_difference(self):
        for n, bad in (("teen", False), ("chaar", True)):
            self.assertEqual(bool(kitne.lines(["Neembu ka pH lagbhag 2 hai, aur doodh ka pH lagbhag 5.", f"Toh {n} number ka fark hai."])), bad, n)


class SaidAndShown(unittest.TestCase):
    def test_the_picture_says_the_number_the_voice_says(self):
        def film(shown, said="Neembu ka pH lagbhag 2 hota hai."):
            return {"shots": [{"id": "S1", "sentences": [{"roman": said, "pins": [{"label": shown}]}]}]}
        self.assertEqual(kitne.film(film("pH 2")), [])
        self.assertIn("S1 sentence 1", kitne.film(film("pH 3"))[0])
        self.assertEqual(kitne.film(film("pH 3", "Ab doosra ghol dekho.")), [])                # the voice says no number: nothing to compare
        self.assertEqual(kitne.film(film("Class 10", "Class mein do bachche hain.")), [])


class WhatNavinPassed(unittest.TestCase):
    def test_no_passed_script_or_film_is_flagged(self):
        folder, seen = ROOT / "tests" / "fixtures" / "passed_outputs", 0
        for path in sorted(folder.rglob("*.json.gz")):
            with gzip.open(path, "rt", encoding="utf-8") as f:
                kept = json.load(f)
            if isinstance(kept, dict) and isinstance(kept.get("film"), dict):
                self.assertEqual(kitne.film(kept["film"]), [], path.name)
                seen += 1
            for part in (kept.get("parts") or [] if isinstance(kept, dict) else []):
                self.assertEqual(kitne.lines([x for p in part.get("points") or [] for x in p.get("says") or []]), [], path.name)
                seen += 1
        gold = json.loads((ROOT / "bie/brain/namuna/script_11.6.3.json").read_text(encoding="utf-8"))
        parts = gold.get("parts") or [gold]
        for part in parts:
            rows = [x for p in part.get("points") or [] for x in p.get("says") or []]
            self.assertEqual(kitne.lines(rows), [])
            seen += bool(rows)
        self.assertGreater(seen, 3)


if __name__ == "__main__":
    unittest.main()
