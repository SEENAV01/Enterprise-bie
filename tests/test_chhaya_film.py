"""The film form written by code from a chhaya (padav 4, 7 December 2026; ``bie/brain/chhaya_film.py``).

Job cf4 showed that an AI maker given the chhaya still spends 28.7 minutes and 180 k output tokens writing the film form.
Here code writes it: the golden chhaya of 11.6.3a on maps read off the golden film's own pictures gives a form that BIE's
checks pass under the golden's rules, that reads back into the golden chhaya on all 48 lines, with the golden's 9 cards,
in well under a second."""
import json
import math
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


def written(rows, worlds, vastu=(), texts=None, duniya=None, flips=None):
    """A small chhaya through ``write``: its rows (n, duniya, kaam, kriya, cheezein, raasta, badlaav, dekhna), the maps of
    its worlds and its vastu-kosh; returns the sentences in order and the report."""
    names = []
    for r in rows:
        if r["duniya"] not in names:
            names.append(r["duniya"])
    full = [dict({"kaam": ["samjhaana"], "shape": "kram", "kriya": "dikhna", "shabd": "", "raasta": "", "badlaav": "",
                  "dekhna": "", "cheezein": []}, **r) for r in rows]
    chhaya = {"duniya": [dict({"naam": d, "scale": "anu"}, **(duniya or {}).get(d, {})) for d in names],
              "vastu_kosh": list(vastu), "lines": full}
    lines = [{"roman": (texts or {}).get(r["n"], r.get("says", "Dekho yeh hota hai."))} for r in full]
    film, report = chhaya_film.write(chhaya, {"worlds": worlds}, lines, flips=flips)
    return [s for sh in film["shots"] for s in sh["sentences"]], report


class TheKSevenWords(unittest.TestCase):
    """Kadam 9 (the rest of Claude's line-by-line review of job k7, 9 December 2026): what the dekhna asks of its big
    words, names, exam lines, tables and questions, now a rule of code for every heading."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k7.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        cls.film, _ = chhaya_film.write(cls.d["chhaya"], cls.d["maps"], cls.d["lines"], flips=cls.d["flips"],
                                        states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]

    def line(self, n):
        return self.lines[n - 1]

    def area(self, world, name):
        return chhaya_film.area_of(self.d["maps"]["worlds"][world], name)

    def texts(self, n):
        return {x["text"]: x["points"][0] for x in self.line(n)["sketch"] if x["kind"] == "text"}

    def test_both_sides_of_a_comparison_hold_their_crowd(self):
        # L1 "dono mein membrane ke ek taraf H⁺ ki bheed": the lumen and the intermembrane space, each its own crowd
        world = "Thylakoid aur mitochondria, saath-saath"
        crowds = [m["points"][-1] for m in self.line(1)["moves"] if m.get("crowd")]
        self.assertEqual(len(crowds), 2)
        self.assertTrue(any(chhaya_film.in_poly(self.area(world, "lumen"), p) for p in crowds), crowds)
        self.assertTrue(any(chhaya_film.in_poly(self.area(world, "Intermembrane space"), p) for p in crowds), crowds)

    def test_words_set_in_a_space_sit_in_it_and_apart(self):
        band = self.area("Mitochondria (cutaway)", "Intermembrane space")
        got = self.texts(11)
        self.assertTrue(chhaya_film.in_poly(band, got["INTER"]) and chhaya_film.in_poly(band, got["SPACE"]), got)
        self.assertGreater(math.dist(got["INTER"], got["SPACE"]), 10)
        self.assertLess(got["INTER"][0], got["SPACE"][0])               # read in turn: INTER, then SPACE

    def test_a_big_word_sits_on_the_electron_and_another_rides_with_it(self):
        e = [m["points"][-1] for m in self.line(19)["moves"] if m["what"] == "e-"][0]
        self.assertLessEqual(math.dist(self.texts(19)["ACTIVATION OF ELECTRONS"], e), 16)
        self.assertEqual([m.get("label") for m in self.line(21)["moves"] if m["what"] == "e-"], ["TRANSPORT"])
        self.assertNotIn("TRANSPORT", {w["text"] for w in self.line(21)["words"] if w["do"] in ("show", "join")})

    def test_an_exam_line_gets_the_star(self):
        for n in (8, 39):
            self.assertIn(("icon", "star"), {(x["kind"], x.get("icon")) for x in self.line(n)["sketch"]}, n)
        self.assertNotIn("star", {x.get("icon") for x in self.line(9)["sketch"]})

    def test_names_stack_by_the_thing_and_an_equals_is_written_between_two_words(self):
        self.assertEqual(list(self.texts(32)), ["H⁺", "proton", "hydrogen ion"])
        ys = [p[1] for p in self.texts(32).values()]
        self.assertEqual(ys, sorted(ys))
        self.assertEqual(list(self.texts(33)), ["PROTONS", "=", "HYDROGEN IONS"])
        self.assertEqual(self.line(33)["pins"], [])

    def test_a_comparison_ends_on_its_table(self):
        shot = next(sh for sh in self.film["shots"] if sh.get("table"))
        self.assertEqual(shot["split"], {"left": "Chloroplast", "right": "Mitochondria"})
        self.assertEqual(shot["table"], [{"left": "lumen", "right": "intermembrane space"}])

    def test_a_question_shows_its_empty_road_into_the_space(self):
        lumen = self.area("Thylakoid (Figure 11.7)", "Lumen")
        road = [x for x in self.line(16)["sketch"] if x["kind"] == "arrow"]
        self.assertEqual([x["style"] for x in road], ["thought"])
        self.assertTrue(chhaya_film.in_poly(lumen, road[0]["points"][-1]))
        self.assertIn("?", self.texts(16))

    def test_a_count_runs_on_a_big_counter_above_its_beads(self):
        for n, parts in ((31, ["0", "4"]), (37, ["4", "12"])):
            got = [w for w in self.line(n)["words"] if w["do"] == "count"]
            self.assertEqual([(w["text"], w["parts"]) for w in got], [("H⁺", parts)], n)
            self.assertLess(got[0]["y"], self.line(n)["count"]["y"])

    def test_a_picture_sent_away_shrinks_to_its_corner_and_points_on(self):
        s = self.line(15)
        self.assertLess(s["shrink"]["scale"], 1)
        self.assertGreater(s["shrink"]["x"], 50)                       # no side named: the right corner
        self.assertIn(("Chapter 12", "show"), {(w["text"], w["do"]) for w in s["words"]})
        o, k = [s["shrink"]["x"], s["shrink"]["y"]], s["shrink"]["scale"]
        arrow = [x for x in s["sketch"] if x["id"] == "teer15"][0]
        self.assertTrue(arrow["screen"])                                 # drawn on the screen: its own size
        word = [w for w in s["words"] if w["text"] == "Chapter 12"][0]
        self.assertLess(math.dist(arrow["points"][-1], [word["x"], word["y"]]), 10)
        first = arrow["points"][0]                                       # it starts on the shrunk picture
        self.assertTrue(o[0] - o[0] * k <= first[0] <= o[0] + (100 - o[0]) * k and o[1] - o[1] * k <= first[1])
        self.assertNotIn("shrink", self.line(16))

    def test_a_counter_goes_when_its_line_is_done(self):
        # the rehearsal of kadam 9: L31's counter stood on through L32 and L33 (a teer stays on its picture, as job
        # cf5t's review asked: L33 used L30's arrow)
        self.assertIn(("H⁺", "gone"), {(w["text"], w["do"]) for w in self.line(32)["words"]})

    def test_the_verbs_work_on_any_chhaya(self):
        z = {"Z": {"at": {"H⁺": [40, 50], "Lumen": [50, 60], "Stroma": [50, 20]}}}
        s, _ = written([{"n": 1, "duniya": "Z", "kaam": ["naya shabd"], "cheezein": ["H⁺"],
                         "dekhna": "H⁺ chamke, uske paas teen naam: 'H⁺', 'proton', 'hydrogen ion'"},
                        {"n": 2, "duniya": "Z", "kaam": ["naya shabd"], "cheezein": ["H⁺"],
                         "dekhna": "bade shabd 'PROTONS' aur 'HYDROGEN IONS', beech mein '='"},
                        {"n": 3, "duniya": "Z", "kaam": ["exam"], "cheezein": ["H⁺"], "dekhna": "H⁺ chamke"}], z,
                       texts={1: "Iske teen naam hain: H⁺, proton, hydrogen ion.", 2: "PROTONS aur HYDROGEN IONS ek hi hain.",
                              3: "Exam mein yeh poochha jaata hai."})
        self.assertEqual([x["text"] for x in s[0]["sketch"] if x["kind"] == "text"], ["H⁺", "proton", "hydrogen ion"])
        self.assertEqual([x["text"] for x in s[1]["sketch"] if x["kind"] == "text"], ["PROTONS", "=", "HYDROGEN IONS"])
        self.assertIn("star", {x.get("icon") for x in s[2]["sketch"]})
        rows = [dict({"kaam": ["samjhaana"], "kriya": "dikhna", "shabd": "", "raasta": "", "badlaav": ""}, **r) for r in (
            {"n": 1, "duniya": "Z", "shape": "tulna", "cheezein": ["Lumen"],
             "dekhna": "lumen chamke; aakhir mein table: chloroplast = lumen, mitochondria = intermembrane space"},)]
        film, _ = chhaya_film.write({"duniya": [{"naam": "Z", "scale": "anu"}], "vastu_kosh": [], "lines": rows},
                                    {"worlds": z}, [{"roman": "Chloroplast mein lumen, mitochondria mein intermembrane space."}])
        self.assertEqual(film["shots"][0]["table"], [{"left": "lumen", "right": "intermembrane space"}])


class ANamedThingIsBorn(unittest.TestCase):
    """Navin, 9 December 2026, on Claude's demo v2 of 11.6.3b, L32: "jab proton aur h plus same hai btana tha to hydrogen
    ka molecule electron ko chhodke h plus bante bhi to dikhana tha"."""

    def test_the_thing_given_its_names_is_born_first_where_the_kit_knows_how(self):
        z = {"Z": {"at": {"H⁺": [40, 50], "Lumen": [50, 60]}}}
        s, _ = written([{"n": 1, "duniya": "Z", "kaam": ["naya shabd"], "cheezein": ["H⁺"],
                         "dekhna": "ek H⁺ paas se; uske paas teen naam: 'H⁺', 'proton', 'hydrogen ion'"}], z,
                       texts={1: "H⁺ asal mein ek proton hi hai, isliye use kabhi proton kehte hain, kabhi hydrogen ion."})
        (r,) = s[0]["reacts"]
        self.assertEqual([i["what"] for i in r["inputs"]], ["H"])
        self.assertEqual([o["what"] for o in r["outputs"]], ["H+", "e-"])
        self.assertEqual(r["outputs"][0]["to"], [40.0, 50.0])                # the H⁺ is born where the line's H⁺ is
        names = {x["text"]: x["points"][0] for x in s[0]["sketch"] if x["kind"] == "text"}
        self.assertEqual(list(names), ["H⁺", "proton", "hydrogen ion"])
        for q in [r["at"]] + [o["to"] for o in r["outputs"]]:                 # the names keep off the birth
            self.assertFalse(any(abs(q[0] - p[0]) < 3 and abs(q[1] - p[1]) < 3 for p in names.values()), q)

    def test_a_thing_the_kit_does_not_know_the_birth_of_only_gets_its_names(self):
        z = {"Z": {"at": {"ATP": [40, 50]}}}
        s, _ = written([{"n": 1, "duniya": "Z", "kaam": ["naya shabd"], "cheezein": ["ATP"],
                         "dekhna": "ATP chamke, uske paas do naam: 'ATP', 'energy currency'"}], z,
                       texts={1: "ATP ko energy currency bhi kehte hain."})
        self.assertEqual(s[0]["reacts"], [])

    def test_11_6_3b_line_32_shows_the_hydrogen_atom_giving_up_its_electron(self):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k7.json.gz", "rt", encoding="utf-8") as f:
            d = json.load(f)
        film, _ = chhaya_film.write(d["chhaya"], d["maps"], d["lines"], flips=d["flips"], states=d["states"])
        line = [s for sh in film["shots"] for s in sh["sentences"]][31]
        self.assertEqual([(r["inputs"][0]["what"], [o["what"] for o in r["outputs"]]) for r in line["reacts"]],
                         [("H", ["H+", "e-"])])


class ACutPartOnAnArrowLine(unittest.TestCase):
    """Job ph13d (2.1d, 26 December 2026), lines 20-21: a teer-bal line that rolls a ball drew two gold arrows and the
    ball, a cut part of the picture, never moved."""

    def test_the_ball_the_line_names_goes_its_road(self):
        z = {"Train ke andar": {"at": {"bacche ki seat": [30, 70], "dibbe ka aagla sira": [80, 70]},
                                "parts": [{"id": "gend", "name": "Gend", "box": [28, 66, 33, 72]}]}}
        s, _ = written([{"n": 1, "duniya": "Train ke andar", "shape": "teer-bal", "kriya": "aana-jaana",
                         "cheezein": ["Gend", "Baccha (aap)"], "raasta": "bacche ki seat → dibbe ka aagla sira",
                         "dekhna": "baccha gend aage ludhkaye; gend par chhota hara teer"}], z,
                       texts={1: "Chalti train mein aap ek gend aage ki taraf 10 km per ghanta se ludhkaate hain."})
        self.assertIn("gend", [a.get("part") for a in s[0]["acts"]])           # the ball goes, not only an arrow

    def test_a_train_that_carries_the_ball_keeps_the_camera_whole(self):
        z = {"Kisaan ka khet": {"at": {"patri (baayein)": [20, 60], "patri (daayein)": [80, 60]},
                                "parts": [{"id": "gend", "name": "Gend", "box": [40, 55, 43, 58]},
                                          {"id": "train", "name": "Train", "box": [20, 40, 90, 70]}]}}
        s, _ = written([{"n": 1, "duniya": "Kisaan ka khet", "shape": "teer-bal", "kriya": "aana-jaana",
                         "cheezein": ["Gend", "Train", "Kisaan"], "raasta": "patri (baayein) → patri (daayein)",
                         "dekhna": "kisaan ki nazar se kate dibbe mein ludhakti gend; train ka teer"}], z,
                       texts={1: "Kisaan ke hisaab se woh gend 110 km per ghanta se chal rahi hai."})
        (act,) = [a for a in s[0]["acts"] if a.get("part") == "gend"]
        self.assertEqual((act["with_part"], act["follow"]), ("train", False))


    def test_a_train_going_to_a_stop_keeps_to_its_rails(self):
        # job ph18c's review: aimed at the stop's point, the train's middle went there and it rose off its rails
        z = {"Do station ke beech": {"at": {"pehla station": [15, 40], "agla station": [85, 40]},
                                     "parts": [{"id": "local", "name": "Local train", "box": [10, 52, 40, 70],
                                                "centre": [25, 62]}]}}
        s, _ = written([{"n": 1, "duniya": "Do station ke beech", "shape": "ek baat", "kriya": "aana-jaana",
                         "cheezein": ["Local train"], "raasta": "pehla station → agla station",
                         "dekhna": "local train agle station tak chale"}], z,
                       texts={1: "Local train agle station tak jaati hai."})
        (act,) = [a for a in s[0]["acts"] if a.get("part") == "local"]
        self.assertEqual(act["toward"], [85.0, 62.0])                            # along, at its own height

    def test_the_part_the_dekhna_sends_goes_and_the_road_s_centre_never_pushes(self):
        # job ph18f (2.1f): line 22 pushed the position box (first of cheezein) into the ring; line 36 pushed the Sun along
        z = {"Teen dabbe": {"at": {"ghere ke bahar": [20, 50], "kinematics ka ghera": [60, 50]},
                            "parts": [{"id": "pos", "name": "Position ka dabba", "box": [10, 20, 20, 30]},
                                      {"id": "vel", "name": "Velocity ka dabba", "box": [22, 20, 32, 30]},
                                      {"id": "acc", "name": "Acceleration ka dabba", "box": [34, 60, 44, 70]}]}}
        s, _ = written([{"n": 1, "duniya": "Teen dabbe", "shape": "varg", "kriya": "aana-jaana",
                         "cheezein": ["Position ka dabba", "Velocity ka dabba", "Acceleration ka dabba"],
                         "raasta": "ghere ke bahar → kinematics ka ghera",
                         "dekhna": "kinematics ka ghera bane; position aur velocity ke dabbe andar, narangi acceleration dabba bhi andar aa jaaye"}],
                       z, texts={1: "Dhyan do, acceleration bhi kinematics ka hissa hai."})
        self.assertEqual([a["part"] for a in s[0]["acts"] if a["do"] in ("go", "push")], ["acc"])
        z = {"Sun ke chaaron taraf": {"at": {"Earth": [70, 50], "Earth ka raasta par aage (Sun ke chaaron taraf)": [50, 20]},
                                      "parts": [{"id": "earth", "name": "Earth", "box": [66, 46, 74, 54]},
                                                {"id": "sun", "name": "Sun", "box": [40, 40, 60, 60]}]}}
        s, _ = written([{"n": 1, "duniya": "Sun ke chaaron taraf", "shape": "ek baat", "kriya": "le jaana",
                         "cheezein": ["Earth", "Sun"], "raasta": "Earth → Earth ka raasta par aage (Sun ke chaaron taraf)",
                         "dekhna": "Earth Sun ke chaaron taraf raaste par chale, kisaan ko saath le jaaye"}],
                       z, texts={1: "Earth kisaan ko bhi saath le ja rahi hai."})
        self.assertEqual([(a["part"], a["with_part"]) for a in s[0]["acts"] if a["do"] in ("go", "push")], [("earth", "")])

    def test_a_stopwatch_never_carries_the_car(self):
        # job ph19a (2.2a): the stopwatch flew across the sky with the car as its "pusher" and left a copy behind
        z = {"Sadak aur khamba": {"at": {"khamba": [20, 60], "50 m": [80, 60]},
                                  "parts": [{"id": "gaadi", "name": "Gaadi", "box": [15, 55, 25, 65]},
                                            {"id": "ghadi", "name": "Ghadi", "box": [70, 10, 80, 20]}]}}
        s, _ = written([{"n": 1, "duniya": "Sadak aur khamba", "shape": "ek baat", "kriya": "le jaana",
                         "cheezein": ["Gaadi", "Ghadi"], "raasta": "khamba → 50 m",
                         "dekhna": "gaadi khambe se 50 m tak chale, ghadi saath chale"}], z,
                       texts={1: "Gaadi khambe se 50 metre tak le jaati hai, ghadi saath chalti hai."})
        (act,) = [a for a in s[0]["acts"] if a.get("part") == "gaadi"]
        self.assertEqual((act["do"], act["with_part"]), ("go", ""))

class AQuotedQuestionWord(unittest.TestCase):
    """Job ph18f (2.1f): "kab", "kahan", "kyon?" quoted in lines that ask nothing stood on the board to the film's end."""

    def test_a_word_with_kab_in_it_is_no_board_question_unless_the_line_asks(self):
        z = {"Time table": {"at": {"samay ka khaana": [30, 50], "station ka khaana": [70, 50]}}}
        s, _ = written([{"n": 1, "duniya": "Time table", "shape": "varg", "kriya": "dikhna", "cheezein": ["Time table"],
                         "dekhna": '"kab" samay wale khaane par aur "kahan" station ke naamon wale khaane par'}], z,
                       texts={1: "Usme likha hota hai ki train kis station par kitne baje pahunchegi: yaani kab, aur kahan."})
        self.assertEqual(s[0]["board"]["add"], [])
        s, _ = written([{"n": 1, "duniya": "Time table", "shape": "ek baat", "kriya": "dikhna", "cheezein": ["Time table"],
                         "dekhna": 'gold teer aage; "kab?" aur "kahan?"'}], z,
                       texts={1: "To train kab aur kahan pahunchegi?"})
        self.assertTrue(s[0]["board"]["add"])

class TheBoardLetsGo(unittest.TestCase):
    """Job ph13d (2.1d): a question on the board leaves it when its answer comes a few lines later."""

    def test_an_answered_question_leaves_the_board_and_a_late_answer_keeps_it(self):
        z = {"Z": {"at": {"Train": [40, 50]}}}
        rows = [{"n": 1, "duniya": "Z", "kaam": ["sawaal"]}, {"n": 2, "duniya": "Z", "kaam": ["sawaal"]},
                {"n": 3, "duniya": "Z", "kaam": ["jawab"]}]
        texts = {1: "Ab wahi train ulti disha se aaye, toh kya hoga?", 2: "Pehle socho: uski velocity kitni hogi?",
                 3: "Aapke hisaab se uski velocity ab bhi usi niyam se niklegi."}
        s, _ = written(rows, z, texts=texts)
        asked = s[0]["board"]["add"]
        self.assertTrue(asked)
        self.assertEqual(s[2]["board"].get("drop"), asked)
        late = rows[:2] + [{"n": k, "duniya": "Z"} for k in range(3, 8)] + [{"n": 8, "duniya": "Z", "kaam": ["jawab"]}]
        s, _ = written(late, z, texts=texts)
        self.assertFalse(s[-1]["board"].get("drop"))


class AWrongIdeaInItsOwnWords(unittest.TestCase):
    """Job ph17 (2.1e, 26 December 2026), line 22: a broken thought drew the golden film's "e⁻ → ? → ADP" in Physics."""

    def test_the_thought_says_the_chhayas_own_words_or_only_a_question_mark(self):
        z = {"Z": {"at": {"Train": [40, 50]}, "people": [{"face": [30, 40]}]}}
        rows = [{"n": 1, "duniya": "Z", "kaam": ["galatfahmi"], "dekhna": "log sochte hain 'train bhi bindu'"},
                {"n": 2, "duniya": "Z", "kriya": "tootna", "kaam": ["galatfahmi"], "dekhna": "soch ka badal toot jaaye"}]
        s, _ = written(rows, z, texts={1: "Log sochte hain ki train bhi bindu hai.", 2: "Par yahan yeh galat hai."})
        thought = [x.get("text") for x in s[1]["sketch"] if x.get("kind") == "text" and x.get("style") == "thought"]
        self.assertNotIn("e⁻ → ? → ADP", thought)
        self.assertTrue(thought and thought[0] in ("train bhi bindu", "?"), thought)


