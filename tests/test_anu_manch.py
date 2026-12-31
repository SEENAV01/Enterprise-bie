"""One molecule seen close, for as long as the voice speaks of it (bie/brain/anu_manch.py, bie/brain/khel/ghatna_anu.js). "Ab 3-PGA ko dhyan se dekho" stood before a plain ground (11.7.2, 31 December 2026). The souring milk and the locked glucose are our own."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import anu_manch as am  # noqa: E402
from bie.brain import dhaara_shot as ds  # noqa: E402
from bie.brain import ghatna_film as gf  # noqa: E402
from bie.brain import studio_film as sf  # noqa: E402

try:
    import rdkit  # noqa: F401
    RD = True
except ImportError:
    RD = False

KIT = json.loads((ROOT / "bie/brain/molecule_kit.json").read_text(encoding="utf-8"))["molecules"]
KOSH = [{"naam": "Pyruvic acid", "smiles": "CC(=O)C(=O)O"}, {"naam": "Lactic acid", "smiles": "CC(O)C(=O)O"},
        {"naam": "Glucose", "smiles": "OCC1OC(O)C(O)C(O)C1O"}, {"naam": "Glucose 6-phosphate", "smiles": "OP(=O)(O)OCC1OC(O)C(O)C(O)C1O"}, {"naam": "Paani", "smiles": "O"}]
PAAS = {"naam": "Molecule paas se", "scale": "anu", "jagahen": ["pehla carbon", "acid wala sira", "keto group"]}


def line(n, bol, *pal, **row):
    return {"n": n, "bol": bol, "row": {"n": n, "duniya": PAAS["naam"], "cheezein": [], "kriya": "dikhna", "dekhna": "", "raasta": "", **row}, "pal": [dict(zip(("shabd", "cheez", "kriya", "se", "tak", "dikhe"), p)) for p in pal]}


DOODH = [line(1, "Pyruvic acid ko paas se dekho: isme teen carbon hain, aur pehle carbon par acid wala sira.", ("teen carbon", "Pyruvic acid", "ginna", None, None, "teeno carbon roshan"), ("pehle", "Pyruvic acid", "chamakna", None, None, "carbon 1 par COOH roshan")),
         line(2, "Doosre carbon par keto group hai, sab kuchh isi par hoga.", ("keto group", "Pyruvic acid", "chamakna", None, None, "C=O roshan")),
         line(3, "NADPH ise hydrogen deta hai, aur yeh lactic acid ban jaata hai.", ("NADPH", "NADPH", "aana-jaana", None, None, "NADPH paas aaye"), ("lactic acid", "Lactic acid", "roop badalna", "Pyruvic acid", "Lactic acid", "naam badle"), shape="badlaav"),
         line(4, "Lactic acid naam yaad rakho, doodh khatta isi se hota hai.", ("Lactic acid", "Lactic acid", "dikhna", None, None, "card: LACTIC ACID"), ("khatta", "electron", "aana-jaana", "NADPH", "pehla carbon", "electron phir aaye"))]
TAALA = [line(1, "Glucose ko dekho, iske chhathe carbon par ek OH hai.", ("chhathe carbon", "Glucose", "chamakna", None, None, "chhatha carbon roshan")),
         line(2, "ATP apna ek phosphate ise de deta hai, aur yeh glucose 6-phosphate ban jaata hai.", ("ATP", "ATP", "aana-jaana", None, None, "ATP paas aaye, ADP ban jaaye"), ("glucose 6-phosphate", "Glucose 6-phosphate", "judna", None, None, "phosphate judkar"), shape="badlaav"),
         line(3, "Ab isme energy bhari hai, aur yeh cell se bahar nahi ja sakta.", ("energy bhari", "Glucose 6-phosphate", "chamakna", None, None, "energy se chamke"))]


class WhatIsAMoleculeSeenClose(unittest.TestCase):
    def test_a_world_whose_places_are_parts_of_a_molecule(self):
        self.assertTrue(am.akela(PAAS))
        self.assertFalse(am.akela({"scale": "anu", "jagahen": ["Stroma", "acid wala sira"]}))
        self.assertFalse(am.akela({"scale": "anu", "jagahen": ["pehla carbon"]}))
        self.assertFalse(am.akela({"scale": "organ", "jagahen": ["pehla carbon", "doosra carbon"]}))

    def test_which_carbons_the_words_mean(self):
        self.assertEqual([am.kaunse(t) for t in ("pehle aur teesre carbon par", "carbon 1 aur carbon 5 par", "teen carbon", "doosra phosphate aur ek carbon")], [[1, 3], [1, 5], [], []])


@unittest.skipUnless(RD, "needs RDKit")
class WhatEachLineShows(unittest.TestCase):
    def setUp(self):
        self.naam = am.Naam(KOSH, KIT)
        self.doodh, self.taala = am.kahani(DOODH, self.naam), am.kahani(TAALA, self.naam)

    def test_the_molecule_stays_until_a_line_says_that_it_changes(self):
        self.assertEqual([(r["abhi"], r["banta"]) for r in self.doodh], [("Pyruvic acid", ""), ("Pyruvic acid", ""), ("Pyruvic acid", "Lactic acid"), ("Lactic acid", "")])
        self.assertEqual([(r["abhi"], r["banta"], r["saath"]) for r in self.taala], [("Glucose", "", []), ("Glucose", "Glucose 6-phosphate", [("ATP", "ADP")]), ("Glucose 6-phosphate", "", [])])

    def test_what_the_words_light(self):
        self.assertEqual([[(p["jalao"], p.get("nambar")) for p in r["pal"]] for r in self.doodh[:2]], [[(["C"], None), (["COOH", "C"], [1])], [(["C=O"], None)]])
        self.assertEqual(self.taala[0]["pal"][0]["nambar"], [6])
        self.assertEqual([p.get("badlo") for p in self.doodh[2]["pal"]], [None, True])

    def test_what_a_moment_lights_together_comes_on_the_words_that_name_it(self):
        """"Organic: joined to carbon and to hydrogen" had both kinds of bond lit at "organic", and the picture stood still for nine seconds (11.7.2 b)."""
        got = am.kahani([line(1, "Organic wahi hai jisme carbon apne jaise carbon se aur hydrogen se juda ho.", ("Organic", "Pyruvic acid", "chamakna", None, None, "C–C aur C–H bandh chamkein"))], self.naam)
        self.assertEqual([(p["shabd"], p["jalao"]) for p in got[0]["pal"]], [("Organic", []), ("carbon", ["bandhC"]), ("hydrogen", ["bandhH"])])
        self.assertTrue(got[0]["pal"][2]["saath"])
        ek = am.kahani([line(1, "Organic wahi hai jisme hydrogen ho.", ("Organic", "Pyruvic acid", "chamakna", None, None, "C–C aur C–H bandh chamkein"))], self.naam)
        self.assertEqual([(p["shabd"], "bandh" in p["jalao"]) for p in ek[0]["pal"]], [("Organic", True)])      # only one of them is said: they are lit together, as before

    def test_a_word_is_looked_for_behind_the_moments_own_and_before_the_next(self):
        rx = [(__import__("re").compile(w), {"x": w}, lambda r: {}) for w in ("ghoda", "gaadi")]
        got = am.bikhro("Ghoda gaadi: naam hi batata hai, ghoda khinchta hai aur gaadi chalti hai.", {"shabd": "naam hi", "enz": True}, rx)
        self.assertEqual([p["shabd"] for p in got], ["naam hi", "ghoda khinchta", "gaadi chalti"])      # longer words, for the voice says "ghoda" twice
        self.assertEqual([p["shabd"] for p in am.bikhro("Naam hi batata hai: ghoda aur gaadi.", {"shabd": "Naam hi"}, rx, "gaadi")], ["Naam hi", "ghoda"])

    def test_the_helper_is_lit_on_its_name_and_energy_in_what_has_come(self):
        self.assertEqual((self.doodh[2]["saath"], self.doodh[2]["pal"][0]["madad"]), ([("NADPH", "")], 0))
        self.assertEqual(self.taala[1]["pal"][0]["madad"], 0)

    def test_what_the_form_adds_to_a_line_that_speaks_of_none_of_it_is_not_shown(self):
        khatta = self.doodh[3]
        self.assertEqual((khatta["saath"], [p["electron"] for p in khatta["pal"]]), ([], ["", ""]))

    def test_a_card_that_is_the_molecules_own_name_lights_the_name(self):
        first = self.doodh[3]["pal"][0]
        self.assertEqual((first.get("card"), first.get("naam")), (None, True))

    def test_a_world_with_nothing_to_show_is_left_to_others(self):
        lines = [{"roman": "Aaj mausam achha hai."}, {"roman": "Chalo aage badhte hain."}]
        self.assertIsNone(am.banao(PAAS["naam"], {"vastu_kosh": KOSH, "lines": [{"n": i, "duniya": PAAS["naam"], "cheezein": [], "dekhna": ""} for i in (1, 2)]}, lines))


@unittest.skipUnless(RD, "needs RDKit")
class NothingThatStaysMoves(unittest.TestCase):
    def test_the_atoms_that_stay_keep_their_name_and_their_place(self):
        a, b = am.bithao(["OCC1OC(O)C(O)C(O)C1O", "OP(=O)(O)OCC1OC(O)C(O)C(O)C1O"])
        same = set(a["at"]) & set(b["at"])
        self.assertEqual([a["at"][k] for k in sorted(same)], [b["at"][k] for k in sorted(same)])
        self.assertEqual(sorted(b["at"][k][0] for k in set(b["at"]) - same if b["at"][k][0] != "H"), ["O", "O", "O", "P"])
        self.assertEqual((len(a["C"]), a["C"]), (6, b["C"]))

    def test_the_oxygen_of_a_double_bond_is_the_oxygen_of_the_oh_that_it_becomes(self):
        a, b = am.bithao(["CC(=O)C(=O)O", "CC(O)C(=O)O"])
        came = [b["at"][k][0] for k in set(b["at"]) - set(a["at"])]
        self.assertEqual((came, set(a["at"]) - set(b["at"])), (["H", "H"], set()))
        self.assertFalse(set(b["at"]) - set(a["at"]) & set(b["h"]) and any(k in b["h"] for k in set(b["at"]) - set(a["at"])))

    def test_what_comes_is_the_very_group_that_the_helper_gives(self):
        d = am.rachna(am.kahani(TAALA, am.Naam(KOSH, KIT)), am.Naam(KOSH, KIT))
        helper = d["lines"][1]["saath"][0]
        self.assertEqual((sorted(d["anu"][helper["a"]]["at"][k][0] for k in helper["de"] if d["anu"][helper["a"]]["at"][k][0] != "H"), helper["naam2"]), (["O", "O", "O", "P"], "ADP"))
        self.assertEqual([(r["a"], r["b"]) for r in d["lines"]], [(0, None), (0, 1), (1, None)])


    def test_a_group_that_is_named_before_it_is_there_comes_on_its_name(self):
        """"Carboxyl ek chhota group hai, COOH, jo CO₂ se banta hai": the gas joined on the last word, and COOH was written nowhere (11.7.2 b, 31 December 2026)."""
        naam = am.Naam([{"naam": "Acetone", "smiles": "CC(=O)C"}, {"naam": "Acetoacetic acid", "smiles": "CC(=O)CC(=O)O"}], KIT)
        told = am.kahani([line(1, "Acetone dekho.", ("Acetone", "Acetone", "dikhna"), cheezein=["Acetone"]),
                          line(2, "Carboxyl ek chhota group hai, COOH, jo CO₂ se banta hai.", ("Carboxyl", "Carboxyl group", "dikhna", None, None, "label: COOH"), ("CO₂ se banta", "CO₂", "judna", None, None, "CO₂ jude, wahi carbon COOH ban jaaye"), cheezein=["CO₂", "Acetoacetic acid"], shape="badlaav")], naam)
        self.assertEqual([(p["shabd"], p["jalao"], bool(p.get("badlo"))) for p in told[1]["pal"]], [("Carboxyl", [], True), ("CO₂ se banta", ["COOH"], False)])      # and nobody has spoken of its carbons: they are not numbered

    def test_a_small_helper_that_is_all_in_what_comes_goes_over_whole_and_the_carbons_keep_their_numbers(self):
        kosh = [{"naam": "Acetone", "smiles": "CC(=O)C"}, {"naam": "Acetoacetic acid", "smiles": "CC(=O)CC(=O)O"}]
        lines = [line(1, "Acetone mein teen carbon hain.", ("teen carbon", "Acetone", "ginna", None, None, "teen carbon"), cheezein=["Acetone"]),
                 line(2, "CO₂ isme jud kar ise acetoacetic acid bana deta hai.", ("CO₂ isme jud", "CO₂", "judna", None, None, "COOH ban jaaye"), cheezein=["CO₂", "Acetoacetic acid"], shape="badlaav")]
        naam = am.Naam(kosh, KIT)
        d = am.rachna(am.kahani(lines, naam), naam)
        a, b, gas = d["anu"][0], d["anu"][1], d["lines"][1]["saath"][0]
        self.assertEqual((gas["poora"], len(gas["de"]), d["anu"][gas["a"]]["naam"]), (True, 3, "CO₂"))
        self.assertEqual((b["C"][:3], len(b["C"])), (a["C"], 4))
        self.assertIn(b["C"][3], b["samooh"]["COOH"][0])


@unittest.skipUnless(RD, "needs RDKit")
class InAFilm(unittest.TestCase):
    def setUp(self):
        self.lines = [{"roman": r["bol"]} for r in DOODH] + [{"roman": "Ab dukaan par chalo."}]
        chhaya = {"duniya": [PAAS, {"naam": "Dukaan", "scale": "insaan", "jagahen": ["Galla"]}], "vastu_kosh": KOSH, "lines": [{**r["row"], "cheezein": [r["pal"][0]["cheez"], r["pal"][-1]["cheez"]], "dekhna": "; ".join(p["dikhe"] for p in r["pal"])} for r in DOODH] + [{"n": 5, "duniya": "Dukaan", "cheezein": []}]}
        self.plan = {"khel": [], "nahi": [], "soch": {}, "lines_md": ""}
        self.out = ds.on_stage(chhaya, self.plan, self.lines)

    def test_its_lines_are_told_on_the_molecule_and_the_others_stay_where_they_are(self):
        self.assertEqual([r["duniya"] for r in self.out["lines"]], ["Dhaara: Molecule paas se"] * 4 + ["Dukaan"])
        k = self.plan["khel"][0]
        self.assertEqual((k["id"], [r["n"] for r in k["anu"]["lines"]], self.plan["nahi"]), ("anu-1", [1, 2, 3, 4], []))
        self.assertIn("no picture is asked for", ds._hukm(k["parchi"]))

    def test_a_shot_gets_what_is_drawn_on_its_own_lines(self):
        film = ds.apply({"shots": [{"id": "S1", "place": "Dhaara: Molecule paas se", "sentences": [{"roman": r["bol"]} for r in DOODH[:2]]}, {"id": "S2", "place": "Dhaara: Molecule paas se", "sentences": [{"roman": r["bol"]} for r in DOODH[2:]]}]}, self.plan)
        self.assertEqual([[r["n"] for r in s["ghatna"]["anu"]["lines"]] for s in film["shots"]], [[1, 2], [3, 4]])
        got = gf.for_player(film["shots"][1]["ghatna"], [{"dur": 5.0, "after": .4, "text": r["bol"]} for r in DOODH[2:]])
        self.assertEqual((got["g"]["duniya"], [r["n"] for r in got["g"]["anu"]["rows"]], got["jaanch"]), ("anu", [3, 4], ["line 4: nothing of the molecule is lit, changed or given on it"]))

    def test_the_learner_reads_the_places_own_name(self):
        self.assertEqual([sf.jagah_ka_naam(p) for p in ("Dhaara: Molecule paas se", "Manch: Dukaan", "Thylakoid", "")], ["Molecule paas se", "Dukaan", "Thylakoid", ""])


@unittest.skipUnless(RD and shutil.which("node"), "needs RDKit and node")
class OnTheStage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        naam = am.Naam(KOSH, KIT)
        sentences = [{"dur": 6.0, "after": .4, "text": r["bol"]} for r in TAALA]
        cls.film = am.for_player(am.rachna(am.kahani(TAALA, naam), naam), sentences)
        script = f"""global.window = {{JAAN: () => ({{golak: () => 0, cheez() {{}}}})}}; require({json.dumps(str(ROOT / 'bie/brain/khel/ghatna_anu.js'))});
