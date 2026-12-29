"""A count in the film of a chain (bie/brain/ginti_film.py): what is said to be so many is counted by the things themselves. The mill of test_ghatna_ginti: two pushes and
two shakes for a loaf; the lines are ours, of no book."""
import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from bie.brain import ghatna_film as gf
from bie.brain import ghatna_khel as gk
from bie.brain import ginti_film
from bie.brain.saancha import ghatna
from tests.test_ghatna_film import line
from tests.test_ghatna_ginti import ROTI

SLIP = deepcopy(ROTI)
SLIP["ginti"]["srot"] = "roti line 6"
P = dict(point="roti")
LINES = [line(1, "Chalo ginte hain ki ek roti mein kitne dhakke lagte hain.", ("kitne dhakke", "Ginti board", "dikhna", None, None, "board par: ek roti = ?"), **P),
         line(2, "Chakki ko ek dhakka lagta hai, aur aata tokri mein girta hai.", ("ek dhakka", "Dhakka", "aana-jaana", None, "Chakki", "dhakka lage"), ("tokri mein", "Aata", "aana-jaana", "Chakki", "Tokri", "aata gire"), **P),
         line(3, "Phir chhalni ko ek dhakka lagta hai, aur chhana hua aata parat mein aa jaata hai.", ("ek dhakka", "Dhakka", "aana-jaana", None, "Chhalni", "dhakka lage"), ("parat mein", "Aata", "aana-jaana", "Tokri", "Parat", "aata aaye"), **P),
         line(4, "Yaani itne se aate par hi do dhakke lag gaye.", ("do dhakke", "Ginti board", "dikhna", None, "2 dhakke", "board par: 2 dhakke"), **P),
         line(5, "Ab batao, poori roti ke liye kul kitne dhakke lagenge?", ("kul kitne", "Ginti board", "dikhna", None, "ek roti = kitne dhakke?", "board par sawaal"), **P),
         line(6, "Ek poori roti ke liye chaar dhakke lagte hain.", ("chaar dhakke", "Ginti board", "dikhna", None, "4 dhakke", "board par: 4 dhakke"), **P),
         line(7, "Inme se do chakki par lage, aur do chhalni par.", ("do chakki par", "Dhakka", "ginna", None, "2 dhakke Chakki par", "gine jaayein"), ("do chhalni par", "Dhakka", "ginna", None, "2 dhakke Chhalni par", "gine jaayein"), **P),
         line(8, "Mele mein ek jhoola bhi hai.", ("jhoola", "Jhoola", "aana-jaana", None, "upar", "jhoola chale"), **P)]


