"""Parts of an AI picture that move (Navin, 23 November 2026, routeS: "pressure moving rotating khulna band hona jaise
nigalna pakdna kisi jagah par chipkana"): the cutter's cleaning, checks, layers and plates (bie/brain/picture_parts.py,
with a fake SAM), the film's parts and acts and their checks, the layout checker pointing at parts, the player data, and
the films section's cutting step with a fake cutting environment. Offline; torch is never needed."""
from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import vm_studio  # noqa: E402
from bie.brain import picture_parts, studio_film  # noqa: E402
from bie.model_gateway.live.messages import strict_ready  # noqa: E402

try:
    import scipy  # noqa: F401
    HAVE_SCIPY = True
except ImportError:
    HAVE_SCIPY = False


def rect(h, w, x0, y0, x1, y1):
    m = np.zeros((h, w), dtype=bool)
    m[y0:y1, x0:x1] = True
    return m


class FakeCutter:
    """SAM stand-in: the mask is the pointed box (or a small square round the first point), with a fixed score."""

    def __init__(self):
        self.asked = []

    def look(self, image):
        self.size = image.size

    def mask(self, inside, outside, box):
        self.asked.append({"inside": inside, "outside": outside, "box": box})
        w, h = self.size
        if box:
            x0, y0, x1, y1 = box
        else:
            x, y = inside[0]
            x0, y0, x1, y1 = x - 2, y - 3, x + 2, y + 3
        return rect(h, w, int(x0 * w / 100), int(y0 * h / 100), int(x1 * w / 100), int(y1 * h / 100)), 0.9 if box else 0.8


def picture(w=200, h=100):
    a = np.zeros((h, w, 3), dtype=np.uint8)
    a[..., 0] = np.linspace(0, 255, w, dtype=np.uint8)[None, :]
    a[..., 1] = 120
    return Image.fromarray(a, "RGB")


