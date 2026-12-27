"""The shared model of a process (bie/brain/saancha, register 2.2): true by its own checks, and any fault put into it is
caught."""
import copy
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import gyaan, pehchaan, saancha  # noqa: E402

M, I, B = "koshika.matrix", "koshika.intermembrane-space", "koshika.inner-mitochondrial-membrane"
# another subject, the same engine: nothing here is biology
WATER = {"schema": saancha.SCHEMA, "id": "paani", "heading": ["1.2"],
         "jagahen": {"samudra": {}, "hawa": {}, "zameen": {}},
         "cheezein": {"paani": {"naam": "Paani", "sutra": "H2O", "aaya": "samudra mein bhara hua"}, "bhaap": {"naam": "Bhaap", "sutra": "H2O"}, "suraj": {"naam": "Suraj", "machine": True}},
         "shuru": {"paani@samudra": 3}, "nateeja": ["paani@zameen"],
         "kadam": [{"id": "udna", "kaun": "suraj", "leta": {"paani@samudra": 1}, "deta": {"bhaap@hawa": 1}},
                   {"id": "barasna", "leta": {"bhaap@hawa": 1}, "deta": {"paani@zameen": 1}}]}


class TheBooksEts(unittest.TestCase):
    def setUp(self):
        self.m = copy.deepcopy(saancha.lao("shwasan_ets"))

    def test_the_model_holds(self):
        for name in saancha.sab():
            self.assertEqual(saancha.jaanch(saancha.lao(name)), [], name)

    def test_a_wrong_fact_put_into_it_is_caught(self):
        step = lambda m, i: next(s for s in m["kadam"] if s["id"] == i)
        faults = {
            "one water from one O₂": lambda m: step(m, "cytc-o2")["deta"].update({f"anu.water@{M}": 1}),
            "complex I pumps 3": lambda m: step(m, "nadh-uq")["deta"].update({f"kan.h-plus@{I}": 3}),
            "one cytochrome c takes both electrons": lambda m: (step(m, "uqh2-cytc")["leta"].update({f"koshika.cytochrome-c@{I}": 1}),
                                                                step(m, "uqh2-cytc")["deta"].update({f"koshika.cytochrome-c-bhara@{I}": 1})),
            "ATP without phosphate": lambda m: step(m, "atp-banna")["leta"].pop(f"anu.phosphate@{M}"),
            "a neutral NAD": lambda m: m["cheezein"]["anu.nad-plus"].update(charge=0),
            "UQ never filled": lambda m: m["kadam"].remove(step(m, "nadh-uq")) or m["kadam"].remove(step(m, "fadh2-uq")),
            "the book's 4 H⁺ at III read as 2": lambda m: m["kitab"][1].update(kitna=2),
            "a thing of no place": lambda m: step(m, "atp-banna")["deta"].update({"anu.atp@koshika.lumen": 1}),
        }
        for name, fault in faults.items():
            m = copy.deepcopy(self.m)
            fault(m)
            self.assertTrue(saancha.jaanch(m), name)

    def test_it_agrees_with_the_science_bie_already_holds(self):
        side = {"ims": I, "matrix": M}
        for step in self.m["kadam"]:
            out = step["deta"].get(f"kan.h-plus@{side[gyaan.HIGH_SIDE['mitochondria']]}", 0)
            if step.get("kaun") == "koshika.atp-synthase":
                self.assertEqual((out, step["deta"][f"kan.h-plus@{side[gyaan.LOW_SIDE['mitochondria']]}"]), (0, 4))
            elif step["id"] in ("nadh-uq", "uqh2-cytc", "cytc-o2"):
                self.assertGreater(out, 0)
        self.assertFalse([t for t in self.m["cheezein"] if t not in pehchaan.book()["by_id"]])     # the ids every output uses
        self.assertFalse([p for p in self.m["jagahen"] if p not in pehchaan.book()["by_id"]])

    def test_the_books_two_counts_are_both_told(self):
        nadh = next(f for f in self.m["kitab"] if f["kya"] == "ek NADH se ATP")
        self.assertEqual((nadh["kitna"], saancha.naap(self.m, nadh)), (3, 2.5))
        self.assertIn("2.5", nadh["farak"])
        m = copy.deepcopy(self.m)
        next(f for f in m["kitab"] if f["kya"] == "ek NADH se ATP").pop("farak")
        self.assertTrue(any("ek NADH se ATP" in x for x in saancha.jaanch(m)))       # a difference is never left unsaid

    def test_what_if(self):
        three = saancha.agar(self.m, band=["koshika.complex-iii"])
        self.assertIn("cytc-o2", three["ruke"])
        self.assertIn(f"koshika.ubiquinol@{B}", three["jama"])                        # filled, with nowhere to give
        self.assertIn(f"anu.atp@{M}", three["kam"])
        air = saancha.agar(self.m, bina=["anu.oxygen"])
        self.assertIn(f"koshika.cytochrome-c-bhara@{I}", air["jama"])
        one = saancha.agar(self.m, band=["koshika.complex-i"])
        self.assertEqual(one["ruke"], ["nadh-uq"])                                     # FADH₂'s road stays open
        self.assertGreater(saancha.chalao(self.m, band=["koshika.complex-i"])["hai"].get(f"anu.atp@{M}", 0), 0)

    def test_where_a_thing_comes_from(self):
        self.assertEqual(saancha.kahan_se(self.m, "koshika.ubiquinol"), [("nadh-uq", "koshika.complex-i"), ("fadh2-uq", "koshika.complex-ii")])
        self.assertEqual(saancha.kahan_se(self.m, "anu.oxygen"), [])                   # the process starts with it
        self.assertEqual(saancha.raasta(self.m)[0], ["anu.nadh", "koshika.ubiquinol"])


    def test_every_what_if_asks_something(self):
        for q in self.m["agar"]:
            self.assertTrue(saancha.agar(self.m, band=q.get("band") or (), bina=q.get("bina") or ())["ruke"], q["sawaal"])
        self.m["agar"].append({"sawaal": "Glucose na ho to?", "bina": ["anu.glucose"]})
        self.assertTrue(saancha.jaanch(self.m))

    @unittest.skipUnless(shutil.which("node"), "node is not here")
    def test_the_pages_engine_is_the_same_engine(self):
        cases = []
        for m in [saancha.lao(n) for n in saancha.sab()] + [WATER]:
            machines = [k for k, v in m["cheezein"].items() if v.get("machine")]
            starts = sorted({k.split("@")[0] for k in m["shuru"]})
            cases += [(m, [], [])] + [(m, [x], []) for x in machines] + [(m, [], [x]) for x in starts]
        js = ("const S=require(process.argv[1]);const c=JSON.parse(require('fs').readFileSync(0));"
              "console.log(JSON.stringify(c.map(([m,b,n])=>({c:S.chalao(m,null,b,n),a:S.agar(m,b,n)}))))")
        got = json.loads(subprocess.run(["node", "-e", js, str(ROOT / "bie/brain/saancha/chalao.js")], input=json.dumps(cases),
                                        capture_output=True, text=True, check=True).stdout)
        for (m, band, bina), page in zip(cases, got):
            run = saancha.chalao(m, band=band, bina=bina)
            self.assertEqual((page["c"]["ghatna"], page["c"]["hai"], page["c"]["ruke"]),
                             ([g["kadam"] for g in run["ghatna"]], run["hai"], run["ruke"]), (m["id"], band, bina))
            self.assertEqual(page["a"], saancha.agar(m, band=band, bina=bina), (m["id"], band, bina))


    def test_the_page_runs_a_model_that_holds_and_no_other(self):
        from tools import saancha_page
        html = saancha_page.page(self.m, "ETS <1>")
        self.assertIn("<title>ETS &lt;1></title>", html)
        self.assertNotIn("/*MODEL*/null", html)
        self.assertIn('"model": 2.5', html)
        self.m["kadam"][0]["kehna"] = "</script><b>"                                     # words of a model are never markup
        self.assertNotIn("</script><b>", saancha_page.page(self.m))
        self.m["kadam"][0]["deta"].pop(f"anu.nad-plus@{M}")
        self.assertRaises(ValueError, saancha_page.page, self.m)


