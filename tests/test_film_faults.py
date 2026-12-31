"""The galti-suchi's detectors, by the promise each fault breaks (padav 1 of design v2; Navin, 4 December 2026, 13:28:
"Haan, shuru karo"; 14:23: "in galtiyo ka type jaanke ... nayi galtiyan kya ho sakti hai"; 14:33: "suchi bhi asli kaam
hai par jaati pehchanke broader level par implement karna").

A fault is a broken promise of the film. Each detector checks one promise, so it catches the fault in a new scene, story
or subject too. Each is tested three ways:
- on what was recorded from the faulty film (boxes, crops and forms from ``tools/film_look.py`` and the films' own
  forms, kept in ``tests/fixtures/film_faults/``): it must name the fault;
- on the golden film of 11.6.3a (its form in ``bie/brain/namuna_film/11.6.3a/film.json``, and what ``film_look``
  recorded on its built page): it must stay silent;
- on made-up cases, including faults from other subjects that no film has shown yet (a chemistry equation that does
  not balance, a place name in geography riding a moving storm).
The films' records are evidence of the faults; none goes into ``tests/fixtures/passed_outputs/``.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import film_faults  # noqa: E402

FIX = ROOT / "tests" / "fixtures" / "film_faults"
GOLDEN = ROOT / "bie" / "brain" / "namuna_film" / "11.6.3a" / "film.json"


def recorded(name: str) -> dict:
    if name.endswith(".gz"):
        import gzip
        return json.loads(gzip.decompress((FIX / name).read_bytes()).decode("utf-8"))
    return json.loads((FIX / name).read_text(encoding="utf-8"))


def unrolled(runs: list) -> list:
    """A recorded line's steps, stored as [count, what was seen] runs."""
    return [seen for count, seen in runs for _ in range(count)]


class OneThingOneIdentity(unittest.TestCase):
    """Promise 1. Codex test 1 of 11.6.3c, line 40: as the boat crossed, the passenger stayed on the water; Codex test
    2, lines 40-41: the boat went back to the jetty on its own while the next line pointed at where it had left."""

    def track(self, before, after, op=1.0):
        home = [100, 100, 80, 60]
        return [(before, [0, 0, 1280, 720], [["boat", 1.0, home, home]], "S"),
                (after, [0, 0, 1280, 720], [["boat", op, [400, 100, 80, 60], home]], "S")]

    def test_a_place_that_still_shows_the_part_is_a_copy(self):
        from PIL import Image
        frame = Image.new("RGB", (640, 360), (40, 90, 120))
        frame.paste((180, 120, 60), (100, 100, 180, 160))
        self.assertEqual([x[0] for x in film_faults.copies_left(self.track(frame, frame.copy()))], ["boat"])

    def test_an_emptied_place_is_not(self):
        from PIL import Image
        before = Image.new("RGB", (640, 360), (40, 90, 120))
        before.paste((180, 120, 60), (100, 100, 180, 160))
        after = Image.new("RGB", (640, 360), (40, 90, 120))
        self.assertEqual(film_faults.copies_left(self.track(before, after)), [])

    def test_orange_on_pink_is_a_change_though_its_grey_is_the_same(self):
        from PIL import Image
        before = Image.new("RGB", (64, 32), (230, 150, 150))         # a pink membrane
        before.paste((235, 150, 40), (16, 8, 48, 24))                 # an orange molecule of about the same grey
        after = Image.new("RGB", (64, 32), (230, 150, 150))
        self.assertGreater(film_faults.copy_diff(before, after), film_faults.COPY_DIFF)

    def test_a_part_never_seen_at_home_in_this_shot_is_not_judged(self):
        from PIL import Image
        frame = Image.new("RGB", (640, 360), (40, 90, 120))
        self.assertEqual(film_faults.copies_left(self.track(frame, frame)[1:]), [])
        other_shot = self.track(frame, frame)
        other_shot[1] = other_shot[1][:3] + ("T",)
        self.assertEqual(film_faults.copies_left(other_shot), [])

    def test_the_recorded_crops(self):
        from PIL import Image
        for case in recorded("copies.json")["cases"]:
            diff = film_faults.copy_diff(Image.open(FIX / case["before"]), Image.open(FIX / case["after"]))
            if case["copy"]:
                self.assertLess(diff, film_faults.COPY_DIFF, case["note"])
            else:
                self.assertGreater(diff, film_faults.COPY_DIFF, case["note"])

    def test_a_carrier_gone_back_while_the_next_line_points_at_its_drop(self):
        found = film_faults.carrier_snaps(recorded("carrier_codex_test2_N1.json"))
        self.assertEqual(len(found), 1)
        self.assertIn("naav carries the dot", found[0])
        self.assertIn("Sawaari", found[0])
        self.assertIn("act go toward", found[0])                     # what the maker can do today

    def test_a_rider_that_goes_on_from_its_drop_is_not(self):
        # film A of 11.6.3c: PQ lets the electron go; the next line takes the electron on to Cytochrome B6f
        form = {"shots": [{"id": "P1", "sentences": [
            {"roman": "a", "moves": [{"what": "e-", "points": [[30, 40], [39.5, 57.5]], "by": "pq", "count": 1}]},
            {"roman": "b", "moves": [{"what": "e-", "points": [[39.5, 57.5], [66, 58]], "count": 1}],
             "pins": [{"label": "Cytochrome B6f", "x": 66, "y": 50}]}]}]}
        self.assertEqual(film_faults.carrier_snaps(form), [])

    def test_a_look_in_another_shot_is_not(self):
        form = {"shots": [
            {"id": "A", "sentences": [{"roman": "a", "moves": [{"what": "dot", "points": [[10, 10], [70, 60]],
                                                                "by": "naav", "count": 1}]}]},
            {"id": "B", "sentences": [{"roman": "b", "pins": [{"label": "x", "x": 70, "y": 60}]}]}]}
        self.assertEqual(film_faults.carrier_snaps(form), [])

    def test_the_golden_form_keeps_the_promise(self):
        self.assertEqual(film_faults.carrier_snaps(json.loads(GOLDEN.read_text(encoding="utf-8"))), [])


