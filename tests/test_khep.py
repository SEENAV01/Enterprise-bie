"""Things that go from one place to another when the lines say so (bie/brain/khep.py, bie/brain/khel/ghatna_khep.js). "Shaam ko poonji wapas thaili mein rakh leta hai" had a ring round a heap (11.7.2, 31 December 2026). The post office and the piggy bank are our own."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import chitra_suchi as cs  # noqa: E402
from bie.brain import ghatna_film as gf  # noqa: E402
from bie.brain import khep  # noqa: E402

GULLAK = {"naam": "Gullak", "scale": "roz", "jagahen": ["gullak", "mummy ka purse", "dukaan", "mez"], "misaal_ka_mel": "bachat = jama starch (raat ke liye); jeb-kharch = aaj ki sugar"}
KOSH = [{"naam": "Bachat ke sikke", "asli_shakal": "sikkon ka dher", "rang": "neela ghera"}, {"naam": "Jeb-kharch", "asli_shakal": "ek sikka", "rang": "laal ghera"}, {"naam": "Dukaan ki rasid", "asli_shakal": "chhota kaagaz"}]
DAAK = {"naam": "Daakghar", "scale": "roz", "jagahen": ["laal dabba", "daakghar", "gaon"]}


def pal(shabd, cheez, kriya, dikhe="", se=None, tak=None):
    return {"shabd": shabd, "cheez": cheez, "kriya": kriya, "dikhe": dikhe, "se": se, "tak": tak}


ROZ = [{"n": 1, "bol": "Roz purse se bachat gullak mein jaati hai, aur mahine ke ant mein wapas purse mein.", "pal": [pal("bachat gullak mein", "Bachat ke sikke", "aana-jaana", "sikke gullak mein", "mummy ka purse", "gullak"), pal("wapas purse", "Bachat ke sikke", "aana-jaana", "sikke wapas", "mez", "mummy ka purse")]},
       {"n": 2, "bol": "Dukaan sirf jeb-kharch jaata hai.", "pal": [pal("jeb-kharch", "Jeb-kharch", "aana-jaana", "ek sikka dukaan ki or", "mummy ka purse", "dukaan")]},
       {"n": 3, "bol": "Dukaan rasid deti hai.", "pal": [pal("rasid", "Dukaan ki rasid", "dikhna", "dukaan ke paas rasid")]}]
GINTI = [{"n": 4, "bol": "Baarah rupaye ki bachat, do rupaye aur; kul chaudah: baarah wapas purse mein, do dukaan ko.", "pal": [pal("Baarah rupaye", "Bachat ke sikke", "ginna", "mummy ke purse ke sikke gine", None, "₹12"), pal("do rupaye aur", "Jeb-kharch", "ginna", "mez ke sikke", None, "₹14"),
          pal("baarah wapas", "Bachat ke sikke", "aana-jaana", "wapas", "gullak", "mummy ka purse"), pal("do dukaan", "Muft ka sikka", "aana-jaana", "dukaan ki or", "gullak", "dukaan")]}]


class TheAccount(unittest.TestCase):
    def setUp(self):
        self.d = khep.banao(GULLAK, KOSH, ROZ)

    def test_what_goes_and_where_it_lies_at_first(self):
        self.assertEqual(self.d["shuru"], [["Bachat ke sikke", "mummy ka purse", 5], ["Jeb-kharch", "mummy ka purse", 1]])
        self.assertEqual([(v["kism"], v["mel"]) for v in self.d["cheez"].values()], [("sikka", "bachat = jama starch"), ("sikka", "jeb-kharch = aaj ki sugar")])

    def test_it_goes_on_from_where_it_came_to(self):
        there, back = (m["chale"][0] for m in self.d["rows"][0]["pal"])
        self.assertEqual((there["se"], there["tak"], there["n"]), ("mummy ka purse", "gullak", 5))
        self.assertEqual((back["se"], back["se_hokar"], back["tak"], back["n"]), ("gullak", "mez", "mummy ka purse", 5))      # it lay in the gullak, whatever place the form sends it from

    def test_what_is_told_once_more_is_first_quietly_back(self):
        again = khep.banao(GULLAK, KOSH, [ROZ[1], {**ROZ[1], "n": 9}])
        self.assertEqual([(c.get("chup"), c["se"], c["tak"]) for c in again["rows"][1]["pal"][0]["chale"]], [(True, "dukaan", "mummy ka purse"), (None, "mummy ka purse", "dukaan")])

    def test_a_paper_comes_where_it_is_spoken_of(self):
        self.assertEqual(self.d["rows"][2]["pal"][0], {"shabd": "rasid", "kaagaz": ["dukaan"], "naam": "Dukaan ki rasid"})

    def test_a_sum_is_put_together_and_shared_out(self):
        d = khep.banao(GULLAK, KOSH, GINTI)
        a, b, c, e = d["rows"][0]["pal"]
        self.assertEqual((a["gin"]["n"], b["gin"]["n"], b["card"]), (12, 2, "12 + 2 = 14"))
        self.assertEqual([(x["kya"], x["tak"], x["n"]) for x in b["chale"]], [("Bachat ke sikke", "gullak", 12), ("Jeb-kharch", "gullak", 2)])
        self.assertEqual([(x["kya"], x["tak"], x["n"]) for x in c["chale"]], [("Bachat ke sikke", "mummy ka purse", 12)])
        self.assertEqual([(x["kya"], x["naam"], x["tak"], x["n"]) for x in e["chale"]], [("Jeb-kharch", "Muft ka sikka", "dukaan", 2)])      # the two that are left are what goes: none comes from nowhere

    def test_what_others_become_lay_nowhere_before(self):
        self.assertEqual([x[0] for x in khep.banao(GULLAK, KOSH, GINTI)["shuru"]], ["Bachat ke sikke", "Jeb-kharch"])

    def test_what_a_coin_joins_lies_there_already(self):
        rows = [{"n": 1, "bol": "Mummy ka diya ek sikka jeb-kharch hai jo bachat ke saath judta hai.", "pal": [pal("jeb-kharch", "Jeb-kharch", "aana-jaana", "sikka gullak mein", "mummy ka purse", "gullak")]}]
        self.assertEqual(khep.banao(GULLAK, KOSH, rows)["shuru"], [["Jeb-kharch", "mummy ka purse", 1], ["Bachat ke sikke", "gullak", 5]])

    def test_nothing_is_ever_made_or_lost(self):
        for rows in (ROZ, GINTI, [*ROZ, *GINTI]):
            k = khep.Khaata(GULLAK, KOSH, rows)
            for name, _, n in k.shuru:
                self.assertIn(sum(k.hai[name].values()), (0, n), name)

    def test_letters_go_too_and_light_does_not(self):
        rows = [{"n": 1, "bol": "Chitthi laal dabbe se daakghar jaati hai.", "pal": [pal("Chitthi", "Chitthi", "aana-jaana", "chitthi jaaye", "laal dabba", "daakghar")]}]
        self.assertEqual(khep.banao(DAAK, [], rows)["cheez"]["Chitthi"]["kism"], "kaagaz")
        self.assertIsNone(khep.banao(DAAK, [], [{**rows[0], "pal": [pal("Roshni", "Roshni", "aana-jaana", "roshni pade", "gaon", "daakghar")]}]))
        self.assertIsNone(khep.banao(DAAK, [], [{"n": 1, "bol": "Yeh daakghar hai.", "pal": [pal("daakghar", "Daakghar", "dikhna", "daakghar")]}]))


class InAFilm(unittest.TestCase):
    def film(self):
        return {"shots": [{"id": "S1", "place": "Gullak", "visual": {"type": "cutaway", "parts": [{"id": "h1", "name": "Bachat ke sikke"}]}, "sentences": [{"roman": r["bol"], "voice": "x", "acts": [{"part": "h1", "do": "go"}]} for r in ROZ]}]}

    def test_the_shot_keeps_its_picture_and_its_lines_and_nothing_else(self):
        film, at = self.film(), {"gullak": [20, 60], "mummy ka purse": [70, 60], "dukaan": [90, 40], "mez": [50, 80]}
        form = {"duniya": [GULLAK], "vastu_kosh": KOSH}
        self.assertEqual(khep.apply(film, {"worlds": {"Gullak": {"at": at}}}, form, {str(r["n"]): r["pal"] for r in ROZ}), ["S1"])
        shot = film["shots"][0]
        self.assertEqual((shot["visual"]["parts"], shot["sentences"][0], shot["ghatna"]["khep"]["at"]["gullak"]), ([], {"roman": ROZ[0]["bol"], "voice": "x"}, [20.0, 60.0]))
        self.assertEqual(khep.apply(self.film(), {"worlds": {"Gullak": {"at": {k: v for k, v in at.items() if k != "dukaan"}}}}, form, {str(r["n"]): r["pal"] for r in ROZ}), [])      # a place that the picture does not have: nothing can go there

    def test_what_goes_is_not_painted(self):
        shadow = {"duniya": [GULLAK], "vastu_kosh": KOSH, "lines": [{"n": r["n"], "duniya": "Gullak", "cheezein": [p["cheez"] for p in r["pal"]], "kriya": r["pal"][0]["kriya"], "raasta": "", "dekhna": ""} for r in ROZ]}
        got = cs.maang({"f": (shadow, [{"roman": r["bol"]} for r in ROZ])}, {"f": {str(r["n"]): r["pal"] for r in ROZ}})["Gullak"]
        self.assertLessEqual({"Bachat ke sikke", "Jeb-kharch"}, set(got["apna"]))
        self.assertFalse(set(got["parts"]) & {"Bachat ke sikke", "Jeb-kharch"})

    def khelo(self, rows: list, times: str) -> list:
        """The stage at these seconds: what lies where, what is written, and that the look finds its way about."""
        film = {"shots": [{"id": "S1", "place": "Gullak", "visual": {"type": "cutaway"}, "sentences": [{"roman": r["bol"]} for r in rows]}]}
        khep.apply(film, {"worlds": {"Gullak": {"at": {"gullak": [20, 60], "mummy ka purse": [70, 60], "dukaan": [90, 40], "mez": [50, 80]}}}}, {"duniya": [GULLAK], "vastu_kosh": KOSH}, {str(i): r["pal"] for i, r in enumerate(rows, 1)})
        g = gf.for_player(film["shots"][0]["ghatna"], [{"dur": 6.0, "after": .4, "text": r["bol"]} for r in rows])["g"]
        read = "".join((ROOT / f"bie/brain/khel/{n}.js").read_text(encoding="utf-8") for n in ("ghatna_anu", "ghatna_khep"))
        script = f"""global.window = {{JAAN: () => ({{golak: () => 0, cheez: () => false}})}}; {read}