class OneSpaceTwoNames(unittest.TestCase):
    """Job k12, L7 (Navin's blind A/B, 10 December 2026: "A mein placement of things ekdum perfect hai"): "Chloroplast mein
    H⁺ is gubbare ke andar, yaani lumen mein, jama hote hain" gathered twice, in the lumen and in the bucket's water by
    the balloon's knot, so three of eight H⁺ stood outside the balloon."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k12.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        film, _ = chhaya_film.write(cls.d["chhaya"], cls.d["maps"], cls.d["lines"], flips=cls.d["flips"],
                                    states=cls.d["states"])
        cls.lines = [s for sh in film["shots"] for s in sh["sentences"]]

    def test_the_balloons_inside_and_the_lumen_gather_once_all_inside(self):
        lumen = self.d["maps"]["worlds"]["Balti mein gubbara"]["areas"]["Lumen"]["poly"]
        ends = [m["points"][-1] for m in self.lines[6]["moves"] if m["what"] == "H+"]
        self.assertIn("gubbare ke andar, yaani lumen", self.lines[6]["roman"])
        self.assertEqual(len(ends), 6)                                  # one place: six, as a line with one place
        self.assertTrue(all(chhaya_film.in_poly(lumen, e) for e in ends), ends)

    def test_two_places_with_their_own_areas_both_gather(self):
        # L14: the chloroplast's lumen and the mitochondrion's intermembrane space, four in each
        self.assertIn("chloroplast mein H⁺ thaili ke bilkul andar", self.lines[13]["roman"])
        self.assertEqual(len([m for m in self.lines[13]["moves"] if m["what"] == "H+"]), 8)


class TheKTwelveAB(unittest.TestCase):
    """Navin's blind A/B of job k12 beside Claude's demo v2 (10 December 2026): "atp synthase ghumta hai" in the demo;
    the demo kept its open question on the board through the lines that answer it (L16-24)."""

    @classmethod
    def setUpClass(cls):
        import copy, gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k12.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        cls.copy = copy

    def write(self, maps=None):
        return chhaya_film.write(self.d["chhaya"], maps or self.d["maps"], self.d["lines"], flips=self.d["flips"],
                                 states=self.d["states"])[0]

    def test_with_no_part_to_turn_the_map_is_asked_for_atp_synthases_head(self):
        w = chhaya_film.Writer(self.d["chhaya"], self.d["maps"], self.d["lines"], self.d["flips"], self.d["states"])
        w.shots()
        want = w.wants["Thylakoid aur mitochondria, saath-saath"]
        self.assertIn("ATP synthase ka sir", want["parts"])            # L1: H⁺ across the membrane, ATP made
        self.assertIn("ATP synthase", want["names"])
        self.assertNotIn("ATP synthase ka sir", w.wants["Baandh"]["parts"])   # no ATP made there

    def test_atp_made_by_h_plus_crossing_turns_the_head_on_that_line(self):
        maps = self.copy.deepcopy(self.d["maps"])
        maps["worlds"]["Thylakoid aur mitochondria, saath-saath"]["parts"].append(
            {"id": "cf1", "name": "ATP synthase ka sir", "seen": "side", "looks": "", "box": [19.5, 19, 30.5, 35],
             "inside": [[25, 26]], "outside": [[15, 40]]})
        film = self.write(maps)
        spins = [(sh["id"], k) for sh in film["shots"] for k, t in enumerate(sh["sentences"])
                 if any(a["do"] == "spin" and a["part"] == "cf1" for a in t["acts"])]
        self.assertEqual(spins, [("S1", 0)])
        self.assertIn("cf1", [p["id"] for p in film["shots"][0]["visual"]["parts"]])

    def test_a_slowly_answered_question_goes_on_the_board_and_an_answered_one_does_not(self):
        lines = [s for sh in self.write()["shots"] for s in sh["sentences"]]
        self.assertEqual(lines[15]["board"]["add"], ["Chloroplast mein H⁺ lumen mein pahunchte kaise hain?"])
        self.assertEqual(lines[33]["board"]["add"], [])                # L34's question is answered on L35
        self.assertEqual(chhaya_film.short_question("Electron kahan jaata hai?"), "Electron kahan jaata hai?")
        self.assertEqual(chhaya_film.short_question("Yeh raasta lamba hai."), "")
        self.assertEqual(chhaya_film.short_question("Ab socho, kya yeh H⁺ lumen se nikal kar bahar stroma mein chale "
                                                    "jaate hain?"), "")       # too long for the corner

    def test_the_letter_of_a_quantity_stays_small_in_a_question(self):
        # 2.4 g line 14: "A minus kyon hai?" over a picture whose points are A, B, C asked of the point, not of the acceleration
        from bie.brain import studio_film
        self.assertEqual([studio_film.ask_card(x) for x in ("Ab sawaal yeh hai ki a minus kyon hai?", "v₀ kitni hai?", "ab kya hoga?", "Δt kitna chhota?")], ["a minus kyon hai?", "v₀ kitni hai?", "Ab kya hoga?", "Δt kitna chhota?"])
        self.assertEqual((studio_film.bada_akshar("aap kahan hain?"), studio_film.bada_akshar(""), chhaya_film.short_question("Socho, a minus kyon hai?")), ("Aap kahan hain?", "", "a minus kyon hai?"))

    def test_the_next_question_takes_the_one_before_it_off_the_board(self):
        # 2.4 g: "Ball kitni oonchi jaayegi?" stood in the corner to the film's end, through the whole second question
        w = chhaya_film.Writer.__new__(chhaya_film.Writer)
        w.open_qs, s = [("Ball kitni oonchi jaayegi", "Ball kitni oonchi jaayegi?")], {"board": {}}
        w.kaam = lambda row: []
        w.open_question(s, {"n": 9}, "Yeh oonchai yaad rakho.")
        self.assertEqual((s["board"], len(w.open_qs)), ({}, 1))
        w.open_question(s, {"n": 10}, "Doosra sawaal, yaani part (b): ball kitni der mein girti hai?")
        self.assertEqual((s["board"]["drop"], w.open_qs), (["Ball kitni oonchi jaayegi?"], []))
        self.assertEqual(chhaya_film.short_question("Doosra sawaal, yaani part (b): ball kitni der mein girti hai?"), "Ball kitni der mein girti hai?")

    def test_a_thin_space_gets_a_close_up_world_of_its_own(self):
        # demo v2 drew the mitochondrion's two membranes and the gap between them large (L10-11); k12 stayed on the cutaway
        near = "Mitochondria (cutaway) paas se"
        c = chhaya_film.close_ups(self.d["chhaya"])
        self.assertEqual([r["n"] for r in c["lines"] if r["duniya"] == near], [10, 11])   # L12 (ETS) goes back
        entry = next(d for d in c["duniya"] if d["naam"] == near)
        self.assertEqual(entry["jagahen"], ["Bahari membrane", "Intermembrane space", "Andar wali membrane"])
        self.assertEqual(entry["close_up_of"], "Mitochondria (cutaway)")
        self.assertIs(chhaya_film.close_ups(c), c)                           # once only
        out = chhaya_film.needs(self.d["chhaya"], self.d["lines"])
        shot = next(s for s in out["shots"] if s["world"] == near)
        self.assertEqual(shot["lines"], [10, 11])
        self.assertEqual(out["worlds"][near]["dive_from"], "Mitochondria (cutaway)")

    def test_maps_with_no_close_up_keep_the_lines_in_their_world(self):
        self.assertIs(chhaya_film.close_ups(self.d["chhaya"], self.d["maps"]), self.d["chhaya"])
        back = chhaya_film.close_ups(chhaya_film.close_ups(self.d["chhaya"]), self.d["maps"])
        self.assertEqual([r["duniya"] for r in back["lines"]], [r["duniya"] for r in self.d["chhaya"]["lines"]])
        self.assertEqual(len(back["duniya"]), len(self.d["chhaya"]["duniya"]))

    def test_maps_with_the_close_up_dive_into_it(self):
        maps = self.copy.deepcopy(self.d["maps"])
        cut = maps["worlds"]["Mitochondria (cutaway)"]
        maps["worlds"]["Mitochondria (cutaway) paas se"] = {
            "picture": "mito-paas", "type": "cutaway", "from": {"world": "Mitochondria (cutaway)", "at": [70, 80]},
            "at": {"Bahari membrane": [50, 20], "Intermembrane space": [50, 50], "Andar wali membrane": [50, 80]},
            "parts": [], "people": [], "painted": [], "clear": cut.get("clear") or []}
        film = self.write(maps)
        shot = next(sh for sh in film["shots"] if sh["place"] == "Mitochondria (cutaway) paas se")
        self.assertEqual([s["roman"][:20] for s in shot["sentences"]],
                         [self.d["lines"][9]["roman"][:20], self.d["lines"][10]["roman"][:20]])
        self.assertEqual(shot["dive"], {"x": 70.0, "y": 80.0})
        said = [s["roman"] for sh in film["shots"] for s in sh["sentences"]]
        self.assertEqual(said, [l["roman"] for l in self.d["lines"]])        # every line once, in order

    def test_a_skin_is_a_white_line(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        edge = page[page.index(".skarea.edge{"):]
        self.assertIn("stroke:#fffaf0", edge[:edge.index("}")])


class TheKThirteenCheck(unittest.TestCase):
    """Claude's line-by-line check of job k13 (11.6.3b planned afresh, 10 December 2026): the faults the new pictures and
    maps brought out, each fixed for every heading."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k13.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        cls.film, cls.report = chhaya_film.write(cls.d["chhaya"], cls.d["maps"], cls.d["lines"], flips=cls.d["flips"],
                                                 states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]

    def area(self, world, name):
        return self.d["maps"]["worlds"][world]["areas"][name]["poly"]

    def test_the_h_plus_that_shines_in_the_lumen_stands_in_the_lumen(self):
        # L16 "lumen mein H⁺ ki bheed": one H⁺ shone in the stroma above the sac and stayed 8 lines
        lumen = self.area("Thylakoid (Figure 11.7)", "Lumen")
        shone = [m["points"][-1] for m in self.lines[15]["moves"] if m["what"] == "H+" and not m.get("crowd")]
        self.assertTrue(shone)
        self.assertTrue(all(chhaya_film.in_poly(lumen, p) for p in shone), shone)

    def test_adp_and_pi_come_from_the_stroma(self):
        came = [i["came"] for r in self.lines[0]["reacts"] for i in r["inputs"] if i["what"] in ("ADP", "Pi")]
        self.assertEqual(came, ["stroma se", "stroma se"])           # was "lumen se"

    def test_the_outer_membranes_words_stand_on_its_outer_side(self):
        # L9 "chikni bahari membrane par label 'bahar wali'": the map's plain "membrane" stood in the matrix
        word = next(x for x in self.lines[8]["sketch"] if x["kind"] == "text" and x.get("text") == "bahar wali")
        outer = self.d["maps"]["worlds"]["Mitochondria (cutaway)"]["at"]["Bahari membrane"]
        # by the outer membrane, not in the matrix (job k14: just inside it, since outside is off the frame's top)
        self.assertLessEqual(math.hypot(word["points"][0][0] - outer[0], word["points"][0][1] - outer[1]), 9)

    def test_the_shrunk_picture_points_at_the_later_chapter(self):
        # L15: the map gave "Chapter 12" a point, so neither the arrow nor the words came
        line = self.lines[14]
        self.assertIn("Chapter 12", [w["text"] for w in line["words"]])
        self.assertTrue(any(x["kind"] == "arrow" and x.get("screen") for x in line["sketch"]))
        self.assertFalse([g for g in self.report["gaps"] if g.startswith("line 15:")])

    def test_an_analogys_name_keeps_off_the_words_already_there(self):
        # L6: "= stroma" was written over L5's "= thylakoid membrane"
        def box(x):
            (px, py), half = x["points"][0], 0.65 * len(x["text"]) + 1.5
            return px, py, half
        five = [box(x) for x in self.lines[4]["sketch"] if x["kind"] == "text" and x.get("text", "").startswith("=")]
        six = [box(x) for x in self.lines[5]["sketch"] if x["kind"] == "text" and x.get("text", "").startswith("=")]
        self.assertTrue(five and six)
        for ax, ay, ah in six:
            for bx, by, bh in five:
                self.assertFalse(abs(ax - bx) < ah + bh and abs(ay - by) < 4.5, (ax, ay, bx, by))

    def test_part_ids_are_made_ones_a_film_may_carry(self):
        maps = {"worlds": {"W": {"parts": [{"id": "atp-sir"}, {"id": "ATP sir"}, {"id": "9head"}, {"id": "ok_1"}]}}}
        ids = [p["id"] for p in chhaya_film.clean_part_ids(maps)["worlds"]["W"]["parts"]]
        self.assertEqual(ids, ["atp_sir", "atp_sir_2", "p9head", "ok_1"])
        fine = {"worlds": {"W": {"parts": [{"id": "cf1"}]}}}
        self.assertIs(chhaya_film.clean_part_ids(fine), fine)

    def test_the_chhayas_own_exam_passes_whole(self):
        # k13's exam: 38 of 42; the four failures were L15's missing words, two exam faults (L14 counted the lumen's
        # H⁺ against the intermembrane space; L18 read "PS I" inside "PS II") and L27's camera at 1.10
        from bie.brain import sawaal_banao
        maps = chhaya_film.clean_part_ids(self.d["maps"])
        shadow = chhaya_film.close_ups(self.d["chhaya"], maps)
        film, _ = chhaya_film.write(shadow, maps, self.d["lines"], flips=self.d["flips"], states=self.d["states"])
        exam = sawaal_banao.judge(film, maps, shadow)
        self.assertEqual(exam["failed"], [])
        self.assertEqual(exam["passed"], exam["asked"])

    def test_a_molecule_in_a_parts_name_does_not_name_the_part(self):
        acts = studio_film.act_times([{"part": "atp_sir", "do": "spin"}], {"atp_sir": "ATP synthase ka sir"},
                                     "Jaise respiration mein, waise hi photosynthesis mein bhi ATP ka banna", 9.0)
        self.assertFalse(acts[0]["named"])
        acts = studio_film.act_times([{"part": "atp_sir", "do": "spin"}], {"atp_sir": "ATP synthase ka sir"},
                                     "ATP synthase ka sir ghoomta hai", 4.0)
        self.assertTrue(acts[0]["named"])


class TheKFourteenCheck(unittest.TestCase):
    """Claude's check of job k14 (11.6.3b on k13's pictures with PR #367): one size for one kind of thing in a shot, and
    words clear of the names and count chips earlier lines left standing. k14's maps are k13's."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k13.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        maps = chhaya_film.clean_part_ids(cls.d["maps"])
        cls.film, _ = chhaya_film.write(chhaya_film.close_ups(cls.d["chhaya"], maps), maps, cls.d["lines"],
                                        flips=cls.d["flips"], states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]

    def test_the_shone_h_plus_and_its_crowd_take_one_size(self):
        # L16-27: one H⁺ at 2.2 stood ten lines among the crowd's small ones; both now stand at the player's floor
        moves = [m for m in self.lines[15]["moves"] if m["what"] == "H+"]
        self.assertEqual({float(m.get("size") or 0) for m in moves}, {0.0})
        self.assertTrue(all(m.get("floor") for m in moves if m.get("crowd")))
        self.assertTrue(any(m.get("crowd") for m in moves))

    def test_a_membranes_short_name_does_not_light_a_ragged_scrap(self):
        # L9 "tahon wali par 'andar wali'": the eyes' area of the "andar wali" point was a jagged scrap of one crista
        self.assertFalse([x for x in self.lines[8]["sketch"] if x["kind"] == "area" and x.get("style") == "gold"])
        self.assertIn("andar wali", [p["label"] for p in self.lines[8]["pins"]])
        self.assertLess(chhaya_film._solid(self.d["maps"]["worlds"]["Mitochondria (cutaway)"]["areas"]["andar wali"]["poly"]),
                        chhaya_film.RAGGED_SOLID)
        self.assertAlmostEqual(chhaya_film._solid([[0, 0], [10, 0], [10, 10], [0, 10]]), 1.0)

    def test_the_outer_membranes_words_stay_in_the_frame(self):
        # L9: "bahar wali" went off the top of the frame when the camera leaned in
        word = next(x for x in self.lines[8]["sketch"] if x["kind"] == "text" and x.get("text") == "bahar wali")
        self.assertGreaterEqual(word["points"][0][1], 12)

    def test_the_names_of_h_plus_keep_off_the_count_chip(self):
        # L31 left "●●●● H⁺" at 74, 64; L32's "H⁺ / proton / hydrogen ion" stood under it
        chip = self.lines[30]["count"]
        self.assertTrue(chip["groups"])
        for x in self.lines[31]["sketch"]:
            if x["kind"] == "text":
                px, py = x["points"][0]
                self.assertFalse(abs(px - chip["x"]) < 12 and abs(py - chip["y"]) < 5, x)

    def test_a_word_set_on_its_thing_and_a_rings_number_stay(self):
        shot = {"sentences": [
            {"pins": [{"label": "Lumen", "x": 50, "y": 50, "card": False}], "sketch": []},
            {"sketch": [{"id": "n1", "kind": "text", "text": "1", "points": [[50, 50]]},
                        {"id": "k1", "kind": "text", "text": "INTER", "points": [[51, 50]], "keep": True},
                        {"id": "q1", "kind": "text", "text": "?", "points": [[49, 51]]}]}]}
        self.assertEqual(chhaya_film.keep_words_off_labels(shot), [])
        shot["sentences"][1]["sketch"] = [{"id": "w1", "kind": "text", "text": "proton", "points": [[50, 50]]}]
        self.assertEqual([m[0] for m in chhaya_film.keep_words_off_labels(shot)], ["w1"])


class TheDemoBesideKFourteen(unittest.TestCase):
    """Claude's demo v2 and job k14 frame by frame, line by line (10 December 2026): what the demo showed better, in code.
    k14's maps are k13's."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k13.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        maps = chhaya_film.clean_part_ids(cls.d["maps"])
        cls.film, _ = chhaya_film.write(chhaya_film.close_ups(cls.d["chhaya"], maps), maps, cls.d["lines"],
                                        flips=cls.d["flips"], states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]

    def test_two_halves_carry_their_names(self):
        # L1: the demo titled its halves; the line is shape tulna, "baayein thylakoid, daayein mitochondria"
        named = {sh["id"]: sh.get("split") for sh in self.film["shots"] if sh.get("split")}
        self.assertEqual(named["S1"], {"left": "Thylakoid", "right": "Mitochondria"})
        self.assertEqual(named["S4"], named["S1"])                     # the same two halves again keep their names
        self.assertEqual(sorted(named), ["S1", "S4", "S8"])            # S8: the comparison's table names them
        self.assertIsNone(chhaya_film.halves([{"shape": "kram", "dekhna": "baayein a, daayein b"}]))
        self.assertEqual(chhaya_film.halves([{"shape": "tulna", "dekhna": "baayen C3 patti, daayen C4 patti; dono mein"}]),
                         ("C3 patti", "C4 patti"))

    def test_the_world_remembers_its_crowds(self):
        # L8: back to the two halves, the swap arrows pointed at empty spaces; the demo kept the H⁺ where they gathered
        first = [m for m in self.lines[0]["moves"] if m.get("crowd")]
        back = [m for m in self.lines[7]["moves"] if m.get("crowd")]
        self.assertEqual(len(first), 2)
        self.assertEqual(sorted(tuple(m["points"][0]) for m in back), sorted(tuple(m["points"][0]) for m in first))

    def test_a_space_between_two_membranes_names_both(self):
        # L10 "dono membranes ke beech ki patli-si jagah": the demo named both membranes in the close-up
        labels = [p["label"] for p in self.lines[9]["pins"]]
        self.assertIn("Bahari membrane", labels)
        self.assertIn("Andar wali membrane", labels)

    def test_things_gathering_in_a_thin_band_spread_along_it(self):
        # L13: k16's four H⁺ stood in one clump by the ETS; the demo spread them along the band
        xs = [m["points"][-1][0] for m in self.lines[12]["moves"] if m.get("stay")]
        self.assertGreaterEqual(max(xs) - min(xs), 30)

    def test_the_inner_membrane_is_the_edge_of_the_matrix_cut_whole(self):
        # L9 "tahon wali par 'andar wali'": the demo outlined the inner membrane, cristae and all; on job k16 the eyes'
        # SAM cut the matrix with its cristae from the matrix's own point, and its edge is that line
        w = chhaya_film.Writer(self.d["chhaya"], self.d["maps"], self.d["lines"], self.d["flips"], self.d["states"])
        folds = [[10, 20], [30, 20], [32, 26], [34, 20], [70, 20], [72, 60], [10, 60]]     # a clean cut, solidity 0.9+
        world = {"at": {"matrix": [20, 40]},
                 "areas": {"Mitochondria": {"by": "sam", "share": 22.0, "poly": folds},
                           "andar wali": {"by": "grow", "share": 1.5, "poly": [[60, 50], [61, 52], [60, 54]]}}}
        self.assertEqual(w.walled_space(world, "Andar wali membrane"), folds)
        world["areas"]["Mitochondria"]["by"] = "grow"                 # a grown area is not trusted for the line
        self.assertEqual(w.walled_space(world, "Andar wali membrane"), [])
        self.assertEqual(w.walled_space(world, "Bahari membrane"), [])
        world["areas"]["Mitochondria"]["by"] = "sam"
        world["areas"]["Mitochondria"]["poly"] = [[10, 20], [14, 20], [22, 57], [30, 20], [34, 20], [42, 57], [50, 20],
                                                  [54, 20], [62, 57], [70, 20], [72, 60], [10, 60]]
        self.assertEqual(w.walled_space(world, "Andar wali membrane"), [])  # k16's rough cut ran across the cristae
        maps = json.loads(json.dumps(self.d["maps"]))
        mito = maps["worlds"]["Mitochondria (cutaway)"]
        mito["areas"]["matrix whole"] = {"by": "sam", "share": 22.0, "poly": [[5, 15], [78, 15], [78, 70], [5, 70]]}
        mito.setdefault("at", {})["matrix"] = [40, 40]
        film, _ = chhaya_film.write(chhaya_film.close_ups(self.d["chhaya"], chhaya_film.clean_part_ids(maps)),
                                    chhaya_film.clean_part_ids(maps), self.d["lines"], flips=self.d["flips"],
                                    states=self.d["states"])
        nine = [s for sh in film["shots"] for s in sh["sentences"]][8]
        self.assertEqual([x["style"] for x in nine["sketch"] if x["kind"] == "area"], ["chalk"])   # the edge only

    def test_a_chains_name_stands_over_a_bracket(self):
        # L12 "label 'ETS'": a pin on the first of four proteins; the demo wrote ETS once over all four
        twelve = self.lines[11]
        self.assertNotIn("ETS", [p["label"] for p in twelve["pins"]])
        bracket = [x for x in twelve["sketch"] if x["id"].startswith("gut12")]
        self.assertTrue(bracket)
        xs = [p[0] for p in bracket[0]["points"]]
        self.assertLessEqual(min(xs), 20.5)
        self.assertGreaterEqual(max(xs), 55)
        self.assertIn("ETS", [x.get("text") for x in twelve["sketch"] if x["kind"] == "text"])

    def test_a_journey_through_a_chain_leaves_its_road(self):
        # L17 "electron poori kadi par ek baar tez safar kare": the demo drew the road through the chain
        road = [x for x in self.lines[16]["sketch"] if x["id"] == "raah17"]
        self.assertTrue(road)
        self.assertEqual(road[0]["style"], "road")
        self.assertGreaterEqual(len(road[0]["points"]), 4)

    def test_the_ring_marks_the_shone_h_plus_where_it_stands(self):
        # L16: the ring stood empty on the map's H⁺ point in the stroma while the H⁺ stood in the lumen
        lumen = self.d["maps"]["worlds"]["Thylakoid (Figure 11.7)"]["areas"]["Lumen"]["poly"]
        rings = [x for x in self.lines[15]["sketch"] if x["kind"] == "ring"]
        self.assertTrue(rings)
        self.assertTrue(all(chhaya_film.in_poly(lumen, r["points"][0]) for r in rings), rings)


class TheSkinLine(unittest.TestCase):
    """Job k13 against Claude's demo v2 (Navin: "gubbare ki jhilli clear white outline hai A mein"): the skin's white line
    ran along the balloon's inside, within its broad pink rim; it runs along the middle of the skin when the eyes found the
    skin as an area of its own."""

    @staticmethod
    def ring(cx, cy, r, n=36):
        return [[round(cx + r * math.cos(2 * math.pi * k / n), 2), round(cy + r * math.sin(2 * math.pi * k / n), 2)]
                for k in range(n)]

    def world(self, skin_r=None):
        areas = {"Gubbara": {"poly": self.ring(50, 50, 10), "share": 5.0}}
        if skin_r:
            areas["jhilli"] = {"poly": self.ring(50, 50, skin_r), "share": 1.0}
        return {"at": {"Gubbara": [50, 50], "jhilli": [40, 50]}, "areas": areas}

    def test_the_line_runs_along_the_middle_of_the_skin(self):
        w = chhaya_film.Writer({"lines": []}, {"worlds": {}}, [])
        line = w.skin_at(self.world(13), [40, 50])
        self.assertEqual(len(line), chhaya_film.SKIN_POINTS)
        for q in line:
            self.assertAlmostEqual(math.hypot(q[0] - 50, q[1] - 50), 11.5, delta=0.3)

    def test_without_the_skins_own_area_the_line_is_the_insides_edge(self):
        w = chhaya_film.Writer({"lines": []}, {"worlds": {}}, [])
        self.assertEqual(w.skin_at(self.world(), [40, 50]), self.ring(50, 50, 10))

    def test_a_membrane_area_far_bigger_than_the_space_is_not_its_skin(self):
        w = chhaya_film.Writer({"lines": []}, {"worlds": {}}, [])
        self.assertEqual(w.skin_at(self.world(30), [40, 50]), self.ring(50, 50, 10))


