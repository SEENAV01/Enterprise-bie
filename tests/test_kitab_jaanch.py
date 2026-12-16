"""The books' text half of Raasta 2d, part 1: what Claude's reading of the whole book found in each chapter (errors checked
on the page image, traps, qualifiers, sensitive content), read from the khakas and JAANCH into one register per chapter,
and handed to the script writer (Navin, 10 December 2026, 11:28)."""
from __future__ import annotations

import collections
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import kitab_jaanch as kj  # noqa: E402


class TheRegister(unittest.TestCase):
    def test_every_khaka_is_a_chapter_with_its_whole_name(self):
        ch = kj.chapters()
        self.assertEqual(len(ch), 62)
        self.assertEqual(ch["keph105"]["name"], "Work, Energy and Power")     # commas inside a name stay
        self.assertEqual(ch["kebo111"]["number"], 11)

    def test_every_checked_claim_reaches_its_chapter(self):
        rows = [r for v in kj.checked().values() for r in v]
        self.assertEqual(len(rows), 307)
        self.assertEqual(collections.Counter(r["class"] for r in rows),
                         {"Small slip": 118, "Real error": 84, "Simplification, not an error": 50, "Dated": 30,
                          "Too small to call an error": 14, "Sources differ": 7, "Our mistake": 4})

    def test_a_claim_that_was_ours_never_reaches_the_writer(self):
        ours = [code for code, v in kj.checked().items() if any(r["class"] == "Our mistake" for r in v)]
        self.assertTrue(ours)
        for code in ours:
            self.assertNotIn("Our mistake", [r["class"] for r in kj.register(code)["checked"]])

    def test_every_predicted_fault_is_read(self):
        self.assertEqual(sum(len(kj.faults(code)) for code in kj.chapters()), 600)

    def test_the_sections_items_have_a_kind_each(self):
        kinds = collections.Counter(it["kind"] for code in kj.chapters() for s in kj.sections(code) for it in s["items"])
        self.assertEqual(set(kinds), {"galti", "jaal", "shart", "sanvedan", "hisaab"})
        self.assertGreater(kinds["galti"], 100)
        self.assertGreater(kinds["jaal"], 100)


class TheWritersHeading(unittest.TestCase):
    def test_11_6_3_gets_the_redox_and_nadp_items_of_its_section(self):
        items = kj.for_heading(kj.register("kebo111"), "11.6.3")
        text = " ".join(it["text"] for it in items)
        self.assertIn("greater redox potential", text)
        self.assertIn("energy-rich NADP", text)
        self.assertTrue(all(it["section"].startswith("11.5–11.6") for it in items))

    def test_a_section_with_no_number_is_found_by_the_headings_name(self):
        self.assertEqual([it["section"] for it in kj.for_heading(kj.register("kegy102"), "2.3", "The Peninsular Block")][:1],
                         ["The Peninsular Block"])
        self.assertEqual({it["section"] for it in kj.for_heading(kj.register("kebo111"), "11.11", "Summary")}, {"Summary"})
        self.assertEqual(kj.for_heading(kj.register("kegy102"), "2.9", "Something else entirely"), [])

    def test_a_chapter_map_finds_its_khaka(self):
        self.assertEqual(kj.code_of({"course": {"title": "11. Photosynthesis in Higher Plants",
                                                "subject": "Biology (NCERT Class 11)"}}), "kebo111")
        self.assertEqual(kj.code_of({"map": {"chapter_title": "11. Photosynthesis in Higher Plants"}}), "kebo111")
        # two chapters named Thermodynamics: the course's subject decides
        self.assertEqual(kj.code_of({"course": {"title": "Thermodynamics", "subject": "Physics (NCERT Class 11)"}}), "keph204")
        self.assertEqual(kj.code_of({"course": {"title": "Thermodynamics", "subject": "Chemistry"}}), "kech105")
        self.assertEqual(kj.code_of({"course": {"title": "Money and Banking"}}), "")

    def test_the_vm_writer_gets_the_register_in_its_work_folder(self):
        import vm_claude
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(vm_claude.write_jaanch(Path(d), {"course": {"title": "11. Photosynthesis in Higher Plants"}}))
            reg = json.loads((Path(d) / "jaanch.json").read_text(encoding="utf-8"))
            self.assertEqual(reg["schema"], kj.SCHEMA)
            self.assertEqual(reg["code"], "kebo111")
            self.assertFalse(vm_claude.write_jaanch(Path(d) / "x", {"course": {"title": "Money and Banking"}}))
        self.assertIn("jaanch.json", vm_claude.TASK)
        self.assertIn("by_code", vm_claude.TASK)

    def test_code_findings_for_any_chapter_with_items(self):
        # part 4: what BIE's code finds in the chapter map's own text reaches the writer, khaka or not
        import vm_claude
        chapter = {"course": {"title": "Money and Banking"}, "items": {
            "p001-i1": {"kind": "paragraph", "content": "Photosyntesis in Orissa; Lemurs occur in India, Madagascar and "
                                                       "Africa. See Table 9.1.", "zone": "body"}}}
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(vm_claude.write_jaanch(Path(d), chapter))
            reg = json.loads((Path(d) / "jaanch.json").read_text(encoding="utf-8"))
        self.assertEqual(reg["code"], "")
        self.assertEqual(reg["sections"], [])
        self.assertIn("by_code", reg)

    def test_by_code_on_chapter_11s_map(self):
        # the khaka's items and the code's own, for one heading, on a chapter map shaped like the real one
        from bie.brain import studio_script
        chapter = {"course": {"title": "11. Photosynthesis in Higher Plants"}, "items": {
            "p001-i1": {"kind": "heading", "content": "11.6 ELECTRON TRANSPORT", "zone": "body",
                        "ncert_section": "11.6", "role": "heading"},
            "p001-i2": {"kind": "paragraph", "content": "These electrons then move to a molecule of energy-rich NADP⁺. "
                                                       "The photosyntesis rate (Table 12.1) rises.",
                        "zone": "body", "ncert_section": "11.6", "teachable": True, "role": "teach"}}}
        self.assertIn("11.6", [h["number"] for h in studio_script.headings(chapter)])
        items = kj.for_heading(kj.register(kj.code_of(chapter), chapter), "11.6")
        code = [it for it in items if it["kind"] == "code"]
        self.assertEqual([it["label"] for it in code], ["tathya", "misprint", "reference"])
        self.assertTrue(any(it["kind"] != "code" for it in items))      # the khaka's items are still there