class Questions(unittest.TestCase):
    """Questions whose answers the model works out (bie/brain/saancha/sawaal.py)."""

    def setUp(self):
        self.m = copy.deepcopy(saancha.lao("shwasan_ets"))

    def test_one_right_option_and_every_wrong_one_wrong_by_the_same_run(self):
        from bie.brain.saancha import sawaal
        made = sawaal.banao(self.m)
        self.assertGreaterEqual(len(made), 18)
        self.assertEqual({q["kism"] for q in made}, {"agar-jama", "agar-chalega", "banna", "raasta", "ginti"})
        self.assertEqual(len({q["id"] for q in made}), len(made))
        for q in made:
            self.assertEqual(len(set(q["options"])), len(q["options"]), q["id"])
            self.assertTrue(q["kyun"], q["id"])
            if q["kism"] == "agar-jama":
                more = {saancha.naam(self.m, k).split(" (")[0] for k in saancha.agar(self.m, band=q["band"], bina=q["bina"])["jama"]}
                for i, o in enumerate(q["options"]):
                    if i != q["sahi"] and not o.startswith("Cytochrome c"):
                        self.assertNotIn(o.split(" (")[0], more, q["id"])
        self.assertGreater(len({q["sahi"] for q in made}), 2)                          # the right one is not always first

    def test_what_a_cell_does_in_the_long_run(self):
        from bie.brain.saancha import sawaal
        self.assertTrue(all(sawaal.chalta(self.m).values()))
        self.assertFalse(any(sawaal.chalta(self.m, band=["koshika.complex-iii"]).values()))      # NADH fills the last UQ, then stops
        self.assertFalse(any(sawaal.chalta(self.m, bina=["anu.oxygen"]).values()))
        one = sawaal.chalta(self.m, band=["koshika.complex-i"])
        self.assertEqual([s for s, on in one.items() if not on], ["nadh-uq"])                    # FADH₂'s road goes on
        got = {q["id"]: q["options"][q["sahi"]] for q in sawaal.banao(self.m)}
        self.assertEqual(got["agar-jama.4"], "NADH")
        self.assertEqual(got["agar-jama.5"], "H⁺ (Intermembrane space mein)")
        self.assertEqual(got["raasta.anu.nadh"], "NADH → UQH₂ → Cytochrome c → O₂")

    def test_a_games_maker_gets_the_model_and_its_questions(self):
        from bie.brain.saancha import sawaal
        import sys as _s
        _s.path.insert(0, str(ROOT / "tools"))
        import vm_claude_khel
        self.assertIn("{model}", vm_claude_khel.PLAN)
        self.assertIn("model.md", vm_claude_khel.MODEL)
        text = sawaal.likha(self.m)
        self.assertIn("- Complex I ruk jaaye? Uske saamne kya jama hota jaata hai? SAHI: NADH. GALAT: ", text)
        self.assertNotRegex(text.split("KYUN")[0], r"(?i)kitab|ncert")                 # no question names the book

    def test_an_old_question_is_caught_when_its_model_is_mended(self):
        from bie.brain.saancha import sawaal
        old = sawaal.banao(self.m)
        self.assertEqual(sawaal.jaancho(self.m, old), [])
        old[0] = dict(old[0], sahi=(old[0]["sahi"] + 1) % len(old[0]["options"]))
        self.assertTrue(any("the model says" in x for x in sawaal.jaancho(self.m, old)))
        self.m["agar"].pop()
        self.assertTrue(any("no longer asks" in x for x in sawaal.jaancho(self.m, old)))


