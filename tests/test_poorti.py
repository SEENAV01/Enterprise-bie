"""A need whose holes are filled (bie/brain/poorti.py). A child's cart of our own: four wheels and two poles; no line of any book."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import dhaara_shot  # noqa: E402
from bie.brain import ghatna_film as gf  # noqa: E402
from bie.brain import poorti  # noqa: E402

TARAZU = {"naam": "Tarazu", "scale": "roz", "jagahen": ["Pahiya ka palda", "Danda ka palda"], "misaal_ka_mel": "palde = gaadi ki zaroorat; ek thela = dono saath"}
KOSH = [{"naam": "Pahiya", "asli_shakal": "gol pahiya", "rang": "laal"}, {"naam": "Danda", "asli_shakal": "lakdi", "rang": "bhoora"}]
LINES = ["Ek gaadi mein kul 4 pahiya aur 2 danda lagte hain.", "Ab socho, yeh zyada pahiye kaun dega?", "Sirf pahiye ki dukaan do pahiya aur deti hai, danda nahi badhaati.", "Kyunki agar sirf thela aaye, to har pahiya ke saath ek danda bhi aata hai, aur pahiya kam pad jaata hai."]


def pal(shabd, cheez, kriya, dikhe="", tak=None):
    return {"shabd": shabd, "cheez": cheez, "kriya": kriya, "dikhe": dikhe, "se": None, "tak": tak}


PAL = {1: [pal("4 pahiya", "Parchi", "dikhna", "kul ki pankti", "Kul | 4 Pahiya | 2 Danda")], 2: [pal("zyada pahiye", "Tarazu", "bas dikhana", "Pahiya ka palda bhaari; beech mein ?")],
       3: [pal("Sirf pahiye ki dukaan", "Pahiya", "aana-jaana", "pahiye ki dukaan ke Pahiya aaye", "Danda ka palda"), pal("danda nahi badhaati", "Danda", "bas dikhana", "Danda ki ginti wahi")],
       4: [pal("sirf thela", "Pahiya", "bharna-khaali", "Pahiya aur Danda ek saath badhein, Pahiya ka palda adhoora", "aadha palda"), pal("pahiya kam pad", "Tarazu", "bas dikhana", "tarazu tirchha hi rahe")]}


def told(lines=(2, 3, 4), pals=PAL, world=TARAZU):
    return poorti.banao(world, {"vastu_kosh": KOSH, "lines": [{"n": n, "duniya": "Tarazu"} for n in lines]}, [{"roman": x} for x in LINES], pals)


class ANeedAndWhatComes(unittest.TestCase):
    def test_what_is_needed_is_the_scripts_own_last_total(self):
        d = told()
        self.assertEqual((d["chahiye"], d["naam"]), ([["Pahiya", 4], ["Danda", 2]], "Gaadi ki zaroorat"))
        self.assertIsNone(told(pals={k: v for k, v in PAL.items() if k != 1}))      # nobody has counted: nothing is made up
        self.assertIsNone(told(world={**TARAZU, "jagahen": ["baayan palda", "daayan palda"]}))

    def test_the_wanting_ones_alone_and_then_two_by_two_till_one_falls_short(self):
        two, three, four = told()["lines"]
        self.assertEqual(two["pal"][0]["prashn"], "Pahiya")
        self.assertEqual((three["pal"][0]["aaye"], three["pal"][0]["ant"], three["pal"][1]["dekho"]), ([["Pahiya", 2]], True, "Danda"))
        self.assertTrue(four["pal"][0]["khaali"])                    # "if only the one came": what the other has given is not counted
        self.assertEqual((four["pal"][1]["aaye"], four["pal"][1]["srot"], four["pal"][2]["kam"]), ([["Pahiya", 2], ["Danda", 2]], "Thela", True))

    def film(self):
        return poorti.for_player(told(), [{"text": x, "dur": 5.0, "after": .4} for x in LINES[1:]])

    def test_on_the_clock(self):
        got = self.film()
        d = got["g"]["poorti"]
        self.assertEqual(got["jaanch"], [])
        self.assertEqual(d["kam"][0]["kya"], [["Pahiya", 2]])
        first = [x for x in d["aaye"] if x["srot"] != "Thela"]
        self.assertEqual([x["k"] for x in first], [2, 3])           # into the holes that the danda has not
        self.assertTrue(all(x["t1"] < d["rows"][2]["t1"] for x in first))
        self.assertGreater(d["kam"][0]["t"], max(x["t"] for x in d["aaye"]))      # it is wanting when all that comes has come

    def test_a_shot_may_begin_in_the_middle(self):
        d = told()
        got = poorti.for_player({**d, "lines": d["lines"][2:]}, [{"text": LINES[3], "dur": 6.0}])["g"]["poorti"]
        self.assertEqual(sorted(x["k"] for x in got["aaye"] if x["t"] < 0), [2, 3])

    def test_the_films_form_goes_to_it(self):
        self.assertIn("poorti", dhaara_shot.PAAS_KE)
        row = {"poorti": told()}
        self.assertEqual(gf.for_player(row, [{"text": x, "dur": 5.0} for x in LINES[1:]])["g"]["duniya"], "poorti")
        self.assertIn("POORTI_FILM", gf.code(["poorti"]))

    def test_its_lines_leave_the_scales_and_no_picture_of_them_is_wanted(self):
        said = "== f: F (4 lines) ==\n" + "\n".join(f"{i}. [p1] {x}" for i, x in enumerate(LINES, 1))
        soch = {"films": {"f": {"lines": [{"n": n, "pal": v} for n, v in PAL.items()]}}}
        plan = {"khel": [], "nahi": [], "soch": soch, "lines_md": said, "shots": {}, "baaki": []}
        chhaya = {"duniya": [TARAZU, {"naam": "Parchi", "scale": "abstract", "jagahen": ["parchi"]}], "vastu_kosh": KOSH, "lines": [{"n": 1, "duniya": "Parchi"}, *({"n": n, "duniya": "Tarazu"} for n in (2, 3, 4))]}
        out = dhaara_shot.on_stage(chhaya, plan, [{"roman": x} for x in LINES])
        self.assertEqual([r["duniya"] for r in out["lines"][1:]], [dhaara_shot.DUNIYA + "Gaadi ki zaroorat"] * 3)
        self.assertEqual(sorted(next(iter(plan["shots"].values()))["lines"]), ["2", "3", "4"])

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_the_stage_shows_as_many_as_have_come(self):
        got = self.film()
        rows = got["g"]["poorti"]["rows"]
        at = [rows[0]["t1"] - .1, rows[1]["t1"] - .1, rows[2]["t1"] - .1]
        script = "global.window=global;const mk=()=>new Proxy({},{get:(o,k)=>k in o?o[k]:k==='measureText'?()=>({width:30}):k==='createRadialGradient'||k==='createLinearGradient'?()=>({addColorStop(){}}):k==='getImageData'||k==='createImageData'?(w,h)=>({data:new Uint8ClampedArray(4*(k==='createImageData'?w*h:1)).fill(90)}):()=>{},set:(o,k,v)=>(o[k]=v,true)});" \
                 "global.document={createElement:()=>({getContext:mk,width:0,height:0})};global.Image=class{};\n" + gf.code(["poorti"]) + \
                 f"\nconst G=window.POORTI_FILM({json.dumps(got['g'])},{json.dumps(got['film'])},{{kit:{{}}}});const c=mk();for(const f of {at}) G.paint(c,1280,720,1,f,f,580);console.log(JSON.stringify([{at}.map(f=>G.pal(f)),G.likhe().map(l=>l[0])]))"
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "a.js").write_text(script, encoding="utf-8")
            done = subprocess.run(["node", str(Path(tmp) / "a.js")], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr[-600:])
        pals, likhe = json.loads(done.stdout.strip().splitlines()[-1])
        self.assertEqual([p["hai"] for p in pals], [{"Pahiya": 0, "Danda": 0}, {"Pahiya": 2, "Danda": 0}, {"Pahiya": 2, "Danda": 2}])
        self.assertEqual(pals[2]["kam"], [["Pahiya", 2]])
        self.assertIn("2 Pahiya kam", likhe)


if __name__ == "__main__":
    unittest.main()
