"""The film form written by code from a chhaya (padav 4, 7 December 2026; ``bie/brain/chhaya_film.py``).

Job cf4 showed that an AI maker given the chhaya still spends 28.7 minutes and 180 k output tokens writing the film form.
Here code writes it: the golden chhaya of 11.6.3a on maps read off the golden film's own pictures gives a form that BIE's
checks pass under the golden's rules, that reads back into the golden chhaya on all 48 lines, with the golden's 9 cards,
in well under a second."""
import json
import sys
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import chhaya_film, sawaal, studio_film  # noqa: E402

GOLD = ROOT / "bie" / "brain" / "namuna_film" / "11.6.3a"


def golden():
    film = json.loads((GOLD / "film.json").read_text(encoding="utf-8"))
    chhaya = json.loads((ROOT / "bie" / "brain" / "namuna_tags" / "11.6.3a.json").read_text(encoding="utf-8"))
    maps = json.loads((GOLD / "maps.json").read_text(encoding="utf-8"))
    lines = [{"roman": s["roman"], "voice": s.get("voice", "")} for sh in film["shots"] for s in sh["sentences"]]
    return film, chhaya, maps, lines


class TheGoldenTest(unittest.TestCase):
    """The golden chhaya and its maps: the form code writes, measured the way the golden film is measured."""

    @classmethod
    def setUpClass(cls):
        cls.gold, cls.chhaya, cls.maps, cls.lines = golden()
        t0 = time.time()
        cls.film, cls.report = chhaya_film.write(cls.chhaya, cls.maps, cls.lines, title="11.6.3a",
                                                 look=cls.gold["look"])
        cls.seconds = time.time() - t0
        cls.question = {"teacher_lines": [{"roman": l["roman"]} for l in cls.lines], "script_lines": True,
                        "film": {"length": "long"}, "points": [], "chapter_terms": frozenset()}

    def test_every_line_in_order_and_one_shot_per_run_of_a_world(self):
        said = [s["roman"] for sh in self.film["shots"] for s in sh["sentences"]]
        self.assertEqual(said, [l["roman"] for l in self.lines])
        self.assertEqual(len(self.film["shots"]), 17)                 # the golden film's 17 shots
        self.assertEqual(self.report["gaps"], [])
        self.assertLess(self.seconds, 2.0)                            # the AI maker's plan step: 28.7 minutes (cf4)

    def test_bie_passes_it_under_the_rules_the_golden_passes(self):
        planned = dict(self.question, golden={"brief": "chhaya"})
        self.assertEqual(studio_film.problems(self.film, planned), [])
        self.assertEqual(studio_film.problems(self.gold, planned), [])
        # under the stricter rules both break only the rules Navin's golden film was let off (cuts, E8's background
        # flows, naming every molecule, the analogy pin): the code's form breaks fewer of them than the golden
        strict = studio_film.problems(self.film, self.question)
        self.assertLessEqual(len(strict), len(studio_film.problems(self.gold, self.question)))

    def test_it_reads_back_into_the_golden_chhaya_with_the_golden_cards(self):
        compared = sawaal.compare(self.chhaya, self.film)
        self.assertEqual(compared["score"]["line"]["agree"], 48)
        self.assertEqual(sum(1 for r in compared["lines"] if r["film"]["card"]), 9)

    def test_the_showing_follows_the_chhaya(self):
        lines = [s for sh in self.film["shots"] for s in sh["sentences"]]
        two = lines[1]                                                # paani → PS II → kadi → PS I → NADP⁺
        trip = [m for m in two["moves"] if m["what"] == "e-"][0]
        self.assertEqual(trip["points"][0], [22.0, 80.0])            # the water by PS II on the membrane picture
        self.assertEqual(trip["points"][-1], [72.0, 40.0])           # NADP⁺
        self.assertLessEqual(len(trip["points"]), 6)
        self.assertEqual(two["reacts"][0]["outputs"][0]["what"], "e-")   # "paani toota, electron nikla"
        nine, ten = lines[8], lines[9]                                # the wrong idea, drawn faint and broken on "nahi"
        drawn = [x["id"] for x in nine["sketch"] if x["style"] == "thought"]
        self.assertTrue(drawn)
        self.assertEqual(ten["unsketch"], [{"id": drawn[0], "how": "shatter", "on": "nahi"}])
        fifteen = lines[14]                                           # "Unhone kaha ki ... koi molecule hai hi nahi"
        self.assertIn("Koi molecule hai hi nahi!", [x["text"] for x in fifteen["sketch"] if x["kind"] == "bubble"])
        nineteen = lines[18]
        self.assertIn("applause", [x["kind"] for x in nineteen["sounds"]])
        twenty = lines[19]
        self.assertEqual([w["text"] for w in twenty["words"]], ["CHEMIOSMOTIC HYPOTHESIS"])
        thirty_seven = lines[36]                                      # the hands push the ball up: the next state
        self.assertEqual(thirty_seven["to_step"], 1)
        self.assertEqual(thirty_seven["acts"][0]["do"], "push")
        last = self.film["shots"][-1]
        self.assertEqual(last["enter"], "zoom_out")

    def test_the_camera_never_holds_still_from_line_to_line(self):
        zooms = [s["zoom"] for sh in self.film["shots"] for s in sh["sentences"]]
        self.assertTrue(all(a != b for a, b in zip(zooms, zooms[1:])))