class BoldWords(unittest.TestCase):
    """The words the book prints in bold inside its text: the heading's key terms the script must say (16 December
    2026)."""

    def test_a_term_is_taught_when_its_words_are_said(self):
        self.assertTrue(kj.taught("tap root system", "Isse tap root systems bante hain."))
        self.assertTrue(kj.taught("C₄ pathway", "C4 pathway wale paudhe garmi mein rehte hain."))
        self.assertTrue(kj.taught("Photosystem II (PS II)", "PS II yaani photosystem II pehle aata hai."))
        self.assertTrue(kj.taught("light harvesting complexes (LHC)", "LHC, yaani light harvesting complex, roshni pakadte hain."))
        self.assertFalse(kj.taught("fibrous root", "Monocot mein jaden patli hoti hain."))
        self.assertFalse(kj.taught("region of maturation", "Region of elongation mein cell lambe hote hain."))

    def test_a_heading_gets_the_bold_words_of_its_own_items(self):
        from tests.test_studio_naksha import chapter
        ch = chapter()
        ch["book_bold"] = {"p0001-b0003": ["PS II", "electron transport chain"], "p0002-b0001.2": ["lumen"],
                           "p0002-b0001": ["splitting of water", "lumen"]}
        self.assertEqual(kj.bold_for_heading(ch, "11.6"), ["PS II", "electron transport chain"])
        self.assertEqual(kj.bold_for_heading(ch, "11.6.1"), ["splitting of water", "lumen"])   # a line's two parts, once
        self.assertEqual(kj.bold_for_heading(ch, "9.9"), [])
        del ch["book_bold"]                 # a map made before the reader kept them: the book's file, by the chapter's code
        self.assertEqual(kj.code_of(ch), "kebo111")
        self.assertEqual(kj.bold_of(ch), kj.bold_file()["kebo111"])
        self.assertIn("C₄ pathway", [t for terms in kj.bold_of(ch).values() for t in terms])

    def test_the_books_file_holds_the_class_11_chapters(self):
        bold = kj.bold_file()
        self.assertGreaterEqual(len(bold), 60)
        terms = [t for blocks in bold.get("kebo105", {}).values() for t in blocks]
        self.assertIn("tap root system", terms)
        self.assertIn("region of meristematic activity", terms)


if __name__ == "__main__":
    unittest.main()