const c = new Proxy({{}}, {{get: (o, k) => k in o ? o[k] : k === 'measureText' ? s => ({{width: 10 * s.length}}) : k === 'createRadialGradient' ? () => ({{addColorStop() {{}}}}) : () => 0, set: (o, k, v) => (o[k] = v, true)}});
const g = {json.dumps(cls.film['g'])}, F = window.ANU_FILM(g, {{}}, {{kit: {{}}}}), t = g.anu.rows[1].badlo, out = [];
for (const f of [t[0] + .001, t[0] + t[1] * .1, t[0] + t[1] * .5, t[0] + t[1] + .1, 13.5]) {{ F.paint(c, 1280, 720, 1, f, f, 576); const q = F.pal(f); out.push({{i: q.i, atoms: Object.fromEntries(q.atoms.filter(a => a.a > .01).map(a => [a.k, [a.el, a.p[0], a.p[1], a.a]])), likha: F.likhe().map(l => l), dekha: [F.gawah(f), F.jagah(f), F.badla(f), F.wahi(c, 1280, 720, 1, f, 576)], kaun: q.kaun.naam, saath: q.saath.map(s => [s.x, s.y, s.w, s.h])}}); }}
console.log(JSON.stringify(out));"""
        done = subprocess.run(["node", "-e", script], capture_output=True, text=True)
        assert done.returncode == 0, done.stderr[-1500:]
        cls.at = json.loads(done.stdout)

    def test_the_phosphate_goes_from_atp_to_its_place(self):
        before, off, half, after, _ = self.at
        new = [k for k, a in after["atoms"].items() if k not in before["atoms"] and a[0] == "P"]
        self.assertEqual((len(new), before["kaun"], after["kaun"]), (1, "Glucose", "Glucose 6-phosphate"))
        x, y, w, h = off["saath"][0]
        p0, p1, p2 = (q["atoms"][new[0]][1:3] for q in (off, half, after))
        self.assertTrue(abs(p0[0] - x) <= w and abs(p0[1] - y) <= h, (p0, off["saath"]))              # it sets out from ATP
        self.assertTrue(p2[0] < p1[0] < p0[0])

    def test_who_gives_stands_on_the_side_where_it_is_joined_on(self):
        """CO₂ stood on the right and flew across all of RuBP to the carbon at the far end (11.7.2's film b, line 5)."""
        for smiles, left in (("OC(=O)CC(=O)CCCC", True), ("CC(=O)CCCCC(=O)O", False)):
            naam = am.Naam([{"naam": "Hexanone", "smiles": "CC(=O)CCCC"}, {"naam": "Keto acid", "smiles": smiles}], KIT)
            rows = [line(1, "Hexanone dekho.", ("Hexanone", "Hexanone", "dikhna"), cheezein=["Hexanone"]), line(2, "CO₂ isme jud kar keto acid banata hai.", ("CO₂ isme jud", "CO₂", "judna", None, None, "COOH ban jaaye"), cheezein=["CO₂", "Keto acid"], shape="badlaav")]
            film = am.for_player(am.rachna(am.kahani(rows, naam), naam), [{"dur": 6.0, "after": .4, "text": r["bol"]} for r in rows])
            script = f"""global.window = {{JAAN: () => ({{golak: () => 0, cheez() {{}}}})}}; require({json.dumps(str(ROOT / 'bie/brain/khel/ghatna_anu.js'))});
const c = new Proxy({{}}, {{get: (o, k) => k in o ? o[k] : k === 'measureText' ? s => ({{width: 10 * s.length}}) : k === 'createRadialGradient' ? () => ({{addColorStop() {{}}}}) : () => 0, set: (o, k, v) => (o[k] = v, true)}});
const g = {json.dumps(film['g'])}, F = window.ANU_FILM(g, {{}}, {{kit: {{}}}}), t = g.anu.rows[1].badlo, out = [];
for (const u of [.1, .3, .5, .7]) {{ const f = t[0] + t[1] * u; F.paint(c, 1280, 720, 1, f, f, 576); const q = F.pal(f); out.push([q.saath[0].x, q.atoms.filter(a => a.aaya).map(a => a.p[0]), q.atoms.filter(a => !a.aaya).map(a => a.p[0])]); }}
console.log(JSON.stringify(out));"""
            done = subprocess.run(["node", "-e", script], capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr[-1500:])
            for x, going, stay in json.loads(done.stdout):
                self.assertEqual(x < 640, left)
                self.assertTrue(going)
                over = [p for p in going if (p > min(stay) + 90 if left else p < max(stay) - 90)]
                self.assertEqual(over, [], (smiles, stay))                 # on its way it passes over nobody

    def test_the_atoms_that_stay_do_not_move_while_it_changes(self):
        before, _, half, after, _ = self.at
        for k in set(before["atoms"]) & set(after["atoms"]):
            self.assertEqual(before["atoms"][k][1:3], half["atoms"][k][1:3], k)
            self.assertEqual(before["atoms"][k][1:3], after["atoms"][k][1:3], k)

    def test_the_look_at_the_film_can_ask_what_is_seen(self):
        for q in self.at:
            gawah, jagah, badla, wahi = q["dekha"]
            self.assertEqual((gawah["kaun"][0][1], gawah["kaun"][0][2], gawah["kaun"][0][3], len(jagah), wahi), (q["kaun"], 1, 1, 4, False))
            self.assertGreater(gawah["akshar"], 12)
        self.assertEqual(self.at[2]["dekha"][2], 1)

    def test_no_name_lies_on_another(self):
        for q in self.at:
            rows = q["likha"]
            for i, a in enumerate(rows):
                for b in rows[i + 1:]:
                    self.assertFalse(a[1] < b[3] and b[1] < a[3] and a[2] < b[4] and b[2] < a[4], (a, b))


class TheEyeFollowsTheVoice(unittest.TestCase):
    """Film b of 11.7.2 in rehearsal (31 December 2026): "aur glyceric acid teen carbon ka ek acid hai" was said over a molecule on which nothing stirred for four seconds. NIYAM TG-127."""

    def test_each_group_and_name_is_heard_on_its_word(self):
        from bie.brain.anu_manch import suno
        bol = "Ab 3-PGA ka naam todo: poora naam 3-phosphoglyceric acid hai, aur glyceric acid teen carbon ka ek acid hai."
        got = suno(bol, ["3-PGA", "RuBP"], [], 10.0, float(len(bol)) / 10)      # ten letters in a second
        self.assertEqual([g for _, g in got], ["@3-PGA", "COOH", "COOH", "C", "COOH"])
        self.assertEqual([round((t - 10) * 10) for t, _ in got], [bol.index("3-PGA"), bol.index("acid"), bol.index("acid", 60), bol.index("carbon"), bol.rindex("acid")])

    def test_what_the_moment_itself_lights_is_not_said_twice(self):
        from bie.brain.anu_manch import suno
        bol = "Phosphate yahan hai, aur yahan se bahut door, us sire par, ek aur phosphate."
        self.assertEqual([round(t, 1) for t, _ in suno(bol, [], [{"t": 0.2}], 0.0, len(bol) / 10)], [round(bol.rindex("phosphate") / 10, 1)])
        self.assertEqual(suno("Aage chalo, dekho kya hota hai.", ["RuBP", ""], [], 0.0, 3.0), [])

    def test_an_enzyme_named_after_a_molecule_is_not_that_molecule(self):
        from bie.brain.anu_manch import suno
        said = lambda bol: [g for _, g in suno(bol, ["RuBP", "CO₂"], [], 0.0, 9.0)]
        self.assertEqual(said("Isliye ise RuBP carboxylase-oxygenase kehna zyada sahi hai, aur chhote mein RuBisCO."), ["enz", "enz"])
        self.assertEqual(said("Yahi enzyme bahut der baad RuBP par CO₂ bhi jodta hai."), ["enz", "@RuBP", "@CO₂"])
        self.assertEqual(said("Is case mein base ka koi phase nahi."), [])


if __name__ == "__main__":
    unittest.main()
