"""The soch: a line's meaning thought out once, for film, game and notes (Navin, 27 December 2026, his yes to the sample
"Chord se tangent"). A right form passes; each way a form can be incomplete or wrong is named."""
import copy
import json
import unittest
from fractions import Fraction

from bie.brain import sawaal, soch
from bie.brain.saancha import gati

COURSE = "NEET / JEE + Class 11 Physics (NCERT), Chapter 2: Motion in a Straight Line"
TEXTS = ["Dono photo ke beech gaadi ka slope hi average velocity hai.", "Ab gap ko chhota karo.", "Toh theek 4 s par velocity kitni hogi?"]
POINTS = ["2.2-k1", "2.2-k1", "2.2-k2"]
TAGS = {"vastu_kosh": [{"naam": "Gaadi"}, {"naam": "Chord"}], "duniya": [],
        "lines": [{"n": 1, "shabd": "slope", "dekhna": "chord chamke"}, {"n": 2, "shabd": "gap", "dekhna": "sire paas aayein"},
                  {"n": 3, "shabd": "4 s", "dekhna": "gaadi ruki, meter dhaka"}]}


def moment(word, what="Chord", act="chamakna", seen="chord chamke"):
    return {"shabd": word, "cheez": what, "kriya": act, "dikhe": seen}


def right() -> dict:
    return {"schema": soch.SCHEMA, "film": "h2-2x", "kiska": {"Gaadi": "gaadi", "Chord": "gaadi"}, "lines": [
        {"n": 1, "ankahi": ["Photo 3 s aur 5 s ki hain; slope 3.92 m/s hai."], "kise": {"dono": "3 s wali photo aur 5 s wali photo"},
         "pal": [moment("photo", "Gaadi", "dikhna", "do photo"), moment("slope", seen="3.92 m/s likha aaye")],
         "maan": [{"kya": "bada average", "puch": {"ausat_v": "gaadi", "t": [3, 5]}, "likho": "3.92 m/s", "screen": True}]},
        {"n": 2, "ankahi": [], "kise": {}, "pal": [dict(moment("gap", act="aana-jaana", seen="dono sire andar aayein"), tak="4 s ke paas: 0.1 s ka gap", chuna="line par dono sire abhi bhi alag dikhein")], "maan": []},
        {"n": 3, "ankahi": ["Jawab 3.84 m/s hai; abhi sirf ?"], "kise": {}, "pal": [moment("4 s", "Gaadi", "dikhna", "meter dhaka, upar ?")],
         "maan": [{"kya": "velocity (4 s)", "puch": {"v": "gaadi", "t": 4}, "likho": "3.84 m/s", "screen": False}]}],
        "baatein": [
            {"point": "2.2-k1", "kyun": [{"n": 1, "baat": "slope = upar kitna bata aage kitna"}], "galat": [], "khel": {"nahi": "agle hisse ka khel yahin se shuru"},
             "shart": "interval ke dono sire curve par hon; aage ki taraf plus",
             "notes": [{"khaana": "chitra", "kya": "ek chord, uska tikona"}]},
            {"point": "2.2-k2", "kyun": [], "galat": [{"n": 3, "soch": "gap zero rakh do", "sach": "0 bata 0 ka koi jawab nahi"}],
             "shart": "gap ghate, par zero na ho",
             "khel": {"chaal": "pal chuno", "lakshya": "4 s wali speed pakdo, sirf do photo se.", "badle": "dono photo ka samay",
                      "sahi": "gaadi chalti hai aur meter khulkar wahi number dikhata hai", "phir": "ab khamba 5 s par hai",
                      "ganit": {"lakshya": "Chord ke dono sire P ke paas lao, P ko chhode bina.", "badle": "chord ke dono sire, ungli se",
                                "sahi": "zoom par chord aur curve ek ho jaate hain"},
                      "galtiyan": [{"kare": "dono photo khambe ke baad", "dikhe": "gaadi aage nikli, number bada", "wajah": "4 s beech mein nahi"},
                                   {"kare": "photo bahut door", "dikhe": "khambe par number alag", "wajah": "gap bada, beech mein speed badli"}]},
             "notes": [{"khaana": "khud chalao", "kya": "gap ka slider"}]}]}


