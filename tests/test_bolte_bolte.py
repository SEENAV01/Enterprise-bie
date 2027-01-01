"""What the voice says one after the other is written one after the other (NIYAM TG-187, TG-188, TG-189; 1 January 2027). The sentences here are our own."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from bie.brain import chhaya_film, soch_karo, studio_film
from tests.test_apni_jagah import film
from tests.test_saamaan import pal

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
TABLE = {"naam": "Naap", "card": "naap.talika", "maan": {"khaane": 3, "panktiyan": 3, "naam": "Lambai | Tol | Bhaav", "ikai": "cm | g | ", "p1": "4 | 12 | 3", "p2": "6 | 30 | 5", "p3": "9 | 72 | 8"}}


class AChainOfEquals(unittest.TestCase):
    def test_each_piece_waits_for_its_word(self):
        line = "Dono baar ka kharch a + b = 7 + 8 = 15 hua."
        got = chhaya_film.barabar_tukde("a + b = 7 + 8 = 15", line, "a + b")
        self.assertEqual("".join(p for p, _ in got), "a + b = 7 + 8 = 15")
        self.assertEqual([w for _, w in got], ["", "7 + 8", "15"])

    def test_one_equation_is_one_thing_said(self):
        self.assertEqual(chhaya_film.barabar_tukde("h = 45 m", "Yahan h = 45 m hai.", "h"), [])

    def test_what_is_not_said_comes_with_what_is(self):
        got = chhaya_film.barabar_tukde("v² = 400 = 20²", "Yahan v² barabar 400 aata hai.", "v²")
        self.assertEqual([p.strip() for p, _ in got], ["v²", "= 400 = 20²"])
        self.assertEqual(chhaya_film.barabar_tukde("p = q = r", "Teeno ek hi hain.", "Teeno"), [])

    def test_a_number_inside_another_is_not_its_word(self):
        got = chhaya_film.barabar_tukde("k = 5 + 10 = 15", "k mein 105 nahi, 5 + 10 aata hai, yaani 15.", "k")
        self.assertEqual([w for _, w in got], ["", "5 + 10", "15"])


class TheChecksKnowIt(unittest.TestCase):
    """The rehearsal of film 2.4 g (1 January 2027): three faults were reported of a film that had none, and a maker would have been asked to mend them."""

    def test_the_opener_of_the_next_piece_is_no_text_without_its_text(self):
        def said(**more):
            shot = {"id": "S1", "sentences": [{"roman": "a + b = 7 + 8 = 15", "sketch": [dict({"id": "j", "kind": "text", "points": [[50, 20]], "style": "ink", "text": ""}, **more)]}]}
            return [p for p in studio_film.dream_problems({"shots": [shot]}) if "without its text" in p]
        self.assertEqual(said(khole="i", k=1), [])
        self.assertEqual(len(said()), 1)

    def test_a_sum_of_measures_on_its_board_asks_for_no_beads(self):
        line = "Kul lambai 7 + 8 = 15 m hui."
        said = lambda **more: [p for p in studio_film.teaching_problems({"shots": [dict({"id": "S1", "sentences": [{"roman": line}]}, **more)]}, {"teacher_lines": [{"roman": line}]}) if "beads" in p]
        self.assertEqual(said(vastu={"cheezein": []}), [])
        self.assertEqual(len(said()), 1)


class AColumnReadDown(unittest.TestCase):
    ROWS = [("Teen dande naape: 4, 6 aur 9 cm", pal("4, 6 aur 9 cm", "Naap", seen="Lambai column bhare", tak="Lambai column")),
            ("Tol 12 g, 30 g aur 72 g aayi", pal("Tol", "Dibba", seen="dibba bhare")),
            ("Ab bhaav dekho", pal("bhaav", "Naap", "chamakna", "Bhaav column chamke"))]
    DIBBA = {"naam": "Dibba", "card": "naap.dabba", "maan": {}}

    def test_every_number_opens_the_box_of_its_own_row(self):
        lines, _, after = film(self.ROWS, [TABLE, self.DIBBA], {})
        cells = [[c.strip() for c in str(after[2]["Naap"]["maan"][f"p{i}"]).split("|")] for i in (1, 2, 3)]
        self.assertEqual([r[:2] for r in cells], [["4", "12"], ["6", "30"], ["9", "72"]])
        self.assertEqual([r[2] for r in cells], ["", "", ""])              # what is not said is not there
        self.assertEqual(int(after[2]["Naap"]["maan"]["roshan_k"]), 2)
        self.assertEqual([e["shabd"] for e in lines["2"] if e.get("badlo") == "Naap" and any(k.startswith("p") for k in e["maan"])], ["12 g", "30 g", "72 g"])

    def test_only_a_whole_column_in_its_order(self):
        thing = {"maan": {"ikai": "cm | g | ", "p1": "4 | | ", "p2": "6 | | ", "p3": "9 | | "}, "poora": ["4 | 12 | 3", "6 | 30 | 5", "9 | 72 | 8"]}
        self.assertEqual([q[2] for q in soch_karo._column_bola(thing, "Tol 12, 30 aur 72 g nikli")], ["12", "30", "72"])
        for other in ("Tol 30, 12 aur 72 g nikli", "Tol 12 aur 30 g nikli", "Doori 12, 30 aur 72 cm thi"):
            self.assertEqual(soch_karo._column_bola(thing, other), [], other)


class ASmallLetterOnABoard(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "node is not here")
    def test_it_is_written_small_and_the_line_comes_back_up(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        at = page.index("function thLikho(e,s)")
        code = """
