"""A chapter against itself (bie/brain/mel.py): its references, its Summary and its exercises (registers R5, R8 and R9 of
SAB.md 2d ii; part 4, 11 December 2026). The rows are shaped like the reader's blocks."""
from __future__ import annotations

import unittest

from bie.brain import mel


def chapter_eight(*extra):
    """A small Physics chapter 8 in the reader's rows."""
    rows = [
        (1, "heading", "CHAPTER EIGHT"),
        (1, "heading", "8.1 INTRODUCTION"),
        (1, "text", "A solid deforms under stress; Fig. 8.1 shows a body under tensile stress."),
        (1, "caption", "Fig. 8.1 A cylindrical body under tensile stress"),
        (2, "heading", "8.2 STRESS AND STRAIN"),
        (2, "caption", "Table 8.1 Young's moduli of some materials"),
        (2, "text", "From Table 9.1 Y = 1.1 × 10¹¹ N m⁻², and using Eq. (9.8) the compression is found."),
        (2, "equation", "Y = σ/ε (8.3)"),
        (2, "text", "Using Eq. (8.3) and Table 8.1, steel is stiffer. See section 8.7 for the beam."),
        (3, "running", "PHYSICS"),
        (3, "text", "Recall the energy of a spring from Chapter 5 (section 5.4)."),
        *extra,
    ]
    return rows


class References(unittest.TestCase):
    def test_the_chapter_knows_its_number(self):
        self.assertEqual(mel.own_number(chapter_eight()), 8)

    def test_another_chapters_numbers_and_a_missing_section(self):
        found = mel.references(chapter_eight())
        self.assertEqual([(f["kind"], f["says"]) for f in found],
                         [("reference", "Table 9.1"), ("reference", "Eq. (9.8)"), ("reference_missing", "section 8.7")])
        self.assertTrue(all(f["page"] == 2 for f in found))
        self.assertIn("this is chapter 8", found[0]["why"])

    def test_start_is_in_the_joined_text(self):
        rows = chapter_eight()
        text = "\n".join(t for _, k, t in rows if k != "running")
        for f in mel.references(rows):
            self.assertEqual(text[f["start"]:f["start"] + len(f["says"])], f["says"])

    def test_a_sentence_naming_the_chapter_and_a_caption_run_into_text(self):
        rows = chapter_eight((3, "text", "saprophytic, decomposers, Figure 8.5 Fungi: (a) Mucor"),
                             (3, "text", "as in Figure 8.5b and Figure 8.6."))
        found = [(f["kind"], f["says"]) for f in mel.references(rows)]
        self.assertNotIn(("reference_missing", "Figure 8.5"), found)          # its caption ran into the text
        self.assertIn(("reference_missing", "Figure 8.6"), found)
        self.assertNotIn(("reference", "section 5.4"), found)                  # the sentence names Chapter 5

    def test_a_caption_with_a_space_and_a_scan(self):
        rows = chapter_eight((3, "text", "is shown in Figure 8.9."), (3, "caption", "Figure 8. 9 : Extra tropical cyclones"))
        self.assertNotIn("Figure 8.9", [f["says"] for f in mel.references(rows)])
        scan = chapter_eight(*[(4, "text", f"as in Figure 8.{k}.") for k in range(4, 9)])
        self.assertEqual([f for f in mel.references(scan) if "Figure" in f["says"]], [])   # captions unreadable: silent

    def test_exercises_are_numbered_in_their_zone(self):
        rows = chapter_eight((4, "heading", "EXERCISES"), (4, "text", "8.1 A steel wire of length 4.7 m"),
                             (4, "text", "8.2 Using the wire of Exercise 8.1, and the data of Exercise 8.4, find"))
        found = [(f["kind"], f["says"]) for f in mel.references(rows)]
        self.assertIn(("reference_missing", "Exercise 8.4"), found)
        self.assertNotIn(("reference_missing", "Exercise 8.1"), found)

    def test_front_pages_are_not_a_chapter(self):
        rows = [(1, "text", "M.H. Qureshi for Figure 5.4 and 5.5; B.S. Butola for Figure 6.1, 6.5 and 6.9;"),
                (1, "text", "for Figure 2.1, 2.3, 3.1 and 4.4.")]
        self.assertIsNone(mel.own_number(rows))
        self.assertEqual(mel.check_rows(rows), [])


class Orphans(unittest.TestCase):
    def rows(self):
        return [
            (1, "heading", "6.1 THE TISSUE SYSTEM"),
            (1, "text", "The epidermal tissue system has stomata. The vascular tissue system has xylem and phloem."),
            (2, "heading", "SUMMARY"),
            (2, "text", "Tissues are meristematic (apical, lateral and intercalary) and permanent. The epidermal "
                        "tissue system is made of stomata. Xylem and phloem are vascular."),
            (3, "heading", "EXERCISES"),
            (3, "text", "1. Draw the stomata of a plant from your school garden, observed under a microscope."),
            (3, "text", "2. Describe the diplontic life cycle of a gymnosperm."),
        ]

    def test_summary_terms_the_body_never_teaches(self):
        found = mel.orphans(self.rows(), common={"permanent", "microscope", "lateral"})
        self.assertEqual([(f["kind"], f["says"]) for f in found],
                         [("summary_orphan", "meristematic"), ("summary_orphan", "intercalary"),
                          ("exercise_gap", "diplontic"), ("exercise_gap", "gymnosperm")])
        self.assertIn("never uses", found[0]["why"])

    def test_a_chapter_without_a_summary_or_a_scan_says_nothing(self):
        self.assertEqual(mel.orphans(self.rows()[:2], common=set()), [])
        noisy = self.rows()[:3] + [(2, "text", " ".join(f"xqzwvk{chr(97 + i)}{chr(97 + j)}ase" for i in range(6)
                                                           for j in range(5)))]
        self.assertEqual(mel.orphans(noisy, common=set()), [])

    def test_the_everyday_words_file(self):
        common = mel.common_words()
        self.assertGreater(len(common), 3000)
        self.assertIn("between", common)
        self.assertNotIn("meristematic", common)


class Chapters(unittest.TestCase):
    def test_rows_of_a_chapter_map(self):
        chapter = {"items": {
            "p001-i1": {"kind": "section_heading", "content": "8.1 INTRODUCTION", "zone": "body"},
            "p001-i2": {"kind": "paragraph", "content": "From Table 9.1 the modulus is read.", "zone": "body"},
            "p001-i3": {"kind": "caption", "content": "Table 8.1 Moduli", "zone": "body"},
            "p002-i1": {"kind": "paragraph", "content": "Solids deform.", "zone": "summary"},
            "p002-i2": {"kind": "paragraph", "content": "8.1 A wire.", "zone": "exercise"}}}
        rows = mel.rows_of_chapter(chapter)
        self.assertEqual([r[1] for r in rows], ["heading", "text", "caption", "heading", "text", "heading", "text"])
        self.assertEqual(rows[3][2], "Summary")
        self.assertEqual([f["says"] for f in mel.references(rows, number=8)], ["Table 9.1"])


if __name__ == "__main__":
    unittest.main()