class TheDemoVTwoLessons(unittest.TestCase):
    """Raasta 1a (ROADMAP, 9 December 2026): what Claude's demo v2 of 11.6.3b showed and job k10 did not, as rules of code
    for every heading: a big word inside a thin space with the camera close, a split word's parts with their meanings and
    the gap measured, names pointing at their one thing, cannot-cross (the layer lit, a ✕ where it turned, its likeness
    named), the exam's swap as two red arrows, an analogy read as "= the science name" with an arrow, and no long word
    cut by the frame."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k7.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        film, _ = chhaya_film.write(cls.d["chhaya"], cls.d["maps"], cls.d["lines"], flips=cls.d["flips"],
                                    states=cls.d["states"])
        cls.lines = [s for sh in film["shots"] for s in sh["sentences"]]

    def area(self, world, name):
        return chhaya_film.area_of(self.d["maps"]["worlds"][world], name)

    def texts(self, n):
        return {x["text"]: x["points"][0] for x in self.lines[n - 1]["sketch"] if x["kind"] == "text"}

    def test_a_big_word_sits_along_a_thin_space_and_the_camera_goes_close(self):
        band = self.area("Mitochondria (cutaway)", "Intermembrane space")
        at = self.texts(10)["INTERMEMBRANE SPACE"]
        half = 0.65 * len("INTERMEMBRANE SPACE") + 1.5
        self.assertTrue(chhaya_film.in_poly(band, at), at)
        # it lies along the band: most of its length is inside it, not across the ring's upright side
        along = sum(chhaya_film.in_poly(band, [at[0] + half * (i / 4 - 1), at[1]]) for i in range(9))
        self.assertGreaterEqual(along, 6)
        self.assertEqual(self.lines[9]["zoom"]["scale"], studio_film.cam_turn())        # leaning in as far as allowed
        self.assertNotIn("Intermembrane space", [p["label"] for p in self.lines[9]["pins"]])

    def test_a_split_words_parts_get_their_meanings_and_the_gap_is_measured(self):
        got = self.texts(11)
        self.assertLessEqual(math.dist(got["= beech"], got["INTER"]), 7)
        self.assertLessEqual(math.dist(got["= jagah"], got["SPACE"]), 7)
        (naap,) = [x for x in self.lines[10]["sketch"] if x["kind"] == "measure"]
        self.assertLessEqual(abs(naap["points"][1][1] - naap["points"][0][1]), 12)     # across the band, not the ring
        self.assertGreaterEqual(self.lines[10]["zoom"]["scale"], 1.25)                   # the camera stays on the band

    def test_two_words_of_one_thing_sit_right_over_it(self):
        got = self.texts(33)
        self.assertEqual(got["PROTONS"][0], got["HYDROGEN IONS"][0])
        self.assertLess(got["HYDROGEN IONS"][1], 76)

    def test_names_far_from_their_thing_point_at_it(self):
        s = {"sketch": []}
        chhaya_film.Writer.joined_to(s, "naam1j", ["H⁺", "proton", "hydrogen ion"], 30.0, 20.0, 5, [70, 60], "proton")
        (arrow,) = s["sketch"]
        self.assertTrue(arrow.get("hand"))
        self.assertLess(math.dist(arrow["points"][-1], [70, 60]), 3)          # it stops just short of the thing
        self.assertGreater(math.dist(arrow["points"][0], [70, 60]), 20)
        s = {"sketch": []}
        chhaya_film.Writer.joined_to(s, "naam1j", ["ATP"], 80.0, 64.0, 5, [80, 70], "ATP")
        self.assertEqual(s["sketch"], [])                                      # right by it already: no arrow

    def test_a_thing_that_cannot_cross_lights_the_layer_a_cross_where_it_turned_and_the_likeness(self):
        layer = [[20, 40], [80, 40], [80, 50], [20, 50]]
        z = {"Parat": {"at": {"Lipid parat": [50, 45], "lumen": [50, 75], "H⁺": [50, 75]},
                       "areas": {"Lipid parat": {"poly": layer, "box": [20, 40, 80, 50], "share": 6}}}}
        s, _ = written([{"n": 1, "duniya": "Parat", "kaam": ["kyun"], "kriya": "aana-jaana",
                         "raasta": "lumen → lipid parat → wapas lumen", "cheezein": ["Lipid parat", "H⁺"],
                         "dekhna": "H⁺ tel jaisi parat se takra kar wapas phisle"}], z,
                       texts={1: "Membrane ke beech ki parat tel jaisi hai, aur charge wale H⁺ tel ki parat se nahi guzar paate."})
        line = s[0]
        self.assertIn(("area", layer), [(x["kind"], x["points"]) for x in line["sketch"]])
        (ban,) = [x for x in line["sketch"] if x["kind"] == "icon" and x.get("icon") == "ban"]
        back = [m for m in line["moves"] if len(m["points"]) >= 3][0]["points"]
        turn = max(back, key=lambda q: math.dist(q, back[0]))
        self.assertLess(math.dist(ban["points"][0], turn), 6)
        self.assertIn("tel jaisi parat", self.texts_of(line))

    @staticmethod
    def texts_of(line):
        return [x.get("text") for x in line["sketch"] if x["kind"] == "text"]

    def test_the_exam_swap_crosses_two_red_arrows_between_the_two_spaces(self):
        world = "Thylakoid aur mitochondria, saath-saath"
        arrows = [x for x in self.lines[7]["sketch"] if x["kind"] == "arrow" and x["id"].startswith("ulat")]
        self.assertEqual(len(arrows), 2)
        self.assertEqual({x["style"] for x in arrows}, {"red"})
        ends = [a["points"][0] for a in arrows]
        self.assertTrue(any(chhaya_film.in_poly(self.area(world, "lumen"), p) for p in ends), ends)
        self.assertTrue(any(chhaya_film.in_poly(self.area(world, "Intermembrane space"), p) for p in ends), ends)
        self.assertEqual(self.lines[7]["zoom"]["scale"], 1.0)
        self.assertTrue(all(q[1] <= chhaya_film.BAND_TOP - 6 for a in arrows for q in a["points"]))

    def test_an_analogys_part_reads_as_equals_with_an_arrow_and_a_story_does_not(self):
        sk = {x["id"]: x for x in self.lines[4]["sketch"]}
        self.assertEqual(sk["likh5-0"]["text"], "= thylakoid membrane")
        self.assertEqual(sk["likh5-0a"]["kind"], "arrow")
        self.assertIn("= lumen", [p["label"] for p in self.lines[4]["pins"]])
        z = {"Lab": {"at": {"kagaz": [60, 40]}}}
        s, _ = written([{"n": 1, "duniya": "Lab", "kaam": ["matlab"], "cheezein": ["kagaz"],
                         "dekhna": "kagaz par label 'hypothesis'"}], z, duniya={"Lab": {"scale": "lab"}},
                       texts={1: "Hypothesis ka matlab ek samjhaane wala vichaar."})
        self.assertFalse(any(str(x.get("text", "")).startswith("=") for x in s[0]["sketch"]))

    def test_a_long_word_stays_whole_in_the_picture(self):
        z = {"Z": {"at": {"Electron": [3, 30]}}}
        s, _ = written([{"n": 1, "duniya": "Z", "kaam": ["naya shabd"], "kriya": "chamakna", "cheezein": ["Electron"],
                         "dekhna": "electron chamke; bade shabd 'ACTIVATION OF ELECTRONS' us par"}], z,
                       texts={1: "Is jaagne ko activation of electrons kehte hain."})
        got = [x["points"][0] for x in s[0]["sketch"] if x.get("text") == "ACTIVATION OF ELECTRONS"]
        half = 0.65 * len("ACTIVATION OF ELECTRONS") + 1.5
        self.assertEqual(len(got), 1)
        for p in got:
            self.assertGreaterEqual(p[0] - half, 1.9)
            self.assertLessEqual(p[0] + half, 98.1)


class TheKEightFixes(unittest.TestCase):
    """Kadam 10 (job k8, 9 December 2026, Claude's line-by-line viewing of 11.6.3b made with aankh 2 and kadam 9): on job
    k7's inputs, the same chhaya and pictures."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k7.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        cls.film, _ = chhaya_film.write(cls.d["chhaya"], cls.d["maps"], cls.d["lines"], flips=cls.d["flips"],
                                        states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]

    def line(self, n):
        return self.lines[n - 1]

    def area(self, world, name):
        return chhaya_film.area_of(self.d["maps"]["worlds"][world], name)

    def test_a_place_named_as_where_things_go_does_not_act(self):
        # L24 "andar lumen mein chhod aaye" sent the lumen part away; L29 "lumen ki taraf khula" swung it open
        self.assertEqual(self.line(24)["acts"], [])
        self.assertEqual(self.line(29)["acts"], [])

    def test_a_shining_electron_lights_itself_not_the_sky(self):
        self.assertNotIn("area", {x["kind"] for x in self.line(18)["sketch"]})
        w = self.d["maps"]["worlds"]["Thylakoid (Figure 11.7)"]
        writer = chhaya_film.Writer.__new__(chhaya_film.Writer)
        self.assertTrue(w["areas"]["Roshni"]["poly"])                     # the eyes grew one at the light's point
        for name in ("Roshni", "Electron", "upar"):
            self.assertEqual(writer.area_mark(w, name), [], name)         # but the light, a kit thing and a side are no place
        self.assertTrue(writer.area_mark(w, "Lumen"))

    def test_one_electron_shines_and_it_is_the_one_that_runs_the_chain(self):
        kept = [m for n in (19, 20) for m in self.line(n)["moves"] if m["what"] == "e-" and m.get("stay")]
        self.assertEqual(len(kept), 1)                                   # L20 rings the same one, no second
        run = [m for m in self.line(21)["moves"] if m["what"] == "e-"][0]
        self.assertTrue(run["from_kept"])
        self.assertEqual(run["points"][0], kept[0]["points"][-1])
        self.assertTrue(run["ride"])                                     # and TRANSPORT goes with it

    def test_a_skins_name_stands_by_the_skin(self):
        # the analogy's mapping reads "= thylakoid membrane" since Claude's demo v2 (9 December 2026)
        word = [x for x in self.line(5)["sketch"] if x.get("text") == "= thylakoid membrane"][0]["points"][0]
        skin = self.area("Balti mein gubbara", "Lumen")
        edge = min(math.dist(word, q) for q in skin)
        self.assertLess(edge, 9)
        self.assertFalse(chhaya_film.in_poly(skin, word))

    def test_a_crowd_mills_in_the_one_space_a_line_names(self):
        lumen = self.area("Thylakoid (Figure 11.7)", "Lumen")
        crowd = [m for m in self.line(16)["moves"] if m.get("crowd")]
        self.assertEqual(len(crowd), 1)
        self.assertTrue(all(chhaya_film.in_poly(lumen, q) for q in crowd[0]["points"]))

    def test_what_collects_ends_near_where_it_comes_in(self):
        ends = [m["points"][-1] for m in self.line(13)["moves"] if m["what"] == "H+" and m.get("stay")]
        starts = [m["points"][0] for m in self.line(13)["moves"] if m["what"] == "H+" and m.get("stay")]
        far = [e for e in ends if min(math.dist(e, s) for s in starts) > 35]
        self.assertLessEqual(len(far), 1, ends)                          # not all round the rim

    def test_names_stand_clear_of_what_has_gathered(self):
        # the rehearsal of kadam 10: L32's names stood on the H⁺ that had collected by the water-splitting site
        gathered = [m["points"][-1] for n in (30, 31) for m in self.line(n)["moves"] if m.get("stay")]
        for n in (32, 33):
            for x in self.line(n)["sketch"]:
                if x["kind"] == "text":
                    q = x["points"][0]
                    self.assertTrue(all(math.dist(q, g) > 4 for g in gathered), (n, x["text"], q))

    def test_a_small_patch_of_a_membrane_does_not_light(self):
        writer = chhaya_film.Writer.__new__(chhaya_film.Writer)
        w = {"areas": {"Thylakoid membrane": {"poly": [[8, 30], [14, 30], [14, 44], [8, 44]], "box": [8, 30, 14, 44], "share": 0.8},
                       "Andar wali membrane": {"poly": [[5, 60], [95, 60], [95, 66], [5, 66]], "box": [5, 60, 95, 66], "share": 5}}}
        self.assertEqual(writer.area_mark(w, "Thylakoid membrane"), [])  # job k8, L29: a ragged scribble on the bilayer
        self.assertTrue(writer.area_mark(w, "Andar wali membrane"))

    def test_the_golden_pump_still_squeezes(self):
        s, _ = written([{"n": 1, "duniya": "B", "kriya": "aana-jaana", "cheezein": ["Pump"],
                         "dekhna": "chingari pump tak, pump kase"}],
                       {"B": {"at": {"Pump": [40, 60]}, "parts": [{"id": "pump", "name": "Pump", "box": [30, 50, 50, 70]}]}})
        self.assertEqual([a["part"] for a in s[0]["acts"]], ["pump"])


class TheCfFiveChhaya(unittest.TestCase):
    """What job cf5's own VM maker found when it read code's form of another chhaya (ch4's tags of 11.6.3a, 7 December
    2026): science faults and readings the golden chhaya could not show, each now a rule of code."""
    Z = {"at": {"paani": [8, 73], "PS II": [17, 62], "kadi": [[23, 17], [31, 32], [40, 46]], "PS I": [52, 64],
                "P700": [52, 58], "NADP⁺": [85, 20], "NADPH": [88, 36], "ATP": [70, 72], "ADP": [86, 69]}}

    def test_light_falls_on_the_photosystems_and_the_electron_runs_the_roads(self):
        s, _ = written([{"n": 1, "duniya": "Z", "kriya": "aana-jaana", "cheezein": ["Roshni", "Electron", "ATP"],
                         "raasta": "seedha: paani → PS II → kadi → PS I → NADP⁺; gol: PS I → kadi → P700",
                         "dekhna": "roshni pade, ek electron seedhe raaste par aur ek gol raaste par tez chale"}], {"Z": self.Z})
        self.assertEqual([m["what"] for m in s[0]["moves"]], ["light", "light", "e-", "e-"])
        self.assertEqual(s[0]["moves"][0]["points"][-1], [17.0, 59.0])            # onto PS II, from above
        self.assertEqual(s[0]["moves"][2]["points"][0], [8.0, 73.0])              # the stretch's label is no place

    def test_two_things_made_in_one_line_are_one_meeting_and_one_coming_up(self):
        s, _ = written([{"n": 1, "duniya": "Z", "kriya": "judna", "cheezein": ["ATP", "NADP⁺", "NADPH"],
                         "badlaav": "seedhe raaste ke aakhir mein ATP bana, NADP⁺ judkar NADPH bana"}], {"Z": self.Z})
        self.assertEqual([([i["what"] for i in r["inputs"]], [o["what"] for o in r["outputs"]]) for r in s[0]["reacts"]],
                         [(["NADP+"], ["NADPH"])])                                # never ATP + NADP⁺ → NADPH
        self.assertEqual([m["what"] for m in s[0]["moves"]], ["ATP"])

    def test_the_mover_is_what_goes_not_where_it_goes_or_comes_from(self):
        seedhi = {"at": {"Electron": [11, 18], "kadi ka ooncha sira": [11, 30], "kadi ka neecha sira": [65, 68], "ADP": [83, 75]}}
        s, _ = written([{"n": 1, "duniya": "S", "kriya": "aana-jaana", "cheezein": ["Electron", "ADP"],
                         "raasta": "kadi ka ooncha sira → kadi ka neecha sira → ADP (soch mein)",
                         "dekhna": "electron seedhi par neeche utre aur uski chamak seedhe ADP mein jaaye"}], {"S": seedhi})
        self.assertEqual(s[0]["moves"][0]["what"], "e-")
        atom = {"at": {"Hydrogen atom": [37, 51], "H⁺": [37, 51], "Electron": [45, 41]}}
        s, report = written([{"n": 1, "duniya": "H", "kriya": "aana-jaana", "cheezein": ["Hydrogen atom", "Electron", "H⁺"],
                              "raasta": "electron ka badal → bahar",
                              "dekhna": "hydrogen atom se neela electron nikal kar bahar chala jaaye"}], {"H": atom})
        move = s[0]["moves"][0]
        self.assertEqual(move["what"], "e-")
        self.assertGreater(move["points"][-1][0], 60)                            # "bahar": out, away from the atom
        self.assertLess(move["points"][-1][1], 20)
        self.assertEqual(report["gaps"], [])

    def test_h_plus_crosses_a_membrane_only_through_its_channel(self):
        m = {"at": {"neeche ki taraf": [57, 78], "membrane": [40, 58], "upar ki taraf": [74, 38], "ATP synthase": [64, 47],
                    "H⁺": [40, 74]}}
        s, _ = written([{"n": 1, "duniya": "M", "kriya": "aana-jaana", "cheezein": ["H⁺"],
                         "raasta": "neeche ki taraf → membrane → upar ki taraf", "dekhna": "ek H⁺ membrane ke aar-paar jaaye"}],
                       {"M": m})
        self.assertEqual(s[0]["moves"][0]["points"], [[57.0, 78.0], [64.0, 47.0], [74.0, 38.0]])

    def test_a_thought_arrow_breaks_with_the_wrong_idea(self):
        seedhi = {"at": {"Electron": [11, 18], "ADP": [83, 75]}}
        s, _ = written([{"n": 1, "duniya": "S", "kaam": ["ishaara"], "cheezein": ["Electron", "ADP"],
                         "dekhna": "electron se ADP tak halka 'soch' wala teer ubhre, us par nishaan 'purani galatfahmi'"},
                        {"n": 2, "duniya": "S", "kaam": ["galatfahmi"], "kriya": "tootna", "cheezein": ["Electron", "ADP"],
                         "badlaav": "electron se ADP wala teer toota", "dekhna": "teer 'nahi' par laal ✕ se toote"}],
                       {"S": seedhi}, texts={1: "Pehle ek purani galatfahmi todni padegi.", 2: "Par aisa nahi hai."})
        arrow = [x for x in s[0]["sketch"] if x["kind"] == "arrow"][0]
        self.assertEqual((arrow["points"], arrow["style"]), ([[11.0, 18.0], [83.0, 75.0]], "thought"))
        self.assertIn("purani galatfahmi", [x["text"] for x in s[0]["sketch"]])
        self.assertIn({"id": "teer1", "how": "shatter", "on": s[1]["unsketch"][0]["on"]}, s[1]["unsketch"])

    def test_questions_in_small_letters_branch_from_the_thing(self):
        s, report = written([{"n": 1, "duniya": "Z", "kaam": ["ishaara"], "cheezein": ["ATP"],
                              "dekhna": "ATP ke nishaan se khaali jagah ki taraf teer, do shaakhein: 'kahan?' aur 'kaise?'"}],
                            {"Z": self.Z})
        self.assertEqual([x["text"] for x in s[0]["sketch"] if x["kind"] == "text"], ["kahan?", "kaise?"])
        self.assertEqual(s[0]["board"]["add"], ["kahan?", "kaise?"])
        self.assertEqual(report["gaps"], [])

    def test_a_reverse_arrow_follows_the_lines_own_raasta(self):
        room = {"at": {"zyada": [18, 44], "kam": [64, 22], "baayein kona": [12, 60], "daayein kona": [90, 22]}}
        vastu = [{"naam": "Khushboo", "asli_shakal": "dhuaan jaisi halki lehrein aur chhote kan", "rang": "halka baingani-safed",
                  "hilte_hisse": "kone se poore kamre mein failti"}]
        s, report = written([{"n": 1, "duniya": "R", "kaam": ["sawaal"], "kriya": "aana-jaana", "cheezein": ["Khushboo"],
                              "raasta": "daayein kona → baayein kona (koshish, phir wapas)",
                              "dekhna": "daayein ke virale kan ulti disha mein ghane kone ki taraf badhein aur wapas laut aayein; "
                                        "ulte teer par '?'"}], {"R": room}, vastu)
        move = s[0]["moves"][0]
        self.assertEqual((move["what"], move["colour"], move["count"]), ("dot", "purple", 3))   # grains, not a cut part
        self.assertEqual(move["points"][0], move["points"][-1])                                    # it comes back
        self.assertGreater(move["points"][1][0], 12)                                               # and never got there
        arrow = [x for x in s[0]["sketch"] if x["kind"] == "arrow"][0]
        self.assertEqual(arrow["points"][0], [90.0, 22.0])                                         # from less to more
        self.assertEqual(report["gaps"], [])
        need = chhaya_film.needs({"duniya": [{"naam": "R"}], "vastu_kosh": vastu,
                                  "lines": [dict(r, kaam=["sawaal"], shape="kram", shabd="") for r in
                                            [{"n": 1, "duniya": "R", "kriya": "aana-jaana", "cheezein": ["Khushboo"],
                                              "raasta": "daayein kona → baayein kona (koshish, phir wapas)", "badlaav": "",
                                              "dekhna": "virale kan badhein"}]]}, [{"roman": "x"}])
        want = need.get("worlds", need)["R"]
        self.assertEqual(want["parts"], [])
        self.assertTrue({"daayein kona", "baayein kona"} <= set(want["names"]))

    def test_a_thing_vanishes_on_its_word(self):
        lab = {"at": {"Beech wala molecule": [51, 20]}, "parts": [{"id": "molecule", "name": "Beech wala molecule",
                                                                    "box": [42, 8, 58, 31]}]}
        s, _ = written([{"n": 1, "duniya": "L", "kriya": "mitna", "cheezein": ["Beech wala molecule"],
                         "badlaav": "beech wala molecule haath aate hi mit gaya"}], {"L": lab})
        self.assertEqual([(a["part"], a["do"], a["toward"]) for a in s[0]["acts"]], [("molecule", "leave", [50.0, 19.5])])
        board = {"at": {"Beech wala molecule": [12, 24]}}
        s, _ = written([{"n": 1, "duniya": "B", "kriya": "mitna", "cheezein": ["Beech wala molecule"],
                         "badlaav": "blackboard par bana beech wala molecule kat kar mita"}], {"B": board})
        self.assertEqual([(x["kind"], x.get("icon")) for x in s[0]["sketch"]], [("icon", "x"), ("blob", None)])
        self.assertEqual(s[0]["unsketch"][0]["how"], "fade")

    def test_a_cloud_says_the_idea_it_holds(self):
        lab = {"at": {"Electron": [30, 8], "ADP": [72, 8]}, "people": [{"face": [52, 40], "mouth": [52, 46]}]}
        s, report = written([{"n": 1, "duniya": "L", "kaam": ["kahani"], "cheezein": ["Electron", "ADP"],
                              "dekhna": "vaigyanik, unke upar soch ka badal: electron se ADP tak seedha teer"}], {"L": lab})
        self.assertIn("electron → ADP", [x["text"] for x in s[0]["sketch"]])     # words, not an equation to balance
        self.assertFalse([x for x in s[0]["sketch"] if x["kind"] == "arrow"])

    def test_words_break_fly_and_join_in_the_writers_own_phrases(self):
        m = {"at": {"ATP synthase": [64, 47], "membrane": [63, 58], "haath": [72, 59]}}
        s, report = written([
            {"n": 1, "duniya": "M", "kaam": ["naya shabd"], "kriya": "tootna",
             "dekhna": "membrane ke upar bade shabd 'CHEMIOSMOTIC' beech se toot kar 'CHEMI' aur 'OSMOTIC' ban jaayein"},
            {"n": 2, "duniya": "M", "dekhna": "'CHEMI' ud kar ATP synthase ke sir par baithe"},
            {"n": 3, "duniya": "M", "dekhna": "'OSMOTIC' ud kar membrane par baithe"},
            {"n": 4, "duniya": "M", "dekhna": "'CHEMI' aur 'OSMOTIC' jud kar ek shabd"},
            {"n": 5, "duniya": "M", "dekhna": "shabd 'ENERGY' ud kar haath par baithe"}], {"M": m},
            texts={1: "Ab chemiosmotic shabd ko todo.", 2: "Chemi yaani chemical kaam.", 3: "Osmotic yaani aar-paar jaana.",
                   4: "Naam hi bata deta hai.", 5: "Use dhakelne mein zor, yaani energy, lagti hai."})
        self.assertEqual([(w["text"], w["do"]) for w in s[0]["words"]], [("CHEMIOSMOTIC", "show"), ("CHEMIOSMOTIC", "split")])
        # a word that lands on a thing is written on the picture there, and the screen word goes (job cf5r's review)
        self.assertEqual([(w["text"], w["do"]) for w in s[1]["words"]], [("CHEMI", "gone")])
        # at ATP synthase: the big word was put up top, clear of ATP synthase (job cf5t's review), so its part OSMOTIC
        # stands at the top and CHEMI stays where it lands
        self.assertEqual([(x["kind"], x["text"], x["points"]) for x in s[1]["sketch"]], [("text", "CHEMI", [[64.0, 43.0]])])
        self.assertEqual([(w["x"], w["y"]) for w in s[0]["words"]], [(50, 14), (50, 14)])
        self.assertEqual([(w["text"], w["do"]) for w in s[2]["words"]], [("OSMOTIC", "gone")])
        self.assertEqual([(w["text"], w["do"], w["parts"]) for w in s[3]["words"]], [("CHEMIOSMOTIC", "join", ["CHEMI", "OSMOTIC"])])
        self.assertEqual({u["id"] for u in s[3]["unsketch"]}, {"likh2-chemi", "likh3-osmotic"})   # the written parts go
        self.assertEqual([w["text"] for w in s[4]["words"] if w["text"] == "ENERGY"], [])   # never on the screen
        self.assertEqual([(x["text"], x["points"]) for x in s[4]["sketch"]], [("ENERGY", [[72.0, 55.0]])])
        self.assertEqual(report["gaps"], [])

    def test_a_slope_runs_between_the_named_waters_above_the_subtitles(self):
        dam = {"at": {"deewaar ke peeche upar ka paani": [22, 40], "neeche ka paani": [74, 86]}}
        s, _ = written([{"n": 1, "duniya": "D", "kaam": ["naya shabd"],
                         "dekhna": "upar ke paani se neeche ke paani tak dhalaan jaisi lakeer bane"}], {"D": dam})
        line = [x for x in s[0]["sketch"] if x["kind"] == "line"][0]
        self.assertEqual(line["points"], [[22.0, 40.0], [74.0, 80.0]])

    def test_what_crowds_is_what_the_words_say_is_many(self):
        m = {"at": {"zyada": [20, 70], "kam": [70, 25], "Baandh ka paani": [8, 76], "H⁺": [40, 74]}}
        s, _ = written([{"n": 1, "duniya": "M", "kaam": ["misaal"], "kriya": "roop badalna",
                         "cheezein": ["Baandh ka paani", "H⁺", "Thylakoid membrane"],
                         "dekhna": "baandh ka paani morph hokar H⁺ ban jaaye: neeche bahut H⁺, upar thode"}], {"M": m},
                       texts={1: "Membrane ke ek taraf bahut saare H⁺, aur doosri taraf thode-se."})
        self.assertEqual({(x["what"], x["count"]) for x in s[0]["moves"]}, {("H+", 12), ("H+", 3)})   # never the water

    def test_a_big_word_stands_clear_of_the_names_and_the_lines_words(self):
        m = {"at": {"zyada": [12, 36], "kam": [60, 10]}}
        s, _ = written([{"n": 1, "duniya": "M", "kaam": ["naya shabd"],
                         "dekhna": "dhalaan ki lakeer aur bade shabd 'PROTON GRADIENT'"}], {"M": m},
                       texts={1: "Is fark ko proton gradient kehte hain, yaani protons ki dhalaan."})
        label = [x for x in s[0]["sketch"] if x["text"] == "dhalaan"][0]["points"][0]
        word = s[0]["words"][0]
        self.assertFalse(abs(word["y"] - label[1]) < 13 and abs(word["x"] - label[0]) < 28, (word, label))

    def test_a_painted_thing_the_map_cut_goes_itself_not_a_kit_copy(self):
        adp = {"at": {"ADP": [40, 50], "Pᵢ": [87, 27], "ADP ki khaali jagah": [72, 50]},
               "parts": [{"id": "pi", "name": "Pᵢ", "box": [82, 20, 92, 34]}]}
        s, _ = written([{"n": 1, "duniya": "A", "kaam": ["sawaal"], "kriya": "aana-jaana", "cheezein": ["ADP", "Pᵢ"],
                         "raasta": "Pᵢ → ADP ki khaali jagah → wapas",
                         "dekhna": "Pᵢ ADP ki teesri khaali jagah ki taraf badhe aur wapas uchhal jaaye"}], {"A": adp})
        self.assertEqual(s[0]["moves"], [])
        self.assertEqual([(a["part"], a["do"]) for a in s[0]["acts"]], [("pi", "try")])

    def test_a_magnifier_turning_over_a_thing_does_not_cut_the_thing(self):
        need = chhaya_film.needs({"duniya": [{"naam": "C"}], "vastu_kosh": [],
                                  "lines": [{"n": 1, "kaam": ["ishaara"], "shape": "kram", "duniya": "C", "kriya": "dhoondhna",
                                             "shabd": "", "raasta": "", "badlaav": "", "cheezein": ["Thylakoid membrane"],
                                             "dekhna": "magnifier uski membranes par ghoome, '?' khula rahe"}]}, [{"roman": "x"}])
        self.assertEqual(need.get("worlds", need)["C"]["parts"], [])

    def test_a_closing_question_does_not_ask_another_chapters_world_for_a_thylakoid(self):
        """Job w5a-film-126a (20 December 2026, 12.6): the needs of a seed's respiration film carried a "thylakoid"."""
        row = {"kaam": ["samjhana"], "shape": "kram", "kriya": "", "shabd": "", "raasta": "", "badlaav": "",
               "cheezein": ["Glucose"], "dekhna": "glucose chamke"}
        need = chhaya_film.needs({"duniya": [{"naam": "Beej"}, {"naam": "Railway line"}], "vastu_kosh": [],
                                  "lines": [dict(row, n=1, duniya="Beej"),
                                            dict(row, n=2, duniya="Railway line", kaam=["ishaara"],
                                                 dekhna="station par '?' khula rahe")]},
                                 [{"roman": "a"}, {"roman": "b"}])
        names = [n for w in need["worlds"].values() for n in w["names"]]
        self.assertNotIn("thylakoid", [n.lower() for n in names])


