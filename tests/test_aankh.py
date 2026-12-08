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


if __name__ == "__main__":
    unittest.main()
