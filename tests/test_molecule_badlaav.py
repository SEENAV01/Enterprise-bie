"""One molecule becoming another, atom by atom (bie/brain/molecule_badlaav.py), its shared model of amino acids
entering respiration (bie/brain/saancha/amino.py), the film lines that show it (chhaya_film.atom_by_atom), the
learner's turn (socho_lagao) and a part of a film played alone (tools/film_hissa.py).

Navin, 24 December 2026, 08:05: "Usko apni aankhon se samajh aaye ki kya badla, kya bacha, kaise badla aur alag
molecules alag jagah kyun pahunchte hain" and "Agar tumhari film dekhne ke baad main concept samajh jaun, uska kaaran
bata sakun aur naye example par laga sakun, tab woh pass hai"."""
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")]

try:
    import rdkit  # noqa: F401
    RDKIT = True
except ImportError:
    RDKIT = False

ALANINE, PYRUVIC = "C[C@H](N)C(=O)O", "CC(=O)C(=O)O"
GLUTAMIC, AKG = "N[C@@H](CCC(=O)O)C(=O)O", "OC(=O)CCC(=O)C(=O)O"
ASPARTIC, OAA = "N[C@@H](CC(=O)O)C(=O)O", "OC(=O)CC(=O)C(=O)O"
KOSH = [{"naam": "Alanine", "smiles": ALANINE}, {"naam": "Pyruvic acid", "smiles": PYRUVIC},
        {"naam": "Glutamic acid", "smiles": GLUTAMIC}, {"naam": "α-ketoglutaric acid", "smiles": AKG},
        {"naam": "Aspartic acid", "smiles": ASPARTIC}, {"naam": "Oxaloacetic acid", "smiles": OAA},
        {"naam": "Amino group (NH₂)", "asli_shakal": "NH₂ ka chhota jhanda"},
        {"naam": "Glucose", "smiles": "OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O"},
        {"naam": "Glucose 6-phosphate", "smiles": "O=P(O)(O)OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O"}]


@unittest.skipUnless(RDKIT, "RDKit is not here")
class WhatChanges(unittest.TestCase):
    def test_alanine_keeps_its_three_carbons_and_swaps_nh2_for_o(self):
        from bie.brain import molecule_badlaav as mb
        m = mb.milan(ALANINE, PYRUVIC)
        self.assertTrue(m["saath"])
        self.assertEqual((m["gone_names"], m["came_names"], len(m["carbons"])), (["NH₂", "H"], ["O"], 3))

    def test_the_new_o_comes_to_the_carbon_the_nh2_left(self):
        """A symmetric skeleton fits either way round; the right way puts C=O on the alpha carbon (glutamic acid's
        first match put it at the chain's far end), and flat, the O stands where the N stood."""
        from bie.brain import molecule_badlaav as mb
        for a, b in ((GLUTAMIC, AKG), (ASPARTIC, OAA), (ALANINE, PYRUVIC)):
            m = mb.milan(a, b)
            self.assertEqual((m["gone_names"], m["came_names"]), (["NH₂", "H"], ["O"]), a)
            j = mb.jodi(a, b)
            atoms_a = {p[5]: p for p in j["a"]["parts"] if p[0] == "a"}
            atoms_b = {p[5]: p for p in j["b"]["parts"] if p[0] == "a"}
            n = next(atoms_a[i] for g in j["gone"] for i in g["ids"] if atoms_a[i][1] == "N")
            o = next(atoms_b[i] for g in j["came"] for i in g["ids"] if atoms_b[i][1] == "O")
            self.assertLess(math.hypot(n[2] - o[2], n[3] - o[3]), 0.05, a)
            held_n = {x for p in j["a"]["parts"] if p[0] == "b" and n[5] in p[5:7] for x in p[5:7]} - {n[5]}
            held_o = {x for p in j["b"]["parts"] if p[0] == "b" and o[5] in p[5:7] for x in p[5:7]} - {o[5]}
            self.assertEqual(held_n & {i for i in held_n if i.startswith("k")}, held_o, a)   # one and the same carbon
            moved = max(math.hypot(atoms_a[i][2] - atoms_b[i][2], atoms_a[i][3] - atoms_b[i][3])
                        for i in atoms_a if i in atoms_b)
            self.assertLess(moved, 1e-6, a)                                                 # nothing that stays moves

    def test_the_skeleton_left_is_the_pathways_own_molecule(self):
        from bie.brain import molecule_badlaav as mb
        for a, b in ((ALANINE, PYRUVIC), (GLUTAMIC, AKG), (ASPARTIC, OAA)):
            self.assertTrue(mb.pehchaan_ek(mb.bina_amino(a), b), a)
        self.assertEqual(mb.bina_amino("OCC(O)CO"), "")                                # glycerol is no amino acid

    def test_what_is_not_a_group_swapped(self):
        from bie.brain import molecule_badlaav as mb, molecule_real
        self.assertFalse(mb.saath(molecule_real.SMILES["NADP+"], molecule_real.SMILES["NADPH"]))   # a hydrogen comes
        self.assertFalse(mb.saath("O=C(CO)COP(=O)(O)O", "O=C[C@H](O)COP(=O)(O)O"))        # DHAP to PGAL: rearranged
        self.assertEqual(mb.label("POOOHH"), "phosphate")
        self.assertEqual(mb.label("NHH"), "NH₂")


