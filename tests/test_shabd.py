"""Hinglish in the words a student knows (NIYAM S-21, Navin, 27 December 2026)."""
import copy
import json
import unittest
from pathlib import Path

from bie.brain import shabd, studio_script
from tests.test_studio_naksha import chapter
from tests.test_studio_script import parts

GOLD = Path(__file__).resolve().parents[1] / "bie" / "brain" / "namuna" / "script_11.6.3.json"


class Words(unittest.TestCase):
    def test_navins_own_sample_passes_whole(self):
        s = shabd.bank()["namuna"]
        self.assertEqual(shabd.words(s["hinglish"]), [])
        self.assertEqual(shabd.missing(s["english"], s["hinglish"]), [])

    def test_what_he_read_wrong_is_named(self):
        said = [w["say"] for w in shabd.words("Aur jis pal cheez mudti hai, us pal speed aur velocity dono zero hoti hain.")]
        self.assertEqual(said, ["direction reverse karna, or wapas aana"])
        self.assertEqual([(w["say"], w["kind"]) for w in shabd.words("Phir ratio jis maan par tikta hai, wahi velocity hai.")],
                         [("value", "number")])
        self.assertTrue(shabd.words("Khadi axis x(m) hai."))
        self.assertTrue(shabd.words("Position ke badalne ki dar."))

    def test_the_same_letters_in_another_meaning_are_left_alone(self):
        for line in ("Maan lo ek gaadi seedhi sadak par hai.", "Ek point maan sakte hain.", "Ise 5 m maan kar chalo.",
                     "Chalo, table ko column-dar-column bharte hain.", "Yahi ek baat ek badi paheli khadi kar deti hai.",
                     "Hum yeh maante hain.", "Kaamdaar log model banate hain."):
            self.assertEqual(shabd.words(line), [], line)

    def test_the_english_names_the_science_word_the_hinglish_lost(self):
        self.assertEqual(shabd.missing("When the ball reverses direction, its velocity is zero.",
                                       "Jab ball mudti hai, uski velocity zero hoti hai."), ["reverse", "direction"])
        self.assertEqual(shabd.missing("Each time we take a smaller gap.", "Har baar hum chhota gap lete hain."), [])
        self.assertEqual(shabd.missing("Its acceleration is constant.", "Iska tvaran sthir hai."), ["acceleration", "constant"])
        self.assertEqual(shabd.missing("The membrane is thick.", "Jhilli moti hai.", ["Membrane"]), ["Membrane"])

    def test_the_gold_standard_is_never_sent_back(self):
        gold = json.loads(GOLD.read_text(encoding="utf-8"))
        lines = [line["says"] for p in gold["points"] for line in p["lines"]]
        self.assertGreater(len(lines), 30)
        self.assertEqual([w for line in lines for w in shabd.words(line)], [])


class EnglishFirst(unittest.TestCase):
    def test_one_english_line_for_each_line_with_the_same_sentences(self):
        p = {"id": "k1", "says": ["Ball upar jaati hai. Phir wapas aati hai.", "Uski velocity zero hai."],
             "english": ["The ball goes up. Then it comes back.", "Its velocity is zero."]}
        self.assertEqual(shabd.form([p]), [])
        self.assertEqual(shabd.pairs(p)[1], ("Phir wapas aati hai.", "Then it comes back."))
        self.assertIn("1 English lines for 2 lines", shabd.form([dict(p, english=p["english"][:1])])[0])
        self.assertIn("2 sentences in Hinglish, 1 in its English",
                      shabd.form([dict(p, english=["The ball goes up.", "Its velocity is zero."])])[0])
        self.assertEqual(shabd.form([{"id": "k1", "says": ["Ek line."]}]), [])     # a script from before the rule

    def test_the_writer_is_asked_for_the_english_first(self):
        rules = studio_script.messages(chapter(), studio_script.headings(chapter())[1], [], course=chapter()["course"])[0]["content"]
        self.assertIn("THE LINE IN PLAIN ENGLISH FIRST", rules)
        self.assertIn(shabd.bank()["namuna"]["hinglish"], " ".join(rules.split()))
        self.assertIn("english", studio_script.SCHEMA["properties"]["points"]["items"]["properties"])

    def test_the_film_gets_the_english_of_each_line(self):
        script = {"chapter_title": "T", "parts": copy.deepcopy(parts())}
        plain = studio_script.film_questions(script, chapter(), None, wanted=["h11-6"])["questions"][0]["teacher_lines"]
        self.assertFalse([x for x in plain if "english" in x])
        for part in script["parts"]:
            for p in part.get("points") or []:
                p["english"] = ["EN " + x for x in p.get("says") or []]
        lines = studio_script.film_questions(script, chapter(), None, wanted=["h11-6"])["questions"][0]["teacher_lines"]
        self.assertEqual(lines[0]["english"], "EN " + lines[0]["roman"])

    def test_a_number_has_a_value(self):
        part = copy.deepcopy(parts()[2])
        ch = chapter()
        heading = next(h for h in studio_script.headings(ch) if h["number"] == part["section"])
        part["points"][0]["says"][0] += " Is maan ko yaad rakho."
        found = studio_script.problems(part, heading, ch, [], [])
        self.assertTrue([x for x in found if "'maan' for a number: say value (S-21" in x], found)


if __name__ == "__main__":
    unittest.main()
