"""One root behind three of the largest fault kinds of 12.2's and 12.6's films (23 December 2026): BIE knew a thing by
one name and counted by one rule, both written on Chapter 11. These tests hold for any chapter: the names come from the
film's own chhaya and script, a counter shows only what its line says, a reaction keeps its true counts on both sides,
and the corner says where a molecule came from only when it is known."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")):
    if p not in sys.path:
        sys.path.insert(0, p)

from bie.brain import bole_ginti, bole_naam, chhaya_film, studio_film  # noqa: E402
from test_chhaya_film import written  # noqa: E402

try:
    import rdkit  # noqa: F401
    RDKIT = True
except ImportError:
    RDKIT = False

FAT = "CCCCCCCCCCCCCCCC(=O)OCC(OC(=O)CCCCCCCCCCCCCCC)COC(=O)CCCCCCCCCCCCCCC"
KOSH = [
    {"naam": "PGAL", "asli_shakal": "Glyceraldehyde 3-phosphate (3-phosphoglyceraldehyde): teen carbon", "smiles": "O=CC(O)COP(=O)(O)O"},
    {"naam": "Pyruvic acid", "asli_shakal": "teen carbon: CH₃, C=O aur COOH", "smiles": "CC(=O)C(=O)O"},
    {"naam": "Fat molecule", "asli_shakal": "glycerol se judi teen poonch", "smiles": FAT},
    {"naam": "Glycerol", "smiles": "OCC(O)CO"}, {"naam": "Fatty acid", "smiles": "CCCCCCCCCCCCCCCC(=O)O"},
    {"naam": "Sucrose", "smiles": "OCC1OC(OC2(CO)OC(CO)C(O)C2O)C(O)C(O)C1O"},
    {"naam": "Glucose", "smiles": "OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O"},
    {"naam": "Acetyl CoA", "smiles": "CC(C)(COP(=O)(O)OP(=O)(O)OCC1OC(n2cnc3c(N)ncnc32)C(O)C1OP(=O)(O)O)C(O)C(=O)NCCC(=O)NCCSC(C)=O"},
    {"naam": "CoA", "smiles": "CC(C)(COP(=O)(O)OP(=O)(O)OCC1OC(n2cnc3c(N)ncnc32)C(O)C1OP(=O)(O)O)C(O)C(=O)NCCC(=O)NCCS"},
    {"naam": "CO₂", "smiles": "O=C=O"}, {"naam": "ATP"}, {"naam": "ADP"},
    {"naam": "Carbon", "scale": "kan", "asli_shakal": "kaala moti"},
    {"naam": "Gaadi", "asli_shakal": "chhoti rail gaadi", "scale": "roz"},
]
WORLD = {"W": {"at": {"Glucose": [40, 40], "Fat molecule": [50, 44], "mez": [70, 30]}}}


@unittest.skipUnless(RDKIT, "RDKit is not here")
class SpokenNames(unittest.TestCase):
    def names(self, *lines):
        chhaya_film.chhaya_molecules({"vastu_kosh": KOSH})
        return bole_naam.said({"vastu_kosh": KOSH}, list(lines), chhaya_film.actor, studio_film.KIT["molecules"])

    def says(self, what, line):
        studio_film.SAID_NAMES.clear()
        studio_film.SAID_NAMES.update(self.names())
        try:
            return studio_film.says(what, studio_film._tokens(line))
        finally:
            studio_film.SAID_NAMES.clear()

    def test_a_thing_is_known_by_every_name_the_script_gives_it(self):
        self.assertTrue(self.says("G3P", "Aur DHAP aasaani se PGAL mein badal jaata hai."))
        self.assertTrue(self.says("G3P", "Yeh 3-phosphoglyceraldehyde hai."))
        self.assertTrue(self.says("pyruvate", "Do pyruvic acid bante hain."))
        self.assertTrue(self.says("Fat molecule", "Uska tel tootta hai."))
        self.assertTrue(self.says("Sucrose", "Patti se aayi sugar beej mein jaati hai."))

    def test_a_shared_word_is_not_a_name(self):
        self.assertFalse(self.says("pyruvate", "Lactic acid banta hai."))           # "acid" names no one acid
        self.assertFalse(self.says("G3P", "Ek phosphate judta hai."))
        self.assertFalse(self.says("Sucrose", "Fat toot raha hai."))

    def test_the_scripts_own_definition_is_learnt(self):
        self.assertIn("triose sugar", self.names("PGAL, yaani triose sugar, aage jaata hai.")["G3P"])
        got = self.names("Protease yaani protein todne wala enzyme.", "Bis yaani do.", "Pyruvic acid yaani chhota molecule jo bacha.")
        self.assertFalse(any("todne" in n or "bacha" in n for v in got.values() for n in v))    # a description is no name

    def test_a_salt_is_its_acid_but_a_phosphate_is_not(self):
        self.assertEqual(bole_naam.acid_pair("Malic acid"), ["malate"])
        self.assertEqual(bole_naam.acid_pair("pyruvate"), ["pyruvic acid"])
        self.assertEqual(bole_naam.acid_pair("Glucose-6-phosphate"), [])

    def test_the_film_carries_the_names_and_the_page_times_by_them(self):
        s, _ = written([{"n": 1, "duniya": "W", "kriya": "aana-jaana", "cheezein": ["PGAL"], "raasta": "Glucose → mez",
                         "dekhna": "PGAL mez tak jaaye"}], WORLD, vastu=KOSH, texts={1: "Phir yahi PGAL aage badhta hai."})
        move = next(m for m in s[0]["moves"] if m["what"] == "G3P")
        studio_film.SAID_NAMES.clear()
        self.assertIsNone(studio_film.word_times({"moves": [move]}, s[0]["roman"], 6.0)["moves"][0].get("at"))
        studio_film.SAID_NAMES.update({"G3P": ["PGAL"]})
        self.assertIsNotNone(studio_film.word_times({"moves": [move]}, s[0]["roman"], 6.0)["moves"][0].get("at"))
        studio_film.SAID_NAMES.clear()


class SpokenCounts(unittest.TestCase):
    THINGS = {"Glucose": ["glucose"], "Carbon": ["carbon"], "Pyruvic acid": ["Pyruvic acid"], "ATP": ["ATP"], "PGAL": ["PGAL"],
              "Acetyl CoA": ["Acetyl CoA"], "NADH": ["NADH"], "Phosphate": ["phosphate"], "Force": ["force"], "Mol": ["mole"]}

    def got(self, line):
        return [(x["n"], x["thing"]) for x in bole_ginti.totals(bole_ginti.said(line, self.THINGS))]

    def test_the_number_goes_to_the_thing_it_counts(self):
        for line, want in (
                ("Aur bahar aate hain pyruvic acid ke do molecule, har ek mein teen carbon.", [(2, "Pyruvic acid"), (3, "Carbon")]),
                ("Aath acetyl CoA ke liye beej ko chaar glucose todne padenge, kyunki har glucose se do acetyl CoA milte hain.",
                 [(8, "Acetyl CoA"), (4, "Glucose")]),
                ("Dono se do-do PGAL, yaani kul chaar PGAL; har PGAL ki line par do ATP, toh 4 × 2 = 8 ATP bane.",
                 [(4, "PGAL"), (8, "ATP")]),
                ("Line ke ant mein 2 × Pyruvic acid hai, har ek 3C.", [(2, "Pyruvic acid"), (3, "Carbon")]),
                ("Is cheez par do force lagte hain.", [(2, "Force")])):                 # any subject's thing
            self.assertEqual(self.got(line), want, line)

    def test_what_is_no_count_counts_nothing(self):
        for line in ("Ek bhi carbon gaya nahi.", "Yeh 3-phosphoglyceric acid hai.", "Matlab ek glucose toota.",
                     "Carbon 6 par ek phosphate laga."):
            self.assertEqual(self.got(line), [], line)

    def test_carbon_gino_names_what_the_next_number_counts(self):
        self.assertEqual(self.got("Ab carbon gino: pehle chhe the, ab teen aur teen; ek bhi carbon gaya nahi."), [(6, "Carbon")])


@unittest.skipUnless(RDKIT, "RDKit is not here")
class TrueOnTheScreen(unittest.TestCase):
    def one(self, row, text, world=None):
        s, report = written([dict({"n": 1, "duniya": "W"}, **row)], world or WORLD, vastu=KOSH, texts={1: text})
        return s[0], report

    def test_six_carbons_are_six_carbons_not_six_glucoses(self):
        s, _ = self.one({"kriya": "ginna", "cheezein": ["Glucose", "Carbon"], "badlaav": "ginti: 6 carbon"},
                        "Glucose ka ek molecule, jisme chhe carbon hain.")
        self.assertEqual([(m["what"], m["gino"]["el"], m["gino"]["n"], m["gino"]["on"]) for m in s["moves"]],
                         [("glucose", "C", 6, "chhe")])                              # one glucose, its own six carbons ringed
        self.assertFalse([w for w in s["words"] if w["do"] == "count"])

    def test_atoms_are_counted_on_the_molecule_the_number_is_said_of(self):
        row = {"kriya": "ginna", "cheezein": ["PGAL", "Glycerol", "Carbon"], "badlaav": "ginti: 3 carbon"}
        s, _ = self.one(row, "Glycerol bhi teen carbon ka hai, isliye use PGAL banne ke liye bas thoda badalna padta hai.")
        self.assertEqual([m["what"] for m in s["moves"] if m.get("gino")], ["Glycerol"])
        s, _ = self.one(dict(row, cheezein=["Glucose", "Carbon"], badlaav="ginti: 5 carbon"), "Glucose mein paanch carbon hain.")
        self.assertFalse([m for m in s["moves"] if m.get("gino")])       # its structure has six: a wrong number is not drawn on it

    def test_each_counted_molecule_stands_over_what_it_is_said_of(self):
        """11.7.2's film a, line 29: PGA and oxaloacetic acid came one on the other over the C₃ plant, and a card read
        "3-PGA 3". Any two things of a picture will do here."""
        world = {"W": {"at": {"Tel wala diya": [20, 60], "Neela dabba": [78, 58], "dono dabbon": [50, 58]}, "clear": [[14, 16]]}}
        s, _ = self.one({"kriya": "ginna", "cheezein": ["PGAL", "Glucose"]},
                        "Tel wale diye mein teen carbon wala PGAL hai, aur neele dabbe mein chhe carbon wala glucose.", world)
        at = {m["what"]: m["points"][-1] for m in s["moves"] if m.get("gino")}
        self.assertEqual(sorted(at), ["G3P", "glucose"])
        self.assertLess(abs(at["G3P"][0] - 20), 5)
        self.assertLess(abs(at["glucose"][0] - 78), 5)
        self.assertFalse([w for w in s["words"] if w["do"] == "count"])                  # one PGAL of three carbons, not three PGALs
        s, _ = self.one({"kriya": "ginna", "cheezein": ["PGAL", "Glucose"]},
                        "Teen carbon wala PGAL hai, aur chhe carbon wala glucose.", {"W": {"at": {}, "clear": [[14, 16]]}})
        a, b = [m["points"][-1] for m in s["moves"] if m.get("gino")]
        self.assertGreater(abs(a[0] - b[0]) + abs(a[1] - b[1]), 20)                      # no place is told: still never one on the other

    def test_two_molecules_of_a_count_stand_side_by_side(self):
        s, _ = self.one({"kriya": "ginna", "cheezein": ["Glucose"], "badlaav": "ginti: 3 glucose"}, "Yahan teen glucose hain.")
        ends = sorted(m["points"][-1][0] for m in s["moves"] if m["what"] == "glucose")
        wide = chhaya_film.body("glucose")[0] * s["moves"][0]["size"]
        self.assertEqual(len(ends), 3)
        self.assertTrue(all(b - a >= wide for a, b in zip(ends, ends[1:])), (ends, wide))

    def test_no_molecule_covers_the_picture_and_a_meeting_keeps_one_scale(self):
        s, _ = self.one({"kriya": "tootna", "cheezein": ["Fat molecule", "Glycerol", "Fatty acid"],
                         "hisaab": {"pehle": {"Fat molecule": 1}, "baad": {"Glycerol": 1, "Fatty acid": 3}}},
                        "Fat glycerol aur fatty acids mein tootta hai.")
        r = s["reacts"][0]
        for x in r["inputs"] + r["outputs"]:
            wide = chhaya_film.body(x["what"])[0] * (x.get("size") or r["size"])
            self.assertTrue(3.4 <= wide <= chhaya_film.BODY_WIDE + 0.5, (x["what"], wide))
        self.assertFalse([x for x in r["outputs"] if x["what"] == "Fatty acid" and x.get("size")])

    def test_what_the_film_is_done_with_leaves(self):
        rows = [{"n": 1, "duniya": "W", "kriya": "tootna", "cheezein": ["Fat molecule", "Glycerol", "Fatty acid"],
                 "hisaab": {"pehle": {"Fat molecule": 1}, "baad": {"Glycerol": 1, "Fatty acid": 3}}},
                {"n": 2, "duniya": "W", "kriya": "aana-jaana", "cheezein": ["Glycerol"], "raasta": "Glucose → mez"},
                {"n": 3, "duniya": "W", "kriya": "aana-jaana", "cheezein": ["ATP"], "raasta": "Glucose → mez"},
                {"n": 4, "duniya": "W", "kriya": "aana-jaana", "cheezein": ["ATP"], "raasta": "Glucose → mez"}]
        s, _ = written(rows, WORLD, vastu=KOSH, texts={1: "Fat glycerol aur fatty acids mein tootta hai.",
                                                       2: "Glycerol aage jaata hai.", 3: "Ab ATP aata hai.", 4: "ATP phir aata hai."})
        till = {x["what"]: x.get("till") for x in s[0]["reacts"][0]["outputs"]}
        self.assertEqual(till, {"Glycerol": 1, "Fatty acid": 0})
        self.assertNotIn("till", (s[3]["reacts"] or [{"outputs": [{}]}])[0]["outputs"][0])

    def test_no_counter_when_the_line_says_no_number(self):
        s, report = self.one({"kriya": "ginna", "cheezein": ["ATP"], "badlaav": "ginti: bane ATP (4) lage ATP (2) se zyada"},
                             "Teesre mein ATP banta hai, kharche se zyada.")
        self.assertFalse([w for w in s["words"] if w["do"] == "count"])
        self.assertFalse([g for g in report["gaps"] if "ginna" in g])

    def sides(self, s):
        r = s["reacts"][0]
        side = lambda rows: sorted((x["what"], x.get("n") or 1) for x in rows)
        return side(r["inputs"]), side(r["outputs"])

    def test_both_sides_of_a_reaction_keep_their_counts(self):
        s, _ = self.one({"kriya": "tootna", "cheezein": ["Fatty acid", "CoA", "Acetyl CoA"],
                         "hisaab": {"pehle": {"Fatty acid": 1, "CoA": 8}, "baad": {"Acetyl CoA": 8}}},
                        "Fatty acid acetyl CoA ke tukdon mein kat jaata hai.")
        self.assertEqual(self.sides(s), ([("CoA", 8), ("Fatty acid", 1)], [("Acetyl CoA", 8)]))
        s, _ = self.one({"kriya": "roop badalna", "cheezein": ["ATP", "ADP"], "hisaab": {"pehle": {"ADP": 2}, "baad": {"ATP": 2}}},
                        "ADP se ATP bana.")
        self.assertEqual(self.sides(s), ([("ADP", 1)], [("ATP", 1)]))                # smallest whole numbers, alike

    def test_leaving_out_an_unsaid_thing_never_breaks_the_sum(self):
        # 12.6d, line 1: the unsaid starch was left out and the glucose it gave was not, so one fat became glucose
        kosh = KOSH + [{"naam": "Starch", "smiles": "OCC1OC(OC2C(CO)OC(OC3C(CO)OC(O)C(O)C3O)C(O)C2O)C(O)C(O)C1O"}]
        s, _ = written([{"n": 1, "duniya": "W", "kriya": "tootna", "cheezein": ["Starch", "Fat molecule"],
                         "hisaab": {"pehle": {"Starch": 1, "Fat molecule": 1}, "baad": {"Glucose": 3, "Glycerol": 1, "Fatty acid": 3}}}],
                       WORLD, vastu=kosh, texts={1: "Bade molecule, jaise fat, toot rahe the."})
        self.assertIn("Starch", {x["what"] for x in s[0]["reacts"][0]["inputs"]})

    def test_the_corner_says_an_origin_only_when_it_is_known(self):
        rows = [{"n": 1, "duniya": "W", "kriya": "tootna", "cheezein": ["Fat molecule", "Glycerol", "Fatty acid"],
                 "hisaab": {"pehle": {"Fat molecule": 1}, "baad": {"Glycerol": 1, "Fatty acid": 3}}},
                {"n": 2, "duniya": "W", "kriya": "tootna", "cheezein": ["Fatty acid", "CoA", "Acetyl CoA"],
                 "hisaab": {"pehle": {"Fatty acid": 1, "CoA": 8}, "baad": {"Acetyl CoA": 8}}},
                {"n": 3, "duniya": "W", "kriya": "judna", "cheezein": ["Glycerol", "Fatty acid", "Fat molecule"],
                 "hisaab": {"pehle": {"Glycerol": 1, "Fatty acid": 3}, "baad": {"Fat molecule": 1}}}]
        world = {"W": {"at": {"Krebs' cycle": [52, 46], "Fats": [48, 44], "Fat molecule": [50, 40]}}}
        s, _ = written(rows, world, vastu=KOSH, duniya={"W": {"jagahen": ["Fats (upar)", "Krebs' cycle (neeche)"]}},
                       texts={1: "Fat glycerol aur fatty acids mein tootta hai.", 2: "Fatty acid acetyl CoA mein kat jaata hai.",
                              3: "Glycerol aur fatty acids judkar fat banate hain."})
        came = [{x["what"]: x["came"] for x in q["reacts"][0]["inputs"]} for q in s]
        self.assertEqual(came[1]["Fatty acid"], "Fat molecule se")                  # the film showed it
        self.assertEqual(came[1]["CoA"], "ghol se")                                 # dissolved around every enzyme
        self.assertEqual(set(came[2].values()), {""})                               # a fat is not made "from a fat"
        self.assertFalse([c for q in came for c in q.values() if "krebs" in c.lower() or "fats" in c.lower()])

    def test_a_flow_plays_on_the_line_that_says_it_in_any_chapter(self):
        world = {"W": {"at": {"mez": [70, 30]}, "flow": {"what": "Gaadi", "points": [[10, 50], [90, 50]]}}}
        rows = [{"n": 1, "duniya": "W"}, {"n": 2, "duniya": "W"}, {"n": 3, "duniya": "W"}]
        s, _ = written(rows, world, vastu=KOSH, duniya={"W": {"peeche_chalti": "gaadi line par chalti rahe"}},
                       texts={1: "Ab ek nayi baat dekho.", 2: "Yeh gaadi aage hi jaati hai.", 3: "Bas itna yaad rakho."})
        self.assertEqual([[m["what"] for m in x["moves"] if m["loop"]] for x in s], [[], ["dot"], []])


@unittest.skipUnless(RDKIT, "RDKit is not here")
class SaidOnTheScreen(unittest.TestCase):
    """Dikhaya = bola, in any chapter: no unsaid name, no act of a part the line only names, no name left behind."""

    def test_a_word_is_cut_only_at_its_real_pieces(self):
        s, _ = written([{"n": 1, "duniya": "W", "dekhna": "'DE' alag chamke"}], WORLD, vastu=KOSH,
                       texts={1: "Yeh glyceraldehyde-3-phosphate dehydrogenase hai; de yaani hataana."})
        parts = [w["parts"] for w in s[0]["words"] if w["do"] == "split"]
        self.assertNotIn("GLYCERALHYDE-3-PHOSPHATE", [p for q in parts for p in q])

    def test_two_pieces_of_one_word_open_it_once(self):
        s, _ = written([{"n": 1, "duniya": "W", "dekhna": "'RED' lene wale molecule par aur 'OX' PGAL par, ek saath"}], WORLD, vastu=KOSH,
                       texts={1: "Redox yaani reduction aur oxidation dono saath."})
        self.assertEqual([(w["text"], w["parts"]) for w in s[0]["words"] if w["do"] == "split"], [("REDOX", ["RED", "OX"])])

    def test_a_prefix_is_cut_from_its_word_behind_a_number(self):
        s, _ = written([{"n": 1, "duniya": "W", "dekhna": "'BIS' alag, '3' wala carbon"}], WORLD, vastu=KOSH,
                       texts={1: "Isliye naam 1, 3-bisphosphoglycerate hai."})
        parts = [w["parts"] for w in s[0]["words"] if w["do"] == "split"]
        self.assertTrue(all(p == ["BIS", "PHOSPHOGLYCERATE"] for p in parts), parts)      # never a name the word does not hold

    def test_a_name_that_comes_back_with_its_picture_is_kept_clear_too(self):
        standing: list = []
        chhaya_film.big_words_clear({"sentences": [{"roman": "Yeh gaadi hai.", "pins": [{"label": "Gaadi", "x": 40, "y": 40}]}]}, standing)
        later = {"sentences": [{"roman": "Phir wahi.", "pins": [], "words": [{"text": "REDOX", "do": "show", "x": 40, "y": 40}]}]}
        self.assertTrue(chhaya_film.big_words_clear(later, standing))

    def test_a_label_that_says_something_leaves_with_its_line(self):
        world = {"W": {"at": {"Gaadi": [30, 60], "gaadi se dhuaan": [60, 40]}}}
        s, _ = written([{"n": 1, "duniya": "W", "dekhna": "label 'gaadi se dhuaan'"}], world, vastu=KOSH, texts={1: "Gaadi se dhuaan nikla."})
        self.assertTrue(all(p.get("passing") for p in s[0]["pins"] if not p.get("card")))

    def test_a_long_count_stays_in_the_frame(self):
        shot = {"sentences": [{"roman": "Do redox equivalents hain.", "pins": [], "words": [
            {"text": "redox equivalents", "do": "count", "x": 84, "y": 12, "parts": ["0", "2"]}, {"text": "PHOSPHORYLATION", "do": "show", "x": 50, "y": 86}]}]}
        chhaya_film.big_words_clear(shot)
        count, word = shot["sentences"][0]["words"]
        self.assertLessEqual(count["x"] + chhaya_film.big_half(count), 99.5)
        self.assertLessEqual(word["y"], 76)

    def test_a_big_word_stands_clear_of_names_and_of_the_question(self):
        shot = {"sentences": [
            {"roman": "Yeh gaadi hai.", "pins": [{"label": "Gaadi ka dibba", "x": 40, "y": 40}], "words": []},
            {"roman": "Ab yeh kya hai?", "pins": [], "words": [{"text": "REDOX", "do": "show", "x": 40, "y": 40},
                                                             {"text": "REDOX", "do": "split", "x": 40, "y": 40, "parts": ["RED", "OX"]},
                                                             {"text": "FAVOURED", "do": "show", "x": 50, "y": 8}]}]}
        self.assertEqual(len(chhaya_film.big_words_clear(shot)), 2)
        big = shot["sentences"][1]["words"]
        self.assertGreaterEqual(abs(big[0]["y"] - 40), 7)
        self.assertEqual((big[0]["x"], big[0]["y"]), (big[1]["x"], big[1]["y"]))
        self.assertGreater(big[2]["y"], 17)
        self.assertTrue(abs(big[2]["y"] - big[0]["y"]) >= 9 or abs(big[2]["x"] - big[0]["x"]) >= 22)

    def test_a_split_words_parts_stay_in_the_frame(self):
        page = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        body = re.search(r"function splitAt\(parts,x\)\{.*?\n.*?\}\);\}\n", page, re.S)[0]
        script = body + "for(const [p,x] of [[['BIS','BISPHOSPHOGLYCERATE'],50],[['RED','OX'],6],[['A','B','C'],97]])console.log(JSON.stringify(splitAt(p,x)));"
        done = subprocess.run(["node", "-e", script], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        for line, parts in zip(done.stdout.splitlines(), (["BIS", "BISPHOSPHOGLYCERATE"], ["RED", "OX"], ["A", "B", "C"])):
            at = json.loads(line)
            half = [min(13, len(p)) * 1.3 + 1.5 for p in parts]
            self.assertTrue(all(h <= c <= 100 - h for c, h in zip(at, half)), (parts, at))
            self.assertTrue(all(b - a >= h + g for a, b, h, g in zip(at, at[1:], half, half[1:])), (parts, at))

    def test_only_a_round_thing_rolls(self):
        page = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        self.assertIn("P.seen==='front'&&wheelLike(P)&&rolls(P)", page)
        rounds = re.compile(re.search(r"const ROUND=/(.+?)/i;", page)[1], re.I)
        self.assertTrue(all(rounds.search(n) for n in ("Gend", "Kaarkhana ka pahiya", "ATP ka sikka", "Carbon atom")))
        self.assertFalse([n for n in ("Mazdoor", "Kaarkhana", "Bhari trolley", "Krebs' cycle") if rounds.search(n)])

    def test_a_piece_the_line_only_points_at_carries_no_unsaid_name(self):
        row = {"n": 1, "duniya": "W", "kriya": "tootna", "cheezein": ["Glucose", "Glycerol"],
               "hisaab": {"pehle": {"Glucose": 1}, "baad": {"Glycerol": 2}}}
        s, _ = written([row], WORLD, vastu=KOSH, texts={1: "Phir yeh chhe carbon ka molecule teen-teen carbon ke do tukdon mein tootta hai."})
        self.assertEqual({x["what"]: x.get("unnamed") for r in s[0]["reacts"] for x in r["inputs"] + r["outputs"]},
                         {"glucose": "6 carbon", "Glycerol": "3 carbon"})
        s, _ = written([row], WORLD, vastu=KOSH, texts={1: "Glucose tootkar glycerol banta hai."})
        self.assertFalse([x for r in s[0]["reacts"] for x in r["inputs"] + r["outputs"] if "unnamed" in x])

    def test_several_things_that_break_on_one_line_need_no_origin(self):
        shots = [{"id": "S1", "sentences": [{"reacts": [{"split": True, "inputs": [{"what": "glucose"}, {"what": "sucrose", "breaks": True}],
                                                         "outputs": [{"what": "CO2"}]}]}]}]
        self.assertEqual(studio_film.came_from(shots, fill=False), [])

    def test_a_chapters_own_molecule_takes_its_name_with_it(self):
        written([{"n": 1, "duniya": "W"}], WORLD, vastu=KOSH)
        self.assertTrue(studio_film.molecule_name("Fat molecule"))
        self.assertFalse(studio_film.molecule_name("Krebs' cycle"))

    def test_things_gathered_in_a_place_need_not_stand_on_its_name(self):
        film = {"shots": [{"id": "S1", "sentences": [{"roman": "H⁺ lumen mein jama hue.", "pins": [{"label": "Lumen", "x": 86, "y": 70}],
                                                      "moves": [{"what": "H+", "to": "lumen", "points": [[20, 20], [60, 70]]}]}]}]}
        self.assertTrue([m for m in studio_film.path_end_problems(film) if "end the path on that pin" in m])
        film["shots"][0]["sentences"][0]["moves"][0]["inside"] = True
        self.assertFalse([m for m in studio_film.path_end_problems(film) if "end the path on that pin" in m])


class NothingStandsStill(unittest.TestCase):
    """Register 1.6: a pause of the screen is filled with the thing the voice names, from the picture's own map."""

    def test_a_named_place_is_where_the_picture_has_it(self):
        world = {"W": {"at": {"Acetyl CoA": [64, 42], "CoA": [86, 34], "pehla hissa": [20, 40], "doosra hissa": [70, 40],
                              "Gaadi": [30, 60], "bheed": [[1, 1], [9, 9]]}}}
        s, _ = written([{"n": 1, "duniya": "W"}, {"n": 2, "duniya": "W"}], world,
                       texts={1: "Yeh acetyl CoA gaadi par chadha.", 2: "Pehle hisse mein bheed thi."})
        self.assertEqual([(n["on"], n["x"], n["y"]) for n in s[0]["names"]], [("acetyl", 64.0, 42.0), ("gaadi", 30.0, 60.0)])
        self.assertFalse(s[1].get("names"))               # "pehle" and "hisse" name no one thing, a crowd is no one place

    def line(self, **more):
        return dict({"dur": 9.0, "zoom": {"x": 50, "y": 50, "scale": 1.0}, "track": []}, **more)

    def test_the_camera_goes_to_what_is_named_in_the_pause(self):
        turns = studio_film.quiet_turns(self.line(), [{"x": 20, "y": 30, "at": 1.0}, {"x": 80, "y": 60, "at": 5.0}])
        self.assertEqual([(c["x"], c["y"]) for c in turns][:1], [(20.0, 30.0)])
        self.assertIn((80.0, 60.0), [(c["x"], c["y"]) for c in turns])
        self.assertTrue(all(c["scale"] <= studio_film.cam_turn() for c in turns))
        last = max(turns, key=lambda c: c["at"])
        self.assertLess(9.0 - (last["at"] + last["ms"] / 1000), 3.5)

    def test_a_busy_line_and_a_line_that_names_nothing_are_left_alone(self):
        busy = self.line(dur=5.0, reacts=[{"delay": 0.3}], words=[{"at": 3.2}])
        self.assertEqual(studio_film.quiet_turns(busy, [{"x": 20, "y": 30, "at": 1.0}]), [])
        self.assertEqual(studio_film.quiet_turns(self.line(), []), [])

    def test_a_picture_that_changes_once_stands_still_before_and_after(self):
        # 11.10.4 b (1 January 2027): 33 of its 41 lines lay on pictures with drawn states, each held to be busy to its end; eight stood still for 3.5 s and more
        clip = {"fps": 12, "at": 0, "frames": ["a", "b"], "order": [0] * 60 + [1] * 48}
        here = [{"x": 20, "y": 30, "at": 1.0}]
        self.assertIn((4.9, 5.5), [(round(a, 1), round(b, 1)) for a, b in studio_film.busy_times(self.line(clip=clip), 9.0)])
        self.assertTrue(studio_film.quiet_turns(self.line(clip=clip), here))
        self.assertEqual(studio_film.quiet_turns(self.line(clip={"fps": 12, "frames": ["a", "b"]}), here), [])      # a clip that runs is movement all along
        still = self.line(track=[{"at": 3.0, "x": 50, "y": 50, "scale": 1.0, "ms": 1400}])
        self.assertEqual(studio_film.busy_times(still, 9.0), [(0.0, 0.6)])      # a turn to where the camera stands moves nothing
        self.assertIn((3.0, 4.8), studio_film.busy_times(self.line(dher=[{"pehle": 0, "kitne": 3, "at": 3.0}]), 9.0))

    def test_where_the_camera_cannot_come_closer_the_named_thing_lights(self):
        names = [{"on": "til", "x": 20, "y": 30, "at": 2.0}, {"on": "tel", "x": 80, "y": 60, "at": 5.0, "poly": [[70, 50], [90, 50], [90, 70]]}]
        held = self.line(track=[{"at": 0.6, "x": 20, "y": 30, "scale": 1.0, "light": 1, "ms": 1600, "quiet": 1}])
        studio_film.quiet_marks(held, names, "S1-0")
        self.assertEqual([(m["kind"], m["at"]) for m in held["sketch"]], [("ring", 2.0), ("area", 5.0)])
        self.assertEqual([u["at"] for u in held["unsketch"]], [5.0, 8.0])           # each goes as the next comes
        close = self.line(track=[{"at": 0.6, "x": 20, "y": 30, "scale": 1.2, "ms": 1600, "quiet": 1}])
        studio_film.quiet_marks(close, names, "S1-0")
        self.assertFalse(close.get("sketch"))                                       # the camera itself goes there

    def test_the_pictures_own_title_is_no_label_but_what_it_stands_for_is(self):
        world = {"Railway line": {"at": {"Railway line": [30, 60]}}}
        rows = [{"n": 1, "duniya": "Railway line", "dekhna": "label 'Railway line = respiration ka raasta'"},
                {"n": 2, "duniya": "Railway line", "dekhna": "label 'Railway line'"}]
        s, _ = written(rows, world, vastu=KOSH, texts={1: "Railway line hai respiration ka raasta.", 2: "Yahi railway line hai."})
        self.assertEqual([[p["label"] for p in x["pins"] if not p.get("card")] for x in s], [["Railway line = respiration ka raasta"], []])

    def test_a_word_that_names_no_thing_leaves_with_its_line(self):
        world = {"W": {"at": {"Gaadi": [30, 60], "khaali roop": [60, 40]}}}
        s, _ = written([{"n": 1, "duniya": "W", "dekhna": "label 'Gaadi'; label 'khaali roop'"}], world, vastu=KOSH,
                       texts={1: "Gaadi ka khaali roop dekho."})
        self.assertEqual({p["label"]: bool(p.get("passing")) for p in s[0]["pins"] if not p.get("card")},
                         {"Gaadi": False, "khaali roop": True})

    def test_a_question_holds_on_what_it_asks_about(self):
        turns = studio_film.quiet_turns(self.line(ask={"x": 40, "y": 40}), [{"x": 80, "y": 60, "at": 5.0}])
        self.assertEqual([(c["x"], c["y"]) for c in turns], [(40.0, 40.0)])