class TheCfFiveReview(unittest.TestCase):
    """What job cf5r's reviewer fixed by hand in code's form, 204 turns and 32 minutes (7 December 2026), each now code."""

    def test_a_bubble_is_mouth_then_body_in_clear_space(self):
        room = {"at": {"Peter Mitchell": [50, 55]}, "people": [{"face": [50, 30], "mouth": [50, 36]}]}
        s, _ = written([{"n": 1, "duniya": "R", "kaam": ["kahani"], "cheezein": ["Peter Mitchell"],
                         "dekhna": "Mitchell bole 'Aha!'"}], {"R": room}, texts={1: "Mitchell ne kaha aha."})
        bubble = [x for x in s[0]["sketch"] if x["kind"] == "bubble"][0]
        mouth, body = bubble["points"]
        self.assertEqual(mouth, [50, 36])                               # the player reads [mouth, body] (the golden)
        self.assertLess(body[1], mouth[1])
        self.assertFalse(abs(body[0] - 50) < 6 and abs(body[1] - 30) < 7)   # never on the face

    def test_a_worlds_flow_is_given_once_and_waits_for_its_start(self):
        dam = {"at": {"upar ka paani": [20, 40], "neeche ka paani": [80, 70]}, "flow": {"what": "water",
                                                                                     "points": [[20, 40], [80, 70]]}}
        rows = [{"n": 1, "duniya": "D", "dekhna": "poora baandh"},
                {"n": 2, "duniya": "D", "kriya": "aana-jaana", "cheezein": ["Baandh ka paani"],
                 "raasta": "upar ka paani → neeche ka paani", "dekhna": "paani neeche behe"},
                {"n": 3, "duniya": "D", "dekhna": "turbine ghoome"},
                {"n": 4, "duniya": "D", "dekhna": "dhaara chalti rahe"}]
        s, _ = written(rows, {"D": dam}, texts={4: "Paani neeche behta hi rehta hai."},
                       duniya={"D": {"peeche_chalti": "jab gate khula ho, upar ka paani neeche behta rehta"}})
        # line 2 moves the water itself, so the flow comes with the first line after it that only speaks of the water
        self.assertEqual([sum(1 for m in x["moves"] if m["loop"]) for x in s], [0, 0, 0, 1])
        room = {"at": {"agarbatti": [16, 52], "kamra": [50, 40]}, "flow": {"what": "dot", "points": [[16, 52], [60, 30]]}}
        s, _ = written([{"n": 1, "duniya": "K", "dekhna": "kamre mein agarbatti"},
                        {"n": 2, "duniya": "K", "dekhna": "kone mein agarbatti jale"}], {"K": room},
                       duniya={"K": {"peeche_chalti": "agarbatti jalne ke baad khushboo kamre mein failti rehti"}})
        self.assertEqual([sum(1 for m in x["moves"] if m["loop"]) for x in s], [0, 1])

    def test_a_flip_book_shot_moves_no_cut_part(self):
        lab = {"at": {"Beech wala molecule": [51, 20], "test tube": [30, 60], "kam khatta ghol": [70, 60]},
               "parts": [{"id": "molecule", "name": "Beech wala molecule", "box": [42, 8, 58, 31]},
                         {"id": "tube", "name": "Test tube", "box": [26, 50, 34, 70]}]}
        vastu = [{"naam": "Test tube", "rang": "hara ghol"}]
        s, report = written([{"n": 1, "duniya": "L", "kriya": "mitna", "cheezein": ["Beech wala molecule"],
                              "badlaav": "beech wala molecule mit gaya"},
                             {"n": 2, "duniya": "L", "kriya": "aana-jaana", "cheezein": ["Test tube"],
                              "raasta": "test tube → kam khatta ghol", "dekhna": "test tube kam khatte ghol mein jaaye"}],
                            {"L": lab}, vastu, flips={"lines": {"S1|0": ["lab-1", "lab-2"]}, "trust": []})
        self.assertEqual((s[0]["acts"], [x.get("icon") for x in s[0]["sketch"]]), ([], ["x"]))  # crossed, not left
        self.assertEqual((s[1]["acts"], [(m["what"], m["colour"]) for m in s[1]["moves"]]), ([], [("drop", "green")]))

    def test_a_molecule_is_no_place_a_molecule_came_from(self):
        z = {"at": {"paani": [8, 73], "ADP": [80, 40], "Pᵢ": [86, 46], "CF₁ ka sir": [70, 30]}}
        s, _ = written([{"n": 1, "duniya": "Z", "kriya": "judna", "cheezein": ["ADP", "Pᵢ", "ATP"],
                         "badlaav": "sirf ATP bana"}], {"Z": z}, duniya={"Z": {"jagahen": ["paani", "PS II"]}})
        self.assertEqual({i["came"] for i in s[0]["reacts"][0]["inputs"]}, {"stroma se"})       # never "paani se"

    def test_what_is_made_stays_above_the_subtitle_and_comes_late_when_unsaid(self):
        z = {"at": {"ADP": [80, 70], "Pᵢ": [86, 76], "ATP": [72, 78]}}
        s, _ = written([{"n": 1, "duniya": "Z", "kriya": "judna", "cheezein": ["ADP", "Pᵢ", "ATP"],
                         "badlaav": "ADP aur Pᵢ judkar ATP bana"}], {"Z": z},
                       texts={1: "Baad ke prayogon ne Mitchell ko bilkul sahi saabit kiya tha."})
        r = s[0]["reacts"][0]
        self.assertLessEqual(r["at"][1], 72)
        self.assertGreater(r["ms"], 3200)                                 # the line never says ATP

    def test_a_years_mark_is_a_card_with_a_spoken_name(self):
        room = {"at": {"Peter Mitchell": [50, 55]}}
        vastu = [{"naam": "Peter Mitchell", "asli_shakal": "1960s ka British vaigyanik, chashma", "hilte_hisse": "likhte"}]
        s, _ = written([{"n": 1, "duniya": "R", "kaam": ["kahani"], "cheezein": ["Peter Mitchell"],
                         "dekhna": "1961 ka nishaan; kamre mein Peter Mitchell, naam ka label"}], {"R": room}, vastu,
                       texts={1: "Phir 1961 mein Peter Mitchell naam ke ek vaigyanik ne nayi baat kahi."})
        self.assertIn({"label": "Peter Mitchell · 1961", "x": 50, "y": 12, "card": True, "bubble": False}, s[0]["pins"])

    def test_a_word_written_on_a_thing_keeps_off_people_and_takes_the_unique_head(self):
        room = {"at": {"Peter Mitchell": [52, 45]}, "people": [{"face": [53, 22], "mouth": [52, 28]}]}
        s, _ = written([{"n": 1, "duniya": "R", "kaam": ["naya shabd"], "dekhna": "bade shabd 'HYPOTHESIS'"},
                        {"n": 2, "duniya": "R", "dekhna": "shabd 'HYPOTHESIS' ud kar Mitchell ke vichaar wale kagaz par baithe"}],
                       {"R": room}, texts={1: "Isse hypothesis kehte hain.", 2: "Hypothesis yaani samjhaane wala vichaar."})
        at = [x["points"][0] for x in s[1]["sketch"] if x["text"] == "HYPOTHESIS"][0]
        self.assertGreater(abs(at[0] - 53), 20)                           # beside him, never on him
        m = {"at": {"ATP synthase": [64, 47], "CF₁ ka sir": [64, 30]}}
        s, _ = written([{"n": 1, "duniya": "M", "dekhna": "'CHEMI' ud kar ATP synthase ke sir par baithe"}], {"M": m},
                       texts={1: "Chemi yaani chemical kaam."})
        self.assertEqual([x["points"] for x in s[0]["sketch"] if x["text"] == "CHEMI"], [[[64.0, 26.0]]])   # on CF₁'s head

    def test_judging_marks_are_icons_red_x_and_green_check(self):
        lab = {"at": {"ADP": [80, 40], "ATP": [70, 30]}}
        s, _ = written([{"n": 1, "duniya": "L", "cheezein": ["ADP", "ATP"], "dekhna": "ADP par ✕, ATP ke paas ✓"}],
                       {"L": lab}, texts={1: "ADP nahi, ATP sahi."})
        got = sorted((x["icon"], x["style"], x.get("colour", "")) for x in s[0]["sketch"] if x["kind"] == "icon")
        self.assertEqual(got, [("check", "gold", "green"), ("x", "red", "")])
        self.assertFalse([x for x in s[0]["sketch"] if x.get("text") in ("✕", "✓")])

    def test_what_fills_goes_its_road(self):
        dam = {"at": {"neeche ka paani": [80, 76], "pump": [88, 60], "upar ka paani": [20, 40]}}
        s, _ = written([{"n": 1, "duniya": "D", "kriya": "bharna-khaali", "cheezein": ["Baandh ka paani"],
                         "raasta": "neeche ka paani → pump → upar ka paani", "badlaav": "upar ka paani badha",
                         "dekhna": "pump chale, paani neeche se pipe mein upar chadh kar bhare"}], {"D": dam})
        self.assertEqual([m["what"] for m in s[0]["moves"]], ["water"])


class TheCfFiveSReview(unittest.TestCase):
    """What job cf5s's reviewer still fixed by hand (247 turns, 28.7 minutes), each now code or a field of the map."""

    def test_a_painted_input_flies_in_from_a_clear_place_not_off_its_painted_copy(self):
        z = {"at": {"ADP": [80, 70], "Pᵢ": [86, 74], "CF₁ ka sir": [70, 40]}, "painted": ["ADP", "Pᵢ"],
             "clear": [[60, 20], [92, 30]]}
        s, _ = written([{"n": 1, "duniya": "Z", "kriya": "judna", "cheezein": ["ADP", "Pᵢ", "ATP"],
                         "badlaav": "sirf ATP bana"}], {"Z": z})
        self.assertEqual([i["from"] for i in s[0]["reacts"][0]["inputs"]], [[60.0, 20.0], [92.0, 30.0]])

    def test_a_bubble_speaks_in_the_voice_the_map_gives_its_face(self):
        hall = {"at": {"log": [50, 60]}, "people": [{"face": [30, 30], "mouth": [30, 36], "voice": "woman"}]}
        s, _ = written([{"n": 1, "duniya": "H", "kaam": ["kahani"], "cheezein": ["log"],
                         "dekhna": "hall mein ek aurat bole 'Nahi!' (aawaaz ke saath)"}], {"H": hall},
                       texts={1: "Kuch logon ne kaha nahi."})
        self.assertEqual([v["who"] for v in s[0]["voices"]], ["woman"])

    def test_a_big_word_takes_the_maps_clear_place_when_the_middle_is_taken(self):
        m = {"at": {"ATP synthase": [50, 40]}, "clear": [[28, 22]]}
        s, _ = written([{"n": 1, "duniya": "M", "kaam": ["naya shabd"], "cheezein": ["ATP synthase"],
                         "dekhna": "ATP synthase par label 'ATP synthase'; bade shabd 'CHEMIOSMOTIC'"}], {"M": m},
                       texts={1: "Yeh ATP synthase hai, aur yeh hai chemiosmotic."})
        word = [w for w in s[0]["words"] if w["text"] == "CHEMIOSMOTIC"][0]
        self.assertEqual((word["x"], word["y"]), (28, 22))

    def test_a_flip_book_of_the_shots_states_carries_the_change_alone(self):
        atom = {"at": {"Hydrogen atom": [37, 51], "Electron": [45, 41]}}
        rows = [{"n": 1, "duniya": "H", "kriya": "aana-jaana", "cheezein": ["Hydrogen atom", "Electron"],
                 "raasta": "Electron → bahar", "dekhna": "electron nikal kar bahar jaaye"}]
        s, _ = written(rows, {"H": atom}, flips={"lines": {"S1|0": ["hatom-1.png", "hatom-2.png"]}})
        self.assertEqual([m["what"] for m in s[0]["moves"]], ["e-"])   # story frames (only heads move): the move stays
        film, _ = chhaya_film.write({"duniya": [{"naam": "H", "scale": "anu"}], "vastu_kosh": [],
                                     "lines": [dict({"kaam": [], "shape": "kram", "shabd": "", "badlaav": ""}, **rows[0])]},
                                    {"worlds": {"H": atom}}, [{"roman": "Electron bahar chala jaata hai."}],
                                    flips={"lines": {"S1|0": ["hatom-1.png", "hatom-2.png"]}},
                                    states={"S1": ["hatom-1", "hatom-2"]})
        self.assertEqual(film["shots"][0]["sentences"][0]["moves"], [])          # frames of its states: no kit copy

    def test_no_smoke_before_the_line_that_lights_it(self):
        room = {"at": {"agarbatti": [16, 52]}, "boxes": {"dhuan": [12, 20, 20, 50], "poora kamra": [10, 10, 90, 80]}}
        rows = [{"n": 1, "duniya": "K", "kriya": "failna", "cheezein": ["Khushboo"], "dekhna": "khushboo faile"},
                {"n": 2, "duniya": "K", "kriya": "failna", "cheezein": ["Khushboo"], "dekhna": "agarbatti jale, khushboo faile"}]
        s, _ = written(rows, {"K": room}, duniya={"K": {"peeche_chalti": "agarbatti jalne ke baad khushboo failti rehti"}})
        self.assertEqual([[e["type"] for e in x["effects"]] for x in s], [["haze"], ["smoke", "haze"]])


class TheWordsKeepOffTheRoads(unittest.TestCase):
    """Job k3's look (11.6.3a L31 and L35, the film made with no review): L30's arrow words "zyada → kam" stood on the
    incense smell's road, and the smell hid under them for 1.6 s. A word stays off every road that moves under it while
    it is on the screen, and off the picture's faces and kit things."""

    @staticmethod
    def _shot(*sentences, place="Kamra"):
        rows = []
        for s in sentences:
            rows.append({"moves": [], "sketch": [], "unsketch": [], "reacts": [], **s})
        return [{"id": "S1", "place": place, "sentences": rows}]

    def test_the_arrows_words_go_to_its_other_side_when_a_later_road_runs_under_them(self):
        shots = self._shot(
            {"sketch": [{"id": "teer1", "kind": "arrow", "points": [[22, 42], [66, 38]], "text": ""},
                        {"id": "teer1", "kind": "text", "points": [[44, 35.5]], "text": "zyada → kam"}]},
            {"moves": [{"what": "dot", "points": [[16, 44], [84, 18]], "loop": False}]})
        moved = chhaya_film.keep_words_off_roads(shots)
        self.assertEqual(moved, [("teer1", [44, 35.5], [44.0, 44.5])])
        self.assertEqual(shots[0]["sentences"][0]["sketch"][1]["points"], [[44.0, 44.5]])

    def test_a_word_faded_before_the_road_comes_stays_and_a_kit_thing_is_never_covered(self):
        faded = self._shot(
            {"sketch": [{"id": "w1", "kind": "text", "points": [[44, 35.5]], "text": "kam"}]},
            {"unsketch": [{"id": "w1", "how": "fade"}]},
            {"moves": [{"what": "dot", "points": [[16, 44], [84, 18]]}]})
        self.assertEqual(chhaya_film.keep_words_off_roads(faded), [])
        boxed = self._shot(
            {"sketch": [{"id": "w1", "kind": "text", "points": [[50, 50]], "text": "CHEMI"}],
             "moves": [{"what": "H+", "points": [[50, 30], [50, 70]]}]})
        # the road runs straight down through every place above and below: no clear place, the word stays
        self.assertEqual(chhaya_film.keep_words_off_roads(boxed), [])
        side = self._shot(
            {"sketch": [{"id": "w1", "kind": "text", "points": [[50, 50]], "text": "CHEMI"}],
             "moves": [{"what": "H+", "points": [[30, 50], [70, 50]]}]})
        moved = chhaya_film.keep_words_off_roads(side, lambda shot: [(50, 57)])
        self.assertEqual(moved, [("w1", [50, 50], [50.0, 43.0])])          # not down onto the kit thing at y 57


