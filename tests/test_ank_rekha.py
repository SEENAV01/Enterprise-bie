"""A number as a place on its line (bie/brain/ank_rekha.py, bie/brain/khel/ghatna_rekha.js). "680 nm se aage" and "lumen ka pH lagbhag 5 tak gir jaata hai" stood on a painted line on which nothing moved (11.6.2 and 11.6.3, 31 December 2026).
The earthquake, the years and the waves of a pond are our own."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import ank_rekha as ar  # noqa: E402
from bie.brain import dhaara_shot  # noqa: E402
from bie.brain import ghatna_film as gf  # noqa: E402

BHOOKAMP = {"naam": "Richter ki patti", "scale": "abstract", "jagahen": ["0 (kuch nahi)", "5", "10"], "cheezon_ki_jagah": "Seedhi patti baayein 0 se daayein 10."}
SAAL = {"naam": "Saalon ki timeline", "scale": "abstract", "jagahen": ["saal ki rekha", "1905", "1911"]}
TALAB = {"naam": "Lehar ki lambai", "scale": "abstract", "jagahen": ["lambai ki rekha", "20 cm", "30 cm"]}


def pal(shabd, dikhe):
    return {"shabd": shabd, "cheez": "patti", "kriya": "dikhna", "se": None, "tak": None, "dikhe": dikhe}


HILE = (("Bhuj mein bhookamp lagbhag 7 number ka tha, aur Kutch ke bahar lagbhag 5 ka.", [pal("lagbhag 7", "Bhuj ki sui lagbhag 7 par aaye"), pal("lagbhag 5", "Bahar ki sui lagbhag 5 par rahe")]),
        ("Is patti par har ek number das guna zyada Hilna hai.", [pal("das guna", "har ek number par ×10")]),
        ("Toh do number ka fark yaani sau guna zyada Hilna.", [pal("sau guna", "5 se 7 tak do kadam, har kadam par ×10")]))
BEETE = (("1905 mein Bangaal baanta gaya.", [pal("1905", "rekha par 1905 ka nishaan, label: Batwara")]), ("1911 mein woh phir joda gaya.", [pal("1911", "rekha par 1911 ka nishaan, label: Phir ek")]),
         ("1905 ke baad ke saal is taraf hain.", [pal("ke baad ke saal", "1905 se daayein ka hissa chamke")]))
PAANI = (("Paani par lehar chalti hai, aur chot se chot tak ki doori uski lambai hai.", [pal("lehar chalti", "lehar chale"), pal("chot se chot", "do choton ke beech naap ki lakeer; label: lambai")]),
         ("Chhota kankad 20 cm ki lehar banata hai.", [pal("20 cm", "rekha par 20 cm ka nishaan, label: Kankad; 20 cm ki lehar aaye")]), ("Bada patthar 30 cm ki lehar banata hai.", [pal("30 cm", "rekha par 30 cm ka nishaan, label: Patthar; 30 cm ki lambi lehar aaye")]),
         ("Kuch log ulta samajhte hain, par badi doori yaani lambi lehar.", [pal("ulta", "soch ke badal mein 20 se baayein chhoti lehar; 'par' par ✕ se toote"), pal("lambi lehar", "20 se daayein teer")]),
         ("Sirf badi lehar aaye toh Kankad chup rehta hai.", [pal("Sirf badi lehar", "sirf 30 cm ki lehar aaye"), pal("chup", "Kankad dhundhla rahe")]))


def kaho(world, lines, cheezein=()):
    form = {"duniya": [world], "lines": [{"n": i, "duniya": world["naam"], "cheezein": list(cheezein), "kriya": "dikhna"} for i in range(1, len(lines) + 1)]}
    return ar.banao(world, form, [{"roman": b} for b, _ in lines], {i: p for i, (_, p) in enumerate(lines, 1)})


def ops(d):
    return [[{k: v for k, v in p.items() if k != "shabd"} for p in x["pal"]] for x in d["lines"]]


class TheLine(unittest.TestCase):
    def test_what_is_a_line_and_how_far_it_goes(self):
        row = [{"text": "", "bol": ""}]
        self.assertEqual({k: v for k, v in ar.rekha(BHOOKAMP, row).items()}, {"naam": "Richter", "unit": "", "a": 0, "b": 10, "step": 1, "sire": [[0, "kuch nahi"]]})      # its ends are said
        got = ar.rekha(TALAB, row)
        self.assertEqual((got["naam"], got["unit"], got["a"] < 20, got["b"] > 30, (30 - got["a"]) % got["step"]), ("lambai", "cm", True, True, 0))      # no end is said: "more than 30" has a place too; each number of the form lies on a step
        self.assertIsNone(ar.rekha({**BHOOKAMP, "naam": "Graph", "jagahen": ["x ki rekha", "5", "10"]}, row))                                 # two axes are no line
        self.assertIsNone(ar.rekha({**BHOOKAMP, "jagahen": ["Richter ki patti", "upar"]}, row))
        self.assertIsNone(ar.rekha({**BHOOKAMP, "scale": "roz"}, row))

    def test_marks_with_what_stands_there_and_the_part_beyond(self):
        d = kaho(SAAL, BEETE)
        self.assertEqual(ops(d), [[{"nishan": 1905, "likha": "Batwara"}], [{"nishan": 1911, "likha": "Phir ek"}], [{"hissa": [1905, d["b"]]}]])

    def test_a_hand_goes_to_its_number_and_a_step_is_so_many_times_as_much(self):
        d = kaho(BHOOKAMP, HILE, ["Hilna"])
        self.assertEqual(ops(d), [[{"sui": "Bhuj", "tak": 7, "ank": "≈ "}, {"sui": "Bahar", "tak": 5, "ank": "≈ "}], [{"guna": 1}], [{"guna": 2}]])
        self.assertEqual(d["guna"], {"har": 10, "kya": "Hilna", "ulta": False, "ek_par": 5})      # one dot stands for the smallest that is told of
        self.assertEqual([x["haath"] for x in d["lines"]], [["Bhuj", "Bahar"]] * 3)

    def test_a_wave_is_as_long_as_its_number_and_a_wrong_thought_is_struck_out(self):
        got = ops(kaho(TALAB, PAANI))
        self.assertEqual(got[0][1], {**got[0][1], "naapo": True, "naam": "lambai"})
        self.assertEqual([p.get("lehar") for p in got[1] + got[2]], [None, 20, None, 30])
        self.assertTrue(got[3][0]["galat"] and got[3][0]["hissa"][1] == 20 and got[3][1] == {"kaat": True} and "galat" not in got[3][2])
        self.assertEqual((got[4][0]["akeli"], got[4][1]), (True, {"soye": 20}))

    def test_a_line_on_which_most_words_find_nothing_is_left(self):
        self.assertIsNone(kaho(SAAL, (BEETE[0], ("Log sadkon par aaye.", [pal("sadkon", "bheed sadak par")]), ("Akhbaar chhape.", [pal("Akhbaar", "akhbaar chhape")]))))

    def test_what_is_only_thought_stands_till_the_line_that_denies_it(self):
        lines = ((HILE[0]), ("Log sochte hain ki number badhe toh Hilna wahi rahta hai.", [pal("wahi rahta", "soch mein Bhuj ki sui 8 par jaaye")]), ("Par asal mein ulta hai: Hilna das guna badhta hai har ek number par.", [pal("ulta", "soch wala teer 'ulta' par ✕ se toote"), pal("das guna", "har ek number par ×10")]))
        d = kaho(BHOOKAMP, lines, ["Hilna"])
        g = gf.for_player({"rekha": d}, [{"dur": 5.0, "after": .4, "text": b} for b, _ in lines])["g"]["rekha"]
        thought = next(m for m in g["sui"]["Bhuj"] if m.get("galat"))
        self.assertTrue(g["rows"][2]["t0"] < thought["galat"] < g["rows"][2]["t1"])
        self.assertEqual(g["sui"]["Bhuj"][-1]["b"], 7)                                            # and the hand is back where it was


    def test_a_shot_that_begins_later_has_what_stood_there(self):
        """The marks of lines 24 and 25 were gone when line 28 came back to the line after another picture (11.6.2, film c)."""
        d = kaho(TALAB, PAANI)
        g = gf.for_player({"rekha": {**d, "lines": d["lines"][3:]}}, [{"dur": 5.0, "after": .4, "text": b} for b, _ in PAANI[3:]])["g"]["rekha"]
        self.assertEqual([(q["v"], q["likha"], q["t"] < 0) for q in g["nishan"]], [(20, "Kankad", True), (30, "Patthar", True)])
        h = kaho(BHOOKAMP, HILE, ["Hilna"])
        g = gf.for_player({"rekha": {**h, "lines": h["lines"][2:]}}, [{"dur": 5.0, "after": .4, "text": HILE[2][0]}])["g"]["rekha"]
        self.assertEqual({q: (m[0]["b"], m[0]["ank"]) for q, m in g["sui"].items()}, {"Bhuj": (7, "≈ "), "Bahar": (5, "≈ ")})


class OnTheStage(unittest.TestCase):
    def test_a_heading_moves_its_line_off_the_painting(self):
        lines = [b for b, _ in PAANI]
        md = "== f1\n" + "\n".join(f"{i}. [lehar-k1] {b}" for i, b in enumerate(lines, 1))
        form = {"duniya": [TALAB], "vastu_kosh": [], "lines": [{"n": i, "duniya": TALAB["naam"], "cheezein": [], "kriya": "dikhna", "dekhna": ""} for i in range(1, len(lines) + 1)]}
        plan = {"khel": [], "nahi": [], "soch": {"films": {"f1": {"lines": [{"n": i, "pal": p} for i, (_, p) in enumerate(PAANI, 1)]}}}, "lines_md": md}
        out = dhaara_shot.on_stage(form, plan, [{"roman": b} for b in lines])
        self.assertTrue(all(r["duniya"].startswith(dhaara_shot.DUNIYA) for r in out["lines"]), plan["nahi"])
        self.assertTrue(plan["khel"][0]["rekha"] and dhaara_shot.pictures(plan))
        film = {"shots": [{"id": "S1", "place": out["lines"][0]["duniya"], "sentences": [{"roman": b} for b in lines]}]}
        self.assertIn("rekha", dhaara_shot.apply(film, plan)["shots"][0]["ghatna"])

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_the_stage_draws_every_kind(self):
        for world, lines, things in ((BHOOKAMP, HILE, ["Hilna"]), (SAAL, BEETE, []), (TALAB, PAANI, [])):
            d = kaho(world, lines, things)
            got = gf.for_player({"rekha": d}, [{"dur": 6.0, "after": .4, "text": b} for b, _ in lines])
            self.assertEqual(got["jaanch"], [])
            read = "".join((ROOT / f"bie/brain/khel/{n}.js").read_text(encoding="utf-8") for n in ("ghatna_anu", "ghatna_rekha"))
            script = f"""global.window = {{JAAN: () => ({{golak: () => 0, cheez: () => false}})}}; {read}
