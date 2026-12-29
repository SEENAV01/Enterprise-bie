"""Sach and the film mutation test (research directions R2 and R7; Navin, 17 December 2026).

``bie/brain/sach.py`` challenges a film's words, names and roads against settled science; ``tools/film_mutation.py``
puts controlled mistakes into copies of the films Navin passed and measures what BIE's checks catch. A check that flags
a passed output is wrong, not the output, so every check is held at zero on every locked output; the catches measured
on 17 December 2026 are floors a later change may raise but never lower."""
from __future__ import annotations

import copy
import gzip
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)

from bie.brain import sach  # noqa: E402
import film_mutation  # noqa: E402

PASSED = ROOT / "tests" / "fixtures" / "passed_outputs"


def texts(value):
    if isinstance(value, dict):
        for v in value.values():
            yield from texts(v)
    elif isinstance(value, list):
        for v in value:
            yield from texts(v)
    elif isinstance(value, str):
        yield value


class Claims(unittest.TestCase):
    def test_wrong_sides_are_found(self):
        wrong = [
            "Toh dekho, stroma mein H⁺ ki ginti badhti jaati hai.",                  # gather on the low side
            "Toh chloroplast ke andar lumen mein H⁺ ghatte jaate hain.",            # fall on the high side
            "NADPH banne ke liye H⁺ lumen se hi aate hain.",                        # NADPH from the lumen
            "Udhar lumen mein PQ ne H⁺ uthaye.",                                    # PQ picks up in the lumen
            "Yeh enzyme membrane ki lumen wali taraf baitha hai, NADP reductase.",  # the FNR on the lumen side
            "Saath mein stroma ka pH bhi kaafi gir jaata hai.",                     # the stroma's pH falls
            "Lumen ka pH lagbhag 8 rehta hai.",                                     # the lumen at pH 8
            "Dekho, jahan stroma aur stroma ke H⁺ badalte hain.",                   # one place twice
            "Bahar balti ka paani lumen hai.",                                      # the outside called the lumen
            "In the stroma, protons accumulate as the chain runs.",
        ]
        for line in wrong:
            self.assertTrue(sach.claims(line), line)

    def test_right_questions_and_negations_are_left_alone(self):
        right = [
            "Toh chloroplast ke andar stroma mein H⁺ ghatte jaate hain, aur lumen mein jama hote jaate hain.",
            "Lumen mein H⁺ badhna aur stroma mein ghatna thylakoid membrane ke across gradient banata hai.",
            "Matlab dekho, NADPH ke har molecule ke saath stroma ka ek aur H⁺ kam ho jaata hai.",
            "Ab socho, kya yeh H⁺ lumen se nikal kar bahar stroma mein chale jaate hain?",
            "Yeh H⁺ lumen se nikal kar bahar nahi ja paate.",
            "baayein PQ stroma ke H⁺ lumen mein le jaaye, daayein FNR stroma ke H⁺ NADPH mein",
            "Inke aas-paas ka fluid stroma hai; stroma aur stroma lamellae alag cheezein hain.",
            "Lumen ka pH lagbhag 5 tak gir jaata hai, jabki stroma ka pH lagbhag 8 rehta hai.",
        ]
        for line in right:
            self.assertEqual(sach.claims(line), [], line)

    def test_charges(self):
        self.assertTrue(sach.bare_charges("ek H lumen mein jaata hai"))
        self.assertTrue(sach.bare_charges("NADP ko do electron milte hain"))
        for line in ("Is reduction ko karaane wala enzyme NADP reductase hai.", "H₂O molecule: ek O, do H",
                     "Glucose mein 6 C, 12 H aur 6 O atoms.", "Yeh H carrier wahi PQ hai."):
            self.assertEqual(sach.bare_charges(line), [], line)
        film = {"shots": [{"id": "S1", "sentences": [
            {"roman": "", "moves": [{"what": "H", "points": [[1, 1], [2, 2]]}],
             "reacts": [{"inputs": [{"what": "H"}], "outputs": [{"what": "H+"}, {"what": "e-"}]}]}]}]}
        found = sach.charges(film)
        self.assertEqual(len(found), 1, found)                # the moving H, not the atom in the joining
        self.assertIn("a moving thing", found[0])

    def test_lookalikes(self):
        film = {"shots": [{"id": "S1", "sentences": [{"roman": "NADP⁺ electron lekar NADH banta hai."},
                                                     {"roman": "Yeh NADPH Calvin cycle mein jaata hai."}]}]}
        self.assertEqual(len(sach.confusions(film, {"points": [{"point": "NADP+ is reduced"}]})), 1)
        film["shots"][0]["sentences"][0]["roman"] = "NADP⁺ electron lekar NADPH banta hai."
        self.assertEqual(sach.confusions(film, {"points": []}), [])