class TheNeeds(unittest.TestCase):
    """What each picture must hold before code can write the form, recorded by writing it once with no maps."""

    def test_the_golden_chhaya_asks_its_maps_for_what_its_form_uses(self):
        _, chhaya, _, lines = golden()
        needs = chhaya_film.needs(chhaya, lines)
        self.assertEqual(len(needs["shots"]), 17)
        self.assertEqual(needs["shots"][0]["lines"], list(range(1, 11)))
        worlds = needs["worlds"]
        for name in ("PS II", "NADP⁺", "kadi ki seedhi", "stroma (upar)"):
            self.assertIn(name, worlds["Thylakoid membrane"]["names"])
        self.assertTrue(worlds["Prayogshala"]["people"])
        self.assertFalse(worlds["Thylakoid membrane"]["people"])
        self.assertTrue(worlds["Baandh"]["levels"])
        self.assertEqual(sorted(worlds["Baandh"]["parts"]), ["Pump", "Turbine"])
        self.assertTrue(worlds["Agarbatti wala kamra"]["air"])
        self.assertEqual(sorted(worlds["Dhalaan"]["parts"]), ["Gend", "Haath"])          # the slope itself is no part
        self.assertEqual(worlds["Prayogshala ka model"]["dive_from"], "Prayogshala")
        self.assertEqual(worlds["Mitchell ka model"]["dive_from"], "Peter Mitchell ka kamra")
        self.assertEqual(worlds["ATP synthase paas se"]["dive_from"], "")                # after the story: a cut
        self.assertEqual(worlds["Thylakoid membrane"]["turn_after"], "Baandh")
        self.assertIn("lines 20-22", worlds["ATP synthase paas se"]["flow"])


class TheParts(unittest.TestCase):
    WORLD = {"at": {"PS II": [15, 60], "electron kadi": [[28, 59], [36, 60]], "PS I (P 700)": [57, 58], "NADP⁺": [72, 40]}}

    def test_names_are_found_as_the_chhaya_writes_them(self):
        self.assertEqual(chhaya_film.find(self.WORLD, "PS II"), [[15.0, 60.0]])
        self.assertEqual(chhaya_film.find(self.WORLD, "PS I"), [[57.0, 58.0]])             # without the bracket
        self.assertEqual(chhaya_film.find(self.WORLD, "kadi"), [[28.0, 59.0], [36.0, 60.0]])   # inside a longer name
        self.assertEqual(chhaya_film.find(self.WORLD, "NADP+"), [[72.0, 40.0]])           # ⁺ written plain
        self.assertEqual(chhaya_film.find(self.WORLD, "ATP synthase"), [])                 # never guessed

    def test_a_raasta_is_one_path_a_stretch_and_wapas_goes_back(self):
        out = chhaya_film.route(self.WORLD, "PS II → kadi → PS I; PS I → wapas PS II")
        self.assertEqual(out[0]["points"], [[15.0, 60.0], [28.0, 59.0], [36.0, 60.0], [57.0, 58.0]])
        self.assertTrue(out[1]["back"])
        missing = chhaya_film.route(self.WORLD, "PS II → lumen")
        self.assertEqual(missing[0]["missing"], ["lumen"])

    def test_screen_words_say_what_they_are(self):
        got = chhaya_film.quoted('card "Do raaste"; bade shabd "ENERGY"; label "Baandh"; bubble \'Nahi!\'')
        self.assertEqual([(q["text"], q["kind"]) for q in got],
                         [("Do raaste", "card"), ("ENERGY", "bade shabd"), ("Baandh", "label"), ("Nahi!", "bubble")])

    def test_a_badlaav_names_what_is_made_and_from_what(self):
        w = chhaya_film.Writer({"lines": []}, {"worlds": {}}, [])
        self.assertEqual(w.recipe({"badlaav": "ADP aur Pᵢ judkar ATP"}), ("ATP", ["ADP", "Pᵢ"]))
        self.assertEqual(w.recipe({"badlaav": "NADP⁺ se NADPH bana"}), ("NADPH", ["NADP⁺"]))

    def test_a_path_keeps_its_ends_and_corners_within_six_points(self):
        pts = [[i, i] for i in range(9)]
        thin = chhaya_film.thin(pts)
        self.assertEqual(len(thin), 6)
        self.assertEqual((thin[0], thin[-1]), ([0, 0], [8, 8]))
        pipe = [[80, 84], [80, 74], [79, 40], [78, 14], [55, 13], [33, 13], [32, 22]]   # up the pipe, over, down
        self.assertIn([78, 14], chhaya_film.thin(pipe))

    def test_a_world_without_a_map_is_reported_not_guessed(self):
        chhaya = {"duniya": [{"naam": "Nayi duniya", "scale": "anu"}], "vastu_kosh": [],
                  "lines": [{"n": 1, "kaam": ["samjhaana"], "shape": "kram", "duniya": "Nayi duniya", "cheezein": ["Electron"],
                             "kriya": "aana-jaana", "shabd": "chalta", "raasta": "A → B", "badlaav": "", "dekhna": ""}]}
        film, report = chhaya_film.write(chhaya, {"worlds": {}}, [{"roman": "Electron A se B tak chalta hai."}])
        self.assertIn("world 'Nayi duniya': no map", report["gaps"])
        self.assertTrue(any("no place 'A'" in g for g in report["gaps"]))
        self.assertEqual(film["shots"][0]["sentences"][0]["moves"], [])


if __name__ == "__main__":
    unittest.main()