const c = new Proxy({{}}, {{get: (o, k) => k in o ? o[k] : k === 'measureText' ? s => ({{width: 10 * s.length}}) : k === 'createRadialGradient' ? () => ({{addColorStop() {{}}}}) : () => 0, set: (o, k, v) => (o[k] = v, true)}});
const g = {json.dumps(g)}, F = window.KHEP_FILM(g, {{}}, {{kit: {{}}}}), m = g.khep.rows[0].pal.flatMap(p => p.chale || [])[0], out = [];
for (const f of {times}) {{ F.paint(c, 1280, 720, 1, f, f, 576); out.push({{sab: Object.fromEntries(F.pal(f).cheez.map(x => [x.t, x.sab.map(e => e.jagah)])), likha: F.likhe(), dekha: [F.gawah(f), F.jagah(f), F.badla(f), F.wahi(c, 1280, 720, 1, f, 576)]}}); }}
console.log(JSON.stringify(out));"""
        done = subprocess.run(["node", "-e", script], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr[-1500:])
        return json.loads(done.stdout)

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_on_the_stage_each_coin_lies_where_the_account_says(self):
        first, going, there, back, end = self.khelo(ROZ, "[0, m.t + m.d * .5, m.t + m.d + .05, 6.3, 12.7]")
        self.assertEqual([q["sab"]["Bachat ke sikke"] for q in (first, there, back)], [["mummy ka purse"] * 5, ["gullak"] * 5, ["mummy ka purse"] * 5])
        self.assertIn("", going["sab"]["Bachat ke sikke"])
        self.assertEqual(end["sab"]["Jeb-kharch"], ["dukaan"])
        self.assertIn("bachat = jama starch", [l[0] for l in there["likha"]])
        self.assertEqual((there["dekha"][0]["kaun"][0][2:4], len(there["dekha"][1])), ([1, 1], 4))

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_on_the_stage_a_sum_leaves_no_coin_over(self):
        first, end = self.khelo(GINTI, "[0, 6.6]")
        self.assertEqual({k: len(v) for k, v in first["sab"].items()}, {"Bachat ke sikke": 12, "Jeb-kharch": 2, "Muft ka sikka": 0})
        self.assertEqual((end["sab"]["Bachat ke sikke"], end["sab"]["Jeb-kharch"]), (["mummy ka purse"] * 12, ["dukaan"] * 2))


if __name__ == "__main__":
    unittest.main()