class Picture(unittest.TestCase):
    MAPS = {"worlds": {"chain": {"areas": {
        "PS II": {"box": [0, 40, 20, 60], "share": 4}, "PQ": {"box": [25, 40, 35, 60], "share": 2},
        "FNR": {"box": [80, 40, 95, 60], "share": 3}, "Lumen": {"box": [0, 60, 100, 100], "share": 30},
        "Stroma": {"box": [0, 0, 100, 38], "share": 30}, "ATP synthase": {"box": [60, 38, 70, 62], "share": 2}}}}}

    def film(self, moves=(), pins=(), roman=""):
        return {"shots": [{"id": "S1", "place": "chain", "sentences": [
            {"roman": roman, "moves": list(moves), "pins": list(pins)}]}]}

    def test_an_electron_going_back_is_found(self):
        back = self.film([{"what": "e-", "points": [[85, 50], [10, 50]]}])
        self.assertTrue(sach.roads(back, self.MAPS))
        self.assertEqual(sach.roads(self.film([{"what": "e-", "points": [[10, 50], [85, 50]]}]), self.MAPS), [])

    def test_protons_need_a_gate_to_run_down(self):
        down = self.film([{"what": "H+", "points": [[30, 80], [30, 20]]}])
        self.assertTrue(sach.roads(down, self.MAPS))
        through = self.film([{"what": "H+", "points": [[30, 80], [30, 20]]}], roman="ATP synthase ke raaste")
        self.assertEqual(sach.roads(through, self.MAPS), [])
        self.assertEqual(sach.roads(self.film([{"what": "H+", "points": [[30, 20], [30, 80]]}]), self.MAPS), [])

    def test_a_road_away_from_where_it_goes(self):
        away = self.film([{"what": "e-", "to": "FNR", "points": [[60, 50], [20, 50]]}])
        self.assertTrue(sach.roads(away, self.MAPS))

    def test_a_name_far_from_its_thing(self):
        self.assertTrue(sach.names(self.film(pins=[{"label": "FNR", "x": 10, "y": 50}]), self.MAPS))
        self.assertEqual(sach.names(self.film(pins=[{"label": "FNR", "x": 88, "y": 50}]), self.MAPS), [])


# Known issues in passed outputs, each by Navin's decision: kept as the benchmark, corrected in the next version.
sys.path.insert(0, str(ROOT / "tools"))
import passed_outputs  # noqa: E402
AT_ONCE_FILES = set(passed_outputs.KNOWN_ISSUES)


def _sha(path) -> str:
    import hashlib
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class PassedOutputsStayClean(unittest.TestCase):
    """A science check that flags anything Navin passed is a false alarm, apart from a known issue he has decided."""

    def test_the_known_issue_is_found_and_only_there(self):
        kept = json.load(gzip.open(PASSED / "code_form" / "k18-1163b.json.gz", "rt", encoding="utf-8"))
        found = [x for x in sach.words(kept["film"], kept["question"]) if "all at once" in x]
        self.assertEqual(len(found), 1, found)
        self.assertIn("1 : 0 : 1 : 2", found[0])
        where = set()                                   # its dependents: every locked output that carries it
        for path in sorted(PASSED.rglob("*.json.gz")):
            with gzip.open(path, "rt", encoding="utf-8") as f:
                if any("all at once" in x for t in texts(json.load(f)) if len(t) < 400 for x in sach.claims(t)):
                    where.add(path.name)
        self.assertEqual(where, AT_ONCE_FILES)
        for line in ("PS II mein do paani ke molecules se ek O₂ banti hai. Poore chakra mein kul chaar H⁺ lumen mein "
                     "nikalte hain. Ye alag-alag kadamon par nikalte hain.",        # the wording for the next version
                     "Paani tootne se H⁺ ek saath nahi, alag-alag kadamon par nikalte hain."):
            self.assertEqual(sach.claims(line), [], line)
        self.assertTrue(sach.claims("Water is split and its four protons are released at once into the lumen."))

    def test_the_allowance_is_exact_to_its_artifact_and_lines(self):
        import copy
        path = PASSED / "code_form" / "k18-1163b.json.gz"
        kept, digest = json.load(gzip.open(path, "rt", encoding="utf-8")), _sha(path)
        old = [x for x in sach.words(kept["film"], kept["question"]) if "all at once" in x]
        self.assertTrue(old and all(passed_outputs.known_issue(path.name, x, digest) for x in old))
        # a new line with the same fault in the same file: not exempt
        film = copy.deepcopy(kept["film"])
        film["shots"][0]["sentences"][0]["roman"] = "Paani tootne par saare H⁺ ek hi baar mein lumen mein aate hain."
        new = [x for x in sach.words(film, kept["question"]) if "all at once" in x and x not in old]
        self.assertTrue(new)
        self.assertFalse(any(passed_outputs.known_issue(path.name, x, digest) for x in new))
        # the same fault in a newer version of the artifact (other bytes): not exempt
        self.assertFalse(any(passed_outputs.known_issue(path.name, x, "0" * 64) for x in old))
        # the same fault in another artifact that was never decided: not exempt
        self.assertFalse(any(passed_outputs.known_issue("b2-1163d.json.gz", x, digest) for x in old))
        # another finding in the decided artifact: not exempt
        self.assertFalse(passed_outputs.known_issue(path.name, "S1 sentence 1: H⁺ gather in the stroma ('x')", digest))

    def test_no_finding_on_any_locked_output(self):
        found = sorted(PASSED.rglob("*.json.gz"))
        self.assertTrue(found)
        for path in found:
            digest = _sha(path)
            with gzip.open(path, "rt", encoding="utf-8") as f:
                kept = json.load(f)
            for t in texts(kept):
                if len(t) < 400:                              # sentences, not whole pages of book text
                    got = [x for x in sach.claims(t) if not passed_outputs.known_issue(path.name, x, digest)]
                    self.assertEqual(got, [], (path.name, t[:80]))
            if isinstance(kept.get("film"), dict) and kept.get("question"):
                got = [x for x in sach.words(kept["film"], kept["question"])
                       if not passed_outputs.known_issue(path.name, x, digest)]
                self.assertEqual(got, [], path.name)
            if kept.get("maps") and kept.get("chhaya"):
                ctx = film_mutation.prepare(kept)
                self.assertEqual(sach.picture(kept["film"], ctx["maps"]), [], path.name)
        namuna = json.loads((ROOT / "bie/brain/namuna/script_11.6.3.json").read_text(encoding="utf-8"))
        for t in texts(namuna):
            self.assertEqual(sach.claims(t) + sach.bare_charges(t) if len(t) < 400 else [], [], t[:80])