class Soch(unittest.TestCase):
    model = gati.for_heading("2.2", COURSE)

    def wrong(self, change) -> str:
        form = right()
        change(form)
        return "\n".join(soch.check(form, TAGS, TEXTS, POINTS, self.model))

    def test_per_second_square_is_an_acceleration(self):
        self.assertEqual(soch.numbers("Har second 1 metre per second square, aur 3 metre per second."), [(1, "metre per second square"), (3, "metre per second")])
        self.assertEqual(soch.ikai("metre per second square"), soch.ikai("m/s²"))

    def test_a_whole_form_passes(self):
        self.assertEqual(soch.check(right(), TAGS, TEXTS, POINTS, self.model), [])
        self.assertEqual(soch.ginti(right())["chhupe"], 1)

    def test_a_thing_that_moves_says_how_far(self):
        # BIE's first filling (27 December 2026): "patti kai kadamon mein sikude" left the maker to guess how small
        tak = lambda **new: self.wrong(lambda f: f["lines"][1]["pal"][0].update(new))
        self.assertIn("aana-jaana needs tak", tak(tak=""))
        self.assertIn("leaves the maker to guess", tak(tak="kai kadamon mein aur chhota"))
        self.assertIn("0.1 s in tak is worked out nowhere", tak(chuna=""))
        self.assertEqual(tak(tak="Khamba", chuna=""), "")                       # a named place is enough
        self.assertEqual(tak(tak="4 s", chuna=""), "")                           # so is a number the film already has
        self.assertEqual(self.wrong(lambda f: f["lines"][1]["pal"][0].update(kriya="chamakna", tak="", chuna="")), "")

    def test_what_a_learner_reads_is_in_the_words_he_knows(self):
        self.assertIn("'bindu': say point", self.wrong(lambda f: f["baatein"][0]["notes"][0].update(kya="do bindu, unki chord")))
        self.assertIn("say slope", self.wrong(lambda f: f["baatein"][1]["khel"].update(sahi="line ka jhukaav meter se milta hai")))

    def test_a_condition_the_line_states_is_in_the_shart(self):
        lines = {7: "Yeh formula sirf patle lens par sach hai."}
        self.assertEqual(soch.gum_shart("lens patla ho; doori lens ke beech se", {7: "Yeh formula sirf patla lens par sach hai."}), [])
        self.assertEqual(soch.gum_shart("roshni axis ke paas chale", lines), [(7, "patle lens")])
        self.assertEqual(soch.gum_shart("roshni ho", {1: "Starch sirf hare hisson mein bana.", 2: "Enzyme sirf apne substrate par hi kaam karta hai."}),
                         [(2, "apne substrate")])
        self.assertEqual(soch.gum_shart("", {1: "Meter sirf speed batata hai, direction nahi."}), [])

    def test_the_book_tells_which_heading_2_2_it_is(self):
        self.assertEqual(self.model["id"], gati.lao("keph102_2_2")["id"])
        self.assertIsNone(gati.for_heading("2.2", "Class 11 Chemistry (NCERT), Chapter 2: Structure of Atom"))
        self.assertIn("ausat_v", gati.puchne_ke_tareeke(self.model))

    def test_every_number_is_worked_out_by_code(self):
        def said(form, n, value):
            form["lines"][n - 1]["maan"][0]["likho"] = value
        self.assertIn("it comes to 3.92, not 3.29", self.wrong(lambda f: said(f, 1, "3.29 m/s")))
        self.assertIn("its unit is m/s, not m", self.wrong(lambda f: said(f, 1, "3.92 m")))
        self.assertIn("say how it is worked out", self.wrong(lambda f: f["lines"][0]["maan"][0].pop("puch")))
        self.assertIn("4.88 m/s is worked out nowhere", self.wrong(lambda f: f["lines"][1]["ankahi"].append("4 s se 5 s ka average 4.88 m/s hai.")))
        self.assertIn("cannot answer", self.wrong(lambda f: f["lines"][0]["maan"][0].update(puch={"v": "rail", "t": 4})))

    def test_a_sum_is_only_numbers(self):
        self.assertEqual(soch.ganit("7.84 ÷ 2"), (Fraction("3.92"), None))
        self.assertEqual(soch.ganit("0.08 m/s^3 × (4 s)^3 - 5 m"), (Fraction("0.12"), {"L": 1}))
        self.assertEqual(soch.ganit("4-0.2"), soch.ganit("4 − 0.2"))
        self.assertEqual(soch.ganit("√(2 × 45 m ÷ 10 m/s²)"), (Fraction(3), {"T": 1}))              # a root, and of the unit too
        self.assertAlmostEqual(float(soch.ganit("(3.92 m/s ÷ 0.24 m/s^3) ^ 0.5")[0]), 4.0415, 4)
        for bad in ("(9 m) ^ 0.5", "(-4) ^ (1/2)"):
            with self.assertRaises(ValueError):
                soch.ganit(bad)
        for bad in ("__import__('os')", "a + 1", "9^9^9", "1 ÷ 0", ""):
            with self.assertRaises(ValueError):
                soch.ganit(bad)
        # another subject has no motion model: the same form, its own sum
        mole = {"kya": "HCl", "hisaab": "0.1 mol/L * 10 mL", "likho": "0.001 mol", "screen": True}
        self.assertEqual(soch.maan_problems(mole), [])
        self.assertEqual(soch.maan_problems({"kya": "average", "hisaab": "200 km / 4 h", "likho": "50 km/h", "screen": True}), [])
        self.assertEqual(soch.maan_problems({"kya": "zoom", "hisaab": "5 * 10", "likho": "50 guna", "screen": True}), [])
        # the unit is worked out with the number (Astra's form study, 27 December 2026)
        for sum_, said, why in (("200 km * 4 h", "800 km/h", "does not come out in km/h"), ("0.1 * 10 / 1000", "0.001 mol", "with its units"),
                                ("2 m + 3 s", "5 m", "unlike units"), ("200 km / 4 h", "50 m/s", "it comes to 13.8889, not 50")):
            self.assertIn(why, " ".join(soch.maan_problems({"kya": "x", "hisaab": sum_, "likho": said, "screen": True})))
        self.assertIn("this heading has none", " ".join(soch.maan_problems(dict(mole, puch={"v": "gaadi", "t": 4}))))

    def test_what_a_word_points_at_is_named(self):
        self.assertIn('the line says "dono"', self.wrong(lambda f: f["lines"][0].update(kise={})))
        self.assertIn("names fewer", self.wrong(lambda f: f["lines"][0].update(kise={"dono": "photo"})))
        ghera = {"ankahi": [], "kise": {}, "pal": [], "maan": []}
        self.assertNotIn("chaaron", " ".join(soch.line_problems(ghera, {}, "Uske chaaron taraf ek ghera hai.", set(), set())))
        self.assertIn('says "chaaron"', " ".join(soch.line_problems(ghera, {}, "Chaaron gende upar gayi.", set(), set())))

    def test_a_moment_is_on_a_word_of_the_line_in_the_order_spoken(self):
        self.assertIn("is not in the line", self.wrong(lambda f: f["lines"][1]["pal"].append(moment("tangent"))))
        self.assertIn("keep the order spoken", self.wrong(lambda f: f["lines"][0]["pal"].reverse()))
        self.assertIn("not in the vastu-kosh", self.wrong(lambda f: f["lines"][1]["pal"][0].update(cheez="Rail")))
        self.assertIn("no moment is on that word", self.wrong(lambda f: f["lines"][0]["pal"].pop()))
        twice = "Jab P chale, tab P ruke."
        row = {"ankahi": [], "kise": {}, "maan": [], "pal": [moment("P"), moment("chale"), moment("P")]}
        self.assertEqual(soch.line_problems(row, {"shabd": "chale"}, twice, {"Chord"}, {"chamakna"}), [])

    def test_a_number_held_back_stays_back(self):
        self.assertIn("held back since line 3", self.wrong(lambda f: f["lines"][2]["pal"][0].update(dikhe="meter par 3.84 m/s")))
        # 4 s is not 4 m/s, and a number once shown is not hidden again
        self.assertEqual(self.wrong(lambda f: f["lines"][2]["maan"].append({"kya": "gol", "hisaab": "4 m/s", "likho": "4 m/s", "screen": False})), "")

        def shown(form):
            form["lines"][2]["maan"].append({"kya": "bada average", "hisaab": "3.92 m/s", "likho": "3.92 m/s", "screen": False})
            form["lines"][2]["pal"][0]["dikhe"] = "3.92 m/s halka dikhe"
        self.assertEqual(self.wrong(shown), "")

        # a number the learner was asked for is free once the voice says it (2.2's table: held on line 6, said on line 39)
        texts = [*TEXTS, "Velocity 3.84 m/s nikli."]
        tags = dict(TAGS, lines=[*TAGS["lines"], {"n": 4, "shabd": "nikli", "dekhna": "3.84 m/s"}])
        form = right()
        form["lines"].append({"n": 4, "ankahi": [], "kise": {}, "maan": [], "pal": [moment("nikli", "Gaadi", "naapna", "meter khule: 3.84 m/s")]})
        self.assertEqual(soch.check(form, tags, texts, [*POINTS, "2.2-k2"], self.model), [])
        self.assertIn("before he has found it", self.wrong(lambda f: f["baatein"][1]["khel"].update(lakshya="3.84 m/s speed pakdo.")))

    def test_whose_each_thing_is_is_said_and_never_guessed(self):
        # 2.2f: the ball's lines, and "Graph", "Teer" that name nobody: a join that kept the last thing drew the car's graph
        self.assertIn("kiska: an object that says whose each thing is", self.wrong(lambda f: f.pop("kiska")))
        self.assertIn("kiska: whose are Chord?", self.wrong(lambda f: f["kiska"].pop("Chord")))
        self.assertIn("kiska: Chord: 'gola' is not a thing of the motion model", self.wrong(lambda f: f["kiska"].update(Chord="gola")))
        self.assertIn("line 1: kiska 'gola' is not", self.wrong(lambda f: f["lines"][0]["pal"][0].update(kiska="gola")))
        ball = lambda f: f["lines"][0]["pal"][0].update(kiska="cheez") or f["lines"][0]["pal"][1].update(kiska="cheez")
        self.assertIn("line 1: maan bada average asks about gaadi, and what the line shows is cheez's", self.wrong(ball))
        self.assertEqual(self.wrong(lambda f: f["lines"][1]["pal"][0].update(kiska="cheez")), "")      # another's on one line, said there
        self.assertIn("what the line shows is nobody's", self.wrong(lambda f: f["kiska"].update(Gaadi="", Chord="")))
        self.assertEqual(soch.malik({"kiska": {"Teer": "plus"}}, {"cheez": "Teer"}), "plus")
        self.assertEqual(soch.malik({"kiska": {"Teer": "plus"}}, {"cheez": "Teer", "kiska": "minus"}), "minus")
        self.assertEqual(soch.malik_problems({"lines": [{"n": 1, "pal": [{"cheez": "Mitochondria"}]}]}, None), [])    # no motion, nothing asked

    def test_a_number_the_voice_says_is_seen(self):
        def lost(line, *moments, maan=(), dekhna=""):
            return soch.bola_nahi_dikha({"pal": list(moments), "maan": list(maan)}, {"dekhna": dekhna}, line)
        line = "Zameen se gend 25 + 20 = 45 m ki height par hai."
        rise = {"kya": "launch se rise", "hisaab": "20 m", "likho": "20 m", "screen": True}
        self.assertEqual(lost(line, moment("45 m", seen="patti 25 m par 20 m jod kar 45 m tak")), [])
        self.assertEqual(lost(line, moment("45 m", seen="hisaab 20 m par khule"), maan=[rise]), ["45 m", "25"])     # a right sum of the wrong height
        self.assertEqual(lost("Ab 18 bulbule nikle.", moment("18", seen="ginti ka khaana badle")), [])              # the word itself is the number
        self.assertEqual(lost("Ab 18 bulbule nikle.", moment("bulbule", seen="bulbule upar jaayein")), ["18"])
        self.assertEqual(lost("Ab 18 bulbule nikle.", moment("bulbule", seen="bulbule upar jaayein"), dekhna="ginti 18 par"), [])
        self.assertEqual(lost("Gaadi 3 s par thi.", moment("Gaadi", seen="gaadi ruke"), maan=[{"puch": {"x": "gaadi", "t": 3}, "likho": "2.16 m", "screen": True}]), [])
        self.assertEqual(lost("Uska jawab 12 m hai.", moment("jawab", seen="? hate"), maan=[{"hisaab": "12 m", "likho": "12 m", "screen": False}]), ["12 m"])
        self.assertEqual(lost("20 ka square 400 hua.", moment("square", seen="20 × 20, phir 400 m²/s²")), [])
        # not numbers of the story: a name, a power, a formula's letters, a bare 0
        self.assertEqual(lost("Table 2.1 mein x = 0.08 t³ aur Δt/2 hai, v₀² bhi; CO₂ aur C₄ 0 se chalte hain.", moment("mein")), [])
        texts = ["3 s aur 5 s ki photo ke beech gaadi ka slope hi average velocity hai.", *TEXTS[1:]]
        self.assertEqual(soch.check(right(), TAGS, texts, POINTS, self.model), [])                                  # the model was asked at 3 s and 5 s
        texts[0] = "3 s aur 6 s ki photo ke beech gaadi ka slope hi average velocity hai."
        self.assertIn("the voice says 6 s and nothing shows it", " ".join(soch.check(right(), TAGS, texts, POINTS, self.model)))

    def test_a_game_has_one_aim_and_a_world_that_answers(self):
        self.assertIn("lakshya is one sentence", self.wrong(lambda f: f["baatein"][1]["khel"].update(lakshya="Photo lo. Speed pakdo.")))
        self.assertIn("at least two wrong tries", self.wrong(lambda f: f["baatein"][1]["khel"]["galtiyan"].pop()))
        self.assertIn("what the world then does", self.wrong(lambda f: f["baatein"][1]["khel"]["galtiyan"][0].update(dikhe="")))
        self.assertIn("its own wajah", self.wrong(lambda f: f["baatein"][1]["khel"]["galtiyan"][0].update(wajah="gap bada, beech mein speed badli")))
        self.assertIn("asked again", self.wrong(lambda f: f["baatein"][1]["khel"].pop("phir")))

    def test_a_game_is_played_in_an_example_first_and_seen_in_mathematics_second(self):
        def khel(**new):
            return self.wrong(lambda f: f["baatein"][1]["khel"].update(**new))
        self.assertIn("once more on its graph", self.wrong(lambda f: f["baatein"][1]["khel"].pop("ganit")))
        self.assertIn("lakshya says 'Chord'", khel(lakshya="Chord ko P par tangent bana do, P ko chhode bina."))
        self.assertIn("ganit lakshya", khel(ganit={"badle": "x", "sahi": "y"}).replace("ganit: ", "ganit "))
        self.assertIn("same lakshya", khel(ganit={"lakshya": "4 s wali speed pakdo, sirf do photo se.", "badle": "photo", "sahi": "meter khulta hai"}))
        self.assertEqual(khel(ganit={"nahi": "is baat ka koi graph ya formula nahi"}), "")
        self.assertIn("shart is empty", self.wrong(lambda f: f["baatein"][1].update(shart="")))
        self.assertIn("is not in the list", self.wrong(lambda f: f["baatein"][1]["khel"].update(chaal="tap karo")))

    def test_notes_do_not_carry_the_script(self):
        self.assertIn("is the script's own line", self.wrong(lambda f: f["baatein"][0]["notes"][0].update(kya=TEXTS[0])))

    def test_nothing_is_left_out_or_told_two_ways(self):
        self.assertIn("lines missing: [2]", self.wrong(lambda f: f["lines"].pop(1)))
        self.assertIn("baatein: 2.2-k2 is missing", self.wrong(lambda f: f["baatein"].pop()))

        def two(form):
            form["lines"][1]["maan"] = [{"kya": "bada average", "hisaab": "3.9 m/s", "likho": "3.9 m/s", "screen": True}]
        self.assertIn("3.9 m/s here, 3.92 m/s on line 1", self.wrong(two))

    def test_a_form_filled_but_not_thought_out_is_caught(self):
        # Astra's 2.2 (27 December 2026): one sentence on 200 of 201 lines, 109 cues on the first word, and its checks passed
        texts = [f"Yeh line number {w} hai aur gaadi chalti hai" for w in "ek do teen char paanch chhe".split()]
        rows = [{"n": n, "ankahi": ["Dekho dhyaan se."], "pal": [moment("Yeh", seen="chord curve par sikude")]} for n in range(1, 7)]
        said = "\n".join(soch.khokhla(rows, texts))
        for want in ("the same picture", "the same ankahi", "everything happens on the first word"):
            self.assertIn(want, said)
        good = [{"n": n, "ankahi": [], "pal": [moment("gaadi", seen=f"gaadi {n} par")]} for n in range(1, 7)]
        self.assertEqual(soch.khokhla(good, texts), [])

    def test_a_name_is_not_a_quantity(self):
        self.assertEqual(soch.numbers("Table 2.1 aur Fig. 2.1 mein 3 gaadi"), [])
        self.assertEqual(soch.numbers("−24.0 m s⁻¹ aur 4 s"), [(Fraction(-24), "m s⁻¹"), (Fraction(4), "s")])

    def test_the_example_the_writer_learns_from_is_right(self):
        lists = sawaal.load()
        tags = json.loads((sawaal.NAMUNA_TAGS / "11.6.3a.json").read_text(encoding="utf-8"))
        form = json.loads((sawaal.NAMUNA_TAGS / "soch-11.6.3a.json").read_text(encoding="utf-8"))
        rows, kosh = {r["n"]: r for r in tags["lines"]}, {v["naam"] for v in tags["vastu_kosh"]}
        for row in form["lines"]:
            self.assertEqual(soch.line_problems(row, rows[row["n"]], rows[row["n"]]["says"], kosh, set(sawaal.names(lists, "kriya"))), [], row["n"])
        said = {n: rows[n]["says"] for n in range(30, 47)}
        for baat in copy.deepcopy(form["baatein"]):
            self.assertEqual(soch.baat_problems(baat, said, set(sawaal.names(lists, "chaal")), set(sawaal.names(lists, "khaana")), []), [])


if __name__ == "__main__":
    unittest.main()
