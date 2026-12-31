"""gyaan: claims read as structure and checked against knowledge kept as data (bie/brain/gyaan.py).

The sentences here are Claude's own (17 December 2026), never the held-out batches' words: the wrong ones in many
wordings and entities, the right ones beside them, and negations and reported beliefs that must stay quiet. The
second half was written after the frames were set and scored once (17 of 20 found, 0 of 15 false alarms) before
its three gaps were closed; it is kept here so those gaps stay closed.
"""
import unittest

from bie.brain import gyaan, sach

WRONG = [
    ('relation', 'Jitna zyada H⁺ hoga, utna zyada pH hoga.'),
    ('relation', 'H⁺ ghat jaayein to pH bhi kam ho jaata hai.'),
    ('log', 'Har ek unit ka fark paanch guna hota hai pH mein.'),
    ('log', 'pH mein teen unit ke fark ka matlab sau guna zyada H⁺.'),
    ('redox', 'Electron lena hi oxidation kehlata hai.'),
    ('redox', 'Electron khona reduction hai.'),
    ('prefix', 'Intra yaani do cheezon ke beech.'),
    ('electro', 'Electrochemical gradient: electro yaani ghol ka rang, chemical yaani kitne H⁺.'),
    ('identity', 'H⁺ asal mein ek neutron aur ek electron ka joda hai.'),
    ('charge', 'Electron ek positive charge wala kan hai.'),
    ('charge', 'Protons par rinaatmak charge hota hai.'),
    ('count', 'Har mitochondrion mein teen membranes hoti hain.'),
    ('count', 'NADP⁺ chaar electron lekar NADPH banta hai.'),
    ('count', 'Teen paani ke molecules toote to do H⁺ bane.'),
    ('chain', 'Electron PS I se PS II tak jaate hain.'),
    ('chain', 'Electrons ka raasta: PS II → PS I → PQ → NADP⁺.'),
    ('chain', 'Ferredoxin se plastocyanin ke raaste PQ tak electron chalte hain.'),
    ('site', 'Paani PS I ke paas toot-ta hai.'),
    ('site', 'Water is split at photosystem I.'),
    ('process', 'Calvin cycle lumen mein hota hai.'),
    ('process', 'Glycolysis mitochondria mein hoti hai.'),
    ('process', 'Photosynthesis mitochondria mein hota hai.'),
    ('naming', 'Thylakoid ke andar ki jagah ko stroma kehte hain.'),
    ('naming', 'Inner membrane ke andar wali jagah ko intermembrane space kehte hain.'),
    ('gather', 'Mitochondria mein pump hue H⁺ cytoplasm mein jama hote hain.'),
    ('gather', 'Chloroplast mein PS II ke H⁺ stroma mein ikatthe hote hain.'),
    ('gradient', 'ATP synthase glucose ke gradient se chalta hai aur ATP banata hai.'),
    ('gradient', 'Mitochondria ki outer membrane ke aar-paar H⁺ ka gradient banta hai.'),
    ('sac', 'Thylakoid ek chhed wali thaili hai.'),
    ('permeable', 'H⁺ membrane ke tel wale hisse se khulkar aa-ja sakte hain.'),
    ('carrier', 'Electron membrane ke beech seedhe lipid se guzar jaate hain, bina kisi carrier ki madad ke.'),
    ('energy', 'Roshni padne par electron energy khokar upar ki kaksha mein chala jaata hai.'),
    ('nadph_h', 'NADPH bante waqt stroma mein H⁺ paida hote hain.'),
    ('effect', 'ATP synthase lumen ke H⁺ badhaata hai.'),
    ('effect', 'FNR stroma mein H⁺ chhodta hai.'),
    ('only_e', 'NADPH banane ke liye keval electron chahiye, aur kuch nahi.'),
    ('ph_total', 'pH batata hai ki poore ghol mein total kitne H⁺ hain, chahe volume kitna bhi ho.'),
    ('set2', 'The more protons there are, the higher the pH.'),
    ('set2', 'pH ke do number ke fark mein bees guna H⁺ hote hain.'),
    ('set2', 'Gaining electrons is called oxidation.'),
    ('set2', 'Extra yaani andar ki taraf.'),
    ('set2', 'Proton par negative charge hota hai.'),
    ('set2', 'Mitochondrion ki sirf ek membrane hoti hai.'),
    ('set2', 'NADP⁺ teen electron lekar NADPH banata hai.'),
    ('set2', 'Electrons plastocyanin se PQ tak jaate hain.'),
    ('set2', 'Electron chain: PS I → PS II → NADP⁺.'),
    ('set2', 'Krebs cycle cytoplasm mein hota hai.'),
    ('set2', 'Respiration chloroplast mein hoti hai.'),
    ('set2', 'Do membranes ke beech ki jagah ko matrix kehte hain.'),
    ('set2', 'Chloroplast mein PQ ke laaye H⁺ stroma mein jama hote hain.'),
    ('set2', 'ATP banane ke liye oxygen ka gradient chahiye.'),
    ('set2', 'Thylakoid ek khuli hui thaili hai.'),
    ('set2', 'Electron energy chhod kar excited state mein jaata hai.'),
    ('set2', 'H⁺ lipid bilayer se bina kisi protein ke aasaani se nikal jaate hain.'),
    ('set2', 'Paani ke H⁺ stroma mein chhootte hain jab paani toot-ta hai.'),
    ('set2', 'FNR wala enzyme NADPH banne ke liye lumen ke H⁺ istemal karta hai.'),
    ('set2', 'Do paani ke molecules toot kar sirf do H⁺ dete hain.'),
]