@unittest.skipUnless(RDKIT, "RDKit is not here")
class TheModel(unittest.TestCase):
    def model(self):
        from bie.brain.saancha import amino
        return amino.bano({"Alanine": ALANINE, "Glutamic acid": GLUTAMIC, "Aspartic acid": ASPARTIC},
                          {"Pyruvic acid": PYRUVIC, "α-ketoglutaric acid": AKG, "Oxaloacetic acid": OAA})

    def test_every_atom_and_charge_is_kept(self):
        from bie.brain.saancha import jaanch
        self.assertEqual(jaanch(self.model()), [])

    def test_each_enters_where_its_skeleton_is_the_pathways(self):
        from bie.brain.saancha import amino
        self.assertEqual(amino.pravesh(self.model()), {"anu.alanine": "anu.pyruvate", "anu.glutamate": "anu.alpha-ketoglutarate",
                                                       "anu.aspartate": "anu.oxaloacetate"})

    def test_the_learners_questions_are_answered_by_the_model(self):
        from bie.brain.saancha import amino
        q = amino.socho(self.model(), pehle="anu.glutamate", ulta="anu.aspartate")
        self.assertEqual(q["pehle"]["options"][q["pehle"]["sahi"]], "α-ketoglutaric acid (5 carbon)")
        self.assertEqual(q["ulta"]["options"][q["ulta"]["sahi"]], "Aspartic acid")
        self.assertEqual(len(q["pehle"]["options"]), 3)