class ThreeSets(unittest.TestCase):
    """Navin, 23 December 2026, 23:09: the practice, regression and unseen sets stay apart."""

    def test_no_heading_is_in_two_sets(self):
        book = json.loads((ROOT / "bie/brain/teen_set.json").read_text(encoding="utf-8"))
        held = {h["heading"] for h in book["unseen"]["headings"] if not h["used"]}
        self.assertEqual(len(held), len([h for h in book["unseen"]["headings"] if not h["used"]]))
        self.assertFalse(held & set(book["abhyas"]["headings"]))
        self.assertTrue(all(h["for"] and h["what"] for h in book["unseen"]["headings"]))
        self.assertTrue((ROOT / book["regression"]["films"]).is_dir())
        for other in book["regression"]["others"]:
            self.assertTrue((ROOT / other).exists(), other)

    def test_an_unseen_heading_is_refused_while_faults_are_mended(self):
        import film_again
        self.assertTrue(film_again.unseen("h17-2-2a"))
        self.assertTrue(film_again.unseen("h13-4"))
        self.assertFalse(film_again.unseen("h12-6b"))
        done = subprocess.run([sys.executable, "-B", str(ROOT / "tools/film_again.py"), "--only", "h17-2-2"], capture_output=True, text=True)
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("kept unseen", done.stderr)

    def test_the_passed_films_are_formed_again_without_a_new_fault_kind(self):
        import film_again
        for one in film_again.passed():
            r = film_again.again(one)
            rows = film_again.table([r])
            self.assertFalse([(k, b, a) for k, b, a in rows if a > b], r["id"])
            self.assertEqual(r["exam"][0], r["exam"][1], r["exam_failed"])


