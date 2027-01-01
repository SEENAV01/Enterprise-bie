"""Padav 5, kadam 2: BIE's eyes read each film picture once, onto its card (bie/brain/aankh.py)."""
from __future__ import annotations

import glob
import gzip
import hashlib
import json
import math
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

from bie.brain import aankh, chhaya_film, imtihaan

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures"
CARDS = ROOT / "bie" / "brain" / "almaari" / "chitra" / "11.6.3a"


def has_face_eyes() -> bool:
    try:
        import cv2  # noqa: F401
    except Exception:  # noqa: BLE001
        return False
    return aankh._detector() is not None


def cards() -> dict:
    return {c["picture"]: c for c in (json.loads(Path(f).read_text(encoding="utf-8")) for f in sorted(glob.glob(str(CARDS / "*.json"))))}


class Nahi:
    """No cutter: what the eyes do without SAM."""
    def look(self, image):
        raise RuntimeError("none here")


class TheModel(unittest.TestCase):
    def test_the_face_model_is_the_pinned_file(self):
        self.assertEqual(hashlib.sha256(aankh.YUNET.read_bytes()).hexdigest(), aankh.YUNET_SHA256)


class TheEyesFindFaces(unittest.TestCase):
    """Where OpenCV is not installed (the CI runners; BIE's gate allows no skipped test) the eyes say they read no faces
    (None), never a guess, and a card keeps the AI's people; where it is (the studio machine), YuNet finds them."""

    def test_the_three_scientists_of_the_old_lab(self):
        found = aankh.faces(aankh.load(FIX / "aankh" / "lab50-1.jpg"))
        if not has_face_eyes():
            self.assertIsNone(found)
            return
        # the AI's place step put them at (32.5, 44), (51, 43), (72, 45)
        for ai in ((32.5, 44), (51, 43), (72, 45)):
            self.assertTrue(any(math.hypot(f["face"][0] - ai[0], f["face"][1] - ai[1]) < 3 for f in found), ai)
        self.assertEqual(len(found), 3)
        for f in found:                                    # the mouth sits below the face's middle, inside its box
            self.assertTrue(f["box"][1] < f["mouth"][1] < f["box"][3] and f["mouth"][1] > f["face"][1])

    def test_a_science_picture_has_no_face(self):
        self.assertEqual(aankh.faces(aankh.load(FIX / "aankh" / "membrane.jpg")), [] if has_face_eyes() else None)


class TheEyesFindClearPlaces(unittest.TestCase):
    def test_clear_places_lie_off_the_membrane_and_above_the_subtitle_band(self):
        seen = aankh.look(FIX / "aankh" / "membrane.jpg")
        busy = seen["busy"]
        for q in seen["clear"]["big"]:
            self.assertLess(q["box"][3], 82.5)
            self.assertFalse(46 < q["at"][1] < 62, q)             # the lipid band runs across y 47-60
            self.assertFalse(aankh.drawn(busy, q["at"][0], q["at"][1], r=1.0), q)
        self.assertTrue(aankh.drawn(busy, 50, 54))               # the membrane itself is drawn
        self.assertFalse(aankh.drawn(busy, 15, 15))              # the stroma above is plain

    def test_clear_places_keep_off_a_person(self):
        seen = aankh.look(FIX / "aankh" / "kamra.jpg")
        if not has_face_eyes():                                  # no faces read: the clear places are still found
            self.assertIsNone(seen["faces"])
            self.assertTrue(seen["clear"]["big"])
            return
        person = aankh.person_box(seen["faces"][0])
        for kind in aankh.SIZES:
            for q in seen["clear"][kind]:
                b = q["box"]
                self.assertFalse(b[0] < person[2] and person[0] < b[2] and b[1] < person[3] and person[1] < b[3], (kind, q))


class TheCards(unittest.TestCase):
    def test_every_card_of_11_6_3a_is_well_formed(self):
        got = cards()
        self.assertEqual(len(got), 14)                           # one card a world (a flip-book's frames share it)
        for pid, c in got.items():
            self.assertEqual(c["schema"], aankh.CARD)
            self.assertRegex(c["id"], r"^[0-9a-f]{40}$")
            self.assertTrue(c["file"].endswith(f"/{pid}.jpg"))
            self.assertEqual(c["source"]["clear"], "aankh")
            self.assertIn(c["source"]["faces"], ("aankh", "ai-place", "none"))
            self.assertGreaterEqual(len(c["naksha"]["clear"]["big"]), 1)          # a busy picture may have one
        self.assertEqual(len(got["hall-1"]["naksha"]["people"]) >= 17, True)   # the eyes see the whole hall
        voiced = [p for p in got["hall-1"]["naksha"]["people"] if p.get("voice")]
        self.assertTrue({p["voice"][:5] for p in voiced} >= {"woman"})

    def test_a_world_from_a_card_lists_its_people_left_to_right(self):
        w = aankh.world_from_card(cards()["lab50-1"])
        xs = [p["face"][0] for p in w["people"]]
        self.assertEqual(xs, sorted(xs))
        self.assertEqual([p.get("voice") for p in w["people"]], ["man", "man2", "woman"])

    def test_union_keeps_the_first_runs_word_and_every_person(self):
        a = {"at": {"ADP": [1, 1]}, "people": [{"face": [10, 10], "voice": ""}]}
        b = {"at": {"ADP": [9, 9], "Pi": [2, 2]}, "people": [{"face": [11, 11], "voice": "woman"}, {"face": [60, 40]}],
             "painted": ["ADP"]}
        u = aankh.union_world([a, b])
        self.assertEqual(u["at"], {"ADP": [1, 1], "Pi": [2, 2]})
        self.assertEqual([(p["face"], p.get("voice")) for p in u["people"]], [([10, 10], "woman"), ([60, 40], None)])
        self.assertEqual(u["painted"], ["ADP"])