@unittest.skipUnless(RDKIT, "RDKit is not here")
class TheFilmLines(unittest.TestCase):
    WORLD = {"W": {"at": {"amino acid": [20, 50], "pyruvic acid": [60, 40]}}}

    def lines(self, rows, texts):
        from test_chhaya_film import written
        return written(rows, self.WORLD, vastu=KOSH, texts=texts)

    def test_a_change_one_into_one_is_drawn_atom_by_atom_and_goes_to_its_station(self):
        s, _ = self.lines([{"n": 1, "duniya": "W", "kriya": "roop badalna", "cheezein": ["Alanine", "Pyruvic acid"],
                            "raasta": "amino acid → pyruvic acid", "hisaab": {"pehle": {"Alanine": 1}, "baad": {"Pyruvic acid": 1}}}],
                          {1: "Alanine pyruvic acid bankar aata hai."})
        b = s[0]["badle"][0]
        self.assertEqual((b["a"]["tag"], b["b"]["tag"], [g["label"] for g in b["gone"]], [c["label"] for c in b["came"]]),
                         ("Alanine", "Pyruvic acid", ["NH₂", "H"], ["O"]))
        self.assertEqual(b["to"], [60.0, 40.0])
        self.assertFalse(s[0]["reacts"])                       # no flash of one into the other beside it
        self.assertFalse(s[0].get("manch"))                    # the station must be seen

    def test_two_amino_acids_on_one_line_are_two_changes_not_one_reaction(self):
        s, _ = self.lines([{"n": 1, "duniya": "W", "kriya": "roop badalna",
                            "cheezein": ["Glutamic acid", "α-ketoglutaric acid", "Aspartic acid", "Oxaloacetic acid"],
                            "hisaab": {"pehle": {"Glutamic acid": 1, "Aspartic acid": 1},
                                       "baad": {"α-ketoglutaric acid": 1, "Oxaloacetic acid": 1}}}],
                          {1: "Glutamic acid α-ketoglutaric acid banta hai, aur aspartic acid oxaloacetic acid."})
        self.assertEqual([(b["a"]["tag"], b["b"]["tag"]) for b in s[0]["badle"]],
                         [("Glutamic acid", "α-ketoglutaric acid"), ("Aspartic acid", "Oxaloacetic acid")])
        self.assertTrue(s[0]["manch"])

    def test_a_comparison_sets_both_side_by_side(self):
        s, _ = self.lines([{"n": 1, "duniya": "W", "kriya": "chamakna", "shape": "tulna",
                            "cheezein": ["Alanine", "Pyruvic acid", "Amino group (NH₂)"]}],
                          {1: "Alanine aur pyruvic acid ka dhaancha ek jaisa hai, par pyruvic acid par amino group nahi."})
        m = s[0]["milao"][0]
        self.assertEqual((m["a"]["tag"], m["b"]["tag"], len(m["carbons"])), ("Alanine", "Pyruvic acid", 3))

    def test_an_amino_group_taken_off_shows_what_comes_unnamed(self):
        s, _ = self.lines([{"n": 1, "duniya": "W", "kriya": "pakadna-chhodna", "cheezein": ["Alanine", "Amino group (NH₂)"],
                            "badlaav": "amino group utar gaya"}], {1: "Amino group hatane ko deamination kehte hain."})
        b = s[0]["badle"][0]
        self.assertEqual((b["a"]["tag"], b["b"]["tag"], b["zor"]), ("Alanine", "", "gaya"))

    def test_a_group_handed_from_one_to_another_keeps_its_meeting(self):
        kosh = KOSH + [{"naam": "ATP", "smiles": "Nc1ncnc2c1ncn2[C@@H]1O[C@H](COP(=O)(O)OP(=O)(O)OP(=O)(O)O)[C@@H](O)[C@H]1O"},
                       {"naam": "ADP", "smiles": "Nc1ncnc2c1ncn2[C@@H]1O[C@H](COP(=O)(O)OP(=O)(O)O)[C@@H](O)[C@H]1O"}]
        from test_chhaya_film import written
        s, _ = written([{"n": 1, "duniya": "W", "kriya": "roop badalna", "cheezein": ["Glucose", "ATP", "Glucose 6-phosphate", "ADP"],
                         "hisaab": {"pehle": {"Glucose": 1, "ATP": 1}, "baad": {"Glucose 6-phosphate": 1, "ADP": 1}}}],
                       self.WORLD, vastu=kosh, texts={1: "Glucose par ATP ka phosphate laga, glucose 6-phosphate aur ADP bane."})
        self.assertFalse(s[0].get("badle"))

    def test_the_learner_is_asked_before_the_next_amino_acid_and_at_the_end(self):
        rows = [{"n": 1, "duniya": "W", "kriya": "roop badalna", "cheezein": ["Alanine", "Pyruvic acid"],
                 "hisaab": {"pehle": {"Alanine": 1}, "baad": {"Pyruvic acid": 1}}},
                {"n": 2, "duniya": "W", "kriya": "roop badalna",
                 "cheezein": ["Glutamic acid", "α-ketoglutaric acid", "Aspartic acid", "Oxaloacetic acid"],
                 "hisaab": {"pehle": {"Glutamic acid": 1, "Aspartic acid": 1},
                            "baad": {"α-ketoglutaric acid": 1, "Oxaloacetic acid": 1}}},
                {"n": 3, "duniya": "W", "kriya": "dikhna", "cheezein": []}]
        s, report = self.lines(rows, {1: "Alanine pyruvic acid ban jaata hai.",
                                      2: "Glutamic acid α-ketoglutaric acid banta hai, aur aspartic acid oxaloacetic acid.",
                                      3: "Har amino acid apne station par jaata hai."})
        self.assertIn("Glutamic acid", s[0]["socho"]["sawaal"])          # before line 2 shows it
        self.assertEqual(s[2]["socho"]["kism"], "ulta-socho")
        self.assertEqual(len(report["socho"]), 2)


class APartOfAFilm(unittest.TestCase):
    def test_the_lines_are_set_and_the_page_kept(self):
        import film_hissa
        page = 'x<script>const F={"shots":[{"sentences":[{},{},{}]},{"sentences":[{},{}]}]};const NS=1;</script>'
        out = film_hissa.hissa(page, film_hissa.numbers("2,4-9"))
        self.assertIn('"hissa":[2,4,5]', out)
        self.assertTrue(out.startswith("x<script>const F=") and out.endswith(";const NS=1;</script>"))
        with self.assertRaises(ValueError):
            film_hissa.hissa(page, [9])


if __name__ == "__main__":
    unittest.main()