class TheKSixVerbs(unittest.TestCase):
    """Kadam 7 (Navin, 8 December 2026: "in kaamo ko code mein ek ek baar sabke liye bana do"): what 11.6.3b's chhaya
    asked and code had no hand for, on job k6's own inputs (the review off): filling, counting, places in order, a water
    level rising, the road never taken, the line's subject big, and a line's marks faded after it."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k6.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        cls.film, cls.report = chhaya_film.write(cls.d["chhaya"], cls.d["maps"], cls.d["lines"], flips=cls.d["flips"],
                                                 states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]

    def line(self, n):
        return self.lines[n - 1]

    def test_h_plus_gathers_inside_and_stays(self):
        lumen = self.d["maps"]["worlds"]["Balti mein gubbara"]["at"]["Lumen"]
        came = [m for m in self.line(7)["moves"] if m["what"] == "H+" and m.get("stay")]
        self.assertGreaterEqual(len(came), 4)
        for m in came:
            end = m["points"][-1]
            self.assertLess(math.hypot(end[0] - lumen[0], end[1] - lumen[1]), 11)      # inside, a little below its name

    def test_a_counter_becomes_beads_one_group_a_step(self):
        self.assertEqual([g["n"] for g in self.line(31)["count"]["groups"]], [4])          # "lumen counter 0 → 4"
        self.assertEqual([g["n"] for g in self.line(37)["count"]["groups"]], [4, 4, 4])    # "4 → 8 → 12"

    def test_three_places_numbered_and_kept_for_the_shot(self):
        rings = [x for x in self.line(22)["sketch"] if x["id"].startswith("jagah22-") and x["kind"] == "ring"]
        numbers = [x["text"] for x in self.line(22)["sketch"] if x["id"].startswith("jagah22-") and x["kind"] == "text"]
        self.assertEqual((len(rings), numbers), (3, ["1", "2", "3"]))
        gone = {u["id"] for n in range(23, 27) for u in self.line(n)["unsketch"]}
        self.assertFalse({x["id"] for x in self.line(22)["sketch"]} & gone)

    def test_the_dams_level_rises_on_the_lake_side_of_the_wall(self):
        level = [e for e in self.line(38)["effects"] if e["type"] == "level"]
        self.assertEqual(len(level), 1)
        self.assertLess(level[0]["x1"], self.d["maps"]["worlds"]["Baandh"]["at"]["Baandh ki deewaar"][0])
        self.assertLess(level[0]["y0"], level[0]["y1"])

    def test_the_level_climbs_from_its_word_to_the_lines_end(self):
        # the rehearsal of 11.6.3b, L38: the band climbed in the line's first 3.6 s, before "level ... chadh gaya"
        level = [e for e in self.line(38)["effects"] if e["type"] == "level"][0]
        self.assertEqual(level["on"], "level")
        text = self.line(38)["roman"]
        timed = studio_film.effect_times([level], text, 6.3)[0]
        self.assertNotIn("on", timed)
        self.assertGreater(timed["delay"], 2.0)
        self.assertAlmostEqual(timed["delay"] + timed["ms"] / 1000, 6.0, delta=0.05)
        self.assertEqual(studio_film.effect_times([{"type": "rise"}], text, 6.3), [{"type": "rise"}])
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("lv.style.animationDuration=f.ms+'ms'", page)

    def test_the_road_never_taken_is_crossed_and_no_other_arrow_goes(self):
        s = self.line(39)
        road = [x for x in s["sketch"] if x["kind"] == "arrow" and x["id"].startswith("nahiraah")]
        self.assertEqual(len(road), 1)
        self.assertTrue(any(x["kind"] == "icon" and x.get("icon") == "x" for x in s["sketch"]))
        self.assertNotIn("teer29", {u["id"] for u in s["unsketch"]})

    def test_what_breaks_does_not_go(self):
        self.assertEqual({m["what"] for m in self.line(30)["moves"]}, {"H+"})               # not the water molecule

    def test_the_subject_is_big_enough_to_see(self):
        s = self.line(23)
        self.assertEqual([r["size"] for r in s["reacts"]], [2.4])
        self.assertEqual(s["zoom"]["scale"], 1.6)
        self.assertGreaterEqual(min(m["size"] for m in self.line(24)["moves"] if not m.get("loop")), 2.0)

    def test_a_lines_marks_go_with_it(self):
        self.assertIn("chamak16", {u["id"] for u in self.line(17)["unsketch"]})
        self.assertIn("likh20-jagaana", {u["id"] for u in self.line(21)["unsketch"]})      # JAGAANA left with the electron

    def test_two_big_words_of_one_line_stand_apart(self):
        # the rehearsal of 11.6.3b, L11: INTER and SPACE were put on one spot
        shown = [w for w in self.line(11)["words"] if w["do"] == "show"]
        self.assertEqual([w["text"] for w in shown], ["INTER", "SPACE"])
        a, b = shown
        self.assertTrue(abs(a["x"] - b["x"]) > 18 or abs(a["y"] - b["y"]) >= 9, shown)

    def test_a_big_word_takes_the_place_of_an_older_written_word(self):
        # L10: INTERMEMBRANE SPACE came over L9's "bahar wali", which had had its line; since job k13 "bahar wali" stands
        # on the outer membrane's outer side, so the big word either takes its place or stands clear of it
        old = next(x for x in self.line(9)["sketch"] if x["id"] == "likh9-0")["points"][0]
        big = next(w for w in self.line(10)["words"] if w["text"] == "INTERMEMBRANE SPACE")
        gone = "likh9-0" in {u["id"] for u in self.line(10)["unsketch"]}
        self.assertTrue(gone or abs(old[0] - big["x"]) > 18 or abs(old[1] - big["y"]) > 8, (old, big))

    def test_a_name_keeps_off_the_roads_under_it(self):
        # L30: "Lumen" stood on the road of the H⁺ going into the lumen
        for shot in self.film["shots"]:
            rows = shot["sentences"]
            for i, s in enumerate(rows):
                for pin in s["pins"]:
                    if pin["label"].lower() != "lumen":
                        continue
                    half = 0.65 * len(pin["label"]) + 1.5
                    box = (pin["x"] - half, pin["y"] - 3.5, pin["x"] + half, pin["y"] + 3.5)
                    for later in rows[i:]:
                        for m in later["moves"]:
                            if not m.get("loop"):
                                self.assertFalse(chhaya_film._crosses(m["points"], box, False), (pin, m["points"]))


class TheKSevenFixes(unittest.TestCase):
    """Kadam 8 (Navin, 9 December 2026, on job k7: 3 of 10, "outer membrane inner membrane ka theek se na pata hona",
    "white akshar ke bharose", "electron ka flow"): on job k7's own inputs with the eyes' areas of its pictures."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "k7.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        cls.film, _ = chhaya_film.write(cls.d["chhaya"], cls.d["maps"], cls.d["lines"], flips=cls.d["flips"],
                                        states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]

    def line(self, n):
        return self.lines[n - 1]

    def area(self, world, name):
        return self.d["maps"]["worlds"][world]["areas"][name]["poly"]

    def test_the_running_flow_pauses_where_the_line_is_about_something_else(self):
        hushed = {n for n in range(1, 41) if self.line(n).get("hush")}
        self.assertLessEqual({9, 10, 11, 12, 13, 16, 17, 19, 20, 22, 23, 24, 25, 26}, hushed)
        self.assertNotIn(38, hushed)                         # the dam's line speaks of its water

    def test_h_plus_gather_inside_the_thin_band_and_the_camera_goes_close(self):
        band = self.area("Mitochondria (cutaway)", "Intermembrane space")
        ends = [m["points"][-1] for m in self.line(13)["moves"] if m["what"] == "H+"]
        self.assertGreaterEqual(len(ends), 4)
        self.assertTrue(all(chhaya_film.in_poly(band, p) for p in ends), ends)
        self.assertGreaterEqual(self.line(13)["zoom"]["scale"], 1.6)

    def test_light_falls_onto_the_reaction_centre_and_the_electron_jumps_up(self):
        light = [m["points"] for m in self.line(18)["moves"] if m["what"] == "light"]
        jump = [m["points"] for m in self.line(18)["moves"] if m["what"] == "e-"]
        self.assertTrue(light and light[0][0][1] < light[0][-1][1])
        self.assertTrue(jump and jump[0][0][1] > jump[0][-1][1])

    def test_water_split_inside_the_lumen_and_its_parts_go(self):
        lumen = self.area("Thylakoid (Figure 11.7)", "Lumen")
        r = self.line(23)["reacts"][0]
        self.assertTrue(chhaya_film.in_poly(lumen, r["at"]))
        self.assertTrue(all(chhaya_film.in_poly(lumen, o["to"]) for o in r["outputs"]))
        self.assertGreater(r["leave"], 0)

    def test_the_arrow_points_into_the_lumen(self):
        lumen = self.area("PS II ka paani wala hissa", "Lumen")
        arrow = [x["points"] for x in self.line(29)["sketch"] if x["kind"] == "arrow"][0]
        self.assertTrue(chhaya_film.in_poly(lumen, arrow[-1]))

    def test_a_named_space_and_a_skin_light_as_wholes(self):
        self.assertTrue(any(x["kind"] == "area" for x in self.line(10)["sketch"]))
        band = self.area("Mitochondria (cutaway)", "Intermembrane space")
        # since Claude's demo v2 (9 December 2026) the big word names the band from inside it, and the small name of the
        # same space is not written twice on that line
        big = [x["points"][0] for x in self.line(10)["sketch"] if x.get("text") == "INTERMEMBRANE SPACE"]
        self.assertTrue(big and chhaya_film.in_poly(band, big[0]), big)
        self.assertNotIn("Intermembrane space", [p["label"] for p in self.line(10)["pins"]])
        self.assertEqual({x["style"] for x in self.line(5)["sketch"] if x["kind"] == "area"}, {"gold", "chalk"})
        self.assertIn("area10", {u["id"] for u in self.line(11)["unsketch"]})        # it fades after its line

    def test_what_shines_is_what_the_dekhna_names_and_h_plus_gather_in_the_balloon(self):
        # the rehearsal of kadam 8: L2 lit the chloroplast's envelope; L7 gathered half the H⁺ in the water round the knot
        lit = [x["points"] for x in self.line(2)["sketch"] if x["kind"] == "area"]
        self.assertEqual(lit, [self.area("Chloroplast", "Thylakoid membrane")])
        self.assertNotIn("sparkle", {x["kind"] for x in self.line(2)["sketch"]})
        lumen = self.area("Balti mein gubbara", "Lumen")
        ends = [m["points"][-1] for m in self.line(7)["moves"] if m["what"] == "H+"]
        self.assertGreaterEqual(len(ends), 4)
        self.assertTrue(all(chhaya_film.in_poly(lumen, q) for q in ends), ends)

    def test_sounds_come_from_what_happens(self):
        self.assertNotIn("water", {x["kind"] for x in self.line(22)["sounds"]})
        self.assertNotIn("murmur", {x["kind"] for x in self.line(1)["sounds"]})

    def test_points_inside_an_outline(self):
        box = [[10, 10], [30, 10], [30, 14], [10, 14]]                              # a thin band
        got = chhaya_film.spots_in(box, 4, near=[12, 12])
        self.assertEqual(len(got), 4)
        self.assertTrue(all(chhaya_film.in_poly(box, p) for p in got))
        self.assertEqual(chhaya_film.into(box, [20, 40])[1] < 14, True)


class SeenOnTheFrames(unittest.TestCase):
    """What looking at 12.6's frames found and no check had (24 December 2026): each road carries its own thing, a place
    stays in its place, and a word stands once."""
    KOSH = [{"naam": "Starch", "scale": "anu", "smiles": "OCC1OC(OC2C(CO)OC(O)C(O)C2O)C(O)C(O)C1O"},
            {"naam": "Fat molecule", "scale": "anu", "smiles": "CCCCCCCC(=O)OCC(OC(=O)CCCCCCC)COC(=O)CCCCCCC"},
            {"naam": "Protein", "scale": "anu", "smiles": "CC(N)C(=O)NCC(=O)O"}, {"naam": "Alanine", "scale": "anu", "smiles": "CC(N)C(=O)O"},
            {"naam": "Pyruvic acid", "scale": "anu", "smiles": "CC(=O)C(=O)O"}, {"naam": "Glycerol", "scale": "anu", "smiles": "OCC(O)CO"},
            {"naam": "Fatty acid", "scale": "anu", "smiles": "CCCCCCCCCCCCCCCC(=O)O"},
            {"naam": "Mendhak", "scale": "roz"}, {"naam": "Krebs' cycle", "scale": "abstract"}]

    def goes(self, places, says="Dekho yeh hota hai.", **row):
        s, report = written([dict({"n": 1, "duniya": "W", "kriya": "aana-jaana", "says": says}, **row)], {"W": {"at": places}}, vastu=self.KOSH)
        return [m["what"] for m in s[0].get("moves") or [] if not m.get("loop")], s[0], report

    def test_three_stores_send_their_own_thing(self):
        # 12.6a, line 14: a starch came out of the fats and out of the proteins too
        got, _, _ = self.goes({"carbohydrates": [49, 21], "fats": [22, 23], "proteins": [77, 24], "Starch": [49, 42], "Fat molecule": [22, 44],
                               "Protein": [77, 46], "raasta": [50, 60]}, cheezein=["Starch", "Fat molecule", "Protein"],
                              raasta="carbohydrates → raasta; fats → raasta; proteins → raasta")
        self.assertEqual(got, ["Starch", "Fat molecule", "Protein"])

    def test_who_boards_is_read_from_the_road(self):
        got, _, _ = self.goes({"platform": [41, 62], "PGAL station": [26, 46], "acetyl CoA station": [57, 46], "Glycerol": [26, 61], "Fatty acid": [57, 61]},
                              cheezein=["Glycerol", "Fatty acid"],
                              raasta="platform → PGAL station (glycerol); platform → acetyl CoA station (fatty acids)")
        self.assertEqual(got, ["Glycerol", "Fatty acid"])

    def test_the_end_of_a_road_does_not_travel_it(self):
        # 12.6f, line 21: pyruvic acid went down the amino acids' road, for "acid"
        got, _, _ = self.goes({"Proteins": [75, 11], "Amino acids": [75, 22], "Pyruvic acid": [50, 58], "Alanine": [81, 22]},
                              cheezein=["Alanine", "Pyruvic acid"], raasta="Proteins → Amino acids → Pyruvic acid",
                              dekhna="amino acid (alanine) ka chinh neeche utar kar Pyruvic acid ke dabbe se mile")
        self.assertEqual(got, ["Alanine"])

    def test_no_golden_drop_for_a_molecule_or_a_frog(self):
        got, _, _ = self.goes({"platform": [42, 80], "pyruvic acid station": [45, 61], "sawaari": [12, 80]}, cheezein=["sawaari"],
                              raasta="platform → pyruvic acid station (alanine)")
        self.assertEqual(got, ["pyruvate"])                                   # what the skeleton is when it boards
        got, s, report = self.goes({"paani": [24, 50], "kinaara": [78, 50], "Mendhak": [49, 60]}, cheezein=["Mendhak"], raasta="paani → kinaara")
        self.assertEqual(got, [])
        self.assertTrue([x for x in s["sketch"] if x["id"] == "raah1"])
        self.assertTrue(any("Mendhak" in g for g in report["gaps"]))

    def test_what_flows_is_what_the_world_says_moves(self):
        def flow(moves, what="drop"):
            chhaya = {"duniya": [{"naam": "Railway line", "peeche_chalti": moves}], "vastu_kosh": self.KOSH + [{"naam": "Carbon atom", "scale": "kan"}], "lines": []}
            return chhaya_film.Writer(chhaya, {"worlds": {"Railway line": {"at": {}, "flow": {"what": what, "points": [[1, 1], [9, 9]]}}}}, []).worlds["railway line"]["flow"]["what"]
        self.assertIn(flow("gaadi line par chalti rahe, dibbon mein carbon ki sawaari baithi rahe"), ("Carbon atom", "C"))
        self.assertEqual(flow("moosal ghoomta rahe, tel ki dhaar girti rahe"), "drop")
        self.assertEqual(flow("patti chalti rahe aur maal badhta rahe"), "dot")

    def test_an_analogy_card_ends_where_a_phrase_ends(self):
        short = chhaya_film.short_side
        self.assertEqual(short("mendhak jo dono jagah jeeta hai", 3, last=True), "mendhak")
        self.assertEqual(short("amphibolic raasta jo dono kaam karta hai", 4), "amphibolic raasta")
        self.assertEqual(short("deewaar ke peeche upar ka paani", 3, last=True), "upar ka paani")
        self.assertEqual(short("das enzyme (1 hexokinase, 2 isomerase)", 4), "das enzyme")

    def test_the_same_big_word_stands_once(self):
        shot = {"sentences": [{"roman": "Protein ke saath -ase laga hai.", "words": [{"text": "PROTE", "do": "show"}, {"text": "-ASE", "do": "show"},
                                                                                    {"text": "-ASE", "do": "show"}], "sketch": []}]}
        chhaya_film.Writer.shown_once(shot)
        self.assertEqual([w["text"] for w in shot["sentences"][0]["words"]], ["PROTE", "-ASE"])

    def test_a_note_on_empty_ground_goes_and_a_name_stays(self):
        def shot(text):
            return {"sentences": [{"roman": "Beech ke kai kadam yahan chhupe hain.", "words": [], "sketch": [
                {"id": "teer1", "kind": "text", "text": text, "points": [[33, 36]]}]}] + [{"roman": f"Baat {k}.", "words": [], "sketch": []} for k in range(9)]}
        a, b = shot("kai kadam chhupe"), shot("= stroma")
        for x in (a, b):
            chhaya_film.Writer.shown_once(x)
        self.assertEqual([k for k, x in enumerate(a["sentences"]) if x.get("unsketch")], [7])
        self.assertFalse([x for x in b["sentences"] if x.get("unsketch")])



