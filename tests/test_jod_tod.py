"""Molecules that meet, join and break, seen close (bie/brain/jod_tod.py, bie/brain/khel/ghatna_jodtod.js). "Woh molecule turant teen-teen carbon ke do hisson mein toot jaata hai" was one drawing fading into another. The vinegar and spirit that become an ester, the milk sugar and its enzyme are our own."""
import json
import shutil
import subprocess
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tests")):
    if p not in sys.path:
        sys.path.insert(0, p)

from bie.brain import anu_manch as am  # noqa: E402
from bie.brain import dhaara_shot as ds  # noqa: E402
from bie.brain import ghatna_film as gf  # noqa: E402
from bie.brain import jod_tod as jt  # noqa: E402
from bie.brain import pind  # noqa: E402
from bie.brain import studio_film as sf  # noqa: E402
from test_anu_manch import KIT, RD  # noqa: E402

SIRKA, SPIRIT, ESTER = "CC(=O)O", "CCO", "CCOC(C)=O"
KOSH = [{"naam": "Galactose", "smiles": "OCC1OC(O)C(O)C(O)C1O"}, {"naam": "Lactose", "smiles": "OCC1OC(OC2C(CO)OC(O)C(O)C2O)C(O)C(O)C1O"}, {"naam": "Lactase", "asli_shakal": "ek protein", "rang": "baingani"},
        {"naam": "O₂", "smiles": "O=O"}, {"naam": "Paani", "smiles": "O"}]
JEB = {"naam": "Lactase paas se", "scale": "anu", "jagahen": ["Lactase ki jeb", "aant ka ras"]}


def line(n, bol, *pal, **row):
    return {"n": n, "bol": bol, "row": {"n": n, "duniya": JEB["naam"], "cheezein": [], "kriya": "dikhna", "dekhna": "", "raasta": "", **row}, "pal": [dict(zip(("shabd", "cheez", "kriya", "dikhe"), p)) for p in pal]}


TOD = {"pehle": {"Lactose": 1}, "baad": {"Galactose": 2}}
DOODH = [line(1, "Doodh ki cheeni lactose hai, do chhoti sugar judkar bani.", ("lactose", "Lactose", "dikhna", "Lactose jeb mein")),
         line(2, "Apne aap yeh sadiyon mein tootti hai, par lactase ise pakad leta hai.", ("Apne aap", "Lactose", "bas dikhana", "bina enzyme ke Lactose waisi hi khadi"), ("lactase", "Lactase", "pakadna-chhodna", "Lactase ki jeb mein baithi")),
         line(3, "Lactase lactose ko beech se tod deta hai, aur do galactose nikalte hain.", ("tod deta", "Lactose", "tootna", "beech se toot kar do Galactose"), hisaab=TOD),
         line(4, "Dono mein chhe-chhe carbon hain, gin lo.", ("chhe-chhe", "Galactose", "ginna", "dono Galactose ke carbon")),
         line(5, "Ab socho, lactase khud kahan gaya?", ("khud kahan", "Lactase", "dikhna", "Lactase par nazar"), kaam=["sawaal"]),
         line(6, "Lactase waisa ka waisa hai, agli lactose ke liye taiyaar.", ("Lactase waisa", "Lactase", "dikhna", "bade shabd: ENZYME, ude jeb par"))]


class TheBooksBalance(unittest.TestCase):
    def test_a_pocket_or_a_place_called_a_molecule_is_looked_at_close(self):
        self.assertTrue(jt.khula(JEB))
        self.assertTrue(jt.khula({"naam": "Molecule paas se", "scale": "anu", "jagahen": ["beech"]}))
        self.assertFalse(jt.khula({"naam": "Thylakoid membrane", "scale": "anu", "jagahen": ["stroma", "lumen"]}))
        self.assertFalse(jt.khula({"naam": "Lactase paas se", "scale": "roz", "jagahen": ["Lactase ki jeb"]}))

    def test_a_body_with_a_pocket_is_darker_in_it(self):
        a = pind.pind("jeb", "purple", "Lactase", 60).convert("RGBA")
        light = lambda x, y: sum(a.getpixel((x, y))[:3]) * (a.getpixel((x, y))[3] > 200)
        ring = max(light(x, 30) for x in range(4, 14))
        self.assertGreater(ring, 1.3 * light(24, 24))
        self.assertEqual(a.getpixel((0, 0))[3], 0)

    def test_what_happens_ends_before_its_line_does(self):
        chaal = [{"kya": "badlo", "pal": 0, "pehle": True}, {"kya": "jod", "pal": 0}, {"kya": "tod", "pal": 0}]
        for long in (4.0, 6.0, 9.0):
            when = jt.samay(chaal, [10 + .6 * long], 10.0, 10.0 + long)
            self.assertTrue(all(b[0] >= a[0] + a[1] - .02 for a, b in zip(when, when[1:])), (long, when))
            self.assertLessEqual(when[-1][0] + when[-1][1], 10 + long)
        self.assertGreater(jt.samay(chaal[:1], [18.0], 10.0, 20.0)[0][0], 15.0)                      # with much time before its word, it is there just in time
        self.assertLess(jt.samay([{"kya": "aana", "pal": 0, "pehle": True}], [18.0], 10.0, 20.0)[0][0], 10.2)      # and an empty stage does not wait


