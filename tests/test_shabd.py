"""Hinglish in the words a student knows (NIYAM S-21, Navin, 27 December 2026)."""
import copy
import json
import unittest
from pathlib import Path

from bie.brain import naye_shabd, shabd, studio_script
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


class OneGender(unittest.TestCase):
    """2.1 said "chala hua distance" and 2.4 "giri hui distance", rate and slope both ways (27 December 2026)."""

    def test_a_word_keeps_one_gender_in_every_heading(self):
        self.assertEqual([g["say"] for g in shabd.genders("Pehle tukde mein jitni distance, phir gaadi ki distance.")],
                         ["jitna distance", "ka distance"])
        self.assertEqual([g["say"] for g in shabd.genders("Seedhi line ka motion hai.")], ["ki motion"])
        for line in ("Is line ka slope velocity hai.", "Position ke badalne ka rate.", "Us pal ki velocity.",
                     "Ab dekhte hain ki acceleration kaisa dikhta hai.", "Aksar hum sochte hain ki point object chhota hota hai.",
                     "Velocity ka change kitna hai.", "Us line ka slope ki tarah.", "Speed ka graph banao."):
            self.assertEqual(shabd.genders(line), [], line)
        ling = shabd.bank()["ling"]
        self.assertFalse(set(ling["m"]) & set(ling["f"]))

    def test_the_facts_and_the_screen_are_read_too(self):
        part = {"facts": [{"id": "f56", "fact": "Average acceleration usi maan ke barabar hai."}],
                "points": [{"id": "k1", "says": ["Ek line."], "screen": "x-t curve, ek bindu par tangent",
                            "terms": [{"term": "slope", "meaning": "rekha ki dhalaan"}]}]}
        self.assertEqual([w for w, _, _ in shabd.beside(part)], ["fact f56", "k1 screen", "k1 term slope"])

    def test_to_take_a_value_is_not_to_suppose(self):
        self.assertEqual([w["say"] for w in shabd.words("Exam mein g ka wahi maan lo jo sawaal de.")], ["value"])
        self.assertEqual(shabd.words("Maan lo g ka asar har jagah ek jaisa hai."), [])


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


class NewWords(unittest.TestCase):
    """A script reworded after its films were planned: 2.2's 266 sentences became 269 and four of its seven parts moved."""
    OLD = [["Ek ball upar phenko.", "Woh dheere hoti jaati hai.", "Phir woh mudti hai aur neeche aati hai."],
           ["Ab graph dekho.", "Leti axis par samay hai."]]
    NEW = [("k1", ["Ek ball upar phenko.", "Woh dheere hoti jaati hai."]),
           ("k2", ["Phir uski direction reverse hoti hai.", "Tab woh neeche aati hai."]),
           ("k3", ["Ab graph dekho.", "Horizontal axis par time hai."])]

    def test_each_new_line_finds_the_line_it_says_again(self):
        old = [x for film in self.OLD for x in film]
        self.assertEqual(naye_shabd.pair(old, [x for _, lines in self.NEW for x in lines]), [0, 1, 2, 2, 3, 4])
        self.assertEqual(naye_shabd.pair(old, old), [0, 1, 2, 3, 4])

    def test_the_films_stay_where_they_were_planned(self):
        self.assertEqual(naye_shabd.cuts(self.NEW, self.OLD), ["k1", "k3"])
        self.assertEqual(naye_shabd.cuts(self.NEW, []), [])

    def test_a_split_line_keeps_its_world_and_moves_nothing_twice(self):
        rows = [{"n": n, "says": x, "duniya": "Maidan", "kriya": "girna", "raasta": "upar → neeche", "shabd": "mudti", "dekhna": "d"}
                for n, x in enumerate(self.OLD[0], 1)]
        new = [x for _, lines in self.NEW[:2] for x in lines]
        out, changed, number = naye_shabd.carry(rows, new)
        self.assertEqual([r["n"] for r in out], [1, 2, 3, 4])
        self.assertEqual([r["raasta"] for r in out], ["upar → neeche"] * 3 + [""])
        self.assertEqual({r["duniya"] for r in out}, {"Maidan"})
        self.assertEqual((changed, number), ([3, 4], {1: 1, 2: 2, 3: 3}))

    def test_a_models_line_numbers_still_hold(self):
        lines = [{"roman": x, "point": pid} for pid, said in (("k1", ["Ek ball upar phenko.", "Woh dheere hoti jaati hai. "]),
                                                              ("k2", ["Phir uski direction reverse hoti hai.", "Tab woh neeche aati hai."]))
                 for x in said]
        rows = [{"says": x} for x in self.OLD[0]]
        self.assertEqual(naye_shabd.was(lines, rows), [1, 2, 1, 1])

    def test_another_films_lines_are_not_these_reworded(self):
        self.assertGreater(naye_shabd.likeness(self.OLD[1], self.NEW[2][1]), 0.6)
        self.assertLess(naye_shabd.likeness(self.OLD[0], ["Chlorophyll hara hota hai.", "Patti mein paani hai."]), 0.4)

    def test_a_heading_is_cut_where_its_films_were(self):
        script = {"chapter_title": "T", "parts": copy.deepcopy(parts())}
        part = next(p for p in script["parts"] if p.get("section") == "11.6")
        told = [p["id"] for p in part["points"] if studio_script.sentences(p)]
        self.assertGreater(len(told), 1)
        films = lambda cuts: [q["teacher_lines"][0]["point"] for q in
                              studio_script.film_questions(script, chapter(), None, wanted=["11.6"], cuts=cuts)["questions"]]
        self.assertEqual(films({"11.6": [told[0], told[1]]}), [told[0], told[1]])
        self.assertEqual(films({"11.6": [told[1]]}), films(None))          # cuts that do not open the heading are not its own


if __name__ == "__main__":
    unittest.main()