class Cutter(unittest.TestCase):
    def test_clean_keeps_the_pointed_pieces_and_fills_holes(self):
        m = rect(50, 100, 5, 5, 30, 30) | rect(50, 100, 60, 10, 90, 40)
        m[15:20, 15:20] = False                                   # a hole in the first piece
        kept = picture_parts.clean(m, [[8, 16]])                  # a point on the first piece (x, y in percent)
        if not HAVE_SCIPY:                                        # without scipy the cut stays as SAM gave it
            self.assertTrue((kept == m).all())
            return
        self.assertTrue(kept[17, 17])                             # its hole is filled
        self.assertFalse(kept[20, 70])                            # the other piece is gone
        both = picture_parts.clean(m, [[8, 16], [75, 50]])        # a molecule: every pointed ball stays
        self.assertTrue(both[20, 70])
        molecule = picture_parts.clean(m, [[8, 16]], holes=False)
        self.assertFalse(molecule[17, 17])                        # a molecule's gaps stay open

    def test_check_cut_names_what_is_wrong(self):
        h, w = 100, 200
        self.assertIn("speck", picture_parts.check_cut(rect(h, w, 0, 0, 1, 1), [[0, 0]], None)[0])
        self.assertIn("background", picture_parts.check_cut(rect(h, w, 0, 0, 200, 60), [[10, 10]], None)[0])
        part = rect(h, w, 20, 20, 60, 60)
        self.assertEqual(picture_parts.check_cut(part, [[20, 40]], [10, 20, 30, 60]), [])
        self.assertIn("pointed points", picture_parts.check_cut(part, [[80, 80], [90, 90]], None)[0])
        self.assertIn("away from the box", picture_parts.check_cut(part, [[20, 40]], [70, 70, 95, 95])[0])

    def test_layer_is_the_part_alone_where_it_was(self):
        image = picture()
        mask = rect(100, 200, 40, 20, 80, 60)
        crop, box = picture_parts.layer(image, mask, pad=0)
        self.assertEqual(crop.mode, "RGBA")
        self.assertEqual(box, [20.0, 20.0, 40.0, 60.0])
        self.assertEqual(crop.getpixel((20, 20))[3], 255)         # inside the part: solid
        self.assertEqual(crop.getpixel((20, 20))[:3], image.getpixel((60, 40)))

    def test_layer_paints_over_what_the_part_holds(self):
        image = np.array(picture())
        image[35:45, 55:65] = (0, 0, 255)                         # a blue molecule in the part's pocket
        mask = rect(100, 200, 40, 20, 80, 60) & ~rect(100, 200, 55, 35, 65, 45)
        crop, box = picture_parts.layer(Image.fromarray(image), mask, pad=0,
                                        inner=rect(100, 200, 55, 35, 65, 45))
        r, g, b, a = crop.getpixel((20, 20))
        self.assertEqual(a, 255)
        self.assertLess(b, 100)                                   # filled from the part, not the blue molecule

    def test_fill_and_plate(self):
        rgb = np.zeros((40, 40, 3), dtype=np.uint8)
        rgb[:, :20] = 200
        rgb[:, 20:] = 100
        hole = rect(40, 40, 15, 15, 25, 25)
        filled = picture_parts.fill(rgb, hole)
        self.assertTrue((filled[~hole] == rgb[~hole]).all())      # known pixels keep their colour
        self.assertTrue(100 <= int(filled[20, 20, 0]) <= 200)     # the hole takes its surroundings' colour
        plated = np.asarray(picture_parts.plate(Image.fromarray(rgb), [hole], grow=2))
        self.assertLess(int(plated[20, 20, 0]), int(filled[20, 20, 0]))   # shaded: what a part uncovers lies in shadow
        self.assertTrue((plated[0, 0] == rgb[0, 0]).all())

    def test_cut_shot_layers_plate_and_order(self):
        cutter = FakeCutter()
        parts = [{"id": "beta", "inside": [[50, 50]], "outside": [[20, 50]], "box": [40, 30, 70, 80], "moves": True},
                 {"id": "adp", "inside": [[55, 50]], "outside": [], "box": [50, 40, 60, 60], "moves": False, "molecule": True},
                 {"id": "lost", "inside": [], "outside": [], "box": [], "moves": True}]
        done = picture_parts.cut_shot(picture(), parts, cutter)
        rows = {r["id"]: r for r in done["layers"]}
        self.assertEqual(rows["lost"]["problems"], ["the part was not found in the picture"])
        self.assertEqual(rows["beta"]["problems"], [])
        self.assertEqual([r["id"] for r in done["layers"]][:2], ["beta", "adp"])      # big parts first, held parts on top
        self.assertIsNotNone(done["plate"])                        # beta moves away, so the picture gets a plate
        molecule_asks = [a for a in cutter.asked if a["inside"] == [[55, 50]]]
        self.assertTrue(molecule_asks and all(a["box"] is None for a in molecule_asks))   # a molecule never with its box
        self.assertTrue(any(a["box"] for a in cutter.asked if a["inside"] == [[50, 50]]))
        self.assertTrue(any(not a["outside"] for a in cutter.asked if a["inside"] == [[50, 50]]))
        self.assertTrue(all([20, 50] not in a["outside"] or a["inside"] == [[50, 50]] for a in cutter.asked))

    def test_a_wheel_the_eyes_found_is_cut_as_its_disc(self):
        # aankh 3 (job b2, "turbine nhi ghumta"): the eyes found the rim, so SAM is not asked to guess the wheel
        cutter = FakeCutter()
        done = picture_parts.cut_shot(picture(), [{"id": "turbine", "inside": [[50, 50]], "outside": [[80, 50]],
                                                   "box": [40, 30, 60, 70], "moves": False, "disc": True}], cutter)
        self.assertEqual(cutter.asked, [])
        row = done["layers"][0]
        self.assertEqual((row["problems"], row["score"]), ([], 1.0))
        self.assertAlmostEqual(row["area"], 100 * 3.14159 * 20 * 20 / (200 * 100), delta=0.3)   # a circle of r = 20 px
        alpha = np.asarray(row["image"])[..., 3]
        h, w = alpha.shape
        self.assertEqual(int(alpha[h // 2, w // 2]), 255)
        self.assertEqual(int(alpha[1, 1]) + int(alpha[1, w - 2]) + int(alpha[h - 2, 1]) + int(alpha[h - 2, w - 2]), 0)
        # job b2's turbine, found by the eyes and cut as its disc, turns in the picture's plane (the player rotates it)
        from bie.brain import aankh, part_spin
        dam = Image.open(ROOT / "tests" / "fixtures" / "aankh" / "baandh-b2.jpg").convert("RGB")
        found = aankh.wheels({"at": {"turbine": [54, 63]}, "flow": {"points": [[45, 70], [54, 63], [61, 66]]}},
                             np.asarray(dam))[0]
        cut = picture_parts.cut_shot(dam, [dict(found[0], moves=False)], FakeCutter())["layers"][0]
        self.assertEqual(cut["problems"], [])
        self.assertEqual(part_spin.axis(cut["image"]), "facing")
        request = studio_film.part_requests(
            {"visual": {"type": "cutaway", "parts": [{"id": "turbine", "name": "turbine"}]},
             "sentences": [{"acts": [{"part": "turbine", "do": "spin"}]}]},
            {"turbine": {"inside": [[50, 50]], "box": [40, 30, 60, 70], "disc": True}})
        self.assertTrue(request[0]["disc"])

    def test_no_moving_part_no_plate(self):
        done = picture_parts.cut_shot(picture(), [{"id": "ring", "inside": [[50, 50]], "box": [30, 30, 70, 70],
                                                   "moves": False}], FakeCutter())
        self.assertIsNone(done["plate"])
        self.assertEqual(done["layers"][0]["problems"], [])

    def test_worker_reports_a_failed_cutter_and_writes_layers(self):
        import picture_parts_worker
        old, old_lama = picture_parts.Sam2Cutter, picture_parts.LamaFiller

        def broken(*args, **kwargs):
            raise RuntimeError("no torch here")

        def no_lama(*args, **kwargs):                 # never the network or the real model in a test
            raise ImportError("no onnxruntime here")
        with tempfile.TemporaryDirectory() as folder:
            pic, req, res = Path(folder) / "s1.png", Path(folder) / "req.json", Path(folder) / "res.json"
            picture().save(pic)
            req.write_text(json.dumps({"out": folder, "shots": [{"id": "s1", "image": str(pic), "parts": [
                {"id": "ring", "inside": [[50, 50]], "outside": [], "box": [30, 30, 70, 70], "moves": True}]}]}))
            try:
                picture_parts.Sam2Cutter, picture_parts.LamaFiller = broken, no_lama
                self.assertEqual(picture_parts_worker.main(["--request", str(req), "--result", str(res)]), 1)
                self.assertIn("no torch here", json.loads(res.read_text())["error"])
                picture_parts.Sam2Cutter = lambda *args, **kwargs: FakeCutter()
                self.assertEqual(picture_parts_worker.main(["--request", str(req), "--result", str(res)]), 0)
                result = json.loads(res.read_text())
                self.assertTrue(result["fill"].startswith("push-pull (lama unavailable: ImportError"))
                self.assertEqual(result["shots"][0]["filled_by"], "push-pull")
                picture_parts.LamaFiller = lambda *args, **kwargs: fake_lama()
                self.assertEqual(picture_parts_worker.main(["--request", str(req), "--result", str(res)]), 0)
                with_lama = json.loads(res.read_text())
                self.assertEqual((with_lama["fill"], with_lama["shots"][0]["filled_by"]), ("lama", "lama"))
            finally:
                picture_parts.Sam2Cutter, picture_parts.LamaFiller = old, old_lama
            shot = result["shots"][0]
            self.assertTrue(Path(shot["layers"][0]["file"]).exists())
            self.assertTrue(Path(shot["plate"]).exists())
            self.assertEqual(shot["layers"][0]["problems"], [])

    def test_pinned_model(self):
        self.assertEqual(picture_parts.MODEL, "facebook/sam2.1-hiera-tiny")
        self.assertRegex(picture_parts.REVISION, r"^[0-9a-f]{40}$")
        self.assertIn("Apache-2.0", picture_parts.LICENCE)


def acts_film():
    """One cutaway of ATP synthase's head from above, with the routeS acts."""
    def line(roman, acts, part="concept"):
        return {"roman": roman, "voice": "देखिए " + roman, "pins": [], "arrows": [], "effects": [], "focus": [],
                "zoom": {"x": 50, "y": 50, "scale": 1.0}, "moves": [], "grows": [], "fuses": [], "reacts": [], "cycles": [],
                "acts": acts, "step": 0, "count": {"x": 50, "y": 86, "groups": [], "then": []}, "teaches": [], "beyond": "",
                "part": part}
    act = lambda part, do, toward=(), turns=0, rider="": {"part": part, "do": do, "toward": list(toward), "turns": turns,
                                                          "rider": rider}
    return {"title": "ATP synthase", "look": "glossy violet heads, copper stalk, warm stroma light, calm dark background",
            "shots": [{"id": "s1", "title": "Upar se", "key": "Ghoomti dandi beta ko kholti aur kasti hai", "covers": [0],
                       "visual": {"type": "cutaway", "svg": "", "library": "",
                                  "image_prompt": "Top view of ATP synthase head: a copper central stalk in the middle, "
                                                  "three pink beta lobes around it with open pockets, a small ADP and "
                                                  "phosphate molecule group in the top pocket",
                                  "parts": [{"id": "stalk", "name": "dandi", "looks": "copper central stalk in the middle"},
                                            {"id": "beta_top", "name": "beta", "looks": "pink beta lobe at the top"},
                                            {"id": "adp_pi", "name": "ADP aur Pi", "looks": "small molecule group in the top pocket"}]},
                       "dive": {"x": -1, "y": -1}, "aside": False,
                       "sentences": [line("Kya aapne socha yeh dandi kyun ghoomti hai?", [act("stalk", "turn", turns=-120)]),
                                     line("Dandi ke ghoomne se beta kasta hai aur ADP aur Pi dabkar jud jaate hain.",
                                          [act("stalk", "turn", turns=-120), act("beta_top", "tight", [47, 45]),
                                           act("adp_pi", "stick", [50, 22])]),
                                     line("Ab beta phir khulta hai.", [act("beta_top", "open", [47, 45])])]}]}


class FilmParts(unittest.TestCase):
    def test_schemas_stay_strict(self):
        self.assertTrue(strict_ready(studio_film.SCHEMA))
        self.assertTrue(strict_ready(studio_film.PLACE_SCHEMA))

    def test_instructions_teach_the_acts(self):
        text = studio_film.messages({"id": "q", "question": "?", "points": []}, course="Biology", language="Hinglish")[0]["content"]
        for word in ("MACHINE PARTS THAT MOVE", "visual.parts", "tight", "stick", "leave", "toward"):
            self.assertIn(word, text)

    def test_good_acts_pass(self):
        self.assertEqual(studio_film.parts_problems(acts_film()), [])

    def test_bad_acts_are_named(self):
        made = acts_film()
        shot = made["shots"][0]
        lines = shot["sentences"]
        lines[0]["acts"][0]["turns"] = 0                                       # a turn with no degrees
        lines[1]["acts"][1]["toward"] = []                                     # tight with nowhere to close
        lines[2]["acts"].append({"part": "gamma", "do": "glow", "toward": [], "turns": 0, "rider": ""})   # unknown part
        lines[2]["acts"].append({"part": "adp_pi", "do": "leave", "toward": [90, 90], "turns": 0, "rider": "H+"})
        shot["visual"]["parts"].append({"id": "ring", "name": "c ring", "looks": "a teal rotor wheel below"})
        said = " ".join(studio_film.parts_problems(made))
        for found in ("turn on 'stalk' needs turns", "tight on 'beta_top' needs toward", "'gamma', which this shot",
                      "only spin, suck, grab, carry take a rider", "'ADP aur Pi' leaves here but the line does not name it",
                      "part 'ring' is listed but nothing happens", "part 'ring' (c ring) is not drawn"):
            self.assertIn(found, said)

    def test_parts_only_on_pictures_and_a_said_motion_is_shown(self):
        made = acts_film()
        made["shots"][0]["visual"]["type"] = "diagram"
        self.assertIn("cut from an AI picture", " ".join(studio_film.parts_problems(made)))
        made = acts_film()
        made["shots"][0]["sentences"][2]["acts"] = []
        self.assertIn("'khul", " ".join(studio_film.parts_problems(made)))

    def test_acts_count_as_motion_and_mechanism(self):
        self.assertTrue(studio_film.moves(acts_film()["shots"][0]["sentences"][2]))
        self.assertEqual([p for p in studio_film.mechanism_problems(acts_film()) if "turn" in p], [])

    def test_place_points_at_parts_and_toward(self):
        made = acts_film()
        shot = made["shots"][0]
        items = studio_film.place_items(shot)
        self.assertIn("s1.act1", [i["id"] for i in items])                      # tight's point is checked on the picture
        answer = {"items": [{"id": "s1.act1", "points": [[48, 40]], "visible": True}],
                  "parts": [{"id": "stalk", "inside": [[47, 45], [48, 50]], "outside": [[30, 50]], "box": [40, 35, 55, 60], "visible": True},
                            {"id": "beta_top", "inside": [[50, 15]], "outside": [], "box": [40, 2, 60, 30], "visible": True},
                            {"id": "adp_pi", "inside": [], "outside": [], "box": [], "visible": False},
                            {"id": "stranger", "inside": [[5, 5]], "outside": [], "box": [1, 1, 9, 9], "visible": True}]}

        class Client:
            def chat(self, *, model, messages, schema=None):
                self.text = messages[1]["content"][0]["text"]
                return {"content": json.dumps(answer), "usage": {}}
        client = Client()
        got = studio_film.place(client, "m", shot, None, {"type": "image"})
        self.assertIn("The parts BIE will cut out and move", client.text)
        self.assertEqual(sorted(got["parts"]), ["beta_top", "stalk"])          # the unseen part and a stranger are dropped
        self.assertEqual(shot["sentences"][1]["acts"][1]["toward"], [48.0, 40.0])
        wanted = {w["id"]: w for w in studio_film.part_requests(shot, got["parts"])}
        self.assertTrue(wanted["stalk"]["moves"] and wanted["beta_top"]["moves"])
        self.assertFalse(wanted["stalk"]["molecule"])
        self.assertTrue(studio_film._molecule_part({"id": "adp_pi", "name": "ADP aur Pi"}))

    def test_player_data_carries_parts_and_times_acts(self):
        made = acts_film()
        layers = {"s1": [{"id": "stalk", "img": "data:image/webp;base64,AA", "box": [40, 35, 55, 60], "centre": [47, 47]},
                         {"id": "beta_top", "img": "data:image/webp;base64,AA", "box": [40, 2, 60, 30], "centre": [50, 15]}]}
        data = studio_film.player_data(made, images={}, audio={}, chapter="c", question={"id": "q"}, parts=layers)
        shot = data["shots"][0]
        self.assertEqual([p["id"] for p in shot["parts"]], ["stalk", "beta_top"])
        second = shot["sentences"][1]["acts"]
        self.assertEqual([a["part"] for a in second], ["stalk", "beta_top"])   # adp_pi was not cut, so it does not act
        self.assertGreaterEqual(second[0]["at"], 0.3)
        timed = studio_film.act_times([{"part": "a"}, {"part": "b"}], {"a": "dandi", "b": "beta"},
                                      "Pehle beta, phir dandi ghoomti hai aur beta kasta hai.", 6.0)
        self.assertGreaterEqual(timed[1]["at"] - timed[0]["at"], 1.2)          # one thing at a time
        self.assertLessEqual(timed[1]["at"], 6.0 - 1.6)

    def test_moving_parts_are_drawn_solid(self):
        shot = acts_film()["shots"][0]
        prompt = studio_film.image_prompt(shot, "glossy violet heads")
        self.assertIn("opaque and fully in view", prompt)
        self.assertIn("never a simplified, cartoon or toy shape", prompt)   # "ekdum nakli" (Navin, 23 November 2026)
        self.assertNotIn("clean edge", prompt)
        self.assertIn("dandi (copper central stalk in the middle)", prompt)
        shot["sentences"] = [dict(s, acts=[]) for s in shot["sentences"]]
        self.assertNotIn("opaque and fully in view", studio_film.image_prompt(shot, "glossy violet heads"))

    def test_review_page_lists_every_act(self):
        page = studio_film.acts_page(acts_film(), {"wanted": 3, "cut": 1, "parts": {
            "s1.stalk": {"area": 2.1, "problems": []}, "s1.beta_top": {"area": 0.01, "problems": ["the cut is a speck"]}}},
            question={"id": "q", "question": "ATP kaise banta hai?"})
        for said in ("dandi ghoomta hai (-120°)", "beta kasta hai (dabaav)", "ADP aur Pi khisak kar judta hai",
                     "saaf nahi kata: the cut is a speck", "nahi kata (tasveer mein nahi mila)", "1 / 3"):
            self.assertIn(said, page)

    def test_player_moves_parts(self):
        html = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for name in ("function doAct", "function partsReplay", "function pressure", "function bond", "function ridersStep",
                     "kind:'act'", "p-spin"):
            self.assertIn(name, html)

    def test_a_far_close_travels_before_it_presses(self):
        # 11.6.1 on the VM (23 November 2026): "Supply box band ho jaaye" put tight on a lid lying 30% below its box; the
        # jaw pulsed where the lid lay and the box never closed. A point beyond the part's reach is now reached by travel.
        html = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("function beyondReach(P,T)", html)
        act = html[html.index("function doAct"):html.index("function addRiders")]
        travel = act.index("a.do==='tight'&&T&&beyondReach(P,T)")
        self.assertLess(travel, act.index("else if(POSE[a.do])"))             # tried before the jaw
        branch = act[travel:act.index("else if(POSE[a.do])")]
        for said in ("to.tx=T[0]-P.c[0]", "to.ty=T[1]-P.c[1]", "pressure(T,"):
            self.assertIn(said, branch)


class SectionCutting(unittest.TestCase):
    def test_cut_parts_reads_the_cutter(self):
        made = acts_film()
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            pic = folder / "s1.png"
            picture(400, 225).save(pic)
            placed = {"s1": {"parts": {"stalk": {"inside": [[47, 45]], "outside": [], "box": [40, 35, 55, 60]},
                                       "beta_top": {"inside": [[50, 15]], "outside": [], "box": [40, 2, 60, 30]}}}}
            calls = []

            def run(cmd, env=None, timeout=None, check=False):
                calls.append(cmd)
                request = json.loads(Path(cmd[cmd.index("--request") + 1]).read_text())
                shot = request["shots"][0]
                self.assertEqual([p["id"] for p in shot["parts"]], ["stalk", "beta_top"])
                Image.new("RGBA", (40, 40), (200, 100, 50, 255)).save(folder / "cut-stalk.png")
                picture(400, 225).save(folder / "cut-plate.png")
                Path(cmd[cmd.index("--result") + 1]).write_text(json.dumps({"error": None, "shots": [{
                    "id": "s1", "plate": str(folder / "cut-plate.png"),
                    "layers": [{"id": "stalk", "file": str(folder / "cut-stalk.png"), "box": [40, 35, 55, 60],
                                "centre": [47, 47], "area": 2.0, "score": 0.95, "problems": []},
                               {"id": "beta_top", "box": None, "area": 0.01, "score": 0.4, "problems": ["the cut is a speck"]}]}]}))

            layers, plates, report = vm_studio.cut_parts(made, placed, {"s1": pic}, folder / "parts", python=sys.executable,
                                                         run=run)
        self.assertEqual(len(calls), 1)
        self.assertEqual([p["id"] for p in layers["s1"]], ["stalk"])
        self.assertTrue(layers["s1"][0]["img"].startswith("data:image/webp;base64,"))
        self.assertIn("s1", plates)
        self.assertEqual((report["wanted"], report["cut"]), (3, 1))
        said = " ".join(report["problems"])
        self.assertIn("parts not found in the picture: adp_pi", said)
        # E2 (Navin, 28 November 2026): a speck-sized part stops the film, named first, instead of a move nobody sees
        self.assertNotIn("beta_top", said)
        self.assertEqual(report["stops"], ["s1: part beta_top is a speck in its picture (the cut is a speck); the film is "
                                           "not ready (rule E2)"])

    def test_no_cutting_environment_plays_uncut(self):
        made = acts_film()
        with tempfile.TemporaryDirectory() as folder:
            pic = Path(folder) / "s1.png"
            picture().save(pic)
            placed = {"s1": {"parts": {"stalk": {"inside": [[47, 45]], "outside": [], "box": [40, 35, 55, 60]}}}}
            old = vm_studio.parts_python
            vm_studio.parts_python = lambda: None
            try:
                layers, plates, report = vm_studio.cut_parts(made, placed, {"s1": pic}, Path(folder) / "parts")
            finally:
                vm_studio.parts_python = old
        self.assertEqual((layers, plates), ({}, {}))
        self.assertIn("not on this machine", " ".join(report["problems"]))

    def test_a_spinning_part_seen_from_the_side_gets_its_turn(self):
        # r2 of 11.6.3b (24 November 2026): the dam's turbine runner, seen from the side, did not move by a pixel
        made = copy.deepcopy(acts_film())
        for s in made["shots"][0]["sentences"]:
            s["acts"] = [dict(a, do="spin", turns=0) if a.get("part") == "stalk" else a for a in s.get("acts") or []]
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            pic = folder / "s1.png"
            picture(400, 225).save(pic)
            placed = {"s1": {"parts": {"stalk": {"inside": [[47, 45]], "outside": [], "box": [40, 35, 55, 60]}}}}

            def run(cmd, env=None, timeout=None, check=False):
                runner(120, 80).save(folder / "cut-stalk.png")
                Path(cmd[cmd.index("--result") + 1]).write_text(json.dumps({"error": None, "shots": [{
                    "id": "s1", "layers": [{"id": "stalk", "file": str(folder / "cut-stalk.png"), "box": [40, 35, 55, 60],
                                            "centre": [47, 47], "area": 2.0, "score": 0.95, "problems": []}]}]}))

            layers, _, report = vm_studio.cut_parts(made, placed, {"s1": pic}, folder / "parts", python=sys.executable, run=run)
        spin = layers["s1"][0]["spin"]
        self.assertEqual((spin["axis"], spin["n"]), ("upright", 16))
        self.assertTrue(spin["frames"].startswith("data:image/webp;base64,"))
        self.assertEqual(report["parts"]["s1.stalk"]["turns"], "upright")

    def test_a_part_of_a_story_frame_is_cut_from_that_frame(self):
        # Navin, 1 December 2026: "mai umeed kar rha tha tum cheejon ko hila paaoge vaigyanik wali story mein": a part of
        # state 2 (Mitchell's hand in his "no" frame) is cut from the frame's own picture and carries its state
        made = copy.deepcopy(acts_film())
        made["shots"][0]["visual"]["parts"] = [dict(made["shots"][0]["visual"]["parts"][0], id="haath", state=2)]
        for s in made["shots"][0]["sentences"]:
            s["acts"] = []
        made["shots"][0]["sentences"][0]["acts"] = [{"part": "haath", "do": "stretch", "toward": [50, 50], "turns": 0, "rider": ""}]
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            frames = [folder / f"f{k}.png" for k in range(3)]
            for f in frames:
                picture(400, 225).save(f)
            placed = {"s1": {"parts": {"haath": {"inside": [[47, 45]], "outside": [], "box": [40, 35, 55, 60]}}}}
            asked = {}

            def run(cmd, env=None, timeout=None, check=False):
                request = json.loads(Path(cmd[cmd.index("--request") + 1]).read_text())
                asked.update({s["id"]: s["image"] for s in request["shots"]})
                runner(60, 60).save(folder / "cut.png")
                picture(400, 225).save(folder / "plate.png")
                Path(cmd[cmd.index("--result") + 1]).write_text(json.dumps({"error": None, "shots": [{
                    "id": "s1~2", "plate": str(folder / "plate.png"), "layers": [{"id": "haath", "file": str(folder / "cut.png"),
                    "box": [40, 35, 55, 60], "centre": [47, 47], "area": 2.0, "score": 0.95, "problems": []}]}]}))

            layers, plates, report = vm_studio.cut_parts(made, placed, {"s1": frames[0]}, folder / "parts",
                                                         python=sys.executable, run=run, states={"s1": frames})
            self.assertEqual(asked, {"s1~2": str(frames[2])})
            self.assertEqual(layers["s1"][0]["state"], 2)
            images, stepped = {"s1": "data:base"}, {"s1": ["data:a", "data:b", "data:c"]}
            vm_studio.apply_plates(plates, images, stepped)
            self.assertTrue(stepped["s1"][2].startswith("data:image/"))       # the frame's own plate
            self.assertEqual(images["s1"], "data:base")
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("function framedParts()", page)

    def test_a_film_without_parts_never_calls_the_cutter(self):
        made = copy.deepcopy(acts_film())
        for s in made["shots"][0]["sentences"]:
            s["acts"] = []
        self.assertEqual(vm_studio.cut_parts(made, {}, {}, Path("/nonexistent"), run=lambda *a, **k: 1 / 0)[2]["wanted"], 0)


def runner(w, h, blades=9, alpha_box=True):
    """A runner seen from the side: a cylinder whose surface carries slanted blades every 360/blades degrees, so a row
    at x shows the surface at angle asin((x - centre) / radius)."""
    y, x = np.mgrid[:h, :w].astype(float)
    centre, radius = (w - 1) / 2, (w - 1) / 2
    theta = np.arcsin(np.clip((x - centre) / radius, -1, 1))
    value = 128 + 100 * np.cos(blades * theta + y * 0.08)
    a = np.zeros((h, w, 4), dtype=np.uint8)
    a[..., 0] = a[..., 1] = a[..., 2] = np.clip(value, 0, 255).astype(np.uint8)
    a[..., 3] = 255
    return Image.fromarray(a, "RGBA")


def facing_wheel(size=120, spokes=12):
    """A wheel facing the camera: a disc with spokes every way round."""
    y, x = np.mgrid[:size, :size].astype(float)
    c = (size - 1) / 2
    r, angle = np.hypot(x - c, y - c), np.arctan2(y - c, x - c)
    a = np.zeros((size, size, 4), dtype=np.uint8)
    shade = 90 + 140 * (np.cos(spokes * angle) > 0.6) + 20 * (r > 0.8 * c)
    a[..., 0] = a[..., 1] = a[..., 2] = np.clip(shade, 0, 255).astype(np.uint8)
    a[..., 3] = np.where(r < c, 255, 0).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


class SpinningParts(unittest.TestCase):
    """Navin, 24 November 2026, on the remade 11.6.3b: "photorealistic hisse abhi bhi nahi hilte". A part seen from the
    side turns about its upright line, drawn by BIE as frames from the part's own pixels; a wheel facing us turns in the
    picture's plane (the player rotates it)."""

    def test_which_way_a_part_turns(self):
        from bie.brain import part_spin
        self.assertEqual(part_spin.axis(runner(120, 80)), "upright")           # blades seen from the side
        self.assertEqual(part_spin.axis(runner(30, 140, blades=4)), "upright")  # a stalk: tall and thin
        self.assertEqual(part_spin.axis(facing_wheel()), "facing")             # spokes every way round

    def test_the_turn_repeats_after_one_blade(self):
        import math
        from bie.brain import part_spin
        rgba, mask = part_spin._arrays(runner(160, 90, blades=9))
        self.assertAlmostEqual(math.degrees(part_spin.pitch(rgba, mask)), 40, delta=4)

    def test_the_frames_turn_inside_the_parts_own_outline(self):
        from bie.brain import part_spin
        part = runner(120, 80)
        strip = part_spin.roll_frames(part, frames=8)
        self.assertEqual(strip.size, (120 * 8, 80))
        frames = [np.asarray(strip.crop((k * 120, 0, (k + 1) * 120, 80))).astype(float) for k in range(8)]
        self.assertTrue(all((f[..., 3] == frames[0][..., 3]).all() for f in frames))   # the cut stays where it was
        # the first frame is the part as cut (all but the very rim), so the turn starts without a jump
        self.assertLess(np.abs(frames[0][:, 3:-3, :3] - np.asarray(part)[:, 3:-3, :3].astype(float)).mean(), 1.0)
        moved = [np.abs(f[..., :3] - frames[0][..., :3]).mean() for f in frames[1:]]
        self.assertGreater(min(moved), 5.0)                                     # every frame has turned

    def test_a_facing_wheel_keeps_the_players_turn(self):
        from bie.brain import part_spin
        self.assertIsNone(part_spin.spin_layer(facing_wheel()))
        spin = part_spin.spin_layer(runner(120, 80), scale=0.5)
        self.assertEqual((spin["axis"], spin["n"]), ("upright", part_spin.FRAMES))
        self.assertGreater(spin["pitch"], 0)


def lobe(w=160, h=60):
    """A long lobe with spots along it (the free end on the right), as a cut part."""
    from PIL import ImageDraw
    image = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((5, 10, w - 5, h - 10), 12, fill=(150, 60, 200, 255))
    for x in range(15, w - 10, 14):
        draw.ellipse((x, h // 2 - 8, x + 9, h // 2 + 8), fill=(220, 180, 250, 255))
    return image


class PartsThatBend(unittest.TestCase):
    """Rule E2 (Navin, 28 November 2026): a part that opens or closes moves its own pixels, bending about its hinge."""

    def free_end(self, frame):
        ys, xs = np.nonzero(frame[..., 3] > 128)
        right = xs > xs.mean()
        return xs[right].mean(), ys[right].mean()

    def test_the_lobe_bends_open_away_from_what_it_closes_onto(self):
        from bie.brain import part_bend
        strip, n, rest, room = part_bend.bend_frames(lobe(), (150, 0))       # it closes onto a point above its tip
        self.assertEqual((n, rest), (10, 3))
        w = strip.width // n
        frames = [np.asarray(strip.crop((k * w, 0, (k + 1) * w, strip.height))) for k in range(n)]
        cut = np.zeros_like(frames[rest])
        cut[room:room + 60, room:room + 160] = np.asarray(lobe())
        self.assertEqual(np.abs(frames[rest].astype(int) - cut.astype(int)).max(), 0)     # rest is the cut as it was
        tight, still, opened = (self.free_end(frames[k]) for k in (0, rest, n - 1))
        self.assertLess(tight[1], still[1] - 5)                                 # closes up onto the point
        self.assertGreater(opened[1], still[1] + 15)                            # opens away from it
        hinge = lambda f: np.nonzero(f[:, : room + 30, 3] > 128)[0].mean()       # the hinge end hardly moves
        self.assertLess(abs(hinge(frames[n - 1]) - hinge(frames[rest])), 2.5)

    def test_a_round_part_keeps_its_stiff_jaw(self):
        from PIL import ImageDraw
        from bie.brain import part_bend
        ball = Image.new("RGBA", (80, 80), (0, 0, 0, 0))
        ImageDraw.Draw(ball).ellipse((5, 5, 75, 75), fill=(200, 100, 50, 255))
        self.assertIsNone(part_bend.bend_frames(ball, (40, 0)))
        layer = part_bend.bend_layer(lobe(), [40, 30, 56, 36], [55, 30])
        self.assertTrue(layer["frames"].startswith("data:image/webp;base64,"))
        self.assertLess(layer["box"][0], 40)
        self.assertGreater(layer["box"][3], 36)                                 # room around the part for the swing
        self.assertIsNone(part_bend.bend_layer(lobe(), [40, 30, 56, 36], []))

    def test_the_films_section_gives_an_opening_part_its_frames(self):
        made = acts_film()
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            pic = folder / "s1.png"
            picture(400, 225).save(pic)
            placed = {"s1": {"parts": {"beta_top": {"inside": [[50, 15]], "outside": [], "box": [40, 2, 60, 30]}}}}

            def run(cmd, env=None, timeout=None, check=False):
                lobe(160, 60).save(folder / "cut-beta.png")
                Path(cmd[cmd.index("--result") + 1]).write_text(json.dumps({"error": None, "shots": [{
                    "id": "s1", "layers": [{"id": "beta_top", "file": str(folder / "cut-beta.png"), "box": [40, 30, 56, 36],
                                            "centre": [48, 33], "area": 2.0, "score": 0.95, "problems": []}]}]}))

            layers, _, report = vm_studio.cut_parts(made, placed, {"s1": pic}, folder / "parts", python=sys.executable, run=run)
        self.assertEqual(layers["s1"][0]["bend"]["n"], 10)
        self.assertTrue(report["parts"]["s1.beta_top"]["bends"])
        page = (Path(__file__).resolve().parents[1] / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for needed in ("function bendEl(b)", "function bendTo(", "POSE[a.do]&&P.bend", ".part.p-bend .pb>img"):
            self.assertIn(needed, page)


class CutPartsRecord(unittest.TestCase):
    """Rule I2 (Navin, 29 November 2026): a record of every picture's cut parts, reused when the same picture comes
    again; for a new picture of the same kind it tells how to cut, never pastes old pixels."""

    def two_shots(self):
        made = copy.deepcopy(acts_film())
        second = copy.deepcopy(made["shots"][0])
        second["id"] = "s2"
        made["shots"].append(second)
        return made

    def test_the_record_says_what_each_part_is_and_does(self):
        made = acts_film()
        placed = {"s1": {"parts": {"beta_top": {"inside": [[50, 15]], "box": [40, 2, 60, 30]}}}}
        report = {"parts": {"s1.stalk": {"box": [40, 35, 55, 60], "area": 2.0, "problems": [], "turns": "upright"},
                            "s1.beta_top": {"box": [40, 30, 56, 36], "area": 1.0, "problems": [], "bends": True}}}
        record = studio_film.parts_record(made, placed, report)
        rows = {r["id"]: r for r in record[0]["parts"]}
        self.assertEqual(record[0]["picture"], "s1")
        self.assertEqual(rows["stalk"]["moves"], "turns (upright)")
        self.assertEqual(rows["beta_top"]["moves"], "bends at its hinge")
        self.assertEqual([d["do"] for d in rows["beta_top"]["does"]], ["tight", "open"])
        self.assertEqual([d["line"] for d in rows["beta_top"]["does"]], [2, 3])
        self.assertFalse(rows["adp_pi"]["cut"])                                  # not in the cutter's report

    def test_a_new_picture_of_the_same_kind_is_guided_by_the_earlier_one(self):
        made = self.two_shots()
        placed = {"s1": {"parts": {"beta_top": {"inside": [[50, 15]], "box": [40, 2, 60, 30]}}}}
        hints = studio_film.earlier_parts(made, made["shots"][1], placed)
        self.assertEqual([(h["id"], h["box there"], h["picture"]) for h in hints], [("beta_top", [40, 2, 60, 30], "s1")])
        self.assertEqual(studio_film.earlier_parts(made, made["shots"][0], placed), [])
        text = studio_film.place_messages([], {"type": "image_url"}, studio_film.acted_parts(made["shots"][1]), hints)[1]
        self.assertIn("not their place here", text["content"][0]["text"])

    def test_the_same_picture_again_is_cut_once(self):
        made = self.two_shots()
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            pic = folder / "s1.png"
            picture(400, 225).save(pic)
            same = folder / "s2.png"
            same.write_bytes(pic.read_bytes())
            pointed = {"stalk": {"inside": [[47, 45]], "outside": [], "box": [40, 35, 55, 60]}}
            placed = {"s1": {"parts": pointed}, "s2": {"parts": pointed}}
            asked = []

            def run(cmd, env=None, timeout=None, check=False):
                request = json.loads(Path(cmd[cmd.index("--request") + 1]).read_text())
                asked.append([sh["id"] for sh in request["shots"]])
                Image.new("RGBA", (40, 40), (200, 100, 50, 255)).save(folder / "cut-stalk.png")
                Path(cmd[cmd.index("--result") + 1]).write_text(json.dumps({"error": None, "shots": [{
                    "id": "s1", "layers": [{"id": "stalk", "file": str(folder / "cut-stalk.png"), "box": [40, 35, 55, 60],
                                            "centre": [47, 47], "area": 2.0, "score": 0.95, "problems": []}]}]}))

            layers, _, report = vm_studio.cut_parts(made, placed, {"s1": pic, "s2": same}, folder / "parts",
                                                    python=sys.executable, run=run)
        self.assertEqual(asked, [["s1"]])
        self.assertEqual([p["id"] for p in layers["s2"]], ["stalk"])
        self.assertEqual(report["reused"], {"s2": "s1"})
        self.assertIn("s2.stalk", report["parts"])


if __name__ == "__main__":
    unittest.main()


class FakeSession:
    """onnxruntime stand-in: records what LaMa is given and paints the hole a flat colour."""

    def __init__(self, colour=(10, 200, 30)):
        self.colour, self.seen = colour, []

    def run(self, outputs, feeds):
        self.seen.append(feeds)
        image = feeds["image"].copy()
        out = np.zeros_like(image)
        for c, v in enumerate(self.colour):
            out[0, c] = v
        return [out]


REAL_LAMA = picture_parts.LamaFiller


def fake_lama(session=None):
    filler = REAL_LAMA.__new__(REAL_LAMA)
    filler.session = session or FakeSession()
    return filler


class LamaFill(unittest.TestCase):
    """What a moving part uncovers, painted by LaMa (the review of 1 December 2026, task A4), the old fill kept when
    LaMa is not there."""

    def test_the_hole_is_painted_and_every_known_pixel_stays(self):
        rgb = np.asarray(picture(200, 100))
        hole = rect(100, 200, 80, 30, 110, 60)
        session = FakeSession()
        out = fake_lama(session)(rgb, hole)
        self.assertTrue((out[~hole] == rgb[~hole]).all())
        self.assertEqual(tuple(out[45, 95]), (10, 200, 30))
        feeds = session.seen[0]
        self.assertEqual(feeds["image"].shape, (1, 3, 512, 512))
        self.assertEqual(feeds["mask"].shape, (1, 1, 512, 512))
        # the export does not blank the hole itself: BIE does, or the old part stays as a ghost
        centre = feeds["mask"][0, 0] > 0
        self.assertEqual(float(np.abs(feeds["image"][0][:, centre]).max()), 0.0)

    def test_two_far_holes_are_painted_in_their_own_crops(self):
        # with scipy each hole gets its own crop; without it (the canonical gate's machine) the whole hole is one crop;
        # the gate allows no skipped test, so both cases are checked here
        hole = rect(100, 200, 10, 10, 30, 30) | rect(100, 200, 160, 60, 190, 90)
        want = 2 if HAVE_SCIPY else 1
        self.assertEqual(len(picture_parts.holes_of(hole)), want)
        session = FakeSession()
        out = fake_lama(session)(np.asarray(picture(200, 100)), hole)
        self.assertEqual(len(session.seen), want)
        self.assertEqual(tuple(out[20, 20]), (10, 200, 30))
        self.assertEqual(tuple(out[75, 175]), (10, 200, 30))

    def test_a_hole_wider_than_the_picture_is_tall_lies_wholly_in_its_crop(self):
        hole = rect(100, 200, 10, 10, 30, 30) | rect(100, 200, 160, 60, 190, 90)    # both, as one hole
        x0, y0, x1, y1 = picture_parts.square_around(hole, 200, 100)
        self.assertTrue(x0 <= 10 and y0 <= 10 and x1 >= 190 and y1 >= 90)
        self.assertTrue(0 <= x0 and x1 <= 200 and 0 <= y0 and y1 <= 100)

    def test_the_crop_holds_the_hole_inside_the_picture(self):
        hole = rect(100, 200, 180, 80, 199, 99)
        x0, y0, x1, y1 = picture_parts.square_around(hole, 200, 100)
        self.assertEqual(x1 - x0, y1 - y0)
        self.assertTrue(0 <= x0 and x1 <= 200 and 0 <= y0 and y1 <= 100)
        self.assertTrue(x0 <= 180 and y0 <= 80 and x1 >= 199 and y1 >= 99)

    def test_a_lama_plate_is_darkened_less(self):
        image = Image.new("RGB", (60, 40), (200, 200, 200))
        mask = rect(40, 60, 20, 10, 40, 30)
        flat = picture_parts.plate(image, [mask], grow=0, filler=fake_lama(FakeSession((200, 200, 200))))
        old = picture_parts.plate(image, [mask], grow=0)
        self.assertGreater(flat.getpixel((30, 20))[0], old.getpixel((30, 20))[0])
        self.assertEqual(picture_parts.LAMA_SHADE, 1.0)

    def test_lamas_hole_takes_in_the_parts_halo(self):
        # p4 test, 1 December 2026: a halo left outside a 5 px hole became a grey cloud; LaMa's hole grows by 1 %
        seen = []

        class Record:
            name = "lama"

            def __call__(self, rgb, hole, known=None):
                seen.append(int(hole.sum()))
                return rgb
        image = Image.new("RGB", (1600, 900), (200, 200, 200))
        mask = rect(900, 1600, 700, 400, 800, 500)
        picture_parts.plate(image, [mask], filler=Record())
        picture_parts.plate(image, [mask], filler=lambda rgb, hole, known=None: seen.append(int(hole.sum())) or rgb)
        self.assertEqual(seen[0], (100 + 32) ** 2)       # grown 16 px each side (MaxFilter square)
        self.assertEqual(seen[1], (100 + 10) ** 2)       # the old fill keeps its 5 px

    def test_lama_failing_leaves_the_old_fill_and_says_so(self):
        class Broken:
            name = "lama"

            def __call__(self, rgb, hole, known=None):
                raise RuntimeError("no model")
        parts = [{"id": "stalk", "inside": [[47, 45]], "box": [40, 35, 55, 60], "moves": True}]
        done = picture_parts.cut_shot(picture(), parts, FakeCutter(), Broken())
        self.assertIsNotNone(done["plate"])
        self.assertTrue(done["filled_by"].startswith("push-pull (lama failed: no model"))
        self.assertEqual(picture_parts.cut_shot(picture(), parts, FakeCutter())["filled_by"], "push-pull")
        self.assertEqual(picture_parts.cut_shot(picture(), parts, FakeCutter(), fake_lama())["filled_by"], "lama")

    def test_the_model_file_is_checked(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "m.onnx"
            path.write_bytes(b"not the model")
            with self.assertRaises(ValueError):
                picture_parts.check_sha256(path, picture_parts.LAMA_SHA256)
        self.assertIn("Apache-2.0", picture_parts.LAMA_LICENCE)
        self.assertEqual(len(picture_parts.LAMA_REVISION), 40)

    def test_lamas_runtime_is_added_once_and_a_failure_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            python = Path(folder) / "venv" / "bin" / "python"
            python.parent.mkdir(parents=True)
            python.write_text("")
            calls = []
            got = vm_studio.ensure_parts_extras(str(python), run=lambda cmd, **k: calls.append(cmd))
            self.assertEqual(got, {"installed": True})
            self.assertIn("onnxruntime==1.20.1", calls[0])
            self.assertEqual(vm_studio.ensure_parts_extras(str(python), run=lambda cmd, **k: 1 / 0), {"installed": False})
            other = Path(folder) / "v2" / "bin" / "python"
            other.parent.mkdir(parents=True)
            other.write_text("")
            self.assertIn("ZeroDivisionError", vm_studio.ensure_parts_extras(str(other), run=lambda cmd, **k: 1 / 0)["error"])

    def test_the_cutting_step_reports_which_fill_made_the_plates(self):
        made = acts_film()
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            pic = folder / "s1.png"
            picture(400, 225).save(pic)
            placed = {"s1": {"parts": {"stalk": {"inside": [[47, 45]], "outside": [], "box": [40, 35, 55, 60]}}}}

            def run(cmd, env=None, timeout=None, check=False):
                Path(cmd[cmd.index("--result") + 1]).write_text(json.dumps({"error": None, "fill": "lama", "shots": []}))

            _, _, report = vm_studio.cut_parts(made, placed, {"s1": pic}, folder / "parts", python=sys.executable, run=run,
                                               extras=lambda python: {"installed": False, "error": "no network"})
        self.assertEqual(report["fill"], "lama")
        self.assertIn("LaMa not installed (no network)", " ".join(report["problems"]))