class AnArrowThatGoesItself(unittest.TestCase):
    """"Chakkar ka teer" was a thing BIE could not move (nine lines of the forms there are, 31 December 2026): the arrow is what goes. Our own round: the sea, a cloud, a hill and a river."""
    ROWS = [("samudra → badal → pahaad → nadi → samudra", ["Paani"]), ("samudra → samudra", ["Chakkar ka teer"]), ("badal → pahaad", ["Baarish ka teer"]), ("gaon → gaon", ["Chakkar ka teer"])]
    AT = {"samudra": [20, 70], "badal": [30, 20], "pahaad": [75, 25], "nadi": [70, 70], "gaon": [50, 45]}

    def lines(self, rows=None):
        rows = rows or self.ROWS
        form = {"film": "f", "vastu_kosh": [], "duniya": [{"naam": "Ghaati", "scale": "roz", "jagahen": list(self.AT)}],
                "lines": [{"n": n, "kaam": ["dava"], "shape": "kram", "duniya": "Ghaati", "cheezein": things, "kriya": "aana-jaana", "shabd": "ghoomta", "raasta": way, "badlaav": "", "dekhna": "teer raasta chale"} for n, (way, things) in enumerate(rows, 1)]}
        w = chhaya_film.Writer(form, {"worlds": {"Ghaati": {"picture": "p", "type": "cutaway", "at": self.AT, "clear": [[50, 8]]}}}, [{"roman": "Yeh chakkar aise hi ghoomta rehta hai."}] * len(rows))
        return [s for sh in w.shots() for s in sh["sentences"]], w.gaps

    def test_a_road_is_drawn_and_a_round_goes_through_its_stations(self):
        said, gaps = self.lines()
        teer = lambda k: [x for x in said[k].get("sketch") or [] if x["kind"] == "arrow"]
        ring = teer(1)
        self.assertEqual([x["points"][0] for x in ring], [[20, 70], [30, 20], [75, 25], [70, 70]])              # from the sea round to the sea, by the road that line 1 leads through
        self.assertEqual(ring[-1]["points"][-1], [20, 70])
        mid = [48.75, 46.25]
        for x in ring:                                                                                        # it bows outwards: a round is seen
            a, m, b = x["points"]
            far = lambda p: ((p[0] - mid[0]) ** 2 + (p[1] - mid[1]) ** 2) ** .5
            self.assertGreater(far(m), far([(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]))
        self.assertEqual([x["points"] for x in teer(2)], [[[30, 20], [75, 25]]])                               # and a road that does not come back is straight
        self.assertEqual({x["on"] for x in ring}, {"ghoomta"})
        self.assertFalse([g for g in gaps if g.startswith(("line 2:", "line 3:"))])
        self.assertTrue([g for g in gaps if g.startswith("line 4:")])                                          # nobody has said how it goes round the village: that is told, and nothing is made up


if __name__ == "__main__":
    unittest.main()


class TheCfFiveTReview(unittest.TestCase):
    """What job cf5t's reviewer fixed by hand in code's form of 11.6.3a (7 December 2026), each now a rule of code, so
    the form answers the imtihaan's questions without a review (padav 5, bie/brain/imtihaan_sawaal/cf5t.json)."""
    Z = {"at": {"Electron": [17, 60], "P700": [52, 58], "PS I": [52, 63], "kadi": [[23, 18], [31, 33], [40, 46]],
                "ATP": [70, 44], "NADP⁺": [86, 20], "NADPH": [88, 36], "ADP": [86, 69]},
         "paths": {"gol": [[52, 63], [62, 24], [23, 18], [52, 58]]}}

    def test_a_made_thing_stays_for_the_lines_that_point_at_it_but_not_past_its_remaking(self):
        rows = [{"n": 1, "duniya": "Z", "kriya": "judna", "kaam": ["yaad"], "cheezein": ["ATP"], "badlaav": "sirf ATP bana"},
                {"n": 2, "duniya": "Z", "cheezein": ["ATP", "ADP"]},
                {"n": 3, "duniya": "Z", "kriya": "judna", "cheezein": ["ATP"], "badlaav": "sirf ATP bana"},
                {"n": 4, "duniya": "Z", "kriya": "judna", "cheezein": ["ATP"], "badlaav": "sirf ATP bana"}]
        s, _ = written(rows, {"Z": self.Z})
        self.assertEqual(s[0]["reacts"][0]["leave"], 0)        # line 2 points at it
        self.assertEqual(s[2]["reacts"][0]["leave"], 2.0)      # line 4 makes it again

    def test_one_of_a_thing_the_picture_shows_many_of_goes_big(self):
        m = {"at": {"neeche": [44, 80], "upar": [80, 40]}, "flow": {"what": "H+", "points": [[6, 80], [46, 73]]}}
        s, _ = written([{"n": 1, "duniya": "M", "kriya": "aana-jaana", "cheezein": ["H⁺"], "raasta": "neeche → upar",
                         "dekhna": "ek H⁺ membrane ke aar-paar jaaye"}], {"M": m})
        self.assertEqual([(x["what"], x["size"]) for x in s[0]["moves"] if not x["loop"]], [("H+", 2)])

    def test_a_kit_thing_the_picture_does_not_paint_comes_up_to_shine(self):
        m = {"at": {"H⁺": [30, 77]}}
        s, _ = written([{"n": 1, "duniya": "M", "kriya": "chamakna", "cheezein": ["H⁺"], "shabd": "H⁺",
                         "dekhna": "membrane ke paas ek H⁺ chamke"}], {"M": m}, texts={1: "Is H⁺ ko pehchano."})
        self.assertEqual([(x["what"], x["size"], x["points"][-1]) for x in s[0]["moves"]], [("H+", 2.2, [30.0, 77.0])])
        self.assertEqual([(x["kind"], x["points"][0]) for x in s[0]["sketch"]], [("ring", [30.0, 77.0])])

    def test_the_place_the_words_say_shines_gets_the_sparkle(self):
        adp = {"at": {"ADP": [40, 48], "Pᵢ": [87, 27], "ADP ki khaali jagah": [72.5, 51]}, "painted": ["ADP", "Pᵢ"]}
        s, _ = written([{"n": 1, "duniya": "A", "kriya": "aana-jaana", "kaam": ["sawaal"], "cheezein": ["ADP", "Pᵢ"],
                         "raasta": "Pᵢ → ADP ki khaali jagah → wapas",
                         "dekhna": "Pᵢ khaali jagah ki taraf badhe aur wapas uchhal jaaye; khaali jagah chamke"}], {"A": adp})
        self.assertEqual([x["points"][0] for x in s[0]["sketch"] if x["kind"] == "sparkle"], [[72.5, 51.0]])
        self.assertEqual([x["size"] for x in s[0]["moves"]], [2])             # the kit Pᵢ beside the painted one

    def test_a_line_with_nothing_happening_rings_what_is_left(self):
        h = {"at": {"Hydrogen atom": [37, 50], "proton (beech)": [37, 51]}}
        s, _ = written([{"n": 1, "duniya": "H", "kriya": "bas dikhana", "cheezein": ["Hydrogen atom"],
                         "badlaav": "hydrogen atom ab akela proton"}], {"H": h},
                       texts={1: "Hydrogen ke atom se electron nikal jaaye to bas ek akela proton bachta hai."})
        self.assertEqual([(x["kind"], x["points"][0], x["on"]) for x in s[0]["sketch"]], [("ring", [37.0, 51.0], "proton")])

    def test_one_wrong_idea_at_a_time_and_its_break_is_crossed_on_it(self):
        seedhi = {"at": {"Electron": [11, 16], "ADP": [83, 75], "kadi ka ooncha sira": [11, 31], "kadi ka neecha sira": [65, 66]}}
        rows = [{"n": 1, "duniya": "S", "kaam": ["ishaara"], "cheezein": ["Electron", "ADP"],
                 "dekhna": "electron se ADP tak halka 'soch' wala teer ubhre"},
                {"n": 2, "duniya": "S", "kaam": ["galatfahmi"], "kriya": "aana-jaana", "cheezein": ["Electron", "ADP"],
                 "raasta": "kadi ka ooncha sira → kadi ka neecha sira → ADP (soch mein)",
                 "dekhna": "halki soch style mein: electron seedhi par neeche utre"},
                {"n": 3, "duniya": "S", "kaam": ["galatfahmi"], "kriya": "tootna", "cheezein": ["Electron", "ADP"],
                 "shabd": "nahi", "badlaav": "electron se ADP wala teer toota",
                 "dekhna": "electron se ADP wala teer 'nahi' par laal ✕ se toote"}]
        s, _ = written(rows, {"S": seedhi}, texts={1: "Ek purani galatfahmi.", 2: "Electron neeche utarta hai.",
                                                   3: "Par aisa nahi hai."})
        self.assertFalse([x for x in s[1]["sketch"] if x["kind"] == "steps"])
        self.assertEqual([u["id"] for u in s[2]["unsketch"]], ["teer1"])
        self.assertEqual([(x["kind"], x["points"][0]) for x in s[2]["sketch"]], [("icon", [47.0, 45.5])])

    def test_a_never_touch_cross_sits_between_the_road_and_the_thing(self):
        s, _ = written([{"n": 1, "duniya": "Z", "kaam": ["daava"], "kriya": "aana-jaana", "cheezein": ["Electron", "ADP"],
                         "raasta": "gol", "dekhna": "electron ADP ke paas se guzre, chhue nahi; electron aur ADP ke beech "
                                                    "'kabhi nahi' par ✕"}], {"Z": self.Z},
                       texts={1: "Electron ne ADP ko kabhi nahi chhua."})
        icon = [x for x in s[0]["sketch"] if x["kind"] == "icon"][0]
        self.assertEqual(icon["points"], [[69.0, 66.0]])                       # between (52, 63) and ADP (86, 69)
        self.assertIn("kabhi nahi", [x["text"] for x in s[0]["sketch"]])

    def test_a_cross_on_a_small_mark_draws_the_mark_in_clear_space(self):
        k = {"at": {"Khushboo": [48, 24]}, "clear": [[45, 20], [45, 62]]}
        s, _ = written([{"n": 1, "duniya": "K", "kaam": ["daava"], "kriya": "bas dikhana", "cheezein": ["Khushboo"],
                         "shabd": "dhakke", "dekhna": "koi pankha nahi, phir bhi khushboo faile; pankhe ke chhote nishaan par ✕"}],
                       {"K": k}, texts={1: "Khushboo ko kisi dhakke ki zaroorat nahi."})
        self.assertEqual([(x.get("icon"), x["points"][0]) for x in s[0]["sketch"]], [("wind", [45.0, 62.0]), ("x", [45.0, 62.0])])

    def test_a_magnifier_searches_where_it_is_told_and_rises_between_the_faces_then_fades(self):
        lab = {"at": {"Purane vaigyanik": [51, 58], "Beech wala molecule": [51.5, 21], "lambi mez": [50, 82]},
               "people": [{"face": [32.5, 44]}, {"face": [51, 43]}, {"face": [72, 45]}]}
        rows = [{"n": 1, "duniya": "L", "kaam": ["kahani"], "kriya": "dhoondhna", "shabd": "dhoondhte",
                 "cheezein": ["Purane vaigyanik", "Beech wala molecule"], "dekhna": "magnifier mez par ghoome"},
                {"n": 2, "duniya": "L", "kaam": ["kahani"], "shabd": "mila", "cheezein": ["Beech wala molecule"]}]
        s, _ = written(rows, {"L": lab}, vastu=[{"naam": "Purane vaigyanik", "hilte_hisse": "sir hilaayein"}],
                       texts={1: "Woh dhoondhte rahe.", 2: "Kuch mila hi nahi."})
        self.assertEqual(s[0]["sketch"][0]["points"], [[36.0, 82.0], [62.0, 82.0], [62.0, 26.0], [51.5, 21.0]])
        self.assertEqual(s[1]["unsketch"], [{"id": "lens1", "how": "fade", "on": "mila"}])

    def test_what_lies_inside_is_seen_through_the_lens(self):
        """Film b of 11.7.2 in rehearsal (31 December 2026): "andar RuBisCO bhare dikhen", and the lens that went over the leaf was empty. NIYAM TG-128."""
        leaf = {"at": {"patti": [50, 68], "hawa": [20, 12]}}
        row = {"n": 1, "duniya": "P", "kaam": ["daava"], "kriya": "dhoondhna", "shabd": "har hari patti", "cheezein": ["Gulkand", "Patti"], "dekhna": "magnifier patti par ghoome, andar Gulkand bhare dikhen"}
        see = lambda **v: written([row], {"P": leaf}, vastu=[{"naam": "Gulkand", "rang": "gehra hara", **v}], texts={1: "Gulkand har hari patti mein bhara hota hai."})[0][0]["sketch"][0]
        self.assertTrue(see(asli_shakal="bada protein, beech mein jeb")["andar"]["tasveer"].startswith("data:image/png"))
        self.assertNotIn("andar", see(asli_shakal="meetha murabba"))      # no picture of it is BIE's own: the lens stays clear
        said = dict(row, dekhna="magnifier patti par ghoome")
        got = written([said], {"P": leaf}, vastu=[{"naam": "Gulkand", "rang": "hara", "asli_shakal": "bada protein"}], texts={1: "Gulkand har hari patti mein bhara hota hai."})[0][0]["sketch"][0]
        self.assertNotIn("andar", got)

    def test_the_writers_words_after_a_colon_are_words_too(self):
        """Seven labels of 11.7.2's five films ("label: Chemistry Nobel · 1961; ...") were on no picture. NIYAM TG-129."""
        said = lambda t: [(q["text"], q["kind"]) for q in chhaya_film.quoted(t)]
        self.assertEqual(said("label: dharti par sabse zyada protein; magnifier patti par ghoome"), [("dharti par sabse zyada protein", "label")])
        self.assertEqual(said("dono par label: C₃, C₄; neeche khaali moti"), [("C₃", "label"), ("C₄", "label")])
        self.assertEqual(said("label: Stroma halka hile"), [])       # what is to be done is no word to be written
        self.assertEqual(said("bade shabd: MOST CRUCIAL"), [("MOST CRUCIAL", "bade shabd")])
        self.assertEqual(said('card "10 : 1"; label "H⁺"'), [("10 : 1", "card"), ("H⁺", "label")])
        roof = {"at": {"chhat": [40, 30]}}
        s, _ = written([{"n": 1, "duniya": "C", "kaam": ["daava"], "cheezein": ["chhat"], "shabd": "chhat", "dekhna": "label: teen ki chhat; dhoop pade"}], {"C": roof}, texts={1: "Yeh teen ki chhat dhoop mein garam hoti hai."})
        self.assertIn("teen ki chhat", [p["label"] for p in s[0]["pins"]] + [x.get("text") for x in s[0]["sketch"]] + [w.get("text") for w in s[0]["words"]])

    def test_an_arrow_to_a_thing_the_picture_does_not_paint_writes_its_name(self):
        room = {"at": {"membrane": [31, 42], "ATP": [38, 20]}}
        s, _ = written([{"n": 1, "duniya": "R", "kaam": ["kahani"], "cheezein": ["ATP"], "shabd": "membrane",
                         "dekhna": "blackboard par membrane se ATP tak teer"}], {"R": room},
                       texts={1: "ATP ka banna ek membrane se juda hai."})
        self.assertEqual([(x["kind"], x.get("text"), x["style"]) for x in s[0]["sketch"]],
                         [("arrow", "", "gold"), ("text", "ATP", "chalk")])

    def test_an_arrow_already_on_the_picture_is_not_drawn_again_and_grains_drift(self):
        k = {"at": {"zyada": [22, 42], "kam": [66, 38], "baayein kona": [16, 44], "daayein kona": [84, 18]}}
        grains = [{"naam": "Khushboo", "asli_shakal": "dhuaan jaisi lehrein aur chhote kan"}]
        rows = [{"n": k_, "duniya": "K", "kaam": ["niyam"], "kriya": "failna", "cheezein": ["Khushboo"],
                 "raasta": "baayein kona → daayein kona", "dekhna": "kan zyada se kam ki taraf chalein, teer 'zyada → kam'"}
                for k_ in (1, 2)]
        s, _ = written(rows, {"K": k}, vastu=grains, texts={1: "Zyada se kam ki taraf.", 2: "Zyada se kam ki taraf."})
        self.assertEqual([x["kind"] for x in s[0]["sketch"]], ["arrow", "text"])
        self.assertEqual([x["kind"] for x in s[1]["sketch"]], [])
        self.assertEqual({m["what"] for m in s[1]["moves"]}, {"dot"})

    def test_a_waters_level_gets_its_line_and_two_levels_their_measure(self):
        d = {"at": {"deewaar ke peeche upar ka paani": [34, 31], "neeche ka paani": [72, 71]}}
        rows = [{"n": 1, "duniya": "D", "kriya": "bas dikhana", "dekhna": "deewaar ke peeche paani ooncha aur shaant"},
                {"n": 2, "duniya": "D", "kriya": "bas dikhana",
                 "dekhna": "paani ka level bahut neeche; dono levelon ke beech farq ki lakeer"}]
        s, _ = written(rows, {"D": d}, texts={1: "Paani ooncha ruka hota hai.", 2: "Paani bahut neeche hota hai."})
        self.assertEqual([(x["kind"], x["points"], x["on"]) for x in s[0]["sketch"]], [("line", [[4.0, 31.0], [64.0, 31.0]], "ooncha")])
        self.assertEqual([(x["kind"], x["on"]) for x in s[1]["sketch"]], [("line", "neeche"), ("measure", "bahut")])

    def test_the_two_sides_words_are_written_where_the_sides_are_once_a_shot(self):
        d = {"at": {"zyada wali taraf": [20, 40], "kam wali taraf": [76, 76]}}
        rows = [{"n": 1, "duniya": "D", "kaam": ["naya shabd"]}, {"n": 2, "duniya": "D"}]
        s, _ = written(rows, {"D": d}, texts={1: "Ek taraf zyada aur ek taraf kam.", 2: "Zyada aur kam phir."})
        self.assertEqual([(x["text"], x["points"][0], x["on"]) for x in s[0]["sketch"]],
                         [("zyada", [20.0, 32.0], "zyada"), ("kam", [76.0, 68.0], "kam")])
        self.assertEqual(s[1]["sketch"], [])

    def test_more_below_and_less_above_is_measured_not_sloped(self):
        m = {"at": {"zyada wali taraf": [25, 79], "kam wali taraf": [25, 25]}}
        s, _ = written([{"n": 1, "duniya": "M", "kaam": ["naya shabd"], "cheezein": ["H⁺"],
                         "dekhna": "neeche bahut H⁺, upar thode; un par dhalaan ki lakeer"}], {"M": m},
                       texts={1: "H⁺ ke is upar-neeche wale fark ko protons ki dhalaan kehte hain."})
        self.assertEqual([(x["kind"], x["points"]) for x in s[0]["sketch"] if x["kind"] != "text"],
                         [("measure", [[8.0, 80.0], [8.0, 22.0]])])

    def test_a_spoken_slope_is_drawn_from_the_high_side_down(self):
        p = {"at": {"zyada": [20, 16], "kam": [84, 74], "dhalaan": [50, 45]}}
        s, _ = written([{"n": 1, "duniya": "P", "cheezein": ["Pahaad"], "dekhna": "pahaad ki lambi dhalaan"}], {"P": p},
                       texts={1: "Gradient ka matlab hai dhalaan."})
        self.assertEqual([(x["kind"], x["points"], x["on"]) for x in s[0]["sketch"]],
                         [("line", [[20.0, 16.0], [84.0, 74.0]], "dhalaan")])

    def test_big_words_keep_off_a_face_and_a_mans_name_is_never_pinned(self):
        room = {"at": {"Peter Mitchell": [53, 50]}, "people": [{"face": [51, 22]}], "clear": [[76, 30], [38, 10]]}
        s, _ = written([{"n": 1, "duniya": "R", "kaam": ["naya shabd"], "cheezein": ["Peter Mitchell"],
                         "dekhna": "bade shabd 'CHEMIOSMOTIC HYPOTHESIS'"}],
                       {"R": dict(room, type="photo")}, vastu=[{"naam": "Peter Mitchell", "hilte_hisse": "sir ghoome"}],
                       texts={1: "Mitchell ke vichaar ko chemiosmotic hypothesis kehte hain."})
        self.assertEqual([(w["x"], w["y"]) for w in s[0]["words"]], [(38.8, 10)])
        self.assertEqual(s[0]["pins"], [])

    def test_a_tick_stands_by_what_it_judges_on_the_word_that_says_right(self):
        lab = {"at": {"ATP": [87, 53], "ADP": [62, 78], "Pᵢ": [66, 78]}, "people": [{"face": [42, 36]}]}
        s, _ = written([{"n": 1, "duniya": "J", "kaam": ["kahani"], "kriya": "judna", "cheezein": ["ATP"],
                         "badlaav": "ADP aur Pᵢ judkar ATP", "dekhna": "ATP bane aur ✓"}], {"J": lab},
                       texts={1: "Prayogon ne Mitchell ko sahi saabit kiya."})
        tick = [x for x in s[0]["sketch"] if x.get("icon") == "check"][0]
        self.assertEqual((tick["points"], tick["on"]), ([[79.0, 43.0]], "sahi"))

    def test_a_label_on_a_thing_is_written_by_it_not_pinned(self):
        h = {"at": {"proton (beech)": [37, 51], "H⁺": [37, 62]}}
        s, _ = written([{"n": 1, "duniya": "H", "kaam": ["naya shabd"], "cheezein": ["H⁺"],
                         "dekhna": "akele proton par label 'H⁺'"}], {"H": h}, texts={1: "Usi proton ko H⁺ likhte hain."})
        self.assertEqual(s[0]["pins"], [])
        self.assertEqual([(x["text"], x["points"][0]) for x in s[0]["sketch"] if x["kind"] == "text"], [("H⁺", [37.0, 62.0])])

    def test_a_forward_arrow_goes_to_the_emptier_side(self):
        s, _ = written([{"n": 1, "duniya": "Z", "kaam": ["ishaara"], "cheezein": ["ATP"],
                         "dekhna": "ATP ke nishaan se khaali jagah ki taraf teer, do shaakhein: 'kahan?' aur 'kaise?'"}],
                       {"Z": self.Z}, texts={1: "ATP kahan aur kaise banta hai."})
        self.assertTrue(all(p[0] >= 70 for x in s[0]["sketch"] for p in x["points"]))

    def test_a_thought_cloud_keeps_off_a_faint_part(self):
        lab = {"at": {"Purane vaigyanik": [51, 58]}, "people": [{"face": [51, 43]}],
               "parts": [{"id": "molecule", "name": "Beech wala molecule", "box": [42, 9, 57.5, 31]}]}
        s, _ = written([{"n": 1, "duniya": "L", "kaam": ["kahani"], "cheezein": ["Purane vaigyanik"],
                         "dekhna": "vaigyanik, unke upar soch ka badal: electron se ADP tak seedha teer"}], {"L": lab})
        cloud = [x for x in s[0]["sketch"] if x["kind"] == "cloud"][0]
        self.assertEqual(cloud["points"][:2], [[5.0, 3.0], [41.0, 17.0]])        # not clipped by the top (cf5s, L11)

    def test_what_a_hand_pushes_leaves_from_the_hand(self):
        k = {"at": {"daayein kona": [84, 18], "baayein kona": [16, 44]},
             "parts": [{"id": "haath", "name": "Haath", "box": [69.5, 51, 79, 61.5]}]}
        grains = [{"naam": "Khushboo", "asli_shakal": "chhote kan"}]
        s, _ = written([{"n": 1, "duniya": "K", "kaam": ["matlab"], "kriya": "aana-jaana", "cheezein": ["Haath", "Khushboo"],
                         "raasta": "daayein kona → baayein kona",
                         "dekhna": "haath zor laga kar khushboo ko wapas kone ki taraf dhakele"}], {"K": k}, vastu=grains)
        self.assertEqual([m["points"][0] for m in s[0]["moves"] if m["what"] == "dot"], [[74.2, 56.2]])


class TheCfFiveSImtihaan(unittest.TestCase):
    """cf5s's review asked as questions of today's code (padav 5): the rules its questions still found missing."""

    def test_a_pump_sounds_like_a_pump_and_an_electron_never_like_water(self):
        d = {"at": {"neeche ka paani": [72, 71], "upar ka paani": [34, 31]}}
        s, _ = written([{"n": 1, "duniya": "D", "kriya": "aana-jaana", "cheezein": ["Baandh ka paani"],
                         "raasta": "neeche ka paani → upar ka paani", "dekhna": "pump chale, paani upar chadhe"}], {"D": d},
                       texts={1: "Paani upar chadhana ho, toh pump chalana padta hai."})
        self.assertEqual([x["kind"] for x in s[0]["sounds"]], ["pump"])
        z = {"at": {"paani": [8, 73], "NADP⁺": [85, 20]}}
        s, _ = written([{"n": 1, "duniya": "Z", "kriya": "aana-jaana", "cheezein": ["Electron", "NADP⁺"],
                         "raasta": "paani → NADP⁺", "dekhna": "electron paani se NADP⁺ tak chale"}], {"Z": z})
        self.assertNotIn("water", [x["kind"] for x in s[0]["sounds"]])

    def test_a_flip_book_drop_leaves_from_its_part_and_a_pushed_thing_from_its_pusher(self):
        lab = {"at": {"Khatta ghol (pH 4)": [24, 74], "Kam khatta ghol (pH 8)": [54, 74]},
               "parts": [{"id": "tube", "name": "Thylakoid ki thailiyan", "box": [38, 58, 42, 82]}]}
        s, _ = written([{"n": 1, "duniya": "J", "kaam": ["kahani"], "kriya": "aana-jaana", "cheezein": ["Thylakoid ki thailiyan"],
                         "raasta": "khatta ghol (pH 4) → kam khatta ghol (pH 8)", "dekhna": "thailiyan ghol mein daali jaayein"}],
                       {"J": lab}, flips={"S1|0": ["a.png", "b.png"]})
        self.assertEqual(s[0]["moves"][0]["points"][:2], [[40.0, 70.0], [24.0, 74.0]])
        room = {"at": {"daayein kona": [90, 22], "baayein kona": [12, 60], "Haath": [72, 59]}}
        s, _ = written([{"n": 1, "duniya": "K", "kriya": "aana-jaana", "cheezein": ["Haath", "Khushboo"],
                         "raasta": "daayein kona → baayein kona", "dekhna": "haath khushboo ko kone ki taraf dhakele"}],
                       {"K": room}, vastu=[{"naam": "Khushboo", "asli_shakal": "chhote kan"}])
        self.assertEqual(s[0]["moves"][0]["points"][0], [72.0, 59.0])

    def test_grains_do_not_spread_before_their_source_is_lit(self):
        room = {"at": {"baayein kona": [12, 60], "daayein kona": [90, 22]}}
        rows = [{"n": k, "duniya": "K", "kriya": "failna", "cheezein": ["Khushboo"], "raasta": "baayein kona → daayein kona",
                 "dekhna": "kan failein" if k == 1 else "agarbatti jale, kan failein"} for k in (1, 2)]
        s, _ = written(rows, {"K": room}, vastu=[{"naam": "Khushboo", "asli_shakal": "chhote kan"}],
                       duniya={"K": {"peeche_chalti": "agarbatti jalne ke baad khushboo failti rehti"}},
                       texts={1: "Cheez apne aap failti hai.", 2: "Agarbatti jalao."})
        self.assertEqual([m["what"] for m in s[0]["moves"]], [])
        self.assertEqual({m["what"] for m in s[1]["moves"]}, {"dot"})

    def test_a_name_the_line_before_pinned_is_not_pinned_again(self):
        d = {"at": {"Baandh ki deewaar": [49, 45], "Baandh ka paani": [20, 52]}}
        rows = [{"n": k, "duniya": "D", "kriya": "bas dikhana", "cheezein": ["Baandh ki deewaar", "Baandh ka paani"]} for k in (1, 2)]
        s, _ = written(rows, {"D": d}, texts={1: "Baandh ki deewaar aur baandh ka paani.", 2: "Baandh ka paani ruka hai."})
        self.assertEqual(len(s[0]["pins"]), 2)
        self.assertEqual(s[1]["pins"], [])

    def test_an_arrow_drawn_on_the_board_starts_on_the_board(self):
        room = {"at": {"Thylakoid membrane": [76, 69], "ATP": [38, 22], "blackboard": [24, 35]}}
        s, _ = written([{"n": 1, "duniya": "R", "kaam": ["kahani"], "cheezein": ["ATP"],
                         "dekhna": "blackboard par membrane se ATP tak teer"}], {"R": room},
                       texts={1: "ATP ka banna ek membrane se juda hai."})
        self.assertEqual(s[0]["sketch"][0]["points"], [[24.0, 35.0], [38.0, 22.0]])

    def test_a_reverse_arrow_goes_from_the_less_side_to_the_more_side(self):
        room = {"at": {"zyada": [18, 44], "kam": [64, 22], "daayein kona": [90, 22], "baayein kona": [12, 60]}}
        s, _ = written([{"n": 1, "duniya": "K", "kaam": ["sawaal"], "cheezein": ["Khushboo"],
                         "raasta": "daayein kona → baayein kona", "dekhna": "ulte teer par '?'"}], {"K": room},
                       texts={1: "Kam wali jagah se zyada wali jagah mein cheez apne aap jaayegi?"})
        arrow = [x for x in s[0]["sketch"] if x["kind"] == "arrow"][0]
        self.assertEqual(arrow["points"], [[64.0, 22.0], [18.0, 44.0]])

    def test_a_tick_by_the_paper_stands_by_the_word_that_flew_there(self):
        room = {"at": {"Peter Mitchell": [52, 45]}, "people": [{"face": [53, 22]}]}
        s, _ = written([{"n": 1, "duniya": "R", "kaam": ["matlab"], "cheezein": ["Peter Mitchell"],
                         "dekhna": "shabd 'HYPOTHESIS' ud kar Mitchell ke vichaar wale kagaz par baithe; phir kagaz ke paas ✓"}],
                       {"R": room}, vastu=[{"naam": "Peter Mitchell", "hilte_hisse": "sir ghoome"}],
                       texts={1: "Hypothesis ko prayog parakhte hain."})
        word = [x for x in s[0]["sketch"] if x.get("text") == "HYPOTHESIS"][0]["points"][0]
        tick = [x for x in s[0]["sketch"] if x.get("icon") == "check"][0]["points"][0]
        self.assertEqual(tick, [word[0] + 2, word[1] - 8])

    def test_a_crowd_stays_on_its_own_side(self):
        m = {"at": {"zyada wali taraf": [22, 76], "kam wali taraf": [30, 20]}}
        s, _ = written([{"n": 1, "duniya": "M", "kaam": ["misaal"], "cheezein": ["H⁺"],
                         "dekhna": "neeche bahut H⁺, upar thode"}], {"M": m},
                       texts={1: "Membrane ke ek taraf bahut saare H⁺, aur doosri taraf thode-se."})
        crowd = [x for x in s[0]["moves"] if x["count"] == 12][0]
        self.assertTrue(all(p[1] >= 72 for p in crowd["points"]))
        self.assertIn("bahut saare H⁺", [x["text"] for x in s[0]["sketch"]])

    def test_a_word_on_a_membrane_slides_along_it_off_the_crossing_road(self):
        m = {"at": {"membrane": [63, 58], "neeche": [57, 78], "upar": [74, 38]}}
        s, _ = written([{"n": 1, "duniya": "M", "kaam": ["matlab"], "kriya": "aana-jaana", "cheezein": ["H⁺"],
                         "raasta": "neeche → membrane → upar", "dekhna": "'OSMOTIC' ud kar membrane par baithe; ek H⁺ aar-paar jaaye"}],
                       {"M": m}, texts={1: "Osmotic yaani membrane ke aar-paar jaana."})
        word = [x for x in s[0]["sketch"] if x.get("text") == "OSMOTIC"][0]["points"][0]
        self.assertEqual(word[1], 54.0)                     # still on the membrane
        self.assertGreaterEqual(abs(word[0] - 63), 16)      # beside the road through it


class TheCfFiveRImtihaan(unittest.TestCase):
    """cf5r's review asked as questions of today's code (padav 5): the rules its questions still found missing."""

    def test_a_thing_with_a_place_but_no_part_goes_its_road_as_a_drop(self):
        lab = {"at": {"Thylakoid ki thailiyan": [40, 70], "Khatta ghol (pH 4)": [24, 74], "Kam khatta ghol (pH 8)": [54, 74]}}
        s, report = written([{"n": 1, "duniya": "J", "kaam": ["kahani"], "kriya": "aana-jaana",
                              "cheezein": ["Thylakoid ki thailiyan", "Khatta ghol (pH 4)"],
                              "raasta": "khatta ghol (pH 4) → kam khatta ghol (pH 8)", "dekhna": "thailiyan ghol mein daali jaayein"}],
                            {"J": lab}, vastu=[{"naam": "Thylakoid ki thailiyan", "rang": "hara"}])
        self.assertEqual([(m["what"], m["colour"], m["points"][0]) for m in s[0]["moves"]], [("drop", "green", [40.0, 70.0])])
        self.assertEqual(report["gaps"], [])

    def test_water_flowing_past_a_cut_turbine_turns_it(self):
        dam = {"at": {"upar ka paani": [30, 62], "neeche ka paani": [66, 75]},
               "paths": {"upar ka paani → neeche ka paani": [[30, 62], [43, 70], [56, 70], [66, 75]]},
               "parts": [{"id": "turbine", "name": "turbine", "box": [52, 66, 60, 74]}]}
        s, _ = written([{"n": 1, "duniya": "D", "kriya": "aana-jaana", "cheezein": ["Baandh ka paani"],
                         "raasta": "upar ka paani → neeche ka paani", "dekhna": "deewaar ke upar se ek dhaara neeche ko lapke"}],
                       {"D": dam})
        self.assertEqual([(a["part"], a["do"]) for a in s[0]["acts"]], [("turbine", "spin")])

    def test_a_looked_for_thing_never_found_is_crossed_as_it_fades(self):
        lab = {"at": {"Beech wala molecule": [51, 20], "Purane vaigyanik": [52, 62]}}
        rows = [{"n": 1, "duniya": "L", "kaam": ["kahani"], "cheezein": ["Beech wala molecule"],
                 "dekhna": "soch mein electron aur ADP ke beech dhundhla molecule"},
                {"n": 2, "duniya": "L", "kaam": ["kahani"], "kriya": "mitna", "shabd": "mila hi nahi",
                 "cheezein": ["Beech wala molecule", "Purane vaigyanik"], "badlaav": "beech wala molecule mit gaya"}]
        s, _ = written(rows, {"L": lab}, texts={1: "Woh molecule dhoondhte rahe.", 2: "Par aisa koi molecule mila hi nahi."})
        self.assertEqual([(x.get("icon"), x["points"][0], x["on"]) for x in s[1]["sketch"] if x["kind"] == "icon"],
                         [("x", [51.0, 20.0], "nahi")])

    def test_one_more_of_a_kind_the_picture_does_not_have_never_lies_on_one_that_is_there(self):
        """"ek teesra dhundhla paudha bhi" put its "?" on the C₄ plant (11.7.2's film a, line 32, 31 December 2026)."""
        road = {"at": {"Laal gaadi": [22, 58], "Neeli gaadi": [78, 56]}, "clear": [[11, 10], [49, 20], [50, 84]]}
        row = {"n": 1, "duniya": "S", "cheezein": ["Neeli gaadi", "Laal gaadi"], "dekhna": "dono gaadi rukein; ek teesri dhundhli gaadi bhi"}
        s, _ = written([row], {"S": road}, texts={1: "Laal ho, neeli ho, ya koi aur gaadi, sab rukti hain."})
        self.assertEqual([(x["points"][0], x["on"]) for x in s[0]["sketch"] if x["kind"] == "blob"], [([49.0, 20.0], "koi")])
        s, _ = written([row], {"S": {"at": road["at"], "clear": []}}, texts={1: "Laal ho, neeli ho, ya koi aur gaadi, sab rukti hain."})
        self.assertFalse([x for x in s[0]["sketch"] if x["kind"] == "blob"])           # no open ground: nothing, rather than on one of them


class TheBOneCheck(unittest.TestCase):
    """Claude's line-by-line look at job b1 (11.6.3d, a heading the rules had never seen, 10 December 2026): every fault
    of its form, fixed for every heading, checked on b1's own chhaya, maps and plan corrections."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "b1.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        cls.chhaya, cls.fixed = chhaya_film.apply_fixes(cls.d["chhaya"], cls.d["fixes"])
        cls.film, cls.report = chhaya_film.write(cls.chhaya, cls.d["maps"], cls.d["lines"], flips=cls.d["flips"],
                                                 states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]
        cls.thy = cls.d["maps"]["worlds"]["Thylakoid (Figure 11.7)"]

    def line(self, n):
        return self.lines[n - 1]

    def test_the_plans_corrections_reach_the_lines_and_nothing_else_changes(self):
        self.assertEqual([x.split(":")[0] for x in self.fixed], ["line 2 badlaav", "line 33 raasta"])
        self.assertEqual(self.d["chhaya"]["lines"][1]["badlaav"], "NADP⁺ electron lekar NADPH")     # the input is kept
        bad = {"lines": {"2": {"duniya": "Baandh", "kriya": "tootna"}, "99": {"badlaav": "x"}, "x": {"badlaav": "y"},
                         "3": {"cheezein": "FNR"}}}
        same, said = chhaya_film.apply_fixes(self.d["chhaya"], bad)
        self.assertEqual(same["lines"], self.d["chhaya"]["lines"])
        self.assertEqual(len(said), 5)
        self.assertTrue(all("left out" in x for x in said))

    def test_the_form_has_no_gap_and_passes_bies_film_rules(self):
        self.assertEqual(self.report["gaps"], [])
        question = {"teacher_lines": [{"roman": l["roman"]} for l in self.d["lines"]], "script_lines": True,
                    "film": {"length": "long"}, "points": [], "chapter_terms": frozenset()}
        self.assertEqual(studio_film.problems(self.film, question), [])

    def test_nadp_takes_its_electrons_and_nadph_is_made_once_where_the_enzyme_is(self):
        two = self.line(2)                                            # "NADP⁺ ne 2 e⁻ liye": no NADPH yet
        # NADP⁺ comes up to its place (the picture does not paint it), then its two electrons land on it
        self.assertEqual([(m["what"], m.get("stay")) for m in two["moves"]], [("NADP+", True), ("e-", True), ("e-", True)])
        self.assertEqual(two["reacts"], [])
        six = self.line(6)                                            # "do electron milein par NADPH na bane"
        # it already holds them; only the world's own electron flow runs, which starts with the first line that says it
        self.assertFalse([m for m in six["moves"] if m["what"] == "e-" and not m.get("loop")])
        self.assertIn("slotNADP+", [x["id"] for x in six["sketch"]])            # its empty place
        self.assertFalse([m for m in self.line(7)["moves"] if m["what"] == "NADP+"])
        nine = self.line(9)
        self.assertEqual(len(nine["reacts"]), 1)
        self.assertEqual([(i["what"], i.get("held")) for i in nine["reacts"][0]["inputs"]], [("NADP+", True)])
        self.assertEqual(nine["reacts"][0]["at"], [63.0, 34.0])     # at FNR, not in the stroma it came from
        made = sum(1 for s in self.lines[:10] for r in s["reacts"] for o in r["outputs"] if o["what"] == "NADPH")
        self.assertEqual(made, 1)

    def test_each_nadph_takes_one_h_plus_out_of_the_stroma(self):
        ten = self.line(10)                                           # "har NADPH par stroma ka counter −1"
        self.assertEqual([(m["what"], m["points"][0], m["points"][-1]) for m in ten["moves"]],
                         [("H+", [14.0, 14.0], [88.0, 16.0])])
        self.assertIn("H⁺ −1", [x["text"] for x in ten["sketch"]])
        self.assertFalse([w for w in ten["words"] if w["do"] == "count"])        # no NADPH counted up at the stroma

    def test_a_product_meets_only_what_the_line_names(self):
        sixteen = self.line(16)                                       # "FNR par H⁺ NADPH mein jude"
        self.assertEqual([i["what"] for r in sixteen["reacts"] for i in r["inputs"]], ["H+"])

    def test_the_stroma_loses_what_the_lumen_gains(self):
        seventeen = self.line(17)
        lumen = self.thy["areas"]["lumen"]["poly"]
        ends = [m["points"][-1] for m in seventeen["moves"] if m["what"] == "H+"]
        self.assertGreaterEqual(len(ends), 2)
        self.assertTrue(all(chhaya_film.in_poly(lumen, p) for p in ends), ends)
        self.assertEqual(sorted(x["text"] for x in seventeen["sketch"] if x["kind"] == "text"), ["H⁺ ↑", "H⁺ ↓"])

    def test_the_water_splits_and_its_h_plus_go_into_the_lumen(self):
        fifteen = self.line(15)
        self.assertEqual([[i["what"] for i in r["inputs"]] for r in fifteen["reacts"]], [["H2O"]])
        lumen = self.thy["areas"]["lumen"]["poly"]
        self.assertTrue(all(chhaya_film.in_poly(lumen, o["to"]) for o in fifteen["reacts"][0]["outputs"]))

    def test_needles_and_measures_run_on_the_ph_strip(self):
        w = self.d["maps"]["worlds"]["pH ki patti"]
        x7, x5 = w["at"]["7"][0], w["at"]["5"][0]
        measure = [x for x in self.line(19)["sketch"] if x["kind"] == "measure"]
        self.assertEqual([[p[0] for p in m["points"]] for m in measure], [[x7, x5]])     # L19: the fall, 7 to 5
        tf = self.line(25)
        self.assertEqual(tf["acts"], [])                              # b1 acted on the strip itself
        # the lumen's needle: its tip slides from 7 to 5 along the arrow it draws, its name by where it starts
        self.assertEqual([(m["what"], [p[0] for p in m["points"]]) for m in tf["moves"]], [("dot", [x7, x5])])
        arrows = [[p[0] for p in x["points"]] for x in tf["sketch"] if x["kind"] == "arrow"]
        self.assertEqual(arrows, [[x7, x5]])
        self.assertEqual([(x["text"], x["points"][0][0]) for x in tf["sketch"] if x["id"] == "sui25-0t"], [("lumen", x7)])
        self.assertEqual([x["text"] for x in tf["sketch"] if x["kind"] == "ring"], ["stroma"])
        wrong, real = self.line(23), self.line(24)                   # the wrong needle breaks on "ulta"
        drawn = [x["id"] for x in wrong["sketch"] if x["style"] == "thought"]
        self.assertTrue(drawn)
        self.assertIn({"id": drawn[0], "how": "shatter", "on": "ulta"}, real["unsketch"])

    def test_tenfold_steps_count_by_tens(self):
        for n, values in ((26, ["1", "10", "100"]), (27, ["1", "10", "100", "1000"])):
            s = self.line(n)
            self.assertEqual([w["parts"] for w in s["words"] if w["do"] == "count"], [values])
            self.assertFalse([m for m in s["moves"] if not m.get("loop")])            # no beads gliding (rule E8)
            self.assertEqual(sum(1 for x in s["sketch"] if x.get("text") == "×10"), len(values) - 1)

    def test_the_band_says_high_and_low_at_its_ends_and_the_arrow_runs_along_it(self):
        band = self.thy["areas"]["High-Low patti"]["poly"]
        top, bottom = min(p[1] for p in band), max(p[1] for p in band)
        said = {x["text"]: x["points"][0] for x in self.line(28)["sketch"] if x["id"].startswith("patti")}
        self.assertEqual(sorted(said), ["Electrochemical Potential Gradient", "High", "Low"])
        self.assertAlmostEqual(said["High"][1], bottom, delta=1)    # the thick end, by the lumen
        self.assertAlmostEqual(said["Low"][1], top, delta=1)
        thirty = self.line(30)
        self.assertEqual(thirty["moves"], [])                         # b1 moved an H⁺ the line never names
        arrow = [x["points"] for x in thirty["sketch"] if x["kind"] == "arrow"][0]
        self.assertGreater(arrow[0][1], arrow[1][1])                  # from the lumen end up to the stroma end

    def test_the_word_breaks_and_its_parts_fly_onto_their_meanings(self):
        s = self.line(31)
        self.assertIn(("split", ["ELECTRO", "CHEMICAL"]), [(w["do"], w["parts"]) for w in s["words"]])
        self.assertEqual(sorted(x["text"] for x in s["sketch"] if x["id"].startswith("likh31")), ["CHEMICAL", "ELECTRO"])

    def test_two_forces_join_into_one_push_that_no_h_plus_crosses(self):
        s = self.line(33)
        named = [x["text"] for x in s["sketch"] if x["kind"] == "text" and x["id"].startswith("bal33-")]
        self.assertEqual(named, ["charge", "ginti"])
        # each named where its arrow starts, not at its head by the membrane where "Lumen" stands (job b2, L33)
        for x in s["sketch"]:
            if x["kind"] == "text" and x["id"].startswith("bal33-"):
                arrow = next(a for a in s["sketch"] if a["id"] == x["id"][:-1])
                start, head = arrow["points"]
                self.assertLess(math.dist(x["points"][0], start), math.dist(x["points"][0], head))
        self.assertIn("bal33", [x["id"] for x in s["sketch"] if x["kind"] == "arrow"])
        lumen = self.thy["areas"]["lumen"]["poly"]
        trips = [m["points"] for m in s["moves"] if m["what"] == "H+"]
        self.assertTrue(trips)
        for points in trips:                                          # to the membrane's face and back, inside
            self.assertEqual(points[0], points[-1])
            self.assertTrue(chhaya_film.in_poly(lumen, points[0]))

    def test_one_world_with_side_pictures_and_mapped_asides(self):
        shots = {s["id"]: s for s in self.film["shots"]}
        self.assertEqual((shots["S2"]["enter"], shots["S2"]["enter_at"]), ("zoom_out", {"x": 78, "y": 18}))   # FNR
        self.assertEqual([s["id"] for s in self.film["shots"] if s.get("abstract")], ["S5", "S7"])
        pins = {sid: [p["label"] for x in shots[sid]["sentences"] for p in x["pins"]] for sid in ("S3", "S6", "S9")}
        self.assertIn("neeche ka paani = stroma", pins["S3"])
        self.assertIn("Nimbu ≈ pH 2", pins["S6"])
        self.assertIn("upar ka paani = lumen ke bahut H⁺", pins["S9"])

    def test_the_chhayas_own_exam_passes(self):
        from bie.brain import sawaal_banao
        exam = sawaal_banao.judge(self.film, self.d["maps"], self.chhaya)
        self.assertEqual(exam["passed"], exam["asked"], exam["failed"])
        self.assertGreaterEqual(exam["asked"], 20)


class TheBTwoLook(unittest.TestCase):
    """Claude's look at job b2 (11.6.3d with the planner's own fixes.json, 10 December 2026): words on words, a name
    on a gathered H⁺, the empty place with nothing in it, a question over an unlit picture. Fixed for every heading,
    checked on b2's own chhaya, maps and fixes."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "b2.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        chhaya, _ = chhaya_film.apply_fixes(cls.d["chhaya"], cls.d["fixes"])
        maps = chhaya_film.clean_part_ids(cls.d["maps"])
        cls.film, cls.report = chhaya_film.write(chhaya_film.close_ups(chhaya, maps), maps, cls.d["lines"],
                                                 flips=cls.d["flips"], states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]
        cls.thy = maps["worlds"]["Thylakoid (Figure 11.7)"]
        cls.fnr = maps["worlds"]["FNR, stroma side"]

    def line(self, n):
        return self.lines[n - 1]

    @staticmethod
    def box(x):
        (px, py), half = x["points"][0], 0.65 * len(str(x.get("text") or "")) + 1.5
        return px - half, py - 3.2, px + half, py + 3.2

    def overlap(self, a, b):
        a, b = self.box(a), self.box(b)
        return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]

    def text(self, n, sid):
        return next(x for x in self.line(n)["sketch"] if x["id"] == sid)

    def test_a_map_key_with_ka_is_found_for_the_dekhnas_ke(self):
        self.assertEqual(chhaya_film.find(self.thy, "lumen ke plus chinhon"), [self.thy["at"]["lumen ka plus chinhon"]])
        self.assertEqual(chhaya_film.find(self.thy, "lumen"), [self.thy["at"]["lumen"]])

    def test_the_empty_place_shows_the_shape_of_what_it_lacks(self):
        # L6 leaves NADP⁺'s place empty; L7 "khaali jagah par H⁺ ki shakal chamke"; L8 "khaali H⁺ wali jagah chamke"
        slot = self.text(6, "slotNADP+")["points"][0]
        self.assertEqual(self.text(6, "chamak6")["points"][0], [80.0, 28.0])         # L6's ring stays on NADP⁺
        for n in (7, 8):
            shape = self.text(n, f"shakal{n}")
            self.assertEqual((shape["kind"], shape["text"], shape["points"][0]), ("text", "H⁺", slot))
            self.assertEqual(self.text(n, f"chamak{n}")["points"][0], slot)

    def test_both_places_the_dekhna_names_light_softly(self):
        # L8 "upar stroma aur neeche lumen dono halke": the exam found the lumen not lit
        lit = sorted(x["points"] for x in self.line(8)["sketch"] if x["kind"] == "area")
        want = sorted([self.fnr["areas"]["Stroma"]["poly"], self.fnr["areas"]["lumen"]["poly"]])
        self.assertEqual(lit, want)
        self.assertFalse([x for x in self.line(9)["sketch"] if x["kind"] == "area" and x["id"].startswith("area8")])

    def test_the_bands_title_leaves_its_end_words_where_they_were(self):
        title = self.text(28, "patti28-m")
        low = self.text(28, "patti28-z")
        self.assertFalse(self.overlap(title, low))
        self.assertLess(title["points"][0][1], 25)                                  # by the thin end, not across PS II
        self.assertEqual(self.text(29, "patti29-low")["points"], low["points"])     # re-said in place
        self.assertEqual(self.text(29, "patti29-high")["points"], self.text(28, "patti28-a")["points"])

    def test_electro_flies_into_the_lumen_and_its_meaning_stands_clear_of_it(self):
        electro, chemical = self.text(31, "likh31-electro"), self.text(31, "likh31-chemical")
        self.assertTrue(chhaya_film.in_poly(self.thy["areas"]["lumen"]["poly"], electro["points"][0]))
        self.assertGreater(electro["points"][0][0], chemical["points"][0][0])         # each on its own thing, not swapped
        self.assertFalse(self.overlap(electro, self.text(31, "matlab31-0")))

    def test_the_gathered_h_plus_keep_off_the_words_still_standing(self):
        electro = self.text(31, "likh31-electro")
        x0, y0, x1, y1 = self.box(electro)
        ends = [m["points"][-1] for m in self.line(32)["moves"] if m.get("stay")]
        self.assertEqual(len(ends), 6)
        self.assertFalse([q for q in ends if x0 - 1.5 <= q[0] <= x1 + 1.5 and y0 - 1.5 <= q[1] <= y1 + 1.5])

    def test_the_two_forces_names_stand_clear_of_lumen_and_of_the_crowd(self):
        lumen = next(p for s in self.lines[28:33] for p in s["pins"] if p["label"] == "Lumen")
        pin = {"points": [[lumen["x"], lumen["y"]]], "text": "Lumen"}
        ends = [m["points"][-1] for m in self.line(32)["moves"] if m.get("stay")]
        for k in range(2):
            name = self.text(33, f"bal33-{k}t")
            self.assertFalse(self.overlap(name, pin))
            x0, y0, x1, y1 = self.box(name)
            self.assertFalse([q for q in ends if x0 <= q[0] <= x1 and y0 <= q[1] <= y1], name)