class TheImtihaanWithCards(unittest.TestCase):
    """Jaanch 2: the three reviews' 110 questions, with each picture's people and clear places read by the eyes and
    kept on its card (what any run's AI said once also kept), instead of each run's AI looking again."""

    def test_the_cards_answer_all_110(self):
        got = cards()
        total = [0, 0]
        for run in ("cf5t", "cf5s", "cf5r"):
            with gzip.open(FIX / "imtihaan" / f"{run}.json.gz", "rt", encoding="utf-8") as f:
                d = json.load(f)
            maps = aankh.apply_cards(d["maps"], got)
            film, _ = chhaya_film.write(d["chhaya"], maps, d["lines"], flips=d["flips"], states=d["states"])
            score = imtihaan.ask(film, maps, imtihaan.load(run)["questions"])["score"]
            total = [total[0] + score[0], total[1] + score[1]]
        self.assertEqual(total, [110, 110])


class TheShelfOnARun(unittest.TestCase):
    """Kadam 3: the almaari's cards laid on a film run's work folder (``aankh.lay``)."""

    def _work(self, tmp: Path) -> Path:
        import shutil
        from PIL import Image
        work = tmp / "work"
        (work / "pictures").mkdir(parents=True)
        kept = {}
        for pid, fixture in (("lab50-1", "lab50-1"), ("membrane", "membrane"), ("kamra", "kamra")):
            jpg = FIX / "aankh" / f"{fixture}.jpg"
            Image.open(jpg).convert("RGB").save(work / "pictures" / f"{pid}.png")      # as a resumed run takes it back
            kept[pid] = {"jpg": aankh.sha1_of(jpg), "png": aankh.sha1_of(work / "pictures" / f"{pid}.png")}
        (work / aankh.IDS).write_text(json.dumps(kept), encoding="utf-8")
        (work / "shots.json").write_text(json.dumps([
            {"id": "S1", "world": "Purani prayogshala", "same_as": "", "lines": [1]},
            {"id": "S2", "world": "Membrane ka tukda", "same_as": "", "lines": [2]},
            {"id": "S3", "world": "Agarbatti wala kamra", "same_as": "", "lines": [3]},
            {"id": "S4", "world": "Purani prayogshala", "same_as": "S1", "lines": [4]}]), encoding="utf-8")
        (work / "pictures.json").write_text(json.dumps({"pictures": [{"id": "lab50", "prompt": "an old lab", "grid": True},
                                                                     {"id": "membrane", "prompt": "a membrane"},
                                                                     {"id": "kamra", "prompt": "a room"}],
                                                        "shots": {"S1": "lab50-1", "S2": "membrane", "S3": "kamra"}}),
                                             encoding="utf-8")
        (work / "maps.json").write_text(json.dumps({"schema": "bie.world-map/1", "look": "one look", "worlds": {
            "Purani prayogshala": {"picture": "lab50-1", "type": "photo", "at": {"Mez": [50, 70]},
                                   "people": [{"face": [32, 44], "voice": "man"}], "clear": [[50, 10]]},
            "Membrane ka tukda": {"picture": "membrane", "type": "cutaway", "at": {"ATP synthase": [60, 52]},
                                  "painted": ["H⁺"], "clear": [[50, 54]]}}}), encoding="utf-8")
        shelf = tmp / "shelf"
        shelf.mkdir()
        for pid, world, at in (("lab50-1", "Purani prayogshala", {"Mez": [40, 75], "Khidki": [80, 20]}),
                               ("kamra", "Agarbatti wala kamra", {"Agarbatti": [30, 60]})):
            c = aankh.card(FIX / "aankh" / f"{pid}.jpg", pid, world,
                           {"at": at, "people": [{"face": [32.5, 44], "voice": "man"}, {"face": [51, 43], "voice": "man2"},
                                                 {"face": [72, 45], "voice": "woman"}] if pid == "lab50-1" else []})
            (shelf / f"{pid}.json").write_text(json.dumps(c, ensure_ascii=False), encoding="utf-8")
        return work, shelf

    def test_a_picture_on_the_shelf_brings_its_card_and_a_new_one_gets_a_card(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            work, shelf = self._work(Path(tmp))
            ai = json.loads((work / "maps.json").read_text(encoding="utf-8"))
            report = aankh.lay(work, shelf)
            self.assertEqual(report["almaari"], ["lab50-1", "kamra"])
            self.assertEqual(report["new"], ["membrane"])
            self.assertEqual(report["filled"], ["Agarbatti wala kamra"])     # the place step left it out; its card is here
            self.assertEqual(json.loads((work / "maps-ai.json").read_text(encoding="utf-8")), ai)
            laid = json.loads((work / "maps.json").read_text(encoding="utf-8"))
            self.assertEqual(laid["look"], "one look")
            lab = laid["worlds"]["Purani prayogshala"]
            self.assertEqual(lab["at"], {"Mez": [50, 70]})                    # this run's own words stay
            self.assertNotEqual(lab["clear"], [[50, 10]])                      # the card's clear places
            self.assertEqual(laid["worlds"]["Agarbatti wala kamra"]["at"], {"Agarbatti": [30, 60]})
            self.assertEqual(laid["cards"]["membrane"]["from"], "aankh")
            new = json.loads((work / "cards" / "membrane.json").read_text(encoding="utf-8"))
            self.assertEqual(new["id"], aankh.sha1_of(FIX / "aankh" / "membrane.jpg"))   # its id: the JPEG it came from
            self.assertEqual(new["naksha"]["painted"], ["H⁺"])
            self.assertEqual(new["prompt"], "a membrane")
            self.assertEqual(new["file"], "pictures/membrane.jpg")
            again = aankh.lay(work, shelf)                                      # laid again: on the AI's own maps
            self.assertEqual(again["almaari"], report["almaari"])
            self.assertEqual(json.loads((work / "maps.json").read_text(encoding="utf-8")), laid)
            self.assertEqual(json.loads((work / "maps-ai.json").read_text(encoding="utf-8")), ai)

    def test_a_redrawn_picture_is_a_new_picture(self):
        import tempfile
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            work, shelf = self._work(Path(tmp))
            before = aankh.picture_ids(work)
            self.assertEqual(before["lab50-1"], aankh.sha1_of(FIX / "aankh" / "lab50-1.jpg"))
            Image.new("RGB", (640, 360), (10, 10, 10)).save(work / "pictures" / "lab50-1.png")
            after = aankh.picture_ids(work)
            self.assertNotEqual(after["lab50-1"], before["lab50-1"])
            self.assertEqual(after["lab50-1"], hashlib.sha1(aankh.jpeg_bytes(work / "pictures" / "lab50-1.png")).hexdigest())
            self.assertEqual(aankh.lay(work, shelf)["almaari"], ["kamra"])     # its old card no longer fits it


def has_cv2() -> bool:
    try:
        import cv2  # noqa: F401
    except Exception:  # noqa: BLE001
        return False
    return True


class TheEyesFindAreas(unittest.TestCase):
    """Aankh 2 (job k7, Navin, 9 December 2026: "h plus inke beech mein jama hote theek se nhi rakhe gaye hain"): a named
    place's whole area grown from its point over its own colour. Where OpenCV is missing (the CI runners) there are no
    areas, never a guess; where it is, the mitochondrion's intermembrane space is the thin golden band."""

    def test_the_intermembrane_space_is_a_thin_band(self):
        found = aankh.areas(aankh.load(FIX / "aankh" / "mito-640.jpg"),
                            {"Intermembrane space": [84, 73], "ETS": [[28, 60], [44.5, 63]]})
        if not has_cv2():
            self.assertEqual(found, {})
            return
        self.assertNotIn("ETS", found)                       # a place named by several points has no single area
        band = found["Intermembrane space"]
        self.assertLess(band["share"], 15)
        self.assertTrue(chhaya_film.in_poly(band["poly"], [84, 73]))
        self.assertFalse(chhaya_film.in_poly(band["poly"], [55, 36]))   # the matrix is not the band
        self.assertFalse(chhaya_film.in_poly(band["poly"], [87, 80]))   # nor is the outer skin below it

    def test_a_card_carries_the_areas_from_the_eyes(self):
        c = aankh.card(FIX / "aankh" / "mito-640.jpg", "mito", "Mitochondria", {"at": {"Intermembrane space": [84, 73]}})
        if not has_cv2():
            self.assertNotIn("areas", c["naksha"])
            return
        self.assertIn("Intermembrane space", c["naksha"]["areas"])
        self.assertEqual(c["source"]["areas"], "aankh")
        self.assertIn("areas", aankh.world_from_card(c))


    def test_an_area_keeps_to_its_own_colour(self):
        # kadam 10 (job k8, L4 and L6): the bucket's light blue water grew over the grey metal round it, its handle and
        # the floor's shadow; lightness may change across an area, its colour hardly
        import numpy as np
        rgb = np.full((180, 320, 3), 245, np.uint8)                   # a white ground
        rgb[30:160, 64:256] = (200, 200, 200)                         # the bucket's grey metal round the water
        rgb[40:150, 80:240] = (170, 205, 225)                         # the light blue water
        rgb[40:150, 80:160] = (160, 196, 218)                         # in shade on one side
        found = aankh.areas(rgb, {"Balti ka paani": [40, 50]})
        if not has_cv2():
            self.assertEqual(found, {})
            return
        water = found["Balti ka paani"]
        self.assertGreater(water["share"], 25)                        # both the lit and the shaded water
        self.assertGreaterEqual(water["box"][0], 24)                  # and none of the metal round it (the old rule
        self.assertLessEqual(water["box"][2], 76)                     # took it: 43 %, box 20-80)
        self.assertLessEqual(water["box"][3], 84)

    def test_a_body_of_many_shades_is_cut_out_of_its_box(self):
        """Job bi2-g: a point told only one of its shades, and the picture of a good game was sent back."""
        if not has_cv2():
            return
        rng = np.random.default_rng(3)
        picture = np.zeros((360, 640, 3), np.uint8)
        picture[:] = (190, 226, 190)
        picture[200:] = (150, 205, 250)
        picture[150:240, ::4] = (225, 205, 120)                         # a striped wall behind it
        yy, xx = np.mgrid[0:360, 0:640]
        body = ((xx - 200) / 90) ** 2 + ((yy - 190) / 100) ** 2 < 1
        shade = rng.integers(0, 3, (12, 22)).repeat(30, 0).repeat(30, 1)[:360, :640]
        colours = np.array([[20, 120, 30], [70, 190, 40], [170, 210, 40]], np.uint8)
        picture[body] = colours[shade][body]
        at, box = {"Bhatti": [200 / 6.4, 190 / 3.6]}, [110 / 6.4, 90 / 3.6, 290 / 6.4, 290 / 3.6]
        alone, boxed = aankh.areas(picture, at, cutter=Nahi()), aankh.areas(picture, at, cutter=Nahi(), dibbe={"Bhatti": box})
        self.assertLess(alone.get("Bhatti", {"share": 0})["share"], 0.4 * body.mean() * 100)
        self.assertEqual(boxed["Bhatti"]["by"], "dibba")
        self.assertAlmostEqual(boxed["Bhatti"]["share"], body.mean() * 100, delta=0.12 * body.mean() * 100)
        ground = aankh.areas(picture, {"Aasman": [80, 10]}, cutter=Nahi(), dibbe={"Aasman": [60, 2, 95, 40]})
        self.assertNotEqual(ground.get("Aasman", {}).get("by"), "dibba")      # a plain ground is no body: its own colour finds it
        self.assertIsNone(aankh.dibbe_se(picture, [60, 2, 95, 40]))

    def test_a_thing_in_two_halves_is_cut_whole_from_what_the_look_knows_of_it(self):
        """11.10.4 b, lines 14, 15 and 23: of two guard cells one was lit, or the shut pore as the cell beside it."""
        if not has_cv2():
            return
        yy, xx = np.mgrid[0:360, 0:640]
        halves = [((xx - c) / 60) ** 2 + ((yy - 180) / 70) ** 2 < 1 for c in (265, 375)]      # two doors that touch
        rgb = np.full((360, 640, 3), 225, np.uint8)
        rgb[halves[0] | halves[1]] = (120, 60, 20)
        rgb[:, 318:322] = (225, 225, 225)

        class Cutter:
            def look(self, image):
                pass

            def mask(self, inside, outside, box):
                return (halves[0] | halves[1] if box else halves[0]), .95

        world = {"at": {"Darwaze": [265 / 6.4, 50]}, "parts": [{"name": "Darwaze", "box": [32, 30.5, 68, 69.5], "inside": [[38, 50], [45, 45], [56, 45], [62, 50]], "outside": [[25, 50], [50, 20], [75, 50]]}]}
        want = aankh.dibbe_ke(world)
        found = aankh.areas(rgb, world["at"], cutter=Cutter(), dibbe=want)["Darwaze"]
        self.assertEqual((found["by"], round(found["box"][0]) <= 33, round(found["box"][2]) >= 66), ("dibba", True, True))
        alag = json.loads(json.dumps(world))                            # what stands between is known not to be of it: two bodies that stand apart
        alag["parts"][0]["outside"] = [[50, 50], [41, 50]]
        self.assertNotEqual(aankh.areas(rgb, world["at"], cutter=Cutter(), dibbe=aankh.dibbe_ke(alag))["Darwaze"]["by"], "dibba")
        self.assertEqual((aankh.dibbe_ke(world, {"Darwaze": [20, 20]}), aankh.dibbe_ke({"parts": [{"name": "Darwaze", "box": [32, 30, 68, 70]}]})), ({}, {}))      # it stands elsewhere now; or nothing is known but its box

    def test_an_outline_that_ran_over_in_a_later_state_is_not_kept(self):
        was = {"Chhed": {"box": [48, 38, 52, 54]}, "Patti": {"box": [30, 20, 40, 60]}}
        now = {"Chhed": {"box": [48, 37, 62, 55]}, "Patti": {"box": [20, 50, 60, 58]}, "Naya": {"box": [0, 0, 50, 50]}}
        self.assertEqual(sorted(aankh.haalat_ke(now, was, {"Patti": [40, 54]})), ["Naya", "Patti"])      # the leaf lies elsewhere and otherwise now: it may

    def test_an_older_card_gets_its_areas_made_again(self):
        old = aankh.card(FIX / "aankh" / "mito-640.jpg", "mito", "Mitochondria", {"at": {"Intermembrane space": [84, 73]}})
        old["naksha"].pop("areas_v", None)
        old["naksha"]["areas"] = {"Intermembrane space": {"poly": [[0, 0], [1, 0], [1, 1]], "box": [0, 0, 1, 1], "share": 9}}
        new = aankh.with_fresh_areas(old, FIX / "aankh" / "mito-640.jpg")
        if not has_cv2():
            self.assertIs(new, old)
            return
        self.assertEqual(new["naksha"]["areas_v"], aankh.AREAS_V)
        self.assertNotEqual(new["naksha"]["areas"]["Intermembrane space"]["share"], 9)
        self.assertEqual(old["naksha"]["areas"]["Intermembrane space"]["share"], 9)   # the shelf's card is not changed


class TheOutlineIsClean(unittest.TestCase):
    """Claude's demo v2 of 11.6.3b (9 December 2026): the balloon's outline came out jagged and long outlines were cut.
    The pictures are drawn with numpy alone; where OpenCV is missing (the CI runners; BIE's gate allows no skipped test)
    the eyes find no areas, never a guess."""

    @staticmethod
    def disc(rgb, cx, cy, rx, ry, colour):
        import numpy as np
        yy, xx = np.ogrid[:rgb.shape[0], :rgb.shape[1]]
        rgb[((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1] = colour

    def test_a_round_field_with_a_shine_and_a_shaded_bay_is_drawn_round(self):
        import numpy as np
        from bie.brain import aankh
        rgb = np.full((360, 640, 3), 200, np.uint8)
        self.disc(rgb, 320, 180, 90, 90, (230, 190, 60))                      # a golden balloon on grey
        self.disc(rgb, 290, 150, 18, 18, (255, 250, 235))                     # its shine
        self.disc(rgb, 320, 268, 34, 22, (150, 110, 30))                      # a shaded bay open at its foot
        found = aankh.areas(rgb, {"Gubbara": [50, 40]})
        if not has_cv2():
            self.assertEqual(found, {})
            return
        import cv2
        got = found["Gubbara"]
        xs, ys = [q[0] for q in got["poly"]], [q[1] for q in got["poly"]]
        self.assertLessEqual(len(got["poly"]), aankh.AREA_POINTS)
        self.assertGreater(max(ys), 72)                       # its foot is drawn across the bay, not up into it
        self.assertTrue(cv2.isContourConvex(np.array([[[q[0] * 10, q[1] * 10]] for q in got["poly"]], np.int32)))
        self.assertAlmostEqual((min(xs) + max(xs)) / 2, 50, delta=2)

    def test_a_balloon_whose_skin_thickens_at_the_top_is_drawn_as_an_ellipse(self):
        """Job k13 (11.6.3b) against Claude's demo v2: the balloon's inside stopped where its pink skin thickens by the
        knot, and its outline ran flat across the top."""
        import numpy as np
        from bie.brain import aankh
        rgb = np.full((360, 640, 3), (90, 170, 200), np.uint8)              # water
        self.disc(rgb, 320, 180, 100, 100, (235, 150, 190))                    # the balloon's pink skin
        self.disc(rgb, 320, 190, 88, 88, (205, 225, 235))                      # its clear inside, the skin thick on top
        top = rgb[:120]
        top[(top == (205, 225, 235)).all(axis=2)] = (235, 150, 190)            # the skin thicker still by the knot
        found = aankh.areas(rgb, {"Gubbara": [50, 55]})
        if not has_cv2():
            self.assertEqual(found, {})
            return
        poly = found["Gubbara"]["poly"]
        self.assertEqual(len(poly), aankh.ELLIPSE_POINTS)
        ys = sorted(q[1] for q in poly)
        self.assertGreater(ys[2] - ys[0], 0.15)               # no flat run across the top
        self.assertAlmostEqual(found["Gubbara"]["box"][0], (320 - 88) / 6.4, delta=2)

    def test_a_square_field_is_not_drawn_as_an_ellipse(self):
        import numpy as np
        from bie.brain import aankh
        rgb = np.full((360, 640, 3), 200, np.uint8)
        rgb[80:280, 220:420] = (230, 190, 60)
        found = aankh.areas(rgb, {"Dibba": [50, 50]})
        if not has_cv2():
            self.assertEqual(found, {})
            return
        self.assertLess(len(found["Dibba"]["poly"]), 10)

    @staticmethod
    def ragged_and_whole():
        """A lumen-like strip whose grow is ragged (bays cut into its top), and SAM's whole cut of it."""
        import numpy as np
        grown = np.zeros((360, 640), bool)
        grown[180:230, 80:560] = True
        for x in range(100, 540, 40):                                          # bays where the texture stopped the grow
            grown[180:215, x:x + 20] = False
        cut = np.zeros((360, 640), bool)
        cut[175:235, 75:565] = True
        return grown, cut

    def test_sam_takes_over_a_ragged_grow_and_leaves_a_whole_one(self):
        """aankh 3 (job k14): the thylakoid's lumen grew as a jagged strip; SAM's cut of it is whole."""
        if not has_cv2():
            return
        from bie.brain import aankh
        grown, cut = self.ragged_and_whole()
        self.assertEqual(aankh.sam_or_grow(grown, cut, 0.9)[1], "sam")
        self.assertEqual(aankh.sam_or_grow(grown, cut, 0.5)[1], "grow")          # SAM unsure: the grow stays
        whole = cut.copy()
        self.assertEqual(aankh.sam_or_grow(whole, cut, 0.99)[1], "grow")         # a whole grow (the balloon) stays

    def test_sam_alone_only_when_sure_and_never_the_ground_or_a_speck(self):
        if not has_cv2():
            return
        import numpy as np
        from bie.brain import aankh
        grown, cut = self.ragged_and_whole()
        self.assertEqual(aankh.sam_or_grow(None, cut, 0.9)[1], "sam")            # the grow found nothing (PS II)
        self.assertEqual(aankh.sam_or_grow(None, cut, 0.7)[1], "")
        ground = np.ones((360, 640), bool)
        ground[60:300, 100:540] = False                                         # everything round the picture's thing
        self.assertEqual(aankh.sam_or_grow(None, ground, 0.99)[1], "")
        speck = np.zeros((360, 640), bool)
        speck[200:208, 300:308] = True
        self.assertEqual(aankh.sam_or_grow(grown, speck, 0.99)[1], "grow")

    def test_the_areas_say_which_eyes_made_them(self):
        if not has_cv2():
            return
        import numpy as np
        from bie.brain import aankh
        grown, cut = self.ragged_and_whole()
        rgb = np.full((360, 640, 3), 230, np.uint8)
        rgb[grown] = (200, 150, 40)

        class Cutter:
            def look(self, image):
                self.size = image.size

            def mask(self, inside, outside, box):
                return cut, 0.93

        found = aankh.areas(rgb, {"Lumen": [50, 60]}, cutter=Cutter())
        self.assertEqual(found["Lumen"]["by"], "sam")
        self.assertAlmostEqual(found["Lumen"]["share"], round(cut.mean() * 100, 1), delta=0.3)
        import os
        os.environ["BIE_SAM"] = "0"
        try:
            self.assertEqual(aankh.areas(rgb, {"Lumen": [50, 60]})["Lumen"]["by"], "grow")
        finally:
            os.environ.pop("BIE_SAM", None)

    def test_a_cut_that_is_only_the_head_of_a_thing_is_made_again_from_its_box(self):
        if not has_cv2():
            return
        import numpy as np
        from bie.brain import aankh
        rgb, yy, xx = np.full((360, 640, 3), 230, np.uint8), *np.mgrid[0:360, 0:640]
        head = ((xx - 320) / 100) ** 2 + ((yy - 90) / 60) ** 2 < 1
        whole = head | (abs(xx - 320) < 45) & (yy >= 90) & (yy < 320)
        rgb[whole] = (120, 90, 180)

        class Cutter:
            def look(self, image):
                pass

            def mask(self, inside, outside, box):
                return (whole if box else head), 0.95

        at, box = {"Machine": [50, 25]}, [220 / 6.4, 30 / 3.6, 420 / 6.4, 320 / 3.6]
        self.assertAlmostEqual(aankh._ek_dibba(whole, box), 1.0, delta=0.03)
        self.assertLess(aankh._ek_dibba(head, box), aankh.DIBBA_SA)
        got = aankh.areas(rgb, at, cutter=Cutter(), dibbe={"Machine": box})["Machine"]
        self.assertEqual(got["by"], "dibba")
        self.assertAlmostEqual(got["share"], whole.mean() * 100, delta=0.6)
        self.assertEqual(aankh.areas(rgb, at, cutter=Cutter(), dibbe={"Machine": [220 / 6.4, 30 / 3.6, 420 / 6.4, 150 / 3.6]})["Machine"]["by"], "sam")      # its own box: it is whole

    def test_a_body_out_of_its_box_keeps_its_bumps(self):
        if not has_cv2():
            return
        import numpy as np
        from bie.brain import aankh
        yy, xx = np.mgrid[0:360, 0:640]
        turn = np.arctan2(yy - 180, xx - 320)
        body = np.hypot(xx - 320, yy - 180) < 100 + 7 * np.sin(9 * turn)
        round_, own = aankh._outline(body, 640), aankh._outline(body, 640, True)
        off = lambda c: max(abs(float(np.hypot(q[0][0] - 320, q[0][1] - 180)) - 100 - 7 * float(np.sin(9 * np.arctan2(q[0][1] - 180, q[0][0] - 320)))) for q in c)
        self.assertGreater(off(round_), 5)
        self.assertLess(off(own), 5)

    def test_a_thing_with_a_box_of_its_own_keeps_its_edge_when_it_was_cut_whole(self):
        """BIE's own games of 11.6 and 11.6.2: the cut of PS I was whole, and yet a smooth ring stood round it, off its edge. A place named by a point alone (a balloon's inside) stays the round field it was."""
        if not has_cv2():
            return
        import numpy as np
        from bie.brain import aankh
        yy, xx = np.mgrid[0:360, 0:640]
        body = np.hypot(xx - 320, yy - 180) < 100 + 7 * np.sin(9 * np.arctan2(yy - 180, xx - 320))
        rgb = np.full((360, 640, 3), 230, np.uint8)
        rgb[body] = (120, 90, 180)
        rgb[(abs(xx - 320) < 60) & (abs(yy - 180) < 8) | (abs(yy - 180) < 60) & (abs(xx - 320) < 8)] = (60, 160, 70)      # its own colour finds the mark on it, and not the body

        class Cutter:
            def look(self, image):
                pass

            def mask(self, inside, outside, box):
                return body, 0.95

        off = lambda poly: max(abs(float(np.hypot(x * 6.4 - 320, y * 3.6 - 180)) - 100 - 7 * float(np.sin(9 * np.arctan2(y * 3.6 - 180, x * 6.4 - 320)))) for x, y in poly)
        at, box = {"Machine": [50, 50]}, [213 / 6.4, 73 / 3.6, 427 / 6.4, 287 / 3.6]
        own, round_ = (aankh.areas(rgb, at, cutter=Cutter(), **more)["Machine"] for more in ({"dibbe": {"Machine": box}}, {}))
        self.assertEqual((own["by"], round_["by"]), ("sam", "sam"))
        self.assertLess(off(own["poly"]), 5)
        self.assertGreater(off(round_["poly"]), 5)

    def test_a_long_wavy_band_keeps_its_whole_outline(self):
        import numpy as np
        from bie.brain import aankh
        rgb = np.full((360, 640, 3), 230, np.uint8)
        xs = np.arange(5, 635)
        mid = 180 + (30 * np.sin(xs / 4)).astype(int)
        for x, y in zip(xs, mid):                                             # a wavy membrane across the picture
            rgb[max(0, y - 7):y + 7, max(0, x - 3):x + 4] = (40, 110, 110)
        found = aankh.areas(rgb, {"Membrane": [xs[300] / 6.4, mid[300] / 3.6]})
        if not has_cv2():
            self.assertEqual(found, {})
            return
        got = found["Membrane"]
        self.assertLessEqual(len(got["poly"]), aankh.AREA_POINTS)
        self.assertLess(got["box"][0], 5)
        self.assertGreater(got["box"][2], 95)                 # from one edge to the other: nothing cut off


if __name__ == "__main__":
    unittest.main()


B2_FLOW = [[28, 70], [37, 70], [45, 70], [54, 63], [61, 66], [66, 75]]     # job b2's dam map: the water's road


def dam_world(**more) -> dict:
    return dict({"picture": "baandh", "type": "cutaway", "parts": [], "flow": {"what": "water", "points": B2_FLOW},
                 "at": {"turbine": [54, 63], "Baandh ki deewaar": [41, 52], "pump": [82, 61]}}, **more)


class TheEyesFindWheels(unittest.TestCase):
    """Aankh 3 (Navin on job b2, 10 December 2026: "turbine nhi ghumta"; on job b3, 11 December: "Maine original mein bas
    teen changes karne ko bola tha"): a face-on wheel the flow runs past is found by code (a hub and a rim around one
    centre) and cut as a disc, so a film keeps its own map and still turns its wheel. The fixtures are job b2's and job
    b3's dam pictures at 800 x 450."""

    def setUp(self):
        self.b2 = aankh.load(FIX / "aankh" / "baandh-b2.jpg")
        self.b3 = aankh.load(FIX / "aankh" / "baandh-b3.jpg")

    def test_the_turbine_of_job_b2_from_the_maps_point_off_its_hub(self):
        got = aankh.wheel(self.b2, [54, 63])
        self.assertIsNotNone(got)
        # the hub's centre (the eyes' area for "turbine" was the hub: box 52.8-56.1 x 62.5-68.3)
        self.assertLess(math.hypot(got["centre"][0] - 54.45, got["centre"][1] - 65.4), 0.6, got)
        self.assertTrue(35 <= got["r"] <= 40, got)          # the blades' ring, inside the blue casing
        self.assertTrue(12 <= got["hub"] <= 16, got)
        w, h = 800, 450                                     # its box is a square in pixels: the disc is round
        self.assertAlmostEqual((got["box"][2] - got["box"][0]) * w, (got["box"][3] - got["box"][1]) * h, delta=60)

    def test_the_turbine_of_job_b3_turns_its_blades_not_its_casing(self):
        got = aankh.wheel(self.b3, [49, 68.5])
        self.assertIsNotNone(got)
        self.assertTrue(any(r > got["r"] + 2 for r, _ in got["rings"]), got)   # the casing's ring was seen ...
        self.assertTrue(37 <= got["r"] <= 41, got)                            # ... and the rim is the blades'

    def test_nothing_else_on_the_dam_is_a_wheel(self):
        # the wall, the pump, the upper water, the gate, the power line, the meter
        for at in ([41, 52], [82, 61], [16, 62], [37, 69], [69, 36], [87, 51]):
            self.assertIsNone(aankh.wheel(self.b2, at), at)

    def test_a_ring_alone_or_plain_ground_is_no_wheel_and_a_drawn_wheel_is_one(self):
        from PIL import ImageDraw
        plain = np.full((450, 800, 3), 128, np.uint8)
        self.assertIsNone(aankh.wheel(plain, [50, 50]))
        ring = Image.new("RGB", (800, 450), (200, 200, 200))
        ImageDraw.Draw(ring).ellipse((360, 185, 440, 265), outline=(30, 30, 30), width=4)
        self.assertIsNone(aankh.wheel(np.asarray(ring), [50, 50]))           # one ring: a pipe's end, a bolt, a coin
        drawn = Image.new("RGB", (800, 450), (200, 200, 200))
        d = ImageDraw.Draw(drawn)
        d.ellipse((350, 175, 450, 275), fill=(90, 90, 100), outline=(20, 20, 20), width=4)       # the rim, r = 50
        for k in range(12):
            a = k * math.pi / 6
            d.line((400 + 18 * math.cos(a), 225 + 18 * math.sin(a), 400 + 46 * math.cos(a), 225 + 46 * math.sin(a)),
                   fill=(230, 230, 230), width=5)
        d.ellipse((382, 207, 418, 243), fill=(160, 160, 170), outline=(20, 20, 20), width=4)     # the hub, r = 18
        got = aankh.wheel(np.asarray(drawn), [52, 47])
        self.assertIsNotNone(got)
        self.assertLess(math.hypot(got["centre"][0] - 50, got["centre"][1] - 50), 0.5, got)
        self.assertTrue(46 <= got["r"] <= 53, got)

    def test_the_wheels_of_a_world_are_those_its_flow_runs_past(self):
        added, missed = aankh.wheels(dam_world(), self.b2)
        self.assertEqual(missed, [])
        self.assertEqual([p["id"] for p in added], ["turbine"])
        part = added[0]
        self.assertTrue(part["disc"])
        self.assertEqual((part["name"], part["seen"], part["by"]), ("turbine", "front", "aankh"))
        x0, y0, x1, y1 = part["box"]
        self.assertTrue(x0 < part["inside"][0][0] < x1 and y0 < part["inside"][0][1] < y1)
        for q in part["inside"]:
            self.assertTrue(x0 <= q[0] <= x1 and y0 <= q[1] <= y1, q)
        for q in part["outside"]:                           # just past the rim, off the disc
            self.assertFalse(x0 + 1 < q[0] < x1 - 1 and y0 + 1 < q[1] < y1 - 1 and
                             math.hypot((q[0] - (x0 + x1) / 2) / (x1 - x0), (q[1] - (y0 + y1) / 2) / (y1 - y0)) < 0.5, q)
        self.assertEqual(aankh.wheels(dam_world(flow={}), self.b2), ([], []))          # no flow: nothing turns it
        far = dam_world(flow={"what": "water", "points": [[10, 20], [20, 20]]})
        self.assertEqual(aankh.wheels(far, self.b2), ([], []))                          # the flow runs elsewhere
        cut = dam_world(parts=[{"id": "turbine", "name": "turbine", "box": [50, 57, 59, 74]}])
        self.assertEqual(aankh.wheels(cut, self.b2), ([], []))                          # the map cut it already
        self.assertEqual(aankh.wheels(dam_world(), self.b2[:, :, :] * 0 + 128), ([], ["turbine"]))   # looked, not found

    def test_a_run_laid_by_the_eyes_gets_its_wheel_part_once(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "work"
            (work / "pictures").mkdir(parents=True)
            Image.open(FIX / "aankh" / "baandh-b2.jpg").convert("RGB").save(work / "pictures" / "baandh.png")
            ai = {"schema": "bie.world-map/1", "worlds": {"Baandh": dam_world()}}
            (work / "maps.json").write_text(json.dumps(ai), encoding="utf-8")
            shelf = Path(tmp) / "shelf"
            shelf.mkdir()
            report = aankh.lay(work, shelf)
            self.assertEqual([(w["world"], w["part"]) for w in report["wheels"]], [("Baandh", "turbine")])
            laid = json.loads((work / "maps.json").read_text(encoding="utf-8"))
            self.assertEqual([p["id"] for p in laid["worlds"]["Baandh"]["parts"]], ["turbine"])
            self.assertEqual(json.loads((work / "maps-ai.json").read_text(encoding="utf-8")), ai)   # the AI's map as it was
            aankh.lay(work, shelf)                                                   # laid again (a resumed run)
            again = json.loads((work / "maps.json").read_text(encoding="utf-8"))
            self.assertEqual([p["id"] for p in again["worlds"]["Baandh"]["parts"]], ["turbine"])
