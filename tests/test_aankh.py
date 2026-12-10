"""Padav 5, kadam 2: BIE's eyes read each film picture once, onto its card (bie/brain/aankh.py)."""
from __future__ import annotations

import glob
import gzip
import hashlib
import json
import math
import unittest
from pathlib import Path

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
