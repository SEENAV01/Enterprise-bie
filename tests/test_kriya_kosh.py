"""Part 6, step 2: the kriya kosh (Navin, 12 December 2026: "tel jaisi parat aur electron jagta hai se maine to just ek
idea diya hai taaki tum aisi prakar se na jaane kitne interactive tareeke and hazaro effects based on verb in the script,
kitabon wale kaam, aur courses wale kaam se ijaad karke BIE ke code mein jod paao").

The books' verbs (counted in the 94 files) in families, each shown one way by a course's principle; a scene line's own
words give its moving things their manner, played by the film player."""
import gzip
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import kriya_kosh, studio_film  # noqa: E402

KOSH = json.loads((ROOT / "bie" / "brain" / "kriya_kosh.json").read_text(encoding="utf-8"))
PLAYER = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
FIX = ROOT / "tests" / "fixtures" / "passed_outputs" / "code_form"


class TheKosh(unittest.TestCase):
    def test_every_family_is_whole_and_in_order(self):
        names, orders = set(), set()
        for f in KOSH["families"]:
            self.assertNotIn(f["naam"], names)
            self.assertNotIn(f["pehle"], orders)
            names.add(f["naam"])
            orders.add(f["pehle"])
            self.assertTrue(f["dikhana"] and f["course"] and f["angrezi"], f["naam"])
            self.assertTrue(f.get("how") or f.get("engine"), f["naam"])         # a manner, or the kriya's own engine
            re.compile(f["hinglish"])
            self.assertIsInstance(f["books_all"], int)
        self.assertGreaterEqual(len(kriya_kosh.hows()), 22)

    def test_the_player_plays_every_manner_and_no_other(self):
        played = set(re.search(r"const HOWS=new Set\(\[([^\]]+)\]\)", PLAYER).group(1).replace("'", "").split(","))
        self.assertEqual(played, set(kriya_kosh.hows()))
        played_by = PLAYER[PLAYER.index("function manner("):PLAYER.index("function addMove(")]
        for how in kriya_kosh.hows():
            self.assertIn(f"'{how}'", played_by, how)                     # each has its own motion

    def test_the_books_are_counted(self):
        books = KOSH["books"]
        self.assertEqual(books["files"], 94)
        self.assertEqual(books["verbs"], 38869)                     # every verb in the 94 files, by spaCy
        self.assertEqual(books["in_the_kosh"], sum(f["books_all"] for f in KOSH["families"]))
        self.assertGreater(books["in_the_kosh"] / books["verbs"], .25)
        self.assertEqual(books["with_a_manner"], sum(f["books_all"] for f in KOSH["families"] if f.get("how")))


class TheWordsSayHow(unittest.TestCase):
    def how(self, text):
        f = kriya_kosh.family_of(text)
        return f and f["how"]

    def test_the_passed_films_lines(self):
        for text, how in (
                ("H⁺ parat se takra kar wapas lumen mein laut aayein; stroma tak koi na pahunche", "rok"),   # k18 L35
                ("ek H⁺ lumen se upar stroma ki taraf badhe aur parat ke kinare atak jaaye; ruk", "atak"),   # k18 L34
                ("roshni PS II ke reaction centre par gire; electron chamak kar upar uchhle", "jag"),       # k18 L18
                ("electron poori kadi par ek baar tez safar kare", "raasta"),                               # k18 L17
                ("stroma ke H⁺ virale hote jaayein; stroma ka H⁺ level neeche", "phail"),                   # b2 L12
                ("H⁺ CF₀ ki nali se lumen se stroma mein guzrein", "paar"),
                ("pump zor laga kar paani upar dhakele", "pump"),
                ("Pᵢ ADP ki khaali jagah ki taraf badhe, judne ki koshish kare aur wapas uchhal jaaye", "rok")):
            self.assertEqual(self.how(text), how, text)

    def test_what_is_not_a_verb_of_the_thing(self):
        for text in ("shabd 'JAGAANA' ud kar electron par baithe",              # a word on the screen, in quotes
                     "dono membrane ke beech ki patli jagah chamke",          # jagah is a place, not jaagna
                     "paani bhari balti mein dooba hua band gulabi gubbara",  # bhari is full, not bharna
                     "'INTER' ud kar dono membrane ke beech baithe"):          # a word flies; no thing rises
            self.assertIsNone(self.how(text), text)

    def test_the_books_english(self):
        self.assertEqual(self.how("Chlorophyll absorbs light"), "sokh")
        self.assertEqual(self.how("The ions diffused across the membrane"), "phail")
        self.assertEqual(self.how("The ball accelerates down the slope"), "tez")
        self.assertEqual(self.how("The plant releases oxygen"), "chhod")

    def test_each_thing_its_own_clause(self):
        names = {"light": {"roshni"}, "e-": {"electron"}, "H+": {"h⁺", "h+"}}
        said, _, _ = kriya_kosh.for_things({"dekhna": "roshni PS II ke reaction centre par gire; electron chamak kar upar uchhle"}, "", names)
        self.assertEqual((said["light"]["how"], said["e-"]["how"]), ("gir", "jag"))
        said, _, _ = kriya_kosh.for_things({"dekhna": "lumen mein H⁺ gine jaayein aur unke plus chinh ek saath chamkein"}, "", names)
        self.assertEqual(said["H+"]["how"], "charge")                     # "unke": the H⁺ of the clause before
        said, _, _ = kriya_kosh.for_things({"dekhna": "H⁺ ka plus chamke aur woh tel se takra kar wapas phisle"}, "", names)
        self.assertEqual(said["H+"]["how"], "rok")                        # the bounce before the glow of its charge