class TheBTwoVerdict(unittest.TestCase):
    """Navin's verdict on job b2 (10 December 2026, 22:24): "paas hai film bas do cheej": at 1:40 the NADPH went along
    the carriers' road while the line spoke of PQ taking H⁺ from the stroma; the turbine did not turn, and when the line
    said the dam's lower water is drawn off so the difference grows, nothing grew. "script ke hisab se cheejen ho aur
    visually communicate bhi ho learner se taaki learner juda rahe." Checked on b2's own inputs."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "b2.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        chhaya, _ = chhaya_film.apply_fixes(cls.d["chhaya"], cls.d["fixes"])
        cls.chhaya = chhaya
        cls.maps = chhaya_film.clean_part_ids(cls.d["maps"])
        cls.film, cls.report = chhaya_film.write(chhaya_film.close_ups(chhaya, cls.maps), cls.maps, cls.d["lines"],
                                                 flips=cls.d["flips"], states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]
        cls.thy = cls.maps["worlds"]["Thylakoid (Figure 11.7)"]
        cls.dam = cls.maps["worlds"]["Baandh"]

    def line(self, n):
        return self.lines[n - 1]

    def test_a_place_that_empties_loses_its_things_and_never_gathers_them(self):
        # Navin on b6c (11 December 2026, 12:53): "stroma ko H⁺ se khaali kar raha hai line mein ... par H⁺ wahi ikathe
        # hote dikh rahe hain": L12 (bharna-khaali, "stroma ke H⁺ virale hote jaayein") gathered six H⁺ in the stroma
        s = self.line(12)
        hs = [m for m in s["moves"] if m["what"] == "H+"]
        self.assertTrue(hs)
        self.assertFalse(any(m.get("stay") for m in hs))                     # none stays: they leave
        ends = {tuple(m["points"][-1]) for m in hs}
        # where L11 sent them, side by side there, not one on the other (part 6, step 4: jagah.GAP)
        sent = [tuple(self.thy["at"]["PQ"]), tuple(self.thy["at"]["FNR"])]
        self.assertTrue(all(min(math.dist(e, q) for q in sent) <= 5.0 for e in ends), ends)
        self.assertTrue(any(x["kind"] == "text" and x.get("text") == "H⁺ ↓" for x in s["sketch"]))

    def test_the_bands_arrow_keeps_off_the_bands_title(self):
        # b2 continued (11 December 2026): on L30-L33 the band's arrow ran through "Electrochemical Potential Gradient"
        arrow = next(x for x in self.line(30)["sketch"] if x["id"] == "teer30" and x["kind"] == "arrow")
        title = next(x for s in self.lines[27:30] for x in s["sketch"] if x["kind"] == "text"
                     and x.get("text") == "Electrochemical Potential Gradient")
        (ax, ay), (bx, by) = arrow["points"]
        self.assertEqual(ax, bx)                                            # still upright, beside the band
        self.assertLess(by, ay)                                             # still toward Low
        self.assertGreater(by, title["points"][0][1] + 2.8)                 # its head below the title
        self.assertGreater(ay - by, 0.5 * (61.1 - 11.7))                    # most of its length kept

    def test_pq_takes_stromas_h_plus_and_nadph_is_made_at_fnr(self):
        # L16 "stroma mein PQ H⁺ pakde aur FNR par H⁺ NADPH mein jude", raasta "stroma → PQ; stroma → FNR"
        s = self.line(16)
        self.assertEqual([m["points"][-1] for m in s["moves"] if m["what"] == "H+"], [self.thy["at"]["PQ"]])
        self.assertEqual(len(s["reacts"]), 1)
        r = s["reacts"][0]
        self.assertEqual(r["at"], self.thy["at"]["FNR"])                     # made where the dekhna says, not at PQ
        self.assertEqual([(i["what"], i["from"]) for i in r["inputs"]], [("H+", self.thy["at"]["stroma"])])
        self.assertEqual([o["what"] for o in r["outputs"]], ["NADPH"])

    def test_the_meeting_waits_for_its_products_word_when_an_input_is_said_again(self):
        roman = "Udhar stroma mein PQ ne H⁺ uthaye, aur NADPH banne mein bhi H⁺ kharch hue."
        r = studio_film.timed([{"inputs": [{"what": "H+"}], "outputs": [{"what": "NADPH"}], "ms": 3200}], roman, 6.1)[0]
        flash = r["delay"] + 0.45 * 3.2
        self.assertAlmostEqual(flash, roman.lower().find("nadph") / len(roman) * 6.1, delta=0.2)

    def test_the_lower_water_falls_and_the_difference_stretches(self):
        s = self.line(13)
        sketch = {x["id"]: x for x in s["sketch"]}
        surface = self.dam["areas"]["neeche ka paani"]["box"][1]
        top = self.dam["areas"]["Baandh ka paani"]["box"][1]
        self.assertEqual(sketch["lvl13a"]["points"][0][1], surface)
        self.assertGreater(sketch["lvl13b"]["points"][0][1], surface + 3)          # the level drops
        before, after = sketch["naap13"]["points"], sketch["naap13b"]["points"]
        self.assertEqual((before[0][1], after[0][1]), (top, top))                 # from the upper water's level
        self.assertGreater(after[1][1] - after[0][1], before[1][1] - before[0][1])  # the difference grows
        words = s["roman"].lower()
        self.assertLess(words.find(sketch["lvl13a"]["on"].lower()), words.find(sketch["lvl13b"]["on"].lower()))
        self.assertLess(words.find(sketch["lvl13b"]["on"].lower()), words.find(sketch["naap13b"]["on"].lower()))
        self.assertIn({"id": "lvl13a", "how": "fade", "on": sketch["lvl13b"]["on"]}, s["unsketch"])

    def test_the_turbine_the_flow_runs_over_is_asked_for_and_turns(self):
        self.assertIn("turbine", [p.lower() for p in chhaya_film.needs(self.chhaya, [])["worlds"]["Baandh"]["parts"]])
        maps = json.loads(json.dumps(self.maps))
        maps["worlds"]["Baandh"]["parts"] = [{"id": "turbine", "name": "turbine", "seen": "front",
                                             "box": [49, 57, 60, 75], "inside": [[54.5, 65]], "outside": [[40, 40]]}]
        film, _ = chhaya_film.write(chhaya_film.close_ups(self.chhaya, maps), maps, self.d["lines"],
                                    flips=self.d["flips"], states=self.d["states"])
        dam = [sh for sh in film["shots"] if sh["place"] == "Baandh"][0]
        self.assertIn(("turbine", "spin"), [(a["part"], a["do"]) for s in dam["sentences"] for a in s["acts"]])


class TheBThreeLook(unittest.TestCase):
    """Claude's look at job b3 (11.6.3d after Navin passed b2, 11 December 2026): the turbine turned with the water but
    the form's rule E2 called it a naming line; "dhalaan" under the pin's name; the band's title stepped off the electrons'
    road onto "Low"; CHEMICAL flew out of the frame; the push's "ginti" took its arrow out of the lumen; the band's arrow
    ran through High and Low. Checked on b3's own chhaya, maps and fixes."""

    @classmethod
    def setUpClass(cls):
        import gzip
        with gzip.open(ROOT / "tests" / "fixtures" / "imtihaan" / "b3.json.gz", "rt", encoding="utf-8") as f:
            cls.d = json.load(f)
        chhaya, _ = chhaya_film.apply_fixes(cls.d["chhaya"], cls.d["fixes"])
        maps = chhaya_film.clean_part_ids(cls.d["maps"])
        cls.film, cls.report = chhaya_film.write(chhaya_film.close_ups(chhaya, maps), maps, cls.d["lines"],
                                                 flips=cls.d["flips"], states=cls.d["states"])
        cls.lines = [s for sh in cls.film["shots"] for s in sh["sentences"]]
        cls.thy = maps["worlds"]["Thylakoid (Figure 11.7)"]

    def line(self, n):
        return self.lines[n - 1]

    def text(self, n, sid):
        return next(x for x in self.line(n)["sketch"] if x["id"] == sid)

    @staticmethod
    def box(x):
        (px, py), half = x["points"][0], 0.65 * len(str(x.get("text") or "")) + 1.5
        return px - half, py - 3.2, px + half, py + 3.2

    def overlap(self, a, b):
        return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]

    def test_the_turbine_turns_with_the_water_and_breaks_no_rule(self):
        dam = [sh for sh in self.film["shots"] if sh["place"] == "Baandh"]
        self.assertIn(("turbine", "spin"), [(a["part"], a["do"]) for a in dam[0]["sentences"][0]["acts"]])
        self.assertEqual([p for p in studio_film.naming_act_problems(self.film) if "turbine" in p], [])
        # with no water running, on a line that only names (its own words, "paani ... nikaal liya jaaye", speak of the
        # water taken out since 21 December 2026, 12.6g's "nikaal kar"), E2 still holds
        still = {"shots": [dict(dam[0], sentences=[dict(dam[0]["sentences"][0], moves=[],
                                                        roman="Baandh mein yeh turbine hai.")])]}
        self.assertTrue(studio_film.naming_act_problems(still))

    def test_the_slope_word_keeps_off_the_pins_name(self):
        pin = next(p for p in self.line(18)["pins"] if p["label"] == "proton gradient")
        self.assertFalse(self.overlap(self.box(self.text(18, "dhal18")), chhaya_film.pin_label_box(pin)))

    def test_the_bands_title_never_lands_on_its_end_word(self):
        title, low = self.text(28, "patti28-m"), self.text(28, "patti28-z")
        self.assertFalse(self.overlap(self.box(title), self.box(low)))
        self.assertEqual(self.text(29, "patti29-low")["points"], low["points"])

    def test_a_splitting_word_stands_where_its_parts_stay_in_the_frame(self):
        split = next(w for w in self.line(31)["words"] if w["do"] == "split")
        n = len(split["parts"])
        for i, part in enumerate(split["parts"]):
            x = split["x"] + (i - (n - 1) / 2) * max(30, len(part) * 5)
            self.assertGreaterEqual(x - 1.6 * len(part), 2 - 0.01, part)
            self.assertLessEqual(x + 1.6 * len(part), 98 + 0.01, part)

    def test_the_push_names_stay_by_arrows_that_start_in_the_lumen(self):
        lumen = self.thy["areas"]["lumen"]["poly"]
        chemical = self.text(31, "likh31-chemical")
        for k in range(2):
            arrow = self.text(33, f"bal33-{k}")
            self.assertTrue(chhaya_film.in_poly(lumen, arrow["points"][0]), arrow)
            self.assertFalse(self.overlap(self.box(self.text(33, f"bal33-{k}t")), self.box(chemical)))

    def test_the_bands_arrow_runs_past_its_end_words(self):
        arrow = self.text(30, "teer30")
        high = self.text(28, "patti28-a")
        self.assertGreaterEqual(arrow["points"][0][0] - high["points"][0][0], 4)


