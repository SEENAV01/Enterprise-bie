"""Molecules that meet, join and break, seen close (bie/brain/jod_tod.py, bie/brain/khel/ghatna_jodtod.js). "Woh molecule turant teen-teen carbon ke do hisson mein toot jaata hai" was one drawing fading into another. The vinegar and spirit that become an ester, the milk sugar and its enzyme are our own."""
import json
import shutil
import subprocess
import sys
import unittest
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
        self.assertEqual({n: [c["kya"] for c in r["chaal"]] for n, r in self.rows.items()}, {1: ["aana"], 2: [], 3: ["tod"], 4: [], 5: [], 6: []})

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
        chhaya = {"duniya": [JEB, {"naam": "Dukaan", "scale": "roz", "jagahen": ["Galla"]}], "vastu_kosh": KOSH, "lines": [{**r["row"], "shabd": r["pal"][-1]["shabd"], "kriya": r["pal"][-1]["kriya"], "cheezein": [r["pal"][-1]["cheez"]], "dekhna": "; ".join(p["dikhe"] for p in r["pal"])} for r in DOODH] + [{"n": 7, "duniya": "Dukaan", "cheezein": []}]}
        self.plan = {"khel": [], "nahi": [], "soch": {}, "lines_md": ""}
        self.out = ds.on_stage(chhaya, self.plan, self.lines)

    def test_its_lines_go_to_the_molecules_and_nobody_is_asked_for_a_picture(self):
        self.assertEqual([r["duniya"] for r in self.out["lines"]], ["Dhaara: Lactase paas se"] * 6 + ["Dukaan"])
        k = self.plan["khel"][0]
        self.assertEqual((k["id"], [r["n"] for r in k["jod"]["lines"]], self.plan["nahi"]), ("jod-1", [1, 2, 3, 4, 5, 6], []))
        self.assertIn("no picture is asked for", ds._hukm(k["parchi"]))
        self.assertEqual([sf.jagah_ka_naam(x) for x in ("Dhaara: Lactase paas se", "Dhaara: Lactase paas se" + ds.DOOSRA)], ["Lactase paas se"] * 2)

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_on_the_stage_the_bond_opens_water_comes_and_nothing_else_does(self):
        film = ds.apply({"shots": [{"id": "S1", "place": "Dhaara: Lactase paas se", "sentences": [{"roman": r["bol"]} for r in DOODH]}]}, self.plan)
        got = gf.for_player(film["shots"][0]["ghatna"], [{"dur": 6.0, "after": .4, "text": r["bol"]} for r in DOODH])
        g = got["g"]
        self.assertTrue(g["jod"]["enz"]["tasveer"].startswith("data:image/png"))
        g["jod"]["enz"]["tasveer"] = ""
        read = "".join((ROOT / f"bie/brain/khel/{n}.js").read_text(encoding="utf-8") for n in ("ghatna_anu", "ghatna_jodtod"))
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
        self.assertTrue(any(0 < r[4] < 1 for r in half["atoms"]))
        self.assertEqual([sorted(l[0] for l in q["likha"]) for q in (before, after)], [["Lactase", "Lactose"], ["Galactose", "Galactose", "Lactase"]])
        self.assertLess(bina["enz"], saath["enz"])
        self.assertEqual(([k[1:4] for k in after["dekha"][0]["kaun"]], half["dekha"][0]["kaun"], half["dekha"][2]), ([["Galactose", 1, 1]] * 2, [], 1))      # each is in the picture, whole and named; nothing is asked of them while they part


if __name__ == "__main__":
    unittest.main()