class TheCountingRule(unittest.TestCase):
    """Promise 2. Film A of 11.6.3c (job cf3r), line 7, wrote "H₂O → ½O₂ + H⁺" on the screen: found by this check the
    day it was written (4 December 2026); no one had seen it."""

    def test_the_faulty_line_is_named(self):
        found = film_faults.equation_faults(recorded("equation_filmA_line7.json"))
        self.assertEqual(len(found), 1)
        self.assertIn("H fewer on the right", found[0])
        self.assertIn("charge +0 on the left, +1 on the right", found[0])

    def test_the_books_equations_balance(self):
        for text in ("6CO₂ + 12H₂O → C₆H₁₂O₆ + 6H₂O + 6O₂", "CO₂ + H₂O → [CH₂O] + O₂", r"\ce{2H2O -> O2 + 4H+ + 4e-}",
                     r"\ce{H2O -> 1/2 O2 + 2H+ + 2e-}", r"\ce{NADP+ + H+ + 2e- -> NADPH}", r"\ce{PQ + 2e- + 2H+ -> PQH2}",
                     "ADP + Pi → ATP", "O + O → O₂", "2H₂A + CO₂ —Light→ 2A + CH₂O + H₂O"):
            self.assertEqual(film_faults.unbalanced(text), "", text)

    def test_other_subjects_faults_that_no_film_has_shown_yet(self):
        self.assertIn("O fewer", film_faults.unbalanced("2H₂ + O₂ → H₂O"))                     # chemistry
        self.assertIn("charge", film_faults.unbalanced("Fe → Fe²⁺ + e⁻"))                      # an ion's charge
        self.assertIn("Cl", film_faults.unbalanced("Na + Cl₂ → NaCl"))
        self.assertEqual(film_faults.unbalanced("2Na + Cl₂ → 2NaCl"), "")

    def test_words_and_unknown_names_are_not_judged(self):
        for text in ("Diffusion = zyada se kam", "Light → chemical energy", "RuBP + CO₂ → 2 PGA"):
            self.assertEqual(film_faults.unbalanced(text), "", text)

    def test_the_golden_and_the_codex_forms_keep_the_promise(self):
        self.assertEqual(film_faults.equation_faults(json.loads(GOLDEN.read_text(encoding="utf-8"))), [])