RIGHT = [
    'Jitne zyada H⁺, utna kam pH.',
    'Ek unit pH ka fark das guna hota hai.',
    'Do unit ka fark sau guna hai.',
    'Electron lena reduction hai.',
    'Inter yaani beech mein.',
    'H⁺ asal mein ek proton hai.',
    'Electron par negative charge hota hai.',
    'Mitochondria mein do membranes hoti hain.',
    'NADP⁺ do electron aur ek H⁺ lekar NADPH banta hai.',
    'Do paani ke molecules toot kar chaar H⁺ dete hain.',
    'Electron PS II se PS I tak jaate hain.',
    'Electrons ka raasta: water → PS II → PQ → PC → PS I → NADP⁺.',
    'Paani PS II ke paas lumen ki taraf toot-ta hai.',
    'Calvin cycle stroma mein hota hai.',
    'Glycolysis cytoplasm mein hoti hai.',
    'Thylakoid ke andar ki jagah ko lumen kehte hain.',
    'Mitochondria mein H⁺ intermembrane space mein jama hote hain.',
    'ATP synthase H⁺ ke gradient se chalta hai.',
    'Thylakoid ek band thaili hai.',
    'H⁺ membrane ke tel wale hisse se khud nahi guzar sakte.',
    'Roshni ki energy lekar electron upar uchhalta hai.',
    'NADPH banne mein stroma ka ek H⁺ kharch hota hai.',
    'ATP synthase lumen ke H⁺ ko stroma mein jaane deta hai.',
    'FNR stroma ke H⁺ istemal karta hai.',
    'NADPH ke liye electron ke saath H⁺ bhi chahiye.',
    'pH batata hai ki H⁺ kitne ghane hain, ginti nahi.',
    'Paani PS I ke paas nahi toot-ta.',
    'Kuch log sochte hain ki electron lena oxidation hai.',
    'Kya H⁺ par negative charge hota hai?',
    'Ye galat dhaarna hai ki mitochondria mein ek membrane hoti hai.',
    'Calvin cycle lumen mein nahi hota.',
    'The more protons, the lower the pH.',
    'Losing electrons is oxidation.',
    'Proton positive hota hai.',
    'Mitochondrion ki do membranes hoti hain.',
    'Krebs cycle matrix mein hota hai.',
    'Electrons PQ se plastocyanin tak jaate hain.',
    'Electron chain: PS II → PQ → PS I → NADP⁺.',
    'Chloroplast mein H⁺ lumen mein jama hote hain.',
    'ATP synthase protons ke gradient se ATP banata hai.',
    'H⁺ lipid bilayer se khud nahi nikal sakte; unhe ATP synthase ka raasta chahiye.',
    'Paani lumen ki taraf toot-ta hai aur uske H⁺ lumen mein chhootte hain.',
    'pH ek log scale hai: ek unit = das guna.',
    'Thylakoid ek band thaili hai, isliye H⁺ andar ruke rehte hain.',
    'Respiration mitochondria mein hoti hai.',
    'Electron energy lekar excited state mein jaata hai.',
]