class WhyHowChain(unittest.TestCase):
    """The chain of a line from its heading's model (bie/brain/saancha/kadi.py, register 2.10)."""
    m = saancha.lao("shwasan_ets")
    LINES = {   # lines of BIE's two scripts of 12.4.2, and the step each speaks of, read by hand
        "NADH apne do electron dekar NAD⁺ ban jaata hai.": "nadh-uq",
        "Phir complex I yeh electron ubiquinone ko de deta hai, jo inner membrane ke andar hi rehta hai.": "nadh-uq",
        "Neeche complex II hai, jahan succinate se fumarate banta hai.": "succinate-fad",
        "FADH₂ ke electron complex II ke darwaze se aate hain, aur complex I ko chhod kar seedhe UQ par pahunchte hain.": "fadh2-uq",
        "Uske electron complex III se hote hue cytochrome c tak jaate hain.": "uqh2-cytc",
        "Dekho, O₂ yahan electron ke saath matrix ke H⁺ bhi le leti hai, aur paani ban jaata hai.": "cytc-o2",
        "Yeh ADP aur inorganic phosphate, yaani Pᵢ, ko jod kar ATP banata hai.": "atp-banna",
        # about no one step
        "Raaste mein complex I, III aur IV matrix ke H⁺ ko inter-membrane space mein pump karte hain.": "",
        "FADH₂ ke electron complex I chhod dete hain, toh unse 4 + 2 = 6 H⁺ jaate hain.": "",
        "Gamle mein hamesha paani bhara rahe, toh mitti ki hawa nikal jaati hai, aur jadon ko O₂ bahut kam milti hai.": "",
        "Mitchell ko 1978 mein Nobel mila.": "",
    }

    def test_the_step_a_line_speaks_of(self):
        from bie.brain.saancha import kadi
        for line, sid in self.LINES.items():
            self.assertEqual(kadi.kadam_of(self.m, line), sid, line)

    def test_every_thing_of_a_step_has_where_from_and_where_to(self):
        from bie.brain.saancha import kadi
        for s in self.m["kadam"]:
            c = kadi.kadi(self.m, s["id"])
            self.assertTrue(c["kyun"] and c["kisne"] and c["kitab"], s["id"])
            self.assertTrue(all(c["kahan_se"].values()) and all(c["kahan_gaya"].values()), c)
        self.assertEqual(kadi.kadi(self.m, "uqh2-cytc")["kahan_se"]["UQH₂"], "Complex I ya Complex II se")

    def test_navins_question(self):
        # Navin, 22 December 2026: a child asks "phosphate kahan se aaya?" and the answer is there the same moment
        from bie.brain.saancha import kadi
        self.assertEqual(kadi.jawab(self.m, "phosphate", "ATP synthase ADP aur phosphate ko jodta hai."), "Pᵢ cell ne jo ATP kharch kiya, usse aata hai.")
        self.assertEqual(kadi.jawab(self.m, "O₂"), "O₂ saans ki hawa se aata hai.")
        self.assertEqual(kadi.jawab(self.m, "ATP"), "ATP ATP synthase par banta hai.")
        self.assertEqual(kadi.jawab(self.m, "Mitchell"), "")

    def test_the_film_carries_the_chain_on_its_own_line_only(self):
        # register 2.11: the unsaid opens on a tap, and is never on the screen by itself (Dikhaya = bola)
        from bie.brain import studio_film
        from bie.brain.saancha import kadi
        lines = ["Ab ek purani baat yaad karo.", "Uske electron complex III se hote hue cytochrome c tak jaate hain."]
        film = {"title": "T", "shots": [{"id": f"S{i}", "place": "W", "visual": {"kind": "image"}, "sentences": [{"roman": x}]} for i, x in enumerate(lines)],
                "kadi": json.loads(json.dumps(kadi.film_ki_kadiyan(self.m, lines)))}
        data = studio_film.player_data(film, images={}, audio={}, chapter="12", question={})
        self.assertNotIn("kadi", data["shots"][0]["sentences"][0])
        self.assertEqual(data["shots"][1]["sentences"][0]["kadi"]["kisne"], "Complex III")
        page = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        self.assertIn('<button id="why" hidden>', page)

    def test_a_thing_used_from_the_start_says_where_it_came_from(self):
        m = copy.deepcopy(self.m)
        m["cheezein"]["anu.phosphate"].pop("aaya")
        self.assertTrue(any("where it came from" in x for x in saancha.jaanch(m)))