class APassedFilmContinued(unittest.TestCase):
    """Navin, 11 December 2026, on job b3: "Maine original mein bas teen changes karne ko bola tha ... Original was ok in
    all other aspects": the shots of the film he passed stay as they were; only those his notes name take today's form."""

    def test_only_the_named_shots_and_shots_whose_lines_changed_take_the_new_form(self):
        def film(tag, lines=("Ek.", "Do.", "Teen.")):
            return {"shots": [{"id": f"S{k + 1}", "visual": {"tag": tag}, "sentences": [{"roman": l}]}
                              for k, l in enumerate(lines)]}
        passed, now = film("passed"), film("today", ("Ek.", "Do.", "Teen  naya."))
        out, said = chhaya_film.keep_shots(passed, now, ["S2"])
        self.assertEqual([s["visual"]["tag"] for s in out["shots"]], ["passed", "today", "today"])
        self.assertEqual(said, {"kept": ["S1"], "formed_again": ["S2"], "changed_lines": ["S3"]})
        self.assertEqual(now["shots"][0]["visual"]["tag"], "today")                # the new form is not changed in place
        out["shots"][0]["visual"]["tag"] = "x"
        self.assertEqual(passed["shots"][0]["visual"]["tag"], "passed")            # nor is the passed one
        with self.assertRaises(ValueError):
            chhaya_film.keep_shots(passed, now, ["S9"])                            # a note naming no shot of this film


class TheTwelveSixForms(unittest.TestCase):
    """Heading 12.6's seven films (21 December 2026, steps 1-3 of Navin's plan): 98 faults were reported on their forms and
    none was mended (no review step ran). Read line by line, most were the checks misreading Hinglish lines; what was real
    is mended in code: an analogy aside now says what it stands for, a story or an example aside is not asked to, and an
    act with nowhere to go glows."""

    QUESTION = {"teacher_lines": [], "script_lines": True, "film": {"length": "long"}, "points": [],
                "chapter_terms": frozenset()}

    @staticmethod
    def form(rows, worlds, duniya, texts):
        full = [dict({"kaam": ["samjhaana"], "shape": "kram", "kriya": "dikhna", "shabd": "", "raasta": "", "badlaav": "",
                      "dekhna": "", "cheezein": []}, **r) for r in rows]
        names = list(dict.fromkeys(r["duniya"] for r in rows))
        chhaya = {"duniya": [dict({"naam": d, "scale": "anu"}, **duniya.get(d, {})) for d in names], "vastu_kosh": [],
                  "lines": full}
        lines = [{"roman": texts[r["n"]]} for r in full]
        return chhaya_film.write(chhaya, {"worlds": worlds}, lines)

    def test_an_analogy_aside_pins_what_its_line_says_it_stands_for(self):
        # 12.6c, S2: "Ek gram tel mein ... zyada energy hoti hai" over the balance whose sparks stand for energy
        film, _ = self.form([{"n": 1, "duniya": "Tarazu", "cheezein": ["Tel ka palda"]}],
                            {"Tarazu": {"at": {"chingariyaan": [40, 30], "Tel ka palda": [30, 62]}}},
                            {"Tarazu": {"scale": "roz", "misaal_ka_mel": "palde ka jhukna = energy ki maatra; "
                                                                        "chingariyaan = energy"}},
                            {1: "Ek gram tel mein ek gram starch se dugni se bhi zyada energy hoti hai."})
        shot = film["shots"][0]
        self.assertTrue(shot["aside"] and shot["analogy"])
        labels = [p["label"] for p in shot["sentences"][0]["pins"]]
        self.assertTrue(any(studio_film.MAPPING.search(x) and "energy" in x for x in labels), labels)
        self.assertEqual([p for p in studio_film.problems(film, self.QUESTION) if "maps the analogy" in p], [])

    def test_a_story_aside_is_not_asked_for_a_mapping(self):
        # 12.6a, S6: the mustard field is a real example, its world has no misaal_ka_mel
        film, _ = self.form([{"n": 1, "duniya": "Sarson ka khet", "cheezein": ["Sarson ka paudha"]}],
                            {"Sarson ka khet": {"at": {"Sarson ka paudha": [50, 50]}}},
                            {"Sarson ka khet": {"scale": "roz"}}, {1: "Ab sarson ke khet ko yaad karo."})
        shot = film["shots"][0]
        self.assertTrue(shot["aside"])
        self.assertIs(shot["analogy"], False)
        self.assertEqual([p for p in studio_film.problems(film, self.QUESTION) if "maps the analogy" in p], [])
        # a form without the mark (one an AI wrote) is judged as before
        del shot["analogy"]
        self.assertTrue([p for p in studio_film.problems(film, self.QUESTION) if "maps the analogy" in p])

    def test_an_analogy_that_runs_by_energy_says_it_under_its_own_peak(self):
        """The roller coaster of 11.6c: its rail writes "doosri choti = PS I ka acceptor" itself (bie/brain/patri.py), and the film was told that nothing says it."""
        film, _ = self.form([{"n": 1, "duniya": "Roller coaster", "cheezein": ["gaadi"]}], {"Roller coaster": {"at": {"gaadi": [40, 30]}}},
                            {"Roller coaster": {"scale": "roz", "misaal_ka_mel": "gaadi = electron"}}, {1: "Ab motor chalu karo."})
        shot = film["shots"][0]
        for s in shot["sentences"]:
            s["pins"] = []
        said = lambda: [p for p in studio_film.problems(film, self.QUESTION) if "maps the analogy" in p]
        self.assertTrue(said())
        shot["patri"] = {"mel": ""}
        self.assertTrue(said())
        shot["patri"] = {"mel": "doosri choti = PS I ka acceptor"}
        self.assertEqual(said(), [])

    def test_a_heading_cut_into_films_is_one_lesson(self):
        """What must be known first is asked of a heading's first film, where it is used next of its last; a heading of one film is asked for both (NIYAM TG-84)."""
        film, _ = self.form([{"n": 1, "duniya": "Khet", "cheezein": ["paudha"]}], {"Khet": {"at": {"paudha": [50, 50]}}}, {"Khet": {"scale": "roz"}}, {1: "Paudha badhta hai."})
        self.assertTrue(film["shots"][0]["sentences"][0].get("part"))
        asked = lambda head: [w for w in ("prerequisite", "use") for p in studio_film.problems(film, dict(self.QUESTION, **({"heading": head} if head else {}))) if p.startswith(f"no sentence is a {w} ")]
        self.assertEqual(asked(None), ["prerequisite", "use"])
        self.assertEqual(asked({"film": 1, "films": 1}), ["prerequisite", "use"])
        self.assertEqual([asked({"film": n, "films": 3}) for n in (1, 2, 3)], [["prerequisite"], [], ["use"]])

    def test_an_act_with_nowhere_to_go_glows(self):
        film = {"shots": [{"id": "S6", "sentences": [{"roman": "x", "acts": [
            {"part": "fats_box", "do": "open", "toward": [], "turns": 0},
            {"part": "lid", "do": "open", "toward": [40, 20], "turns": 0}]}]}]}
        fixed = chhaya_film.theek(film)
        acts = film["shots"][0]["sentences"][0]["acts"]
        self.assertEqual([(a["part"], a["do"]) for a in acts], [("fats_box", "glow"), ("lid", "open")])
        self.assertEqual(len(fixed), 1)
        self.assertEqual(chhaya_film.theek(film), [])                     # mended once, nothing left to mend

    def test_a_pin_that_shares_a_word_is_not_the_places_pin(self):
        # 12.6c, S12: a drop to "Pyruvic acid station" was held to the analogy's pin "station = raaste ke beech ke"
        def film(label):
            return {"shots": [{"id": "S12", "sentences": [
                {"roman": "Drop pyruvic acid station par jaata hai.", "voice": "",
                 "pins": [{"label": label, "x": 24, "y": 40, "card": False}],
                 "moves": [{"what": "drop", "to": "Pyruvic acid station", "points": [[10, 80], [54, 44]]}]}]}]}
        self.assertEqual(studio_film.path_end_problems(film("station = raaste ke beech ke")), [])
        self.assertTrue(studio_film.path_end_problems(film("Pyruvic acid")))          # the place's own pin still holds

    def test_a_short_name_said_is_a_name_said(self):
        # 12.6d, S10: "tel bankar beej mein jama ho jaate hain" names the oil; "Tel" has no word of four letters
        self.assertTrue(studio_film._names_part("Tel", set(), {"roman": "Fatty acids tel bankar jama hote hain."}))
        self.assertFalse(studio_film._names_part("Tel", set(), {"roman": "Fatty acids jama hote hain."}))

    def test_sending_passing_and_taking_out_are_moving(self):
        for line in ("Aur beej tak woh zyadatar sugar hi bhejti hain, sucrose ke roop mein.",
                     "Fatty acids ke carbon glycolysis ke kadamon se nahi guzarte.",
                     "Phir wahan se acetyl CoA nikaal kar fatty acids banaye gaye."):
            self.assertTrue(studio_film.MOVING_WORDS.search(line), line)

    def test_running_going_and_coming_are_moving(self):
        # Physics 2.1d (job ph8d, 25 Dec 2026): four lines lost their trains' acts because E8 knew none of these forms
        for line in ("Kisaan ke liye dono tez bhaag rahi hain.", "Doosri train usi disha mein ja rahi hai.",
                     "Woh 180 km per ghanta ki raftaar se aapke peeche ki taraf bhaagti dikhti hai.",
                     "Do gaadiyan ek doosre ki taraf aa rahi hain.", "Bagal ki train peeche sarakti dikhti hai.",
                     "Gend upar jaakar palat jaati hai."):
            self.assertTrue(studio_film.MOVING_WORDS.search(line), line)
        for line in ("Ruko, pehle khud socho.", "Yeh baat yaad rakho: speed bas uska size hai."):
            self.assertFalse(studio_film.MOVING_WORDS.search(line), line)

    def test_a_quoted_name_of_the_picture_is_written_on_it_and_a_quoted_word_said_is_a_card(self):
        # 12.6f: "beech ka dabba 'Carbohydrates' roshan" left the box with no name ("no table says how to show them");
        # 12.6a: 'shartein' said with nothing in the picture to stand on
        film, report = self.form(
            [{"n": 1, "duniya": "Figure", "kriya": "chamakna", "cheezein": ["Carbohydrates"],
              "dekhna": "beech ka dabba 'Carbohydrates' roshan"},
             {"n": 2, "duniya": "Figure", "dekhna": "upar 'shartein' aaye"}],
            {"Figure": {"at": {"Carbohydrates": [50, 30], "Fats": [20, 30]}}}, {"Figure": {"scale": "abstract"}},
            {1: "Beech wala bhandaar Carbohydrates hai, yaani starch aur sugar.",
             2: "Kuch shartein hon to doosre substrates bhi jalte hain."})
        one, two = film["shots"][0]["sentences"]
        written = [p["label"] for p in one["pins"]] + [x.get("text") for x in one["sketch"]]
        self.assertIn("Carbohydrates", written)
        self.assertIn({"label": "shartein", "card": True}, [{"label": p["label"], "card": p["card"]} for p in two["pins"]])
        self.assertFalse([g for g in report["gaps"] if "no table" in g])

    def test_a_possessive_apostrophe_is_not_a_quote(self):
        # 12.6a, line 3: "Krebs' cycle mein ... glycolysis, Krebs' cycle" stood on the screen as the card
        # " cycle mein aur phir ETS tak jaaye; glycolysis, Krebs"
        dek = "glucose seedhi utar kar Krebs' cycle mein aur phir ETS tak jaaye; glycolysis, Krebs' cycle, ETS roshan"
        self.assertEqual(chhaya_film.quoted(dek), [])
        self.assertEqual([q["text"] for q in chhaya_film.quoted("beech ka dabba 'Carbohydrates' roshan, 'Fats'.")],
                         ["Carbohydrates", "Fats"])


class TheFixedForm(unittest.TestCase):
    """The karo experiment (Navin, 26 December 2026, 19:04): a line the maker wrote in the fixed form is done exactly as
    written, and the form is checked before anything is built."""

    WORLD = {"Teen dabbe": {"at": {"ghere ke bahar": [20, 50], "kinematics ka ghera": [60, 50], "upar": [50, 10]},
                            "parts": [{"id": "pos", "name": "Position ka dabba", "box": [10, 20, 20, 30]},
                                      {"id": "acc", "name": "Acceleration ka dabba", "box": [34, 60, 44, 70]},
                                      {"id": "ghadi", "name": "Ghadi", "box": [80, 10, 90, 20]}]}}
    ROW = {"n": 1, "duniya": "Teen dabbe", "shape": "varg", "kriya": "aana-jaana",
           "cheezein": ["Position ka dabba", "Acceleration ka dabba"], "raasta": "ghere ke bahar → kinematics ka ghera",
           "dekhna": "position dabba andar, narangi acceleration dabba bhi andar aa jaaye; \"kab\" upar"}
    TEXT = {1: "Dhyan do, acceleration bhi kinematics ka hissa hai."}

    def test_code_does_what_the_form_says_and_guesses_nothing(self):
        karo = [{"chale": "Acceleration ka dabba", "tak": "kinematics ka ghera", "shabd": "acceleration"},
                {"likho": "a", "par": "Acceleration ka dabba"}, {"camera": "poora"}]
        s, report = written([dict(self.ROW, karo=karo)], self.WORLD, texts=self.TEXT)
        self.assertEqual([(a["part"], a["do"], a["toward"]) for a in s[0]["acts"]], [("acc", "go", [60.0, 50.0])])
        self.assertEqual([(x["kind"], x["text"]) for x in s[0]["sketch"]], [("text", "a")])
        self.assertEqual(s[0]["board"]["add"], [])                                   # "kab" was dekhna, not karo
        self.assertEqual(s[0]["zoom"], {"x": 50, "y": 50, "scale": 1.0})
        self.assertEqual(report["karo"], [1])
        self.assertEqual(s[0]["sketch"][0]["points"], [[60.0, 43.0]])                # by the box where it goes (ph19-k1b)

    def test_the_form_is_checked_before_the_film_is_built(self):
        chhaya = {"lines": [dict(self.ROW), dict(self.ROW, n=2), dict(self.ROW, n=3, duniya="Manch: Pul")]}
        maps = {"worlds": self.WORLD}
        lines = [{"roman": self.TEXT[1]}, {"roman": "Ghadi chalti hai."}, {"roman": "Train pul par."}]
        karo = {"schema": chhaya_film.KARO, "lines": {
            "1": [{"chale": "Ghadi", "tak": "upar"}, {"ghoome": "upar"}, {"likho": "x" * 50, "par": "Sooraj"},
                  {"udo": "pos"}, {"chamke": "pos", "shabd": "velocity"}]}}
        found = chhaya_film.karo_problems(karo, maps, chhaya, lines)
        self.assertTrue(any("measures or shows" in x for x in found))                # job ph19a's stopwatch
        self.assertTrue(any("'upar' is not a cut part" in x for x in found))
        self.assertTrue(any("'Sooraj' is not in the picture" in x for x in found))
        self.assertTrue(any("too long" in x for x in found))
        self.assertTrue(any("one verb of" in x for x in found))
        self.assertTrue(any("does not say 'velocity'" in x for x in found))
        self.assertIn("line 2: no karo", found)
        self.assertFalse([x for x in found if x.startswith("line 3")])               # the manch's own line
        good = {"lines": {"1": [{"chale": "Acceleration ka dabba", "tak": "kinematics ka ghera"}],
                          "2": [{"chamke": "Ghadi"}]}}
        self.assertEqual(chhaya_film.karo_problems(good, maps, chhaya, lines), [])


class TwoRulersAreNoScale(unittest.TestCase):
    """Jobs ph19b and ph19-k2b (2.2b): "0 ka nishaan" of the Δt bar and "3.84", "3.92" of the ruler above it were read as
    one scale, and 0 1 2 3 climbed the picture; the grown areas of a caption and of an abstract name were outlined."""

    ROW = {"n": 1, "duniya": "Limit ki patti", "shape": "ek baat", "kriya": "dikhna", "cheezein": ["Ratio"], "dekhna": "ratio"}

    def numbers(self, at):
        s, _ = written([dict(self.ROW)], {"Limit ki patti": {"at": at}}, texts={1: "Ratio 3.84 ke paas aata hai."})
        return [x["text"] for x in s[0]["sketch"] if x["id"].startswith("ank")]

    def test_numbers_of_two_rulers_are_not_written_as_one(self):
        self.assertEqual(self.numbers({"0 ka nishaan": [16, 64.5], "3.84 ka nishaan": [26, 33.7], "3.92": [73.9, 33.7]}), [])
        self.assertEqual(self.numbers({"3 s": [37.6, 71.6], "4 s": [54.1, 71.6], "5 s": [70.6, 71.6]}), ["3", "4", "5"])

    def test_a_scales_numbers_stay_when_a_karo_line_ends(self):
        z = {"Sadak": {"at": {"3 s": [37.6, 71.6], "4 s": [54.1, 71.6], "5 s": [70.6, 71.6]}}}
        rows = [dict(self.ROW, n=n, duniya="Sadak", karo=[{"chamke": "4 s"}]) for n in (1, 2)]
        s, _ = written(rows, z, texts={1: "Char second.", 2: "Phir wahi."})
        gone = {u["id"] for u in s[1]["unsketch"]}
        self.assertIn("karo1-0", gone)
        self.assertFalse([i for i in gone if i.startswith("ank")])

    def test_a_caption_or_an_abstract_name_is_not_outlined(self):
        sky = [[0, 0], [100, 0], [100, 40], [0, 40]]
        band = [[45, 0], [55, 0], [55, 99], [45, 99]]
        man = [[20, 20], [30, 20], [30, 60], [20, 60]]
        z = {"Zeno": {"at": {"Zeno": [25, 40], "Zeno · lagbhag 2500 saal pehle": [20, 15], "calculus": [50, 30]},
                      "areas": {k: {"poly": p, "share": 6, "box": [min(x for x, _ in p), min(y for _, y in p), max(x for x, _ in p), max(y for _, y in p)]}
                                for k, p in (("Zeno", man), ("Zeno · lagbhag 2500 saal pehle", sky), ("calculus", band))}}}
        s, _ = written([dict(self.ROW, duniya="Zeno", cheezein=["Zeno"])], z, vastu=[{"naam": "Zeno", "scale": "roz"}],
                       texts={1: "Lagbhag 2500 saal pehle Zeno, aur baad mein calculus."})
        drawn = {n["on"]: bool(n.get("poly")) for n in s[0].get("names") or []}
        self.assertFalse(drawn.get("Lagbhag") or drawn.get("calculus"))


class WhatFlowsInASentence(unittest.TestCase):
    """A heading's picture says what keeps moving in a sentence; the film drew it as golden balls falling into a leaf (11.7.2 b, 31 December 2026)."""
    def flow(self, said, vastu=()):
        from types import SimpleNamespace
        w = SimpleNamespace(worlds={"bagh": {"flow": {"what": said, "points": [[1, 1], [2, 2]]}}}, duniya={"bagh": {"peeche_chalti": ""}}, vastu={v: {"naam": v} for v in vastu})
        chhaya_film.Writer.name_flows(w)
        return w.worlds["bagh"]["flow"]["what"]

    def test_it_is_the_thing_that_the_words_name(self):
        self.assertEqual(self.flow("hawa se CO₂ kamre mein aata rahe"), "CO2")
        self.assertEqual(self.flow("nal se paani balti mein girta rahe"), "water")
        self.assertEqual(self.flow("sadak par log chalte rahein"), "dot")
        self.assertEqual(self.flow("electron"), "electron")                      # a name is no sentence
        self.assertEqual(self.flow("kamre se O₂ bahar jaata rahe", ["Kamra", "O₂"]), "O2")

    def test_whole_molecules_are_fewer_than_drops(self):
        self.assertIn("water", chhaya_film.Writer.CHHOTE)
        self.assertNotIn("CO2", chhaya_film.Writer.CHHOTE)
