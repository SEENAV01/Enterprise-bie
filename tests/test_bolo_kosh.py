"""The voice text of a line by code (bie/brain/bolo_kosh.py), and what is asked once for a heading. The lines are our own."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import vm_claude_film  # noqa: E402
import vm_claude_tags  # noqa: E402
from bie.brain import bolo_kosh as bk  # noqa: E402
from bie.brain import studio_voice  # noqa: E402

PAIRS = [("Kisaan ki bori bhaari hai.", "किसान की बोरी भारी है।"), ("Dekho ki bori khaali hai.", "देखो कि बोरी खाली है।"), ("Dekho ki mill band hai.", "देखो कि मिल बंद है।"),
         ("Dekho ki aata kahan hai.", "देखो कि आटा कहाँ है।"), ("Mill ki awaaz tez hai.", "मिल की आवाज़ तेज़ है।"), ("Bori ka weight 5 kg hai.", "बोरी का वेट पाँच किलो है।"),
         ("Aata 5 kg hai.", "आटा पाँच किलो है।"), ("Kisaan ki mill hai.", "किसान की मिल है।"), ("Bori ki keemat kya hai?", "बोरी की क़ीमत क्या है?")] * 8


class TheListIsReadOffLinesThatAreThere(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.said = bk.seekho(PAIRS)

    def test_the_two_lines_are_laid_beside_each_other_by_sound(self):
        row = bk.milao(bk.shabd("H₂O ka pH 7.0 hai"), bk.NAGARI.findall("एच टू ओ का पी एच सात पॉइंट ज़ीरो है"))
        self.assertEqual([(" ".join(a), " ".join(b)) for a, b in row], [("H₂O", "एच टू ओ"), ("ka", "का"), ("pH", "पी एच"), ("7.0", "सात पॉइंट ज़ीरो"), ("hai", "है")])

    def test_a_word_is_said_as_most_have_written_it_and_otherwise_beside_its_neighbour(self):
        self.assertEqual(bk.bolo("Mill ki bori bhaari hai.", said=self.said), ("मिल की बोरी भारी है।", []))
        self.assertEqual(bk.bolo("Dekho ki bori kahan hai?", said=self.said), ("देखो कि बोरी कहाँ है?", []))

    def test_what_nobody_knows_is_named_and_not_guessed(self):
        text, miss = bk.bolo("Kisaan ki zanzibar bori.", said=self.said)
        self.assertEqual((text, miss), ("किसान की zanzibar बोरी।", ["zanzibar"]))
        self.assertEqual(bk.bolo("Kisaan ki zanzibar bori.", {"Zanzibar": "ज़ांज़ीबार"}, self.said)[0], "किसान की ज़ांज़ीबार बोरी।")

    def test_numbers_signs_and_what_the_voice_spells_by_itself(self):
        self.assertEqual([bk.ank(x) for x in ("24", "0.05", "3,600", "2.5")], ["चौबीस", "ज़ीरो पॉइंट ज़ीरो फ़ाइव", "तीन हज़ार छह सौ", "टू पॉइंट फ़ाइव"])
        self.assertEqual(bk.bolo("Bori = 5 kg hai", said=self.said)[0], "बोरी बराबर पाँच किलो है")
        text, miss = bk.bolo("P700 ka CO₂ hai, fructose-6-phosphate nahi.")
        self.assertEqual((text, miss), ("P700 का CO₂ है, फ़्रक्टोज़-सिक्स-फ़ॉस्फ़ेट नहीं।", []))
        self.assertEqual(studio_voice.unsaid(text), [])                           # nothing is left that the voice cannot say
        self.assertEqual(bk.bolo("Ise C¹⁴ kehte hain.")[1], ["C¹⁴"])                # a sign the voice would pass over in silence is asked for, like a word
        self.assertEqual(bk.bolo("Ise C¹⁴ kehte hain.", {"C¹⁴": "सी फ़ोर्टीन"}), ("इसे सी फ़ोर्टीन कहते हैं।", []))
        self.assertEqual(bk.bolo("Bori kg/5 hai, bhaari/khaali.", said=self.said)[0], "बोरी किलो बटा पाँच है, भारी या खाली।")


class BiesOwnList(unittest.TestCase):
    def test_it_holds_the_words_every_chapter_says(self):
        lines = ["Ab socho, yeh kaam kaun karta hai?", "Is energy se ek electron excite ho jaata hai.", "Gaadi 20 m chalti hai, yaani speed kam ho gayi."]
        self.assertEqual([bk.bolo(x)[1] for x in lines], [[], [], []])
        self.assertEqual(bk.bolo(lines[1])[0], "इस एनर्जी से एक इलेक्ट्रॉन एक्साइट हो जाता है।")
        self.assertIn("मीटर", bk.bolo(lines[2])[0])                               # "m" after a number is a metre, not a letter
        self.assertTrue(all(bk.SHUDDH.fullmatch(v) for v in bk.kosh()["shabd"].values()))


class AskedOnceForAHeading(unittest.TestCase):
    LINES = ["Kisaan ki zanzibar gaadi kahan hai?", "Zanzibar door hai.", "Gaadi yahan hai."]

    def test_the_words_and_the_english_are_asked_in_one_message(self):
        task, words, rows = bk.poochho(self.LINES, "T", "/w", {self.LINES[2]: "The sack is here."})
        self.assertEqual((list(words), rows), (["zanzibar"], {"1": self.LINES[0], "2": self.LINES[1]}))
        self.assertIn("- zanzibar: " + self.LINES[0], task)
        self.assertIn("/w/shabd.json", task)
        self.assertNotIn(self.LINES[2], task)
        self.assertEqual(bk.poochho(self.LINES[2:], "T", "/w", {self.LINES[2]: "The sack is here."}), ("", {}, {}))

    def test_a_wrong_answer_is_told_and_the_right_ones_are_kept(self):
        _, words, rows = bk.poochho(self.LINES, "T", "/w")
        got, bad = bk.parkho({"bolo": {"zanzibar": "Zanzibar"}, "english": {"1": "Where is the sack?", "2": "वह दूर है"}}, words, rows)
        self.assertEqual((got, len(bad)), ({"bolo": {}, "english": {self.LINES[0]: "Where is the sack?"}}, 3))
        self.assertEqual(bk.parkho("no", words, rows)[0], {"bolo": {}, "english": {}})

    def test_the_stage_asks_mends_once_and_the_film_asks_for_nothing_more(self):
        question = {"teacher_lines": [{"roman": x} for x in self.LINES]}
        with tempfile.TemporaryDirectory() as tmp:
            work, asked = Path(tmp), []

            def ask(task, sitting):
                asked.append((task, sitting))
                good = len(asked) > 1
                (work / "shabd.json").write_text(json.dumps({"bolo": {"zanzibar": "ज़ांज़ीबार" if good else ""}, "english": {str(n): "A line." for n in range(1, 4)}}), encoding="utf-8")
                return "s1", {}
            got = vm_claude_tags.shabd_kaam(ask, work, "T", [question], {})
            self.assertEqual((got, [s for _, s in asked]), ({"words": 1, "english": 3, "calls": 2}, ["", "s1"]))
            self.assertIn("'zanzibar': missing", asked[1][0])
            run = work / "run"
            run.mkdir()
            (work / "shabd.json").rename(run / "shabd.json")
            film = work / "film"
            film.mkdir()
            self.assertEqual(vm_claude_film.own_voices(question, film, str(run)), {"lines": 3, "english": 3, "of": 3, "words": []})
            voices = json.loads((film / "voices.json").read_text(encoding="utf-8"))
            self.assertEqual(voices[self.LINES[1]], "ज़ांज़ीबार दूर है।")
            again = vm_claude_tags.shabd_kaam(ask, work, "T", [question], json.loads((run / "shabd.json").read_text(encoding="utf-8")))
            self.assertEqual((again["calls"], len(asked), (work / "shabd.json").exists()), (0, 2, True))      # what an earlier run was told is not asked again, and goes on
            self.assertEqual(vm_claude_film.own_voices(question, film, ""), {"lines": 3, "english": 3, "of": 3, "words": ["zanzibar"]})      # what stands is kept


class TheListGrows(unittest.TestCase):
    def test_what_a_heading_was_told_goes_into_the_list(self):
        import bolo_kosh_banao
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "a").mkdir()
            (Path(tmp) / "a" / "voices.json").write_text(json.dumps(dict(PAIRS[:3])), encoding="utf-8")
            (Path(tmp) / "a" / "shabd.json").write_text(json.dumps({"schema": "bie.shabd-heading/1", "bolo": {"zanzibar": "ज़ांज़ीबार"}, "english": {"Bori hai.": "It is a sack."}}), encoding="utf-8")
            said = bk.seekho(bolo_kosh_banao.pairs([tmp]))
        self.assertEqual((said["shabd"]["zanzibar"], said["shabd"]["bori"]), ("ज़ांज़ीबार", "बोरी"))



class TheSignsOfASum(unittest.TestCase):
    """v₀², ½, 10⁻⁹, m/s: said by rule, the same in every heading; the writer is not asked for them (31 December 2026)."""

    def said(self, line):
        text, miss = bk.bolo(line)
        self.assertEqual(miss, [], line)
        self.assertEqual(studio_voice.unsaid(text), [], text)
        return text

    def test_powers_halves_and_marks(self):
        for line, want in (("x = ½at²", "एक्स बराबर हाफ़ ए टी स्क्वेयर"), ("v² = u² + 2ax", "वी स्क्वेयर बराबर यू स्क्वेयर प्लस दो ए एक्स"), ("10⁻⁹ m", "दस की पावर माइनस नौ मीटर"), ("3 × 10⁵", "तीन गुणा दस की पावर पाँच"), ("(20)² − t²", "(बीस) स्क्वेयर माइनस टी स्क्वेयर"),
                           ("5′ se 3′ tak", "पाँच प्राइम से तीन प्राइम तक"), ("y₀ − 4y₀", "वाई ज़ीरो माइनस चार वाई ज़ीरो"), ("τ, 2τ", "टाऊ, दो टाऊ"), ("2tΔt", "दो टी डेल्टा टी")):
            self.assertEqual(self.said(line), want)

    def test_a_stroke_between_units_is_per_and_between_quantities_divided(self):
        self.assertEqual(self.said("20 m/s se"), "बीस मीटर पर सेकंड से")
        self.assertEqual(self.said("−10 m/s² hai"), "माइनस दस मीटर पर सेकंड स्क्वेयर है")
        self.assertEqual(self.said("3 m s⁻¹ hai"), "तीन मीटर पर सेकंड है")
        self.assertEqual(self.said("dv/dt"), "डी वी बटा डी टी")

    def test_a_letter_is_a_unit_after_a_number_and_a_quantity_in_a_sum(self):
        self.assertIn("गुणा एच", self.said("½ × b × h"))
        self.assertIn("घंटा", self.said("50 km/h"))
        self.assertIn("चार घंटा", self.said("4 h mein"))

    def test_a_formula_keeps_the_voices_own_way(self):
        self.assertEqual(bk.bolo("CO₂ aur H⁺")[0].split()[0], "CO₂")
        self.assertIn("P₁", bk.bolo("P₁ se")[0])
        self.assertEqual(studio_voice.spoken(self.said("2e⁻ se")), "दो इलेक्ट्रॉन से")
        self.assertEqual(studio_voice.spoken(self.said("2H⁺ se")), "दो एच प्लस से")


class OneMarkTwoWays(unittest.TestCase):
    """What stands beside a mark says how it is said, and where nothing does it is asked (31 December 2026: "v = v₀ + at" had been given to the voice as the English word "at" in 24 lines of Physics 2, "1720 log" as a year, "m = 2" as metres). The lines are our own."""

    def said(self, line):
        text, miss = bk.bolo(line)
        self.assertEqual(miss, [], (line, text))
        self.assertEqual(studio_voice.unsaid(text), [], text)
        return text

    def sab(self, *rows):
        self.assertEqual([self.said(line) for line, _ in rows], [want for _, want in rows])

    def test_a_product_in_a_sum_is_spelt_and_a_word_is_not(self):
        self.sab(("w = w₀ + bt", "डब्ल्यू बराबर डब्ल्यू ज़ीरो प्लस बी टी"), ("v = u + at hai", "वी बराबर यू प्लस ए टी है"), ("s = ut + ½at²", "एस बराबर यू टी प्लस हाफ़ ए टी स्क्वेयर"), ("F = ma", "एफ़ बराबर एम ए"), ("ek + ek = do", "एक प्लस एक बराबर दो"))
        self.assertNotIn("ए टी", bk.bolo("Dukaan at the corner hai.")[0])

    def test_a_letter_is_a_quantity_where_it_is_equal_to_something(self):
        self.sab(("m = 3", "एम बराबर तीन"), ("s = 40", "एस बराबर चालीस"), ("g = 10 m/s²", "जी बराबर दस मीटर पर सेकंड स्क्वेयर"), ("6 m = 600 cm", "छह मीटर बराबर छह सौ सेंटीमीटर"), ("−½gτ²", "माइनस हाफ़ जी टाऊ स्क्वेयर"))
        self.sab(("5 A", "पाँच एम्पियर"), ("Class 7 A", "क्लास सात ए"), ("V = 6 V", "वी बराबर छह वोल्ट"), ("220V", "दो सौ बीस वोल्ट"), ("2A aur", "दो ए और"), ("40 μm", "चालीस माइक्रोमीटर"), ("550 nm", "पाँच सौ पचास नैनोमीटर"))

    def test_a_stroke_is_a_range_a_minus_two_axes_or_one_word(self):
        self.sab(("3–9 s mein", "तीन से नौ सेकंड में"), ("9–4 = 5", "नौ माइनस चार बराबर पाँच"), ("9 - 4 = 5", "नौ माइनस चार बराबर पाँच"), ("p–q graph", "पी-क्यू ग्राफ़"), ("p–q = 2", "पी माइनस क्यू बराबर दो"), ("velocity–time graph", "वेलोसिटी-टाइम ग्राफ़"), ("Class 8–10 ke", "क्लास आठ से दस के"))
        self.assertIn("दो हज़ार पच्चीस-छब्बीस", self.said("2025–26 mein"))
        self.assertEqual(bk.bolo("4–7")[1], ["4–7"])                                            # nothing says which: it is asked
        self.assertEqual(bk.bolo("4–7", {"4–7": "चार से सात"}), ("चार से सात", []))                 # and the answer is taken

    def test_a_year_and_a_count(self):
        self.sab(("1720 mein", "सत्रह सौ बीस में"), ("1720 log", "एक हज़ार सात सौ बीस लोग"), ("saal 1720 ki baat", "साल सत्रह सौ बीस की बात"), ("1500 log", "पंद्रह सौ लोग"), ("1340 m", "एक हज़ार तीन सौ चालीस मीटर"))

    def test_the_clock_a_ratio_a_section_and_a_date(self):
        self.sab(("4:15 baje", "सवा चार बजे"), ("1:30 baje", "डेढ़ बजे"), ("6:45 baje", "पौने सात बजे"), ("4:20 baje", "चार बजकर बीस मिनट पर"), ("4:00 baje", "चार बजे"), ("ratio 9 : 3 : 3 : 1 hai", "रेशियो नौ अनुपात तीन अनुपात तीन अनुपात एक है"), ("ratio 2:15 hai", "रेशियो दो अनुपात पंद्रह है"), ("hissa 4.6.2", "हिस्सा चार पॉइंट छह पॉइंट दो"))
        for line in ("Gaadi 4:20 par", "2/3/25 ko"):
            self.assertEqual(len(bk.bolo(line)[1]), 1, line)

    def test_functions_are_no_people_and_no_body(self):
        self.sab(("log x", "लॉग एक्स"), ("sin θ = 1", "साइन थीटा बराबर एक"), ("kuch log 5 baje aaye", "कुछ लोग पाँच बजे आए"), ("log₂ 8 = 3", "लॉग टू आठ बराबर तीन"))
        for line in ("Jad, tana, patti.", "Gobar gas ka tank."):
            self.assertNotIn("टैन", bk.bolo(line)[0].replace("टैंक", ""))

    def test_fractions_degrees_and_comparisons(self):
        self.sab(("3½ kg", "साढ़े तीन किलो"), ("1½ m", "डेढ़ मीटर"), ("2¼", "सवा दो"), ("5¾", "पौने छह"), ("½ kg", "आधा किलो"), ("45 °C par", "पैंतालीस डिग्री सेल्सियस पर"), ("−8 °C", "माइनस आठ डिग्री सेल्सियस"), ("60°", "साठ डिग्री"), ("20° 6′ 9″", "बीस डिग्री छह मिनट नौ सेकंड"), ("g″", "जी डबल प्राइम"))
        self.sab(("y > 3", "वाई ग्रेटर दैन तीन"), ("ΔG < 0", "डेल्टा जी लेस दैन शून्य"), ("10^6", "दस की पावर छह"), ("y^2 + 1", "वाई स्क्वेयर प्लस एक"), ("4 x 5 = 20", "चार गुणा पाँच बराबर बीस"))


if __name__ == "__main__":
    unittest.main()