class Measurement(unittest.TestCase):
    """tools/naap.py: what a heading cost, from the runs' own records (register 3.5)."""

    def rows(self):
        import naap
        link = lambda j: f"https://x/runs/vm-{j}-brain-studio"
        rec = lambda stage, tokens, start, end, status="ok", maker="claude", **job: {
            "summary": {"stage": stage, "status": status, "maker": maker, "usage": {"input_tokens": tokens, "output_tokens": 0}},
            "job": dict({"stage": stage}, **job), "result": {"started_at": start, "finished_at": end, "minutes": (end - start) / 60}}
        return naap, naap.rows({
            "s1": rec("script", 8_000_000, 60, 660, videos="h12-6"),
            "s2": rec("script", 1_000_000, 700, 760, videos="h12-6", fixes={"h12-6": {}}, from_run=link("s1")),
            "f0": rec("film", 5_000_000, 0, 600, status="failed", videos="h12-6a"),
            "fa": rec("film", 10_000_000, 1000, 1600, videos="h12-6a"),
            "fb": rec("film", 12_000_000, 1000, 1900, videos="h12-6b", status="needs_fix"),
            "fa2": rec("film", 0, 2000, 2060, videos="h12-6a", resume_from=link("fa")),
            "b1": rec("book", 40_000, 3000, 3060, videos="h12-6", maker="codex on the ChatGPT plan"),
            "z": rec("film", 99, 0, 60, videos="h11-6-3b")})

    def test_an_output_carries_the_runs_it_goes_on_from_once(self):
        naap, rows = self.rows()
        m = naap.measure(rows, "12.6")
        self.assertEqual(sorted(m["parts"]["film"]["jobs"]), ["fa", "fa2", "fb"])
        self.assertEqual(m["parts"]["script"]["jobs"], ["s2", "s1"])
        self.assertEqual(m["output"]["claude_tokens"], 31_000_000)
        self.assertEqual(m["output"]["codex_tokens"], 40_000)
        self.assertEqual(m["all"]["claude_tokens"], 36_000_000)                    # the failed try is in "all" only
        self.assertEqual(m["all"]["runs"], 7)

    def test_runs_side_by_side_are_counted_once_on_the_clock(self):
        naap, rows = self.rows()
        self.assertEqual(naap.measure(rows, "12.6")["parts"]["film"]["clock"], 16.0)       # 15 together, 1 after

    def test_names_of_headings_and_jobs(self):
        import naap
        self.assertEqual(naap.heading_of("h12-4-1"), ("12.4.1", ""))
        self.assertEqual(naap.heading_of("h12-6b"), ("12.6", "b"))
        self.assertEqual(naap.job_of("https://x/runs/vm-w11a-film-126a-brain-studio"), "w11a-film-126a")
        self.assertIn("Lakshya", naap.markdown(naap.measure(self.rows()[1], "12.6")))


if __name__ == "__main__":
    unittest.main()