const N=(t)=>({t,kids:[],a:{},style:{},setAttribute(k,v){this.a[k]=v;},appendChild(c){this.kids.push(c);return c;},set textContent(s){this.kids=s?[{t:'#',s}]:[];},get textContent(){return this.kids.map(k=>k.s!=null?k.s:k.textContent).join('');},namespaceURI:'http://www.w3.org/2000/svg'});
globalThis.document={createElementNS:(n,t)=>N(t),createElement:t=>N(t),createTextNode:s=>({t:'#',s}),head:null};
const MK=require(process.argv[2]);const sv=(t,a,p)=>{const e=N(t);p.appendChild(e);return e;};
%s
const out={};for(const s of ['t_r = 2 s','v = 5']){const e=N('text');thLikho(e,s);const flat=[];(function go(n){(n.kids||[]).forEach(k=>{if(k.s!=null)return;flat.push([k.textContent,k.a.dy||'']);go(k);});})(e);out[s]=[e.textContent.replace(/\\u200b/g,''),flat];}
console.log(JSON.stringify(out));""" % page[at:page.index("\n", at)]
        with tempfile.TemporaryDirectory() as folder:
            js = Path(folder) / "t.js"
            js.write_text(code, encoding="utf-8")
            got = json.loads(subprocess.run(["node", str(js), str(ROOT / "bie" / "brain" / "studio_marks.js")], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(got["v = 5"], ["v = 5", []])
        words, marks = got["t_r = 2 s"]
        self.assertEqual(words, "tr = 2 s")                                 # no underscore is seen
        moved = [float(dy[:-2]) for _, dy in marks if dy]
        self.assertGreater(moved[0], 0)
        self.assertLess(moved[1], 0)                                        # down for the small letter, and up again


class TodaysCodeWritesTheFilm(unittest.TestCase):
    """Job ph35-a (1 January 2027) made its film from the lines that older code had stored."""
    TAGS = {"duniya": [{"naam": "Mez", "scale": "abstract"}], "lines": [{"n": i, "duniya": "Mez"} for i in (1, 2)]}
    LINES = ["Teen dande naape: 4, 6 aur 9 cm", "Tol 12 g, 30 g aur 72 g aayi"]
    FORM = {"film": "f", "saamaan": {"Mez": [TABLE]}, "lines": [{"n": 1, "pal": [pal("4, 6 aur 9 cm", "Naap", seen="Lambai column bhare", tak="Lambai column")]}, {"n": 2, "pal": [pal("Tol", "Naap", seen="Tol column bhare", tak="Tol column")]}]}

    def runs(self):
        old = {"schema": "bie.soch-karo/1", "films": {"f": {"karo": {"schema": soch_karo.SCHEMA, "duniya": {"Mez": {"tasveer": "neela", "cheezein": []}}, "lines": {"1": []}}, "bane": [], "baaki": {"1": ["old code could not"], "2": ["old code could not"]}, "naapne": 2},
                                                   "g": {"kept": 1}}}
        return old, {"heading": "9.9 Mez", "films": {"f": self.FORM}}, {"films": {"f": {"lines": self.LINES, "tags": self.TAGS}}}

    def test_the_lines_are_written_by_the_code_of_today(self):
        old, soch, chhaya = self.runs()
        got = soch_karo.film_ka(soch_karo.aaj_ka(old, soch, chhaya, "f", "Class 9"), "f")
        self.assertEqual((sorted(got["bane"]), got["baaki"]), ([1, 2], {}))
        self.assertEqual(soch_karo.aaj_ka(old, soch, chhaya, "f", "Class 9")["films"]["g"], {"kept": 1})

    def test_what_was_stored_stays_when_there_is_no_form(self):
        old, soch, chhaya = self.runs()
        for s, c in ((None, chhaya), (soch, None), ({"films": {}}, chhaya)):
            self.assertIs(soch_karo.aaj_ka(old, s, c, "f", "Class 9"), old)

    def test_a_maker_is_asked_only_where_nothing_or_something_untrue_is_shown(self):
        untrue = "'neeche aata': a line that goes down is asked for and the one drawn goes up"
        coded = {"karo": {"lines": {"1": [{"badlo": "x"}], "2": [], "3": [{"badlo": "x"}], "4": [{"badlo": "x"}]}}, "bane": {1}, "baaki": {2: ["nothing"], 3: ["one small thing"], 4: [untrue]}}
        self.assertEqual(soch_karo.adhoori(coded), {2: ["nothing"], 4: [untrue]})


class AFilmWithoutItsWorld(unittest.TestCase):
    """Job bi10-d (1 January 2027) made 33 minutes of film on an empty stage."""

    def test_the_world_it_goes_on_from_must_be_found(self):
        import vm_claude_film as film_
        was = {"shots": {"Dhaara: khet se mandi": {"lines": {}}}}
        self.assertIn("khet se mandi", film_.duniya_gayab(was, {}))
        for now in ({"shots": {"Dhaara: khet se mandi": 9}},):
            self.assertEqual(film_.duniya_gayab(was, now), "")
        self.assertEqual((film_.duniya_gayab(None, {}), film_.duniya_gayab({"shots": {}}, None)), ("", ""))

    def test_a_film_with_a_quarter_of_its_pictures_gone_is_not_rendered(self):
        import vm_claude_film as film_
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "film.json").write_text(json.dumps({"shots": [{}] * 12}), encoding="utf-8")
            self.assertEqual(film_.khaali_film({"missing": ["S1", "S2"]}, Path(folder)), "")
            self.assertIn("3 of 12", film_.khaali_film({"missing": ["S1", "S2", "S3"]}, Path(folder)))
            self.assertEqual(film_.khaali_film({}, Path(folder)), "")


if __name__ == "__main__":
    unittest.main()
