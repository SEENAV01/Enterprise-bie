"""A page of the Living Book whose picture goes with the reading (28 December 2026). BIE's notes of 11.6.3a were sent back on
3 December; Astra's task 9 found that the words were read equally well in both pages, so what changed here is the page."""
import base64
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import kachcha_film  # noqa: E402

from bie.brain import kitab_panna as kp  # noqa: E402

FILM = {"shots": [
    {"id": "s1", "title": "Dil", "sentences": [{"roman": "Dil ke daayein atrium mein sharir ka khoon aata hai."}, {"roman": "Ventricle use dabaakar aage bhejta hai."}]},
    {"id": "s2", "title": "Phephda", "sentences": [{"roman": "Phephdon ki alveoli mein khoon oxygen leta hai."}]},
    {"id": "s3", "title": "Harvey", "sentences": [{"roman": "William Harvey ne 1628 mein khoon ka chakkar likha."}]},
    {"id": "s4", "title": "Dil phir se", "visual": {"same_as": "s1"}, "sentences": [{"roman": "Valve khoon ko ulta nahi jaane deta."}]},
    {"id": "s5", "title": "Bina chitra", "sentences": [{"roman": "Yeh line kisi chitra par nahi hai."}]}]}
PICTURES = {"s1": "dil", "s2": "phephda", "s3": "harvey"}
HISSE = {"dil": [{"naam": "Daayan atrium", "box": [10, 10, 40, 40], "aur": ["atrium"]}, {"naam": "Ventricle", "at": [60, 70], "aur": []}, {"naam": "Dil", "box": [5, 5, 95, 95], "aur": []}],
         "harvey": [{"naam": "William Harvey", "box": [30, 5, 60, 60], "aur": ["Harvey"], "insaan": True}]}
NOTES = {"cards": [{"label": "Khoon ka raasta", "text": "Sharir se lauta khoon atrium mein jama hota hai; phir ventricle use zor se dabaata hai."},
                   {"label": "Oxygen", "text": "Khoon alveoli se oxygen leta hai. Bas."},
                   {"label": "Khoj", "text": "Yeh chakkar 1628 mein William Harvey ne samjhaya."}],
         "scene": [{"who": "Dev", "line": "Khoon ulta kyon nahi jaata?"}, {"who": "Teacher", "line": "Valve use ulta nahi jaane deta."}],
         "remember": "Atrium → Ventricle → Alveoli; yahi kram",
         "check": {"question": "Khoon oxygen kahan leta hai?", "choices": ["Atrium mein", "Alveoli mein"], "correct": 1, "explanation": "Alveoli ki patli deewar se."}}


def made(**more):
    return kp.panna(copy.deepcopy(NOTES), kp.drishya_film(FILM, PICTURES, HISSE), heading="18.4", sawaal="Khoon ek hi chakkar mein kyon ghoomta hai?", **more)


def pair(p):
    return {q["text"]: (q["drishya"], q["hisse"], q["kyun"]) for r in p["rows"] for q in r["lines"]}


class TheMatch(unittest.TestCase):
    def test_a_sentence_is_read_with_the_films_own_moment_and_the_part_it_names(self):
        got = pair(made())
        self.assertEqual(got["Sharir se lauta khoon atrium mein jama hota hai;"][:2], ("dil", ["Daayan atrium"]))
        self.assertEqual(got["phir ventricle use zor se dabaata hai."][:2], ("dil", ["Ventricle"]))
        self.assertEqual(got["Khoon alveoli se oxygen leta hai."][0], "phephda")
        self.assertEqual(got["Yeh chakkar 1628 mein William Harvey ne samjhaya."][:2], ("harvey", ["William Harvey"]))
        self.assertEqual(got["Valve use ulta nahi jaane deta."][0], "dil")        # said over the same picture in a later shot

    def test_a_word_or_two_keeps_the_picture_but_a_step_to_remember_has_its_own(self):
        got = pair(made())
        self.assertEqual(got["Bas."], ("phephda", [], "chhota"))
        self.assertEqual([got[k][0] for k in ("Atrium", "Ventricle", "Alveoli")], ["dil", "dil", "phephda"])

    def test_a_sentence_about_nothing_in_the_film_is_told_and_changes_nothing(self):
        notes = copy.deepcopy(NOTES)
        notes["cards"][1]["text"] = "Khoon alveoli se oxygen leta hai. Kidney peshaab chhaanti hai, yeh alag kahani hai."
        p = kp.panna(notes, kp.drishya_film(FILM, PICTURES, HISSE))
        self.assertEqual(pair(p)["Kidney peshaab chhaanti hai, yeh alag kahani hai."], ("phephda", [], "pichhla"))
        self.assertIn("Kidney", " ".join(kp.problems(p)))

    def test_a_number_is_whole_and_known_by_its_value(self):
        # 2.2's note "Row 1: t₁ = 3.0 s" went to the film's second row: 3.5 had been read as a 3 and a 5
        self.assertEqual(kp.tokens("t₁ = 3.5 s, Δt = 5.0 s"), ["t1", "3.5", "δt", "5"])
        self.assertNotEqual(kp.tokens("3.84000002"), kp.tokens("3.84"))
        rows = [{"id": n, "kind": "card", "lines": [t], "hisse": []} for n, t in (("ek", "Pehli row dekho: Δt = 2.0 s, toh t₁ = 3.0 s aur t₂ = 5.0 s."), ("do", "Doosri row mein Δt = 1.0 s hai, toh t₁ = 3.5 s aur t₂ = 4.5 s."))]
        self.assertEqual(kp.chuno(["Row: t₁ = 3.0 s, t₂ = 5.0 s."], rows)[0]["drishya"], "ek")

    def test_the_smaller_of_two_parts_is_lit(self):
        hisse = kp.drishya_film(FILM, PICTURES, HISSE)[0]["hisse"]
        self.assertEqual(kp.alag(["Dil", "Daayan atrium"], hisse), ["Daayan atrium"])
        self.assertEqual(kp.alag(["Daayan atrium", "Ventricle"], hisse), ["Daayan atrium", "Ventricle"])

    def test_the_opening_question_never_stands_over_a_chance_picture(self):
        first = made()["rows"][0]["lines"][0]
        self.assertTrue(first["kitna"] >= kp.SAAF or (first["kyun"], first["drishya"]) == ("jawab ki shuruaat", "dil"), first)
        far = kp.panna(NOTES, kp.drishya_film(FILM, PICTURES, HISSE), sawaal="Machhli paani mein saans kaise le?")["rows"][0]["lines"][0]
        self.assertEqual((far["kyun"], far["drishya"]), ("jawab ki shuruaat", "dil"))

    def test_a_map_of_the_film_stage_gives_the_parts(self):
        self.assertEqual(kp.hisse_of_map({"at": {"A": [5, 6], "B": [7, 8]}, "areas": {"B": {"box": [1, 2, 3, 4]}}}), [{"naam": "A", "at": [5, 6]}, {"naam": "B", "at": [7, 8], "box": [1, 2, 3, 4]}])

    def test_problems_names_what_a_reader_would_miss(self):
        film = copy.deepcopy(FILM)
        film["shots"].append({"id": "s9", "title": "Darwaza", "sentences": [{"roman": "Darwaza band hai."}]})
        p = kp.panna(NOTES, kp.drishya_film(film, {**PICTURES, "s9": "darwaza"}, HISSE))
        self.assertIn("pictures of the film that no sentence is read with: darwaza", kp.problems(p))
        script = ["Sharir se lauta khoon atrium mein jama hota hai, phir ventricle ki baari aati hai aur woh dabta hai."]
        self.assertTrue(any("script's words" in x for x in kp.problems(p, script)))

    def test_no_picture_is_refused(self):
        for f in (lambda: kp.panna(NOTES, []), lambda: kp.panna_soch([], []), lambda: kp.page(made(), tasveeren={"dil": "x"})):
            with self.assertRaises(kp.PannaError):
                f()


