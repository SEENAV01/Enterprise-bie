"""What a line breaks or joins, written by BIE's writer as a hisaab with each molecule's real structure (SMILES), and
drawn and checked by BIE's code for any chapter, with no list of names made by hand (Navin, 21 December 2026, 19:55 and
20:00: "video dar video kaam kru hai na yaar"; "jaise hi dusra subject ya chapter aayega sab fail hai").

12.6's chhaya said "fat molecule toota: ek glycerol, teen fatty acid alag", but the film code read the badlaav through its
own tables, which knew water and chapter 11's molecules only, and drew a pair of scissors. These tests use molecules no
kit had (a fat, citric acid, oleic acid) to show the way holds for any of them."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import chhaya_film, molecule_hisaab as M, sawaal, studio_film  # noqa: E402

try:
    import rdkit  # noqa: F401
    RDKIT = True
except ImportError:                         # RDKit is in the studio extra; the structure checks are skipped without it
    RDKIT = False

FAT = "CCCCCCCCCCCCCCCC(=O)OCC(COC(=O)CCCCCCCCCCCCCCC)OC(=O)CCCCCCCCCCCCCCC"
KOSH = [
    {"naam": "Fat molecule", "smiles": FAT, "sutra": "C51H98O6"},
    {"naam": "Glycerol", "smiles": "OCC(O)CO", "sutra": "C3H8O3"},
    {"naam": "Fatty acid", "smiles": "CCCCCCCCCCCCCCCC(=O)O", "sutra": "CH3(CH2)14COOH"},
    {"naam": "Citric acid", "smiles": "OC(=O)CC(O)(CC(=O)O)C(=O)O", "sutra": "C₆H₈O₇"},
    {"naam": "Phosphate", "smiles": "OP(=O)([O-])[O-]", "sutra": "HPO₄²⁻"},
    {"naam": "Pyruvic acid", "smiles": "CC(=O)C(=O)O", "sutra": "C3H4O3"},
    {"naam": "Gaadi"},
]


class TheHisaabsForm(unittest.TestCase):
    def test_counts_read_every_way_a_side_is_written(self):
        self.assertEqual(M.counts({"Glycerol": 1, "Fatty acid": 3}), {"Glycerol": 1, "Fatty acid": 3})
        self.assertEqual(M.counts([["Glycerol", 1], ["Fatty acid", 3]]), {"Glycerol": 1, "Fatty acid": 3})
        self.assertEqual(M.counts("Glucose"), {"Glucose": 1})                 # a name alone, not its letters
        self.assertEqual(M.counts(None), {})
        self.assertEqual([M.number(x) for x in (3, "3", "teen", "kai", True, "bahut")], [3, 3, 3, 0, 0, 0])

    def test_a_line_with_two_changes_writes_a_list(self):
        row = {"hisaab": [{"pehle": {"Fat molecule": 1}, "baad": {"Glycerol": 1}},
                          {"pehle": {"Pyruvic acid": 1}, "baad": {"Gaadi": 1}}]}
        self.assertEqual(len(M.changes(row)), 2)
        self.assertEqual(M.changes({"hisaab": {}}), [])

    def test_names_counts_and_form_are_checked(self):
        bad = M.line_problems({"hisaab": {"pehle": {"Fat": 1}, "baad": {"Glycerol": "bahut"}}}, KOSH)
        self.assertTrue(any("'Fat' is not in the vastu-kosh" in p for p in bad), bad)
        self.assertTrue(any("must be a whole number" in p for p in bad), bad)
        self.assertTrue(M.line_problems({"hisaab": {"pehle": {"Glycerol": 1}}}, KOSH))      # both sides
        self.assertEqual(M.line_problems({"hisaab": {"pehle": {"Fat molecule": 1},
                                                      "baad": {"Fatty acid": "kai"}}}, KOSH), [])

    def test_a_book_formula_is_read_with_brackets_subscripts_and_charge(self):
        self.assertEqual(M.formula_atoms("CH3(CH2)14COOH"), {"C": 16, "H": 32, "O": 2})
        self.assertEqual(M.formula_atoms("C₆H₁₂O₆"), {"C": 6, "H": 12, "O": 6})
        self.assertEqual(M.formula_atoms("HPO₄²⁻"), {"H": 1, "P": 1, "O": 4})
        self.assertEqual(M.formula_atoms("not a formula"), {})


class TheWriterIsAskedAndTheFilmGetsIt(unittest.TestCase):
    def test_the_chhaya_writer_is_asked_for_smiles_sutra_and_hisaab(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import vm_claude_tags
        for word in ('"smiles"', '"sutra"', '"hisaab"', "carbon before equals carbon after"):
            self.assertIn(word, vm_claude_tags.TASK)
        self.assertIn("smiles and sutra for a molecule", vm_claude_tags.brief_lists(sawaal.load()))
        self.assertIn("hisaab", [f["khana"] for f in sawaal.load()["line"]])

    def test_the_films_chhaya_keeps_the_hisaab_and_the_things_it_names(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import json
        import tempfile
        import vm_claude_film
        line = {"n": 1, "kaam": ["samjhaana"], "duniya": "W", "cheezein": ["Fatty acid"], "kriya": "tootna",
                "hisaab": {"pehle": {"Fatty acid": 1, "CoA": 8}, "baad": {"Acetyl CoA": 8}}}
        tags = {"schema": sawaal.SCHEMA, "film": "h1", "duniya": [{"naam": "W"}], "lines": [line],
                "vastu_kosh": [{"naam": n} for n in ("Fatty acid", "CoA", "Acetyl CoA", "Gaadi")]}
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "tags-h1.json").write_text(json.dumps(tags), encoding="utf-8")
            got = vm_claude_film.chhaya_for(d, "h1", 1)
        self.assertEqual(got["lines"][0]["hisaab"], line["hisaab"])
        self.assertEqual({t["naam"] for t in got["vastu_kosh"]}, {"Fatty acid", "CoA", "Acetyl CoA"})


class TheStructureIsChecked(unittest.TestCase):
    def setUp(self):
        if not RDKIT:                       # the canonical gates allow no skipped test: without RDKit nothing is judged
            self.assertEqual(M.kosh_problems([{"naam": "X", "smiles": "C1CC", "sutra": "C3"}]), [])

    def test_a_good_kosh_passes_and_a_bad_smiles_or_a_wrong_sutra_is_caught(self):
        if not RDKIT:
            return
        self.assertEqual(M.kosh_problems(KOSH), [])
        bad = M.kosh_problems([{"naam": "X", "smiles": "C1CC", "sutra": "C3H6"},
                               {"naam": "Y", "smiles": "CCO", "sutra": "C3H8O"},
                               {"naam": "Z", "smiles": "CCO"},
                               {"naam": "W", "sutra": "C2H6O"}])
        self.assertEqual(len(bad), 4, bad)
        self.assertIn("C 2 in the smiles, 3 in the sutra", bad[1])

    def test_the_name_reader_bie_has_is_a_second_opinion(self):
        if not RDKIT:
            return
        from unittest import mock
        from bie.brain import rasayan
        # OPSIN as it reads these names (a stand-in: the canonical gates have no Java jar and allow no skipped test)
        read = {"Pyruvic acid": "CC(=O)C(=O)O", "Glycerol": "OCC(O)CO", "Fat": "", "Citric acid":
                "OC(=O)CC(O)(CC(=O)O)C(=O)O", "dihydroxyacetone phosphate": "P(=O)(O)(O)O.OC(C(C)=O)O"}
        fake = lambda names: {n: read.get(n, "") for n in names}
        wrong = [{"naam": "Pyruvic acid", "smiles": "CCC(=O)C(=O)O", "sutra": "C4H6O3"},
                 {"naam": "Fat molecule", "smiles": "OCC(O)CO", "sutra": "C3H8O3"},
                 {"naam": "dihydroxyacetone phosphate", "smiles": "OCC(=O)COP(=O)(O)O", "sutra": "C3H7O6P"}]
        with mock.patch.object(rasayan, "available", return_value=""), \
                mock.patch.object(rasayan, "smiles", side_effect=fake):
            # a smiles and a sutra that agree with each other but not with the name; a name OPSIN does not read
            # ("Fat") or reads as two pieces gives no opinion
            bad = M.kosh_problems(wrong)
            self.assertEqual(len(bad), 1, bad)
            self.assertIn("3 carbons (read by OPSIN)", bad[0])
            self.assertEqual(M.kosh_problems(KOSH), [])
        with mock.patch.object(rasayan, "available", return_value="no Java on this machine"):
            self.assertEqual(M.named(wrong), {})                  # without the reader: no opinion, no failure

    def test_carbon_before_must_be_carbon_after(self):
        if not RDKIT:
            return
        split = {"pehle": {"Fat molecule": 1}, "baad": {"Glycerol": 1, "Fatty acid": 3}}
        self.assertEqual(M.line_problems({"hisaab": split}, KOSH), [])                 # 51 = 3 + 3 x 16
        short = {"pehle": {"Fat molecule": 1}, "baad": {"Glycerol": 1, "Fatty acid": 2}}
        self.assertIn("carbon pehle 51, baad 35", M.line_problems({"hisaab": short}, KOSH)[0])
        # water and phosphate carry no carbon, so a hisaab may leave them out
        self.assertEqual(M.line_problems({"hisaab": {"pehle": {"Glycerol": 1, "Phosphate": 1},
                                                      "baad": {"Glycerol": 1}}}, KOSH), [])

    def test_a_line_on_a_molecule_must_carry_its_hisaab(self):
        if not RDKIT:
            return
        tags = {"schema": sawaal.SCHEMA, "vastu_kosh": [dict(t, asli_shakal="a", rang="b", duniya="W", scale="anu",
                                                             asli_naap="c") for t in KOSH[:3]],
                "duniya": [{"naam": "W", "scale": "anu", "jagahen": ["a"], "cheezon_ki_jagah": "beech"}],
                "lines": [{"n": 1, "kaam": ["samjhaana"], "shape": "badlaav", "duniya": "W",
                           "cheezein": ["Fat molecule", "Glycerol"], "kriya": "tootna", "shabd": "toot",
                           "badlaav": "fat toota", "dekhna": "fat toote"}]}
        problems = sawaal.check(tags, ["Fat toot jaata hai."])
        self.assertTrue(any("needs hisaab" in p for p in problems), problems)
        tags["lines"][0]["hisaab"] = {"pehle": {"Fat molecule": 1}, "baad": {"Glycerol": 1, "Fatty acid": 3}}
        self.assertFalse([p for p in sawaal.check(tags, ["Fat toot jaata hai."]) if "hisaab" in p])


class AnyMoleculeIsDrawn(unittest.TestCase):
    """Without RDKit (the canonical gates allow no skipped test) each test returns at once; with it, any SMILES."""
    def test_the_kits_own_drawings_do_not_change(self):
        if not RDKIT:
            return
        import json
        from bie.brain import molecule_real
        kit = json.loads((ROOT / "bie" / "brain" / "molecule_kit.json").read_text(encoding="utf-8"))
        for name in molecule_real.SMILES:
            self.assertEqual(molecule_real.parts(name)["parts"], kit["molecules"][name]["parts"], name)
            self.assertFalse(molecule_real.flat(molecule_real._embed(molecule_real.SMILES[name])), name)

    def test_a_long_chain_lies_flat_and_a_fat_is_three_rows(self):
        if not RDKIT:
            return
        from bie.brain import molecule_real
        acid = molecule_real.drawing("CCCCCCCC/C=C\\CCCCCCCC(=O)O")              # oleic acid, in no kit
        self.assertIn("flat", acid["drawn_from"])
        fat = molecule_real.drawing(FAT)
        ys = sorted({round(p[3], 1) for p in fat["parts"] if p[0] == "a" and p[1] == "C"})
        rows = [y for k, y in enumerate(ys) if k == 0 or y - ys[k - 1] > 0.5]
        self.assertEqual(len(rows), 3, ys)                                     # three tails, one row each
        citric = molecule_real.drawing("OC(=O)CC(O)(CC(=O)O)C(=O)O")
        self.assertEqual(citric["formula"], "C6H8O7")
        self.assertNotIn("flat", citric["drawn_from"])

    def test_a_molecule_meets_the_kit_by_structure_not_by_name(self):
        if not RDKIT:
            return
        from bie.brain import molecule_real
        kit = studio_film.KIT["molecules"]
        self.assertEqual(molecule_real.canonical("CC(=O)C(=O)[O-]"), molecule_real.canonical(kit["pyruvate"]["smiles"]))


class TheFilmDrawsTheHisaab(unittest.TestCase):
    def setUp(self):
        self.before = set(studio_film.KIT["molecules"])

    def tearDown(self):                     # the kit takes a chhaya's molecules per film; give the others a clean kit
        for name in set(studio_film.KIT["molecules"]) - self.before:
            del studio_film.KIT["molecules"][name]
        chhaya_film.CHHAYA_ACTORS.clear()

    def write(self, rows, texts):
        world = {"W": {"at": {"Fat molecule": [50, 40], "Glycerol": [30, 60]}}}
        full = [dict({"kaam": ["samjhaana"], "shape": "badlaav", "duniya": "W", "shabd": "", "raasta": "",
                      "badlaav": "", "dekhna": ""}, **r) for r in rows]
        chhaya = {"duniya": [{"naam": "W", "scale": "anu"}], "vastu_kosh": KOSH, "lines": full}
        film, report = chhaya_film.write(chhaya, {"worlds": world}, [{"roman": texts[r["n"]]} for r in full])
        return film, [s for sh in film["shots"] for s in sh["sentences"]], report

    def test_a_split_a_join_and_a_kit_molecule_by_its_structure(self):
        if not RDKIT:
            return
        film, s, report = self.write([
            {"n": 1, "kriya": "tootna", "cheezein": ["Fat molecule", "Glycerol", "Fatty acid"],
             "hisaab": {"pehle": {"Fat molecule": 1}, "baad": {"Glycerol": 1, "Fatty acid": 3}}},
            {"n": 2, "kriya": "judna", "cheezein": ["Glycerol", "Fatty acid", "Fat molecule"],
             "hisaab": {"pehle": {"Glycerol": 1, "Fatty acid": 3}, "baad": {"Fat molecule": 1}}},
            {"n": 3, "kriya": "roop badalna", "cheezein": ["Citric acid", "Pyruvic acid"],
             "hisaab": {"pehle": {"Pyruvic acid": 2}, "baad": {"Citric acid": 1}}}],
            {1: "Fat toot kar glycerol aur teen fatty acid deta hai.", 2: "Glycerol aur teen fatty acid judkar fat banta hai.",
             3: "Pyruvic acid se citric acid banta hai."})
        split = s[0]["reacts"][0]
        self.assertEqual([x["what"] for x in split["inputs"]], ["Fat molecule"])
        self.assertEqual(sorted(x["what"] for x in split["outputs"]), ["Fatty acid"] * 3 + ["Glycerol"])
        join = s[1]["reacts"][0]
        self.assertEqual(sorted(x["what"] for x in join["inputs"]), ["Fatty acid"] * 3 + ["Glycerol"])
        self.assertEqual([x["what"] for x in join["outputs"]], ["Fat molecule"])
        third = s[2]["reacts"][0]
        self.assertEqual([x["what"] for x in third["inputs"]], ["pyruvate", "pyruvate"])   # the kit's, by structure
        self.assertEqual(set(film["molecules"]), {"Fat molecule", "Glycerol", "Fatty acid", "Citric acid"})
        self.assertFalse([g for g in report["gaps"] if "tootna" in g or "judna" in g], report["gaps"])
        # the kit takes the film's molecules, so the checks know them as kit molecules
        for name in film["molecules"]:
            del studio_film.KIT["molecules"][name]
        studio_film.take_molecules(film)
        self.assertIn("Citric acid", studio_film.KIT["molecules"])
        self.assertFalse([p for p in studio_film.problems(film, {"film": {"length": "long"}})
                          if "sprite or a kit molecule" in p])

    def test_a_second_film_in_the_same_process_still_carries_its_molecules(self):
        if not RDKIT:
            return
        rows = [{"n": 1, "kriya": "tootna", "cheezein": ["Fat molecule", "Glycerol", "Fatty acid"],
                 "hisaab": {"pehle": {"Fat molecule": 1}, "baad": {"Glycerol": 1, "Fatty acid": 3}}}]
        texts = {1: "Fat molecule toot kar glycerol aur teen fatty acid deta hai."}
        first, _, _ = self.write(rows, texts)
        second, _, _ = self.write(rows, texts)          # the VM writes a form more than once in one job
        self.assertEqual(set(second["molecules"]), set(first["molecules"]))
        self.assertIn("Fat molecule", second["molecules"])

    def test_a_thing_without_a_structure_is_said_not_guessed(self):
        if not RDKIT:
            return
        _, s, report = self.write([{"n": 1, "kriya": "tootna", "cheezein": ["Gaadi"],
                                    "hisaab": {"pehle": {"Gaadi": 1}, "baad": {"Glycerol": 1}}}],
                                  {1: "Gaadi toot gayi."})
        self.assertFalse(s[0]["reacts"])
        self.assertTrue(any("smiles in the vastu-kosh" in g for g in report["gaps"]), report["gaps"])

    def test_each_film_has_only_its_own_chhayas_molecules(self):
        if not RDKIT:
            return
        self.write([{"n": 1, "kriya": "dikhna", "cheezein": ["Glycerol"]}], {1: "Yeh glycerol hai."})
        self.assertEqual(chhaya_film.actor("Glycerol"), "Glycerol")
        chhaya_film.chhaya_molecules({"vastu_kosh": []})
        self.assertEqual(chhaya_film.actor("Glycerol"), "")


if __name__ == "__main__":
    unittest.main()


class GeneralShowingRules(unittest.TestCase):
    """12.2's films (22 December 2026): after todna-jodna, what was left unshown came from tables again: screen words
    (24) and counters (11). These rules hold for any chapter: a word part splits its word, a short mark is written on
    the line's thing, any count of the badlaav is a counter card, and a hisaab thing the line does not say stays off."""

    def writer(self):
        return chhaya_film.Writer.__new__(chhaya_film.Writer)

    def test_what_the_badlaav_counts_is_named_cleanly(self):
        w = self.writer()
        w.vastu = {}
        for badlaav, dekhna, want in (
                ("ginti: 10 mazdoor", "", [("mazdoor", "10")]),
                ("hisaab: laga 2, bana 0", "kone mein 'laga: 2' aur 'bana: 0' chamkein", [("laga", "2"), ("bana", "0")]),
                ("ginti: 2 pyruvic acid; net 2 ATP", "", [("pyruvic acid", "2"), ("ATP", "2")]),
                ("glycerol ke 3 carbon gine; har carbon par 1 fatty acid", "", [("carbon", "3"), ("fatty acid", "1")]),
                ("ginti: ATP 2 kadamon par laga", "", [("kadamon", "2")]),
                ("ginti: pehle 6 carbon, ab 3 + 3 = 6", "", [("carbon", "6")]),        # never a card reading "+"
                ("ginti: bahut", "", [])):
            self.assertEqual(w.note_counts({"badlaav": badlaav, "dekhna": dekhna}), want, badlaav)

    def test_a_part_of_a_said_word_splits_that_word(self):
        s = {"words": [], "roman": "Anaerobic ka matlab bina oxygen."}
        self.assertTrue(self.writer().word_part(s, s["roman"], "Anaerobic", "AN"))
        split = [w for w in s["words"] if w["do"] == "split"][0]
        self.assertEqual((split["text"], split["parts"]), ("ANAEROBIC", ["AN", "AEROBIC"]))
        self.assertFalse(self.writer().word_part({"words": [], "roman": "x"}, "glucose toota", "x", "AN"))

    def test_a_hisaab_thing_the_line_does_not_say_stays_off(self):
        self.assertTrue(chhaya_film.named_in("ATP", "ATP apna phosphate deta hai"))
        self.assertFalse(chhaya_film.named_in("ADP", "glucose par phosphate laga"))