class InThePassedFilms(unittest.TestCase):
    def test_k18s_things_move_as_its_lines_say(self):
        import vm_claude_film
        kept = json.load(gzip.open(FIX / "k18-1163b.json.gz", "rt", encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            for name, value in (("maps.json", kept["maps"]), ("voices.json", kept["voices"]),
                                ("flips.json", kept["flips"]), ("pictures.json", kept["pictures"])):
                (work / name).write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
            vm_claude_film.code_form(work, kept["chhaya"], kept["question"])
            film = json.loads((work / "film.json").read_text(encoding="utf-8"))
        lines = [s for shot in film["shots"] for s in shot["sentences"]]
        hows = lambda n: {(m["what"], m.get("how")) for m in lines[n - 1]["moves"]}
        self.assertIn(("H+", "rok"), hows(35))
        self.assertIn(("H+", "atak"), hows(34))
        self.assertEqual({h for w, h in hows(18)}, {"gir", "jag"})
        self.assertIn(("e-", "jag"), hows(18))
        self.assertIn(("light", "gir"), hows(18))
        # the H⁺ meets the oily layer's face and turns back there, not inside the layer (Claude's own check, 12 December)
        from bie.brain.chhaya_film import in_poly
        layer = kept["maps"]["worlds"]["Membrane ki tel jaisi parat"]["areas"]["Lipid parat"]["poly"]
        for n in (35, 36):
            road = next(m for m in lines[n - 1]["moves"] if m.get("how") == "rok")["points"]
            self.assertFalse(in_poly(layer, road[1]), (n, road))
            self.assertTrue(in_poly(layer, [road[1][0] + (road[1][0] - road[0][0]) * .08,
                                            road[1][1] + (road[1][1] - road[0][1]) * .08]), (n, road))   # just at it
        with_moves = [s for s in lines if s["moves"]]
        self.assertGreaterEqual(sum(any(m.get("how") for m in s["moves"]) for s in with_moves), 16)   # of 21


def manners_page() -> str:
    roads = {"rok": [[20, 50], [48, 50], [22, 54]], "jag": [[25, 70], [45, 40], [70, 35]], "sokh": [[20, 40], [60, 55]]}
    sentences = [{"text": h, "en": h, "dur": 5, "zoom": {"x": 50, "y": 50, "scale": 1}, "pins": [],
                  "moves": [{"what": "H+" if h == "rok" else "e-", "points": r, "count": 1, "ms": 2600, "colour": "gold",
                             "label": "", "how": h, "size": 2.0}]} for h, r in roads.items()]
    data = {"shots": [{"id": "S1", "img": "", "parts": [], "sentences": sentences}]}
    data["kit"] = studio_film.kit_for(data["shots"])
    return studio_film.html(data, PLAYER)


class ALineSpeaksOfMoving(unittest.TestCase):
    """Rule E8 in one place (Navin, 25 December 2026, 16:40 and 17:10): any form of a verb, the line's English, its kriya."""

    def test_every_form_of_a_verb_is_made_from_its_root(self):
        # Physics 2.1's chhaya (job ph7): lines of "aana-jaana" the old word list did not know
        for line in ("3 second mein woh kitni door gayi?", "Khoon nasoN mein behta rehta hai.",
                     "Earth Sun ke chaaron taraf chakkar lagati hai.", "Aapki position badal rahi hai.",
                     "Agle station ke paas train dheemi hoti hai.", "Gend neeche girti hai, phir uchhalti hai.",
                     "Pani ubalne lagta hai.", "Toh unke liye aapki position badli hi nahi.", "Isse dabaao.",
                     "Kisaan ke liye dono tez bhaag rahi hain.", "Isliye kehte hain ki Earth rotates."):
            self.assertTrue(kriya_kosh.speaks_of_moving(line), line)
        for line in ("Ruko, pehle khud socho.", "Ab socho ki is figure mein kya hai.",
                     "Aaj yahi do naap sabse zyada kaam aayenge.", "Inhe hum aage dekhenge.",
                     "Is figure ka naam 'Gir Forest' hai."):
            self.assertFalse(kriya_kosh.speaks_of_moving(line), line)

    def test_the_old_words_still_speak(self):
        for line in ("Electron chain par aage jaata hai.", "Proton bahar nikal jaata hai.", "Water flows down."):
            self.assertTrue(kriya_kosh.speaks_of_moving(line), line)
        self.assertIs(studio_film.MOVING_WORDS, kriya_kosh.MOVING_WORDS)

    def test_the_english_and_the_kriya_speak_in_any_language(self):
        dubbed = "ரயில் வேகமாக செல்கிறது."              # a dubbed line: no Hinglish word to read
        self.assertFalse(kriya_kosh.speaks_of_moving(dubbed))
        self.assertTrue(kriya_kosh.speaks_of_moving(dubbed, english="The train runs fast."))
        self.assertTrue(kriya_kosh.speaks_of_moving(dubbed, kriya="aana-jaana"))
        self.assertFalse(kriya_kosh.speaks_of_moving(dubbed, english="This is the station.", kriya="dikhna"))

    def test_rule_e8_reads_them_from_the_films_folder(self):
        import film_check
        line = "Ab uski baari."                          # names no train and says no Hinglish verb of moving
        film = {"shots": [{"id": "S1", "sentences": [{"roman": line, "moves": [
            {"what": "train", "points": [[10, 50], [90, 50]], "ms": 3000}]}]}]}
        question = {"teacher_lines": [{"roman": line}]}
        self.assertTrue(studio_film.unspoken_move_problems(film))
        with tempfile.TemporaryDirectory() as d:
            english = Path(d) / "english.json"
            english.write_text(json.dumps({line: "Now it is next."}), encoding="utf-8")
            seen = film_check.with_said(film, question, d)
            self.assertEqual(seen["shots"][0]["sentences"][0]["english"], "Now it is next.")
            self.assertTrue(studio_film.unspoken_move_problems(seen))
            english.write_text(json.dumps({line: "Now it moves ahead."}), encoding="utf-8")
            self.assertEqual(studio_film.unspoken_move_problems(film_check.with_said(film, question, d)), [])
            english.unlink()
            (Path(d) / "chhaya.json").write_text(json.dumps({"lines": [{"n": 1, "kriya": "aana-jaana"}]}),
                                                  encoding="utf-8")
            self.assertEqual(studio_film.unspoken_move_problems(film_check.with_said(film, question, d)), [])
        self.assertNotIn("kriya", film["shots"][0]["sentences"][0])           # the film itself is not changed


class InTheBrowser(unittest.TestCase):
    def test_the_wall_ripples_and_the_thing_springs_back(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "film.html"
            path.write_text(manners_page(), encoding="utf-8")
            try:
                with sync_playwright() as play:
                    browser = play.chromium.launch()
                    tab = browser.new_page(viewport={"width": 1280, "height": 720})
                    errors = []
                    tab.on("pageerror", lambda e: errors.append(str(e)))
                    tab.goto(path.as_uri() + "#cinema")
                    tab.wait_for_function("!!window.BIEFilm", timeout=60000)
                    seen = {}
                    for k, how in enumerate(("rok", "jag", "sokh")):
                        tab.evaluate(f"() => {{ try {{ stop(); }} catch (e) {{}} show(0, {k}); }}")
                        xs, fx = [], set()
                        for _ in range(16):
                            tab.wait_for_timeout(200)
                            got = tab.evaluate("""() => { const a = actors.find(a => a.kind === 'move');
                                const t = a.items[0].getAttribute('transform') || '';
                                return {x: parseFloat((t.match(/translate\\(([-\\d.]+)/) || [0, 0])[1]),
                                        fx: actors.filter(b => b.kind === 'fx').map(b => b.fx), how: a.how}; }""")
                            xs.append(got["x"])
                            fx |= set(got["fx"])
                            seen[how] = got["how"]
                        seen[how + "_xs"], seen[how + "_fx"] = xs, fx
                    browser.close()
            except Exception as exc:
                self.skipTest(f"no browser: {type(exc).__name__}")
        self.assertEqual(errors, [])
        self.assertEqual((seen["rok"], seen["jag"], seen["sokh"]), ("rok", "jag", "sokh"))
        self.assertIn("ripple", seen["rok_fx"])                         # the wall ripples where it was hit
        far = max(seen["rok_xs"])
        self.assertGreater(far, 40)                                     # it reached the wall (x 48)
        self.assertLess(seen["rok_xs"][-1], far - 8)                    # and sprang back
        self.assertIn("burst", seen["jag_fx"])                          # the leap's ring
        self.assertIn("gulp", seen["sokh_fx"])                          # taken in


if __name__ == "__main__":
    unittest.main()
