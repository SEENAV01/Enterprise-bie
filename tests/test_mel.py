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



def book(*chapters):
    """A tiny book's contents: (number, title, words) per chapter."""
    out = {}
    for n, title, words in chapters:
        out[str(n)] = {"code": f"x{n:02d}", "title": title, "head": sorted(set(mel._topic(title))),
                       "vocab": sorted({mel._norm(w) for w in (title + " " + words).split()})}
    return {"chapters": out}


GEO = book((4, "DISTRIBUTION OF OCEANS AND CONTINENTS", "plates drift volcanoes ridges"),
           (5, "GEOMORPHIC PROCESSES", "weathering volcanism igneous"),
           (7, "COMPOSITION AND STRUCTURE OF ATMOSPHERE", "gases layers"),
           (8, "SOLAR RADIATION HEAT BALANCE AND TEMPERATURE", "insolation atmosphere heating"),
           (9, "ATMOSPHERIC CIRCULATION AND WEATHER SYSTEMS", "winds pressure"))


class Reaches(unittest.TestCase):
    """What a sentence says is elsewhere, checked where it points (14 December 2026: the khakas' faults the code had
    missed, each case the book's own words)."""

    def test_a_unit_the_book_does_not_have(self):
        # kech203: "You have read during nomenclature of different homologous series in Unit 12" (Chemistry 11 has 9)
        chem = book(*((n, f"UNIT TITLE {n}", "") for n in range(1, 10)))
        rows = [(1, "heading", "9.1 CLASSIFICATION"), (1, "text", "You have read during nomenclature of different "
                "homologous series in Unit 12 that alcohols are the hydroxy derivatives of alkanes.")]
        found = mel.reaches(rows, 9, chem)
        self.assertEqual([(f["kind"], f["says"]) for f in found], [("book_ref", "Unit 12")])
        self.assertIn("units 1 to 9", found[0]["why"])

    def test_a_chapter_about_something_else(self):
        # kegy202: "the composition and structure of the earth's atmosphere in Chapter 8" (it is chapter 7)
        rows = [(1, "text", "You will be dealing with the composition and structure of the earth's atmosphere in "
                            "Chapter 8. There are three stages.")]
        found = mel.reaches(rows, 2, GEO)
        self.assertEqual([f["kind"] for f in found], ["book_ref"])
        self.assertIn("chapter 7", found[0]["why"])
        ok = [(1, "text", "The heating of the atmosphere is taken up in Chapter 8.")]
        self.assertEqual(mel.reaches(ok, 2, GEO), [])
        self.assertEqual(mel.reaches(rows, 2, None), [])       # a book BIE has not read: nothing to check against

    def test_the_preceding_chapter(self):
        # kegy205: "under igneous rocks in the preceding chapter in this unit" (the rocks chapter was cut)
        rows = [(1, "text", "Many aspects of volcanism have already been dealt in detail under volcanoes in the Unit II "
                            "and under igneous rocks in the preceding chapter in this unit.")]
        found = mel.reaches(rows, 5, GEO)
        self.assertEqual([f["kind"] for f in found], ["book_ref"])
        self.assertIn("igneous", found[0]["why"])

    def test_a_promise_and_a_recall(self):
        rows = [(1, "heading", "13.1 INTRODUCTION"),
                (1, "text", "However, they can be forced to remain oscillating by means of some external periodic "
                            "agency. We discuss the phenomena of damped and forced oscillations later in the chapter."),
                (2, "heading", "13.2 PERIODIC MOTION"), (2, "text", "Oscillations repeat. Oscillations repeat again.")]
        self.assertEqual([f["kind"] for f in mel.reaches(rows, 13)], ["promise"])
        rows = [(1, "heading", "13.1.1 Plant Growth Generally is Indeterminate"),
                (1, "text", "Plant growth is unique because plants retain the capacity for unlimited growth."),
                (2, "heading", "13.2 DIFFERENTIATION"),
                (2, "text", "Recall, in Section 13.1.1, we have mentioned that the growth in plants is open, i.e., it "
                            "can be indeterminate or determinate.")]
        found = mel.reaches(rows, 13)
        self.assertEqual([f["kind"] for f in found], ["recall"])
        self.assertIn("'determinate'", found[0]["why"])

    def test_counts_marks_repeats_and_stale_equations(self):
        rows = [(1, "text", "The world ocean is divided into five oceans, namely the Pacific, the Atlantic, the Indian, "
                            "Southern ocean and the Arctic. The seas are parts of these four large oceans."),
                (1, "text", "In 0.002308 the underlined zeroes are not significant."),
                (1, "text", "The blood filters through 3 layers and a basement membrane between these two layers.")]
        self.assertEqual(sorted(f["kind"] for f in mel.reaches(rows, 12)), ["count", "format_lost"])
        names = [(1, "text", "Biological names are generally in Latin and written in italics.")]
        self.assertEqual(mel.reaches(names, 1), [])                 # a convention, not a mark on this page
        rows = [(1, "text", "During haemodialysis, the blood drained from a convenient artery is pumped into a "
                            "dialysing unit called artificial kidney. Blood drained from a convenient artery is pumped "
                            "into a dialysing unit after adding an anticoagulant like heparin.")]
        self.assertEqual([f["kind"] for f in mel.reaches(rows, 16)], ["repeated"])
        rows = [(1, "heading", "10.9 RADIATION"), (1, "text", "λ T = constant (10.15)"), (1, "text", "x (10.16)"),
                (2, "heading", "10.10 NEWTON'S LAW OF COOLING"), (2, "text", "dQ = ms dT (10.19)"),
                (2, "text", "dQ/dt = ms dT/dt (10.20)"), (2, "text", "From Eqs. (10.15) and (10.16) we have"),
                (2, "text", "Using Eqs. (10.19) and (10.20) we get the rate.")]
        found = mel.reaches(rows, 10)
        self.assertEqual([(f["kind"], f["says"]) for f in found], [("eq_stale", "From Eqs. (10.15) and (10.16)")])

    def test_the_books_bie_has_read(self):
        b = mel.book_of("kegy205")
        self.assertEqual(b["this"], 5)
        self.assertEqual(b["chapters"]["7"]["title"], "COMPOSITION AND STRUCTURE OF ATMOSPHERE")
        self.assertEqual(sorted(int(n) for n in mel.book_of("kech203")["chapters"]), list(range(1, 10)))
        self.assertEqual(len(mel.book_of("keph203")["chapters"]), 14)        # Parts I and II numbered on
        self.assertIsNone(mel.book_of("zz999"))

    def test_a_title_in_small_capitals(self):
        self.assertEqual(mel._small_caps("S R , H | B", "OLAR ADIATION EAT | ALANCE"), "SOLAR RADIATION HEAT BALANCE")
        self.assertEqual(mel._small_caps("W (O )", "ATER CEANS"), "WATER OCEANS")
        self.assertEqual(mel._small_caps("INTERIOR OF THE EARTH", "What do you imagine"), "")
        rows = [(1, "running", "18 FUNDAMENTALS"), (1, "label", "CHAPTER"), (1, "table", "This unit deals with"),
                (2, "text", "CHAPTER"), (2, "heading", "COMPOSITION AND STRUCTURE"), (2, "heading", "OF ATMOSPHERE"),
                (2, "text", "Can a person live without air? We eat food two or three times a day.")]
        self.assertEqual(mel._title(rows), "COMPOSITION AND STRUCTURE OF ATMOSPHERE")


if __name__ == "__main__":
    unittest.main()
