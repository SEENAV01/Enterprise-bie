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
        # at ATP synthase, moved down clear of the screen word OSMOTIC that still stands at (67.5, 36)
        self.assertEqual([(x["kind"], x["text"], x["points"]) for x in s[1]["sketch"]], [("text", "CHEMI", [[64.0, 51.0]])])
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
                {"n": 3, "duniya": "D", "dekhna": "turbine ghoome"}]
        s, _ = written(rows, {"D": dam}, duniya={"D": {"peeche_chalti": "jab gate khula ho, upar ka paani neeche behta rehta"}})
        self.assertEqual([sum(1 for m in x["moves"] if m["loop"]) for x in s], [0, 1, 0])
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


if __name__ == "__main__":
    unittest.main()