class AndarJao(unittest.TestCase):
    BANAVAT = {"schema": "bie.banavat/1", "cheez": "Khoon ka chakkar", "kahan_se": "18.4", "hisse": [{"naam": "Dil"}, {"naam": "Ventricle", "andar": "Dil"}, {"naam": "Alveoli", "andar": "Phephda"}, {"naam": "Phephda"}]}

    def test_which_picture_is_inside_which_comes_from_the_structure(self):
        p = kp.panna(NOTES, kp.drishya_film(FILM, PICTURES, HISSE))
        self.assertEqual(kp.ghar(p, self.BANAVAT, {"dil": "Dil", "phephda": "Ventricle"}), {"dil": {"andar": {"Ventricle": "phephda"}}, "phephda": {"bahar": ["dil", "Dil"], "andar": {}}})
        self.assertEqual(kp.ghar(p, self.BANAVAT, {"dil": "Dil", "phephda": "Phephda"}), {"dil": {"andar": {}}, "phephda": {"andar": {}}})        # beside it, not inside it
        with self.assertRaises(kp.PannaError):
            kp.ghar(p, self.BANAVAT, {"dil": "Liver"})


class FromTheLineForm(unittest.TestCase):
    BAATEIN = [{"point": "k1", "shart": "Sirf seedhi sadak par.", "kyun": [{"n": 1, "baat": "Chord do pal ke beech ka slope hai."}], "galat": [{"soch": "Camera hi sadak hai.", "sach": "Camera sirf dekhta hai."}],
                "notes": [{"khaana": "seedhi baat", "kya": "Chord AB do pal jodti hai."}, {"khaana": "table", "kya": "Δt | x | v: 2.0 → 3.92; 1.0 → 3.86."}]}]

    def made(self):
        from tests.test_kachcha_film import LINES, run
        tags, got = run()
        films = [kachcha_film.scenes("h2-2x", "2.2x", LINES, tags, got)]
        return films, kp.panna_soch(self.BAATEIN, kp.drishya_soch(films, {"h2-2x": ["k1"] * len(LINES)}), heading="2.2", sawaal="Chord kya batati hai?")

    def test_the_forms_own_words_make_the_page_and_a_line_code_could_not_write_is_no_picture(self):
        films, p = self.made()
        self.assertEqual([d["id"] for d in p["drishya"]], ["h2-2x:1"])
        self.assertEqual([r["kism"] for r in p["rows"]], ["shuru", "card", "table", "kyun", "galat"])
        self.assertEqual((p["rows"][1]["shart"], p["rows"][2]["lines"][0]["text"]), ("Sirf seedhi sadak par.", self.BAATEIN[0]["notes"][1]["kya"]))
        with self.assertRaises(kp.PannaError):
            kp.page(p)
        self.assertEqual(kp.jawab_of(self.BAATEIN[0]["notes"][1]["kya"]), "3.92, 3.86.")        # 2.2's own table first stood over an empty one

    def test_the_page_draws_with_the_film_players_own_code(self):
        films, p = self.made()
        page = kp.page(p, films=films, code=kachcha_film.player_code())
        self.assertIn(kachcha_film.player_code(), page)
        self.assertNotIn("@@", page)


