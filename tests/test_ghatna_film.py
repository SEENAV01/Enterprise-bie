"""A film of a chain on the diary of its game (bie/brain/ghatna_film.py): the world waits for the word. The slip and the lines are ours, of no book."""
import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from unittest import mock

from bie.brain import ghatna_film as gf
from bie.brain import ghatna_kahani
from bie.brain import ghatna_khel as gk
from bie.brain.saancha import ghatna
from tests.test_dhaara_parchi import PARCHI, WORLD


def line(n, bol, *pal, point="mill"):
    keys = ("shabd", "cheez", "kriya", "se", "tak", "dikhe")
    return {"point": point, "n": n, "bol": bol, "pal": [dict(zip(keys, p)) for p in pal]}


def parchi():
    p = deepcopy(PARCHI)
    p["cheez"]["gehu"]["naam"], p["cheez"]["aata"]["naam"] = "gehu", "aata"
    p["hisse"][1]["srot"] = "mill line 3"
    return p


LINES = [line(1, "Yeh ek chhota sa gaon hai, aur yahan sab kuch chakki se shuru hota hai.", ("chakki", "Chakki", "chamakna", None, None, "chakki chamke")),
         line(2, "Chakki gehu ko pees kar aata banati hai, aur aata aangan mein aa jaata hai.", ("aangan mein", "Aata", "aana-jaana", "Chakki", "Aangan", "aata aangan mein aaye")),
         line(3, "Phatak wala wahi aata utha kar badi dukaan mein rakh deta hai.", ("badi dukaan", "Aata", "aana-jaana", "Aangan", "Badi almaari", "aata wahan rakha jaaye")),
         line(4, "Dhyan se dekho, abhi aangan bilkul khaali pada hai.", ("khaali", "Aangan", "chamakna", None, None, "khaali aangan chamke")),
         line(5, "Ruko aur socho, is khaali aangan ko ab kaun bharega?", ("socho", "Aangan", "chamakna", None, None, "khaali jagah chamke")),
         line(6, "Haan, chakki se naya aata aata hai aur aangan phir bhar jaata hai.", ("chakki se", "Aata", "aana-jaana", "Chakki", "Aangan", "aata aangan mein aaye")),
         line(7, "Upar aasmaan mein ek patang bhi ud rahi hai.", ("patang", "Patang", "aana-jaana", None, "aasmaan", "patang ude")),
         line(8, "Ab maan lo yeh phaatak band ho jaaye.", ("band", "Phaatak", "khulna-band", None, None, "phaatak par laal rok lage")),
         line(9, "Toh aata aangan mein hi jama hota jaayega.", ("aangan mein", "Aata", "aana-jaana", None, "Aangan", "aata aangan mein aaye"))]