class NamesRightAndReadable(unittest.TestCase):
    """Promise 4. Codex test 1, line 19: the NADPH formula lay on "Plastoquinone"; Codex test 2, lines 37-39: the place
    name "Inner side" sat on the electron and PQ as they arrived."""

    def test_two_words_that_cover_each_other_are_named(self):
        words = [["NADPH", 100, 100, 200, 40], ["Plastoquinone", 150, 110, 120, 30], ["Lumen", 600, 400, 80, 24]]
        self.assertEqual(film_faults.covering_words(words), [("NADPH", "Plastoquinone")])

    def test_words_that_only_touch_or_are_the_same_word_are_not(self):
        words = [["AB", 0, 0, 100, 20], ["BC", 95, 0, 100, 20], ["CD", 0, 300, 50, 20], ["CD", 5, 302, 50, 20]]
        self.assertEqual(film_faults.covering_words(words), [])

    def test_a_stroke_through_a_word_is_named_and_one_by_it_or_its_own_label_is_not(self):
        # b2 continued (11 December 2026, L30-L33): the band's arrow ran through its title
        words = [["Electrochemical Potential Gradient", 10, 110, 240, 24], ["disha", 400, 300, 50, 20],
                 ["FNR", 600, 200, 30, 16]]
        groups = ["patti28-m", "teer30", ""]
        through = [["teer30", [[96, 380], [96, 60]]]]                     # up through the title's middle
        self.assertEqual(film_faults.strokes_through_words(words, groups, through),
                         [("Electrochemical Potential Gradient", "teer30")])
        beside = [["teer30", [[270, 380], [270, 60]]]]                    # past its end
        self.assertEqual(film_faults.strokes_through_words(words, groups, beside), [])
        own = [["teer30", [[380, 310], [470, 310]]]]                      # through its own label "disha"
        self.assertEqual(film_faults.strokes_through_words(words, groups, own), [])
        edge = [["teer4", [[600, 198], [640, 198]]]]                      # along FNR's top edge only
        self.assertEqual(film_faults.strokes_through_words(words, groups, edge), [])

    def test_a_moving_thing_under_a_word_for_a_second(self):
        word = ["Lumen", 100, 100, 120, 30]
        under = [film_faults.hidden_movers([word], [[0, 115, 85, 60, 60]]) for _ in range(12)]   # its middle in the word
        self.assertEqual(film_faults.hidden_long(under, 0.1), [("Lumen", 1.2)])
        passing = [film_faults.hidden_movers([word], [[0, 20 + 15 * i, 85, 60, 60]]) for i in range(12)]
        self.assertEqual(film_faults.hidden_long(passing, 0.1), [])

    def test_a_place_name_on_a_moving_thing(self):
        words = [["Inner side", 490, 421, 158, 39]]
        electron = [[14, 520, 360, 120, 120]]                        # its middle third lies on the words
        steps = [film_faults.place_on_movers(words, electron, []) for _ in range(15)]
        self.assertEqual(film_faults.hidden_long(steps, 0.1), [("Inner side", 1.5)])
        moved_pq = [["pq", 1, [480, 400, 400, 140], [380, 300, 400, 140]]]
        self.assertEqual(film_faults.place_on_movers(words, [], moved_pq), ["Inner side"])
        # a thing's own name on it is its label, not a place name
        self.assertEqual(film_faults.place_on_movers([["Plastoquinone", 490, 421, 158, 39]], electron, moved_pq), [])
        # geography: the name of a sea under a storm that crosses it (no film yet)
        self.assertEqual(film_faults.place_on_movers([["Arabian Sea", 100, 100, 200, 40]], [[3, 90, 60, 150, 150]], []),
                         ["Arabian Sea"])

    def test_the_recorded_faulty_lines(self):
        import film_look
        bad = recorded("words_codex.json")
        for case in bad["cases"]:
            steps = unrolled(case["steps"])
            if case["check"] == "covering":
                run, best = 0.0, 0.0
                for s in steps:
                    run = run + bad["step_s"] if film_faults.covering_words(s["words"]) else 0.0
                    best = max(best, run)
                self.assertGreaterEqual(best, film_look.COVER_S, case["note"])
            else:
                runs = [film_faults.place_on_movers(s["words"], s["movers"], s["parts"]) for s in steps]
                self.assertTrue(film_faults.hidden_long(runs, bad["step_s"]), case["note"])

    @staticmethod
    def drawn_word(ratio: float, light_ink: bool, height: int, ground=None, halo: int = 0):
        """A made-up word at a known WCAG ratio: thin strokes drawn four times larger and shrunk by area (anti-aliased
        edges, as a browser covers a letter's edge pixels), saved as film_look saves a frame (JPEG 85). ``ground``
        replaces the ground's colour; ``halo`` draws a black edge that many pixels wide round each stroke."""
        import io
        from PIL import Image, ImageDraw
        srgb = lambda lum: round(255 * (lum * 12.92 if lum <= 0.0031308 else 1.055 * lum ** (1 / 2.4) - 0.055))
        dim = srgb(1.05 / ratio - 0.05)
        back, ink = ((dim,) * 3, (255,) * 3) if light_ink else ((255,) * 3, (dim,) * 3)
        w = height * 4
        big = Image.new("RGB", (w * 4, height * 4 + 32), ground or back)
        pen = ImageDraw.Draw(big)
        stroke = max(4, height // 2)
        for e, colour in ((halo * 4, (0, 0, 0)), (0, ink)) if halo else ((0, ink),):
            for i in range(0, w * 4 - 40, height * 3):       # letters: two uprights and a bar, then a gap
                pen.rectangle([i + 16 - e, 16 - e, i + 16 + stroke + e, height * 4 + 16 + e], fill=colour)
                pen.rectangle([i + height * 2 - e, 16 - e, i + height * 2 + stroke + e, height * 4 + 16 + e], fill=colour)
                pen.rectangle([i + 16 - e, height * 2 - e, i + height * 2 + stroke + e, height * 2 + stroke + e],
                              fill=colour)
        small = big.resize((w, height + 8), Image.BOX)
        buf = io.BytesIO()
        small.save(buf, "JPEG", quality=85)
        return Image.open(io.BytesIO(buf.getvalue()))

    def test_how_well_a_word_stands_out_is_read_from_the_screen(self):
        for ratio in (2.0, 3.0, 4.5, 7.0, 12.0):
            for light in (True, False):
                for height in (18, 26, 44):
                    got = film_faults.word_contrast(self.drawn_word(ratio, light, height))
                    self.assertAlmostEqual(got / ratio, 1.0, delta=0.08, msg=f"{ratio} {light} {height}: {got}")
                    ink = (255,) * 3 if light else None           # the page's colour, where film_look gives it
                    got = film_faults.word_contrast(self.drawn_word(ratio, light, height), ink)
                    self.assertAlmostEqual(got / ratio, 1.0, delta=0.08, msg=f"{ratio} {light} {height}: {got}")
        from PIL import Image
        self.assertEqual(film_faults.word_contrast(Image.new("RGB", (60, 20), (200, 180, 40))), 1.0)
        self.assertEqual(film_faults.ink_colour("rgba(8, 26, 33, 0.9)"), (8, 26, 33))
        self.assertIsNone(film_faults.ink_colour("url(#g-1)"))
        self.assertIsNone(film_faults.word_contrast(Image.new("RGB", (3, 20))))

    def test_white_letters_on_a_yellow_picture_are_weak_unless_a_dark_edge_holds_them(self):
        # k18's lines 30-40 (16 December 2026): 'Lumen' and 'Paani' white on the yellow lumen read about 2:1 on the
        # frames; the same white words with a dark edge (paint-order stroke) on teal read well
        yellow = (232, 185, 72)
        bare = film_faults.word_contrast(self.drawn_word(2.0, True, 26, ground=yellow), "rgb(255, 255, 255)")
        edged = film_faults.word_contrast(self.drawn_word(2.0, True, 26, ground=yellow, halo=2), "rgb(255, 255, 255)")
        self.assertLess(bare, film_faults.WORD_CONTRAST)
        self.assertGreater(edged, film_faults.WORD_CONTRAST_GOOD)

    def test_the_recorded_words_of_a_passed_film(self):
        # k18 (passed, 10 December 2026), cut from its full-size frames by film_look on 16 December: L37's H+ counter,
        # pale gold letters (the page's rgb(232, 194, 106)) on the gold lumen for 2.5 s, reads about 2:1; L30's white
        # "Lumen" on the same gold, held by its dark shadow, about 4:1 (under the good bar, above the floor)
        from PIL import Image
        counter = film_faults.word_contrast(Image.open(FIX / "contrast_k18_L37_counter.png"), "rgb(232, 194, 106)")
        lumen = film_faults.word_contrast(Image.open(FIX / "contrast_k18_L30_lumen.png"), "rgb(255, 255, 255)")
        self.assertLess(counter, film_faults.WORD_CONTRAST)
        self.assertGreaterEqual(lumen, film_faults.WORD_CONTRAST)
        self.assertLess(lumen, film_faults.WORD_CONTRAST_GOOD)

    def test_a_word_is_judged_at_its_middle_not_while_it_fades(self):
        seen = [("Lumen", 1.2), ("Lumen", 2.4), ("Lumen", 2.5), ("Lumen", 2.5), ("Lumen", 1.4),       # fades in and out
                ("PROTONS", 1.1), ("PROTONS", 9.0), ("PROTONS", 9.1), ("PROTONS", 9.2), ("Paani", 4.0), ("Paani", 4.1),
                ("x", None), ("INTER", 1.0)]                         # k13's L12: caught once as a cut faded it
        self.assertEqual(film_faults.weak_words(seen), [("Lumen", 2.4), ("Paani", 4.1)])
        self.assertEqual(film_faults.contrast_box([100, 200, 60, 20], 1280, 720), (97, 197, 163, 223))
        self.assertEqual(film_faults.contrast_box([1270, 700, 60, 40], 1280, 720), (1264, 694, 1280, 720))
        self.assertIsNone(film_faults.contrast_box([1279, 100, 60, 20], 1280, 720))

    def test_the_golden_film_keeps_the_promise(self):
        import film_look
        good = recorded("words_golden.json.gz")
        for n, runs in good["lines"].items():
            steps = unrolled(runs)
            covering, best = {}, 0.0
            for s in steps:
                now = set(film_faults.covering_words(s["words"]))
                covering = {k: covering.get(k, 0.0) + good["step_s"] for k in now}
                best = max([best] + list(covering.values()))
            self.assertLess(best, film_look.COVER_S, f"golden line {n}: words cover each other")
            places = [film_faults.place_on_movers(s["words"], s["movers"], s["parts"]) for s in steps]
            self.assertEqual(film_faults.hidden_long(places, good["step_s"]), [], f"golden line {n}")
            hidden = [film_faults.hidden_movers(s["words"], s["movers"]) for s in steps]
            self.assertEqual(film_faults.hidden_long(hidden, good["step_s"]), [], f"golden line {n}")


class SaidIsShown(unittest.TestCase):
    """Promise 5: a line whose form moves something while the screen hardly changes did not show the move."""

    def test_a_line_that_moves_in_the_form_but_not_on_the_screen_is_named(self):
        form = {"shots": [{"id": "S", "sentences": [
            {"roman": "a", "acts": [{"part": "boat", "do": "go", "toward": [80, 60]}]},
            {"roman": "b", "pins": [{"label": "x", "x": 1, "y": 1}]},
            {"roman": "c", "acts": [{"part": "boat", "do": "glow"}]}]}]}
        lines = [{"n": 1, "shot": "S", "moving": 0, "still": 4.0}, {"n": 2, "shot": "S", "moving": 0, "still": 5.0},
                 {"n": 3, "shot": "S", "moving": 0, "still": 5.0}]
        found = film_faults.moves_unseen(form, lines)
        self.assertEqual(len(found), 1)                              # a pin line may stand still; a glow is a glow
        self.assertTrue(found[0].startswith("line 1 (S)"))
        # the golden's line 35: the ball tries and comes back in 1 s of a 10 s line (10 % of its frames moved)
        self.assertEqual(film_faults.moves_unseen(form, [{"n": 1, "shot": "S", "moving": 10, "still": 9.5}]), [])

    def test_a_line_that_moves_is_not(self):
        form = {"shots": [{"id": "S", "sentences": [{"roman": "a", "moves": [{"what": "e-", "points": [[1, 1], [9, 9]]}]}]}]}
        self.assertEqual(film_faults.moves_unseen(form, [{"n": 1, "shot": "S", "moving": 60, "still": 0.5}]), [])


class TheChecksRunWhereFilmsAreMade(unittest.TestCase):
    def test_film_look_records_what_the_checks_need_and_reports_them(self):
        import film_look
        for hook in ("#stage .pin", "g.skformula", "[data-mol]", "a.kind !== 'move'", "querySelector('.pb')", "o >= .5",
                     "wordl.push("):
            self.assertIn(hook, film_look.SEE_JS)
        self.assertIn("see: (", film_look.STEP_JS)
        source = (ROOT / "tools" / "film_look.py").read_text(encoding="utf-8")
        for name in ("covering_words", "hidden_movers", "place_on_movers", "hidden_long", "copies_left", "moves_unseen",
                     "contrast_box", "word_contrast", "weak_words"):
            self.assertIn(f"film_faults.{name}", source)
        player = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for hook in ("let parts={}", "actors.push({kind:'move'", ".part .pb{position:absolute}", "outer.dataset.mol=name",
                     "P.el.style.transform"):
            self.assertIn(hook, player)                                  # what SEE_JS relies on

    def test_a_weak_word_stops_the_film_and_the_players_counts_stand_on_a_card(self):
        # Navin's card, 16 December 2026: "Pehle ginti theek, phir rokne wali galti"
        source = (ROOT / "tools" / "film_look.py").read_text(encoding="utf-8")
        self.assertIn('problems.append(f"line {line[\'n\']} ({line[\'shot\']}): words that stand out too little', source)
        self.assertNotIn("advice", source)
        player = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertEqual(player.count(",.9,'gold cnt')"), 2)                    # both kinds of count
        self.assertIn(".bigw.cnt{background:rgba(8,26,33,.86)", player)

    def test_film_check_runs_the_form_checks(self):
        import film_check
        source = (ROOT / "tools" / "film_check.py").read_text(encoding="utf-8")
        self.assertIn("film_faults.carrier_snaps(film)", source)
        self.assertIn("film_faults.equation_faults(film)", source)
        self.assertTrue(callable(film_check.check))


class WhatTheEnginesStillOwe(unittest.TestCase):
    """The checks name these faults today; the engines of design v2 are to make them impossible. Each test fails until
    its engine exists (then it passes, and its marker comes off)."""

    @unittest.expectedFailure
    def test_a_carrier_can_stay_where_it_left_its_rider(self):
        # world state engine: a thing stays where the story left it unless an act moves it
        self.assertIn("ac.stay", (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8"))

    @unittest.expectedFailure
    def test_the_build_checks_the_plate_under_every_moving_part(self):
        # picture factory: a plate not filled under a part that moves is found when the film is built, not watched
        self.assertIn("plate_left", (ROOT / "tools" / "film_build.py").read_text(encoding="utf-8"))


class EveryScreen(unittest.TestCase):
    """Navin, 9 December 2026: the film must read on every screen a child may use, a phone held upright included."""

    def test_the_water_navin_called_small_is_small_on_a_phone_held_upright_and_fine_turned_sideways(self):
        self.assertAlmostEqual(film_faults.arcmin(40, "phone_upright"), 24.3, delta=0.3)     # demo v2, line 30
        self.assertLess(film_faults.arcmin(40, "phone_upright"), film_faults.THING_ARCMIN)
        self.assertGreater(film_faults.arcmin(40, "phone_sideways"), film_faults.THING_ARCMIN)
        smallest = min(film_faults.SCREENS, key=lambda s: film_faults.arcmin(100, s))
        self.assertEqual(smallest, "phone_upright")

    def test_a_line_is_measured_by_its_largest_thing_and_its_smallest_word_that_stays(self):
        steps = [{"things": [[0, 0, 30, 30], [0, 0, 60, 50]], "words": [["PS II", 0, 0, 70, 40], ["x", 0, 0, 9, 9]]},
                 {"things": [[0, 0, 70, 70]], "words": [["PS II", 0, 0, 70, 41]]},
                 {"things": [], "words": [["lumen ki taraf", 0, 0, 120, 30], ["PS II", 0, 0, 70, 40]]},
                 {"things": [[0, 0, 40, 40]], "words": [["lumen ki taraf", 0, 0, 120, 31]]}]
        got = film_faults.screen_sizes(steps)
        self.assertEqual(got["thing_px"], 60)                     # the middle of 40, 60, 70
        self.assertEqual(got["word_px"], 31)                      # "x" was seen once and is not judged
        self.assertEqual(set(got["screens"]), set(film_faults.SCREENS))
        small = film_faults.too_small(got)
        self.assertNotIn(("phone_upright", "word"), {(s, w) for s, w, _ in small})      # the upright page's own larger letters
        self.assertIn(("phone_upright", "thing"), {(s, w) for s, w, _ in small})        # a thing is not larger there
        self.assertNotIn("laptop", {s for s, _, _ in small})
        tiny = film_faults.screen_sizes([{"things": [], "words": [["PS II", 0, 0, 40, 18]]}] * 2)
        self.assertIn(("phone_upright", "word"), {(s, w) for s, w, _ in film_faults.too_small(tiny)})

    def test_the_frame_is_the_films_stage_not_the_page(self):
        steps = [{"things": [[0, 0, 40, 40]], "words": [], "stage": [100, 41, 1080, 607]}]
        got = film_faults.screen_sizes(steps)
        self.assertEqual(got["frame_px"], 1080)
        self.assertAlmostEqual(got["screens"]["phone_upright"]["thing"], film_faults.arcmin(40, "phone_upright", 1080), 1)
        self.assertGreater(got["screens"]["phone_upright"]["thing"], film_faults.arcmin(40, "phone_upright"))

    def test_a_line_with_nothing_moving_has_no_thing_to_judge(self):
        got = film_faults.screen_sizes([{"things": [], "words": []}])
        self.assertIsNone(got["thing_px"])
        self.assertEqual(film_faults.too_small(got), [])


    def test_what_a_line_tells_of_is_in_the_picture_and_named(self):
        """31 December 2026: "the electron of PS II goes on" was said over a picture in which PS II had no name, and P700 over a PS I without its head; Claude's eyes found both with the sound off, and no list had them."""
        at = lambda f, *kaun: {"f": f, "a": 10.0, "kaun": [list(k) for k in kaun]}
        good = [at(10.2, ("f1", "PS I", 0.2, 0, 90, 90)), at(11.7, ("f1", "PS I", 0.97, 1, 300, 400))]
        self.assertEqual(film_faults.told_unseen(good), [])                              # on its way in the first second and a half nothing is judged
        self.assertEqual(film_faults.told_unseen([at(10.2, ("f1", "PS I", 0.2, 0, 90, 90))]), [])      # told of in passing
        bad = [at(12.0, ("f1", "PS II", 0.9, 0, 300, 400), ("@p", "P700", 1.0, 1, 40, 40), ("@p", "P700", 0.55, 1, 300, 500, "ghar"), ("f2", "Cytochrome", 0.4, 1, 200, 300))]
        self.assertEqual(film_faults.told_unseen(bad + bad), ["'PS II' is told of, and its name stands nowhere in the picture", "'P700' is told of, and the part it lies in is cut off: 55% of it is seen",
                                                              "'Cytochrome' is told of, and it is not in the picture: 40% of it is seen"])

        way = [at(12.0, ("@b", "Beech ki seat", 1.0, 0, 50, 50), ("f1", "PS I", 1.0, 0, 300, 400))]      # only what the voice says has to bear its name; and "PS II" is not "PS I"
        self.assertEqual(film_faults.told_unseen(way, "PS II ka electron agle molecule par jaata hai."), [])
        self.assertEqual(film_faults.told_unseen(way, "Ab PS I ko dekho."), ["'PS I' is told of, and its name stands nowhere in the picture"])

    def test_a_name_that_is_gone_before_it_can_be_read(self):
        """"Achanak H₂O aata hai aur gaayab ho jaata hai" (Navin, 31 December 2026, on 11.7.2 b without its sound)."""
        naam = [["Lactose"]] * 10 + [["Lactose", "H₂O"]] * 6 + [["Galactose"]] * 12
        self.assertEqual(film_faults.jhalak(naam, .1), [("H₂O", 0.6, 10)])
        self.assertEqual(film_faults.jhalak([["Lactose"]] * 10 + [["Lactose", "H₂O"]] * 14 + [["Galactose"]] * 12, .1), [])
        self.assertEqual(film_faults.jhalak([None] * 4 + [["A"]] * 3 + [["B"]] * 12 + [["C"]] * 3 + [None] * 5, .1), [])      # the shot itself cuts them off
        self.assertEqual(film_faults.jhalak([["x"]] * 5 + [["1 × CO₂"]] * 4 + [["2 × CO₂"]] * 4 + [["3 × CO₂"]] * 4 + [["x"]] * 9, .1), [])      # it counts on: one name
        self.assertEqual(film_faults.jhalak([["x"]] * 5 + [["A"]] * 6 + [[]] + [["A"]] * 6 + [["x"]] * 9, .1), [])      # covered for a step by another, it has not gone
        self.assertEqual(film_faults.jhalak([["x"]] * 5 + [["P700"]] * 4 + [["P700*"]] * 4 + [["P700⁺"]] * 4 + [["P700"]] * 4 + [["x"]] * 9, .1), [])      # the same thing in another state: its name has stood all the while
        self.assertEqual(film_faults.jhalak([], .1), [])

    def test_a_told_world_is_measured_for_a_small_screen_too(self):
        """What is drawn on a canvas had no size: on the thirty lines of film 11.6 V2 "is it large enough on a phone" was asked of nothing."""
        steps = [{"words": [], "gawah": {"cheez": [[1.0, 30, 30], [0.2, 90, 90]], "akshar": 20}}] * 5
        got = film_faults.screen_sizes(steps)
        self.assertEqual((got["thing_px"], got["word_px"]), (30, 20))                    # what is hardly in the picture is not the line's thing
        plain = film_faults.screen_sizes([{"words": [], "things": [[0, 0, 30, 30]]}] * 5)
        self.assertAlmostEqual(got["screens"]["phone_upright"]["thing"] / plain["screens"]["phone_upright"]["thing"], 1.7, places=1)      # its close view, under the picture, goes with what is told of
        self.assertEqual(got["screens"]["phone_sideways"]["thing"], plain["screens"]["phone_sideways"]["thing"])
    def test_film_look_measures_the_body_of_each_thing_and_reports_the_upright_phone(self):
        import film_look
        for hook in ("things.push", "a.kind === 'react'", 'circle[fill^="url(#e-"]', "closest('.mtag')",
                     "getElementById('stage')"):
            self.assertIn(hook, film_look.SEE_JS)
        source = (ROOT / "tools" / "film_look.py").read_text(encoding="utf-8")
        for name in ("film_faults.screen_sizes", "film_faults.too_small", '"screens":'):
            self.assertIn(name, source)
        player = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for hook in ("actors.push({kind:'react',at,ins,outs", "fill:'url(#e-'+q[1]+')'", "class:'mtag'"):
            self.assertIn(hook, player)                                  # what the measure relies on


class ThePhoneHeldUpright(unittest.TestCase):
    """Every screen, kadam 2 (9 December 2026): tall.html plays the film twice for a phone held upright."""

    def test_the_tall_page_shows_the_film_page_whole_above_and_close_below(self):
        from bie.brain import studio_film
        page = studio_film.tall_html("film 1.html", "ATP <banna>")
        self.assertIn('src="film%201.html?view=whole#cinema"', page)
        self.assertIn('src="film%201.html?view=close#cinema"', page)
        self.assertIn("<title>ATP &lt;banna&gt;</title>", page)
        for hook in ("send(C, {bie: 'shot'", "send(C, {bie: 'line'", "send(W, {bie: 'mark'",
                     "window.BIEFilm = {events, play:", "ready: () => ready.size === 2", "e.t = (e.t || 0) + off"):
            self.assertIn(hook, page)

    def test_the_player_has_a_whole_and_a_close_view(self):
        player = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for hook in ("const VIEW_MODE=", "if(VIEW_MODE==='whole'&&s>.999&&s<=CAM_MAX+1e-6)s=1;",
                     "function speak(t){if(VIEW_MODE==='close')return;", "function closeFollow(t,k)",
                     "const CLOSE_MIN=1.7,CLOSE_MAX=2.8;", "function lookMark(b)", "tallSay({bie:'event',e});",
                     "dreamLine(t,now);tallLine(t,k);", "JSON.parse(JSON.stringify(window.BIEFilm.state()))"):
            self.assertIn(hook, player)

    def test_the_tall_page_is_built_recorded_and_published_with_the_film(self):
        import film_watch
        self.assertEqual((film_watch.TALL["width"], film_watch.TALL["height"]), (720, 1280))
        watch = (ROOT / "tools" / "film_watch.py").read_text(encoding="utf-8")
        for hook in ('"--tall"', 'record(a.page, a.out, tall=tall)', 'f"film{end}.mp4"', '"#autoplay"',
                     '"view": dict(view)', 'view=rec.get("view")'):
            self.assertIn(hook, watch)
        self.assertIn('studio_film.tall_html(page_path.name', (ROOT / "tools" / "film_build.py").read_text(encoding="utf-8"))
        stage = (ROOT / "tools" / "vm_claude_film.py").read_text(encoding="utf-8")
        for hook in ('out / "tall.html"', '"--tall"], check=False', '("film.mp4", "film-tall.mp4")'):
            self.assertIn(hook, stage)
        self.assertIn('if getattr(args, "tall", False) and page.with_name("tall.html").is_file():', stage)
        import codex_vm
        base = {"job": "bie.vm-job/1", "section": "studio", "stage": "film", "maker": "claude", "id": "tall-check", "videos": "h11-6-3b",
                "from_run": "https://raw.githubusercontent.com/a/b/c", "chapter_map": "https://raw.githubusercontent.com/a/b/c",
                "course": "c", "language": "Hinglish", "max_inr": 1}
        self.assertTrue(codex_vm.validate(dict(base, mp4=True, tall=True))["tall"])
        with self.assertRaises(codex_vm.JobError):
            codex_vm.validate(dict(base, tall=True))                          # the 9:16 MP4 only with the MP4


if __name__ == "__main__":
    unittest.main()
