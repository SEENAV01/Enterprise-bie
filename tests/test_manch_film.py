"""The photo-look manch inside a BIE film (Navin, 25 December 2026, 20:32: "Photo jaisa look cahhiye jisme cheejen code
se chale"): a shot of visual type "manch" is checked, built into a stage by film_build and drawn live by the player."""
import json
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for one in (str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")):
    if one not in sys.path:
        sys.path.insert(0, one)

from bie.brain import studio_film  # noqa: E402
from test_manch import SCENE, pictures_in  # noqa: E402
if str(ROOT / "tests") not in sys.path:
    sys.path.insert(0, str(ROOT / "tests"))
import claude_gati  # noqa: E402


def setUpModule():          # Claude's models of 2.1 and 2.2 (tests/claude_gati.py)
    claude_gati.start()


def tearDownModule():
    claude_gati.stop()

LINES = ["Aapki train sau kilometre per ghanta se chal rahi hai, aur bagal ki patri par doosri train assi se.",
         "Par aapki khidki se doosri train dheere dheere peeche khisakti dikhti hai."]


def film_with(scene: dict) -> dict:
    return {"title": "manch", "look": "", "shots": [{"id": "k6", "title": "Do trainein", "key": "Aapki nazar se doosri ki chaal",
                                                   "covers": [1, 2], "visual": {"type": "manch", "manch": scene},
                                                   "sentences": [{"roman": r, "voice": r} for r in LINES]}]}


class Checks(unittest.TestCase):
    def test_a_good_scene_has_no_problems(self):
        self.assertEqual(studio_film.manch_problems(SCENE, 2), [])

    def test_a_wrong_model_mover_line_or_rider_is_named(self):
        self.assertIn("no gati model", studio_film.manch_problems(dict(SCENE, gati="nahin_hai"), 2)[0])
        bad = dict(SCENE, movers=[dict(SCENE["movers"][0], cheez="cycle")],
                   cams=[{"line": 5, "mode": "follow", "mover": "apni"}])
        found = " | ".join(studio_film.manch_problems(bad, 2))
        self.assertIn("not a thing of the gati model", found)
        self.assertIn("line 5", found)
        self.assertIn("rides 'apni'", found)

    def test_a_manch_shot_moves_on_every_line(self):
        found = studio_film.problems(film_with(SCENE), {})
        self.assertFalse([p for p in found if "nothing moves" in p or "sentences move" in p], found)
        self.assertFalse([p for p in found if "visual.type must be" in p], found)

    def test_a_line_asked_to_move_is_shown_moving_on_the_manch(self):
        # rule of PR #579: a line whose chhaya kriya moves a thing shows it moving; the manch's movers always go
        film = film_with(SCENE)
        for s in film["shots"][0]["sentences"]:
            s["kriya"] = "aana-jaana"
        self.assertEqual(studio_film.asked_motion_problems(film), [])

    def test_a_shot_without_its_stage_is_missing(self):
        self.assertEqual(studio_film.missing_stages(film_with(SCENE), {}), ["k6"])
        self.assertEqual(studio_film.missing_stages(film_with(SCENE), {"k6": {"plate": "x"}}), [])


SAYS = ["Chalo, apni train par aazmaate hain.",
        "Aapki train 100 km per ghanta se, aur bagal ki patri par doosri train 80 se.",
        "Kisaan ke liye dono tez bhaag rahi hain. Par aapki khidki se doosri train peeche khisakti dikhti hai.",
        "Har ghante woh 20 km peeche ho jaati hai.", "Yahan 80 minus 100, yaani minus 20 km per ghanta.",
        "Minus yaani peeche ki taraf.", "Ab wahi train ulti disha se aaye, toh kya hoga?",
        "Uski velocity minus 80 hai; minus 80 minus 100, yaani minus 180 km per ghanta.",
        "Yaani woh peeche bhaagti dikhti hai. Isiliye woh sarr se nikal jaati hai.", "Station par aisa lagta hai."]
BRIDGE = ["Ek sawaal.", "Ek train 600 metre lambi hai aur 400 metre ka pul paar karti hai."]


def two_one():
    """A film question and script of heading 2.1 shaped like job ph3f's (the lines are short stand-ins)."""
    script = {"parts": [{"points": [{"id": "2.1-k6", "says": SAYS}, {"id": "2.1-k8", "says": BRIDGE}]}]}
    lines = [{"roman": x.strip() + ("" if x.strip().endswith(("?", ".")) else "."), "point": "2.1-k6"}
             for said in SAYS for x in __import__("re").split(r"(?<=[.?])\s+", said) if x.strip()]
    lines += [{"roman": said, "point": "2.1-k8"} for said in BRIDGE]
    return {"heading": {"section": "2.1"}, "teacher_lines": lines, "course": "Physics Class 11"}, script


class Planned(unittest.TestCase):
    def test_the_models_scenes_take_their_own_lines(self):
        from bie.brain import manch
        question, script = two_one()
        plan = manch.plan(question, script, "Physics Class 11")
        same, back, bridge = plan["scenes"]
        self.assertEqual((same["cheez"], back["cheez"]), (["apni", "bagal"], ["apni", "ulti"]))
        text = [x["roman"] for x in question["teacher_lines"]]
        self.assertEqual(text[same["lines"][0]], SAYS[0])
        self.assertTrue(text[same["lines"][-1]].startswith("Minus yaani"))
        self.assertTrue(text[back["lines"][0]].startswith("Ab wahi train"))
        self.assertEqual(text[back["anchor"][0]], "Yaani woh peeche bhaagti dikhti hai.")   # t = 26 on "line 9"
        self.assertEqual([f["lines"] for f in same["facts"]], [[same["lines"][5]]])        # "80 − 100 = −20"
        self.assertEqual(bridge["sthir"], [{"naam": "pul", "x": [0.0, 400.0]}])               # the bridge, 0 to 400 m
        self.assertEqual([p["id"] for p in manch.pictures({"scenes": [bridge]})],
                         ["plate-rail2", "pul-span", "engine-red", "coach-red"])
        from unittest import mock
        with mock.patch.dict(manch.JAGAH_FIXTURES, {"pul": {}}):                            # a place not drawn yet waits
            self.assertEqual(manch.plan(question, script, "Physics")["waiting"][0]["jagah"], "pul")
        self.assertEqual(manch.plan(question, script, "Biology"), {})

    def test_the_lines_move_to_the_scenes_world_and_keep_where_they_are_seen_from(self):
        from bie.brain import manch
        question, script = two_one()
        plan = manch.plan(question, script, "Physics")
        rows = [{"duniya": "Apni khidki se" if "khidki" in x["roman"] else "Do patriyan", "dekhna": "", "shape": "ek baat"}
                for x in question["teacher_lines"]]
        rows[5].update(shape="sutra", dekhna='sutra bane "doosri ki velocity − apni velocity"')
        staged = manch.on_stage({"lines": rows, "duniya": [{"naam": "Do patriyan"}]}, plan)
        self.assertTrue(staged["lines"][0]["duniya"].startswith(manch.WORLD))
        self.assertEqual(rows[0]["duniya"], "Do patriyan")                                 # the chhaya itself unchanged
        self.assertEqual(plan["dekha_se"]["3"], "Apni khidki se")
        self.assertEqual(plan["sutra"]["5"], "doosri ki velocity − apni velocity")
        self.assertIn(manch.WORLD + "Do trainein, ek hi disha mein", [d["naam"] for d in staged["duniya"]])

    def test_code_writes_the_shot_cameras_views_cards_and_what_the_stage_shows(self):
        from bie.brain import manch
        question, script = two_one()
        plan = manch.plan(question, script, "Physics")
        rows = [{"duniya": "Apni khidki se" if "khidki" in x["roman"] else "Do patriyan"} for x in question["teacher_lines"]]
        manch.on_stage({"lines": rows, "duniya": []}, plan)
        text = [x["roman"] for x in question["teacher_lines"]]
        scene = plan["scenes"][0]
        film = {"shots": [{"id": "S1", "place": manch.WORLD + scene["naam"], "visual": {"type": "photo"},
                           "sentences": [{"roman": text[i], "pins": [{"label": "x"}]} for i in scene["lines"]]},
                          {"id": "S2", "place": "Station", "visual": {"type": "photo"},
                           "sentences": [{"roman": text[i]} for i in range(scene["lines"][-1] + 1, len(text))]}]}
        film = manch.apply(film, plan)
        shot = film["shots"][0]
        form = shot["visual"]["manch"]
        self.assertEqual(shot["visual"]["type"], "manch")
        self.assertEqual(film["shots"][1]["visual"]["type"], "photo")
        self.assertEqual(studio_film.manch_problems(form, len(shot["sentences"])), [])
        self.assertEqual(form["cams"][0]["mode"], "ground")
        ride = next(c for c in form["cams"] if c["mode"] == "follow")
        self.assertIn("khidki", shot["sentences"][ride["line"]]["roman"])
        self.assertEqual([m["naam"] for m in form["movers"]], ["aapki train", "doosri train"])   # the model's chhota
        card = next(c for c in form["cards"] if "−20" in c["text"])
        self.assertIn("80 minus 100", shot["sentences"][card["line"]]["roman"])
        self.assertIn("doosri train: -20 km/h", shot["sentences"][ride["line"]]["stage_texts"])
        self.assertNotIn("pins", shot["sentences"][0])                                     # the picture's marks left out


class TheBridge(unittest.TestCase):
    def test_the_bridge_scene_is_anchored_on_its_moments_and_watched_at_its_ends(self):
        from bie.brain import manch
        says = ["Ek sawaal.", "Ek train 600 metre lambi hai aur 400 metre ka pul paar karti hai.", "Bindu maano toh 20 second.",
                "Pul tab paar hua jab aakhri dibba bhi utar jaaye.",
                "Engine pul par chadhta hai, tab ghadi 0 par hai. 20 second mein engine pul ke us paar pahunch jaata hai.",
                "Aakhri dibba 30 second par pul par chadhta hai.", "Kul 1000 metre.", "1000 metre chalne mein 50 second lagte hain.",
                "Farq bada hai."]
        script = {"parts": [{"points": [{"id": "2.1-k8", "says": says}]}]}
        lines = [{"roman": x, "point": "2.1-k8"} for s in says for x in __import__("re").split(r"(?<=[.])\s+", s)]
        question = {"heading": {"section": "2.1"}, "teacher_lines": lines, "course": "Physics"}
        plan = manch.plan(question, script, "Physics")
        bridge = next(s for s in plan["scenes"] if s["jagah"] == "pul")
        text = [x["roman"] for x in lines]
        self.assertTrue(text[bridge["anchor"][0]].startswith("Engine pul par chadhta"))
        self.assertEqual([(text[i][:12], t) for i, t in bridge["moments"]],
                         [("20 second me", "20"), ("Aakhri dibba", "30"), ("1000 metre c", "50")])
        film = {"shots": [{"id": "S1", "place": manch.WORLD + bridge["naam"], "visual": {"type": "photo"},
                           "sentences": [{"roman": text[i]} for i in bridge["lines"]]}]}
        plan["dekha_se"] = {}
        form = manch.apply(film, {"scenes": [bridge], "dekha_se": {}})["shots"][0]["visual"]["manch"]
        first = bridge["lines"][0]
        # the train comes into the bridge's look first (its front at the look's near edge, -90 m, 4.5 s before 0)
        self.assertEqual([a["t"] for a in form["anchors"]], [-4.5, 0.0, 20.0, 30.0, 50.0])
        self.assertEqual(form["cams"][0]["w"], 580)                                    # the whole bridge and its ends
        ends = {text[first + c["line"]][:12]: c["c"] for c in form["cams"] if c["w"] == 160}
        self.assertEqual(ends["Engine pul p"], 0.0)                                     # gets on: the near end
        self.assertEqual(ends["20 second me"], 400.0)                                   # reaches the far end
        self.assertEqual(form["movers"][0]["tags"], {"front": "engine", "tail": "aakhri dibba"})
        self.assertEqual(form["fixtures"][0]["img"], "pul-span")
        self.assertEqual(studio_film.manch_problems(form, len(film["shots"][0]["sentences"])), [])


class OnTheRoad(unittest.TestCase):
    def test_a_road_scene_gets_road_pictures_and_a_near_look_and_a_ball_waits(self):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "t", "naam": "t", "heading": ["9.9"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"bus": {"naam": "Bus (12 metre lambi)", "lambai": "12"}, "cycle": {"naam": "Cycle wala"},
                              "gend": {"naam": "Gend upar phenki"}},
                 "gati": {"bus": [{"t": [0, 30], "x0": "0", "v0": "0", "a": "1"}],
                          "cycle": [{"t": [0, 30], "x0": "0", "v0": "5", "a": "0"}],
                          "gend": [{"t": [0, 2], "x0": "0", "v0": "10", "a": "-10"}]},
                 "drishya": [{"naam": "Sadak par", "cheez": ["cycle", "bus"], "jagah": "sadak", "kahan": ["9.9-k1 lines 1-2"]},
                             {"naam": "Gend", "cheez": ["gend"], "jagah": "sadak", "kahan": ["9.9-k1 line 3"]}]}
        self.assertEqual(gati.jaanch(model), [])
        script = {"parts": [{"points": [{"id": "9.9-k1", "says": ["Bus chali.", "Cycle saath.", "Gend upar gayi."]}]}]}
        question = {"heading": {"section": "9.9"}, "course": "Physics",
                    "teacher_lines": [{"roman": x, "point": "9.9-k1"} for x in ("Bus chali.", "Cycle saath.", "Gend upar gayi.")]}
        with mock.patch.object(gati, "sab", lambda: ["t"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            self.assertEqual([s["naam"] for s in plan["scenes"]], ["Sadak par"])
            self.assertEqual(plan["waiting"][0]["naam"], "Gend")                         # a ball thrown up: not yet
            self.assertEqual([p["id"] for p in manch.pictures(plan)], ["plate-sadak", "cycle-green", "bus-yellow"])
            film = {"shots": [{"id": "S1", "place": manch.WORLD + "Sadak par", "visual": {"type": "photo"},
                               "sentences": [{"roman": "Bus chali."}, {"roman": "Cycle saath."}]}]}
            plan["dekha_se"] = {"0": "Sadak", "1": "Sadak"}
            form = manch.apply(film, plan)["shots"][0]["visual"]["manch"]
        self.assertEqual(form["jagah"], "sadak")
        self.assertEqual(form["cams"][0]["w"], 80)                                       # near: 8 bus lengths, at most 80 m
        self.assertNotIn("coach", form["movers"][0])
        self.assertEqual(form["movers"][1]["length_m"], 12.0)


class TheGraph(unittest.TestCase):
    def test_each_checked_fact_draws_its_geometry_and_a_short_motion_replays(self):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "g", "naam": "g", "heading": ["2.2"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"car": {"naam": "Gaadi (Fig. 2.1)", "chhota": "gaadi"}},
                 "gati": {"car": [{"t": [0, 6], "x": ["0", "0", "0", "0.08"]}]},
                 "likha": [{"kya": "3 s se 5 s ki average velocity", "kitna": "3.92", "ikai": "m/s", "kahan": "2.2-k8 line 2",
                            "nikalo": {"ausat_v": "car", "t": [3, 5]}},
                           {"kya": "Δt = 1 s ki secant", "kitna": "3.86", "ikai": "m/s", "kahan": "2.2-k8 line 3",
                            "nikalo": {"secant": "car", "t": 4, "dt": 1}},
                           {"kya": "4 s par velocity", "kitna": "3.84", "ikai": "m/s", "kahan": "2.2-k8 line 4",
                            "nikalo": {"v": "car", "t": 4}}],
                 "drishya": [{"naam": "Gaadi aur graph", "cheez": ["car"], "jagah": "sadak", "kahan": ["2.2-k8 lines 1-4"]}]}
        self.assertEqual(gati.jaanch(model), [])
        says = ["Gaadi seedhi sadak par chal rahi hai, aur hum uska position-time graph banate hain.",
                "3 s se 5 s ki chord ka slope 3.92 hai.", "Δt 1 s karo: slope 3.86.", "4 s par tangent ka slope 3.84 m/s hai."]
        script = {"parts": [{"points": [{"id": "2.2-k8", "says": says}]}]}
        question = {"heading": {"section": "2.2"}, "course": "Physics",
                    "teacher_lines": [{"roman": x, "point": "2.2-k8"} for x in says]}
        with mock.patch.object(gati, "sab", lambda: ["g"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            rows = [{"duniya": "Position-time graph" if i else "Seedhi sadak", "shape": "graph" if i else "ek baat"}
                    for i in range(4)]
            manch.on_stage({"lines": rows, "duniya": []}, plan)
            film = {"shots": [{"id": "S1", "place": manch.WORLD + "Gaadi aur graph", "visual": {"type": "photo"},
                               "sentences": [{"roman": x} for x in says]}]}
            form = manch.apply(film, plan)["shots"][0]["visual"]["manch"]
        graph = form["marks"]["graph"]
        self.assertEqual(graph["big"], [1, 2, 3])                                       # the lines about the graph
        self.assertEqual([(g["kind"], g["line"]) for g in graph["marks"]], [("secant", 1), ("secant", 2), ("tangent", 3)])
        self.assertEqual((graph["marks"][0]["t1"], graph["marks"][0]["t2"]), (3.0, 5.0))
        self.assertEqual((graph["marks"][1]["t1"], graph["marks"][1]["t2"]), (3.5, 4.5))  # centred on 4 s, as the book
        self.assertTrue(form["loop"])                                                     # 6 s of motion, minutes of talk

    def test_the_books_limit_table_fills_row_by_row_from_the_facts(self):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "g", "naam": "g", "heading": ["2.2"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"car": {"naam": "Gaadi (Fig. 2.1)"}}, "gati": {"car": [{"t": [0, 6], "x": ["0", "0", "0", "0.08"]}]},
                 "likha": [{"kya": f"Δt = {d} s", "kitna": k, "ikai": "m/s", "kahan": f"2.2-k11 line {n}", "chhoot": "0.001",
                            "nikalo": {"secant": "car", "t": 4, "dt": d}} for n, (d, k) in enumerate([("2", "3.92"), ("1", "3.86")], 2)],
                 "drishya": [{"naam": "Table", "cheez": ["car"], "jagah": "sadak", "kahan": ["2.2-k11 lines 1-3"]}]}
        self.assertEqual(gati.jaanch(model), [])
        says = ["Table bharte hain.", "Pehli row: 2.0 s, 3.92.", "Doosri row: 1.0 s, 3.86."]
        script = {"parts": [{"points": [{"id": "2.2-k11", "says": says}]}]}
        question = {"heading": {"section": "2.2"}, "course": "Physics", "teacher_lines": [{"roman": x, "point": "2.2-k11"} for x in says]}
        with mock.patch.object(gati, "sab", lambda: ["g"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            manch.on_stage({"lines": [{"duniya": "Table 2.1", "shape": "varg"} for _ in says], "duniya": []}, plan)
            film = {"shots": [{"id": "S1", "place": manch.WORLD + "Table", "visual": {"type": "photo"},
                               "sentences": [{"roman": x} for x in says[:2]]},
                              {"id": "S2", "place": manch.WORLD + "Table", "visual": {"type": "photo"},
                               "sentences": [{"roman": says[2]}]}]}
            shots = manch.apply(film, plan)["shots"]
        first, second = (s["visual"]["manch"]["marks"]["table"] for s in shots)
        self.assertEqual(first["lines"], [0, 1])
        self.assertEqual([(r["line"], r["cells"][0], round(r["cells"][-1], 4)) for r in first["rows"]], [(1, 2.0, 3.92)])
        self.assertEqual([(r["line"], r["cells"][0]) for r in second["rows"]], [(-1, 2.0), (0, 1.0)])   # the first row kept


class ShownOnly(unittest.TestCase):
    def test_a_motion_shown_without_numbers_is_named_never_numbered(self):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "a", "naam": "a", "heading": ["2.1"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"chalti": {"naam": "Platform se chal padti train", "chhota": "train", "anumaan": True}},
                 "gati": {"chalti": [{"t": [0, 40], "x0": "0", "v0": "0", "a": "0.5"}]},
                 "drishya": [{"naam": "Chal padti gaadi", "cheez": ["chalti"], "jagah": "rail2", "kahan": ["2.1-k3 lines 1-2"]}]}
        self.assertEqual(gati.jaanch(model), [])
        bad = dict(model, likha=[{"kya": "x", "kitna": "1", "ikai": "m/s", "kahan": "2.1-k3 line 1", "nikalo": {"v": "chalti", "t": 2}}])
        self.assertIn("marked anumaan", " ".join(gati.jaanch(bad)))
        says = ["Train platform se chal padti hai.", "Dheere dheere tez hoti jaati hai."]
        script = {"parts": [{"points": [{"id": "2.1-k3", "says": says}]}]}
        question = {"heading": {"section": "2.1"}, "course": "Physics", "teacher_lines": [{"roman": x, "point": "2.1-k3"} for x in says]}
        with mock.patch.object(gati, "sab", lambda: ["a"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            plan["dekha_se"] = {}
            film = {"shots": [{"id": "S1", "place": manch.WORLD + "Chal padti gaadi", "visual": {"type": "photo"},
                               "sentences": [{"roman": x} for x in says]}]}
            shot = manch.apply(film, plan)["shots"][0]
        self.assertTrue(shot["visual"]["manch"]["movers"][0]["anumaan"])
        self.assertIn("train", shot["sentences"][0]["stage_texts"])
        self.assertFalse([x for x in shot["sentences"][0]["stage_texts"] if "km/h" in x])
        marks = shot["visual"]["manch"]["marks"]                                     # no ruler, no graph (job ph18a)
        self.assertNotIn("number_line", marks)
        self.assertNotIn("graph", marks)


class Upright(unittest.TestCase):
    def test_a_ball_thrown_up_stands_on_end_watched_whole(self):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "u", "naam": "u", "heading": ["2.4"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"gend": {"naam": "Ball (Example 2.3)", "chhota": "gend"}},
                 "gati": {"gend": [{"t": [0, 5], "x0": 25, "v0": 20, "a": -10}]},
                 "drishya": [{"naam": "Imarat se upar phenki gend", "cheez": ["gend"], "jagah": "imarat", "kahan": ["2.4-k3 lines 1-2"],
                              "sthir": [{"naam": "imarat", "x": ["0", "25"]}]}]}
        self.assertEqual(gati.jaanch(model), [])
        says = ["Gend 25 m oonchi imarat se 20 m/s se upar phenki.", "Woh upar jaakar wapas zameen par girti hai."]
        script = {"parts": [{"points": [{"id": "2.4-k3", "says": says}]}]}
        question = {"heading": {"section": "2.4"}, "course": "Physics", "teacher_lines": [{"roman": x, "point": "2.4-k3"} for x in says]}
        with mock.patch.object(gati, "sab", lambda: ["u"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            self.assertEqual([p["id"] for p in manch.pictures(plan)], ["plate-imarat", "ball-red"])   # the building is the plate
            self.assertEqual(plan.get("waiting") or [], [])
            plan["dekha_se"] = {}
            film = {"shots": [{"id": "S1", "place": manch.WORLD + "Imarat se upar phenki gend", "visual": {"type": "photo"},
                               "sentences": [{"roman": x} for x in says]}]}
            form = manch.apply(film, plan)["shots"][0]["visual"]["manch"]
            with tempfile.TemporaryDirectory() as d:
                from PIL import Image
                Image.new("RGB", (800, 450), (150, 190, 230)).save(Path(d) / "plate.png")
                Image.new("RGB", (60, 60), (255, 255, 255)).save(Path(d) / "ball.png")
                stage = manch.stage(form, {"plate-imarat": Path(d) / "plate.png", "ball-red": Path(d) / "ball.png"}, model)
        self.assertEqual(form["cams"], [{"line": 0, "mode": "fixed", "c": 0, "w": 55.0}])
        self.assertNotIn("number_line", form["marks"])
        self.assertEqual((stage["axis"], stage["tracks"], stage["plate_span"]), ("y", {"near": 0.9}, 55.0))
        self.assertEqual((form["fixtures"], stage["roof_m"]), ([], 25.0))           # as tall as the model's building

    def form(self, says, **aur):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "u", "naam": "u", "heading": ["2.4"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"gend": {"naam": "Ball (Example 2.3)", "chhota": "gend"}}, "gati": {"gend": [{"t": [0, 5], "x0": 25, "v0": 20, "a": -10}]},
                 "drishya": [{"naam": "Imarat se upar phenki gend", "cheez": ["gend"], "jagah": "imarat", "kahan": [f"2.4-k3 lines 1-{len(says)}"], "sthir": [{"naam": "imarat", "x": ["0", "25"]}], **aur}]}
        script = {"parts": [{"points": [{"id": "2.4-k3", "says": says}]}]}
        question = {"heading": {"section": "2.4"}, "course": "Physics", "teacher_lines": [{"roman": x, "point": "2.4-k3"} for x in says]}
        with mock.patch.object(gati, "sab", lambda: ["u"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            plan["dekha_se"] = {}
            film = {"shots": [{"id": "S1", "place": manch.WORLD + "Imarat se upar phenki gend", "visual": {"type": "photo"}, "sentences": [{"roman": x} for x in says]}]}
            return manch.apply(film, plan)["shots"][0]["visual"]["manch"]

    def test_the_clock_stops_when_what_falls_has_landed(self):
        # 2.4 g line 46: over "paanch second" the clock said 14.5 s and the ball had long been on the ground
        says = ["2 s + 3 s = 5 s: paanch second mein gend zameen se takrati hai."]
        self.assertEqual(self.form(says)["hold"], 5.0)
        last = self.form(says, t_par={"t": "5", "kahan": "2.4-k3 line 1"})                                  # its one moment is the end: the whole fall is seen up to it
        self.assertEqual((last["fit"], last.get("anchors"), last.get("hold")), ([0.0, 5.0], None, None))

    def test_the_height_has_the_letter_that_the_lines_use(self):
        from bie.brain import manch
        self.assertEqual(self.form(["Gend y₀ = 25 m se phenki, aur y badhta hai.", "Phir y ghatta hai."])["marks"]["graph"]["title"], "y–t graph")
        self.assertEqual(self.form(["Gend 25 m oonchi imarat se 20 m/s se upar phenki."])["marks"]["graph"]["title"], "x–t graph")
        self.assertEqual(manch.dhuri({"shots": [{"sentences": [{"roman": "x = 5 m aur y dono; x phir"}]}]}), "x")

    def test_only_a_motion_that_still_changes_its_speed_stops_the_clock(self):
        from bie.brain import manch
        model = {"gati": {"t": [{"t": [0, 60], "x0": 0, "v0": 20, "a": 0}], "g": [{"t": [0, 5], "x0": 25, "v0": 20, "a": -10}]}, "cheezein": {"t": {}, "g": {}}}
        self.assertEqual([manch.rukta_nahi(model, *x) for x in ((["t"], 60), (["g"], 5), (["g"], 60), ([], 5), (["nahi"], 5))], [False, True, False, False, False])


class Scenes(unittest.TestCase):
    def test_a_models_scenes_are_checked(self):
        from bie.brain.saancha import gati
        model = gati.lao("keph102_2_1")
        self.assertEqual(gati.drishya_problems(model), [])
        bad = dict(model, drishya=[{"naam": "x", "cheez": ["cycle"], "jagah": "chand", "kahan": ["2.1-k6"],
                                    "t_par": {"kahan": "2.1-k9 line 1", "t": "abc"}, "sthir": [{"naam": "pul", "x": ["5", "1"]}]}])
        found = " | ".join(gati.drishya_problems(bad))
        for what in ("cycle is not among", "jagah 'chand'", "no script line", "anchor names a line", "anchor's time",
                     "fixed thing 'pul'"):
            self.assertIn(what, found)


class Exam(unittest.TestCase):
    def test_the_exam_reads_what_the_stage_shows(self):
        from bie.brain import imtihaan
        film = {"shots": [{"id": "S1", "visual": {"type": "manch"},
                           "sentences": [{"roman": "a", "stage_texts": ["aapki train: 100 km/h"]}]}]}
        asked = [{"id": "q", "line": 1, "checks": [{"kind": "shows", "word": "100 km/h"}]}]
        self.assertEqual(imtihaan.ask(film, {}, asked)["passed"], ["q"])


class TaughtByPh13d(unittest.TestCase):
    """Job ph13d (BIE's first 2.1d film on the manch, 26 December 2026): what its review found, fixed in code."""

    def film(self):
        from bie.brain import manch
        question, script = two_one()
        plan = manch.plan(question, script, "Physics")
        rows = [{"duniya": "Apni khidki se" if "khidki" in x["roman"] else "Do patriyan"} for x in question["teacher_lines"]]
        manch.on_stage({"lines": rows, "duniya": []}, plan)
        text = [x["roman"] for x in question["teacher_lines"]]
        same, back = plan["scenes"][:2]
        film = {"shots": [{"id": f"S{n}", "place": manch.WORLD + s["naam"], "visual": {"type": "photo"},
                           "sentences": [{"roman": text[i]} for i in s["lines"]]} for n, s in enumerate((same, back), 1)]}
        return manch.apply(film, plan)

    def test_the_train_from_the_other_side_faces_its_way_and_riding_keeps_the_other_in_frame(self):
        one, two = (s["visual"]["manch"] for s in self.film()["shots"])
        self.assertEqual([m.get("faces") for m in two["movers"]], [None, "left"])       # engine first, body behind
        ride = next(c for c in one["cams"] if c["mode"] == "follow")
        self.assertEqual(ride["frame"], ["bagal"])

    def test_the_gap_line_measures_between_the_fronts_and_minus_points_back(self):
        shot = self.film()["shots"][0]
        form, said = shot["visual"]["manch"], [s["roman"] for s in shot["sentences"]]
        gap = said.index("Har ghante woh 20 km peeche ho jaati hai.")
        self.assertEqual(form["marks"]["gap"], {"lines": [gap], "a": "apni", "b": "bagal"})
        cam = next(c for c in form["cams"] if c["line"] == gap)
        self.assertEqual((cam["look"], cam["movers"]), ("fronts", ["apni", "bagal"]))
        back = said.index("Minus yaani peeche ki taraf.")
        self.assertEqual(form["marks"]["number_line"]["minus"], [back])
        self.assertNotIn(said.index("Yahan 80 minus 100, yaani minus 20 km per ghanta."), form["marks"]["number_line"]["minus"])
        self.assertIn("doori: aapki train se doosri train", shot["sentences"][gap]["stage_texts"])
        self.assertIn("− disha", shot["sentences"][back]["stage_texts"])
        from bie.brain import manch
        self.assertTrue(manch.PLUS.search("Ise number line par likho: apni train ki disha ko plus maano."))

    def test_a_line_on_a_fact_between_two_movers_watches_both(self):
        shot = self.film()["shots"][1]
        form = shot["visual"]["manch"]
        card = next(c for c in form["cards"] if "180" in c["text"])
        cam = [c for c in form["cams"] if c["line"] <= card["line"]][-1]
        self.assertEqual(sorted(cam["movers"]), ["apni", "ulti"])

    def test_the_manchs_own_lines_are_not_gaps_and_its_shots_pass_the_picture_checks(self):
        from bie.brain import manch
        chhaya = {"lines": [{"n": 1, "duniya": manch.WORLD + "Do trainein"}, {"n": 2, "duniya": "Station"}]}
        gaps = ["world 'Manch: Do trainein': no map", "line 1: aana-jaana, but none of ['Train'] is a thing BIE can move",
                "line 2: naapna, but the map gives no two levels to measure between"]
        self.assertEqual(manch.off_stage_gaps(gaps, chhaya), gaps[2:])
        film = self.film()
        film["shots"][0]["aside"] = True                       # the chhaya's everyday example: an aside, on the manch
        self.assertEqual(studio_film.still_line_problems(film), [])
        self.assertEqual(studio_film.place_problems(film), [])
        self.assertFalse([p for p in studio_film.teaching_problems(film, {}) if "everyday picture" in p])
        self.assertEqual(studio_film.time_mark({"roman": "Gend 10 km per ghanta se aage ludhkaiye."}), "")
        self.assertEqual(studio_film.time_mark({"roman": "Isme kai hafte lagte hain."}), "kai hafte")
        self.assertEqual(studio_film.time_mark({"roman": "Earth lagbhag 30 km har second chalti hai."}), "")   # job ph18f
        # a date is no span, and a number of two words is read whole (job ph19-k2b: "Asli mein: hazaar saal")
        self.assertEqual(studio_film.time_mark({"roman": "Lagbhag dhai hazaar saal pehle Zeno ne poocha."}), "")
        self.assertEqual(studio_film.time_mark({"roman": "350 saal pehle Newton aur Leibniz ne calculus banaya."}), "")
        self.assertEqual(studio_film.time_mark({"roman": "Pahad ko banne mein dhai hazaar saal lage."}), "dhai hazaar saal")

    def test_a_card_whose_words_say_behind_gives_the_distance_alone(self):
        from bie.brain import manch
        self.assertEqual(manch._card({"kya": "tab aakhri dibba pul se peeche", "kitna": "-200", "ikai": "m"}),
                         "tab aakhri dibba pul se peeche: 200 m")
        self.assertEqual(manch._card({"kya": "ulti train ki velocity", "kitna": "-20", "ikai": "m/s"}),
                         "ulti train ki velocity: −20 m/s")                    # a velocity keeps its sign


class BIEsOwnModels(unittest.TestCase):
    """BIE's own gati models of 2.1 and 2.2 (jobs ph15 and ph14, 26 December 2026) in the film line."""

    def test_a_farmer_by_the_track_is_a_named_mark_and_a_gaadi_on_rails_is_a_train(self):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "r", "naam": "r", "heading": ["2.1"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"gaadi": {"naam": "Station par ruki gaadi jo chal padti hai", "chhota": "gaadi"}},
                 "gati": {"gaadi": [{"t": [0, 10], "x0": 0, "v0": 0, "a": 1}]},
                 "drishya": [{"naam": "Station se chali gaadi", "cheez": ["gaadi"], "jagah": "rail2",
                              "kahan": ["2.1-k5 lines 1-3"], "sthir": [{"naam": "kisaan", "x": ["40", "42"]}]}]}
        self.assertEqual(gati.jaanch(model), [])
        says = ["Station par gaadi khadi hai. Woh chal padti hai.", "Kisaan ke saamne se nikalti hai."]
        script = {"parts": [{"points": [{"id": "2.1-k5", "says": says}]}]}
        lines = [{"roman": x, "point": "2.1-k5"} for x in ("Station par gaadi khadi hai.", "Woh chal padti hai.",
                                                          "Kisaan ke saamne se nikalti hai.")]
        question = {"heading": {"section": "2.1"}, "course": "Physics", "teacher_lines": lines}
        with mock.patch.object(gati, "sab", lambda: ["r"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            self.assertEqual((plan.get("waiting") or [], plan["scenes"][0]["lines"]), ([], [0, 1, 2]))   # sentence by sentence
            self.assertEqual([p["id"] for p in manch.pictures(plan)], ["plate-rail2", "engine-red", "coach-red"])
            plan["dekha_se"] = {}
            film = {"shots": [{"id": "S1", "place": manch.WORLD + "Station se chali gaadi", "visual": {"type": "photo"},
                               "sentences": [{"roman": x["roman"]} for x in lines]}]}
            shot = manch.apply(film, plan)["shots"][0]
        form = shot["visual"]["manch"]
        self.assertEqual((form["fixtures"], form["markers"]), ([], [{"naam": "kisaan", "x": 41.0}]))
        self.assertIn("kisaan", shot["sentences"][2]["stage_texts"])
        self.assertEqual(form["movers"][0]["engine"], "engine-red")
        from bie.brain import manch
        card = manch._card({"kya": "Position ka udaharan, Delhi station se 200 km aage: aapki train ka engine 2 ghante baad",
                            "kitna": "200000", "ikai": "m", "nikalo": {"x": "gaadi", "t": "7200"}})
        self.assertTrue(card.endswith("2 ghante baad") and "…" not in card, card)  # whole, its 200 km already said
        self.assertEqual(manch._card({"kya": "Position ka udaharan, Delhi station se aage", "kitna": "200000", "ikai": "m",
                                      "nikalo": {"x": "gaadi", "t": "7200"}}, "km/h"),
                         "Position ka udaharan, Delhi station se aage: 200 km (2 ghante par)")   # job ph18b: the moment named

class TaughtByPh16(unittest.TestCase):
    """Job ph16 (2.1d made again, 26 December 2026) and Claude's preview of 2.1d from BIE's own model."""

    def test_the_far_track_is_spread_so_a_far_train_shows_over_a_near_one(self):
        from PIL import Image as Img
        from bie.brain import manch
        plate = Img.new("RGB", (1600, 900), (120, 160, 90))
        out, lines = manch.spread_tracks(plate, {"near": 0.60, "far": 0.58}, 0.05)
        self.assertAlmostEqual(lines["near"] - lines["far"], 0.05, delta=0.002)
        self.assertEqual(out.size, plate.size)
        self.assertEqual(manch.spread_tracks(plate, {"near": 0.60, "far": 0.50}, 0.05)[1]["far"], 0.50)   # wide enough

    def test_numbers_wait_for_the_first_line_that_says_one_and_a_train_without_a_length_gets_one(self):
        from bie.brain import manch
        question, script = two_one()
        plan = manch.plan(question, script, "Physics")
        rows = [{"duniya": "Do patriyan"} for _ in question["teacher_lines"]]
        manch.on_stage({"lines": rows, "duniya": []}, plan)
        text = [x["roman"] for x in question["teacher_lines"]]
        back = plan["scenes"][1]
        film = {"shots": [{"id": "S2", "place": manch.WORLD + back["naam"], "visual": {"type": "photo"},
                           "sentences": [{"roman": text[i]} for i in back["lines"]]}]}
        shot = manch.apply(film, {"scenes": [back], "dekha_se": {}})["shots"][0]
        form = shot["visual"]["manch"]
        first = next(k for k, s in enumerate(shot["sentences"]) if any(ch.isdigit() for ch in s["roman"]))
        self.assertEqual(form["numbers_from"], first)
        self.assertNotIn("km/h", " ".join(shot["sentences"][0]["stage_texts"]))     # "Ab wahi train ulti disha se aaye?"
        self.assertIn("km/h", " ".join(shot["sentences"][first]["stage_texts"]))
        self.assertEqual(manch._card({"kya": "ulti train ki velocity", "kitna": "-200/9", "ikai": "m/s"}, "km/h"),
                         "ulti train ki velocity: −80 km/h")                          # in the scene's unit
        self.assertEqual(manch._card({"kya": "Aapki train 100 km per ghanta", "kitna": "250/9", "ikai": "m/s"}),
                         "Aapki train 100 km per ghanta")                             # its number not said twice

class TaughtByPh18c(unittest.TestCase):
    """Job ph18c (2.1c from BIE's own model): the clock never runs past the script's last told moment."""

    def scene(self, anchored):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "s", "naam": "s", "heading": ["2.1"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"gaadi": {"naam": "Station se chali gaadi", "chhota": "gaadi"}},
                 "gati": {"gaadi": [{"t": [0, 54], "x0": 0, "v0": 0, "a": 1}]},
                 "likha": [{"kya": "3 second mein gaadi 4.5 metre", "kitna": "4.5", "ikai": "m", "kahan": "2.1-k5 line 2",
                            "nikalo": {"x": "gaadi", "t": 3}},
                           {"kya": "Aam galat andaaza: script kehti hai 3 m", "kitna": "4.5", "ikai": "m",
                            "kahan": "2.1-k5 line 3", "nikalo": {"x": "gaadi", "t": 3}}],
                 "drishya": [dict({"naam": "Chali gaadi", "cheez": ["gaadi"], "jagah": "rail2", "kahan": ["2.1-k5 lines 1-4"]},
                                  **({"t_par": {"kahan": "2.1-k5 line 2", "t": "3"}} if anchored else {}))]}
        self.assertEqual(gati.jaanch(model), [])
        says = ["Gaadi station se chalti hai.", "3 second mein woh 4.5 metre jaati hai.", "Kai log 3 metre sochte hain.",
                "Velocity har second 1 badhti hai."]
        script = {"parts": [{"points": [{"id": "2.1-k5", "says": says}]}]}
        question = {"heading": {"section": "2.1"}, "course": "Physics", "teacher_lines": [{"roman": x, "point": "2.1-k5"} for x in says]}
        with mock.patch.object(gati, "sab", lambda: ["s"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            plan["dekha_se"] = {}
            film = {"shots": [{"id": "S1", "place": manch.WORLD + "Chali gaadi", "visual": {"type": "photo"},
                               "sentences": [{"roman": x} for x in says]}]}
            return manch.apply(film, plan)["shots"][0]["visual"]["manch"]

    def test_the_voice_runs_over_the_told_stretch_or_the_clock_stops_at_it(self):
        loose = self.scene(False)
        self.assertEqual(loose["fit"], [0.0, 3.0])
        self.assertFalse([c for c in loose["cards"] if "script kehti" in c["text"]])     # a note is never a card
        anchored = self.scene(True)
        self.assertEqual(anchored["hold"], 3.0)

    def test_a_motion_that_goes_on_as_told_is_never_held(self):
        # job ph19-k1b (2.1d): a hold at the anchor's own 60 s froze both trains for 8 lines
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"gati": {"t": [{"t": [0, 3600], "x0": 0, "v0": "250/9", "a": 0}],
                          "c": [{"t": [0, 10], "x0": 0, "v0": 0, "a": 1}]}, "cheezein": {"t": {}, "c": {}}}
        self.assertTrue(manch.uniform_after(model, ["t"], 60))
        self.assertFalse(manch.uniform_after(model, ["c"], 3))
        self.assertFalse(manch.uniform_after(model, ["t", "c"], 3))

    def test_a_line_of_boxes_or_a_school_stays_in_its_own_world(self):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"cheezein": {"gaadi": {"naam": "Station par ruki gaadi jo chal padti hai", "chhota": "gaadi"}}}
        rows = [{"duniya": "Chal padti gaadi", "cheezein": ["Train", "Ghadi"]},
                {"duniya": "Chal padti gaadi", "cheezein": ["Velocity ki pankti", "Position ki pankti"]},
                {"duniya": "Teen dabbe", "cheezein": ["Position ka dabba", "Velocity ka dabba"]},
                {"duniya": "Teen dabbe", "cheezein": ["Acceleration ka dabba", "Ghadi"]},
                {"duniya": "School", "cheezein": ["School uniform", "Acceleration ka dabba"]},
                {"duniya": "Kisaan ka khet", "cheezein": ["Kisaan", "Khet", "Patri"]}]
        scene = {"naam": "Chali gaadi", "model": "s", "cheez": ["gaadi"], "lines": list(range(6))}
        with mock.patch.object(gati, "lao", lambda name: model):
            self.assertEqual(manch.elsewhere(scene, rows), {2, 3, 4})       # the field and its track stay on the stage
            plan = {"scenes": [scene]}
            out = manch.on_stage({"lines": rows, "duniya": []}, plan)
        self.assertEqual([r["duniya"].startswith(manch.WORLD) for r in out["lines"]], [True, True, False, False, False, True])

class TaughtByPh18d(unittest.TestCase):
    """Job ph18d (2.1d): the planner's fixes reach the manch's written rules."""

    def test_a_fixed_line_no_longer_writes_the_old_rule(self):
        from bie.brain import manch
        rows = [{"duniya": "Patri", "shape": "sutra", "dekhna": 'card "−80 − 100 = ?"'},
                {"duniya": "Patri", "shape": "chal", "dekhna": "train chalti"}]
        plan = {"scenes": [{"naam": "Ulti disha", "lines": [0, 1]}]}
        staged = manch.on_stage({"lines": rows, "duniya": []}, plan)
        self.assertEqual(plan["sutra"], {"0": "−80 − 100 = ?"})
        fixed = dict(staged, lines=[dict(staged["lines"][0], dekhna='card "Aapke hisaab se: ? km/h"'), staged["lines"][1]])
        again = manch.reread(plan, fixed)
        self.assertEqual(again["sutra"], {"0": "Aapke hisaab se: ? km/h"})               # the old one gave lines 12-13 away
        self.assertEqual(again["dekha_se"], plan["dekha_se"])                            # the worlds stay
        plain = dict(staged, lines=[dict(staged["lines"][0], dekhna="dono trainen milti"), staged["lines"][1]])
        self.assertNotIn("0", manch.reread(plan, plain).get("sutra") or {})             # no rule left to write

class TaughtByPh18e(unittest.TestCase):
    """Job ph18e (2.1e): the clock goes forward with the lines; a comparison is not a ride; a sum is a card's working."""

    def test_the_clock_never_goes_back_and_a_supposition_is_no_moment(self):
        from bie.brain import manch
        # the bridge: t_par 0 s at line 3; a supposition's 20 s at line 1 must not stand before it
        self.assertEqual(manch.forward((3, 0.0), [(1, 20.0), (4, 20.0), (5, 30.0), (7, 50.0), (8, 20.0), (8, 50.0)]),
                         [(3, 0.0), (4, 20.0), (5, 30.0), (7, 50.0)])                    # line 8's 50 s: clock runs on
        self.assertEqual(manch.forward(None, [(2, 5.0), (3, 1.0), (4, 9.0)]), [(2, 5.0), (4, 9.0)])
        self.assertTrue(manch.SUPPOSE.search("Bindu maan kar 400 metre, yaani 20 second"))
        self.assertTrue(manch.SUPPOSE.search("Train ko bindu maano toh"))
        self.assertFalse(manch.SUPPOSE.search("Engine pul par chadhta hai, tab ghadi 0 second par hai"))

    def test_a_comparison_with_the_train_does_not_ride_it(self):
        from bie.brain import manch
        self.assertFalse(manch.RIDE.search("280 m ki lakeer train ki 600 m lambai ke bagal mein: lakeer train se chhoti"))
        self.assertTrue(manch.RIDE.search("train se bahar dekho"))

    def test_a_short_window_inside_a_long_trip_is_its_lines_own_time(self):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "w", "naam": "w", "heading": ["2.1"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"aapki": {"naam": "Aapki train, 100 km per ghanta", "chhota": "aapki train", "lambai": "600"}},
                 "gati": {"aapki": [{"t": [0, 50400], "x0": 0, "v0": "250/9", "a": 0}]},
                 "likha": [{"kya": "Das second mein train lagbhag 280 metre", "kitna": "277.8", "ikai": "m", "chhoot": "0.05",
                            "kahan": "2.1-k7 line 2", "nikalo": {"doori": "aapki", "t": [3600, 3610]}}],
                 "drishya": [{"naam": "Das second", "cheez": ["aapki"], "jagah": "rail2", "kahan": ["2.1-k7 lines 1-3"]}]}
        self.assertEqual(gati.jaanch(model), [])
        says = ["Ab sirf das second dekho.", "Das second mein train lagbhag 280 metre chalti hai.", "Apni lambai se bhi kam."]
        script = {"parts": [{"points": [{"id": "2.1-k7", "says": says}]}]}
        question = {"heading": {"section": "2.1"}, "course": "Physics", "teacher_lines": [{"roman": x, "point": "2.1-k7"} for x in says]}
        with mock.patch.object(gati, "sab", lambda: ["w"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            self.assertEqual(plan["scenes"][0]["moments"], [[1, "3600.0"], [2, "3610.0"]])

    def test_a_line_that_takes_the_train_as_a_point_draws_a_dot_and_the_bridge_starts_with_it_coming(self):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "p", "naam": "p", "heading": ["2.1"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"pultrain": {"naam": "600 metre lambi train", "chhota": "train", "lambai": "600"}},
                 "gati": {"pultrain": [{"t": [-30, 90], "x0": "-600", "v0": "20", "a": "0"}]},
                 "likha": [{"kya": "Engine pul par chadhta hai, tab ghadi 0 second par hai", "kitna": "0", "ikai": "s",
                            "kahan": "2.1-k8 line 3", "nikalo": {"kab": "pultrain", "x": 0}}],
                 "drishya": [{"naam": "Pul", "cheez": ["pultrain"], "jagah": "pul", "kahan": ["2.1-k8 lines 1-4"],
                              "t_par": {"kahan": "2.1-k8 line 3", "t": "0"}, "sthir": [{"naam": "pul", "x": ["0", "400"]}]}]}
        self.assertEqual(gati.jaanch(model), [])
        says = ["Ek train 600 metre lambi hai.", "Train ko bindu maano, toh 20 second.", "Engine pul par chadhta hai, tab ghadi 0 second par hai.",
                "Isliye is sawaal mein woh bindu nahi hai."]
        script = {"parts": [{"points": [{"id": "2.1-k8", "says": says}]}]}
        question = {"heading": {"section": "2.1"}, "course": "Physics", "teacher_lines": [{"roman": x, "point": "2.1-k8"} for x in says]}
        with mock.patch.object(gati, "sab", lambda: ["p"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            plan["dekha_se"] = {}
            film = {"shots": [{"id": "S1", "place": manch.WORLD + "Pul", "visual": {"type": "photo"},
                               "sentences": [{"roman": x} for x in says]}]}
            shot = manch.apply(film, plan)["shots"][0]
        form = shot["visual"]["manch"]
        self.assertEqual(form["dot"], [1])                                       # "bindu nahi" brings the body back
        self.assertIn("bindu", shot["sentences"][1]["stage_texts"])
        first = form["anchors"][0]
        self.assertEqual(first["line"], 0)                                       # the train comes into the bridge's look
        edge = form["cams"][0]["c"] - form["cams"][0]["w"] / 2
        self.assertLess(abs(float(gati.x(model, "pultrain", first["t"])) - edge), 1.0)

    def test_only_a_sum_in_brackets_is_a_cards_working(self):
        from bie.brain import manch
        self.assertEqual(manch._card({"kya": "Engine pul par chadhta hai (x = 0), tab ghadi 0 second par hai", "kitna": "0",
                                      "ikai": "s", "nikalo": {"kab": "t", "x": 0}}),
                         "Engine pul par chadhta hai, tab ghadi 0 second par hai")
        self.assertEqual(manch._card({"kya": "Das second mein (250/9 x 10 = 277.8 metre)", "kitna": "277.8", "ikai": "m"}),
                         "250/9 x 10 = 277.8 metre")

class TaughtByPh19b(unittest.TestCase):
    """Job ph19b (2.2b): a short motion replays though anchored, and a line's said moments draw their chords."""

    def test_the_camera_clicks_draw_their_chords_and_the_car_keeps_moving(self):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = {"schema": "bie.gati/1", "id": "c", "naam": "c", "heading": ["2.2"], "ikai": {"x": "m", "t": "s"},
                 "cheezein": {"gaadi": {"naam": "Seedhi sadak par gaadi, x = 0.08 t³", "chhota": "gaadi"}},
                 "gati": {"gaadi": [{"t": [0, 6], "x": ["0", "0", "0", "2/25"]}]},          # as BIE's 2.2 model writes it
                 "drishya": [{"naam": "Do click", "cheez": ["gaadi"], "jagah": "sadak", "kahan": ["2.2-k4 lines 1-6"],
                              "t_par": {"kahan": "2.2-k4 line 2", "t": "3"}}]}
        self.assertEqual(gati.jaanch(model), [])
        says = ["Sadak ke kinare ek camera hai, jo chalti gaadi ki do photo kheenchta hai.",
                "Pehli click 3 second par hoti hai aur doosri 5 second par.",
                "Toh Δx ÷ Δt un 2 second ki average velocity hai.",
                "Pehle 3.5 aur 4.5 second par, phir 3.9 aur 4.1 second par.",
                "Dekho, ek had ke baad gap aur chhota karo, tab bhi number lagbhag nahi badalta.",
                "Wahi tika hua number 4 second wale pal ki velocity hai, aur aaj ki poori baat ki chaabi yahi hai."]
        script = {"parts": [{"points": [{"id": "2.2-k4", "says": says}]}]}
        question = {"heading": {"section": "2.2"}, "course": "Physics", "teacher_lines": [{"roman": x, "point": "2.2-k4"} for x in says]}
        with mock.patch.object(gati, "sab", lambda: ["c"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            plan["dekha_se"] = {}
            film = {"shots": [{"id": "S1", "place": manch.WORLD + "Do click", "visual": {"type": "photo"},
                               "sentences": [{"roman": x} for x in says]}]}
            form = manch.apply(film, plan)["shots"][0]["visual"]["manch"]
        self.assertTrue(form.get("loop"))
        self.assertNotIn("anchors", form)
        marks = {(g["line"], g["kind"], g.get("t"), g.get("t1"), g.get("t2")) for g in form["marks"]["graph"]["marks"]}
        self.assertTrue({(1, "point", 3.0, None, None), (1, "point", 5.0, None, None),            # two clicks, two points
                         (2, "secant", None, 3.0, 5.0),            # their chord on the line that says the average (k2a, k2b)
                         (3, "secant", None, 3.5, 4.5), (3, "secant", None, 3.9, 4.1), (5, "tangent", 4.0, None, None)} <= marks)
        self.assertNotIn((1, "secant", None, 3.0, 5.0), marks)
        self.assertFalse([m for m in marks if m[0] == 2 and m[1] != "secant"])                      # "un 2 second" is a stretch, no moment
        # job ph20-a: "gap aur chhota karo, tab bhi number nahi badalta" had a still graph; now the chord goes on closing
        self.assertIn((4, "secant", None, 3.99, 4.01), marks)
        self.assertEqual(form["marks"]["graph"]["big"], [2, 3, 4, 5])                                # the graph is the picture there
        self.assertEqual((form["loop_from"], form["loop_to"]), (1.5, 6.0))                           # no two seconds of a standing car
        self.assertLess(form["cams"][0]["w"], 26)

    def test_a_line_that_brings_two_moments_together_closes_the_chord(self):
        from bie.brain import manch
        g = lambda line, a, b: {"line": line, "kind": "secant", "mover": "car", "t1": a, "t2": b}
        said = lambda *x: [{"roman": r} for r in x]
        lines = said("Average nikalo.", "Dono click ko 4 second ki taraf paas laao.", "Pehle 3.5 aur 4.5 second par.",
                     "Gap jitna chhota, raftaar badalne ka mauka utna kam.", "Gaadi laal hai.")
        got = manch.closing(lines, [g(0, 3, 5), g(2, 3.5, 4.5)])
        self.assertEqual([(x["line"], x["t1"], x["t2"], x.get("again")) for x in got],
                         [(1, 3.5, 4.5, None), (3, 3.5, 4.5, [3, 5])])          # to the next named one; else the whole way again
        self.assertEqual(manch.closing(lines, []), [])
        self.assertEqual(manch.graph_big(lines, [], [4]), [4])

class TaughtByPh19a(unittest.TestCase):
    """Job ph19a (2.2a): the pole's short trip watched from one place; the highway's clock not started at its end."""

    def model(self):
        m = json.loads((ROOT / "bie" / "brain" / "saancha" / "gati_namune" / "keph102_2_2.json").read_text(encoding="utf-8"))
        return m

    def run_scene(self, model, scene, says, point):
        from unittest import mock
        from bie.brain import manch
        from bie.brain.saancha import gati
        model = dict(model, drishya=[scene])
        script = {"parts": [{"points": [{"id": point, "says": says}]}]}
        question = {"heading": {"section": "2.2"}, "course": "Physics", "teacher_lines": [{"roman": x, "point": point} for x in says]}
        with mock.patch.object(gati, "sab", lambda: ["m"]), mock.patch.object(gati, "lao", lambda name: model):
            plan = manch.plan(question, script, "Physics")
            plan["dekha_se"] = {}
            film = {"shots": [{"id": "S1", "place": manch.WORLD + scene["naam"], "visual": {"type": "photo"},
                               "sentences": [{"roman": x} for x in says]}]}
            return plan, manch.apply(film, plan)["shots"][0]["visual"]["manch"]

    def test_the_pole_and_the_whole_short_trip_are_in_one_look(self):
        m = self.model()
        scene = {"naam": "Khamba", "cheez": ["khambagaadi"], "jagah": "sadak", "kahan": ["2.2-k2 lines 1-4"]}
        says = ["Bijli ka khamba origin O hai.", "Gaadi khambe se 20 m daayein hai.", "Woh 50 m tak jaati hai.",
                "Phir wapas 30 m par aati hai."]
        plan, form = self.run_scene(m, scene, says, "2.2-k2")
        (cam,) = form["cams"]
        self.assertEqual(cam["mode"], "fixed")
        self.assertLess(cam["c"] - cam["w"] / 2, 0.0)                                  # O in view
        self.assertGreater(cam["c"] + cam["w"] / 2, 50.0)                              # and the far end of the trip

    def test_the_trips_end_said_first_does_not_start_the_clock(self):
        m = self.model()
        m["likha"] = [f for f in m["likha"] if f["kahan"].startswith("2.2-k3")]
        scene = {"naam": "Highway", "cheez": ["highway"], "jagah": "sadak", "kahan": ["2.2-k3 lines 5-10"]}
        says = ["x"] * 4 + ["Do shehar 200 km door hain; gaadi ko 4 ghante lage.", "Average velocity 50 km per ghanta.",
                            "Par safar mein raftaar badalti rahi.", "Signal par sui 0, highway par 80, bheed mein 30.",
                            "Speedometer us pal ki tezi batata hai.", "Average poore safar ka hota hai."]
        plan, form = self.run_scene(m, scene, says, "2.2-k3")
        self.assertNotIn(14400.0, [float(x[1]) for x in plan["scenes"][0]["moments"]])
        self.assertTrue(all(a["t"] < 14000 for a in form.get("anchors") or []))

class Built(unittest.TestCase):
    def test_the_player_draws_the_stage_and_its_clock_runs(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        import film_build
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            pics = pictures_in(base)
            (base / "film.json").write_text(json.dumps(film_with(SCENE), ensure_ascii=False), encoding="utf-8")
            (base / "spec.json").write_text(json.dumps({"film": "film.json", "out": "out", "cache": "cache",
                                                        "manch_pictures": {k: p.name for k, p in pics.items()}}),
                                            encoding="utf-8")
            report = film_build.build(base / "spec.json")
            self.assertEqual(report["missing"], [])
            page = Path(report["page"])
            data = page.read_text(encoding="utf-8")
            self.assertIn('"stage"', data)
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                tab = browser.new_page(viewport={"width": 1280, "height": 900})
                errors = []
                tab.on("pageerror", lambda e: errors.append(str(e)))
                tab.goto(page.as_uri())
                tab.wait_for_timeout(600)
                tab.click("#play")
                shots = []
                for wait in (1.2, 2.4):
                    time.sleep(wait)
                    shots.append(tab.locator("#world canvas.mstage").screenshot())
                browser.close()
            self.assertEqual(errors, [])
            from io import BytesIO
            from PIL import Image
            first, second = (Image.open(BytesIO(s)).convert("RGB") for s in shots)
            w, h = first.size
            for y in (0.1, 0.5, 0.95):                                       # sky, tracks and crop all drawn
                self.assertGreater(sum(first.getpixel((w // 2, int(y * h)))), 90, y)
            clock = (0, 0, int(w * 0.25), int(h * 0.16))                    # the clock and the view in the corner
            self.assertNotEqual(first.crop(clock).tobytes(), second.crop(clock).tobytes())

    def test_the_player_faces_frames_and_starts_as_the_model_does(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        import film_build
        scene = dict(SCENE, movers=[dict(SCENE["movers"][0]), dict(SCENE["movers"][1], faces="left")],
                     cams=[{"line": 0, "mode": "ground", "w": 120, "movers": ["apni", "bagal"], "look": "fronts"}],
                     anchors=[{"line": 1, "t": 1.0}], marks=dict(SCENE.get("marks") or {}, gap={"lines": [0], "a": "apni", "b": "bagal"}),
                     markers=[{"naam": "kisaan", "x": 20.0}])
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            pics = pictures_in(base)
            (base / "film.json").write_text(json.dumps(film_with(scene), ensure_ascii=False), encoding="utf-8")
            (base / "spec.json").write_text(json.dumps({"film": "film.json", "out": "out", "cache": "cache",
                                                        "manch_pictures": {k: p.name for k, p in pics.items()}}),
                                            encoding="utf-8")
            report = film_build.build(base / "spec.json")
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                tab = browser.new_page(viewport={"width": 1280, "height": 900})
                errors = []
                tab.on("pageerror", lambda e: errors.append(str(e)))
                tab.goto(Path(report["page"]).as_uri())
                tab.wait_for_timeout(600)
                tab.click("#play")
                time.sleep(1.0)
                got = tab.evaluate("""()=>{const t=stageTime(performance.now()),cam=msCam(t),m=MS.st.movers[1];
                    const X=document.createElement('canvas').getContext('2d'),b=msTrain(X,m,msX(m.id,t),cam,msV(m.id,t));
                    const wide=msFrame(['apni','bagal'],[0],120,300,null,true);
                    return {start:MS.starts[0],from:MS.span[0],front:b&&b.front,x0:b&&b.x0,zoom:(MS.st.plate_span||cam.w)/cam.w,
                            wide:wide&&wide.w}}""")
                browser.close()
            self.assertEqual(errors, [])
            self.assertGreaterEqual(got["start"], got["from"])          # never before the model's first piece
            self.assertAlmostEqual(got["front"], got["x0"], delta=1)       # facing left: its front is its left end
            self.assertIsNotNone(got["wide"])

    def test_two_marks_said_on_one_line_take_turns(self):
        """Jobs ph19-k2a and k2b (2.2b L9): the averages of 3.5-4.5 s and 3.9-4.1 s were printed over each other."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        import film_build
        mover = SCENE["movers"][1]["id"]
        graph = {"movers": [mover], "from": 0, "marks": [{"line": 1, "kind": "secant", "mover": mover, "t1": 0.5, "t2": 3.5},
                                                         {"line": 1, "kind": "tangent", "mover": mover, "t": 2.0}]}
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            pics = pictures_in(base)
            (base / "film.json").write_text(json.dumps(film_with(dict(SCENE, marks=dict(SCENE.get("marks") or {}))), ensure_ascii=False), encoding="utf-8")
            (base / "spec.json").write_text(json.dumps({"film": "film.json", "out": "out", "cache": "cache",
                                                        "manch_pictures": {k: p.name for k, p in pics.items()}}), encoding="utf-8")
            report = film_build.build(base / "spec.json")
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                tab = browser.new_page(viewport={"width": 1280, "height": 900})
                errors = []
                tab.on("pageerror", lambda e: errors.append(str(e)))
                tab.goto(Path(report["page"]).as_uri())
                tab.wait_for_timeout(600)
                tab.click("#play")
                time.sleep(0.5)
                got = tab.evaluate("""(graph)=>{const X=document.createElement('canvas').getContext('2d'),said=[];
                    const real=X.fillText.bind(X);X.fillText=(s,...r)=>{said.push(String(s));real(s,...r);};
                    MS.st.marks={graph};MS.k=1;const a=MS.voice[1],b=MS.voice[2]!=null?MS.voice[2]:MS.voiceEnd,out=[];
                    for(const p of [.1,.9]){MS.held=a+(b-a)*p;said.length=0;msGraph(X,MS.at(MS.held));out.push(said.filter(s=>/^(Δx|v =)/.test(s)).slice());}
                    return out;}""", graph)
                browser.close()
            self.assertEqual(errors, [])
            self.assertEqual([[w.split(" = ")[0] for w in x] for x in got], [["Δx/Δt"], ["v"]])

    def test_the_chord_closes_on_the_way_and_only_the_told_stretch_replays(self):
        """Job ph20-a (2.2b): "dono click paas laao" had a still graph, and the car stood still at the start of every replay."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        import film_build
        mover = SCENE["movers"][1]["id"]
        graph = {"big": [0, 1], "dx_from": 0, "marks": [{"line": 0, "kind": "secant", "mover": mover, "t1": 1.0, "t2": 3.0},
                                                       {"line": 1, "kind": "secant", "mover": mover, "t1": 1.9, "t2": 2.1, "close": True}]}
        scene = dict(SCENE, loop=True, loop_from=1.0, loop_to=3.0, marks=dict(SCENE.get("marks") or {}, graph=graph))
        scene.pop("anchors", None)
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            pics = pictures_in(base)
            (base / "film.json").write_text(json.dumps(film_with(scene), ensure_ascii=False), encoding="utf-8")
            (base / "spec.json").write_text(json.dumps({"film": "film.json", "out": "out", "cache": "cache",
                                                        "manch_pictures": {k: p.name for k, p in pics.items()}}), encoding="utf-8")
            report = film_build.build(base / "spec.json")
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                tab = browser.new_page(viewport={"width": 1280, "height": 900})
                errors = []
                tab.on("pageerror", lambda e: errors.append(str(e)))
                tab.goto(Path(report["page"]).as_uri())
                tab.wait_for_timeout(600)
                tab.click("#play")
                time.sleep(0.4)
                got = tab.evaluate("""()=>{const G=MS.st.marks.graph,a=MS.voice[1],b=MS.voice[2]!=null?MS.voice[2]:MS.voiceEnd,out=[];
                    for(const p of [0,.5,1]){MS.held=a+.16+(b-a)*.95*p;const c=msChord(G);out.push([c.t1,c.t2]);}
                    let lo=1e9,hi=-1e9;for(let v=0;v<30;v+=.1){const t=MS.at(v);lo=Math.min(lo,t);hi=Math.max(hi,t);}return {out,lo,hi};}""")
                browser.close()
            self.assertEqual(errors, [])
            wide = [b - a for a, b in got["out"]]
            self.assertAlmostEqual(wide[0], 2.0, delta=0.05)                    # it starts as the line before left it
            self.assertTrue(wide[0] > wide[1] > wide[2], wide)
            self.assertAlmostEqual(wide[2], 0.2, delta=0.02)
            self.assertAlmostEqual(got["lo"], 1.0, delta=0.02)
            self.assertAlmostEqual(got["hi"], 3.0, delta=0.02)


if __name__ == "__main__":
    unittest.main()
