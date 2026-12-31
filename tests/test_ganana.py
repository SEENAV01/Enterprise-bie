"""A sum on a board told as the things that are counted (bie/brain/ganana.py, bie/brain/khel/ghatna_ganana.js). "6 × 3 = 18 ATP" was writing on an empty board (11.7.2, 31 December 2026). The sweet shop and the fruit seller are our own."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import dhaara_shot, ganana  # noqa: E402
from bie.brain import ghatna_film as gf  # noqa: E402

KIT = json.loads((ROOT / "bie/brain/molecule_kit.json").read_text(encoding="utf-8"))["molecules"]
KOSH = [{"naam": "Laddoo", "asli_shakal": "gol mithai", "rang": "narangi"}, {"naam": "Barfi", "asli_shakal": "chaukor mithai", "rang": "safed"}, {"naam": "Rupaye", "asli_shakal": "sikka"}, {"naam": "Dabba", "asli_shakal": "gatte ka dabba"}]
BOARD = {"naam": "Mithai ka hisaab", "scale": "abstract", "jagahen": ["board"]}


def pal(shabd, tak=None, dikhe="", kriya="dikhna", cheez="Board"):
    return {"shabd": shabd, "cheez": cheez, "kriya": kriya, "se": None, "tak": tak, "dikhe": dikhe}


def kaho(world, *lines):
    """The board's lines told: [(the voice, its moments)]."""
    form = {"duniya": [world], "vastu_kosh": KOSH, "lines": [{"n": i, "duniya": world["naam"], "cheezein": [], "kriya": "dikhna"} for i in range(1, len(lines) + 1)]}
    return ganana.banao(world, form, [{"roman": b} for b, _ in lines], {i: p for i, (_, p) in enumerate(lines, 1)}, KIT)


GUNA = (("Paanch dabbon mein kitne laddoo aayenge?", [pal("kitne laddoo", dikhe="board khaali; ?")]), ("Clue yeh hai: har dabba barabar hai, bas paanch se guna karo.", [pal("paanch se guna")]),
        ("Har dabbe mein 4 laddoo, toh 5 × 4 = 20 laddoo.", [pal("5 × 4 = 20 laddoo", "5 × 4 = 20 laddoo")]),
        ("Kuch log 10 laddoo kehte hain, par doosri tah ke 10 laddoo bhi hain.", [pal("10 laddoo", dikhe="halki soch-style mein"), pal("doosri tah ke 10 laddoo", "10 + 10 = 20 laddoo")]))
BILL = (("Subah ke 2 laddoo aur shaam ka 1 laddoo milkar 3 laddoo hue, aur barfi sirf 2.", [pal("Subah ke 2 laddoo", "Subah | 2 laddoo | 2 barfi"), pal("shaam ka 1 laddoo", "Shaam | 1 laddoo"), pal("3 laddoo", "Kul | 3 laddoo | 2 barfi")]),)


class ReadingASum(unittest.TestCase):
    def test_what_the_form_writes(self):
        v = ganana.vakya
        self.assertEqual(v("6 × 3 = 18 ATP")["l"], [(6, 3, "ATP")])
        self.assertEqual(v("2 × (1 ATP + 1 NADPH) = 2 ATP + 2 NADPH")["l"], [(2, 1, "ATP"), (2, 1, "NADPH")])
        self.assertEqual((v("1 CO₂ → 2 3-PGA")["op"], v("1 CO₂ → 2 3-PGA")["r"]), ("→", [(1, 2, "3-PGA")]))
        self.assertEqual((v("Kul | 3 laddoo | 2 barfi")["label"], v("Kul | 3 laddoo | 2 barfi")["l"]), ("Kul", [(1, 3, "laddoo"), (1, 2, "barfi")]))

    def test_a_wrong_sum_and_no_sum_are_none(self):
        for text in ("6 × 3 = 17 ATP", "12 + 5 = 18 ATP", "p1", "laddoo", None, "3 ATP", "E = mc²", "a = b = c"):
            self.assertIsNone(ganana.vakya(text), text)

    def test_what_the_voice_counts(self):
        self.assertEqual(ganana.gine_hue("ek ATP aur chhe NADPH"), [(1, 1, "ATP"), (1, 6, "NADPH")])
        self.assertEqual(ganana.gine_hue("do 3-PGA"), [(1, 2, "3-PGA")])
        self.assertEqual(ganana.gine_hue("chhe se guna"), [])

    def test_a_measure_is_nothing_to_count(self):
        self.assertIsNone(kaho(BOARD, ("Do kilo ke 5 packet, 5 × 2 = 10 kg.", [pal("5 × 2 = 10 kg", "5 × 2 = 10 kg")])))
        self.assertIsNone(kaho({**BOARD, "scale": "roz"}, GUNA[2]))