class LinesAgainstTheModel(unittest.TestCase):
    def test_a_lines_hisaab_is_held_to_the_step(self):
        m = saancha.lao("shwasan_ets")
        self.assertEqual(saancha.milao(m, {"NADH": 1, "UQ": 1}, {"NAD⁺": 1, "UQH₂": 1}), [])
        self.assertEqual(saancha.milao(m, {"O₂": 1, "H⁺": 8}, {"Paani": 2}), [])
        self.assertEqual(saancha.milao(m, {"O₂": 1, "H⁺": 4}, {"Paani": 2}), [])       # the four that become water, not the pumped
        self.assertEqual(saancha.milao(m, {"NADH": 1, "H⁺": 1, "UQ": 1}, {"NAD⁺": 1, "UQH₂": 1}), [])
        self.assertTrue(saancha.milao(m, {"O₂": 1, "H⁺": 2}, {"Paani": 2}))
        self.assertTrue(any("model has 2 with 1" in x for x in saancha.milao(m, {"O₂": 1}, {"H₂O": 1})))
        self.assertTrue(any("backwards" in x for x in saancha.milao(m, {"ATP": 1}, {"ADP": 1, "Pᵢ": 1})))
        self.assertTrue(any("is not made here" in x for x in saancha.milao(m, {"NADH": 1, "UQ": 1}, {"FAD": 1, "UQH₂": 1})))
        self.assertEqual(saancha.milao(m, {"Starch": 1}, {"Glucose": 3}), [])         # not this model's business

    def test_a_films_chhaya_is_read_by_its_heading(self):
        rows = [{"n": 3, "kriya": "judna", "hisaab": {"pehle": {"O₂": 1}, "baad": {"H₂O": 1}}}]
        self.assertTrue(saancha.film_jaanch({"heading": "12.4.2", "lines": rows})[0].startswith("line 3: Complex IV"))
        self.assertEqual(saancha.film_jaanch({"heading": "12.6", "lines": rows}), [])


    def test_a_writer_gets_the_model_in_a_few_lines(self):
        text = saancha.brief(saancha.lao("shwasan_ets"))
        self.assertIn("1. NADH se UQ [Complex I (NADH dehydrogenase)]: NADH (Matrix) + UQ (Inner mitochondrial membrane) + 5 H⁺ (Matrix) → ", text)
        self.assertIn("- ek NADH se ATP: kitab 3.", text)
        self.assertLess(len(text), 2600)
        import sys as _s
        _s.path.insert(0, str(ROOT / "tools"))
        import vm_claude_tags
        self.assertIn(text, vm_claude_tags.MODEL.format(model=text))

    def test_the_films_corner_says_the_origin_the_model_knows(self):
        from bie.brain import chhaya_film
        chhaya = {"heading": "12.4.2", "duniya": [{"naam": "W", "scale": "anu"}], "vastu_kosh": [], "lines": []}
        w = chhaya_film.Writer(chhaya, {"worlds": {"W": {"at": {}}}}, [])
        self.assertEqual(w.came({"at": {}}, {"duniya": "W"}, [50, 50], "NAD⁺"), "Complex I se")
        self.assertEqual(w.came({"at": {}}, {"duniya": "W"}, [50, 50], "Oxygen", ()), "saans ki hawa se")
        self.assertEqual(w.came({"at": {}}, {"duniya": "W"}, [50, 50], "Starch", ()), "")          # not of the model: nothing guessed
        w = chhaya_film.Writer(dict(chhaya, heading="12.6"), {"worlds": {"W": {"at": {}}}}, [])
        self.assertNotEqual(w.came({"at": {}}, {"duniya": "W"}, [50, 50], "NAD⁺"), "Complex I se")


