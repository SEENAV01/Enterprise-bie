"""The tutor that answers by changing the picture (bie/brain/tutor_badlav.py, tutor_bandhan.py, tutor_samajh.js, tutor_badlav.js; Astra's Kaam 42, joined 2 January 2027). The lesson is our own: a flour mill."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import tutor, tutor_badlav as tb, tutor_bandhan  # noqa: E402
from tests.test_ghatna_kahani import PARCHI  # noqa: E402

LINES = ["Yeh chakki ka darwaza hai.", "Shaam ko darwaza band hota hai.", "Boriya khaali hai.", "Aata girta hai aur boriya bhar jaati hai."]
FILM = {"title": "Chakki", "cheezein": {"roz.darwaza": {"names": ["Darwaza"], "lines": [1, 2]}, "roz.boriya": {"names": ["Boriya"], "lines": [3, 4]}},
        "shots": [{"id": "S1", "title": "Chakki ka ghar", "sentences": [{"roman": t} for t in LINES[:2]]}, {"id": "S2", "title": "Boriya ki jagah", "sentences": [{"roman": t} for t in LINES[2:]]}]}
MAPS = {"worlds": {"Chakki ka ghar": {"picture": "g-1", "at": {"Darwaza": [30, 50]}, "haalat_at": {"g-2": {"at": {}}}, "haalat_naam": {"g-1": "khula", "g-2": "band"}, "areas": {"Darwaza": {"box": [20, 30, 40, 80]}}},
                   "Boriya ki jagah": {"picture": "b-1", "at": {"Boriya": [60, 60]}, "haalat_at": {"b-2": {"at": {}}}, "haalat_naam": {"b-1": "khaali", "b-2": "bhari"}}}}
FLIPS = {"lines": {"S1|0": ["g-1.png"], "S1|1": ["g-1.png", "g-2.png"], "S2|0": ["b-1.png"], "S2|1": ["b-1.png", "b-2.png"]}}
TAGS = {"lines": [{"n": 1, "duniya": "Chakki ka ghar", "cheezein": ["Darwaza"]}, {"n": 2, "duniya": "Chakki ka ghar", "cheezein": ["Darwaza"]}, {"n": 3, "duniya": "Boriya ki jagah", "cheezein": ["Boriya"]}, {"n": 4, "duniya": "Boriya ki jagah", "cheezein": ["Boriya"]}]}
SOCH = {"lines": [], "baatein": [{"kyun": [{"n": 2, "baat": "Raat ko chuhe aate hain, isliye darwaza band karte hain."}]}], "shak": {"sawaal": [{"cheez": "Boriya", "n": 3, "kism": "kahan_se", "q": "Boriya mein aata kahan se aata hai?", "a": "Chakki ke munh se."}]}}


def ghar(folder: str) -> Path:
    for name, data in (("film", FILM), ("maps", MAPS), ("flips", FLIPS), ("chhaya", TAGS), ("soch", SOCH)):
        (Path(folder) / f"{name}.json").write_text(json.dumps(data), encoding="utf-8")
    return Path(folder)


class FromTheFilmAlone(unittest.TestCase):
    def setUp(self):
        with tempfile.TemporaryDirectory() as t:
            self.pack = tb.taiyar("chakki", folder=ghar(t))
        self.rows = {json.dumps(r["action"], sort_keys=True): r for r in self.pack["rows"]}

    def test_its_things_states_and_answers_are_found_without_a_file_written_by_hand(self):
        self.assertEqual({x["kis"]: x["kind"] for x in self.pack["things"]}, {"Darwaza": "photo", "Boriya": "photo"})
        self.assertEqual({(r["action"]["kis"], r["action"]["avastha"]) for r in self.pack["rows"] if r["action"]["kya"] == "state"}, {("Darwaza", "khula"), ("Darwaza", "band"), ("Boriya", "khaali"), ("Boriya", "bhari")})
        band = next(r for r in self.pack["rows"] if r["action"].get("avastha") == "band")
        self.assertEqual(band["nateeja"]["ref"], {"shot": "S1", "sentence": 1, "frame": 1, "picture": "g-2"})      # the film's own picture, on the very line and frame that has it
        self.assertEqual([r["bol"][0] for r in self.pack["rows"] if r["action"]["kya"] == "kyun"], ["Raat ko chuhe aate hain, isliye darwaza band karte hain."])      # a reason is the form's own, never made here

    def test_a_film_with_none_of_it_gives_nothing_and_breaks_nothing(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "film.json").write_text(json.dumps({"cheezein": {}, "shots": []}), encoding="utf-8")
            self.assertEqual(tb.taiyar("khaali", folder=t)["rows"], [])

    def test_the_words_of_things_name_no_film_and_no_line(self):
        said = json.loads(tb.BOLI.read_text(encoding="utf-8"))
        self.assertFalse({"film", "line", "sawaal", "question"} & set(said))

    def test_a_form_gets_only_what_was_worked_out_for_that_very_action(self):
        form = {"schema": tb.SCHEMA, "sawaal": "band karo", "kahan": {"jagah": "film", "film": "chakki", "n": 1}, "samjha": {"kism": "agar_na", "cheez": ["roz.darwaza"], "pakka": .9, "ya": []}, "badlav": [{"kya": "state", "kis": "Darwaza", "avastha": "band"}], "nateeja": {"jhooth": 1}}
        self.assertEqual(tb.chalao(form, self.pack)["nateeja"]["avastha"], "band")
        for wrong in ({"badlav": [{"kya": "state", "kis": "Darwaza", "avastha": "toota"}]}, {"samjha": {**form["samjha"], "pakka": .5}}, {"samjha": {**form["samjha"], "cheez": ["roz.boriya"]}}):
            self.assertEqual(tb.chalao({**form, **wrong}, self.pack)["bol"], [tb.NA])
        self.assertRaises(ValueError, tb.chalao, {**form, "kahan": {**form["kahan"], "film": "doosri"}}, self.pack)


class AChainWithAPartStopped(unittest.TestCase):
    def test_both_worlds_run_and_the_first_difference_comes_after_the_stop(self):
        with tempfile.TemporaryDirectory() as t:
            slip = deepcopy(PARCHI)
            pack = tb.taiyar("dhaara", folder=t, parchi=slip)
        self.assertEqual(slip, PARCHI)
        stops = [r for r in pack["rows"] if r["action"]["kya"] == "band"]
        self.assertEqual(len(stops), len(PARCHI["hisse"]))
        for r in stops:
            n = r["nateeja"]
            self.assertTrue(all(t >= n["band_se"] for t in n["alag"].values()), r["label"])      # what is told is when it is first seen to differ, not when the part last worked


@unittest.skipUnless(shutil.which("node"), "no node here")
class AQuestionInAChildsWords(unittest.TestCase):
    def setUp(self):
        with tempfile.TemporaryDirectory() as t:
            self.pack = tb.taiyar("chakki", folder=ghar(t))

    def ask(self, *rows) -> list:
        js = "const {samjho,apply}=require(process.argv[1]);const {q,p}=JSON.parse(require('fs').readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(q.map(([s,n,c])=>{const f=samjho(s,{jagah:'film',film:p.film,n,cheez:c},p);return (f.choices||[{form:f}]).map(x=>apply(x.form,p).badlav[0]);})));"
        got = subprocess.run(["node", "-e", js, str(tb.BOLI.with_name("tutor_samajh.js"))], input=json.dumps({"q": rows, "p": self.pack}), capture_output=True, text=True, timeout=60)
        self.assertEqual(got.returncode, 0, got.stderr[-400:])
        return json.loads(got.stdout)

    def test_a_state_is_asked_for_in_many_ways_and_denied_in_as_many(self):
        D, B = "roz.darwaza", "roz.boriya"
        got = self.ask(["ye bnd krde to", 1, D], ["darwaza band na ho to?", 2, D], ["khol do isko", 2, D], ["agar band na hota to", 2, D], ["boriya khaali kar do", 4, B], ["agar khaali na ho to", 3, B])
        self.assertEqual([[a.get("avastha") for a in r] for r in got], [["band"], ["khula"], ["khula"], ["khula"], ["khaali"], ["bhari"]])

    def test_what_is_not_of_the_film_is_refused(self):
        got = self.ask(["kal mera exam hai pass ho jaunga?", 1, "roz.darwaza"], ["fridge ka price kya hai", 3, "roz.boriya"], ["virat kohli ka six kitna lamba tha", 1, ""])
        self.assertEqual([r[0]["kya"] for r in got], ["kuchh_nahi"] * 3)

    def test_why_gets_the_forms_reason(self):
        self.assertEqual(self.ask(["darwaza band kyun karte hain?", 2, "roz.darwaza"])[0], [{"kya": "kyun", "kis": "Darwaza", "n": 2}])


class OnAPage(unittest.TestCase):
    def test_the_film_under_it_stays_as_it_is_and_without_a_pack_nothing_new_comes(self):
        page = "<html><body><p>film</p></body></html>"
        plain = tutor.page_par(page, {"schema": tutor.SCHEMA, "cheez": [], "sawaal": []})
        self.assertNotIn("BIESamajh=", plain)
        with tempfile.TemporaryDirectory() as t:
            pack = tb.taiyar("chakki", folder=ghar(t))
            laid = tb.jodo(page, pack, folder=t)
        self.assertIn("BIESamajh=", laid)
        self.assertTrue(laid.startswith("<html><body><p>film</p>"))
        self.assertEqual(laid.replace(laid[laid.index(tutor.NISHAN):laid.rindex(tutor.NISHAN) + len(tutor.NISHAN)], ""), page)

    def test_every_script_reads(self):
        if not shutil.which("node"):
            self.skipTest("no node here")
        for name in ("tutor.js", "tutor_badlav.js", "tutor_samajh.js"):
            self.assertEqual(subprocess.run(["node", "--check", str(tb.BOLI.with_name(name))], capture_output=True).returncode, 0, name)


if __name__ == "__main__":
    unittest.main()