class OnTheBoard(unittest.TestCase):
    def test_a_product_has_a_column_for_each_group(self):
        d = kaho(BOARD, *GUNA)
        self.assertEqual(len(d["scenes"]), 1)
        s = d["scenes"][0]
        self.assertEqual((s["roop"], s["a"], s["parat"]), ("guna", 5, [{"u": "Laddoo", "n": 4}]))
        self.assertEqual([{k: v for k, v in p.items() if k != "shabd"} for x in d["lines"][:3] for p in x["pal"]],
                         [{"puchho": ["Laddoo"]}, {"sir": True}, {"bhar": [0], "pehle_bola": "4 laddoo", "kul": [0], "card": "5 × 4 = 20 laddoo"}])

    def test_a_wrong_thought_is_a_part_of_what_lies_there(self):
        wrong, right = kaho(BOARD, *GUNA)["lines"][3]["pal"]
        self.assertEqual((wrong["hissa"], wrong["galat"], right["hissa"], right["card"]), ([0, 2], True, [0, 4], "10 + 10 = 20 laddoo"))

    def test_the_sum_of_a_bill_comes_from_its_rows(self):
        d = kaho(BOARD, *BILL)
        rows = d["scenes"][0]["pankti"]
        self.assertEqual([(r["label"], r["ham"], bool(r.get("kul"))) for r in rows], [("Subah", [[2, "Laddoo"], [2, "Barfi"]], False), ("Shaam", [[1, "Laddoo"]], False), ("Kul", [[3, "Laddoo"], [2, "Barfi"]], True)])
        S = ganana.for_player(d, [{"dur": 7.0, "after": .4, "text": BILL[0][0]}])["g"]["ganana"]["scenes"][0]
        self.assertEqual([x["se"] for x in S["cheez"] if x["r"] == 2 and x["u"] == "Laddoo"], [[0, 0], [0, 1], [1, 0]])

    def test_a_total_that_does_not_add_up_is_no_total(self):
        d = kaho(BOARD, (BILL[0][0], [*BILL[0][1][:2], pal("4 laddoo", "Kul | 4 laddoo")]))
        self.assertFalse(any(r.get("kul") for s in d["scenes"] for r in s["pankti"]))

    def test_in_and_out(self):
        d = kaho({"naam": "Andar-bahar", "scale": "abstract", "jagahen": ["Andar", "Bahar"]}, ("Dekho kya andar jaata hai aur kya bahar aata hai.", [pal("kya andar")]), ("Andar jaate hain teen Rupaye, aur bahar aata hai ek laddoo.", [pal("teen Rupaye", "p1")]),
                 ("Barfi to is hisaab mein kahin nahi.", [pal("Barfi to is hisaab mein kahin nahi")]))
        self.assertEqual(d["scenes"][0]["pankti"], [{"andar": [3, "Rupaye"], "bahar": [1, "Laddoo"]}])
        self.assertEqual((d["lines"][0]["pal"][0]["sir"], d["lines"][2]["pal"][0]["nahi"]), (True, "Barfi"))
        S = ganana.for_player(d, [{"dur": 5.0, "after": .4, "text": "x"}] * 3)["g"]["ganana"]["scenes"][0]
        gone, come = [x for x in S["cheez"] if x["c"] == 0], [x for x in S["cheez"] if x["c"] == 1]
        self.assertTrue(all(x["paar"] > x["t"] for x in gone) and min(x["t"] for x in come) > max(x["paar"] for x in gone) - .5)
        S = ganana.for_player(d, [{"dur": 7.0, "after": .4, "text": "Dekho kya andar jaata hai aur kya bahar aata hai."}, *[{"dur": 5.0, "after": .4, "text": "x"}] * 2])["g"]["ganana"]["scenes"][0]
        (a, b, left), (b2, end, right) = S["taraf"]               # the empty table: each side on its own word, one after the other
        self.assertEqual((left, right, b == b2, end), (0, 1, True, 7.4))
        self.assertLess(a + .8, b)

    def test_a_shot_that_begins_later_has_what_was_there(self):
        d = kaho(BOARD, *GUNA)
        S = ganana.for_player({**d, "lines": d["lines"][3:]}, [{"dur": 6.0, "after": .4, "text": GUNA[3][0]}])["g"]["ganana"]["scenes"][0]
        self.assertEqual((len(S["cheez"]), max(x["t"] for x in S["cheez"]) < 0, S["ank"][-1][2:]), (20, True, [20, 1]))

    def test_the_count_grows_and_stands_when_it_is_said(self):
        d = kaho(BOARD, *GUNA)
        S = ganana.for_player(d, [{"dur": 6.0, "after": .4, "text": b} for b, _ in GUNA])["g"]["ganana"]["scenes"][0]
        self.assertEqual([a[2] for a in S["ank"]], [4, 8, 12, 16, 20, 20])
        self.assertTrue(12.8 < S["ank"][-1][0] < 19.2)

    def test_a_heading_moves_its_board_off_the_empty_ground(self):
        form = {"duniya": [BOARD], "vastu_kosh": KOSH, "lines": [{"n": i, "duniya": BOARD["naam"], "cheezein": [], "kriya": "dikhna", "dekhna": ""} for i in range(1, 5)]}
        lines = [b for b, _ in GUNA]
        md = "== f1\n" + "\n".join(f"{i}. [mithai-k1] {b}" for i, b in enumerate(lines, 1))
        plan = {"khel": [], "nahi": [], "soch": {"films": {"f1": {"lines": [{"n": i, "pal": p} for i, (_, p) in enumerate(GUNA, 1)]}}}, "lines_md": md}
        out = dhaara_shot.on_stage(form, plan, [{"roman": b} for b in lines])
        moved = {r["duniya"] for r in out["lines"]}
        self.assertTrue(all(str(m).startswith(dhaara_shot.DUNIYA) for m in moved), (moved, plan["nahi"]))

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_the_stage_draws_every_kind(self):
        for lines, world in ((GUNA, BOARD), (BILL, BOARD), ((("Dekho kya andar jaata hai aur kya bahar aata hai.", [pal("kya andar")]), ("Andar jaate hain teen Rupaye, aur bahar aata hai ek laddoo.", [pal("teen Rupaye", "p1")])), {"naam": "A", "scale": "abstract", "jagahen": ["Andar", "Bahar"]}), ((("Andar jaate hain teen Rupaye, aur bahar aata hai ek laddoo.", [pal("teen Rupaye", "p1")]),), {"naam": "A", "scale": "abstract", "jagahen": ["Andar", "Bahar"]}),
                             ((("Ek CO₂ se do 3-PGA bane, har 3-PGA ko ek ATP.", [pal("do 3-PGA", "1 CO₂ → 2 3-PGA"), pal("ek ATP", "2 × (1 ATP) = 2 ATP")]),), BOARD)):
            d = kaho(world, *lines)
            g = gf.for_player({"ganana": d}, [{"dur": 6.0, "after": .4, "text": b} for b, _ in lines])["g"]
            read = "".join((ROOT / f"bie/brain/khel/{n}.js").read_text(encoding="utf-8") for n in ("ghatna_anu", "ghatna_ganana"))
            script = f"""global.window = {{JAAN: () => ({{golak: () => 0, cheez: () => false}})}}; {read}
const c = new Proxy({{}}, {{get: (o, k) => k in o ? o[k] : k === 'measureText' ? s => ({{width: 10 * s.length}}) : k === 'createRadialGradient' ? () => ({{addColorStop() {{}}}}) : () => 0, set: (o, k, v) => (o[k] = v, true)}});
const g = {json.dumps(g)}, F = window.GANANA_FILM(g, {{}}, {{kit: {{}}}}), end = g.ganana.rows.at(-1).t1, out = [];
for (let f = 0; f < end; f += .2) {{ F.paint(c, 1280, 720, 1, f, f, 576); F.gawah(f); F.jagah(f); F.badla(f); F.wahi(c, 1280, 720, 1, f, 576); }}
F.paint(c, 1280, 720, 1, end - .1, end, 576); console.log(JSON.stringify({{n: F.pal(end - .1).hai.length, likha: F.likhe().map(l => l[0]), dekha: F.gawah(end - .1), jagah: F.jagah(end - .1)}}));"""
            done = subprocess.run(["node", "-e", script], capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr[-1500:])
            got = json.loads(done.stdout)
            self.assertEqual(got["n"], ganana.kitne(d["scenes"][0]) if d["scenes"][0]["roop"] != "aarpaar" else 4)
            self.assertTrue(got["likha"] and all(0 <= q <= 100 for q in got["jagah"]))


if __name__ == "__main__":
    unittest.main()