class AnySubject(unittest.TestCase):
    def wrong(self, change, model=WATER):
        m = copy.deepcopy(model)
        change(m)
        return "\n".join(saancha.jaanch(m))

    def test_who_does_a_step_and_where_it_ends(self):
        # atoms and charge are kept in every one of these (GPT-6.3 Astra's third task, 27 December 2026)
        self.assertIn("Badal: in the model, and no step is done by it", self.wrong(lambda m: m["cheezein"].update(badal={"naam": "Badal", "machine": True})))
        self.assertIn("Paani does it, and is not in it", self.wrong(lambda m: m["kadam"][1].update(kaun="paani", deta={"bhaap@zameen": 1})))
        self.assertIn("nateeja: Paani at zameen is not made", self.wrong(lambda m: m["kadam"][1].update(deta={"paani@hawa": 1})))
        self.assertIn("nateeja is missing", self.wrong(lambda m: m.pop("nateeja")))
        ets = saancha.lao("shwasan_ets")
        self.assertIn("in the model, and no step is done by it", self.wrong(lambda m: m["kadam"][0].update(kaun="koshika.complex-iv"), ets))
        self.assertIn("ATP is left at koshika.intermembrane-space", self.wrong(
            lambda m: m["kadam"][-1].update(deta={k.replace("anu.atp@koshika.matrix", "anu.atp@koshika.intermembrane-space"): n for k, n in m["kadam"][-1]["deta"].items()}), ets))

    def test_a_thing_with_no_formula_keeps_its_number_and_a_solution_its_charge(self):
        bill = {"schema": saancha.SCHEMA, "id": "bill", "jagahen": {"sadan": {}, "act": {}}, "shuru": {"bill@sadan": 1}, "nateeja": ["bill@act"],
                "cheezein": {"bill": {"naam": "Bill", "aaya": "ek member laaya"}, "president": {"naam": "President", "machine": True}},
                "kadam": [{"id": "assent", "kaun": "president", "leta": {"bill@sadan": 1}, "deta": {"bill@act": 1}}]}
        self.assertEqual(saancha.jaanch(bill), [])
        self.assertIn("Bill: 1 go in and 2 come out", self.wrong(lambda m: m["kadam"][0].update(deta={"bill@act": 2}), bill))
        cell = {"schema": saancha.SCHEMA, "id": "cell", "jagahen": {"ghol": {"naam": "Ghol", "neutral": True}, "pul": {}},
                "cheezein": {"zn": {"naam": "Zn²⁺", "sutra": "Zn", "charge": 2, "aaya": "electrode se"}, "no3": {"naam": "NO₃⁻", "sutra": "NO3", "charge": -1, "aaya": "pul mein bhara"}},
                "shuru": {"zn@pul": 1, "no3@pul": 2}, "nateeja": ["zn@ghol", "no3@ghol"],
                "kadam": [{"id": "ghulna", "leta": {"zn@pul": 1}, "deta": {"zn@ghol": 1}}, {"id": "bharpai", "leta": {"no3@pul": 2}, "deta": {"no3@ghol": 2}}]}
        self.assertEqual(saancha.jaanch(cell), [])
        self.assertIn("Ghol: a solution stays neutral, and its charge changes by +2", self.wrong(lambda m: m["kadam"].pop(1), cell))

    def test_the_water_cycle_runs_on_the_same_engine(self):
        self.assertEqual(saancha.jaanch(WATER), [])
        self.assertEqual(saancha.chalao(WATER)["hai"], {"paani@zameen": 3})
        dark = saancha.agar(WATER, band=["suraj"])
        self.assertEqual((dark["ruke"], dark["jama"], dark["kam"]), (["udna", "barasna"], {"paani@samudra": 3}, {"paani@zameen": 3}))
        from bie.brain.saancha import sawaal
        asked = sawaal.banao(dict(WATER, agar=[{"sawaal": "Suraj na nikle to?", "band": ["suraj"], "kyun": "Paani ko udane wali garmi nahi."}]))
        self.assertEqual([(q["kism"], q["options"][q["sahi"]]) for q in asked], [("agar-chalega", sawaal.STOPS)])


if __name__ == "__main__":
    unittest.main()