class Claims(unittest.TestCase):
    def test_a_wrong_idea_that_the_screen_strikes_out_is_no_claim(self):
        """The writer's own note on 11.6.3-k10 (job bi7-i, 31 December 2026): the check flagged "'H⁺ badhe to pH badhe' par kaata nishaan"."""
        struck = "zyada H⁺ = kam pH = khatta; 'H⁺ badhe to pH badhe' par kaata nishaan; lumen pH lagbhag 5"
        self.assertEqual([x for x in gyaan.claims(struck) if "same way" in x], [])
        self.assertTrue([x for x in gyaan.claims("H⁺ badhe to pH badhe, isliye lumen khatta") if "same way" in x])

    def test_each_wrong_claim_is_found_with_its_source(self):
        for kind, text in WRONG:
            with self.subTest(kind=kind, text=text):
                got = gyaan.claims(text)
                self.assertTrue(got, text)
                self.assertTrue(all(any(g.endswith(f"[{src}]") for src in gyaan.SOURCES.values()) for g in got), got)

    def test_right_negated_and_reported_claims_stay_quiet(self):
        for text in RIGHT:
            with self.subTest(text=text):
                self.assertEqual(gyaan.claims(text), [])

    def test_the_book_notation_and_a_question_are_not_claims(self):
        self.assertEqual(gyaan.claims("NADP⁺ + 2e⁻ + 2H⁺ → NADPH + H⁺ banta hai."), [])
        self.assertEqual(gyaan.claims("Kya electron lena oxidation hai?"), [])

    def test_negation_is_read_per_clause(self):
        self.assertEqual(gyaan.claims("NADPH ke liye sirf electron kaafi nahi."), [])
        self.assertTrue(gyaan.claims("NADPH ke liye sirf electron kaafi hain, aur kuch nahi."))

    def test_the_log_law_is_computed_not_listed(self):
        for k in range(1, 6):
            self.assertEqual(gyaan.claims(f"{k} unit ke fark ka matlab {10 ** k} guna H⁺."), [], k)
            self.assertTrue(gyaan.claims(f"{k + 1} unit ke fark ka matlab {10 ** k} guna H⁺."), k)

    def test_the_road_is_checked_hop_by_hop(self):
        road = ["water", "PS II", "PQ", "b6f", "PC", "PS I", "Fd", "FNR", "NADP⁺"]
        for i in range(len(road) - 1):
            ok = f"Electron {road[i]} → {road[i + 1]} jaate hain."
            back = f"Electron {road[i + 1]} → {road[i]} jaate hain."
            self.assertEqual(gyaan.claims(ok), [], ok)
            self.assertTrue(gyaan.claims(back), back)

    def test_a_pronoun_is_read_as_the_species_before_it(self):
        wrong = [("Lumen mein H⁺ jama hote hain.", "Unka charge negative hota hai."),
                 ("Electron PS II se nikalta hai.", "Unpar positive charge hota hai."),
                 ("Thylakoid ke andar H⁺ jama hote hain.", "They carry a negative charge."),
                 ("Lumen mein protons bhare hain.", "Inhe membrane apne aap aasaani se guzarne deti hai."),
                 ("Paani toot-ta hai.", "Protons bante hain aur thylakoid ki membrane ke us paar jama hote hain, aur "
                                        "isi wajah se unka charge negative mana jaata hai.")]   # in the same line, far apart
        for previous, text in wrong:
            with self.subTest(text=text):
                self.assertEqual(gyaan.claims(text), [])          # read alone, the pronoun hides the claim
                self.assertTrue(gyaan.claims_in_context(previous, text))
        right = [("Lumen mein H⁺ jama hote hain.", "Unka charge positive hota hai."),
                 ("Lumen mein H⁺ jama hote hain.", "Unka charge negative nahi, positive hai."),
                 ("Paani toot-ta hai.", "Unka charge negative hota hai."),          # no species to point back to
                 ("H⁺ lumen mein hain.", "Electron aate hain, aur unka charge negative hota hai."),   # the nearer one
                 ("Electron aate hain.", "H⁺ bhi aate hain, aur unka charge positive hai.")]
        for previous, text in right:
            with self.subTest(text=text):
                self.assertEqual(gyaan.claims_in_context(previous, text), [])

    def test_charge_is_read_in_either_word_order(self):
        self.assertTrue(gyaan.claims("H⁺ par negative charge hota hai."))
        self.assertTrue(gyaan.claims("H⁺ ka charge negative hota hai."))
        self.assertEqual(gyaan.claims("H⁺ ka charge positive hota hai."), [])

    def test_a_difference_is_computed_from_the_values_the_line_states(self):
        wrong = ["Lumen ko pH 4.5 aur stroma ko pH 7.5 maan lo. Stroma ka pH minus lumen ka pH 2 hai.",
                 "Matrix ka pH 8 aur intermembrane space ka pH 7 lo; matrix ka pH minus intermembrane space ka pH −1 hai.",
                 "Lumen ko pH 4.5 aur stroma ko pH 7.5 maan lo. Lumen ka pH plus stroma ka pH 11 hai."]
        right = ["Lumen ko pH 4.5 aur stroma ko pH 7.5 maan lo. Stroma ka pH minus lumen ka pH 3 hai.",
                 "Matrix ka pH 8 aur intermembrane space ka pH 7 lo; matrix ka pH minus intermembrane space ka pH 1 hai.",
                 "Stroma ka pH minus lumen ka pH 3 hai."]                 # nothing stated to compute from
        for text in wrong:
            self.assertTrue(gyaan.claims(text), text)
        for text in right:
            self.assertEqual(gyaan.claims(text), [], text)
            self.assertEqual([x for x in sach.claims(text) if "pH said to be" in x], [], text)   # not a place's pH

    def test_how_hard_a_crossing_is_said_decides_the_claim(self):
        self.assertTrue(gyaan.claims("Bina protein ke H⁺ ka membrane paar karna aasaan hai."))
        for text in ("Protein channel ke bina H⁺ ka membrane paar karna kathin hai.",
                     "Bina kisi protein ke H⁺ ka lipid se guzarna lagbhag asambhav hai.",
                     "Bina protein ke H⁺ ka membrane se guzarna bahut mushkil hai, isliye ATP synthase chahiye."):
            self.assertEqual(gyaan.claims(text), [], text)

    def test_claims_are_read_as_records_and_judged_three_ways(self):
        cases = [("Chloroplast mein ATP synthase se H⁺ lumen se stroma tak aate hain.", "move", gyaan.SUPPORTED),
                 ("Chloroplast mein ATP synthase se H⁺ stroma se lumen tak jaate hain.", "move", gyaan.CONTRADICTED),
                 ("H⁺ lumen se stroma tak aate hain.", "move", gyaan.UNVERIFIED),           # nothing says what moves them
                 ("Matrix ka pH intermembrane space se zyada hai.", "compare", gyaan.SUPPORTED),
                 ("Matrix mein intermembrane space se zyada H⁺ hain.", "compare", gyaan.CONTRADICTED),
                 ("Ek jug ka ghol do glass mein baant do; dono ka pH utna hi rahega.", "partition", gyaan.SUPPORTED),
                 ("Ek jug ka ghol do glass mein baant do; dono ka pH gir jaayega.", "partition", gyaan.CONTRADICTED),
                 ("H⁺ 1000 guna ho jaayein to pH 3 unit gir jaata hai.", "log", gyaan.SUPPORTED),
                 ("H⁺ 1000 guna ho jaayein to pH 3 unit badh jaata hai.", "log", gyaan.CONTRADICTED),
                 ("Electrons PQ se plastocyanin tak jaate hain.", "order", gyaan.SUPPORTED),
                 ("Electrons plastocyanin se PQ tak jaate hain.", "order", gyaan.CONTRADICTED),
                 ("Krebs cycle matrix mein hota hai.", "site", gyaan.SUPPORTED),
                 ("Krebs cycle cytoplasm mein hota hai.", "site", gyaan.CONTRADICTED),
                 ("Mitochondria ki do membranes hoti hain.", "count", gyaan.SUPPORTED),
                 ("Mitochondria ki teen membranes hoti hain.", "count", gyaan.CONTRADICTED)]
        for text, relation, want in cases:
            with self.subTest(text=text):
                got = [(c["relation"], o) for c, o, _ in gyaan.outcomes(text)]
                self.assertIn((relation, want), got)
                self.assertEqual(any(x.startswith("claim ") for x in gyaan.claims(text)), want == gyaan.CONTRADICTED)
        self.assertEqual(gyaan.read("Kya H⁺ stroma se lumen tak jaate hain?"), [])               # a question
        self.assertEqual([c["relation"] for c in gyaan.read("The plus sign is not a positive charge on NADPH.")], [])

    def test_reading_and_judging_are_measured_apart(self):
        import sys
        sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1] / "tools"))
        import claim_eval
        acc = claim_eval.accuracy()
        self.assertEqual(acc["false_contradictions"], 0)
        read, total = (int(x) for x in acc["extraction"].split("/"))
        right, of = (int(x) for x in acc["verification_when_read"].split("/"))
        self.assertGreaterEqual(read / total, 0.9)
        self.assertGreaterEqual(right / of, 0.9)
        cov = claim_eval.coverage()
        self.assertEqual(cov["false_contradiction_count"], 0, cov["false_contradictions"])
        self.assertGreater(cov["lines_with_a_claim"], 0)

    def test_sach_carries_gyaan_into_the_film_checks(self):
        self.assertTrue(any(x.startswith("gyaan ") for x in sach.claims("Electron khona reduction hai.")))
        film = {"shots": [{"id": "S1", "sentences": [{"roman": "Glycolysis mitochondria mein hoti hai."}]}]}
        self.assertTrue(any(x.startswith("S1 sentence 1: gyaan place") for x in sach.words(film)))
        film = {"shots": [{"id": "S1", "sentences": [{"roman": "Lumen mein H⁺ jama hote hain."},
                                                      {"roman": "Unka charge negative hota hai."}]}]}
        self.assertTrue(any(x.startswith("S1 sentence 2: gyaan charge") for x in sach.words(film)))


if __name__ == "__main__":
    unittest.main()