class WhatCodeDrewInTheFilm(unittest.TestCase):
    """1 January 2027: the notes of the first Physics film (2.4 g, 46 lines of graphs and boards) stood over one empty dark ground: the page took the ground for the picture."""
    BOX = lambda naam, **m: {"naam": f"{naam} dabba", "card": "naap.dabba", "x": 50, "y": 50, "par": "", "dx": 0, "dy": 0, "maan": {"naam": naam, "dikhe": 0, **m}}
    FILM = {"title": "t", "shots": [
        {"id": "S1", "title": "Gaon", "sentences": [{"roman": "Gaon mein tez baarish hui."}]},
        {"id": "S2", "title": "Chitra", "vastu": [BOX("Baarish", dikhe=1), BOX("Sadak band"), BOX("Khet doobe"), BOX("Sabzi mehngi")],
         "sentences": [{"roman": "Baarish se sadak band hui.", "badlo": [{"thing": "Sadak band dabba", "maan": {"dikhe": 1}, "on": "band", "ms": 500}]},
                       {"roman": "Phir khet doobe, aur sabzi mehngi.", "badlo": [{"thing": "Khet doobe dabba", "maan": {"dikhe": 1}, "on": "khet"}, {"thing": "Sabzi mehngi dabba", "maan": {"dikhe": 1, "roshan": 1}, "on": "mehngi"}]}]}]}
    SOCH = {"films": {"f": {"baatein": [{"point": "k1", "notes": [{"khaana": "seedhi baat", "kya": "Baarish sabzi ko mehnga karti hai."},
                                                                 {"khaana": "chitra", "kya": "Upar baarish; baayein: sadak band; daayein: khet doobe; dono neeche sabzi mehngi."}]}]}}}
    URI = "data:image/gif;base64,R0lGODlhAQABAAAAACw="

    def page(self, **more):
        html, said = kp.film_ka(self.FILM, self.SOCH, "f", lambda s: self.URI, heading="1 Baarish", code=kachcha_film.player_code(), **more)
        import json
        return html, said, json.loads(html.split('id="data">')[1].split("</script>")[0])

    def test_each_line_of_it_is_a_moment_that_is_drawn_again(self):
        html, said, data = self.page(kate={"mover:ball": self.URI})
        self.assertEqual([(d["id"], d["kind"], d["ns"]) for d in data["panna"]["drishya"]], [("S1", "tasveer", [1]), ("f:2", "card", [2]), ("f:3", "card", [3])])
        self.assertEqual([x["badlo"][0]["at"] > 0 for x in data["films"][0]["lines"]], [True, True])
        self.assertNotIn("on", data["films"][0]["lines"][0]["badlo"][0])
        self.assertEqual((data["hisse"], list(data["pictures"])), ({"mover:ball": self.URI}, [] if "S1" not in {q["drishya"] for r in data["panna"]["rows"] for q in r["lines"]} else ["S1"]))
        self.assertIn(kachcha_film.player_code(), html)
        plain = kp.film_ka(self.FILM, self.SOCH, "f", lambda s: self.URI, heading="1 Baarish")[0]      # one who has not the player's drawing gets the page as it was
        self.assertNotIn(kachcha_film.player_code(), plain)

    def test_the_box_that_tells_of_a_picture_stands_over_that_picture(self):
        _, _, data = self.page()
        row = next(r for r in data["panna"]["rows"] if r["naam"] == "chitra")
        self.assertEqual([q["drishya"] for q in row["lines"]], ["f:3"] * 4)               # as it is when all of it has come
        self.assertEqual([q["dabbe"] for q in row["lines"]], [["Baarish dabba"], ["Sadak band dabba"], ["Khet doobe dabba"], ["Sabzi mehngi dabba"]])
        other = {"films": {"f": {"baatein": [{"point": "k1", "notes": [{"khaana": "chitra", "kya": "Ek kone mein gaon ka naksha; uske paas nadi."}]}]}}}
        row = next(r for r in __import__("json").loads(kp.film_ka(self.FILM, other, "f", lambda s: self.URI, code=kachcha_film.player_code())[0].split('id="data">')[1].split("</script>")[0])["panna"]["rows"] if r["naam"] == "chitra")
        self.assertFalse([q for q in row["lines"] if "dabbe" in q])                        # of another picture: nothing is claimed

    def test_in_the_browser_the_named_box_alone_is_lit(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        html, _, data = self.page()
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as play:
            try:
                browser = play.chromium.launch()
            except Exception as exc:
                raise unittest.SkipTest(f"no browser here: {exc}")
            path, faults = Path(tmp) / "p.html", []
            path.write_text("<!doctype html><meta charset=utf-8>" + html, encoding="utf-8")
            tab = browser.new_page(viewport={"width": 1280, "height": 800})
            tab.emulate_media(reduced_motion="reduce")
            tab.on("pageerror", lambda e: faults.append(str(e)))
            tab.goto(path.as_uri())
            tab.wait_for_function("() => window.PANNA && document.querySelector('.cam.on')")
            lit = lambda i: tab.evaluate("i => { PANNA.go(i, true); return Object.values(TH.items).filter(x => (x.tw.roshan ? x.tw.roshan.b : x.now.roshan) === 1).map(x => x.now.naam); }", i)
            first = next(i for i, q in enumerate(q for r in data["panna"]["rows"] for q in r["lines"]) if q.get("dabbe"))
            self.assertEqual([lit(first + k) for k in (0, 2, 3)], [["Baarish"], ["Khet doobe"], ["Sabzi mehngi"]])
            self.assertEqual(faults, [])
            browser.close()


class ThePaintedThingInTheStateOfItsLine(unittest.TestCase):
    """The states of a picture (NIYAM TG-217) on the page: "darwaza band hua" is read over the shut door, and not over the picture with which the film's shot began."""

    def test_each_line_has_the_state_that_stands_on_it(self):
        import json
        film = {"title": "t", "shots": [{"id": "S1", "title": "Ghar", "place": "Ghar", "sentences": [{"roman": "Ghar ka darwaza khula hai."}, {"roman": "Hawa tez chali aur darwaza band hua."}, {"roman": "Ab andar hawa nahi aati."}]}]}
        soch = {"films": {"f": {"baatein": [{"point": "k", "notes": [{"khaana": "seedhi baat", "kya": "Ghar ka darwaza khula hai. Darwaza band hua."}, {"khaana": "exam", "kya": "Andar hawa nahi aati."}]}]}}}
        maps = {"worlds": {"Ghar": {"picture": "ghar-1", "at": {"Darwaza": [50, 50], "Hawa": [10, 20]}, "haalat_at": {"ghar-2": {"at": {"Darwaza": [60, 50]}}}}}}
        uri = {"ghar-1": "data:,ek", "ghar-2": "data:,do"}
        html, _ = kp.film_ka(film, soch, "f", lambda s: uri["ghar-1"], maps=maps, khadi={"S1|0": "ghar-1", "S1|1": "ghar-2", "S1|2": "ghar-2"}, khadi_ki=lambda n: uri.get(n, ""))
        data = json.loads(html.split('id="data">')[1].split("</script>")[0])
        self.assertEqual([(d["id"], d["ns"]) for d in data["panna"]["drishya"]], [("ghar-1", [1]), ("ghar-2", [2, 3])])
        self.assertEqual([q["drishya"] for r in data["panna"]["rows"] for q in r["lines"]], ["ghar-1", "ghar-2", "ghar-2"])
        door = [next(h["box"] for h in d["hisse"] if h["naam"] == "Darwaza") for d in data["panna"]["drishya"]]
        self.assertEqual(door[1][0] - door[0][0], 10)                                      # it lies elsewhere when it is shut
        self.assertEqual(data["pictures"], uri)
        # one line of the film told both ("hawa aaye to khulta hai, jaate hi band"): each sentence has the state it names
        maps["worlds"]["Ghar"]["haalat_naam"] = {"ghar-1": "khula", "ghar-2": "band darwaza"}
        soch["films"]["f"]["baatein"][0]["kyun"] = [{"n": 2, "baat": "Hawa dheemi ho to darwaza khulta hai; hawa aate hi band ho jaata hai; hawa tez chali."}]
        html, _ = kp.film_ka(film, soch, "f", lambda s: uri["ghar-1"], maps=maps, khadi={"S1|0": "ghar-1", "S1|1": "ghar-2", "S1|2": "ghar-2"}, khadi_ki=lambda n: uri.get(n, ""))
        why = next(r for r in json.loads(html.split('id="data">')[1].split("</script>")[0])["panna"]["rows"] if r["kism"] == "kyun")
        self.assertEqual([q["drishya"] for q in why["lines"]], ["ghar-1", "ghar-2", "ghar-2"])
        lost, _ = kp.film_ka(film, soch, "f", lambda s: uri["ghar-1"], maps=maps, khadi={"S1|1": "ghar-9"}, khadi_ki=lambda n: uri.get(n, ""))      # a state that was not drawn: as it was
        self.assertEqual([d["id"] for d in json.loads(lost.split('id="data">')[1].split("</script>")[0])["panna"]["drishya"]], ["ghar-1"])


class WhatTheFilmToldOnAStageOfItsOwn(unittest.TestCase):
    """1 January 2027: in film b of 11.7.2, 25 of 31 lines are told with molecules that join and break; its notes had no moment for any of them, and "5 + 1 = 6, aur ek PGA mein sirf 3" was read over a leaf."""
    SOCH = {"films": {"f": {"baatein": [{"point": "k1", "notes": [{"khaana": "seedhi baat", "kya": "Bhuj mein bhookamp lagbhag 7 number ka tha. Har dabbe mein 4 laddoo, toh 5 × 4 = 20 laddoo. Har ek number das guna zyada Hilna hai."}]}]}}}

    def film(self):
        from tests import test_ank_rekha as ar, test_ganana as ga
        line, board = ar.kaho(ar.BHOOKAMP, ar.HILE, ["Hilna"]), ga.kaho(ga.BOARD, *ga.GUNA)
        said = lambda rows: [{"roman": b} for b, _ in rows]
        return {"title": "t", "shots": [{"id": "S1", "title": "Patti", "sentences": said(ar.HILE), "ghatna": {"rekha": line}}, {"id": "S2", "title": "Ginti", "sentences": said(ga.GUNA), "ghatna": {"ganana": board}}]}

    def page(self):
        import json
        html, said = kp.film_ka(self.film(), self.SOCH, "f", lambda s: "", heading="1 Ginti")
        return html, said, json.loads(html.split('id="data">')[1].split("</script>")[0])

    def test_each_of_its_lines_is_a_moment_on_its_own_clock(self):
        html, said, data = self.page()
        d = data["panna"]["drishya"]
        self.assertEqual([x["id"] for x in d], ["a0:1", "a0:2", "a0:3", "a1:4", "a1:5", "a1:6", "a1:7"])
        self.assertTrue(all(a["chal"][1] < b["chal"][1] for a, b in zip(d[:3], d[1:3])) and d[3]["chal"][0] == 0)
        self.assertEqual([x["khel"]["duniya"] for x in data["ghatna"]["aur"]], ["rekha", "ganana"])
        self.assertEqual([q["drishya"] for q in data["panna"]["rows"][1]["lines"]], ["a0:1", "a1:6", "a0:2"])
        self.assertEqual(said["kami"], [])
        self.assertIsNone(data["ghatna"]["khel"])                                            # no chain's world in this film

    def test_stretches_of_two_stages_are_never_one(self):
        known = [{"id": f"a{w}:{n}", "kind": "ghatna", "w": w, "lines": ["x"], "hisse": [], "chal": [0.0, 4.0], "aaram": 4.0} for w, n in ((0, 1), (1, 2))]
        line = lambda d, t: {"text": t, "drishya": d, "hisse": [], "kyun": "film ki line", "kitna": 1}
        p = {"drishya": known, "rows": [{"kism": "card", "naam": "exam", "point": "k", "lines": [line("a0:1", "Pehli baat."), line("a1:2", "Doosri baat.")]},
                                        {"kism": "kadam", "naam": "kadam", "lines": [line("a0:1", "ek"), line("a1:2", "do")]}]}
        kp.chhune(p)
        self.assertEqual([bool(q.get("chhuo")) for q in p["rows"][0]["lines"]], [True, True])      # the same seconds, yet two happenings
        self.assertNotIn("chalo", p["rows"][1])                                              # steps on two stages are read, not run as one

    def test_in_the_browser_every_stage_is_painted_and_painted_again(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        html, _, data = self.page()
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as play:
            try:
                browser = play.chromium.launch()
            except Exception as exc:
                raise unittest.SkipTest(f"no browser here: {exc}")
            path, faults = Path(tmp) / "p.html", []
            path.write_text("<!doctype html><meta charset=utf-8>" + html, encoding="utf-8")
            tab = browser.new_page(viewport={"width": 1280, "height": 800})
            tab.on("pageerror", lambda e: faults.append(str(e)))
            tab.goto(path.as_uri())
            seen = []
            for i in (1, 2, 1):                                                                # the earthquake's line, the sweets, the line again
                tab.evaluate("i => PANNA.go(i, true)", i)
                tab.wait_for_function("() => PANNA.ghatna().ho")
                tab.wait_for_timeout(700)
                seen.append(tab.evaluate("() => document.querySelector('.cam.on canvas').toDataURL('image/png')"))
            self.assertEqual(faults, [])
            import io
            from PIL import Image, ImageChops, ImageStat
            ims = [Image.open(io.BytesIO(base64.b64decode(x.split(",")[1]))).convert("RGB") for x in seen]
            far = lambda a, b: sum(ImageStat.Stat(ImageChops.difference(a, b)).mean)
            self.assertGreater(far(ims[0], ims[1]), 5 * far(ims[0], ims[2]) + 1)               # the line again, and not the sweets that the other stage left on the canvas
            browser.close()


def picture(colour):
    return "data:image/svg+xml;base64," + base64.b64encode(f"<svg xmlns='http://www.w3.org/2000/svg' width='1600' height='900'><rect width='1600' height='900' fill='{colour}'/></svg>".encode()).decode()


class InTheBrowser(unittest.TestCase):
    def test_the_picture_goes_with_the_reading_and_the_named_part_is_seen(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        films, soch = FromTheLineForm().made()
        pages = {"tasveer": kp.page(made(), tasveeren={"dil": picture("#a33"), "phephda": picture("#39a"), "harvey": picture("#777")}, banavat=AndarJao.BANAVAT, kiska={"dil": "Dil", "phephda": "Ventricle"}), "card": kp.page(soch, films=films, code=kachcha_film.player_code())}
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as play:
            try:
                browser = play.chromium.launch()
            except Exception as exc:
                raise unittest.SkipTest(f"no browser here: {exc}")
            faults, asked = [], []
            for name, html in pages.items():
                path = Path(tmp) / f"{name}.html"
                path.write_text("<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width'>" + html, encoding="utf-8")
                for w, h in ((1480, 924), (390, 844), (844, 390)):
                    tab = browser.new_page(viewport={"width": w, "height": h})
                    tab.emulate_media(reduced_motion="reduce")
                    tab.on("pageerror", lambda e: faults.append(str(e)))
                    tab.on("request", lambda r: asked.append(r.url) if not r.url.startswith(("file:", "data:")) and "fonts.g" not in r.url else None)
                    tab.goto(path.as_uri())
                    tab.wait_for_function("() => window.PANNA && document.querySelector('.cam.on')")
                    n = tab.evaluate("() => PANNA.seq.length")
                    for i in range(n):
                        tab.evaluate("i => PANNA.go(i, true)", i)
                        tab.wait_for_timeout(60)
                        got = tab.evaluate("""() => { const m = document.getElementById('manch').getBoundingClientRect(), k = document.getElementById('kitab').getBoundingClientRect(), side = k.left > 40,
                            free = side ? [0, 0, k.left, m.bottom] : [0, 0, m.right, k.top + 8], q = PANNA.seq[PANNA.at()], on = document.querySelector('.cam.on');
                            return {lit: document.querySelectorAll('.ab').length, want: (q.q.hisse || []).length, wide: document.documentElement.scrollWidth <= innerWidth,
                                    drawn: !!on.querySelector('img, .things'),
                                    names: [...on.querySelectorAll('.roshni text')].map(t => { const b = t.getBoundingClientRect(); return b.left >= free[0] - 1 && b.top >= free[1] - 1 && b.right <= free[2] + 1 && b.bottom <= free[3] + 1; })}; }""")
                        self.assertEqual((got["lit"], got["wide"], got["drawn"]), (1, True, True), (name, w, i))
                        self.assertEqual(got["names"], [True] * got["want"], (name, w, i))
                    if name == "tasveer":
                        i = tab.evaluate("() => { const i = PANNA.seq.findIndex(s => (s.q.hisse || []).includes('Ventricle')); PANNA.go(i, true); return i; }")
                        buttons, src = "() => [...document.querySelectorAll('#andar button')].map(b => b.textContent)", "() => document.querySelector('.cam.on img').src"
                        self.assertEqual(tab.evaluate(buttons), ["Andar jao: Ventricle"])
                        home = tab.evaluate(src)
                        tab.click("#andar button")
                        self.assertNotEqual(tab.evaluate(src), home)
                        self.assertEqual(tab.evaluate(buttons), ["Wapas padhne par", "Yeh kahan hai?"])
                        self.assertGreaterEqual(min(tab.evaluate("() => [...document.querySelectorAll('#andar button')].map(b => b.getBoundingClientRect().height)")), 48)
                        tab.click("#andar .wapas")
                        self.assertEqual((tab.evaluate(src), tab.evaluate("() => PANNA.at()"), tab.evaluate(buttons)), (home, i, ["Andar jao: Ventricle"]))
                        tab.evaluate("() => PANNA.go(0, true)")
                        tab.wait_for_timeout(800)
                        seen = tab.evaluate("async () => { const k = document.getElementById('kitab'), s = new Set(); for (let y = 0; y < k.scrollHeight; y += 60) { k.scrollTop = y; await new Promise(r => setTimeout(r, 30)); s.add(PANNA.seq[PANNA.at()].q.drishya); } return [...s]; }")
                        self.assertEqual(sorted(seen), ["dil", "harvey", "phephda"])       # reading on is enough; nothing has to be tapped
                    tab.close()
            browser.close()
        self.assertEqual((faults, asked), ([], []))



class ASentenceThatIsTouchedRuns(unittest.TestCase):
    """The notes read on a told film's own world (30 December 2026, after Astra's task 25): the world beside the page is the film's, and code says which sentence may be touched. Our own light meter, of no book."""

    @classmethod
    def setUpClass(cls):
        from bie.brain import ghatna_film as gf
        from tests.test_ghatna_kahani import LINES, NAKSHA, PARCHI
        cls.gf, cls.parchi, cls.naksha = gf, PARCHI, NAKSHA
        cls.film = gf.banao(PARCHI, LINES)
        cls.pal = kp.drishya_ghatna(cls.film)
        cls.baatein = [{"point": "p1", "shart": "Roshni padti rahe.", "notes": [{"khaana": "seedhi baat", "kya": "Photocell mein ek plate aur ek collector hai."}, {"khaana": "doubt", "kya": "Plate khaali kyun nahi rehti? Wahi electron ghoom kar wapas plate par aata hai."}],
                        "kyun": [{"n": 3, "baat": "Roshni ki energy se plate ka electron excite hota hai."}, {"n": 4, "baat": "Collector excited electron ko apni taraf le leta hai."}],
                        "galat": [{"n": 4, "soch": "Electron plate par hi rehta hai.", "sach": "Collector use le leta hai."}, {"n": 5, "soch": "Collector plate se neeche hai.", "sach": "Energy scale par collector upar hai."}]}]
        cls.p = kp.chhune(kp.panna_soch(cls.baatein, cls.pal, heading="p", sawaal="Khaali jagah kaun bharta hai?"))
        cls.said = {q["text"]: q for r in cls.p["rows"] for q in r["lines"]}

    def test_each_line_has_its_moment_and_only_what_happens_can_run(self):
        self.assertEqual([d["id"] for d in self.pal], [f"g:{n}" for n in range(1, 10)])
        runs = {d["id"] for d in self.pal if d["chal"]}
        self.assertEqual(runs, {"g:3", "g:4", "g:8", "g:9"})          # where the light excites, where it goes over, where it comes back, and again and again
        for d in self.pal:
            if d["chal"]:
                self.assertGreater(d["chal"][1] - d["chal"][0], 2.0)  # how it stood, how it changes, what came of it

    def test_code_says_which_may_be_touched_and_why_the_others_may_not(self):
        self.assertTrue(self.said["Collector use le leta hai."].get("chhuo"))      # where people go wrong comes first
        self.assertTrue(self.said["Roshni ki energy se plate ka electron excite hota hai."].get("chhuo"))
        self.assertEqual(self.said["Collector excited electron ko apni taraf le leta hai."]["kyun_nahi"], "yahi baat doosre vaakya par chalti hai")
        self.assertEqual(self.said["Electron plate par hi rehta hai."]["kyun_nahi"], "yeh sawaal ya galat soch hai: jawab yahin na khule")
        self.assertEqual(self.said["Energy scale par collector upar hai."]["kyun_nahi"], "is vaakya mein kuchh badalta nahi")
        self.assertEqual(self.said["Wahi electron ghoom kar wapas plate par aata hai."]["kyun_nahi"], "is baat ke 2 vaakya pehle se chalte hain")
        self.assertEqual(sum(bool(q.get("chhuo")) for q in self.said.values()), kp.HADD)

    def test_a_world_that_runs_by_itself_has_no_line_to_touch(self):
        with self.assertRaises(kp.PannaError):
            kp.drishya_ghatna({k: v for k, v in self.film.items() if k != "kahani"})

    def test_a_finger_runs_it_and_the_reading_stays_where_it_was(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        import base64
        from io import BytesIO
        from PIL import Image
        plain = BytesIO()
        Image.new("RGB", (160, 90), (120, 140, 130)).save(plain, "PNG")
        text = kp.page(self.p, title="p", ghatna={"parchi": self.parchi, "film": self.film, "world": self.naksha, "tasveer": "data:image/png;base64," + base64.b64encode(plain.getvalue()).decode()})
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            (Path(tmp) / "p.html").write_text(text, encoding="utf-8")
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                  # no browser on this machine
                self.skipTest(str(exc)[:80])
            tab, wrong = browser.new_page(viewport={"width": 1280, "height": 800}), []
            tab.on("pageerror", lambda e: wrong.append(str(e)))
            tab.goto((Path(tmp) / "p.html").as_uri())
            tab.wait_for_function("PANNA.ghatna() && PANNA.ghatna().ho")
            self.assertEqual(tab.locator(".chhu").count(), kp.HADD)
            tab.locator(".chhu").first.click()
            here = tab.evaluate("PANNA.at()")
            tab.wait_for_function("PANNA.ghatna().chal")
            tab.wait_for_function("!PANNA.ghatna().chal", timeout=20000)
            self.assertEqual(tab.evaluate("PANNA.at()"), here)
            q = tab.evaluate("PANNA.seq[PANNA.at()].q")
            end = next(d["chal"][1] for d in self.pal if d["id"] == q["drishya"])
            self.assertAlmostEqual(tab.evaluate("PANNA.ghatna().f"), end, places=2)      # what came of it stands
            tab.wait_for_function("!GS.hila", timeout=20000)                             # and the page rests (31 December 2026): nothing is drawn while nothing moves
            drawn = tab.evaluate("async()=>{const P=CanvasRenderingContext2D.prototype,o=P.clearRect;let n=0;P.clearRect=function(...a){n++;return o.apply(this,a);};await new Promise(r=>setTimeout(r,700));P.clearRect=o;return n;}")
            self.assertEqual(drawn, 0)
            tab.locator(".chhu").first.click()
            tab.wait_for_function("PANNA.ghatna().chal", timeout=2000)
            self.assertEqual(wrong, [])
            browser.close()


class StepsRunAsOne(unittest.TestCase):
    """A row of steps (30 December 2026, on BIE's own notes of 11.6): the writer's "P700 gives its electron → an empty place → ... → the place is filled" stood as one dead sentence, and its moments were matched one by one, so
    the last step was read with the line that first asks who fills it. Our own light meter, of no book."""

    @classmethod
    def setUpClass(cls):
        from bie.brain import ghatna_film as gf
        from tests.test_ghatna_kahani import LINES, NAKSHA, PARCHI
        cls.parchi, cls.naksha = PARCHI, NAKSHA
        cls.film = gf.banao(PARCHI, LINES)
        cls.pal = kp.drishya_ghatna(cls.film)
        cls.baatein = [{"point": "p1", "notes": [{"khaana": "seedhi baat", "kya": "Roshni ki energy lekar plate ka electron excite hota hai, aur collector use le leta hai."},
                                                 {"khaana": "kadam", "kya": "Plate ka electron excite → collector electron le leta hai → plate ki jagah khaali → electron ghoom kar wapas; yeh baar-baar."},
                                                 {"khaana": "doubt", "kya": "Electron kahan se energy lata hai?"}],
                        "kyun": [{"n": 4, "baat": "Collector electron ko kheench leta hai, isliye woh plate par nahi rukta."}], "galat": [{"n": 5, "soch": "Collector neeche hai.", "sach": "Dono mein collector hi oonchai par baitha hai."}]}]
        cls.p = kp.chhune(kp.panna_soch(cls.baatein, cls.pal, heading="p"))
        cls.row = next(r for r in cls.p["rows"] if r["kism"] == "kadam")

    def test_each_step_has_its_own_moment_in_the_films_order(self):
        self.assertEqual([q["text"] for q in self.row["lines"]], ["Plate ka electron excite", "collector electron le leta hai", "plate ki jagah khaali", "electron ghoom kar wapas"])
        self.assertEqual([q["drishya"] for q in self.row["lines"]], ["g:3", "g:4", "g:6", "g:8"])
        self.assertEqual(self.row["baad"], "yeh baar-baar.")
        self.assertEqual(kp.kadmon("Bas ek baat; doosri baat."), (["Bas ek baat"], "doosri baat."))

    def test_they_run_one_after_the_other_and_a_state_is_stood_at(self):
        chal = {d["id"]: d["chal"] for d in self.pal}
        run = self.row["chalo"]
        self.assertEqual([x["i"] for x in run], [0, 1, 2, 3])
        self.assertEqual((run[0]["chal"], run[3]["chal"]), (chal["g:3"], chal["g:8"]))
        self.assertEqual(run[2], {"i": 2, "ruk": next(d["aaram"] for d in self.pal if d["id"] == "g:6")})
        self.assertGreaterEqual(run[1]["chal"][0], run[0]["chal"][1])                       # nothing runs twice

    def test_what_happens_between_two_steps_runs_with_the_first(self):
        r = {"kism": "kadam", "lines": [dict(self.row["lines"][0]), dict(self.row["lines"][3])]}
        kp.kadam_chal(r, {d["id"]: d for d in self.pal})
        self.assertEqual([x["i"] for x in r["chalo"]], [0, 0, 1])                           # the collector takes it, though no step says so

    def test_a_sentence_of_two_happenings_runs_both(self):
        main = self.p["rows"][0]["lines"][0]
        chal = {d["id"]: d["chal"] for d in self.pal}
        self.assertEqual(main["chal"], [chal["g:3"][0], chal["g:4"][1]])
        self.assertTrue(main["chhuo"])                                                      # what the point teaches comes first
        why = next(q for r in self.p["rows"] if r["kism"] == "kyun" for q in r["lines"])
        self.assertFalse(why.get("chhuo"))
        self.assertIn(why["kyun_nahi"], ("yahi baat kadam mein chalti hai", "yahi baat doosre vaakya par chalti hai"))

    def test_the_writers_own_line_teaches_the_next_sentence(self):
        got = kp.chuno(["Collector hi oonchai par baitha hai."], self.pal, "g:1", sikhaya={"g:5": ["Dono mein collector hi oonchai par baitha hai."]})[0]
        self.assertEqual(got["drishya"], "g:5")
        self.assertNotEqual(kp.chuno(["Dono mein hi oonchai par baitha hai."], self.pal, "g:1")[0]["drishya"], "g:5")

    def test_one_touch_runs_them_all_and_lights_each(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        import base64
        from io import BytesIO
        from PIL import Image
        plain = BytesIO()
        Image.new("RGB", (160, 90), (120, 140, 130)).save(plain, "PNG")
        text = kp.page(self.p, title="p", ghatna={"parchi": self.parchi, "film": self.film, "world": self.naksha, "tasveer": "data:image/png;base64," + base64.b64encode(plain.getvalue()).decode()})
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            (Path(tmp) / "p.html").write_text(text, encoding="utf-8")
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                  # no browser on this machine
                self.skipTest(str(exc)[:80])
            tab, wrong = browser.new_page(viewport={"width": 1280, "height": 800}), []
            tab.on("pageerror", lambda e: wrong.append(str(e)))
            tab.goto((Path(tmp) / "p.html").as_uri())
            tab.wait_for_function("PANNA.ghatna() && PANNA.ghatna().ho")
            tab.evaluate("() => { window.LIT = []; setInterval(() => { const b = document.querySelector('.kadam .ab'), x = b && b.textContent; if (x && LIT[LIT.length - 1] !== x) LIT.push(x); }, 30); }")
            tab.locator(".sab").click()
            tab.wait_for_function("document.querySelector('.sab.chal')")
            tab.wait_for_function("!document.querySelector('.sab.chal')", timeout=40000)
            self.assertEqual([x[1:] for x in tab.evaluate("LIT")], [q["text"] for q in self.row["lines"]])
            self.assertAlmostEqual(tab.evaluate("PANNA.ghatna().f"), self.row["chalo"][-1]["chal"][1], places=2)
            tab.locator(".kadam button").first.click()                # and one goes on reading from any of them
            self.assertEqual(tab.evaluate("[PANNA.ghatna().chal, PANNA.seq[PANNA.at()].q.text]"), [False, "Plate ka electron excite"])
            self.assertEqual(wrong, [])
            browser.close()


class AFilmBringsItsNotes(unittest.TestCase):
    """The film stage makes the notes' page beside the film (30 December 2026): the film's form, its pictures and the boxes of its lines' form are all there, and nothing is asked. Our light meter, with a swing between."""

    @classmethod
    def setUpClass(cls):
        from tests.test_ghatna_kahani import LINES, NAKSHA, PARCHI
        said = lambda rows: [{"roman": x["bol"]} for x in rows]
        chain = lambda sid, a, b: {"id": sid, "place": "Dhaara: Roshni se current", "sentences": said(LINES[a:b]), "visual": {"type": "photo"},
                                   "ghatna": {"parchi": PARCHI, "world": NAKSHA, "point": "p1", "pal": [x["pal"] for x in LINES[a:b]], "points": ["p1"] * (b - a), "ns": [], "seekha": {}}}
        cls.film = {"shots": [chain("S1", 0, 5), {"id": "S2", "place": "Jhoola", "title": "Jhoola", "visual": {"type": "photo"}, "sentences": [{"roman": "Jhoole ko dekho: neeche aakar woh phir upar jaata hai."}]}, chain("S3", 5, 9)]}
        cls.maps = {"worlds": {"Jhoola": {"picture": "jhoola", "at": {"Jhoola": [50, 40], "Raasta": [[20, 30], [50, 70], [80, 30]]}}}}
        cls.soch = {"films": {"f1": {"baatein": [{"point": "p1", "notes": [{"khaana": "seedhi baat", "kya": "Collector excited electron ko le leta hai."}, {"khaana": "kadam", "kya": "Plate ka electron excite → collector use leta hai → plate ki jagah khaali."}],
                                                  "kyun": [{"n": 6, "baat": "Neeche aakar bhi speed bachi rehti hai."}, {"n": 9, "baat": "Yahi electron laut kar plate bharta hai."}], "galat": []}]}}}

    def uri(self, shot):
        return "data:image/jpeg;base64," + ("SlVMQQ==" if shot["id"] == "S2" else "UExBVEU=")

    def test_each_line_of_the_film_is_known_by_its_own_number(self):
        html, said = kp.film_ka(self.film, self.soch, "f1", self.uri, heading="2.1 Roshni", maps=self.maps)
        data = json.loads(html.split('<script type="application/json" id="data">')[1].split("</script>")[0].replace("\\u003c", "<"))
        by = {q["text"]: q["drishya"] for r in data["panna"]["rows"] for q in r["lines"]}
        self.assertEqual(by["Neeche aakar bhi speed bachi rehti hai."], "jhoola")            # line 6 is the swing's
        self.assertEqual(by["Yahi electron laut kar plate bharta hai."], "g:9")                # and what comes after it keeps the film's own count
        self.assertEqual([d["id"] for d in data["panna"]["drishya"]], [*(f"g:{n}" for n in range(1, 6)), "jhoola", *(f"g:{n}" for n in range(7, 11))])
        self.assertEqual(data["panna"]["rows"][0]["lines"][0]["text"], "Is khaali jagah ko kaun bharta hoga?")      # what the film asks is what the page is about
        self.assertEqual((said["kadam"], said["kami"]), (1, []))
        self.assertGreaterEqual(said["chhune"], 1)
        self.assertIn("SlVMQQ==", html)

    def test_a_way_on_a_picture_has_the_box_of_its_points(self):
        way = next(h for h in kp.hisse_of_map(self.maps["worlds"]["Jhoola"]) if h["naam"] == "Raasta")
        self.assertEqual(way["box"], [18, 27, 82, 73])

    def test_a_film_whose_form_holds_no_notes_says_so(self):
        with self.assertRaisesRegex(kp.PannaError, "no notes"):
            kp.film_ka(self.film, {"films": {}}, "f1", self.uri)

    def test_the_job_lays_it_beside_the_film_and_is_not_stopped_by_it(self):
        import vm_claude_film as vf
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            work, out = Path(tmp) / "work", Path(tmp) / "out"
            (work / "pictures").mkdir(parents=True)
            out.mkdir()
            for name in ("dhaara-1", "jhoola"):
                Image.new("RGB", (160, 90), (120, 140, 130)).save(work / "pictures" / f"{name}.png")
            (work / "film.json").write_text(json.dumps(self.film), encoding="utf-8")
            (work / "maps.json").write_text(json.dumps(self.maps), encoding="utf-8")
            (work / "pictures.json").write_text(json.dumps({"pictures": [], "shots": {"S2": "jhoola"}}), encoding="utf-8")
            plan = {"khel": [{"id": "dhaara-1"}], "shots": {"Dhaara: Roshni se current": {"id": "dhaara-1"}}, "soch": self.soch}
            (work / "dhaara.json").write_text(json.dumps(plan), encoding="utf-8")
            said = vf.notes_page(work, out, {"heading": {"section": "2.1", "title": "Roshni"}}, "f1")
            self.assertEqual(said.get("kadam"), 1, said)
            self.assertIn("2.1 Roshni", (out / "panna.html").read_text(encoding="utf-8"))
            (work / "dhaara.json").write_text(json.dumps({**plan, "soch": {"films": {}}}), encoding="utf-8")
            self.assertIn("no notes", vf.notes_page(work, out, {}, "f1")["nahi"])


if __name__ == "__main__":
    unittest.main()