const dots = {{n: 0}}, grad = () => ({{addColorStop() {{}}}}), c = new Proxy({{}}, {{get: (o, k) => k in o ? o[k] : k === 'measureText' ? s => ({{width: 10 * s.length}}) : k === 'createRadialGradient' || k === 'createLinearGradient' ? grad : k === 'drawImage' ? () => dots.n++ : () => 0, set: (o, k, v) => (o[k] = v, true)}});
const g = {json.dumps(got["g"])}, F = window.REKHA_FILM(g, {{}}, {{kit: {{}}}}), end = g.rekha.rows.at(-1).t1, likha = new Set(), badla = [];
for (let f = 0; f < end; f += .2) {{ F.paint(c, 1280, 720, 1, f, f, 576); F.likhe().forEach(l => likha.add(l[0])); F.gawah(f); badla.push(F.badla(f)); F.wahi(c, 1280, 720, 1, f, 576); const j = F.jagah(f); if (j.some(q => !(q >= 0 && q <= 100))) throw new Error('jagah ' + j); }}
dots.n = 0; F.paint(c, 1280, 720, 1, end - .1, end, 576); console.log(JSON.stringify({{dots: dots.n, likha: [...likha], badla: badla.reduce((a, b) => a + b, 0), pal: F.pal(end - .1), dekha: F.gawah(end - .1)}}));"""
            done = subprocess.run(["node", "-e", script], capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr[-1500:])
            got = json.loads(done.stdout)
            self.assertGreater(got["badla"], 5)
            if world is BHOOKAMP:
                self.assertEqual(got["dots"], 101)                                              # each of the hundred is there, and the one beside them
                self.assertTrue({"Hilna × 100", "Hilna × 1", "Bhuj ≈ 7", "Bahar ≈ 5"} <= set(got["likha"]), got["likha"])
            if world is TALAB:
                self.assertEqual(got["pal"]["lehren"], [30])                                    # "only the long one": the short one does not stand beside it
                self.assertTrue({"Kankad", "20 cm", "30 cm"} <= set(got["likha"]), got["likha"])


if __name__ == "__main__":
    unittest.main()
