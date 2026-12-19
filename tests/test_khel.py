"""Part 6, step 5: the section's revision game (bie.khel/1), its checks and its page (Navin, 12 December 2026)."""
import copy
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import khel  # noqa: E402

DEMO = ROOT / "tests" / "fixtures" / "khel" / "demo-11.6"

# a few of the book's lines as pdftotext prints them: a figure's labels in the middle of a sentence, a word broken at
# the line's end, the book's own misprint ("accepter")
BOOK = """The electrons are not used up                            e- acceptor         NADPH
                                                         -
                                                 Light e acceptor
as they pass through the electron transport                        ADP+iP    ATP              NADP +
chain, but are passed on to the pigments of
photosystem PS I. Simultaneously, electrons                         Electron
in the reaction centre of PS I are also excited                    transport
when they receive red light of wavelength 700
nm and are transferred to another accepter
molecule that has a greater redox potential.
The splitting of water is associated with the PS II; water is split into 2H+, [O] and electrons.
The break down of the gradient provides enough energy to cause a conformational change in the CF1 particle of the
ATP synthase, which makes the enzyme catalyse the synthesis of several molecules of energy-
packed ATP."""


def demo():
    return json.loads((DEMO / "khel.json").read_text(encoding="utf-8"))


class BookLines(unittest.TestCase):
    def test_the_books_words_through_labels_breaks_and_misprints(self):
        self.assertTrue(khel.in_book("The electrons are not used up as they pass through the electron transport chain, "
                                     "but are passed on to the pigments of photosystem PS I.", BOOK))
        self.assertTrue(khel.in_book("… electrons in the reaction centre of PS I are also excited when they receive red light "
                                     "of wavelength 700 nm and are transferred to another acceptor molecule", BOOK))
        self.assertTrue(khel.in_book("… a conformational change in the CF1 particle of the ATP synthase, which makes the "
                                     "enzyme catalyse the synthesis of several molecules of energy-packed ATP.", BOOK))
        # an elision mark leaves words out; the parts must still come in the book's order
        self.assertTrue(khel.in_book("The splitting of water … into 2H⁺, [O] and electrons.", BOOK))
        self.assertFalse(khel.in_book("into 2H⁺, [O] and electrons … The splitting of water", BOOK))

    def test_one_changed_word_is_not_the_book(self):
        self.assertFalse(khel.in_book("The splitting of water is associated with the PS I", BOOK))
        self.assertFalse(khel.in_book("electrons in the reaction centre of PS I are also excited when they receive red light "
                                      "of wavelength 680 nm", BOOK))
        self.assertFalse(khel.in_book("", BOOK))


class TheDemoForm(unittest.TestCase):
    def test_claudes_demo_has_no_problems(self):
        self.assertEqual(khel.problems(demo()), [])

    def test_it_is_labelled_as_a_demo(self):
        f = demo()
        self.assertIn("not BIE output", f["made_by"])
        self.assertIn("not BIE output", f["title_card"]["kicker"])

    def test_every_book_line_carries_the_book_and_every_question_a_hint(self):
        f = demo()
        books = [k for k, L in f["lines"].items() if L.get("book")]
        self.assertGreaterEqual(len(books), 16)
        for b in f["beats"]:
            if b.get("ask") and b["ask"] != "predict":
                self.assertTrue(b.get("hint"), b.get("key"))