class TheWorldWaitsForTheWord(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = parchi()
        with mock.patch.object(ghatna_kahani, "laayak", return_value="counted"):       # the clock of a world that goes by itself: where things are counted and where carts go (tests/test_ghatna_kahani.py has the told one)
            cls.film = gf.banao(cls.p, LINES)
        cls.model = ghatna.se_parchi(gk.ek_ling(cls.p))

    def test_the_told_world_meets_the_same_lines_and_keeps_the_answer(self):
        told = gf.banao(self.p, LINES)
        self.assertEqual([b["shabd"] for b in told["baaki"]], ["patang"])
        self.assertEqual((gf.jaanch(told, self.model), ghatna_kahani.teen_pal(told)["kami"]), ([], []))
        self.assertGreater(told["mila"][8]["film_se"], told["mila"][7]["film"])       # what comes to the yard after the gate is shut is another sack than the one before

    def of(self, n):
        return [(a, self.film["mila"].get(i)) for i, a in enumerate(self.film["asks"]) if a["n"] == n - 1]

    def test_every_ask_of_this_world_is_met_on_its_word(self):
        self.assertEqual([b["shabd"] for b in self.film["baaki"]], ["patang"])
        self.assertIn("Patang is nothing of this world", self.film["baaki"][0]["kyun"])
        self.assertEqual(gf.jaanch(self.film, self.model), [])
        for i, got in self.film["mila"].items():
            ask = self.film["asks"][i]
            self.assertLessEqual(got["film"], ask["ant"] + 0.4, ask)
            self.assertGreaterEqual(got["film"], ask["kab"] - 0.01, ask)

    def test_the_check_sees_a_film_whose_clock_is_late(self):
        late = {**self.film, "gaanth": [[a + (2.0 if a > 6 else 0.0), b, r] for a, b, r in self.film["gaanth"]]}
        self.assertTrue([x for x in gf.jaanch(late, self.model) if "nothing has come at that moment" in x])

    def test_a_seat_is_empty_when_it_looks_so(self):
        # 11.6-k9, lines 12 to 15 ("its place is empty"): the seat was empty in the diary, while what had sat there still stood in the middle of the part whose seat it is
        from types import SimpleNamespace as N
        ask = {"key": "gend@kursi", "haal": "khaali"}
        model = {"jagah": {"kursi": {"seat": {"gend": 1}}, "agla": {"seat": {}}}, "hisse": [{"id": "f1", "leta": {"gend@kursi": 1}, "deta": {"gend@agla": 1}}]}
        stops = {1: [["@kursi", 2.0, 3.0], ["f1", 3.5, 8.0], ["@agla", 8.5, 40.0]], 2: [["@kursi", 10.0, 11.0], ["f1", 11.5, 16.0], ["@agla", 16.5, 40.0]]}
        run = N(nag={1: "gend", 2: "gend"}, levels={}, model=model, T=20.0)
        self.assertEqual(gf.haal(run, ask, stops), [(8.0, 10.0), (16.0, 20.0)])
        stops[2][0][1:] = [6.0, 8.2]                                      # the next one has come before the first has gone: it is never seen empty in between, and that costs
        self.assertEqual(gf.haal(run, ask, stops), [(16.0, 20.0)])
        run.T = 16.1
        self.assertEqual(gf.haal(run, ask, stops)[1], (3.0, 6.0, True))
        self.assertEqual(gf.haal(run, {**ask, "key": "gend@agla"}, stops)[0], (0.0, 8.5))        # a store is empty when nothing lies in it

    def test_time_goes_one_way(self):
        rows = self.film["gaanth"]
        for (a, x, _), (b, y, _) in zip(rows, rows[1:]):
            self.assertGreaterEqual(b, a - 1e-6)
            self.assertGreaterEqual(y, x - 1e-3)

    def test_a_witness_teaches_a_name_the_slip_does_not_know(self):
        self.assertEqual(self.film["seekha"], {"Badi almaari": "@dukaan"})
        self.assertEqual(self.of(3)[0][0]["tak"], ["@dukaan"])
        self.assertEqual(self.film["naye_naam"], {"@dukaan": "Badi almaari"})      # and the screen says it as the voice does

    def test_the_same_sack_is_followed(self):
        a, b = self.of(2)[0][1], self.of(3)[0][1]
        self.assertEqual(a["nag"][-1], b["nag"][-1])                 # "wahi aata"

    def test_a_place_stays_empty_till_the_line_that_fills_it(self):
        khaali, socho, bhara = self.of(4)[0][1], self.of(5)[0][1], self.of(6)[0][1]
        self.assertEqual(khaali["tak"], socho["tak"])
        self.assertAlmostEqual(bhara["world"], khaali["tak"], places=1)     # the very one that ends it, not a later one

    def test_a_part_is_shut_on_its_word_and_the_world_before_it_is_the_same(self):
        runs, at = self.film["runs"], self.of(8)[0][1]["world"]
        self.assertEqual(runs["r1"].band, "f2")
        before = lambda r: [(e["k"], e.get("f"), e["t0"]) for e in r.kaam if e["t1"] < at]
        self.assertEqual(before(runs["r0"]), before(runs["r1"]))
        self.assertTrue(all(m == ["f2", "band"] for r in self.film["nazar"] if r["n"] >= 7 for m in r["nishan"][:1]))

    def test_names_stand_once_the_voice_has_said_them(self):
        rows = self.film["nazar"]
        self.assertEqual(rows[0]["naam"], ["f1"])
        self.assertTrue(all(set(a["naam"]) <= set(b["naam"]) for a, b in zip(rows, rows[1:])))

    def test_the_page_plays_the_same_diary(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "film.html"
            got = gf.page(self.p, self.film, WORLD, "data:image/png;base64,AA==", out, "namuna")
            html = out.read_text(encoding="utf-8")
        self.assertEqual(got["s"], self.film["lines"][-1]["b"])
        self.assertNotIn("/*__", html)
        self.assertIn(json.dumps(LINES[3]["bol"], ensure_ascii=False)[1:-1], html)


class WhatANameStandsFor(unittest.TestCase):
    def setUp(self):
        p = parchi()
        self.naam = gf.Naam(p, ghatna.se_parchi(p))

    def test_the_last_word_says_what_it_is(self):
        self.assertEqual(self.naam.kaun("Chakki ka aata"), {"=aata"})
        self.assertEqual(self.naam.kaun("chakki ke paas"), {"f1"})
        self.assertEqual(self.naam.kaun("aangan ka beech"), {"@aangan"})
        self.assertEqual(self.naam.kaun("Roller coaster"), set())

    def test_light_is_seen_at_the_part_that_works_by_it(self):
        p = parchi()
        self.assertEqual(self.naam.kaun("Roshni"), set())
        p["hisse"][0]["bina"] = ["roshni"]
        self.assertEqual(gf.Naam(p, ghatna.se_parchi(p)).kaun("700 nm ki roshni"), {"f1"})

    def test_a_thing_that_is_only_of_another_is_told_apart(self):
        self.assertTrue(self.naam.apna("Chakki"))
        self.assertFalse(self.naam.apna("Chakki ka malik"))


class FromARunsFiles(unittest.TestCase):
    def test_the_lines_of_the_points_a_slip_answers_are_read_with_their_asks(self):
        md = "== h9: MILL (3 lines) ==\n1. [mill] Chakki chalti hai.\n   (explain)\n2. [aur] Kuch aur baat.\n3. [mill] Aata aangan mein aata hai.\n\n== h9b: NEXT (1 lines) ==\n1. [mill] Phir se chakki.\n"
        soch = {"films": {"h9": {"lines": [{"n": 1, "pal": []}, {"n": 2, "pal": []}, {"n": 3, "pal": [{"shabd": "aangan mein", "cheez": "Aata", "kriya": "aana-jaana", "tak": "Aangan"}]}]}, "h9b": {"lines": [{"n": 1, "pal": []}]}}}
        got = gf.script(soch, md, {"mill"})
        self.assertEqual([(x["n"], x["bol"]) for x in got], [(1, "Chakki chalti hai."), (3, "Aata aangan mein aata hai."), (1, "Phir se chakki.")])
        self.assertEqual(got[1]["pal"][0]["tak"], "Aangan")

    def test_the_games_step_makes_the_film_too_and_a_run_without_a_script_makes_none(self):
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
        import khel_tasveer
        with tempfile.TemporaryDirectory() as tmp:
            run, out = Path(tmp) / "run", Path(tmp) / "out"
            run.mkdir()
            out.mkdir()
            (run / "khel-dhaara.json").write_text(json.dumps({"khel": [{"parchi": parchi()}]}), encoding="utf-8")
            made = [("dhaara-1", {"world": WORLD, "tasveer": "data:image/png;base64,AA=="})]
            self.assertEqual(khel_tasveer.kachchi(run, out, made), {})
            (run / "lines.md").write_text("== h9: MILL ==\n" + "\n".join(f"{x['n']}. [mill] {x['bol']}" for x in LINES), encoding="utf-8")
            (run / "soch.json").write_text(json.dumps({"films": {"h9": {"lines": [{"n": x["n"], "pal": x["pal"]} for x in LINES]}}}), encoding="utf-8")
            got = khel_tasveer.kachchi(run, out, made)["dhaara-1"]
            self.assertEqual((got["page"], got["lines"], got["poori"], got["nahi"], got["jaanch"]), ("film-dhaara-1.html", 9, 8, 1, []))
            self.assertTrue((out / "film-dhaara-1.html").exists())


class InTheFilmPlayer(unittest.TestCase):
    """A shot of the final film played on the same diary, laid on the voice's own lengths."""

    @classmethod
    def setUpClass(cls):
        from bie.brain import studio_film
        cls.sf = studio_film
        audio = {("s1", k): {"uri": "data:audio/mp3;base64,", "dur": 4.0 + 0.7 * k} for k in range(len(LINES))}
        shot = {"id": "s1", "visual": {"type": "photo"}, "sentences": [{"roman": x["bol"], "voice": ""} for x in LINES], "ghatna": {"parchi": parchi(), "world": WORLD, "point": "mill", "pal": [x["pal"] for x in LINES]}}
        cls.data = studio_film.player_data({"title": "x", "shots": [shot]}, images={"s1": "data:image/png;base64,AA=="}, audio=audio, chapter="1", question={"id": "q", "question": "?"})

    def test_the_words_are_met_at_the_voices_own_pace(self):
        got = self.data["shots"][0]["ghatna"]
        # while this world ran by itself, flour came into the yard once more between line 2 and the question of line 5, untold; since a told world may shut a part it does not (30 December 2026)
        self.assertEqual(got["jaanch"], [])
        self.assertEqual([b["shabd"] for b in got["film"]["baaki"]], ["patang"])
        end = sum(s["dur"] + (s["after"] if s.get("after") is not None else 0.45) for s in self.data["shots"][0]["sentences"])
        self.assertAlmostEqual(got["film"]["gaanth"][-1][0], end, delta=1.2)

    def test_the_page_carries_the_stage_only_when_a_shot_needs_it(self):
        template = Path(self.sf.__file__).with_name("studio_player.html").read_text(encoding="utf-8")
        self.assertIn("window.GHATNA_FILM = (g, F, PACK)", self.sf.html(self.data, template))
        plain = {**self.data, "shots": [{k: v for k, v in self.data["shots"][0].items() if k != "ghatna"}]}
        self.assertNotIn("window.GHATNA_FILM = (g, F, PACK)", self.sf.html(plain, template))


class TheWorldSaysWhetherItMoves(unittest.TestCase):
    """A picture on a canvas tells an eye that reads the page nothing: the world itself says whether anything went somewhere (tools/film_look.py)."""
    def test_a_thing_on_its_way_is_movement_and_a_shimmer_is_none(self):
        from tests.test_ghatna_sudhaar import RAHAT, RAHAT_NAKSHA, node
        lines = [line(1, "Nala pahaad se paani lekar kuaan bharta hai.", ("kuaan", "paani", "aana-jaana", "Pahaad", "Kuaan", "paani aaye"), point="rahat")]
        film = gf.banao(RAHAT, lines)
        with tempfile.TemporaryDirectory() as tmp:
            gf.page(RAHAT, film, dict(RAHAT_NAKSHA), "data:image/gif;base64,", Path(tmp) / "f.html")
            text = (Path(tmp) / "f.html").read_text(encoding="utf-8")
        js = "vm.runInContext(fs.readFileSync(" + json.dumps(str(gk.KHEL / "ghatna_film.js")) + ",'utf8'),w);" + """const G=w.GHATNA_FILM(pack.khel[0],pack.film,pack);G.M.taiyaar.then(()=>{
const pic=(f,now)=>{sab=[];G.paint(ctx,1280,720,1,f,now,600,null);return sab.join('|')};
pic(1,1);G.badla(1);const thehra=[pic(1,1),pic(1,2.5)],kuchh_nahi=G.badla(1);pic(4,4);const chala=G.badla(4);console.log(JSON.stringify([thehra[0]===thehra[1],kuchh_nahi,chala]))});"""
        got = node(text, js)
        if got is None:
            self.skipTest("no node here")
        self.assertEqual(got, [False, 0, 1])                             # it jostles where it stands, which is no going; then something goes

    def test_the_films_own_code_is_all_it_needs(self):
        """The raw film and the player carry this code and no other: a piece that the stage has come to need must be in it (30 December 2026: the stage's new faces and molecules were not)."""
        from tests.test_ghatna_sudhaar import DOODH, RAHAT, RAHAT_NAKSHA, node
        for slip, world, kind, said in ((RAHAT, RAHAT_NAKSHA, "sukshm", ("Nala pahaad se paani lekar kuaan bharta hai.", ("kuaan", "paani", "aana-jaana", "Pahaad", "Kuaan", "paani aaye"))),
                                        (DOODH, None, "jeeti", ("Tractor kanastar lekar dairy jaata hai.", ("tractor", "kanastar", "aana-jaana", "Baada", "Dairy", "kanastar aaye")))):
            film = gf.banao(slip, [line(1, *said, point=slip["point"])])
            with tempfile.TemporaryDirectory() as tmp:
                gf.page(slip, film, dict(world) if world else None, "data:image/gif;base64,", Path(tmp) / "f.html")
                text = (Path(tmp) / "f.html").read_text(encoding="utf-8")
            self.assertIn(gf.code([kind]), text)
            got = node(text, "for(const k of ['JAAN','MANCH','Kaal','GHATNA_FILM'])delete w[k];vm.runInContext(" + json.dumps(gf.code([kind])) + """,w);const G=w.GHATNA_FILM(pack.khel[0],pack.film,pack);G.M.taiyaar.then(()=>{
let n=0;const said=[];for(let f=0;f<4;f+=.25){sab=[];G.paint(ctx,1280,720,1,f,f,600,null);n+=sab.length;said.push(...sab.filter(s=>/^fillText .*(!|\\.\\.\\.) /.test(s)))}console.log(JSON.stringify([n>500,said]))});""")
            if got is None:
                self.skipTest("no node here")
            self.assertEqual(got, [True, []], kind)                      # and nobody in the picture speaks while the voice does


class ALivingWorld(unittest.TestCase):
    def test_the_same_code_films_carts_and_a_mill(self):
        from tests.test_ghatna_khel import ANAJ
        thing, last = next(iter(ANAJ["hisse"][-1]["deta"])).split("@")
        film = gf.banao(ANAJ, [line(1, "Dekho, yeh maal aakhir wahan tak pahunchta hai.", ("wahan tak", ANAJ["cheez"][thing].get("naam") or thing, "le jaana", None, ANAJ["jagah"][last].get("naam") or last, "maal pahunche"), point="anaj")])
        self.assertEqual(film["baaki"], [])
        self.assertEqual(gf.jaanch(film, ghatna.se_parchi(gk.ek_ling(ANAJ))), [])
        with tempfile.TemporaryDirectory() as tmp:
            self.assertGreater(gf.page(ANAJ, film, None, None, Path(tmp) / "f.html")["size"], 100000)      # its things are BIE's own: no picture is asked for


class WhatCannotBe(unittest.TestCase):
    def test_what_never_happens_is_said_and_not_shown(self):
        film = gf.banao(parchi(), [line(1, "Aata gali se wapas godaam mein chala jaata hai.", ("godaam mein", "Aata", "aana-jaana", "Gali", "Godaam", "aata laute"))])
        self.assertEqual(len(film["baaki"]), 1)
        self.assertTrue(film["baaki"][0]["kyun"].startswith("no moment of the world fits here"))



class TheWordInLarge(unittest.TestCase):
    """Three ways in which a form's writer asks for a word in large; two were read by nobody (31 December 2026)."""
    def test_each_way_is_read(self):
        said = lambda see: gf.bade({"shabd": "x", "dikhe": see})["dikhe"]
        self.assertEqual(said("PADAAV ude khalihan par"), "bade shabd: PADAAV; PADAAV ude khalihan par")
        self.assertEqual(said('"PADAAV" ude khalihan par')[:19], "bade shabd: PADAAV;")
        self.assertEqual(said("bade shabd DOWN HILL; DOWN = neeche")[:22], "bade shabd: DOWN HILL;")
        self.assertEqual(said("naam PADAAV ubhre, us par teer")[:19], "bade shabd: PADAAV;")

    def test_what_is_no_such_word_stays(self):
        for see in ("bade shabd: PADAAV", "NADPH stroma ki or jaaye", "ATP ude", "NADPH banta, ruk jaata", "PADAAV, phir teer", ""):
            self.assertEqual(gf.bade({"dikhe": see})["dikhe"], see)

    def test_the_forms_lines_come_with_it(self):
        soch = {"films": {"f-a": {"lines": [{"n": 1, "pal": [{"shabd": "padaav", "dikhe": "PADAAV ude khalihan par"}]}]}}}
        got = gf.script(soch, "== f-a: naam\n\n1. [p1] Khalihan ek padaav hai.\n", {"p1"})
        self.assertEqual(got[0]["pal"][0]["dikhe"][:19], "bade shabd: PADAAV;")


if __name__ == "__main__":
    unittest.main()