class MutationTest(unittest.TestCase):
    """The film mutation test: the originals untouched, every kind made, the 17 December catches kept."""

    # caught on 17 December 2026 with bie.brain.sach (before it: direction 26, sign 63, labels 1, molecule 5,
    # compartment 11, pointer 3), per locked film
    # raised on 30 December 2026 with bie.brain.raah and bie.brain.kitne (before them: direction 7 and 25, pointer 5 and 2, quantity 1 and 3)
    FLOORS = {"b2-1163d.json.gz": {"direction": 17, "sign": 64, "labels_swapped": 4, "molecule": 6, "compartment": 12,
                                   "pointer": 6, "out_of_step": 24, "prerequisite": 4, "quantity": 3, "words_drift": 28},
              "k18-1163b.json.gz": {"direction": 32, "sign": 74, "labels_swapped": 2, "molecule": 2,
                                    "compartment": 12, "pointer": 7, "out_of_step": 25, "prerequisite": 4,
                                    "quantity": 4, "words_drift": 28}}

    @classmethod
    def setUpClass(cls):
        paths = [PASSED / "code_form" / name for name in cls.FLOORS]
        cls.before = {p.name: copy.deepcopy(film_mutation.load(p)["film"]) for p in paths}
        cls.report = film_mutation.run(paths=paths)

    def test_the_catches_hold(self):
        for name, floors in self.FLOORS.items():
            kinds = self.report["films"][name]["kinds"]
            for kind, floor in floors.items():
                self.assertGreaterEqual(kinds[kind]["caught"], floor, (name, kind, kinds[kind]["missed"][:3]))

    def test_what_teaches_nothing_wrong_is_counted_apart(self):
        kinds = self.report["kinds"]
        for kind in ("direction", "quantity"):                 # a jostling run back, "ek" the article, an endless stream: made, and not held against the checks
            self.assertLess(kinds[kind]["asli"], kinds[kind]["made"])
            self.assertGreater(kinds[kind]["asli_caught"], 0.6 * kinds[kind]["asli"], kind)
        self.assertEqual(kinds["sign"]["asli"], kinds["sign"]["made"])

    def test_few_false_alarms(self):
        neutral = self.report["kinds"]["neutral"]
        self.assertGreater(neutral["made"], 20)
        self.assertLessEqual(neutral["caught"], 1)          # k18 S11.2: rule E1's path-end distance (known, 17 Dec)

    def test_originals_untouched_and_every_kind_made(self):
        for name, film in self.before.items():
            self.assertEqual(film_mutation.load(PASSED / "code_form" / name)["film"], film)
        for kind in film_mutation.KINDS:
            self.assertGreater(self.report["kinds"][kind]["made"], 0, kind)


if __name__ == "__main__":
    unittest.main()