class Problems(unittest.TestCase):
    def test_a_book_line_that_is_not_the_books_words(self):
        f = demo()
        f["lines"]["b_split"]["en"] = "The splitting of water is associated with the PS I."
        self.assertTrue(any("b_split" in p and "not the book" in p for p in khel.problems(f, BOOK)))

    def test_a_wrong_thing_needs_its_own_reason(self):
        f = demo()
        beat = next(b for b in f["beats"] if b.get("key") == "refill")
        del beat["wrong"]["co2"]
        self.assertTrue(any("'co2' needs its own reason" in p for p in khel.problems(f)))

    def test_a_wrong_option_needs_its_own_reason(self):
        f = demo()
        beat = next(b for b in f["beats"] if b.get("key") == "why1")
        del beat["options"][1]["x"]
        self.assertTrue(any("needs its own reason (x)" in p for p in khel.problems(f)))

    def test_wrong_options_never_share_one_reason(self):
        # Navin's blind A/B (13 December 2026): one "Not quite. One more try." for every wrong option teaches nothing
        f = demo()
        beat = next(b for b in f["beats"] if b.get("key") == "why1")
        wrong = [o for o in beat["options"] if not o.get("ok")]
        wrong[1]["x"] = wrong[0]["x"]
        self.assertTrue(any("wrong options share one reason" in p for p in khel.problems(f)))

    def test_a_hint_is_not_a_wrong_answer_or_the_question_said_again(self):
        # the same A/B: help climbs; a hint that repeats the wrong answer's line, or the question, helps no further
        f = demo()
        beat = next(b for b in f["beats"] if b.get("key") == "arrow")
        beat["wrong"]["*"] = beat["hint"]
        self.assertTrue(any("(arrow): the hint" in p and "also a wrong answer's line" in p for p in khel.problems(f)))
        f = demo()
        beat = next(b for b in f["beats"] if b.get("key") == "side")
        f["lines"][beat["hint"]]["en"] = f["lines"][beat["q"]]["en"].upper()   # the same words, another line
        self.assertTrue(any("(side): the hint" in p and "the question said again" in p for p in khel.problems(f)))

    def test_a_book_card_is_shown_once_a_round(self):
        # job kh2 (13 December 2026): the same book card twice in round 2, found by the second AI reviewer
        f = demo()
        self.assertFalse(any("the same book card" in p for p in khel.problems(f)))
        first = next(b for b in f["beats"] if b.get("book") and not b.get("rounds"))
        f["beats"].append({"book": first["book"]})
        self.assertTrue(any("the same book card as beat" in p for p in khel.problems(f)))
        f = demo()
        first = next(b for b in f["beats"] if b.get("book") and not b.get("rounds"))
        rounds = [r["n"] for r in f["rounds"]]
        first["rounds"] = rounds[:1]
        f["beats"].append({"book": first["book"], "rounds": rounds[1:]})   # once in each round: fine
        self.assertFalse(any("the same book card" in p for p in khel.problems(f)))

    def test_a_question_or_hint_does_not_hand_over_the_answer(self):
        # Navin's card after the second AI review (13 December 2026): "Jawab na batana"
        self.assertFalse(any("hand over" in p or "must find" in p or "just said" in p for p in khel.problems(demo())))
        f = demo()   # kh3's "PS I needs its own light. Drag the sunlight to it."
        beat = next(b for b in f["beats"] if b.get("key") == "light2")
        f["lines"][beat["q"]]["en"] = "PS I needs its own light. Drag the sunlight to it."
        self.assertTrue(any("(light2): the question names the right place ['ps1'] and no wrong one" in p for p in khel.problems(f)))
        f["lines"][beat["q"]]["en"] = "PS I or PS II: which one needs the light now?"   # both named: still a question
        self.assertFalse(any("(light2): the question names" in p for p in khel.problems(f)))
        f = demo()   # a hint that says the right option's own words
        beat = next(b for b in f["beats"] if b.get("ask") == "choose" and b.get("hint"))
        right = next(o["t"] for o in beat["options"] if o.get("ok"))
        f["lines"][beat["hint"]]["en"] = "Think: " + right
        self.assertTrue(any(f"({beat['key']}): the hint already says the right option's own words" in p for p in khel.problems(f)))

    def test_only_the_right_option_may_not_repeat_the_questions_term(self):
        # GPT-6.3 Astra's review for Navin (15 December 2026): "Which enzyme fixes HCO₃⁻ onto PEP?" with "PEP
        # carboxylase" the only option saying PEP is answered from the words; the passed 11.8 game kept "PEP itself"
        import gzip
        form = json.loads(gzip.decompress((ROOT / "tests" / "fixtures" / "passed_outputs" / "khel" / "kh6-118.json.gz")
                                          .read_bytes()))["form"]
        beat = next(b for b in form["beats"] if b.get("key") == "enzyme")
        self.assertFalse(any("only the right option repeats" in p for p in khel.problems(form, voice_text=False)))
        beat["options"] = [o for o in beat["options"] if o["t"] != "PEP itself"] + [{"t": "Pyruvate kinase", "x": beat["options"][1]["x"] + " "}]
        self.assertTrue(any("(enzyme): only the right option repeats the question's 'PEP'" in p
                            for p in khel.problems(form, voice_text=False)))
        self.assertEqual(khel._lone_terms("Which pathway makes the sugar?", [{"t": "The Calvin cycle (C₃ pathway)", "ok": True},
                                                                              {"t": "Photorespiration"}], form), [])   # not a term

    def test_a_question_does_not_ask_what_was_just_said(self):
        # kh2: "Why did I have to stop?" right after the board said that no RuBP was left to hold CO₂
        f = demo()
        i, beat = next((i, b) for i, b in enumerate(f["beats"]) if b.get("ask") == "choose" and not b.get("rounds"))
        right = next(o["t"] for o in beat["options"] if o.get("ok"))
        f["lines"]["say_echo"] = {"who": f["lines"][beat["q"]]["who"], "en": "Remember: " + right, "hi": "x", "dev": "याद रखो"}
        f["beats"].insert(i, {"say": "say_echo"})
        self.assertTrue(any(f"({beat['key']}, round" in p and "asks what the game has just said" in p for p in khel.problems(f)))

    def test_the_challenge_asks_only_what_the_play_taught(self):
        # Navin's card after the second AI review (13 December 2026): "Challenge sikhaya hua hi"
        f = demo()
        self.assertFalse(any("coin toss" in p or "never said in the play" in p or "no book card" in p for p in khel.problems(f)))
        f["challenge"].append({"key": "m1", "t": "pick", "label": "x", "p": "In respiration, H⁺ pile up in the mitochondria's…",
                               "o": ["intermembrane space", "matrix", "lumen"], "a": 0})
        f["challenge"].append({"key": "m2", "t": "pick", "label": "x", "p": "H⁺ from water go into the…", "o": ["lumen", "stroma"], "a": 0})
        f["challenge"].append({"key": "m3", "t": "blank", "label": "x", "o": ["light", "oxygen", "NADPH"], "a": 0,
                               "p": "Photo-phosphorylation is the synthesis of ATP from ADP and inorganic phosphate in the presence of ____."})
        P = khel.problems(f)
        self.assertTrue(any("challenge m1: its answer 'intermembrane space' is never said in the play" in p for p in P))
        self.assertTrue(any("challenge m2: 2 options" in p for p in P))
        self.assertTrue(any("challenge m3: the book's words around its gap" in p for p in P))

    def test_no_line_or_label_names_the_book(self):
        # Navin, 13 December 2026: "Never mention book name when explaining something"
        f = demo()
        beat = next(b for b in f["beats"] if b.get("ask") == "choose")
        f["lines"][beat["q"]]["en"] = "The book calls this the most crucial step. Why?"
        f["title_card"]["kicker"] = "BIE · NCERT XI, 11.6"
        P = khel.problems(f)
        self.assertTrue(any(f"line {beat['q']}: names the book ('book')" in p for p in P))
        self.assertTrue(any("title_card.kicker: names the book ('NCERT')" in p for p in P))
        f = demo()   # a book line is the book's own sentence: it may hold any word
        book = next(b["book"] for b in f["beats"] if b.get("book"))
        f["lines"][book]["en"] += " (book)"
        self.assertFalse(any(f"line {book}: names the book" in p for p in khel.problems(f)))

    def test_a_question_can_be_played_another_way(self):
        # Navin, 13 December 2026: a sling, a launcher, a catch, a balance, a railway switch
        f = demo()
        refill = next(b for b in f["beats"] if b.get("key") == "refill")
        basket = next(b for b in f["beats"] if b.get("key") == "basket")
        gate = next(b for b in f["beats"] if b.get("key") == "path")
        refill["as"], basket["as"], gate["as"] = "sling", "catch", "switch"
        self.assertEqual(khel.problems(f), [])
        refill["as"] = "catch"
        self.assertTrue(any("(refill): a drag cannot be played as 'catch'" in p for p in khel.problems(f)))
        refill["as"] = "sling"
        del gate["from"]
        self.assertTrue(any("(path): a switch needs from" in p for p in khel.problems(f)))
        f = demo()
        basket = next(b for b in f["beats"] if b.get("key") == "basket")
        basket["as"], basket["need_n"] = "balance", {"nadp": 1, "h": 2}
        self.assertTrue(any("(basket): extra 'h' needs its own line" in p for p in khel.problems(f)))
        basket["need_n"] = {"nadp": 0}
        self.assertTrue(any("a balance needs need_n" in p for p in khel.problems(f)))

    def test_hinglish_and_devanagari_may_wait_for_the_language_step(self):
        f = demo()
        for L in f["lines"].values():
            L["hi"], L["dev"] = "", ""
        self.assertTrue(any(": hi is empty" in p for p in khel.problems(f)))
        self.assertFalse(any(": hi is empty" in p or ": dev is empty" in p for p in khel.problems(f, voice_text=False)))

    def test_a_line_with_new_words_gets_a_new_voice(self):
        # job kh2: the review rewrote lines and the second build kept their old voices (0.4 minutes)
        f = demo()
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            self.assertEqual(khel.stale_voices(f, t), set(f["lines"]))
            for lid in f["lines"]:
                (t / f"{lid}.mp3").write_bytes(b"x")
                (t / f"{lid}.said").write_text(khel.voice_key(f, lid), encoding="utf-8")
            self.assertEqual(khel.stale_voices(f, t), set())
            lid = next(iter(f["lines"]))
            f["lines"][lid]["dev"] += " नया"
            self.assertEqual(khel.stale_voices(f, t), {lid})

    def test_the_play_tester_plays_each_round_with_its_own_mechanism(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import khel_play
        f = demo()
        refill = next(b for b in f["beats"] if b.get("key") == "refill")
        refill["as_by_round"] = {"1": "sling", "2": "drag", "3": "launcher"}
        self.assertEqual(khel_play.answers(f, 1)["refill"][0], [("sling", "water", "ps2", True)])
        self.assertEqual(khel_play.answers(f, 2)["refill"][0], [("drag", "water", "ps2")])
        self.assertEqual(khel_play.answers(f, 3)["refill"][0], [("launcher", "water", "ps2", True)])
        basket = next(b for b in f["beats"] if b.get("key") == "basket")
        basket["as"] = "catch"
        self.assertEqual(khel_play.answers(f, 1)["basket"][0], [("catch", ["nadp", "h"])])

    def test_twists_and_challenge_styles_are_known_ones(self):
        f = demo()
        f["rounds"][1]["twist"], f["challenge_style"] = "raat", "boss"
        next(q for q in f["challenge"] if q["t"] == "order")["as"] = "domino"
        self.assertEqual(khel.problems(f), [])
        f["rounds"][1]["twist"], f["challenge_style"] = "toofan", "race"
        P = khel.problems(f)
        self.assertTrue(any("twist 'toofan'" in p for p in P))
        self.assertTrue(any("challenge_style 'race'" in p for p in P))

    def test_the_play_tester_marks_true_and_false(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import khel_play
        f = demo()
        b = next(b for b in f["beats"] if b.get("ask") == "choose")
        b["as_by_round"] = {"1": "sachjhooth"}
        act, wrong = khel_play.answers(f, 1)[b["key"]]
        ok = next(o["id"] for o in b["options"] if o.get("ok"))
        self.assertEqual(act[0][0:2], ("sj", ok))
        self.assertEqual(wrong[0][0][0], "sjbad")

    def test_the_child_decides_before_the_world_moves(self):
        f = demo()
        i = next(i for i, b in enumerate(f["beats"]) if b.get("key") == "pq")
        del f["beats"][i]   # the hop to PQ now comes with no question since the split
        self.assertTrue(any("no question since the last move" in p for p in khel.problems(f)))

    def test_an_auto_move_says_why(self):
        f = demo()
        beat = next(b for b in f["beats"] if b.get("auto"))
        beat["why_auto"] = ""
        self.assertTrue(any("auto move needs why_auto" in p for p in khel.problems(f)))

    def test_beads_are_never_made_from_nothing(self):
        f = demo()
        f["counts"]["stroma"] = 1   # the PQ trip takes two
        self.assertTrue(any("takes 2 from stroma" in p for p in khel.problems(f)))

    def test_every_speaker_has_a_face(self):
        f = demo()
        del f["world"]["faces"]["b6f"]
        self.assertTrue(any("'b6f' has no face" in p for p in khel.problems(f)))

    def test_unknown_names(self):
        f = demo()
        f["beats"].insert(1, {"do": [{"spin": {"part": "x"}}]})
        f["beats"][0]["right"] = [["sun", "ps9"]]
        P = khel.problems(f)
        self.assertTrue(any("unknown act 'spin'" in p for p in P))
        self.assertTrue(any("'ps9' is not a place" in p for p in P))
        f = demo()
        f["beats"][0]["hint"] = "nope"
        self.assertTrue(any("line 'nope' does not exist" in p for p in khel.problems(f)))

    def test_caution_words_stay_off_the_screen(self):
        f = demo()
        f["lines"]["intro"]["en"] += " (illustrative)"
        self.assertTrue(any("caution word" in p for p in khel.problems(f)))

    def test_a_why_question_and_a_changed_world_are_required(self):
        f = demo()
        for b in f["beats"]:
            b.pop("why", None)
        for r in f["rounds"]:
            r.pop("mirror", None)
        P = khel.problems(f)
        self.assertIn("no why question: ask why at the main causal turns (why: true on a choose question)", P)
        self.assertTrue(any("mirror: true" in p for p in P))

    def test_a_challenge_blank_is_the_books_sentence(self):
        f = demo()
        f["challenge"] = [{"key": "b1", "t": "blank", "label": "x", "p": "The splitting of water is associated with the ____",
                           "o": ["PS I", "PS II", "NADP reductase"], "a": 0}]
        self.assertTrue(any("not the book's" in p for p in khel.problems(f, BOOK)))
        f["challenge"][0]["a"] = 1
        self.assertFalse(any("challenge" in p for p in khel.problems(f, BOOK)))

    def test_a_goal_is_made_by_an_act(self):
        f = demo()
        f["goals"].append({"label": "Glucose"})
        self.assertTrue(any("'Glucose' is never made" in p for p in khel.problems(f)))


class Page(unittest.TestCase):
    def test_the_page_holds_player_form_and_pictures(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "GAME.html"
            report = khel.build(demo(), out, assets=DEMO)
            page = out.read_text(encoding="utf-8")
        self.assertNotIn("/*__", page)
        self.assertIn("Khel.start(KHEL_FORM)", page)
        self.assertIn("data:image/webp;base64,", page)
        self.assertEqual(report["voiced"], 0)
        form = json.loads(re.search(r"const KHEL_FORM = (\{.*?\});\nKhel\.start", page, re.S).group(1))
        self.assertNotIn("dev", form["lines"]["intro"])            # the Devanagari is for the voice only
        self.assertGreater(form["lines"]["intro"]["d"], 1)          # an unvoiced line still has a length
        self.assertIn("H+", form["kit"]["molecules"])               # beads are the film kit's proton
        self.assertIn(["PS II", "ps2"], form["terms"])

    def test_a_made_page_takes_todays_player(self):
        # job kh1 (13 December 2026): a hidden book card still caught the taps over a pad; a page made before the fix
        # gets today's player with its own form, pictures and voices
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(tmp) / "OLD.html"
            khel.build(demo(), old, assets=DEMO)
            page = old.read_text(encoding="utf-8").replace(",#fx>.gone{pointer-events:none}", "{pointer-events:none}")
            old.write_text(page, encoding="utf-8")
            new = Path(tmp) / "NEW.html"
            khel.rewrap(old, new, kicker="Khel A")
            form = khel.form_of(new.read_text(encoding="utf-8"))
            self.assertEqual(form["title_card"]["kicker"], "Khel A")
            self.assertEqual(form["lines"], khel.form_of(page)["lines"])
            self.assertNotIn(",#fx>.gone{pointer-events:none}", page)
            self.assertIn(",#fx>.gone{pointer-events:none}", new.read_text(encoding="utf-8"))

    def test_voices_inside_the_page_are_never_fetched(self):
        # Navin, 13 December 2026: "dono hi artifact mein awaaz kyu nahi hai": the artifact viewer's content policy
        # refuses fetch() of a data: address, so every voice failed there; the player reads them from its own text
        src = (ROOT / "bie" / "brain" / "khel" / "khel_core.js").read_text(encoding="utf-8")
        self.assertIn("f.startsWith('data:') ? Promise.resolve().then(() => bytesOf(f))", src)
        self.assertNotIn("fetch(LINES[id].f)", src)

    def test_a_line_has_no_box_and_comes_out_of_the_mouth(self):
        # Navin on kh4 (13 December 2026): "aisa background card na dikhe", "pura text hi shi hai", "the sentence appears
        # to come from mouth of the object with sound bubble type effect"
        core = (ROOT / "bie" / "brain" / "khel" / "khel_core.js").read_text(encoding="utf-8")
        css = (ROOT / "bie" / "brain" / "khel" / "khel.css").read_text(encoding="utf-8")
        self.assertIn("emerge(b, who)", core)                     # the soap bubble from the mouth
        self.assertIn("link(place)", core)                         # a key word lights its thing, nothing drawn across
        self.assertNotIn("thread(place", core)
        self.assertIn("lightChip(place, col", core)                # Navin, 22:22: "naam patti hi shi hai"
        self.assertNotIn("hopdot", core)                           # a hopping spark reads as a transfer
        self.assertNotIn("flyWords", core)                         # no word by word
        self.assertIn("F.book_style !== 'card'", core)              # a book line is said, not carded, unless asked
        self.assertIn("#fx .bubble.air{background:transparent", css)
        self.assertIn("#fx .bubble.gone b.term", css)              # a faded line takes no tap

    def test_what_job_kh5_found_in_the_player_is_fixed(self):
        core = (ROOT / "bie" / "brain" / "khel" / "khel_core.js").read_text(encoding="utf-8")
        mech = (ROOT / "bie" / "brain" / "khel" / "khel_mech.js").read_text(encoding="utf-8")
        world = (ROOT / "bie" / "brain" / "khel" / "khel_world.js").read_text(encoding="utf-8")
        # the sling stands where its right target needs a real pull (RuBisCO beside it could not be shot)
        self.assertIn("const MIND = 170", mech)
        self.assertRegex(mech, r"await run\.frameFor\(b\.cam, b\.tray \? side : null, b\.tray \? run\.trayW\(\) : 0\);\s+stand\(\);")
        # the conveyor's belt runs where it hides less of the screen
        self.assertIn("y = beltY()", mech)
        # a basket's or scale's own title shows in a round without names unless it names what it needs
        self.assertIn("boxTitle(b, plain)", core)
        self.assertIn("run.boxTitle(b, 'Taraazu')", mech)
        self.assertIn("run.boxTitle(b, 'Tokri')", mech)
        self.assertIn("this.boxTitle(b, 'Tokri')", core)
        self.assertNotIn("names ? (b.title", core + mech)
        # a pill's face sits above its name
        self.assertIn("ART.small((D.things || {})[k]) ? -2 : -40", world)

    def test_what_navin_asked_of_11_8s_game_is_in_the_player(self):
        # Navin, 14 December 2026: the gun hard to handle; a shoot sound; a dashed line always; where to shoot only from
        # the hint; a reaction with its formulas, tapped, with a hurray; a formula after a molecule's name; feelings
        core = (ROOT / "bie" / "brain" / "khel" / "khel_core.js").read_text(encoding="utf-8")
        mech = (ROOT / "bie" / "brain" / "khel" / "khel_mech.js").read_text(encoding="utf-8")
        art = (ROOT / "bie" / "brain" / "khel" / "khel_art.js").read_text(encoding="utf-8")
        self.assertIn("class=\"xhair\"", mech)                     # the line always reaches a cross-hair
        self.assertIn("btn.className = 'fireBtn'", mech)              # Chalao fires; a touch only aims
        self.assertIn("AU.sfx('shoot')", mech)
        self.assertNotIn("run.v.hover(", mech)                        # no place lights up while aiming
        self.assertNotIn("lay(); run.v.glow([], [to])", mech)         # nor before the hint on the belt
        self.assertIn("this.v.glow([], [spec.demoTarget])", core)     # the hint shows where
        for snd in ("shoot:", "clink:", "catch:", "whistle:", "cheer:"):
            self.assertIn(snd, core)
        self.assertIn("arg && arg.eq ? await this.react(arg.eq, arg.at)", core)
        self.assertIn("this.fm(id, L.en)", core)
        self.assertIn("return mark(text).replace(/\\uE000", core)       # formulas go in before the words are marked (job kh6)
        for face in ("surprised:", "worried:", "proud:", "excited:", "thinking:"):
            self.assertIn(face, art)
        self.assertIn("emote(who, ch)", core)

    def test_a_reaction_must_balance_with_the_kits_formulas(self):
        good = {"left": [[1, "PEP"], [1, "HCO3-"]], "right": [[1, "OAA"], [1, "Pi"], [1, "H+"]]}
        self.assertEqual(khel.reaction_problems(good), [])
        self.assertEqual(khel.reaction_problems({"left": [[1, "RuBP"], [1, "CO2"], [1, "H2O"]], "right": [[2, "3-PGA"]]}), [])
        self.assertEqual(khel.reaction_problems({"left": [[1, "malate"], [1, "NADP+"]],
                                                 "right": [[1, "pyruvate"], [1, "CO2"], [1, "NADPH"], [1, "H+"]]}), [])
        bad = khel.reaction_problems({"left": [[1, "PEP"], [1, "CO2"]], "right": [[1, "OAA"]]})
        self.assertIn("does not balance: P 1 on the left, 0 on the right", bad)
        self.assertIn("charge", " ".join(khel.reaction_problems({"left": [[1, "PEP"], [1, "HCO3-"]], "right": [[1, "OAA"], [1, "Pi"]]})))
        self.assertIn("not a molecule of the kit", " ".join(khel.reaction_problems({"left": [[1, "PEP"]], "right": [[1, "unobtainium"]]})))
        self.assertEqual(khel.formula_count("HO4P-2"), ({"H": 1, "O": 4, "P": 1}, -2))
        f = demo()
        act = next(a for b in f["beats"] for a in b.get("do") or [] if "join" in a)
        act["join"]["eq"] = {"left": [[1, "PEP"], [1, "CO2"]], "right": [[1, "OAA"]]}
        self.assertTrue([p for p in khel.problems(f, voice_text=False) if "join.eq: does not balance" in p])

    def test_the_kits_formulas_are_rdkits_own(self):
        from rdkit import Chem
        from rdkit.Chem.rdMolDescriptors import CalcMolFormula
        kit = json.loads((ROOT / "bie" / "brain" / "molecule_kit.json").read_text(encoding="utf-8"))["molecules"]
        for name, m in kit.items():
            if m.get("smiles"):
                self.assertEqual(m["formula"], CalcMolFormula(Chem.MolFromSmiles(m["smiles"])), name)
        self.assertEqual((kit["HCO3-"]["formula"], kit["aspartate"]["formula"]), ("CHO3-", "C4H7NO4"))

    def test_every_way_teaches_what_it_shows(self):
        # Navin, 14 December 2026 (13:09, 13:17): each mechanism made playful and smooth, and made to teach
        core = (ROOT / "bie" / "brain" / "khel" / "khel_core.js").read_text(encoding="utf-8")
        mech = (ROOT / "bie" / "brain" / "khel" / "khel_mech.js").read_text(encoding="utf-8")
        for bit in ("teach(kind)", "localStorage.getItem('khel:how:'", "tryIt(b)", "proofPick(proof)", "sjFix(id, w)",
                    "againItem(key)", "'🔁 pehle galti hui thi'", "factory = q.as === 'factory'", "await this.tryIt(b)"):
            self.assertIn(bit, core)
        for bit in ("const wallOn = (run, pts, land)", "AU.sfx('thud')", "const coin = row =>", "Sauda pakka", "classList.add('slip')",
                    "'❓ bhatak gaya'", "run.s.round", "rise(p.x, p.y - 20"):
            self.assertIn(bit, mech)

    def test_a_proof_and_a_fix_are_checked(self):
        f = demo()
        b = next(x for x in f["beats"] if x.get("ask") == "choose" and [o for o in x.get("options") or [] if not o.get("ok")])
        b["proof"] = b["q"]                                     # a question line is not the book's sentence
        wrong = next(o for o in b["options"] if not o.get("ok"))
        wrong["fix"] = {"word": "zzz", "right": "a", "wrong": ["b"]}
        P = khel.problems(f, voice_text=False)
        self.assertTrue([p for p in P if "must be a book line" in p])
        self.assertTrue([p for p in P if "fix.word 'zzz' is not in its option" in p])
        book = next(x["book"] for x in f["beats"] if x.get("book"))
        b["proof"] = book
        wrong["fix"] = {"word": wrong["t"].split()[0], "right": "a", "wrong": ["b"]}
        P = khel.problems(f, voice_text=False)
        self.assertFalse([p for p in P if "must be a book line" in p or "fix" in p])

    def test_navins_notes_after_playing_a_round(self):
        # Navin, 14 December 2026, 15:19: rings to choose among for the gun and the sling; the switch's thing in a buggy;
        # the shop's deal not too fast to follow; a short directive for a first-time player
        core = (ROOT / "bie" / "brain" / "khel" / "khel_core.js").read_text(encoding="utf-8")
        mech = (ROOT / "bie" / "brain" / "khel" / "khel_mech.js").read_text(encoding="utf-8")
        self.assertIn("const rings = (run, b) =>", mech)
        self.assertEqual(mech.count("rs = rings(run, b)"), 2)        # the sling and the gun
        self.assertIn("const buggy = id =>", mech)
        self.assertIn("deal.className = 'deal'", mech)
        self.assertIn("direct(kind) {", core)
        # 15:46: each way named as it comes; a what-if that says what it tests
        self.assertIn("t.className = 'waypop'", core)
        self.assertIn("cap.className = 'trycap'", core)
        self.assertIn("Tumhara andaaza sahi nikla", core)
        # 17:40: the faces are on the Sach and Jhooth buttons themselves (chor-sipahi was only his example): a wrong pick
        # makes the right button smile slyly, a right pick beats the other one; no "chor" words on the screen
        self.assertIn("spec.sjBtn = {id, [truth]: '😏'}", core)
        self.assertIn("(m === v ? '😄' : '😖')", core)
        self.assertNotIn("Chor pakdo", core)
        self.assertNotIn("🕵", core)
        self.assertNotIn('class="sjf">${face(o)}', core)
        # 17:36: the roaming friend is gone; the friend works only inside a way, and the levels have their own screen
        for gone in ("buddyInit", "buddyTo", "buddyDo", "lflag", "this.curFlag"):
            self.assertNotIn(gone, core)
        self.assertIn("window.KhelPerson = `<svg", mech)
        self.assertIn("const carrier = id =>", mech)                 # the railway porter, by turns with the buggy
        self.assertIn("railN++ % 2 === 0", mech)
        self.assertEqual(mech.count("guy = guy || person("), 4)       # the slinger, the gunner, the catcher, the belt's hand
        self.assertIn("act(guy, 'throw', 450)", mech)
        self.assertIn("this.sjGuy('no', id)", core)                  # the one on the true-or-false card
        self.assertIn("this.sjGuy('yes', id)", core)
        # 18:42: keep both, the one on the true-or-false card in a judge's costume, his gavel down on each verdict
        self.assertIn("g.className = 'person sjp judge'", core)
        self.assertIn("AU.sfx('gavel');   // his gavel comes down", core)
        self.assertEqual(mech.count('class="jd"'), 5)                 # robe and bands, two sleeves, gavel, wig
        # after kh6 passed: JUDGE on his coat (readable when he faces left too), the two buttons under a statement when
        # the card is narrow so they never cover its words, and each aiming ring named
        self.assertIn('>JUDGE</text>', mech)
        self.assertIn("#fx .person.flip .jtxt{transform:scaleX(-1)", (ROOT / "bie" / "brain" / "khel" / "khel.css").read_text(encoding="utf-8"))
        self.assertIn('<span class="sjx">${mark(o.t)}</span><span class="sjbs">', core)
        self.assertIn(".sj>.sjx{flex:1 1 150px;overflow-wrap:anywhere}", (ROOT / "bie" / "brain" / "khel" / "khel.css").read_text(encoding="utf-8"))
        self.assertIn("const ringName = (run, t) =>", mech)
        self.assertEqual(mech.count("ringSvg(rs, run)"), 2)
        self.assertIn("#fx .person.judge .jd{display:inline}", (ROOT / "bie" / "brain" / "khel" / "khel.css").read_text(encoding="utf-8"))
        self.assertIn("levelMap(final) {", core)
        self.assertIn("await this.levelMap(true)", core)             # at the round's end
        self.assertIn("await this.levelMap(false)", core)            # halfway through a round
        self.assertIn("if (kind === 'raat' && false)", core)          # 16:03: the dark retired
        self.assertIn("this.direct(style || k)", core)
        css = (ROOT / "bie" / "brain" / "khel" / "khel.css").read_text(encoding="utf-8")
        for pose in ("walk", "carry", "reach", "throw", "hold", "pull", "kick", "yes", "no"):
            self.assertIn(f"#fx .person.{pose} ", css, pose)
        self.assertNotIn(".buddy", css)

    def test_the_passed_11_8_game_still_passes(self):
        # Navin, 14 December 2026: "yeh game passed hai" (BIE's own game of 11.8, job kh6): the first passed game, locked
        # (its voices' audio and its picture left out). Today's checks find nothing in it, every way it plays is still in
        # the player, and the mechanism chooser still gives it the same ways.
        import copy, gzip
        from bie.brain import khel_jod
        d = json.loads(gzip.decompress((ROOT / "tests" / "fixtures" / "passed_outputs" / "khel" / "kh6-118.json.gz").read_bytes()))
        form = d["form"]
        self.assertEqual(khel.problems(form, voice_text=False), [])
        core = (ROOT / "bie" / "brain" / "khel" / "khel_core.js").read_text(encoding="utf-8")
        mech = (ROOT / "bie" / "brain" / "khel" / "khel_mech.js").read_text(encoding="utf-8")
        ways = re.search(r"return \{(sling[^}]*)\};\n\};\s*$", mech).group(1)
        for b in form["beats"]:
            for way in (b.get("as_by_round") or {}).values():
                self.assertTrue(re.search(rf"\b{way}\b", ways) or f"style === '{way}'" in core, way)
        again = khel_jod.apply(copy.deepcopy({**form, "beats": [{k: v for k, v in b.items() if k != "as_by_round"} for b in form["beats"]]}))
        played = sum(1 for b in again["beats"] if b.get("ask") for r in (b.get("rounds") or [1, 2, 3]) if (b.get("as_by_round") or {}).get(str(r)))
        self.assertGreaterEqual(played, d["counts"]["with_a_way"])

    def test_the_games_own_facts_are_marked_checked_and_kept(self):
        # Navin, 14 December 2026: the game keeps making its own reasons and examples; they are marked "naya", BIE's
        # code registers check them (no AI), and NAYA.md takes them to the heading's script record and its notes
        import copy, gzip
        form = json.loads(gzip.decompress((ROOT / "tests" / "fixtures" / "passed_outputs" / "khel" / "kh6-118.json.gz")
                                          .read_bytes()))["form"]
        self.assertEqual(khel.naya(form), [])
        self.assertIn("added nothing of its own", khel.naya_record(form))
        f = copy.deepcopy(form)
        wheat = next(k for k in f["lines"] if k.startswith("x_c4_wheat"))
        f["lines"][wheat]["naya"] = True                       # "Wheat is a C₃ plant of the cool season..."
        self.assertEqual(khel.problems(f, voice_text=False), [])
        self.assertEqual([x["id"] for x in khel.naya(f)], [wheat])
        self.assertIn("cool season", khel.naya_record(f, "11.8"))
        f["lines"][wheat]["en"] = "The grana is the site of light reactions and the stroma of dark reactions."
        self.assertTrue(any(p.startswith(f"line {wheat} (naya): term") for p in khel.problems(f, voice_text=False)))
        book = next(k for k, L in f["lines"].items() if L.get("book"))
        f["lines"][book]["naya"] = True
        self.assertIn(f"line {book}: a book line is the book's own sentence, so it cannot be naya (the maker's own)",
                      khel.problems(f, voice_text=False))
        skill = (ROOT / ".claude" / "skills" / "bie-khel-maker" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("25. **Your own facts are welcome; mark them**", skill)
        self.assertIn('"heading.json", "NAYA.md")', (ROOT / "tools" / "vm_claude_khel.py").read_text(encoding="utf-8"))

    def test_the_players_scripts_parse(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not installed")
        for name in ("khel_art.js", "khel_world.js", "khel_mech.js", "khel_core.js"):
            src = (ROOT / "bie" / "brain" / "khel" / name).read_text(encoding="utf-8")
            r = subprocess.run([node, "-e", "new Function(require('fs').readFileSync(0,'utf8'))"], input=src,
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, name + r.stderr)

    def test_the_world_knows_every_act_the_checks_allow(self):
        src = (ROOT / "bie" / "brain" / "khel" / "khel_world.js").read_text(encoding="utf-8")
        for act in khel.ACTS:
            if act != "cam":
                self.assertRegex(src, rf"\n    async {act}\(", act)



class TheScreensEye(unittest.TestCase):
    """The play-tester's shots read by the screen's eye (the Visual Communication Design course, 16 December 2026):
    advice for the review, never the game's pass. Seen on kh6 (passed): a place's name on a chip, a round's end card
    whose last buttons fall below a phone held sideways, light green letters on a white card."""

    def test_the_eye_names_covering_cut_and_weak_words_and_leaves_hidden_ones(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import khel_play
        from PIL import Image, ImageDraw
        with tempfile.TemporaryDirectory() as d:
            im = Image.new("RGB", (844, 390), (255, 255, 255))
            pen = ImageDraw.Draw(im)
            pen.rectangle([100, 100, 200, 118], fill=(40, 40, 40))           # "Bundle sheath cell" on a dark chip
            for x in range(300, 380, 6):                                     # pale green strokes on white
                pen.rectangle([x, 200, x + 2, 214], fill=(170, 215, 120))
            im.save(Path(d) / "r1_split.png")
            words = {"r1_split.png": [
                ["Bundle sheath cell", 100, 100, 100, 18, "rgb(255, 255, 255)", 1, 0, 0],
                ["Malic acid", 120, 104, 70, 16, "rgb(255, 255, 255)", 1, 1, 2],     # another block, over it
                ["Mesophyll cell:", 298, 198, 84, 18, "rgb(170, 215, 120)", 1, 2, 0],
                ["Phir challenge", 400, 380, 100, 20, "rgb(255, 255, 255)", 1, 3, 0],  # below the screen's edge
                ["OAA", 120, 104, 40, 16, "rgb(255, 255, 255)", 1, 4, 1],            # behind the end card: hidden
                ["fading in", 500, 100, 60, 16, "rgb(0, 0, 0)", 0.6, 5, 0]]}          # not judged while fading
            got = khel_play.eye(Path(d), {"words": words})
        self.assertEqual([c[:2] for c in got["covering"]], [["Bundle sheath cell", "Malic acid"]])
        self.assertEqual([c[0] for c in got["cut"]], ["Phir challenge"])
        self.assertEqual([w[0] for w in got["weak"]], ["Mesophyll cell:"])
        self.assertLess(got["weak"][0][1], 3)

    def test_every_shot_goes_through_the_eye_and_it_never_decides_the_pass(self):
        src = (ROOT / "tools" / "khel_play.py").read_text(encoding="utf-8")
        self.assertNotIn("pg.screenshot(path=", src.replace("    pg.screenshot(path=str(path))", ""))
        self.assertIn('report["eye"] = eye(out, report, size, form)', src)
        ok = src[src.index('report["ok"] = not report["stuck"]'):src.index('report["eye"] = eye(out, report, size, form)')]
        self.assertNotIn("eye", ok.replace('if shots:', ''))

    # the eye on the game's things (19 December 2026, Navin's goal: code in place of the game's picture review wherever
    # code is shown to catch as much; most of the 52 faults the reviews of kh1, kh3, kh5 and kh6 fixed were a thing hidden
    # by another, a thing cut by the screen's edge or blank paper)
    FORM = {"world": {"places": {"pepcase": {"name": "PEPcase"}, "pd": {"name": "Plasmodesmata", "aliases": ["plasmodesmata"]}},
                      "regions": {"air": {"name": "Air space"}}},
            "cast": {"rubisco": {"name": "RuBisCO"}}, "things": {"mal": {"name": "Malic acid"}}}

    def faults(self, things, talk="", speakers=(), picture=(0, 0, 844, 390), text=()):
        sys.path.insert(0, str(ROOT / "tools"))
        import khel_play
        scene = {"things": [list(t) for t in things], "talk": talk, "speakers": list(speakers), "picture": list(picture),
                 "text": list(text)}
        return khel_play.scene_faults(scene, (844, 390), khel_play.names_of(self.FORM))

    def test_a_thing_the_shot_is_about_hidden_by_a_bubble_a_bead_or_a_chip_is_named(self):
        got = self.faults([("face", "pepcase", 400, 100, 40, 30), ("bubble", "bubble", 390, 95, 200, 60),
                           ("chip", "pd", 600, 200, 90, 24), ("bead", "3", 610, 201, 40, 22),
                           ("face", "rubisco", 100, 100, 40, 30), ("bubble", "bubble", 90, 95, 200, 60)],
                          talk="PEPcase | How many carbons? Plasmodesmata: 3")
        self.assertIn(["hidden", "face pepcase", "bubble bubble"], got)
        self.assertIn(["hidden", "chip pd", "bead 3"], got)
        self.assertNotIn("face rubisco", " ".join(f[1] for f in got))     # not talked about in this shot: not judged
        got = self.faults([("face", "rubisco", 100, 100, 40, 30), ("bubble", "bubble", 90, 95, 200, 60)], speakers=["RuBisCO"])
        self.assertIn(["hidden", "face rubisco", "bubble bubble"], got)    # a speaker's own face counts

    def test_a_things_own_name_or_body_by_its_face_and_a_trays_tiles_are_not_faults(self):
        got = self.faults([("face", "mal", 300, 200, 30, 20), ("item", "mal", 290, 190, 60, 40), ("chip", "mal", 295, 205, 50, 20),
                           ("tile", "co2", 700, 50, 60, 60), ("tray", "tray", 690, 40, 80, 90)], talk="Malic acid goes where?")
        self.assertEqual(got, [])

    def test_a_cut_face_chip_or_pad_blank_paper_and_text_that_shows_code_are_named(self):
        got = self.faults([("face", "pepcase", 820, 100, 40, 30), ("pad", "air", 44, 360, 82, 82)], talk="PEPcase asks",
                          picture=(300, 0, 1200, 390), text=['3 carbons" style="--tc:#2b8a3e">PEP'])
        rules = sorted((f[0], f[1]) for f in got)
        self.assertIn(("cut", "face pepcase"), rules)
        self.assertIn(("cut", "pad air"), rules)
        self.assertIn(("markup", '3 carbons" style="--tc:#2b8a3e">PEP'), rules)
        self.assertTrue(any(f[0] == "paper" for f in got))                  # the left 300 px show no picture
        covered = self.faults([("panel", "panel", 0, 0, 310, 390)], picture=(300, 0, 1200, 390))
        self.assertEqual(covered, [])                                       # a panel over the paper is the design


    def test_the_eyes_own_test_sets_a_path_and_counts_only_a_new_finding(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import khel_eye_test
        form = {"world": {"places": {"pd": {"label": [1, 2]}}, "cams": {"meso": [0, 0, 10, 10]}}}
        khel_eye_test.put(form, "/world/places/pd/label", [432.0, 305.5])
        khel_eye_test.put(form, "/world/cams/meso/2", 99)
        self.assertEqual((form["world"]["places"]["pd"]["label"], form["world"]["cams"]["meso"]), ([432.0, 305.5], [0, 0, 99, 10]))
        m = {"kind": "hidden", "target": "face pepcase"}
        base = {("r1.png", "hidden", "face pepcase", "bubble bubble")}
        got = base | {("r2.png", "hidden", "face pepcase", "chip pd")}
        self.assertEqual(khel_eye_test.caught(m, base, got), {"caught": True, "shots": ["r2.png"], "already_there": False})
        self.assertEqual(khel_eye_test.caught(m, base, base), {"caught": False, "shots": [], "already_there": True})
        plan = json.loads((ROOT / "tests" / "fixtures" / "khel_eye" / "kh6_mutations.json").read_text(encoding="utf-8"))
        self.assertEqual({m["kind"] for m in plan["mutations"]}, {"hidden", "cut", "paper"})

if __name__ == "__main__":
    unittest.main()
