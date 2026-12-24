"""BIE's code reader (bie/brain/reading.py; Navin, 21 November 2026: "book ko dekh bhi sake book understanding ke liye").

The Chapter 11 audit (NCERT Class 11 Biology, Photosynthesis) found what the text layer loses: the 2 of CO2 and the 3 and
4 of C3 and C4 came out as lines of their own, two columns on one printed line were read as one sentence, and a figure's
words (Z scheme: "Photosystem II") sat inside the running text. These tests build small PDFs by hand (Helvetica, no
library) with the same layouts and check the reader puts each right, and that the studio's book lines follow it.
"""
from __future__ import annotations

import unittest

from bie.brain import reading, studio
from bie.brain.pages import Block, Page, load_pages


from pdfminer.fontmetrics import FONT_METRICS

HELVETICA = FONT_METRICS["Helvetica"][1]


def make_pdf(pages, width=612, height=792):
    """A PDF with one Helvetica text object per (x, baseline y, size, text[, width]) (with a width, the line is justified
    to it, as a book's column is), one turned a quarter anticlockwise per "turned" (x, y, size, text), a curve per
    (x0, y0, x1, y1) box and a straight rule per (x0, y0, x1, y1); y counts from the bottom of the page, as in PDF."""
    objects = []

    def add(body):
        objects.append(body)
        return len(objects)

    font = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    bold = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")      # a line's **words** set in bold
    page_ids, content_ids = [], []
    for page in pages:
        ops = []
        for x, y, size, text, *justify in page.get("text", []):
            safe = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
            spacing = "0 Tw "                     # word spacing stays set from one text object to the next
            if justify and text.count(" "):      # a justified line: its word spaces stretched to end at x + width
                natural = sum(HELVETICA.get(c, 556) for c in text) * size / 1000
                spacing = f"{(justify[0] - natural) / text.count(' '):.3f} Tw "
            if "**" in safe:                     # "The **tap root system** is": the starred words in Helvetica-Bold
                runs = " ".join(f"/F{2 if k % 2 else 1} {size} Tf ({run}) Tj" for k, run in enumerate(safe.split("**")) if run)
                ops.append(f"BT {spacing}{x} {y} Td {runs} ET")
                continue
            ops.append(f"BT /F1 {size} Tf {spacing}{x} {y} Td ({safe}) Tj ET")
        for x, y, size, text in page.get("turned", []):      # text printed sideways, read from the bottom up
            ops.append(f"BT /F1 {size} Tf 0 Tw 0 1 -1 0 {x} {y} Tm ({text}) Tj ET")
        for x0, y0, x1, y1 in page.get("curves", []):
            ops.append(f"{x0} {y0} m {x0} {y1} {x1} {y0} {x1} {y1} c S")
        for x0, y0, x1, y1 in page.get("rules", []):
            ops.append(f"{x0} {y0} m {x1} {y1} l S")
        for points in page.get("paths", []):              # a stroke through several points (a drawn root sign)
            ops.append(f"{points[0][0]} {points[0][1]} m " + " ".join(f"{x} {y} l" for x, y in points[1:]) + " S")
        stream = "\n".join(ops).encode("latin-1")
        content_ids.append(add(b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream"))
        page_ids.append(add(None))
    pages_id = add(None)
    for pid, cid in zip(page_ids, content_ids):
        objects[pid - 1] = (b"<< /Type /Page /Parent %d 0 R /MediaBox [0 0 %d %d] /Contents %d 0 R "
                            b"/Resources << /Font << /F1 %d 0 R /F2 %d 0 R >> >> >>" % (pages_id, width, height, cid, font,
                                                                                     bold))
    objects[pages_id - 1] = b"<< /Type /Pages /Kids [%s] /Count %d >>" % (
        b" ".join(b"%d 0 R" % p for p in page_ids), len(page_ids))
    catalog = add(b"<< /Type /Catalog /Pages %d 0 R >>" % pages_id)
    out, offsets = bytearray(b"%PDF-1.4\n"), []
    for number, body in enumerate(objects, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n" % number + body + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
    out += b"".join(b"%010d 00000 n \n" % o for o in offsets)
    out += b"trailer\n<< /Size %d /Root %d 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objects) + 1, catalog, xref)
    return bytes(out)


def blocks_of(pdf, **kwargs):
    return load_pages(pdf, with_images=False, **kwargs)[2]


PARAGRAPH = ["The description of structure and variation of living",
             "organisms over a period of time ended up as two",
             "apparently irreconcilable perspectives on biology. The",
             "two perspectives rested on two levels of organisation.",
             "One described the organism and the other its cells."]


class Subscripts(unittest.TestCase):
    def test_the_2_of_co2_goes_back_after_its_o(self):
        pdf = make_pdf([{"text": [(60, 700, 10.5, "absorbs CO"), (121.6, 697.5, 6.1, "2"),
                                  (125.2, 700, 10.5, ") while the other half is out."),
                                  (60, 686, 10.5, "This showed that CO"), (165.0, 683.5, 6.1, "2"),
                                  (170.0, 686, 10.5, "was required for it.")]}])
        page = blocks_of(pdf)[0]
        texts = [b.text for b in page.blocks]
        self.assertEqual(texts, ["absorbs CO₂) while the other half is out.", "This showed that CO₂ was required for it."])
        self.assertEqual(len(page.absorbed), 2)              # both marks-only lines went back into their lines
        self.assertTrue(any("subscripts" in note for note in page.reading))

    def test_bohrs_small_i_goes_back_under_its_n_from_the_other_column(self):
        # Chemistry 2, page 20: the small i and f of nᵢ and n_f came in the line beside them ("magnitude of velocity of
        # electron i f"), and the sum read 1/n² − 1/n²
        for low in (601.5, 599.5):
            pdf = make_pdf([{"text": [(60, 600, 10.5, "magnitude of velocity of electron"), (330, 604, 10.5, "E = 1/n"),
                                      (364, low, 6.1, "i"), (400, 604, 10.5, "- 1/n"), (421.5, low, 6.1, "f"),
                                      (60, 586, 10.5, "with increase of the number n.")]}])
            texts = [b.text for b in blocks_of(pdf)[0].blocks]
            self.assertEqual(texts, ["E = 1/nᵢ - 1/n_f", "magnitude of velocity of electron",
                                     "with increase of the number n."], low)

    def test_a_small_letter_of_its_own_word_stays(self):
        # a small "if" in a note set in small type beside an equation's n: a word of its own line, not a subscript
        pdf = make_pdf([{"text": [(60, 600, 6.1, "see note if needed"), (330, 604, 10.5, "E = 1/n"),
                                  (60, 586, 10.5, "with increase of the number n.")]}])
        self.assertIn("see note if needed", [b.text for b in blocks_of(pdf)[0].blocks])

    @staticmethod
    def _run(pieces, y=700, size=10.5, small=6.1, drop=3.0, gap=0.3):
        """One printed line: full-size text and small letters set lower, each following the last at ``gap`` points
        (a small piece is a tuple)."""
        text, x = [], 60.0
        for piece in pieces:
            lower = isinstance(piece, tuple)
            words, s = (piece[0], small) if lower else (piece, size)
            text.append((round(x, 2), y - drop if lower else y, s, words))
            x += sum(HELVETICA.get(c, 556) for c in words) * s / 1000 + gap
        return text

    def test_a_components_small_letter_hangs_from_its_symbol(self):
        # Physics 3, page 17: "A x = A cos θ, A y =A sin θ" was Aₓ and A_y with their letters left as words
        line = ["then A", ("x",), " = A cos t, A", ("y",), " = A sin t and F", ("z",), "."]
        pdf = make_pdf([{"text": self._run(line)}])
        self.assertEqual([b.text for b in blocks_of(pdf)[0].blocks], ["then Aₓ = A cos t, A_y = A sin t and F_z."])

    def test_a_subscript_the_text_layer_kept_in_its_line(self):
        # Physics 3, page 17, as its text layer gives it: the small x of Aₓ in A's own line, 0.1 points into the A and
        # 2.1 points below it; and a run of two small letters (v_av) is one subscript
        G = reading.Glyph

        def line(*glyphs):
            return reading.Line("p0017-b0045", "", list(glyphs), 229.7, 540.5, 300.0, 551.6)

        a = line(G("A", 229.7, 236.0, 540.5, 549.5, 9.0), G("x", 235.9, 238.7, 546.4, 551.6, 5.2),
                 G("=", 241.4, 246.8, 540.8, 549.8, 9.0, space_after=True), G("A", 249.6, 255.9, 540.5, 549.5, 9.0))
        v = line(G("v", 229.7, 234.9, 540.5, 549.5, 9.0), G("a", 235.5, 238.4, 546.4, 551.6, 5.2),
                 G("v", 238.6, 241.3, 546.4, 551.6, 5.2), G("=", 244.0, 249.4, 540.8, 549.8, 9.0))
        small_capital = line(G("A", 229.7, 236.0, 540.5, 549.5, 9.0), G("x", 236.1, 239.6, 543.6, 549.3, 6.4))
        self.assertEqual(reading.letter_subscripts([a, v, small_capital]), 2)
        self.assertEqual((a.text, v.text, small_capital.changed), ("Aₓ = A", "v_av =", False))

    def test_a_small_letter_on_the_line_or_after_a_space_stays(self):
        # small capitals stand on the line, not under it; a lowered letter after a word space hangs from nothing
        for pieces, gap, drop in ((["THE A", ("y",), "IS"], 0.3, 0.0), (["of A", ("y",), " axis"], 3.5, 3.0)):
            texts = [b.text for b in blocks_of(make_pdf([{"text": self._run(pieces, drop=drop, gap=gap)}]))[0].blocks]
            self.assertFalse(any("_" in t or "ₓ" in t for t in texts), texts)

    def test_without_the_reader_the_text_layer_is_unchanged(self):
        pdf = make_pdf([{"text": [(60, 700, 10.5, "absorbs CO"), (121.6, 697.5, 6.1, "2"),
                                  (125.2, 700, 10.5, ") while the other half is out.")]}])
        texts = [b.text for b in blocks_of(pdf, read=False)[0].blocks]
        self.assertEqual(texts, ["absorbs CO ) while the other half is out.", "2"])

    def test_a_page_that_does_not_match_the_text_layer_is_kept_as_it_was(self):
        import io
        import pdfplumber
        pdf = make_pdf([{"text": [(60, 700, 10.5, "A line of the page.")]}])
        with pdfplumber.open(io.BytesIO(pdf)) as opened:
            read = reading.read_page(opened.pages[0], 1, [("p0001-b0001", "Some other text", (0, 0, 1, 1))])
        self.assertFalse(read.repaired)
        self.assertEqual([(p.id, p.text) for p in read.pieces], [("p0001-b0001", "Some other text")])


class DrawnArrows(unittest.TestCase):
    """Raasta 2d (i): Chemistry 6 draws its equilibrium arrows as two filled half-arrows; the text layer had none, so
    "N₂ (g) + 3H₂ (g) ⇌ 2NH₃ (g)" read without its arrow and no equation of the chapter could be checked."""

    class Page:
        def __init__(self, curves):
            self.curves, self.lines = curves, []

    @staticmethod
    def half(top, x0=190.0, colour=(0.0, 0.0, 0.0, 1.0), points=11, fill=True):
        return {"x0": x0, "x1": x0 + 20, "top": top, "bottom": top + 3.5, "fill": fill, "non_stroking_color": colour,
                "pts": [(0, 0)] * points}

    @staticmethod
    def equation():
        words = [("N₂", 100), ("(g)", 115), ("+", 132), ("3H₂", 140), ("(g)", 165), ("2NH₃", 220), ("(g)", 250)]
        gs = [reading.Glyph(t, x, x + 10, 332, 346, 11, space_after=True) for t, x in words]
        return reading.Line("p0007-b0010", " ".join(t for t, _ in words), gs, 100, 332, 260, 346)

    def test_two_stacked_half_arrows_in_a_gap_are_read_as_equilibrium(self):
        line = self.equation()
        page = self.Page([self.half(334.0), self.half(339.0)])
        self.assertEqual(reading.drawn_arrows(page, [line]), 1)
        self.assertEqual(line.text, "N₂ (g) + 3H₂ (g) ⇌ 2NH₃ (g)")

    def test_one_shape_or_shapes_over_words_are_left_alone(self):
        line = self.equation()
        self.assertEqual(reading.drawn_arrows(self.Page([self.half(334.0)]), [line]), 0)
        over = self.Page([self.half(334.0, x0=138.0), self.half(339.0, x0=138.0)])           # on "3H₂": an underline
        self.assertEqual(reading.drawn_arrows(over, [line]), 0)
        shading = self.Page([self.half(334.0, colour=(0.2, 0.0, 0.59, 0.0), points=4),
                             self.half(339.0, colour=(0.2, 0.0, 0.59, 0.0), points=4)])     # Biology 5's green boxes
        self.assertEqual(reading.drawn_arrows(shading, [line]), 0)
        self.assertNotIn("⇌", line.text)

    def test_a_figures_label_line_is_not_an_equation(self):
        words = [("Seed", 100), ("coat", 125), ("&", 150), ("fruit-wall", 160), ("Endosperm", 220)]
        gs = [reading.Glyph(t, x, x + 10, 332, 346, 11, space_after=True) for t, x in words]
        line = reading.Line("p0005-b0003", " ".join(t for t, _ in words), gs, 100, 332, 260, 346)
        self.assertEqual(reading.drawn_arrows(self.Page([self.half(334.0), self.half(339.0)]), [line]), 0)


class HiddenSigns(unittest.TestCase):
    """Raasta 2d (i), the reading guards (10 December 2026): a font that hides its glyphs. A Symbol font with no map gives
    "m" for µ (the Cell chapter's "0.3 µm" read as "0.3 mm"); Physics 7's Bookman puts every letter at U+F000 + its code,
    and the reader dropped them all as private glyphs (its pages read empty)."""

    @staticmethod
    def line(*glyphs):
        gs = [reading.Glyph(t, 10.0 * k, 10.0 * k + 6, 100, 110, 10, space_after=sp, font=f)
              for k, (t, f, sp) in enumerate(glyphs)]
        return reading.Line("p0001-b0001", "".join(g.text + (" " if g.space_after else "") for g in gs).strip(), gs,
                            0, 100, 100, 110)

    def test_a_symbol_fonts_letters_are_its_signs(self):
        self.assertEqual(reading.own_sign("m", "AHURYK+Symbol"), "µ")
        self.assertEqual(reading.own_sign("q", "Symbol"), "θ")
        self.assertEqual(reading.own_sign("D", "SymbolMT"), "Δ")
        self.assertIsNone(reading.own_sign("m", "Bookman-Light"))           # a text font's m is an m
        self.assertIsNone(reading.own_sign("µ", "YUUYDE+Symbol"))          # a Symbol font that maps its glyphs
        self.assertEqual(reading.own_sign("\uf0b4", "Symbol"), "×")
        self.assertEqual(reading.own_sign("\uf03d", "Symbol"), "=")

    def test_a_text_fonts_private_letters_are_its_letters_and_a_maths_fonts_stay_unread(self):
        self.assertEqual(reading.own_sign("\uf065", "Bookman"), "e")
        self.assertEqual(reading.own_sign("\uf020", "Bookman"), " ")
        self.assertIsNone(reading.own_sign("\uf030", "MathB"))
        self.assertIsNone(reading.own_sign("\uf8e7", "SymbolMT"))          # an arrow's extender: no text

    def test_a_glyph_printed_twice_on_itself_is_read_once(self):
        # Chemistry's appendix: the "fi" of "defined" printed twice in one place read "defifinedintermsof"
        x, chars = 0.0, []
        for text in ["d", "e", "fi", "fi", "n", "e", "d", "i", "n", "t", "e", "r", "m", "s"]:
            if chars and text == "fi" and chars[-1]["text"] == "fi":
                chars.append(dict(chars[-1]))
                continue
            x += 8 if text in "it" and chars and chars[-1]["text"] in "dn" else 0
            chars.append({"text": text, "x0": x, "x1": x + 5, "top": 0, "bottom": 10, "size": 10})
            x += 5
        glyphs = reading._glyphs(chars, "defined in terms")
        self.assertEqual(reading.text_of(glyphs), "defined in terms")
        # Physics 6: "both ωω and r": the ω kept takes its twin's space
        omega = {"text": "ω", "x0": 0, "x1": 6, "top": 0, "bottom": 10, "size": 10}
        chars = [omega, dict(omega)] + [{"text": c, "x0": 9 + 5 * k, "x1": 14 + 5 * k, "top": 0, "bottom": 10, "size": 10}
                                        for k, c in enumerate("and")]
        self.assertEqual(reading.text_of(reading._glyphs(chars, "ωω and")), "ω and")

    def test_a_bullet_fonts_letter_is_its_sign(self):
        # Biology 10's "l Chromosomal material condenses": Wingdings' ● read aloud as "l"; Physics' ▶ before an
        # Example; Physics 2's ∆t→0 as "∆tg0"; Chemistry 5's ∆H⦵ as "∆Hy"; a shape the table lacks stays
        self.assertEqual(reading.own_sign("l", "ASZDFN+Wingdings"), "●")
        self.assertEqual(reading.own_sign("\uf06c", "Wingdings-Regular"), "●")
        self.assertEqual(reading.own_sign("u", "BMXOKL+Wingdings3"), "▶")
        self.assertEqual(reading.own_sign("g", "Wingdings3"), "→")
        self.assertEqual(reading.own_sign("\uf079", "Webdings"), "⦵")
        self.assertIsNone(reading.own_sign("z", "Wingdings"))
        self.assertIsNone(reading.own_sign("⊳", "Wingdings3"))

    def test_a_line_gets_its_signs_and_words_back(self):
        line = self.line(("0", "Bookman", False), (".", "Bookman", False), ("3", "Bookman", True), ("m", "X+Symbol", False),
                         ("m", "Bookman", False))
        self.assertEqual(reading.symbol_signs([line]), 1)
        self.assertEqual(line.text, "0.3 µm")
        hidden = self.line(*[(chr(0xF000 + ord(c)), "Bookman", False) for c in "Law of"])
        self.assertEqual(reading.symbol_signs([hidden]), 6)
        self.assertEqual(hidden.text, "Law of")
        self.assertTrue(hidden.changed)


class Columns(unittest.TestCase):
    def test_a_side_list_beside_a_paragraph_is_read_after_it(self):
        side = ["Chapter 11", "Photosynthesis", "Chapter 12", "Respiration", "Chapter 13"]
        text = []
        for n, (left, right) in enumerate(zip(side, PARAGRAPH)):
            y = 600 - 13 * n
            text += [(60, y, 10, left), (200, y, 10, right)]
        blocks = blocks_of(make_pdf([{"text": text}]))[0].blocks
        kinds = [(b.kind, b.text) for b in blocks]
        self.assertEqual([t for k, t in kinds if k == "aside"], side)
        self.assertEqual([t for k, t in kinds if k == "text"], PARAGRAPH)
        self.assertLess(max(i for i, (k, _) in enumerate(kinds) if k == "text"),
                        min(i for i, (k, _) in enumerate(kinds) if k == "aside"))
        lines = studio.book_lines([blocks_of(make_pdf([{"text": text}]))[0]], [b.id for b in blocks])
        self.assertFalse(any("Chapter" in l["text"] and "organisms" in l["text"] for l in lines))
        self.assertIn("Chapter 11 Photosynthesis", [l["text"] for l in lines])   # a side entry is one book line

    def test_a_numbered_list_item_is_not_two_columns(self):
        rows = ["Parenchyma tissue is found in stems and roots.", "Collenchyma gives the plant mechanical strength.",
                "Sclerenchyma has thick dead cells with lignin."]
        text = []
        for n, row in enumerate(rows):
            text += [(77, 600 - 14 * n, 10, f"{n + 1}."), (100, 600 - 14 * n, 10, row)]
        blocks = blocks_of(make_pdf([{"text": text}]))[0].blocks
        self.assertEqual([b.text for b in blocks], [f"{n + 1}. {row}" for n, row in enumerate(rows)])
        self.assertEqual({b.kind for b in blocks}, {"text"})


class Figures(unittest.TestCase):
    def test_a_figures_words_on_a_text_line_are_kept_out_of_the_sentence(self):
        body = ["This movement of electrons is downhill, in", "terms of an oxidation-reduction or redox", "potential scale.",
                "The electrons are passed on to the pigments", "of photosystem PS I."]
        words = ["Photosystem II", "acceptor", "NADPH", "Electron", "LHC"]
        text = []
        for n, (line, word) in enumerate(zip(body, words)):
            y = 640 - 14 * n
            text += [(60, y, 10.5, line), (340, y, 10.5, word)]
        curves = [(330 + 30 * i, 560, 350 + 30 * i, 660) for i in range(6)]
        page = blocks_of(make_pdf([{"text": text, "curves": curves}]))[0]
        self.assertEqual([b.text for b in page.blocks if b.kind == "label"], words)
        lines = studio.book_lines([page], [b.id for b in page.blocks])
        self.assertFalse(any(word in l["text"] for l in lines for word in ("Photosystem", "NADPH", "LHC")))
        self.assertIn("This movement of electrons is downhill, in terms of an oxidation-reduction or redox potential scale.",
                      [l["text"] for l in lines])


class Kinds(unittest.TestCase):
    def test_a_running_head_repeats_and_a_high_body_line_does_not(self):
        pages = []
        for n in range(3):
            lines = [(84, 770, 7.7, f"PHOTOSYNTHESIS IN HIGHER PLANTS {135 + n}")]
            if n == 0:
                lines.append((60, 745, 10.5, "A body line that starts high on the page and is no head."))
            lines += [(60, 600 - 14 * i, 10.5, "Text of the page that goes on for a while here.") for i in range(3)]
            pages.append({"text": lines})
        read = blocks_of(make_pdf(pages))
        self.assertEqual([b.kind for b in read[0].blocks[:2]], ["running", "text"])
        self.assertEqual([b.kind for p in read for b in p.blocks if "PHOTOSYNTHESIS" in b.text], ["running"] * 3)

    def test_a_section_heading_is_a_book_line_of_its_own(self):
        page = blocks_of(make_pdf([{"text": [(60, 650, 12, "11.6.1 Splitting of Water"),
                                             (60, 630, 10.5, "You would then ask, how does PS II supply electrons"),
                                             (60, 616, 10.5, "continuously? The electrons must be replaced.")]}]))[0]
        self.assertEqual(page.blocks[0].kind, "heading")
        lines = [l["text"] for l in studio.book_lines([page], [b.id for b in page.blocks])]
        self.assertEqual(lines[0], "11.6.1 Splitting of Water")
        self.assertTrue(lines[1].startswith("You would then ask"))

    def test_headings_and_figure_words_need_no_question(self):
        page = Page(1, (Block("p0001-b0001", "11.6 THE ELECTRON TRANSPORT AND THE WAY IT RUNS DOWN THE THYLAKOID", (0, 0, 1, 1),
                              "heading"),
                        Block("p0001-b0002", "Photosystem II and photosystem I with their acceptors, a long label", (0, 0, 1, 1),
                              "label"),
                        Block("p0001-b0003", "In photosystem II the reaction centre chlorophyll a absorbs 680 nm light.",
                              (0, 0, 1, 1))))
        self.assertEqual(list(studio.teachable([page])), ["p0001-b0003"])


class PlansMadeBefore(unittest.TestCase):
    def test_an_old_plans_ids_keep_their_lines(self):
        page = Page(1, (Block("p0001-b0001", "Chapter 11", (0, 0.1, 0.2, 0.12), "aside"),
                        Block("p0001-b0001.2", "Plants make their food from carbon dioxide and water in light.",
                              (0.3, 0.1, 0.9, 0.12)),
                        Block("p0001-b0003", "Figure 11.1 A leaf in light", (0, 0.5, 0.5, 0.52), "caption"),
                        Block("p0001-b0005", "CO₂ + H₂O —Light→ [CH₂O] + O₂", (0, 0.6, 0.5, 0.62), "equation")),
                    absorbed=(("p0001-b0002", "p0001-b0001.2"), ("p0001-b0004", "p0001-b0003")))
        lines = [l["text"] for l in studio.book_lines([page], ["p0001-b0001", "p0001-b0004", "p0001-b0005"])]
        self.assertEqual(lines, ["Chapter 11", "Plants make their food from carbon dioxide and water in light.",
                                 "Figure 11.1 A leaf in light", "CO₂ + H₂O —Light→ [CH₂O] + O₂"])

    def test_the_chapter_text_names_each_kind_for_the_maker(self):
        page = Page(1, (Block("p0001-b0001", "11.2 EARLY EXPERIMENTS", (0, 0, 1, 1), "heading"),
                        Block("p0001-b0002", "Photosystem II", (0, 0, 1, 1), "label"),
                        Block("p0001-b0003", "Priestley showed that plants restore the air.", (0, 0, 1, 1))))
        text = studio.chapter_text([page])
        self.assertIn("[p0001-b0001] (heading) 11.2 EARLY EXPERIMENTS", text)
        self.assertIn("[p0001-b0002] (a figure's words, not running text) Photosystem II", text)
        self.assertIn("[p0001-b0003] Priestley showed", text)


class Structure(unittest.TestCase):
    def test_the_chapters_sections_and_zones_come_from_its_headings(self):
        def b(i, text, kind="text"):
            return Block(f"p0001-b{i:04d}", text, (0, 0, 1, 1), kind)
        page = Page(1, (b(1, "PHOTOSYNTHESIS IN HIGHER PLANTS 139", "running"), b(2, "Plants make food."),
                        b(3, "11.6 THE ELECTRON TRANSPORT", "heading"), b(4, "Electrons move downhill."),
                        b(5, "11.6.1 Splitting of Water", "heading"), b(6, "Water is split."),
                        b(7, "11.1 What do we Know?", "aside"), b(8, "SUMMARY", "heading"), b(9, "Plants make food in light."),
                        b(10, "EXERCISES", "heading"), b(11, "1. By looking at a plant can you tell C3 or C4?")))
        found = reading.chapter_structure([page])
        self.assertEqual([(h["number"], h["zone"]) for h in found["headings"]],
                         [("11.6", "body"), ("11.6.1", "body"), ("", "summary"), ("", "exercise")])
        where = found["of_block"]
        self.assertEqual(where["p0001-b0002"]["section"], "")
        self.assertEqual(where["p0001-b0004"]["section"], "11.6")
        self.assertEqual((where["p0001-b0006"]["section"], where["p0001-b0006"]["title"]), ("11.6.1", "Splitting of Water"))
        self.assertEqual(where["p0001-b0007"]["section"], "11.6.1")      # a contents entry in a side column is no heading
        self.assertEqual(where["p0001-b0009"]["zone"], "summary")
        self.assertEqual(where["p0001-b0011"]["zone"], "exercise")
        self.assertNotIn("p0001-b0001", where)

    def test_a_heading_read_as_a_table_or_underlined_is_still_a_heading(self):
        """Physics keph102 (24 December 2026): "2.4 KINEMATIC EQUATIONS FOR" in spaced capitals read as table cells, its
        title going on in the next block, and SUMMARY underlined letter by letter; a contents list and mixed-case text
        are not headings, nor a number that does not come after the section before it."""
        def b(i, text, kind="text"):
            return Block(f"p0001-b{i:04d}", text, (0, 0, 1, 1), kind)
        page = Page(1, (b(1, "2.1 Introduction 2.2 Instantaneous velocity 2.3 Acceleration"), b(2, "2.3 ACCELERATION", "heading"),
                        b(3, "Velocity changes."), b(4, "2.4 KINEMATIC | EQUATIONS | FOR", "table"),
                        b(5, "UNIFORMLY ACCELERATED MOTION"), b(6, "v = v0 + at"), b(7, "2.2 OLD NUMBER", "table"),
                        b(8, "2.10 A man walks on a straight road"), b(9, "S\u0332U\u0332M\u0332M\u0332A\u0332R\u0332Y\u0332", "table"),
                        b(10, "1. An object is in motion.")))
        found = reading.chapter_structure([page])
        self.assertEqual([(h["number"], h["zone"], h["title"]) for h in found["headings"]],
                         [("2.3", "body", "ACCELERATION"), ("2.4", "body", "KINEMATIC EQUATIONS FOR UNIFORMLY ACCELERATED MOTION"),
                          ("", "summary", "Summary")])
        where = found["of_block"]
        self.assertEqual(where["p0001-b0001"]["section"], "")
        self.assertEqual(where["p0001-b0006"]["section"], "2.4")
        self.assertEqual(where["p0001-b0008"]["section"], "2.4")
        self.assertEqual(where["p0001-b0010"]["zone"], "summary")

    def test_section_one_places_every_item_and_checks_its_role(self):
        from bie.brain import understanding
        items = {"p001-i1": {"page": 1, "block_ids": ["p0001-b0004"]}, "p001-i2": {"page": 1, "block_ids": []},
                 "p001-i3": {"page": 1, "block_ids": ["p0001-b0011"]}}
        of_block = {"p0001-b0004": {"section": "11.6", "title": "THE ELECTRON TRANSPORT", "zone": "body"},
                    "p0001-b0011": {"section": "11.10.4", "title": "Exercises", "zone": "exercise"}}
        understanding._place_in_sections(items, of_block)
        self.assertEqual([(i["ncert_section"], i["zone"]) for i in items.values()],
                         [("11.6", "body"), ("11.6", "body"), ("11.10.4", "exercise")])   # an image item follows the one before
        self.assertIn("exercise", understanding.ROLES)
        self.assertEqual(understanding.ITEM_SCHEMA["properties"]["role"]["enum"], understanding.ROLES)


if __name__ == "__main__":
    unittest.main()


class LettersPrintedAsDigits(unittest.TestCase):
    """Raasta 2d (i), chemistry notation: Chemistry 5 and 9 print the liquid's state symbol with the digit one
    ("H₂O(1)", "½Br₂(1)") and an alcohol's "-ol" as "-01" ("2-Methylpropane-2-01"). On the 15 chemistry chapters the
    guard reads 14 such glyphs back (Chemistry 5: 8, 6: 1, 9: 5) and changes nothing in biology, physics or geography."""

    @staticmethod
    def line(text, spaces=()):
        gs, x = [], 100.0
        for i, ch in enumerate(text):
            if ch == " ":
                if gs:
                    gs[-1].space_after = True
                continue
            gs.append(reading.Glyph(ch, x, x + 5, 300, 312, 10.5))
            x += 6
        return reading.Line("p0015-b0001", reading.text_of(gs), gs, 100, 300, x, 312)

    def test_the_liquids_state_after_a_formula_is_l(self):
        for printed, read in (("H₂(g) + ½O₂(g) → H₂O(1);", "H₂(g) + ½O₂(g) → H₂O(l);"),
                              ("½H₂(g) + ½Br₂(1) → HBr(g)", "½H₂(g) + ½Br₂(l) → HBr(g)"),
                              ("CO₂(g) and H₂O (1) are", "CO₂(g) and H₂O (l) are")):
            line = self.line(printed)
            self.assertEqual(reading.state_letters([line]), 1, printed)
            self.assertEqual(line.text, read)

    def test_numbers_in_brackets_stay(self):
        for printed in ("PV = nRT (1)", "w = –(1)(8.3) J", "at 1 bar (1)", "x² + 2x (1) → y"):
            line = self.line(printed)
            self.assertEqual(reading.state_letters([line]), 0, printed)
            self.assertEqual(line.text, printed)

    def test_an_alcohols_ending_is_ol(self):
        line = self.line("2-Methylpropane 2-Methylpropane-2-01")
        self.assertEqual(reading.state_letters([line]), 2)
        self.assertEqual(line.text, "2-Methylpropane 2-Methylpropane-2-ol")
        same = self.line("pages 2-01 and 2-02")
        self.assertEqual(reading.state_letters([same]), 0)


class NumberedGlyphs(unittest.TestCase):
    """Raasta 2d (i), broken font maps: a TrueType font embedded with no text map gives each glyph as its number,
    "(cid:72)" (Chemistry 8, organic chemistry: 65,734 glyphs, the whole chapter; Chemistry 4: 6,328; 7 and 9: 991;
    Physics' contents page: 45). The numbers are the standard Macintosh glyph order; on the books' 94 files the reader
    reads 73,098 glyphs back (a Symbol font's letters as its Greek: "σ and π bonds"), and leaves bracket pieces and
    maths fonts' numbered glyphs as they were."""

    @staticmethod
    def line(codes, font="UTGREE+Bookman-Light", copies=1, mapped=""):
        gs, text, x = [], "", 100.0
        for word in codes:
            for c in word:
                for _ in range(copies):
                    gs.append(reading.Glyph(c if isinstance(c, str) else f"(cid:{c})", x, x + 5, 300, 312, 10.5,
                                            font=font))
                text += c if isinstance(c, str) else f"(cid:{c})"
                x += 6
            text += " "
            x += 4
        for ch in mapped:
            gs.append(reading.Glyph(ch, x, x + 5, 300, 312, 10.5, font=font))
            x += 6
        text = (text + mapped).strip()
        return reading.Line("p0002-b0004", text, gs, 100, 300, x, 312)

    @staticmethod
    def codes(word):
        return [ord(c) - 29 for c in word]

    def test_a_whole_font_of_numbers_is_read_in_the_mac_order(self):
        line = self.line([self.codes(w) for w in "the shapes of carbon compounds".split()], copies=8)
        self.assertEqual(reading.cid_letters([line]), 26)
        self.assertEqual(line.text, "the shapes of carbon compounds")

    def test_a_partly_mapped_font_gets_its_missing_letters(self):
        word = [83, "o", "s", "i", "t", "i", 89, "e"]          # "positive", its p and v numbered
        line = self.line([word], mapped="electronsandprotonsmovetogether")
        self.assertEqual(reading.cid_letters([line]), 2)
        self.assertTrue(line.text.startswith("positive"))
        self.assertEqual((reading.MAC_GLYPHS[124], reading.MAC_GLYPHS[183]), ("ö", "’"))      # Kössel’s

    def test_a_numbered_symbol_font_reads_its_greek(self):
        line = self.line([[86], self.codes("and"), [83], self.codes("bonds")])
        for g in line.glyphs[:1] + line.glyphs[4:5]:
            g.font = "DFANJM+Symbol"
        self.assertEqual(reading.cid_letters([line]), 10)
        self.assertEqual(line.text, "σ and π bonds")

    def test_symbol_pieces_and_drawn_runs_stay(self):
        symbol = self.line([[230, 231, 246, 247]], font="DFANJM+Symbol")
        self.assertEqual(reading.cid_letters([symbol]), 0)
        arrows = self.line([[31] * 6, self.codes("Chlorine"), self.codes("radicals")])
        self.assertEqual(reading.cid_letters([arrows]), 16)
        self.assertIn("(cid:31)", arrows.text)
        self.assertIn("Chlorine radicals", arrows.text)


class DegreeSigns(unittest.TestCase):
    """Raasta 2d (i), degree signs read as zeros: Physics and Geography print the degree as a small raised o or 0 after
    the number ("angle of 180o", "4oC", "(00C)", "latitudes 350 and 400 N"). On the books' 94 files the guard reads 70
    back (Physics 1: 27, Physics 2: 14, Geography 1: 1, Geography 2: 24, Chemistry 1: 4), each checked, and leaves
    exponents ("10⁻¹⁰"), garbled subscripts ("9.8ov", "v o = 1 o 5") and salinity's per mille ("33o/") alone."""

    @staticmethod
    def line(parts):
        """parts: (text, small) runs; a small run is raised and smaller, touching the glyph before it."""
        gs, x = [], 100.0
        for text, small in parts:
            for ch in text:
                if ch == " ":
                    if gs:
                        gs[-1].space_after = True
                    x += 3
                    continue
                if small:
                    gs.append(reading.Glyph(ch, x, x + 3.2, 300, 306, 6.1))
                    x += 3.4
                else:
                    gs.append(reading.Glyph(ch, x, x + 5, 300, 312, 10.5))
                    x += 5.2
        return reading.Line("p0004-b0001", reading.text_of(gs), gs, 100, 300, x, 312)

    def test_a_small_raised_o_or_zero_after_a_number_is_a_degree(self):
        for parts, read in (([("an angle of 180", 0), ("o", 1), (" (π rad)", 0)], "an angle of 180° (π rad)"),
                            ([("water at 4", 0), ("o", 1), ("C (277 K)", 0)], "water at 4°C (277 K)"),
                            ([("freezing point (0", 0), ("0", 1), ("C), i.e.", 0)], "freezing point (0°C), i.e."),
                            ([("latitudes 35", 0), ("0", 1), (" and 40", 0), ("0", 1), (" N", 0)], "latitudes 35° and 40° N"),
                            ([("along 60", 0), ("o", 1), ("N and 60", 0), ("o", 1), ("S,", 0)], "along 60°N and 60°S,"),
                            ([("about 19", 0), ("o", 1), ("with the", 0)], "about 19°with the"),
                            ([("about 0.4", 0), ("o", 1), ("C. In", 0)], "about 0.4°C. In")):
            line = self.line(parts)
            self.assertGreaterEqual(reading.degree_signs([line]), 1, read)
            self.assertEqual(line.text, read)

    def test_a_superscript_zero_the_reader_made_is_read_too(self):
        line = self.line([("cos (90", 0), ("0", 1), (" – θ) = sin θ", 0)])
        sizes = 10.5
        reading.attach_marks([line], sizes)
        self.assertIn("90⁰", line.text)
        self.assertEqual(reading.degree_signs([line]), 1)
        self.assertEqual(line.text, "cos (90° – θ) = sin θ")

    def test_exponents_subscripts_and_per_mille_stay(self):
        for parts in ([("1 Å = 10", 0), ("−10", 1), (" m", 0)],                # an exponent: no number before the 0
                      [("m 9.8", 0), ("o", 1), ("vg", 0)],                     # a garbled v₀ after a decimal
                      [("v o = 1 ", 0), ("o", 1), (" 5 m s-1", 0)],             # a digit after it
                      [("between 33", 0), ("o", 1), ("/ and 37", 0)],           # salinity, ‰
                      [("212", 0), ("o", 1), ("oxxxx", 0)],                    # a run of subscripts
                      [("angle of 180o with", 0)]):                             # a full-size o is a letter
            line = self.line(parts)
            before = line.text
            self.assertEqual(reading.degree_signs([line]), 0, before)
            self.assertEqual(line.text, before)


class Nuclides(unittest.TestCase):
    """Raasta 2d (i), nuclide notation: the mass number and the atomic number stand before the symbol, one over the
    other; put back as marks in the order of their x they interleaved ("₁³₇⁵ Cl" for ³⁵₁₇Cl, "¹₆² C" for ¹²₆C) and the
    white before them was lost ("example,¹⁴C"). On the books' 94 files the guard reads Chemistry 1's ¹²C lines,
    Chemistry 2's isotopes and its answers (⁸¹₃₅Br, ³⁷₁₇Cl, ⁵⁶₂₆Fe³⁺), Physics' ²³⁵₉₂U and Biology's radioactive ¹⁴C, and
    leaves powers ("10¹¹ Nm²") and a formula's own subscripts (C₂H₄Cl₂) alone."""

    @staticmethod
    def g(text, x0, x1, kind="full", space=False):
        if kind == "up":
            return reading.Glyph(text, x0, x1, 300, 306, 6.1, mark=True, space_after=space)
        if kind == "down":
            return reading.Glyph(text, x0, x1, 306, 312, 6.1, mark=True, space_after=space)
        return reading.Glyph(text, x0, x1, 300, 312, 10.5, space_after=space)

    def line(self, gs):
        return reading.Line("p0007-b0001", reading.text_of(gs), gs, gs[0].x0, 300, gs[-1].x1, 312)

    def test_the_numbers_stand_mass_then_atomic_number_against_the_symbol(self):
        g = self.g
        line = self.line([g("(", 95, 98), g("₁", 100.2, 103.2, "down"), g("³", 100, 103, "up"), g("₇", 103.2, 106.2, "down"),
                          g("⁵", 103, 106, "up"), g("C", 109, 115), g("l", 115, 118), g(")", 118, 121)])
        self.assertEqual(line.text, "(³₁⁵₇ Cl)")             # as the marks came back, by their x
        self.assertEqual(reading.nuclides([line]), 1)
        self.assertEqual(line.text, "(³⁵₁₇Cl)")

    def test_the_white_before_a_nuclide_stays(self):
        g = self.g
        gs = [g(c, 60 + 5 * k, 64 + 5 * k) for k, c in enumerate("example")] + [g(",", 95, 97, space=True),
              g("¹", 100, 103, "up"), g("⁴", 103, 106, "up"), g("C", 106.2, 112)]
        line = self.line(gs)
        self.assertEqual(line.text, "example,¹⁴C")
        self.assertEqual(reading.nuclides([line]), 1)
        self.assertEqual(line.text, "example, ¹⁴C")

    def test_a_power_and_a_formulas_subscripts_stay(self):
        g = self.g
        power = self.line([g("1", 90, 95), g("0", 95, 100), g("¹", 100.2, 103.2, "up"), g("¹", 103.2, 106.2, "up", space=True),
                           g("N", 109, 116), g("m", 116, 123)])
        formula = self.line([g("C", 90, 97), g("₂", 97.2, 100.2, "down"), g("²", 100.6, 103.6, "up"), g("H", 104, 111),
                             g("₄", 111.2, 114.2, "down")])
        before = (power.text, formula.text)
        self.assertEqual(reading.nuclides([power, formula]), 0)
        self.assertEqual((power.text, formula.text), before)


LEFT = ["Every geographical phenomenon undergoes", "change through time and can be explained",
        "temporally. The changes in landforms and", "vegetation have followed a definite course",
        "of history. Many geographical features", "result from the decision making process",
        "by different institutions at one point of", "time. It is possible to convert time to space."]
RIGHT = ["forests, etc. will be identified, discussed", "and delimited. In the regional approach the",
         "world is divided into regions at different", "levels and then all the phenomena in a",
         "region are studied in a holistic manner", "searching for unity in"]


def column(x, top, lines, width=210, step=13, last=True):
    """A column's lines justified to ``width``, the paragraph's last line (``last``) left at its own length."""
    return [(x, top - step * n, 10, line) + (() if last and n == len(lines) - 1 else (width,))
            for n, line in enumerate(lines)]


class Layout(unittest.TestCase):
    """The layout reader (Navin, 11 December 2026: the books first; the khakas' 29 two-column findings): the page is read
    in bands, the left column then the right one, around a divide the most lines leave white beside column text."""

    def texts(self, page):
        return [b.text for b in page.blocks if b.kind != "running"]

    def test_a_short_line_beside_an_indented_list_stays_in_its_column(self):
        # Geography 2, chapter 1, page 6: the right column's list items hang at 330, more of them than the column's own lines;
        # the paragraph's last word "diversity." starts at the column's edge, 300, beside a line of the left column.
        text = column(60, 700, LEFT)
        text += column(300, 700, RIGHT)
        text += [(300, 700 - 13 * 6, 10, "diversity.")]
        items = ["(i) Geomorphology is devoted to the", "study of landforms and their evolution",
                 "(ii) Climatology encompasses the study", "of the structure of the atmosphere"]
        text += [(330, 700 - 13 * (8 + n), 10, line) for n, line in enumerate(items)]
        read = self.texts(blocks_of(make_pdf([{"text": text}]))[0])
        self.assertEqual(read[:len(LEFT)], LEFT)
        self.assertEqual(read[read.index("searching for unity in") + 1], "diversity.")
        self.assertEqual(read[-len(items):], items)

    def test_answer_options_below_the_columns_are_read_in_their_own_order(self):
        # Geography 2, chapter 3, page 8: under the two columns, an exercise of full-width questions with two options a line;
        # the third question, wider than the page's middle, was read inside the right column.
        text = column(60, 700, LEFT)
        text += column(300, 700, RIGHT)
        below = [(80, 560, 10, "(i) Which one of the following earthquake waves is more destructive?"),
                 (100, 546, 10, "(a) P-waves"), (290, 546, 10, "(c) Surface waves"),
                 (100, 532, 10, "(b) S-waves"), (290, 532, 10, "(d) None of the above"),
                 (80, 518, 10, "(iii) Which type of volcanic eruptions have caused Deccan Trap formations?"),
                 (100, 504, 10, "(a) Shield"), (290, 504, 10, "(c) Composite")]
        read = self.texts(blocks_of(make_pdf([{"text": text + below}]))[0])
        self.assertEqual(read[:len(LEFT) + len(RIGHT)], LEFT + RIGHT)
        tail = read[len(LEFT) + len(RIGHT):]
        self.assertEqual(tail[0], below[0][3])
        self.assertLess(tail.index(below[5][3]), next(i for i, t in enumerate(tail) if "Shield" in t))
        self.assertTrue(all("(i) Which" not in t and "(iii) Which" not in t for t in read[:len(LEFT) + len(RIGHT)]))

    def test_two_columns_need_not_share_their_baselines(self):
        # Geography 1, chapter 4, page 5: the right column's lines sit half a line lower than the left column's.
        text = column(60, 700, LEFT)
        text += column(300, 693, RIGHT)
        read = self.texts(blocks_of(make_pdf([{"text": text}]))[0])
        self.assertEqual(read, LEFT + RIGHT)

    def test_the_columns_run_on_around_a_table_across_the_page(self):
        # Geography 2, chapter 11, page 2: Table 11.2 stands across both columns; the left column's paragraph goes on below it
        # and only then does the right column begin.
        top, bottom = LEFT[:4], LEFT[4:]
        text = column(60, 700, top, last=False)
        text += column(300, 700, RIGHT[:4], last=False)
        text += [(70, 618, 10, "Group"), (230, 618, 10, "Type"), (420, 618, 10, "Code"),
                 (70, 600, 10, "Tropical"), (230, 600, 10, "Tropical wet"), (420, 600, 10, "Af")]
        rules = [(60, 630, 540, 630), (60, 592, 540, 592), (60, 612, 540, 612),
                 (60, 592, 60, 630), (220, 592, 220, 630), (410, 592, 410, 630), (540, 592, 540, 630)]
        text += column(60, 570, bottom)
        text += column(300, 570, RIGHT[4:])
        page = blocks_of(make_pdf([{"text": text, "rules": rules}]))[0]
        read = self.texts(page)
        tables = [b.text for b in page.blocks if b.kind == "table"]
        self.assertEqual(tables, ["Group | Type | Code", "Tropical | Tropical wet | Af"])
        self.assertEqual([t for t in read if t not in tables], top + bottom + RIGHT)
        self.assertLess(read.index(top[-1]), read.index(tables[0]))
        self.assertLess(read.index(tables[-1]), read.index(bottom[0]))

    def test_a_ruled_table_is_read_by_its_records_and_a_column_of_lists_stays_whole(self):
        def table(cells_by_col, x0s):
            text, n = [], 0
            for x, col in zip(x0s, cells_by_col):
                text += [(x + 6, 600 - 12 * i, 9, t) for i, t in enumerate(col)]
            right, low = 540, 600 - 12 * max(len(c) for c in cells_by_col) - 4
            rules = [(60, 626, right, 626), (60, 610, right, 610), (60, low, right, low)]
            rules += [(x, low, x, 626) for x in x0s] + [(right, low, right, 626)]
            head = [(x + 6, 614, 9, f"Head {i + 1}") for i, x in enumerate(x0s)]
            return {"text": head + text, "rules": rules}

        records = table([["Tropical wet", "Tropical monsoon", "Tropical dry"], ["Af", "Am", "Aw"],
                         ["No dry season", "Short dry season", "Winter dry season"]], [60, 220, 380])
        lists = table([["Blizzards", "Thunderstorms", "Lightening", "Tornadoes"], ["Earthquakes", "Landslides"],
                       ["Floods", "Tidal Waves", "Tsunami"]], [60, 220, 380])
        rows = [[b.text for b in blocks_of(make_pdf([pdf]))[0].blocks if b.kind == "table"] for pdf in (records, lists)]
        self.assertEqual(rows[0], ["Head 1 | Head 2 | Head 3", "Tropical wet | Af | No dry season",
                                   "Tropical monsoon | Am | Short dry season", "Tropical dry | Aw | Winter dry season"])
        self.assertEqual(rows[1], ["Head 1 | Head 2 | Head 3",
                                   "Blizzards Thunderstorms Lightening Tornadoes | Earthquakes Landslides | Floods Tidal Waves Tsunami"])

    def test_a_chapter_title_beside_no_column_is_read_before_the_columns(self):
        # Geography 2, chapter 4, page 1: the chapter's title stands in the right half above the columns.
        text = [(320, 740, 18, "Distribution of Oceans")]
        text += column(60, 700, LEFT)
        text += column(300, 700, RIGHT)
        page = blocks_of(make_pdf([{"text": text}]))[0]
        self.assertEqual(self.texts(page), ["Distribution of Oceans"] + LEFT + RIGHT)
        self.assertEqual(page.blocks[0].kind, "heading")

    def test_a_rule_drawn_into_a_word_leaves_the_word_in_its_cell(self):
        # Biology 1, Table 1.1: the rule between "Common Name" and "Biological Name" runs through the first letter of
        # "Homo sapiens"; the whole word belongs to the cell it mostly stands in.
        text = [(66, 614, 9, "Name"), (156, 614, 9, "Biological Name"), (66, 598, 9, "Man"), (148, 598, 9, "Homo sapiens")]
        rules = [(60, 626, 300, 626), (60, 608, 300, 608), (60, 590, 300, 590),
                 (60, 590, 60, 626), (151, 590, 151, 626), (300, 590, 300, 626)]
        page = blocks_of(make_pdf([{"text": text, "rules": rules}]))[0]
        self.assertEqual([b.text for b in page.blocks if b.kind == "table"], ["Name | Biological Name", "Man | Homo sapiens"])

    def test_a_drop_capital_opens_its_word(self):
        # Geography 2, chapter 13, page 1: a large "T" stands at the start of "he ocean water is dynamic".
        text = [(60, 690, 30, "T")] + [(84, 700 - 13 * n, 10, line) for n, line in enumerate(
            ["he ocean water is dynamic. Its physical", "characteristics like temperature and"])]
        text += [(60, 674 - 13 * n, 10, line) for n, line in enumerate(LEFT[:3])]
        page = blocks_of(make_pdf([{"text": text}]))[0]
        self.assertEqual(self.texts(page)[0], "The ocean water is dynamic. Its physical")
        self.assertIn(page.blocks[0].id, [b.id for b in page.blocks])

    def test_a_contents_list_with_wrapped_entries_is_read_after_the_paragraph(self):
        # Biology 5 and Physics 5, the chapter's first page: the list of sections on the left, some entries wrapped
        # under themselves and one reaching further right than the rest, beside the first paragraph.
        side = [(60, "5.1 The Root"), (60, "5.2 The Stem"), (60, "5.3 The Leaf"), (60, "5.4 The Inflorescence"),
                (60, "5.5 Description of"), (80, "Some Families"), (60, "5.6 The Fruit")]
        paragraph = ["The wide range in the structure of higher plants will never",
                     "fail to fascinate us. Even though the angiosperms show such",
                     "a large diversity in external structure or morphology, they",
                     "are all characterised by presence of roots, stems, leaves,",
                     "flowers and fruits. In chapters two and three we talked",
                     "about classification of plants based on morphological and",
                     "other characteristics. For any successful attempt at a",
                     "classification and at understanding any higher plant we"]
        text = [(x, 600 - 15 * n, 9, entry) for n, (x, entry) in enumerate(side)]
        text += [(190, 604 - 13 * n, 10, line) for n, line in enumerate(paragraph)]
        page = blocks_of(make_pdf([{"text": text}]))[0]
        kinds = [(b.kind, b.text) for b in page.blocks]
        self.assertEqual([t for k, t in kinds if k == "text"], paragraph)
        self.assertEqual([t for k, t in kinds if k == "aside"], [entry for _, entry in side])

    def test_a_contents_pages_numbers_stay_with_their_lines(self):
        # Geography 2's contents page: the page numbers stand in a narrow column at the right; they are no side column
        # to read after the titles, each belongs to its line.
        rows = [("1. Geography as a Discipline", "2"), ("2. The Origin and Evolution of the Earth", "14"),
                ("3. Interior of the Earth", "21"), ("4. Distribution of Oceans and Continents", "30"),
                ("5. Geomorphic Processes", "37")]
        text = []
        for n, (title, number) in enumerate(rows):
            text += [(80, 600 - 16 * n, 10, title), (500, 600 - 16 * n, 10, number)]
        page = blocks_of(make_pdf([{"text": text}]))[0]
        self.assertFalse([b for b in page.blocks if b.kind == "aside"])
        read = " / ".join(b.text.replace(" | ", " / ") for b in page.blocks)
        self.assertEqual(read, " / ".join(f"{title} / {number}" for title, number in rows))


class WordsInPictures(unittest.TestCase):
    """Part 2 of the books (Navin, 11 December 2026): tables, equations and a figure's words printed as pictures or drawn
    as outlines have no text layer (Physics 8's Table 8.1, Chemistry 2's Table 2.6, the kidney's parts in Biology 16).
    The reader takes the words OCR finds in a figure region that no text-layer glyph covers. A fake OCR stands in for
    tesseract here, so the tests do not depend on the machine."""

    CURVES = [(120, 520, 470, 640)]           # a drawn region on the page (PDF y up): 152-272 points from the top

    def page(self, text, ocr):
        import io as _io
        import pdfplumber
        pdf = make_pdf([{"text": text, "curves": self.CURVES}])
        with pdfplumber.open(_io.BytesIO(pdf)) as opened:
            page = opened.pages[0]
            blocks = [(l.id, l.text) for l in reading.page_lines(page, 1)]
            return reading.read_page(page, 1, blocks, ocr=ocr)

    @staticmethod
    def fake(rows):
        """An OCR that finds the given (text, x0, top) words, 10 points high, each 6 points a letter wide."""
        def ocr(page, box):
            return [(t, 92.0, x, top, x + 6 * len(t), top + 10) for t, x, top in rows]
        return ocr

    def test_a_tables_rows_drawn_as_a_picture_are_read_under_its_caption(self):
        text = [(120, 652, 9, "Table 8.1 Moduli of some materials")] + [(60, 400 - 13 * n, 10, line) for n, line in enumerate(
            ["From the data given in Table 8.1, metals have", "large moduli and need a large force to stretch",
             "them by a little; rubber stretches far more."])]
        words = [("Aluminium", 130, 170), ("2710", 260, 170), ("70", 360, 170),
                 ("Copper", 130, 190), ("8890", 260, 190), ("110", 360, 190)]
        read = self.page(text, self.fake(words))
        pieces = [(p.kind, p.text) for p in read.pieces]
        at = pieces.index(("caption", "Table 8.1 Moduli of some materials"))
        self.assertEqual(pieces[at + 1:at + 3], [("table", "Aluminium | 2710 | 70"), ("table", "Copper | 8890 | 110")])
        self.assertEqual([p.id for p in read.pieces if p.kind == "table"], ["p0001-b9001", "p0001-b9002"])
        self.assertTrue(any("read by OCR" in note for note in read.notes))

    def test_words_the_text_layer_already_has_are_not_read_twice(self):
        text = [(130, 610, 10, "Glomerulus"), (60, 400, 10, "The kidney filters the blood.")]
        # the text layer's "Glomerulus" sits at 130, 792 - 610 - 10 = 172 from the top
        read = self.page(text, self.fake([("Glomerulus", 130, 172), ("Henle's loop", 300, 230)]))
        labels = [p.text for p in read.pieces if p.kind == "label"]
        self.assertEqual(labels.count("Glomerulus"), 1)
        self.assertIn("Henle's loop", labels)

    def test_without_ocr_the_page_reads_as_before(self):
        text = [(120, 652, 9, "Table 8.1 Moduli of some materials")]
        read = self.page(text, None)
        self.assertFalse([p for p in read.pieces if p.id.endswith("9001")])
        self.assertFalse(any("OCR" in note for note in read.notes))

    def test_specks_of_a_drawing_are_not_figure_words(self):
        read = self.page([(60, 400, 10, "The kidney filters the blood.")],
                         self.fake([("Glomerulus", 130, 172), ("JN", 300, 230), ("la!)", 200, 200), ("105", 140, 250)]))
        self.assertEqual(sorted(p.text for p in read.pieces if p.kind == "label"), ["105", "Glomerulus"])

    TABLE = [(120, 652, 9, "Table 8.1 Moduli of some materials")] + [(60, 400 - 13 * n, 10, line) for n, line in enumerate(
        ["From the data given in Table 8.1, metals have", "large moduli and need a large force to stretch"])]

    @staticmethod
    def voting(reads):
        """An OCR that reads differently at each resolution ({dpi or None: [(text, confidence, x0, top[, x1])]}), as tesseract
        does, and says it votes."""
        def ocr(page, box, dpi=None):
            return [(w[0], w[1], w[2], w[3], w[4] if len(w) > 4 else w[2] + 6 * len(w[0]), w[3] + 10) for w in reads[dpi]]
        ocr.votes = True
        return ocr

    def rows(self, reads):
        read = self.page(self.TABLE, self.voting(reads))
        return [p.text for p in read.pieces if p.kind == "table"], read.notes

    def test_a_tables_small_digits_are_taken_where_two_more_reads_agree(self):
        # Physics 8's Table 8.1 on the VM (15 December 2026): Bone's Young's modulus 9.4 read as "9A" at 200 dpi
        first = [("Bone*", 95.0, 130, 170), ("1900", 96.0, 260, 170), ("9A", 76.0, 360, 170)]
        again = [("Bone*", 96.0, 130, 170), ("1900", 96.0, 260, 170), ("9.4", 91.0, 360, 170)]
        rows, notes = self.rows({None: first, 300: again, 400: again})
        self.assertEqual(rows, ["Bone* | 1900 | 9.4"])
        self.assertTrue(any("'9A' → '9.4'" in note for note in notes))

    def test_the_vote_needs_both_reads_and_their_surer_word(self):
        first = [("Bone*", 95.0, 130, 170), ("1900", 96.0, 260, 170), ("9A", 76.0, 360, 170)]
        one = [("Bone*", 96.0, 130, 170), ("1900", 96.0, 260, 170), ("9.4", 91.0, 360, 170)]
        other = [("Bone*", 96.0, 130, 170), ("1900", 96.0, 260, 170), ("9.1", 90.0, 360, 170)]
        unsure = [("Bone*", 96.0, 130, 170), ("1900", 96.0, 260, 170), ("9.4", 70.0, 360, 170)]
        self.assertEqual(self.rows({None: first, 300: one, 400: other})[0], ["Bone* | 1900 | 9A"])
        self.assertEqual(self.rows({None: first, 300: one, 400: unsure})[0], ["Bone* | 1900 | 9A"])

    def test_the_vote_drops_no_sign_and_unmakes_no_formula(self):
        # Chemistry 5's Table 5.2: SiH4's +34 (the other reads said "34"); Chemistry 6's Ksp table: MnS ("Mns")
        first = [("SiH4(g)", 92.0, 130, 170), ("+34", 70.0, 260, 170), ("MnS", 71.0, 130, 190), ("2.5", 95.0, 260, 190)]
        again = [("SiH4(g)", 92.0, 130, 170), ("34", 95.0, 260, 170), ("Mns", 84.0, 130, 190), ("2.5", 95.0, 260, 190)]
        self.assertEqual(self.rows({None: first, 300: again, 400: again})[0], ["SiH4(g) | +34", "MnS | 2.5"])

    def test_two_pieces_of_one_word_are_not_both_given_it(self):
        # Chemistry 1's balance: "Rid" and "ider" at 200 dpi, "Rider" at 300 and 400
        first = [("Rid", 80.0, 130, 170), ("ider", 80.0, 149, 170), ("Pan", 95.0, 260, 170)]
        again = [("Rider", 96.0, 130, 170, 173), ("Pan", 95.0, 260, 170)]
        self.assertEqual(self.rows({None: first, 300: again, 400: again})[0], ["Rid ider | Pan"])

    def test_a_word_the_vote_would_empty_or_mark_stays(self):
        self.assertFalse(reading._fair_vote("8904|8910", "|"))       # the log table's numbers lost
        self.assertFalse(reading._fair_vote("BO", "B~"))             # a mark no table prints
        self.assertTrue(reading._fair_vote("-601,70", "-601.70"))
        self.assertTrue(reading._fair_vote("107", "10-7"))          # Ksp: the small minus OCR missed
        self.assertTrue(reading._fair_vote("AS", "As") and reading._fair_vote("Agcl", "AgCl"))

    def test_a_power_ocr_could_not_read_is_marked_not_guessed(self):
        text = [(120, 652, 9, "Table 9.1 Densities of some common fluids")] + [(60, 400 - 13 * n, 10, line) for n, line in
                                                                                 enumerate(["Densities of some fluids at STP are", "shown in Table 9.1 below the text."])]
        read = self.page(text, self.fake([("Water", 130, 170), ("1.00", 260, 170), ("x", 290, 170), ("10°", 300, 170)]))
        self.assertIn("Water | 1.00 x 10^?", [p.text for p in read.pieces if p.kind == "table"])


class DrawnSigns(unittest.TestCase):
    """Part 3 of the books (Navin, 11 December 2026): a root sign and a fraction's bar are drawn, so the text layer has
    the radicand and the two halves but no √ and no bar (Physics 5: "the speed at the bottom is 2gh" for √(2gh);
    "K = m v.v = mv²" with "1" and "2" on lines of their own for K = ½ m v·v = ½ mv²)."""

    def test_a_drawn_root_covers_its_radicand(self):
        text = [(60, 600, 10, "the speed is"), (128, 600, 9, "2gh"), (150, 600, 10, "whatever the angle.")]
        # the root: a short tick down, a long stroke up, then flat over "2gh" (PDF y counts up)
        root = [(118, 597), (121, 594), (125, 609), (146, 609)]
        page = blocks_of(make_pdf([{"text": text, "paths": [root]}]))[0]
        self.assertEqual([b.text for b in page.blocks], ["the speed is √(2gh) whatever the angle."])
        self.assertTrue(any("root signs" in note for note in page.reading))

    def test_a_root_drawn_as_separate_strokes_covers_its_radicand(self):
        # Physics 6, page 4: "also be written as 2 sin (ωt + π/4)" for √2 sin, its root four separate lines (a tick,
        # a stroke down, a stroke up, the bar); a long rule and a tall stroke elsewhere are no root
        text = [(60, 600, 10, "also be written as"), (151, 600, 10, "2"), (162, 600, 10, "sin (wt + p/4).")]
        strokes = [(144, 603, 145.5, 604), (145.5, 604, 147.5, 600), (147.7, 600, 150.2, 611), (150.2, 611, 157.5, 611),
                   (300, 500, 302, 560), (302, 560, 400, 560)]
        page = blocks_of(make_pdf([{"text": text, "rules": strokes}]))[0]
        self.assertEqual([b.text for b in page.blocks], ["also be written as √2 sin (wt + p/4)."])
        # Physics 7's v = √(T/µ): the bar over a whole fraction; the reader would root only the numerator, so it is left
        text = [(60, 600, 10, "the speed is v ="), (152, 606, 10, "T"), (152, 593, 10, "m"), (165, 600, 10, "here.")]
        strokes = [(144, 603, 145.5, 604), (145.5, 604, 147.5, 592), (147.7, 592, 150.2, 617), (150.2, 617, 162, 617),
                   (151, 603.5, 161, 603.5)]
        page = blocks_of(make_pdf([{"text": text, "rules": strokes}]))[0]
        self.assertFalse(any("√" in b.text for b in page.blocks), [b.text for b in page.blocks])

    def test_a_drawn_fraction_stands_in_its_line(self):
        text = [(60, 600, 10, "K = m v.v ="), (126, 607, 10, "1"), (126, 593, 10, "2"), (136, 600, 10, "mv")]
        page = blocks_of(make_pdf([{"text": text, "rules": [(125.5, 603.5, 132, 603.5)]}]))[0]
        self.assertEqual([b.text for b in page.blocks], ["K = m v.v = ½ mv"])
        self.assertEqual(len(page.absorbed), 2)                 # the "1" and "2" lines went into the equation's line

    def test_a_fraction_whose_lower_half_is_in_the_equations_line(self):
        # Physics 3, page 17, as the subscript passes leave it: A_y over its bar on a line of its own, the Aₓ under the
        # bar inside the equation's line ("tanθ= Aₓ ." with "A_y" apart)
        from types import SimpleNamespace
        G = reading.Glyph
        upper = reading.Line("p0017-b0044", "A_y", [G("A", 490.3, 497.3, 528.8, 538.7, 9.9),
                                                    G("_y", 497.3, 501.0, 534.1, 540.3, 6.1, mark=True)],
                             490.3, 528.8, 501.0, 540.3)
        equation = reading.Line("p0017-b0045", "", [
            G("t", 455.0, 458.8, 537.2, 547.1, 9.9), G("a", 458.9, 464.6, 537.2, 547.1, 9.9),
            G("n", 464.6, 471.2, 537.2, 547.1, 9.9), G("=", 480.0, 485.9, 537.2, 547.1, 9.9, space_after=True),
            G("A", 490.1, 497.0, 544.6, 554.5, 9.9), G("ₓ", 497.3, 500.6, 550.2, 556.4, 6.1, mark=True),
            G(".", 504.7, 507.9, 537.2, 547.1, 9.9)], 455.0, 534.1, 507.9, 556.4)
        page = SimpleNamespace(lines=[{"x0": 489.1, "x1": 503.5, "top": 542.0, "bottom": 542.0}], rects=[])
        self.assertEqual(reading.drawn_fractions(page, [upper, equation]), {"p0017-b0044": "p0017-b0045"})
        self.assertEqual(equation.text, "tan= A_y/Aₓ .")

    def test_an_underline_is_kept_on_its_glyphs(self):
        # Chemistry 7, exercise 7.1: "Assign oxidation number to the underlined elements": NaH₂P̲O₄; Physics 1's
        # "the underlined zeroes"; ± printed as a plus with a rule under it
        width = lambda text, size=10: sum(HELVETICA.get(c, 556) for c in text) * size / 1000
        p = 60 + width("(a) NaH2")
        plus = 60 + width("x = 5 ")
        text = [(60, 600, 10, "(a) NaH2PO4"), (60, 570, 10, "x = 5 + 0.1 m")]
        rules = [(p, 599, p + width("P"), 599), (plus, 569, plus + width("+"), 569)]
        page = blocks_of(make_pdf([{"text": text, "rules": rules}]))[0]
        self.assertEqual([b.text for b in page.blocks], ["(a) NaH2P\u0332O4", "x = 5 \u00b1 0.1 m"])
        self.assertTrue(any("underlined" in note for note in page.reading))

    def test_a_long_rule_or_a_fractions_bar_is_no_underline(self):
        text = [(60, 600, 10, "Table 2.1 Some of the elements and their symbols in a row")]
        page = blocks_of(make_pdf([{"text": text, "rules": [(55, 599, 340, 599)]}]))[0]
        self.assertNotIn("\u0332", page.blocks[0].text)
        # Physics 6's PV/T: the bar runs through PV's descenders, T stands centred under it
        width = lambda text: sum(HELVETICA.get(c, 556) for c in text) * 10 / 1000
        pv, t = width("PV"), width("T")
        text = [(100, 600, 10, "PV"), (100 + (pv - t) / 2, 589, 10, "T")]
        page = blocks_of(make_pdf([{"text": text, "rules": [(100, 599, 100 + pv, 599)]}]))[0]
        self.assertFalse(any("\u0332" in b.text for b in page.blocks), [b.text for b in page.blocks])

    def test_an_underlined_tilde_is_nearly_equal(self):
        # Physics 5: "v₁f ≃ − v₁ᵢ", printed as a tilde with a rule under it
        width = lambda text: sum(HELVETICA.get(c, 556) for c in text) * 10 / 1000
        x = 60 + width("v ")
        page = blocks_of(make_pdf([{"text": [(60, 600, 10, "v ~ - u")], "rules": [(x, 599, x + width("~"), 599)]}]))[0]
        self.assertEqual(page.blocks[0].text, "v \u2243 - u")

    def test_a_rule_between_a_tables_rows_is_no_fraction(self):
        text = [(126, 607, 10, "Mass"), (126, 593, 10, "Volume")]
        page = blocks_of(make_pdf([{"text": text, "rules": [(124, 603.5, 160, 603.5)]}]))[0]
        self.assertEqual([b.text for b in page.blocks], ["Mass", "Volume"])

    def test_a_charge_beside_a_column_set_higher_is_raised(self):
        # Chemistry 6, page 26: "conjugate base ions ClO₄⁻, Cl" printed on one line with the right column, which sits
        # two points higher; the small raised "–" after ClO was judged against the whole line and stayed a dash.
        dash = 60 + sum(HELVETICA.get(c, 556) for c in "base ions ClO") * 10 / 1000
        comma = dash + HELVETICA["-"] * 6 / 1000
        text = [(60, 600, 10, "base ions ClO"), (dash, 604, 6, "-"), (comma, 600, 10, ", Cl, within")]
        text += [(300, 602, 10, "incorporated within the equilibrium constant")]
        page = blocks_of(make_pdf([{"text": text}]))[0]
        self.assertTrue(any("base ions ClO⁻, Cl, within" in b.text for b in page.blocks), [b.text for b in page.blocks])


class Sideways(unittest.TestCase):
    """Text printed at a right angle (part 4's reference check found Chemistry 3's periodic tables' captions lost)."""

    def page(self):
        lines = [(72, 700 - 14 * k, 10, t) for k, t in enumerate(PARAGRAPH)]
        return {"text": lines, "turned": [(560, 200, 9, "Fig. 3.2 Long form of the Periodic Table"),
                                          (40, 300, 8, "GROUP NUMBER")]}

    def test_a_sideways_caption_is_read_as_a_caption(self):
        page = blocks_of(make_pdf([self.page()]))[0]
        captions = [b.text for b in page.blocks if b.kind == "caption"]
        labels = [b.text for b in page.blocks if b.kind == "label"]
        self.assertEqual(captions, ["Fig. 3.2 Long form of the Periodic Table"])
        self.assertEqual(labels, ["GROUP NUMBER"])
        self.assertEqual([b.text for b in page.blocks if b.kind == "text"][:1], [PARAGRAPH[0]])
        self.assertTrue(any("printed sideways" in n for n in page.reading))

    def test_no_letter_scraps_are_left(self):
        page = blocks_of(make_pdf([self.page()]))[0]
        self.assertFalse([b.text for b in page.blocks if len(b.text) <= 2])

    def test_a_page_with_no_sideways_text_is_as_before(self):
        page = blocks_of(make_pdf([{"text": [(72, 700 - 14 * k, 10, t) for k, t in enumerate(PARAGRAPH)]}]))[0]
        self.assertFalse(any("sideways" in n for n in page.reading))


class DrawnEquations(unittest.TestCase):
    """Equations a book draws instead of setting in text (Navin, 15 December 2026, on a card: "Math reader banao"):
    Chemistry 2's (2.7)-(2.9) and Chemistry 6's (6.39)-(6.40) have only their numbers in the text layer. A fake math
    reader stands in for the model here, so the tests do not depend on the machine."""

    TEXT = [(60, 700, 10.5, "the kinetic energy of the electron is given by"), (60, 686, 10.5, "the equation 2.7 below."),
            (300, 664, 10.5, "(2.7)"), (60, 640, 10.5, "where m is the mass of the electron and v")]
    DRAWN = [(80, 660, 140, 672), (150, 658, 230, 674)]      # the equation's strokes beside its number

    @staticmethod
    def reader(*answers, available=True):
        class Fake:
            def __init__(self):
                self.available, self.calls = available, 0

            def __call__(self, image):
                self.calls += 1
                return answers[min(self.calls - 1, len(answers) - 1)]
        return Fake()

    def read(self, math, curves=None):
        import io as _io
        import pdfplumber
        pdf = make_pdf([{"text": self.TEXT, "curves": self.DRAWN if curves is None else curves}])
        with pdfplumber.open(_io.BytesIO(pdf)) as opened:
            page = opened.pages[0]
            blocks = [(l.id, l.text) for l in reading.page_lines(page, 1)]
            return reading.read_page(page, 1, blocks, math=math)

    def test_an_equation_drawn_beside_its_number_stands_before_it(self):
        read = self.read(self.reader(r"h\nu=h\nu_{0}+\frac{1}{2}m_{\mathrm{e}}v^{2}"))
        texts = [p.text for p in read.pieces]
        self.assertIn("hν = hν₀ + ½mₑv² (2.7)", texts)
        self.assertTrue(any("mathematics reader" in note for note in read.notes))

    def test_two_sizes_must_agree_or_the_page_says_it_could_not_read(self):
        read = self.read(self.reader("E=mc^{2}", "E=nc^{3}", "F=ma", "x=1", "y=2"))
        self.assertIn("(2.7)", [p.text for p in read.pieces])
        self.assertTrue(any("could not read" in note and "(2.7)" in note for note in read.notes))

    def test_no_drawing_no_reader_or_a_known_slip_leaves_the_page_as_it_was(self):
        for read in (self.read(self.reader("E=mc^{2}"), curves=[]),                   # white space beside the number
                     self.read(self.reader("E=mc^{2}", available=False)),            # the model is not on the machine
                     self.read(self.reader(r"\nu=1O9,677"))):                         # letters inside a number
            self.assertIn("(2.7)", [p.text for p in read.pieces])
            self.assertFalse(any(p.text.startswith(("E =", "ν =")) for p in read.pieces))

    def test_latex_is_written_as_the_reader_writes_equations(self):
        from bie.brain.ganit import readable
        self.assertEqual(readable(r"\bar{\nu}=109,677\left(\frac{1}{2^{2}}-\frac{1}{n^{2}}\right)\mathrm{cm}^{-1}"),
                         "ν = 109,677(1/2²-1/n²)cm⁻¹")
        self.assertEqual(readable(r"v=\sqrt{2gh}"), "v = √(2gh)")
        self.assertEqual(readable(r"\Delta G=\Delta H-T\Delta S"), "∆G = ∆H-T∆S")
        self.assertEqual(readable(r"K_{c}=\frac{[\mathrm{C}]^{c}}{[\mathrm{A}]^{a}}"), "K_c = ([C]^c)/([A]ᵃ)")


class PrintersCuts(unittest.TestCase):
    """A word the printer cut at a line's end (15 December 2026): Biology 4's Table 4.2 read "Organi-sation",
    "Coelo-mate", "Platyhelm-inthes"; the book itself tells a cut from a real hyphen."""

    WORDS = reading.book_words(["Level of organisation is the first criterion.", "Platyhelminthes are flat worms.",
                                "An organ-system grade.", "free-living forms and freeliving ones"])

    def test_a_cut_word_the_book_prints_whole_loses_its_hyphen(self):
        self.assertEqual(reading.mend_cut("Level of Organi-", "sation", self.WORDS), "Level of Organisation")
        self.assertEqual(reading._cell_text(["Platyhelm-", "inthes"], self.WORDS), "Platyhelminthes")

    def test_a_real_hyphen_stays(self):
        self.assertEqual(reading.mend_cut("Organ-", "system", self.WORDS), "Organ-system")      # never "organsystem"
        self.assertEqual(reading.mend_cut("free-", "living", self.WORDS), "free-living")       # printed so mid-line
        self.assertEqual(reading.mend_cut("cu-", "ticle", self.WORDS), "cu-ticle")             # not elsewhere: unsure, kept
        self.assertEqual(reading._cell_text(["Organi-", "sation"]), "Organi-sation")           # no book words: as before

    def test_the_writers_book_lines_lose_the_cut_too(self):
        from types import SimpleNamespace as NS
        from bie.brain import studio
        page = NS(number=1, blocks=[NS(id="p0001-b0001", text="Bacteria are chemosyn-", kind="text"),
                                    NS(id="p0001-b0002", text="thetic autotrophs, as chemosynthetic bacteria are.", kind="text")],
                  absorbed={}, printed=None)
        lines = studio.book_lines([page], ["p0001-b0001", "p0001-b0002"])
        self.assertIn("Bacteria are chemosynthetic autotrophs", " ".join(l["text"] for l in lines))


class UnruledTables(unittest.TestCase):
    """A table printed without rules (15 December 2026): Chemistry 5's Table 5.3(a) read "435.8 414 389 464 569 293 |
    318 339 431 368 297 | H"; its columns are the white bands every row of the block shares."""

    XS = [100, 126, 152, 178]

    def rows(self, values, kind="table"):
        text = [(60, 740, 10.5, "Table 5.3(a) some mean single bond enthalpies")]
        text += [(x, 720, 9, h) for x, h in zip(self.XS, ["H", "C", "N", "O"])]
        for k, (vals, label) in enumerate(values):
            text += [(x, 706 - 14 * k, 9, v) for x, v in zip(self.XS, vals) if v] + [(230, 706 - 14 * k, 9, label)]
        return [b.text for b in blocks_of(make_pdf([{"text": text}]))[0].blocks if kind is None or b.kind == kind]

    def test_each_number_stands_in_its_column(self):
        self.assertEqual(self.rows([(["436", "414", "389", "464"], "H"), (["", "347", "293", "351"], "C"),
                                    (["", "", "159", "201"], "N")]),
                         ["436 | 414 | 389 | 464 | H", "| 347 | 293 | 351 | C", "|  | 159 | 201 | N"])

    def test_two_rows_keep_their_parts(self):
        texts = self.rows([(["436", "414", "389", "464"], "H"), (["", "347", "293", "351"], "C")], kind=None)
        self.assertFalse(any("436 | 414" in t or "| 347 | 293" in t for t in texts), texts)   # too few rows to trust

    def test_the_white_bands_are_shared_by_every_row(self):
        mk = lambda x0, x1: reading.Glyph("8", x0, x1, 0, 9, 9)
        self.assertEqual(reading.river_cells([[mk(0, 5), mk(10, 15)], [mk(0, 5), mk(10, 15)]]), [["8", "8"], ["8", "8"]])
        self.assertEqual(reading.river_cells([[mk(0, 5), mk(10, 15)], [mk(0, 12)]]), [])     # the second row fills the band


class Bold(unittest.TestCase):
    """The words NCERT prints in bold inside its text are the chapter's key terms (16 December 2026): kept with their
    block for the script writer, who teaches every one of its heading's."""

    @staticmethod
    def _page(lines, size=10.5, top=700, step=14):
        return [{"text": [(72, top - k * step, size, line) for k, line in enumerate(lines)]}]

    def _bold(self, lines):
        page = blocks_of(make_pdf(self._page(lines)))[0]
        return [term for _, term in page.bold], {b.id for b in page.blocks}, page

    def test_a_bold_word_in_a_line_is_a_key_term(self):
        # Biology 5: "The primary root and its branches form the **tap root system**"
        terms, ids, page = self._bold(["The primary root and its branches form the **tap root system** as seen in",
                                       "the mustard plant. In monocots the roots are fine and many.",
                                       "Each of them is a **fibrous root** and they arise from the stem."])
        self.assertEqual(terms, ["tap root system", "fibrous root"])
        self.assertTrue(all(bid in ids for bid, _ in page.bold))
        self.assertIn("2 words printed in bold kept as the page's key terms", page.reading)

    def test_a_term_the_line_cuts_is_joined_with_the_next_lines_start(self):
        # Biology 5: "region of meristematic" at a line's end, "activity" at the next line's start
        terms, _, _ = self._bold(["A few millimetres above the root cap is the **region of meristematic**",
                                  "**activity**. The cells of this region are very small and thin walled.",
                                  "They divide repeatedly and make the root grow longer each day."])
        self.assertEqual(terms, ["region of meristematic activity"])

    def test_a_bold_list_is_a_list_of_terms(self):
        terms, _, _ = self._bold(["The primary roots give lateral roots of higher orders called **secondary, tertiary**,",
                                  "etc. roots that make the whole root system of the plant.",
                                  "The flower may be **trimerous, tetramerous** or more in number."])
        self.assertEqual(terms, ["secondary", "tertiary", "trimerous", "tetramerous"])

    def test_a_bracket_the_bold_opens_is_closed(self):
        terms, _, _ = self._bold(["They form two discrete light harvesting **complexes (LHC**) within the",
                                  "membrane of the thylakoid, where the pigments sit in rows."])
        self.assertEqual(terms, ["complexes (LHC)"])

    def test_headings_labels_and_bold_sentences_are_no_terms(self):
        terms, _, _ = self._bold(["**5.3.3 Compound leaves**",
                                  "**Example 2.1** A car moves along a straight line for some time in town.",
                                  "**1. Carboxylation** is the fixation of carbon dioxide into a stable acid.",
                                  "**FIRST METHOD** We use the equations of motion for the whole path.",
                                  "Plants that grow in water have no **xylem** in their leaves at all.",
                                  "For the graph shown here **the meaning of the limiting process**",
                                  "**becomes clear when the time interval is made very small**",
                                  "and the velocity is read off at once from the table."])
        self.assertEqual(terms, ["xylem"])

    def test_a_page_without_bold_has_none(self):
        terms, _, page = self._bold(PARAGRAPH)
        self.assertEqual(terms, [])
        self.assertFalse(any("bold" in note for note in page.reading))
