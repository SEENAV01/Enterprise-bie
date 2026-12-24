"""One id for a thing in film, game and notes (bie/brain/pehchaan.py, register L.18), in any chapter."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import gyaan, pehchaan  # noqa: E402

try:
    import rdkit  # noqa: F401
    RDKIT = True
except ImportError:
    RDKIT = False


class Names(unittest.TestCase):
    def test_every_name_of_a_thing_gives_one_id(self):
        for names in (("PGAL", "G3P", "3-phosphoglyceraldehyde", "Glyceraldehyde-3-phosphate"), ("Pyruvic acid", "pyruvate"),
                      ("H₂O", "Paani", "water", "Water molecule"), ("Krebs' cycle", "citric acid cycle", "TCA cycle"), ("Mitochondria", "Mitochondrion"),
                      ("Fructose 1, 6-bisphosphate", "fructose-1,6-bisphosphate")):
            self.assertEqual(len({pehchaan.cid(n) for n in names}), 1, names)
        self.assertNotEqual(pehchaan.cid("PGAL"), pehchaan.cid("DHAP"))
        self.assertNotEqual(pehchaan.cid("NADH"), pehchaan.cid("NADPH"))

    def test_a_thing_of_any_subject_gets_the_same_id_every_time(self):
        self.assertEqual(pehchaan.cid("Railway line", kind="roz"), "roz.railway-line")
        self.assertEqual(pehchaan.cid("Maang vakra (demand curve)", kind="abstract"), "abstract.maang-vakra")
        self.assertEqual(pehchaan.cid("महंगाई", kind="abstract"), pehchaan.cid("महंगाई", kind="abstract"))
        self.assertNotEqual(pehchaan.cid("महंगाई", kind="abstract"), pehchaan.cid("मांग", kind="abstract"))

    def test_the_book_is_consistent_with_what_bie_already_knows(self):
        rows = json.loads(pehchaan.BOOK.read_text(encoding="utf-8"))["things"]
        ids = [r["id"] for r in rows]
        self.assertEqual(len(ids), len(set(ids)))
        names = [pehchaan.plain(n) for r in rows for n in dict.fromkeys(pehchaan.plain(n) for n in r["names"])]
        self.assertEqual(len(names), len(set(names)))                       # no name belongs to two things
        kit = json.loads((ROOT / "bie/brain/molecule_kit.json").read_text(encoding="utf-8"))["molecules"]
        self.assertEqual({r["kit"] for r in rows if r.get("kit")}, set(kit))          # every kit molecule has its id
        self.assertFalse([r["gyaan"] for r in rows if r.get("gyaan") and r["gyaan"] not in gyaan.NAMES])


class SameEverywhere(unittest.TestCase):
    """The film, the game and the notes of a heading say a thing by its id, whatever name each uses."""
    KOSH = {"heading": "x", "vastu_kosh": [{"naam": "PGAL", "scale": "anu"}, {"naam": "Paani", "scale": "anu"}, {"naam": "Gaadi", "scale": "roz"}]}

    def test_the_chhaya_carries_the_ids(self):
        from bie.brain import chhaya
        got = chhaya.films(self.KOSH, {"a": {"lines": []}})["a"]["vastu_kosh"]
        self.assertEqual([v["id"] for v in got], ["anu.g3p", "anu.water", "roz.gaadi"])
        self.assertNotIn("id", self.KOSH["vastu_kosh"][0])                       # the writer's own file is not touched

    def test_a_film_says_which_lines_a_thing_is_on(self):
        film = pehchaan.of_film(dict(self.KOSH, lines=[{"n": 1, "cheezein": ["PGAL", "Gaadi"]}, {"n": 2, "cheezein": ["paani"]},
                                                       {"n": 4, "cheezein": ["PGAL", "Mitochondria"]}]))
        self.assertEqual(film["anu.g3p"], {"names": ["PGAL"], "lines": [1, 4]})
        self.assertEqual(film["koshika.mitochondrion"]["lines"], [4])
        self.assertEqual(film["anu.water"]["names"], ["Paani"])

    def test_a_game_that_calls_it_another_name_meets_the_film(self):
        film = pehchaan.of_film(dict(self.KOSH, lines=[{"n": 1, "cheezein": ["PGAL", "Gaadi", "Paani"]}]))
        game = pehchaan.of_game({"G3P", "H₂O", "RuBP"})
        got = pehchaan.milan({"film": film, "game": game})
        self.assertEqual(got["everywhere"], ["anu.g3p", "anu.water"])
        self.assertEqual(got["only"], {"film": ["roz.gaadi"], "game": ["anu.rubp"]})

    def test_the_notes_words_meet_the_film(self):
        notes = {"cards": [{"label": "Do raaste", "text": "DHAP badal kar PGAL banta hai, aur glucose-6-phosphate pehle bana tha."},
                           {"label": "Paani", "text": "ETS ke ant mein oxygen paani banati hai. Yeh pc ka kaam nahi."}]}
        got = pehchaan.of_notes(notes)
        self.assertEqual(got["anu.g3p"], {"names": ["PGAL"], "cards": [0]})
        self.assertEqual(got["anu.water"]["cards"], [1])
        self.assertIn("anu.glucose-6-phosphate", got)
        self.assertNotIn("anu.glucose", got)                         # the longer name, not the word inside it
        self.assertNotIn("koshika.plastocyanin", got)                # "pc" is not PC
        self.assertEqual(pehchaan.in_text("Demand badhi to price badha.", {"Demand": "abstract.demand"}), {"abstract.demand": "Demand"})
        from bie.brain import studio_book
        data = studio_book.player_data([{"qid": "q1", "notes": notes}], plan={"pillars": [{"id": "p", "title": "", "line": ""}],
                                       "questions": [{"id": "q1", "pillar": "p", "question": "?"}]}, tint="#fff")
        self.assertIn("anu.dhap", data["pillars"][0]["items"][0]["cheezein"])

    def test_a_built_game_carries_its_ids(self):
        import tempfile
        from bie.brain import khel
        form = json.loads((ROOT / "tests/fixtures/khel/demo-11.6/khel.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "g.html"
            khel.build(form, page, assets=ROOT / "tests/fixtures/khel/demo-11.6")
            got = khel.form_of(page.read_text(encoding="utf-8"))["cheezein"]
        self.assertTrue(got)
        self.assertFalse([i for i, v in got.items() if not v["names"]])
        self.assertIn("anu.atp", got)


@unittest.skipUnless(RDKIT, "RDKit is not here")
class Structures(unittest.TestCase):
    def test_the_structure_decides_whatever_the_name(self):
        self.assertEqual(pehchaan.cid("Chhota molecule", smiles="CC(=O)C(=O)O"), "anu.pyruvate")
        self.assertEqual(pehchaan.cid("Lambi zanjeer", smiles="CCCCCCCCCCCCCCCC(=O)O"), pehchaan.cid("Palmitic acid"))
        new = pehchaan.cid("Lauric acid", smiles="CCCCCCCCCCCC(=O)O")
        self.assertEqual(new, pehchaan.cid("Ek aur fatty acid", smiles="CCCCCCCCCCCC(=O)O"))       # one thing before the book knows it

    def test_a_kind_of_thing_is_not_its_example(self):
        self.assertEqual(pehchaan.cid("Fatty acid", smiles="CCCCCCCCCCCCCCCC(=O)O"), "anu.fatty-acid")
        self.assertEqual(pehchaan.cid("Organic acid", smiles="OC(=O)CC(O)C(=O)O"), "anu.organic-acid")
        self.assertFalse(pehchaan.clashes({"vastu_kosh": [{"naam": "Fatty acid", "smiles": "CCCCCCCCCCCCCCCC(=O)O"}]}))

    def test_a_sugars_ring_and_chain_are_one_but_its_twin_is_not(self):
        ring, chain = "OCC1OC(O)C(O)C(O)C1O", "O=CC(O)C(O)C(O)C(O)CO"
        self.assertEqual({pehchaan.cid("Glucose", smiles=s) for s in (ring, chain, "")}, {"anu.glucose"})
        self.assertNotEqual(pehchaan.cid("Galactose", smiles=ring), "anu.glucose")

    def test_a_chhaya_that_mixes_up_its_things_is_told(self):
        kosh = {"vastu_kosh": [{"naam": "Pyruvic acid", "smiles": "CC(=O)C(=O)O", "scale": "anu"}, {"naam": "Pyruvate", "scale": "anu"},
                               {"naam": "DHAP", "smiles": "O=CC(O)COP(=O)(O)O", "scale": "anu"}, {"naam": "Gaadi", "scale": "roz"}]}
        said = pehchaan.clashes(kosh)
        self.assertTrue(any("'Pyruvic acid' and 'Pyruvate' are one thing" in m for m in said), said)
        self.assertTrue(any("'DHAP' has another thing's structure" in m for m in said), said)
        self.assertEqual(len(said), 2)
        self.assertEqual(pehchaan.of_chhaya(kosh)["Gaadi"], "roz.gaadi")


if __name__ == "__main__":
    unittest.main()
