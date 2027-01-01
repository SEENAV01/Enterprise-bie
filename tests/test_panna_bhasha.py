"""The notes' page in the screen's language (bie/brain/panna_bhasha.py, NIYAM TG-214). The page here is of a mill, of no chapter; its English is made by rule, so that what is checked is the code."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)
from bie.brain import kitab_panna as kp, panna_bhasha as pb  # noqa: E402

DIKHE = [{"id": "a", "kind": "tasveer", "src": "p1", "ns": [1], "lines": ["Nehar ka paani pahiye par girta hai."], "hisse": [{"naam": "Pahiya", "aur": [], "box": [40, 30, 60, 70]}, {"naam": "Nehar", "aur": [], "box": [5, 50, 30, 70]}]}]
BAAT = [{"point": "1-k1", "shart": "Jab nehar mein paani ho.", "notes": [{"khaana": "seedhi baat", "kya": "Girta paani pahiye ko ghumata hai."}, {"khaana": "table", "kya": "Paani | Pahiya: zyada → tez; kam → dheema."}, {"khaana": "kadam", "kya": "Paani girta hai → Pahiya ghoomta hai → Anaj pista hai; yeh baar-baar."}],
         "kyun": [{"n": 1, "q": "Pahiya kyun ghoomta hai?", "baat": "Girte paani mein energy hoti hai.", "aur": {"q": "Yeh energy kahan se aayi?", "a": "Unchai se girne par 2 metre ki energy milti hai."}}],
         "galat": [{"n": 1, "soch": "Pahiya paani ko kheenchta hai.", "sach": "Paani pahiye ko dhakelta hai.", "lagta": "Dono saath hilte dikhte hain."}]}]


def page():
    p = kp.panna_soch(BAAT, DIKHE, heading="1.1 Chakki", sawaal="Chakki kaun chalata hai?")
    p["rows"][1]["lines"][0]["hisse"] = ["Pahiya"]
    return kp.page(p, tasveeren={"p1": "data:image/jpeg;base64,AA=="}, title="1.1 Chakki")


def angrezi(text):
    """An English of the same make: as many numbers, marks and question marks."""
    return " ".join("water" if w.isalpha() else w for w in text.split())


class TheNotesInEnglish(unittest.TestCase):
    def test_everything_that_is_read_is_found_once_in_the_order_it_is_read(self):
        rows = pb.texts(pb.padho(page()))
        self.assertEqual(rows[:3], ["1.1 Chakki", "Chakki kaun chalata hai?", "Jab nehar mein paani ho."])
        for x in ("Paani | Pahiya: zyada → tez; kam → dheema.", "Pahiya kyun ghoomta hai?", "Yeh energy kahan se aayi?", "Dono saath hilte dikhte hain.", "Pahiya paani ko kheenchta hai.", "Anaj pista hai", "Pahiya"):
            self.assertEqual(rows.count(x), 1, x)
        self.assertLess(rows.index("Yeh energy kahan se aayi?"), rows.index("Unchai se girne par 2 metre ki energy milti hai."))
        self.assertNotIn("Nehar", rows)                                     # no sentence lights it: its name is not seen
        self.assertFalse([x for x in rows if "baar-baar" in x or "Aisa kyun" in x])      # the page says these in its own words

    def test_the_page_is_in_english_and_a_sentence_keeps_its_moment(self):
        html = page()
        was, rows = pb.padho(html), pb.texts(pb.padho(html))
        new, said = pb.page_par(html, {x: angrezi(x) for x in rows})
        now = pb.padho(new)
        self.assertEqual(said["bina"], [])
        self.assertEqual(now["panna"]["parda"], {"Pahiya": "water"})            # the name on the picture; the part is still found by its own
        lines = lambda d: [(q["drishya"], q.get("hisse"), q.get("chhuo")) for r in d["panna"]["rows"] for q in r["lines"]]
        self.assertEqual(lines(now), lines(was))
        self.assertEqual([r["naam"] for r in now["panna"]["rows"] if r["kism"] in ("kyun", "galat")], ["Why so?", "Where people slip"])
        for hinglish, english in (("Seedhi baat", "The point"), ("Aisa kyun lagta hai", "Why it seems so"), ("Kadam dar kadam", "Step by step"), ("Chhuo aur poochho", "Touch and ask")):
            self.assertNotIn(hinglish, new)
            self.assertIn(english, new)
        self.assertEqual(pb.page_par(new, {x: angrezi(x) for x in rows})[1]["bina"], [])      # a second time changes nothing and asks for nothing

    def test_every_word_of_the_page_itself_has_its_english(self):
        """A word written anew in kitab_panna.html is put into the table too."""
        import re
        html = (ROOT / "bie" / "brain" / "kitab_panna.html").read_text(encoding="utf-8")
        for was in pb.KHOL:
            self.assertIn(was, html)
            html = html.replace(was, "")
        code = html[html.index("<div id=\"manch\""):]
        left = [x for x in re.findall(r"'([A-Z][a-z]+(?: [a-z]+)+[?.]?)'", code)]
        self.assertEqual(left, [])

    def test_the_words_of_what_code_draws_are_read_too(self):
        from tests.test_kitab_panna import WhatCodeDrewInTheFilm as W, kachcha_film
        html = kp.film_ka(W.FILM, W.SOCH, "f", lambda s: W.URI, heading="1 Baarish", code=kachcha_film.player_code())[0]
        rows = pb.texts(pb.padho(html))
        for x in ("Sadak band", "Khet doobe", "Sabzi mehngi"):
            self.assertIn(x, rows)
        now = pb.padho(pb.page_par(html, {x: angrezi(x) for x in rows})[0])
        self.assertEqual([x["maan"]["naam"] for x in now["films"][0]["duniya"]["S2"]], ["water", "water water", "water water", "water water"])
        self.assertEqual([q["dabbe"] for r in now["panna"]["rows"] for q in r["lines"] if "dabbe" in q][0], ["Baarish dabba"])      # found by its own name still

    def test_with_no_list_the_page_stays_as_it_was(self):
        html = page()
        self.assertEqual(pb.page_par(html, {})[0], html)
        new, said = pb.page_par(html, {"Jab nehar mein paani ho.": "When there is water in the canal."})
        self.assertIn("When there is water in the canal.", new)
        self.assertIn("Pahiya kyun ghoomta hai?", said["bina"])

    def test_what_the_writer_gives_is_read_against_what_stood_there(self):
        rows = ["Pahiya kyun ghoomta hai?", "2 metre ki energy.", "Paani | Pahiya: zyada → tez; kam → dheema.", "Anaj pista hai"]
        good = {"Pahiya kyun ghoomta hai?": "Why does the wheel turn?", "2 metre ki energy.": "The energy of 2 metres.", "Paani | Pahiya: zyada → tez; kam → dheema.": "Water | Wheel: more → fast; less → slow.", "Anaj pista hai": "The grain is ground"}
        self.assertEqual(pb.parkho(good, rows), (good, []))
        bad = {**good, rows[0]: "The wheel turns.", rows[1]: "The energy of 3 metres.", rows[2]: "Water and wheel: more is fast, less is slow."}
        del bad["Anaj pista hai"]
        said = " ".join(pb.parkho(bad, rows)[1])
        for x in ("it is a question", "other numbers", "a table whose marks", "no English is given"):
            self.assertIn(x, said)
        task = pb.poochho(rows, "1.1 Chakki", "/w")
        self.assertIn("/w/parda.json", task)
        self.assertIn("- " + rows[2], task)


class TheStage(unittest.TestCase):
    def go(self, answers, kosh=None):
        import vm_claude_film as vf
        told = []
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "panna.html").write_text(page(), encoding="utf-8")
            if kosh:
                (work / vf.PARDA).write_text(json.dumps(kosh), encoding="utf-8")

            def baithak(name, task, sitting, effort=""):
                told.append(task)
                answer = answers.pop(0)
                if isinstance(answer, Exception):
                    raise answer
                (work / "parda.json").write_text(json.dumps(answer), encoding="utf-8")
                return "one"
            out = vf.panna_parda(work / "panna.html", work, {"heading": {"section": "1.1", "title": "Chakki"}}, baithak)
            return out, told, (work / "panna.html").read_text(encoding="utf-8"), json.loads((work / vf.PARDA).read_text(encoding="utf-8"))

    def test_asked_once_for_what_the_films_list_has_not(self):
        rows = pb.texts(pb.padho(page()))
        out, told, html, kosh = self.go([{x: angrezi(x) for x in rows if x != "Pahiya"}], {"Pahiya": "Wheel"})
        self.assertEqual((out["calls"], out["asked"], out.get("bina")), (1, len(rows) - 1, None))
        self.assertNotIn("\n- Pahiya\n", told[0])
        self.assertIn("The point", html)
        again, told, _, _ = self.go([], kosh)                                # a film made again from this one: nobody is asked
        self.assertEqual((again["calls"], told), (0, []))

    def test_a_writer_who_cannot_be_had_leaves_the_notes_as_they_are(self):
        out, _, html, _ = self.go([RuntimeError("no plan")])
        self.assertIn("no plan", out["error"])
        self.assertIn("Aisa kyun?", html)


class TheHeadingIsAskedOnce(unittest.TestCase):
    LINES = ["Nehar ka paani pahiye par girta hai.", "Ruko, pehle socho: chakki ka pathar kaise ghoomta hoga?"]

    def test_all_that_a_page_will_say_is_known_before_its_film(self):
        before = kp.likha(BAAT, self.LINES, heading="1.1 Chakki")
        p = kp.panna_soch(BAAT, DIKHE, heading="1.1 Chakki", sawaal=kp.sawaal_ka(self.LINES))
        self.assertEqual(kp.sawaal_ka(self.LINES), "Chakki ka pathar kaise ghoomta hoga?")
        self.assertEqual([*before, "Pahiya"], pb.texts({"panna": p}))                          # but for the names on its pictures
        self.assertEqual(kp.likha([{"point": "x", "notes": []}], self.LINES), [])      # no notes: no page

    def test_one_message_for_the_notes_of_all_the_films(self):
        import vm_claude_tags as vt
        told = []
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "shabd.json").write_text(json.dumps({"schema": "bie.shabd-heading/1", "bolo": {"x": "y"}, "parda": {"Jab nehar mein paani ho.": "When the canal has water."}}), encoding="utf-8")
            questions = [{"id": f, "heading": {"title": "Chakki"}, "teacher_lines": [{"roman": x} for x in self.LINES]} for f in ("f1", "f2")]

            def ask(task, sitting):
                told.append((task, sitting))
                rows = [x[2:] for x in task.split("as it is.\n\n")[-1].split("\n\nWrite ")[0].splitlines()] if len(told) == 1 else known
                known[:] = rows
                answer = {x: angrezi(x) for x in rows}
                if len(told) == 1:
                    answer["Pahiya kyun ghoomta hai?"] = "The wheel turns."                 # no question any more: sent back
                (work / "parda.json").write_text(json.dumps(answer), encoding="utf-8")
                return "one", {}
            known = []
            out = vt.panna_kaam(ask, work, "Chakki", "1.1", questions, {"f1": {"baatein": BAAT}, "f2": {"baatein": BAAT}}, {})
            shabd = json.loads((work / "shabd.json").read_text(encoding="utf-8"))
            again = vt.panna_kaam(ask, work, "Chakki", "1.1", questions, {"f1": {"baatein": BAAT}, "f2": {"baatein": BAAT}}, shabd)
        self.assertEqual((out["calls"], out["asked"], "baaki" in out, told[1][1]), (2, out["texts"] - 1, False, "one"))
        self.assertIn("it is a question", told[1][0])
        self.assertNotIn("- Jab nehar mein paani ho.", told[0][0])                            # known already
        self.assertEqual((shabd["bolo"], shabd["parda"]["Jab nehar mein paani ho."]), ({"x": "y"}, "When the canal has water."))
        self.assertTrue(shabd["parda"]["Pahiya kyun ghoomta hai?"].endswith("?"))
        self.assertEqual((again["asked"], again["calls"], len(told)), (0, 0, 2))


if __name__ == "__main__":
    unittest.main()