class ItIsCountedByTheThings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(SLIP, LINES)
        cls.model = ghatna.se_parchi(gk.ek_ling(SLIP))
        cls.tally = cls.film["ginti"]

    def at(self, second) -> float:
        rows = self.film["gaanth"]
        a, b = next(((a, b) for a, b in zip(rows, rows[1:]) if a[0] <= second <= b[0]), rows[-2:])
        return a[1] + (b[1] - a[1]) * (second - a[0]) / max(1e-6, b[0] - a[0])

    def counted(self, second) -> int:
        return sum(t <= self.at(second) + 0.02 for q in self.tally["do"] for t in q["ts"])

    def test_every_line_that_counts_is_met_and_the_tally_never_runs_ahead_of_the_voice(self):
        self.assertEqual([b["shabd"] for b in self.film["baaki"]], ["jhoola"])
        self.assertEqual(gf.jaanch(self.film, self.model), [])
        end = {x["n"]: x["b"] for x in self.film["lines"]}
        self.assertEqual([self.counted(end[n] - 0.3) for n in (1, 2, 3, 4, 5, 6)], [0, 1, 2, 2, 2, 4])      # while he is asked how many, it stands
        self.assertEqual([(q["naam"], len(q["ts"])) for q in self.tally["do"]], [("Chakki", 2), ("Chhalni", 2)])
        self.assertLessEqual(self.tally["bane"]["ts"][0], self.at(end[6]))              # the loaf is there when the four are said

    def test_a_count_begins_only_where_nothing_is_borrowed(self):
        """A chain may have worked before; but where a loaf comes with three pushes, since half of one lay there already, no count begins."""
        runs = ginti_film.dauren(gk.ek_ling(SLIP), self.model)
        self.assertGreaterEqual(len(runs), 1)
        for r in runs:
            self.assertEqual(sum(map(len, r["do"].values())), 4)
            self.assertEqual(len(r["bane"]), 1)
            self.assertGreater(r["bane"][0], max(t for ts in r["do"].values() for t in ts))
            self.assertLessEqual(r["garm"], r["se"])
        other = deepcopy(SLIP)
        other["ginti"]["jawab"] = 3
        self.assertEqual(ginti_film.dauren(gk.ek_ling(other), self.model), [])          # not this number: no run, and the lines stay as they were
        self.assertNotIn("ginti", gf.banao(other, LINES))

    def test_only_the_point_that_counts_is_played_so(self):
        self.assertEqual(ginti_film.bindu(SLIP), "roti")
        self.assertIsNone(ginti_film.bindu({"ginti": {"srot": "ours"}}))
        before = line(1, "Chakki se aata tokri mein girta hai.", ("tokri mein", "Aata", "aana-jaana", "Chakki", "Tokri", "aata gire"), point="pehle")
        after = line(1, "Aata tokri se parat mein jaata hai.", ("parat mein", "Aata", "aana-jaana", "Tokri", "Parat", "aata jaaye"), point="baad")
        film = gf.banao(SLIP, [before, *LINES[:6], after])
        self.assertEqual(film["baaki"], [])
        self.assertEqual(gf.jaanch(film, self.model), [])
        self.assertEqual(list(film["runs"]), ["r0", "r1", "r2"])                       # the world before, the count, the world after it
        self.assertEqual(film["ginti"]["run"], "r1")

    def test_the_page_draws_the_tally_from_the_diary(self):
        from tests.test_ghatna_sudhaar import node
        at = {k: [8 + 11 * i, 50] for i, k in enumerate(["Godaam", "Hattha", "Chakki", "Tokri", "Chhalni ka hattha", "Chhalni", "Parat", "Tava", "Ghar"])}
        world = {"picture": "p", "at": at, "areas": {k: {"poly": [[x - 5, 30], [x + 5, 30], [x + 5, 70], [x - 5, 70]]} for k, (x, _) in at.items()}}
        with tempfile.TemporaryDirectory() as tmp:
            gf.page(SLIP, self.film, world, "data:image/gif;base64,", Path(tmp) / "f.html")
            text = (Path(tmp) / "f.html").read_text(encoding="utf-8")
        marks = [round(x["b"] - 0.3, 2) for x in self.film["lines"][:6]]
        got = node(text, "vm.runInContext(fs.readFileSync(" + json.dumps(str(gk.KHEL / "ghatna_film.js")) + ",'utf8'),w);const G=w.GHATNA_FILM(pack.khel[0],pack.film,pack);G.M.taiyaar.then(()=>{const out=" + json.dumps(marks) + """.map(f=>{sab=[];G.paint(ctx,1280,720,1,f,f,600,null);return sab.filter(x=>/^fillText \\d+ /.test(x)).map(x=>x.split(' ')[1])});console.log(JSON.stringify(out))});""")
        if got is None:
            self.skipTest("no node here")
        self.assertEqual([row[0] for row in got], ["0", "1", "2", "2", "2", "4"])
        self.assertEqual(got[0][1], "0")                                               # nothing is made yet; when it is, it lies there itself
        self.assertEqual(got[5][1], "1")                                               # "1 roti", under the loaf itself


if __name__ == "__main__":
    unittest.main()