@unittest.skipUnless(RD, "needs RDKit")
class ThePartsInTheWhole(unittest.TestCase):
    def test_what_is_not_in_the_whole_is_water_or_it_is_no_step(self):
        self.assertEqual(jt.paani(ESTER, [SIRKA, SPIRIT]), 1)
        self.assertEqual(jt.paani("CC(=O)CC(=O)O", ["CC(=O)C", "O=C=O"]), 0)
        self.assertIsNone(jt.paani("OCC1OC(O)C(O)C(O)C1O", ["CC(=O)C(=O)O"] * 2))                      # glucose into two pyruvic acids is ten steps, and hydrogen is taken away on the way
        self.assertIsNone(jt.tukde("OCC1OC(O)C(O)C(O)C1O", ["CC(=O)C(=O)O"] * 2))

    def test_the_acid_gives_its_oh_and_the_spirit_keeps_its_oxygen(self):
        acid, spirit = jt.tukde(ESTER, [SIRKA, SPIRIT])
        self.assertEqual((len(acid), len(spirit)), (3, 3))

    def test_every_atom_of_the_whole_is_in_one_part(self):
        lactose = KOSH[1]["smiles"]
        got = jt.tukde(lactose, [KOSH[0]["smiles"]] * 2)
        self.assertEqual(sorted(j for at in got for j in at.values()), list(range(23)))
        self.assertIsNone(jt.tukde(lactose, [SIRKA, SPIRIT]))

    def test_they_stand_apart_each_in_its_own_shape_and_only_the_water_is_new(self):
        d = jt.alag(ESTER, [SIRKA, SPIRIT], "a", "b")
        a, b = ([d["at"][k][1:] for k in x["ids"]] for x in d["anu"])
        self.assertGreaterEqual(min((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for p in a for q in b) ** .5, jt.DOORI - .01)
        self.assertEqual((len(d["paani"]), [k for k in d["at"] if k.startswith("b")]), (1, d["paani"]))
        gas = jt.alag("CC(=O)CC(=O)O", ["CC(=O)C", "O=C=O"], "a", "b")
        c, o1, o2 = (next(gas["at"][k][1:] for k in gas["anu"][1]["ids"] if gas["at"][k][0] == "C"), *(gas["at"][k][1:] for k in gas["anu"][1]["ids"] if gas["at"][k][0] == "O"))
        self.assertAlmostEqual((o1[0] - c[0]) * (o2[1] - c[1]) - (o1[1] - c[1]) * (o2[0] - c[0]), 0, places=2)      # CO₂ is straight when it is free


@unittest.skipUnless(RD, "needs RDKit")
class WhatTheLinesTell(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.naam = am.Naam(KOSH, KIT)
        cls.steps = jt.kadam([r["row"] for r in DOODH], cls.naam)
        cls.enz = jt.enzyme(JEB, KOSH, cls.naam)
        cls.told = jt.Kahani(DOODH, cls.naam, cls.steps, cls.enz)
        cls.rows = {r["n"]: r for r in cls.told.rows}

    def test_the_steps_and_the_enzyme_are_the_forms_own(self):
        self.assertEqual((self.steps, self.enz), ([{"poora": "Lactose", "hisse": ["Galactose", "Galactose"], "kya": ["tod"]}], {"naam": "Lactase", "rang": "baingani"}))

    def test_each_thing_happens_on_the_line_that_says_so_and_on_no_other(self):
        self.assertEqual({n: [c["kya"] for c in r["chaal"]] for n, r in self.rows.items()}, {1: ["aana"], 2: [], 3: ["tod"], 4: [], 5: [], 6: ["badlo", "tod"]})      # "waisa ka waisa": it does it once more

    def test_what_is_lit(self):
        self.assertEqual(self.rows[4]["pal"][0]["carbon"], [0, 1])
        self.assertEqual((self.rows[2]["pal"][0].get("bina"), self.rows[2]["pal"][1].get("enz")), (True, True))
        self.assertEqual((self.rows[6]["pal"][0]["card"], self.rows[6]["pal"][0]["enz"]), ("ENZYME", True))

    def test_the_pieces_of_a_name_are_lit_each_on_its_own_word(self):
        """"The name says what it does: on RuBP, carboxylation, and -ase is enzyme": all three were lit at the first word, and six seconds stood still (11.7.2 b)."""
        more = [*DOODH[:3], line(4, "Naam hi kaam batata hai: galactose nikaalne wala, aur aakhir ka -ase yaani enzyme.", ("Naam hi kaam", "Lactase", "chamakna", "label ke tukde Galactose aur -ase apni-apni cheez par"))]
        d = jt.banao(JEB, {"vastu_kosh": KOSH, "lines": [r["row"] for r in more]}, [{"roman": r["bol"]} for r in more], {r["n"]: r["pal"] for r in more})
        got = next(r for r in d["lines"] if r["n"] == 4)["pal"]
        self.assertEqual([(p["shabd"], bool(p.get("anu") or p.get("jalao")), bool(p.get("enz"))) for p in got], [("Naam hi kaam", False, True), ("galactose", True, False), ("-ase", False, True)])

    def test_nothing_is_run_backwards_to_be_shown_again(self):
        again = jt.Kahani([DOODH[2], line(7, "Lactose phir se tooti.", ("tooti", "Lactose", "tootna", "Lactose toote"), hisaab=TOD)], self.naam, self.steps, self.enz)
        self.assertEqual([[c["kya"] for c in r["chaal"]] for r in again.rows], [["aana", "tod"], ["badlo", "tod"]])

    def test_a_part_that_is_spoken_of_by_itself_is_seen_by_itself(self):
        alone = jt.Kahani([DOODH[0], line(8, "Galactose mein ek hi ring hai.", ("ek hi ring", "Galactose", "dikhna", "Galactose akeli"))], self.naam, self.steps, self.enz)
        self.assertEqual(([c["kya"] for c in alone.rows[1]["chaal"]], alone.rows[1]["pal"][0]["anu"]), (["badlo"], [0, 1]))

    def test_the_carbons_of_a_whole_are_counted_as_they_came(self):
        naam = am.Naam([{"naam": "Acetone", "smiles": "CC(=O)C"}, {"naam": "Naya acid", "smiles": "CC(=O)CC(=O)O"}], KIT)
        step = [{"poora": "Naya acid", "hisse": ["Acetone", "CO2"], "kya": ["jod"]}]
        told = jt.Kahani([line(1, "CO₂ judi.", ("judi", "CO₂", "judna", "Acetone par CO₂ jude"))], naam, step, None)
        whole = told.scenes[told.rows[0]["tak"]]["anu"][0]
        self.assertEqual((len(whole["C"]), whole["C"][3] in whole["samooh"]["COOH"][0]), (4, True))

    def test_a_line_of_other_molecules_is_not_told_here(self):
        other = jt.Kahani([DOODH[0], line(9, "Glucose par ATP phosphate jodta hai.", ("phosphate jodta", "ATP", "judna", "ATP se phosphate glucose par"), hisaab={"pehle": {"ATP": 1, "Glucose": 1}, "baad": {"ADP": 1}})], self.naam, self.steps, self.enz)
        self.assertTrue(other.rows[1].get("nahi"))

    def test_another_may_come_into_the_pocket_in_its_place(self):
        steps = [{"poora": "Lactose", "hisse": ["Galactose", "Galactose"], "kya": ["jod"]}]
        got = jt.Kahani([line(1, "Jeb mein O₂ bhi aa sakti hai.", ("O₂ bhi", "O₂", "aana-jaana", "Galactose ki jagah O₂ jeb mein"))], self.naam, steps, self.enz)
        self.assertEqual(([a["naam"] for a in got.scenes[got.rows[0]["tak"]]["anu"]].count("O₂"), got.rows[0]["chaal"][0]["kya"]), (1, "aana"))


@unittest.skipUnless(RD, "needs RDKit")
class WhereItIsFromAndWhoDoesIt(unittest.TestCase):
    """The film of 11.7.2 b, watched without its sound on 31 December 2026: an enzyme stood behind twenty lines that knew none, which COOH had come with the gas was not to be seen, "khud nahi badalta" and "O₂ bhi jod sakta hai" were a picture that stood still. Told here on
    an acid that is no plant's: a gas goes on to a ketone, and what it makes falls into two."""
    KOSH = [{"naam": "Keto sharkara", "smiles": "OCC(=O)C(O)CO"}, {"naam": "CO₂", "smiles": "O=C=O"}, {"naam": "Naya acid", "smiles": "OCC(O)(C(=O)O)C(=O)CO"}, {"naam": "Glyceric acid", "smiles": "OCC(O)C(=O)O"}, {"naam": "Glycolic acid", "smiles": "OCC(=O)O"},
            {"naam": "O₂", "smiles": "O=O"}, {"naam": "Jodase", "asli_shakal": "ek protein", "rang": "neela"}]
    JEB = {"naam": "Jodase paas se", "scale": "anu", "jagahen": ["Jodase ki jeb", "ghol"]}
    JOD, TOD = {"pehle": {"Keto sharkara": 1, "CO₂": 1}, "baad": {"Naya acid": 1}}, {"pehle": {"Naya acid": 1}, "baad": {"Glyceric acid": 1, "Glycolic acid": 1}}
    ROWS = [{**r, "row": {**r["row"], "duniya": "Jodase paas se"}} for r in (
            line(1, "Keto sharkara aur CO₂ judte hain.", ("judte", "CO₂", "judna", "CO₂ Keto sharkara se jude"), hisaab=JOD),
            line(2, "Aise baandh dena hi pakad hai.", ("pakad", "CO₂", "dikhna", "card: pakad")),
            line(3, "Phir woh toot jaata hai.", ("toot", "Naya acid", "tootna", "do hisse"), hisaab=TOD),
            line(4, "Ek ka COOH naye CO₂ se aata hai; doosre ka COOH Keto sharkara ke apne carbon se banta hai.", ("Ek ka COOH", "CO₂", "chamakna", "CO₂ wala chamke"), ("Keto sharkara ke", "Keto sharkara", "judna", "doosra")),
            line(5, "Yeh kaam ek enzyme karta hai.", ("enzyme", "Jodase", "dikhna", "enzyme aaye")),
            line(6, "Enzyme khud nahi badalta.", ("Enzyme", "Jodase", "dikhna", "bade shabd: ENZYME")),
            line(7, "Iska naam jodase hai.", ("jodase", "Jodase", "dikhna", "Jodase")),
            line(8, "Jodase wahan O₂ bhi jod sakta hai.", ("O₂ bhi", "O₂", "aana-jaana", "O₂ CO₂ ki jagah")),
            line(9, "O₂ jodne ka bhi ek naam hai.", ("ek naam", "O₂", "dikhna", "bade shabd: OXYGENATION")),
            line(10, "Isliye poora naam carboxylase-oxygenase hai.", ("carboxylase-oxygenase", "Jodase", "dikhna", "label: carboxylase-oxygenase")))]

    @classmethod
    def setUpClass(cls):
        cls.lines = [{"roman": r["bol"]} for r in cls.ROWS]
        cls.d = jt.banao(cls.JEB, {"vastu_kosh": cls.KOSH, "lines": [r["row"] for r in cls.ROWS]}, cls.lines, {r["n"]: r["pal"] for r in cls.ROWS})
        cls.rows = {r["n"]: r for r in cls.d["lines"]}
        cls.kya = {n: [c["kya"] for c in r["chaal"]] for n, r in cls.rows.items()}
        cls.at = lambda self, k: self.d["scenes"][k]

    def test_the_one_that_came_is_followed_through_all_that_becomes_of_it(self):
        whole, parts = (self.at(self.rows[n]["tak"]) for n in (1, 3))
        self.assertEqual((sorted(whole["at"][k][0] for k in whole["naye"]), sorted(whole["naye"])), (["C", "O", "O"], sorted(parts["naye"])))
        self.assertEqual(sum(bool(set(a["ids"]) & set(parts["naye"])) for a in parts["anu"]), 1)       # it is in one of the two
        two = jt.Kahani(DOODH, am.Naam(KOSH, KIT), jt.kadam([r["row"] for r in DOODH], am.Naam(KOSH, KIT)), None)
        self.assertFalse(any(s["naye"] for s in two.scenes))                                          # two alike: neither came to the other

    def test_where_each_group_is_from_is_said_on_its_own_word(self):
        self.assertEqual(self.kya[4], ["badlo", "jod", "tod"])
        self.assertEqual([[s[0] for s in p["samooh"]] for p in self.rows[4]["pal"]], [["COOH ← CO₂"], ["COOH ← Keto sharkara"]])
        a, b = (set(p["samooh"][0][1]) for p in self.rows[4]["pal"])
        self.assertTrue(a & set(self.at(self.rows[4]["tak"])["naye"]) and not b & set(self.at(self.rows[4]["tak"])["naye"]))
        bol = self.lines[3]["roman"].lower()
        self.assertEqual([bol.find(p["shabd"].lower()) for p in self.rows[4]["pal"]], [bol.index("cooh"), bol.index("doosre ka cooh")])

    def test_a_line_that_names_what_happened_shows_it_again(self):
        self.assertEqual((self.kya[2], self.rows[2]["pal"][-1]["shabd"]), (["badlo", "jod"], "baandh"))

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_the_energy_goes_into_the_bond_that_is_made(self):
        """"Aur is jodne mein energy lagti hai" took the two apart and lit them (11.6.2 a, line 32)."""
        rows = [self.ROWS[0], {**line(2, "Aur is jodne mein energy lagti hai.", ("energy lagti", "Energy ki chingari", "aana-jaana", "chingari aakar naye bond mein samaye"))}]
        d = jt.banao(self.JEB, {"vastu_kosh": self.KOSH, "lines": [{**r["row"], "duniya": self.JEB["naam"]} for r in rows]}, [{"roman": r["bol"]} for r in rows], {r["n"]: r["pal"] for r in rows})
        self.assertEqual(([c["kya"] for c in d["lines"][1]["chaal"]], d["lines"][1]["pal"]), (["badlo", "jod"], [{"shabd": "energy lagti", "urja": True}]))
        g = jt.for_player(d, [{"dur": 5.0, "after": .5, "text": r["bol"]} for r in rows])["g"]
        g["jod"]["enz"]["tasveer"] = ""
        out = self.khelo(g, "[g.jod.rows[1].chaal[1].t, g.jod.rows[1].t1 - .1, g.jod.rows[0].t1 - .1]")
        self.assertEqual(["energy" in q["likha"] for q in out], [True, False, False])      # it is on its way while they join, and is in the bond then

    def test_an_enzyme_does_its_work_once_more(self):
        self.assertEqual((self.kya[5], self.kya[6]), ([], ["badlo", "jod", "tod"]))

    def test_another_joins_in_its_place_and_nothing_is_said_of_what_comes_of_it(self):
        self.assertEqual((self.kya[8], self.kya[9], self.kya[10]), (["badlo", "jod"], ["badlo", "jod"], ["badlo", "jod", "badlo", "jod"]))
        one, whole = self.at(self.rows[8]["tak"]), self.at(self.rows[1]["tak"])
        self.assertEqual((self.d["naam"][one["anu"][0]["naam"]], [one["at"][k][0] for k in one["naye"]]), ("Keto sharkara + O₂", ["O", "O"]))
        pul = [b for b in one["anu"][0]["bandh"] if (b[0] in one["naye"]) != (b[1] in one["naye"])]
        self.assertEqual(len(pul), 1)
        old = [b for b in whole["anu"][0]["bandh"] if (b[0] in whole["naye"]) != (b[1] in whole["naye"])]
        self.assertEqual({k for k in pul[0][:2] if k not in one["naye"]}, {k for k in old[0][:2] if k not in whole["naye"]})      # it hangs on the same atom

    def test_the_enzyme_comes_with_its_word_and_its_name_with_the_name(self):
        self.assertEqual((self.d["enz"]["aaye"], self.d["enz"]["naam_kab"]), ([5, "enzyme"], [7, "jodase"]))
        got = jt.for_player(self.d, [{"dur": 5.0, "after": .5, "text": r["bol"]} for r in self.ROWS])["g"]["jod"]
        t0 = {r["n"]: r["t0"] for r in got["rows"]}
        self.assertTrue(t0[5] < got["enz"]["se"] < t0[6] and t0[7] < got["enz"]["naam_se"] < t0[8], (got["enz"]["se"], got["enz"]["naam_se"], t0))
        known = jt._pehchaan({"naam": "Jodase", "rang": ""}, [{"roman": "Do molecule judte hain."}])
        self.assertEqual((known["aaye"], known["naam_kab"]), (None, None))                            # one that this film never names is there, with its name, from the start

    def khelo(self, g: dict, times: str) -> list:
        """The stage at these seconds: is the enzyme there, and what is written."""
        read = "".join((ROOT / f"bie/brain/khel/{n}.js").read_text(encoding="utf-8") for n in ("ghatna_anu", "ghatna_jodtod"))
        script = f"""global.window = {{JAAN: () => ({{golak: () => 0, cheez() {{}}}})}}; {read}
const c = new Proxy({{}}, {{get: (o, k) => k in o ? o[k] : k === 'measureText' ? s => ({{width: 10 * s.length}}) : k === 'createRadialGradient' ? () => ({{addColorStop() {{}}}}) : () => 0, set: (o, k, v) => (o[k] = v, true)}});
const g = {json.dumps(g)}, F = window.JODTOD_FILM(g, {{}}, {{kit: {{}}}}), out = [];
for (const f of {times}) {{ F.paint(c, 1280, 720, 1, f, f, 576); out.push({{enz: F.pal(f).enz, likha: F.likhe().map(l => l[0])}}); }}
console.log(JSON.stringify(out));"""
        done = subprocess.run(["node", "-e", script], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr[-1500:])
        return json.loads(done.stdout)

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_on_the_stage_nobody_is_there_before_the_voice_brings_him(self):
        g = jt.for_player(self.d, [{"dur": 5.0, "after": .5, "text": r["bol"]} for r in self.ROWS])["g"]
        g["jod"]["enz"]["tasveer"] = ""
        ek, paanch, saat, das = self.khelo(g, "[1, 5, 7, 10].map(n => g.jod.rows[n - 1].t1 - .15)")
        self.assertEqual((ek["enz"], paanch["enz"], saat["enz"]), (0, 1, 1))
        self.assertFalse({"Enzyme", "Jodase"} & set(ek["likha"]))
        self.assertTrue("Enzyme" in paanch["likha"] and "Jodase" not in paanch["likha"] and "Jodase" in saat["likha"] and "carboxylase-oxygenase" in das["likha"], (paanch, saat, das))

    def test_a_stage_that_knows_no_enzyme_yet_does_not_name_it_in_the_corner(self):
        plan = {"khel": [], "nahi": [], "soch": {}, "lines_md": ""}
        lines = [{**r["row"], "shabd": r["pal"][-1]["shabd"], "kriya": r["pal"][-1]["kriya"], "cheezein": [r["pal"][-1]["cheez"]], "dekhna": ""} for r in self.ROWS]
        out = ds.on_stage({"duniya": [self.JEB], "vastu_kosh": self.KOSH, "lines": lines}, plan, self.lines)
        self.assertEqual((plan["nahi"], {r["duniya"] for r in out["lines"]}), ([], {ds.DUNIYA + ds.PAAS_SE}))


@unittest.skipUnless(RD, "needs RDKit")
class WhatTheSilentFilmDidNotSay(unittest.TestCase):
    """Navin watched the film of 11.7.2 b without its sound (31 December 2026) and was at a loss three times: STABLE stood over the molecule that falls apart in a moment; water came to the breaking bond with its name and was gone in 0.8 s; COOH was lit as a carbon and
    two oxygens. Told here on the acid that is no plant's (``WhereItIsFromAndWhoDoesIt``) and on milk sugar."""
    W = WhereItIsFromAndWhoDoesIt

    def told(self, *rows, kosh=None, jeb=None):
        naam = am.Naam(kosh or self.W.KOSH, KIT)
        return jt.Kahani(list(rows), naam, jt.kadam([r["row"] for r in rows], naam), None)

    def test_a_card_stands_over_its_own_molecule(self):
        toota = line(3, "Phir woh toot jaata hai.", ("toot", "Naya acid", "tootna", "do hisse"), hisaab=self.W.TOD)
        tikau = line(2, "Toh iska carbon ek tikau acid mein pakka ho jaata hai.", ("tikau acid", "Glyceric acid", "dikhna", "bade shabd: TIKAU"), ("pakka ho", "CO₂", "judna", "CO₂ Keto sharkara se jude aur Glyceric acid bane"))
        got = self.told(self.W.ROWS[0], tikau, toota)
        row = got.rows[1]
        self.assertEqual([(c["kya"], c["pal"], c.get("pehle")) for c in row["chaal"]], [("tod", 0, True)])      # it has broken before the word comes, and what stood joined is not joined once more
        self.assertIn("Glyceric acid", [a["naam"] for a in got.scenes[row["chaal"][0]["tak"]]["anu"]])
        self.assertEqual(row["pal"][0]["card"], "TIKAU")
        when = jt.samay(row["chaal"], [3.0, 5.0], 0.0, 7.0)
        self.assertLess(sum(when[0]), 3.0)
        kahin = self.told(self.W.ROWS[0], line(2, "Kya yeh tikau hai?", ("tikau", "Glyceric acid", "dikhna", "bade shabd: TIKAU"), kaam=["sawaal"]), toota)
        self.assertEqual(kahin.rows[1]["jaanch"], ["'TIKAU' is said of Glyceric acid, and stands over Naya acid"])      # where it cannot stand right, whoever looks at the film is told
        apna = self.told(self.W.ROWS[0], line(2, "Yeh naya acid hai.", ("naya acid", "Naya acid", "dikhna", "bade shabd: NAYA")), toota)
        self.assertEqual((apna.rows[1]["chaal"], "jaanch" in apna.rows[1]), ([], False))

    def test_water_is_seen_at_its_work_where_it_is_spoken_of_and_only_there(self):
        chup = self.told(*DOODH[:3], kosh=KOSH).rows[2]["chaal"]
        kaha = self.told(*DOODH[:2], line(3, "Lactase paani ki madad se lactose ko tod deta hai.", ("tod deta", "Lactose", "tootna", "beech se toot kar do Galactose"), hisaab=TOD), kosh=KOSH).rows[2]["chaal"]
        self.assertEqual(([(c["kya"], c.get("paani")) for c in chup], [(c["kya"], c.get("paani")) for c in kaha]), ([("tod", None)], [("tod", True)]))
        self.assertEqual([jt.samay(c, [2.0], 0.0, 9.0)[0][1] for c in (chup, kaha)], [jt.LAMBA["tod"], jt.LAMBA["paani"]])      # and it has the time for it

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_a_group_that_is_lit_has_the_atoms_of_its_name(self):
        read = (ROOT / "bie/brain/khel/ghatna_anu.js").read_text(encoding="utf-8")
        script = f"""global.window = {{}}; {read}
const likha = [], c = new Proxy({{}}, {{get: (o, k) => k in o ? o[k] : k === 'fillText' ? s => likha.push(s) : k === 'createRadialGradient' ? () => ({{addColorStop() {{}}}}) : () => 0, set: (o, k, v) => (o[k] = v, true)}});
const K = window.ANU_KALAM({{golak: () => 0}}, {{}}), at = (el, x, y) => ({{el, p: [x, y], r: 9, a: 1}}), out = {{}};
const ACID = {{c1: at('C', 0, 0), c2: at('C', 30, 0), o1: at('O', -15, 26), o2: at('O', -15, -26)}}, BA = [['c1', 'c2', 1], ['c1', 'o1', 2], ['c1', 'o2', 1]];
const dekho = (n, g, ids, by, b, t = 1) => {{ likha.length = 0; const r = K.akshar(c, g, ids, by, b, 30, t, 1); out[n] = [r.map(q => q.slice(0, 2)), [...likha].sort().join('')]; }};
dekho('acid', 'COOH ← CO₂', ['c1', 'o1', 'o2'], ACID, BA); dekho('abhi', 'COOH', ['c1', 'o1', 'o2'], ACID, BA, 0);
dekho('amine', 'NH₂', ['n'], {{n: at('N', 0, 0), c: at('C', 30, 0)}}, [['n', 'c', 1]]); dekho('khud', 'OH', ['o', 'h'], {{o: at('O', 0, 0), h: at('H', -20, 0), c: at('C', 30, 0)}}, [['o', 'c', 1], ['o', 'h', 1]]); dekho('fosfet', 'phosphate', ['o'], {{o: at('O', 0, 0)}}, []);
console.log(JSON.stringify(out));"""
        done = subprocess.run(["node", "-e", script], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr[-1500:])
        got = json.loads(done.stdout)
        self.assertEqual({k: (len(v[0]), v[1]) for k, v in got.items()}, {"acid": (1, "CHOO"), "abhi": (0, ""), "amine": (2, "HHN"), "khud": (0, "HO"), "fosfet": (0, "")})      # one hydrogen, on the oxygen that has no double bond; one that is drawn already is not drawn twice
        x, y = got["acid"][0][0]
        self.assertTrue(-60 < x < -15 and y < -20, (x, y))                                       # it hangs on that oxygen, away from the rest


@unittest.skipUnless(RD, "needs RDKit")
class HowManyOfOneForTheOther(unittest.TestCase):
    KOSH = [{"naam": "Methane", "smiles": "C"}, {"naam": "Propane", "smiles": "CCC"}, {"naam": "Moti", "asli_shakal": "gol"}]
    MOTI = {"naam": "Carbon ki ginti", "scale": "anu", "jagahen": ["mez"]}
    LINES = ["Methane mein ek carbon hai, propane mein teen.", "To ek propane ke liye kitne methane chahiye?", "Teen methane, kyunki har ek ek hi carbon laata hai."]
    PAL = {1: [{"shabd": "ek carbon", "cheez": "Methane", "kriya": "ginna"}, {"shabd": "teen", "cheez": "Propane", "kriya": "ginna"}], 2: [{"shabd": "kitne methane", "cheez": "Propane", "kriya": "bas dikhana"}], 3: [{"shabd": "Teen methane", "cheez": "Methane", "kriya": "ginna"}, {"shabd": "carbon laata", "cheez": "Moti", "kriya": "chamakna"}]}

    def told(self, lines=None):
        chhaya = {"duniya": [self.MOTI], "vastu_kosh": self.KOSH, "lines": [{"n": n, "duniya": self.MOTI["naam"], "kaam": ["sawaal"] if n == 2 else []} for n in (1, 2, 3)]}
        return chhaya, jt.ginti(self.MOTI, chhaya, [{"roman": x} for x in lines or self.LINES], self.PAL, {})

    def test_each_brings_its_own_and_every_place_is_filled(self):
        _, d = self.told()
        side, many, full = d["scenes"]
        self.assertEqual(([[c["kya"] for c in r["chaal"]] for r in d["lines"]], many["dher"], full["likha"]), ([["aana"], [], ["gin", "bhar"]], {"naam": "Methane", "n": 3}, "3 × 1 = 3 carbon"))
        self.assertEqual((len(many["khaali"]), sorted(full["at"]), sorted(v[1:] for v in full["at"].values())), (3, ["x0.0", "x1.0", "x2.0"], sorted(many["khaali"])))
        self.assertEqual([p.get("carbon") for p in d["lines"][0]["pal"]], [[0], [1]])
        self.assertEqual(sorted(k[0] for k in side["at"]), ["x", "y", "y", "y"])

    def test_a_number_that_the_structures_do_not_have_is_not_drawn(self):
        self.assertIsNone(self.told(["Methane mein ek carbon hai, propane mein chaar.", *self.LINES[1:]])[1])
        self.assertIsNone(self.told([*self.LINES[:2], "Do methane, kyunki har ek ek hi carbon laata hai."])[1])

    def test_a_film_goes_to_it(self):
        chhaya, _ = self.told()
        plan = {"khel": [], "nahi": [], "soch": {}, "lines_md": ""}
        chhaya["lines"] = [{**r, "cheezein": [self.PAL[r["n"]][-1]["cheez"]], "shabd": self.PAL[r["n"]][-1]["shabd"], "kriya": self.PAL[r["n"]][-1]["kriya"], "dekhna": ""} for r in chhaya["lines"]]
        out = ds.on_stage(chhaya, plan, [{"roman": x} for x in self.LINES])
        self.assertEqual((plan["nahi"], {r["duniya"] for r in out["lines"]}), ([], {"Dhaara: Carbon ki ginti"}))


@unittest.skipUnless(RD, "needs RDKit")
class InAFilm(unittest.TestCase):
    def setUp(self):
        self.lines = [{"roman": r["bol"]} for r in DOODH] + [{"roman": "Ab dukaan par chalo."}]
        self.chhaya = chhaya = {"duniya": [JEB, {"naam": "Dukaan", "scale": "roz", "jagahen": ["Galla"]}], "vastu_kosh": KOSH, "lines": [{**r["row"], "shabd": r["pal"][-1]["shabd"], "kriya": r["pal"][-1]["kriya"], "cheezein": [r["pal"][-1]["cheez"]], "dekhna": "; ".join(p["dikhe"] for p in r["pal"])} for r in DOODH] + [{"n": 7, "duniya": "Dukaan", "cheezein": []}]}
        self.plan = {"khel": [], "nahi": [], "soch": {}, "lines_md": ""}
        self.out = ds.on_stage(deepcopy(chhaya), self.plan, self.lines)

    def test_its_lines_go_to_the_molecules_and_nobody_is_asked_for_a_picture(self):
        self.assertEqual([r["duniya"] for r in self.out["lines"]], ["Dhaara: Molecule paas se"] * 6 + ["Dukaan"])
        k = self.plan["khel"][0]
        self.assertEqual((k["id"], [r["n"] for r in k["jod"]["lines"]], self.plan["nahi"]), ("jod-1", [1, 2, 3, 4, 5, 6], []))
        self.assertIn("no picture is asked for", ds._hukm(k["parchi"]))
        self.assertEqual([sf.jagah_ka_naam(x) for x in ("Dhaara: Lactase paas se", "Dhaara: Lactase paas se" + ds.DOOSRA)], ["Lactase paas se"] * 2)

    def test_a_place_of_beads_is_not_named_over_molecules(self):
        """Film b of 11.7.2, line 18: the corner said "Moti ki ginti" over molecules that joined and broke."""
        rows = [{**r, "duniya": "Moti ki ginti" if r["duniya"] == JEB["naam"] else r["duniya"]} for r in self.chhaya["lines"]]
        out = ds.on_stage({**self.chhaya, "duniya": [{**JEB, "naam": "Moti ki ginti"}, *self.chhaya["duniya"][1:]], "lines": rows}, {"khel": [], "nahi": [], "soch": {}, "lines_md": ""}, self.lines)
        self.assertEqual({r["duniya"] for r in out["lines"]}, {ds.DUNIYA + ds.PAAS_SE, "Dukaan"})
        plan = {"khel": [], "nahi": [], "soch": {}, "lines_md": "", "shots": {}}
        worlds = [{**JEB, "naam": n} for n in ("Moti ki ginti", "Manke", "Daane")]
        three = [{**{**r, "n": n * len(DOODH) + r["n"]}, "duniya": w["naam"]} for n, w in enumerate(worlds) for r in self.chhaya["lines"][:len(DOODH)]]
        out = ds.on_stage({**self.chhaya, "duniya": worlds, "lines": three}, plan, self.lines[:len(DOODH)] * 3)
        self.assertEqual((plan["nahi"], [sf.jagah_ka_naam(p) for p in dict.fromkeys(r["duniya"] for r in out["lines"])]), ([], [ds.PAAS_SE] * 3))      # each world of the film has its own stage
        told = {"naam": {"lactose": "Lactose"}, "enz": {"naam": "Lactase"}}
        self.assertEqual([ds._molecule_ka(n, told) for n in ("Lactase paas se", "Lactose ka tootna", "Molecule", "Moti ki ginti", "Dukaan")], [True, True, True, False, False])

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_on_the_stage_the_bond_opens_and_nothing_comes_that_nobody_speaks_of(self):
        film = ds.apply({"shots": [{"id": "S1", "place": "Dhaara: Molecule paas se", "sentences": [{"roman": r["bol"]} for r in DOODH]}]}, self.plan)
        got = gf.for_player(film["shots"][0]["ghatna"], [{"dur": 6.0, "after": .4, "text": r["bol"]} for r in DOODH])
        g = got["g"]
        self.assertTrue(g["jod"]["enz"]["tasveer"].startswith("data:image/png"))
        g["jod"]["enz"]["tasveer"] = ""
        read = "".join((ROOT / f"bie/brain/khel/{n}.js").read_text(encoding="utf-8") for n in ("ghatna_anu", "ghatna_jodtod"))
        bola = deepcopy(g)
        bola["jod"]["rows"][2]["chaal"][0]["paani"] = True
        paani = f"""global.window = {{JAAN: () => ({{golak: () => 0, cheez() {{}}}})}}; {read}
const c = new Proxy({{}}, {{get: (o, k) => k in o ? o[k] : k === 'measureText' ? s => ({{width: 10 * s.length}}) : k === 'createRadialGradient' ? () => ({{addColorStop() {{}}}}) : () => 0, set: (o, k, v) => (o[k] = v, true)}});
const g = {json.dumps(bola)}, F = window.JODTOD_FILM(g, {{}}, {{kit: {{}}}}), t = g.jod.rows[2].chaal[0];
console.log(JSON.stringify([.05, .3, .55, .95].map(u => {{ const f = t.t + t.d * u; F.paint(c, 1280, 720, 1, f, f, 576); return F.likhe().map(l => l[0]).filter(x => ['H₂O', 'OH', 'H'].includes(x)).sort(); }})));"""
        done = subprocess.run(["node", "-e", paani], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr[-1500:])
        self.assertEqual(json.loads(done.stdout), [[], ["H₂O"], ["H₂O"], ["H", "OH"]])               # spoken of, it comes, stops at the opened place, and one half of it goes to each end
        script = f"""global.window = {{JAAN: () => ({{golak: () => 0, cheez() {{}}}})}}; {read}
const c = new Proxy({{}}, {{get: (o, k) => k in o ? o[k] : k === 'measureText' ? s => ({{width: 10 * s.length}}) : k === 'createRadialGradient' ? () => ({{addColorStop() {{}}}}) : () => 0, set: (o, k, v) => (o[k] = v, true)}});
const g = {json.dumps(g)}, F = window.JODTOD_FILM(g, {{}}, {{kit: {{}}}}), r = g.jod.rows[2], t = r.chaal[0], out = [];
for (const f of [t.t - .01, t.t + t.d * .5, t.t + t.d + .1, g.jod.rows[1].pal[0].t + .1, g.jod.rows[2].t0 + .5]) {{ F.paint(c, 1280, 720, 1, f, f, 576); const q = F.pal(f); out.push({{hai: q.hai, enz: q.enz, v: q.v, atoms: q.atoms.filter(a => a.a > .02).map(a => [a.id, a.el, a.p[0], a.p[1], a.paani == null ? 0 : a.paani]), bonds: q.bonds.filter(b => b.v > .5).length, likha: F.likhe(), dekha: [F.gawah(f), F.jagah(f), F.badla(f)]}}); }}
console.log(JSON.stringify(out));"""
        done = subprocess.run(["node", "-e", script], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr[-1500:])
        before, half, after, bina, saath = json.loads(done.stdout)
        a, b = {r[0]: r for r in before["atoms"]}, {r[0]: r for r in after["atoms"]}
        self.assertEqual([b[k][1] for k in set(b) - set(a)], ["O"])                                 # one oxygen more: the water's
        self.assertEqual(set(a) - set(b), set())
        self.assertEqual((len(a), before["bonds"], after["bonds"]), (23, 24, 24))                    # one bond opens, and the water's oxygen hangs by one
        self.assertFalse(any(r[4] for r in half["atoms"]))                                         # nobody speaks of water: its oxygen closes the open end where it is to be, and nothing flies in
        self.assertFalse(any(l[0] in ("H₂O", "OH", "H") for q in (half, after) for l in q["likha"]))
        self.assertEqual([sorted(l[0] for l in q["likha"]) for q in (before, after)], [["Lactase", "Lactose"], ["Galactose", "Galactose", "Lactase"]])
        self.assertLess(bina["enz"], saath["enz"])
        self.assertEqual(([k[1:4] for k in after["dekha"][0]["kaun"]], half["dekha"][0]["kaun"], half["dekha"][2]), ([["Galactose", 1, 1]] * 2, [], 1))      # each is in the picture, whole and named; nothing is asked of them while they part


if __name__ == "__main__":
    unittest.main()
