"""The chhaya of a heading and its rough storyboard (design v2, padav 2, route B; Navin, 6 December 2026, 09:26: "Chhaya ...
BIE ke engines ka pakka blueprint ... kacchi chitra-rekha (storyboard) aur har line ka ek seedha vaakya ... Hamesha
Script ki aatma"). Offline."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import chhaya_board  # noqa: E402
from bie.brain import chhaya, sawaal  # noqa: E402

GOLDEN = sawaal.NAMUNA_TAGS / "11.6.3a.json"
FILM_A = sawaal.NAMUNA_TAGS / "11.6.3c.json"


def kosh():
    return {"schema": chhaya.KOSH_SCHEMA, "heading": "11.7.2",
            "vastu_kosh": [
                {"naam": "CO₂ molecule", "asli_shakal": "ek C do O", "rang": "sleti", "hilte_hisse": "tairta",
                 "duniya": "Stroma", "scale": "anu", "asli_naap": "0.3 nm"},
                {"naam": "RuBisCO", "asli_shakal": "bada enzyme, aath jode", "rang": "hara", "hilte_hisse": "pakadta",
                 "duniya": "Stroma", "scale": "anu", "asli_naap": "10 nm"},
                {"naam": "PGA", "asli_shakal": "3 carbon molecule", "rang": "peela", "hilte_hisse": "nahi",
                 "duniya": "Stroma", "scale": "anu", "asli_naap": "0.6 nm"},
                {"naam": "Chloroplast", "asli_shakal": "hara organelle", "rang": "hara", "hilte_hisse": "nahi",
                 "duniya": "Patta", "scale": "koshika", "asli_naap": "5 µm"},
                {"naam": "Paani ki baalti", "asli_shakal": "baalti", "rang": "neela", "hilte_hisse": "nahi",
                 "duniya": "Patta", "scale": "roz", "asli_naap": "30 cm"}],
            "duniya": [{"naam": "Stroma", "scale": "anu", "jagahen": ["stroma", "RuBisCO ki jagah"],
                        "cheezon_ki_jagah": "beech mein RuBisCO", "misaal_ka_mel": "",
                        "peeche_chalti": "CO₂ stroma mein halke tairte rahein"},
                       {"naam": "Patta", "scale": "koshika", "jagahen": ["patta", "chloroplast"],
                        "cheezon_ki_jagah": "patte mein chloroplast", "misaal_ka_mel": "", "peeche_chalti": ""}]}


def part(film, rows):
    return {"schema": chhaya.LINES_SCHEMA, "film": film, "lines": rows}


ROW_TRIP = {"n": 1, "kaam": ["samjhaana"], "shape": "kram", "duniya": "Stroma", "cheezein": ["CO₂ molecule", "RuBisCO"],
            "kriya": "aana-jaana", "shabd": "aata", "raasta": "stroma → RuBisCO ki jagah", "badlaav": "",
            "dekhna": "CO₂ stroma se tair kar RuBisCO tak pahunche"}
ROW_STILL = {"n": 2, "kaam": ["naya shabd"], "shape": "ek baat", "duniya": "Patta", "cheezein": ["Chloroplast"],
             "kriya": "dikhna", "shabd": "chloroplast", "raasta": "", "badlaav": "", "dekhna": "patte ke andar <chloroplast>"}
ROW_MAKE = {"n": 1, "kaam": ["samjhaana"], "shape": "badlaav", "duniya": "Stroma", "cheezein": ["CO₂ molecule", "PGA"],
            "kriya": "judna", "shabd": "banta", "raasta": "", "badlaav": "CO₂ judkar do PGA bane",
            "dekhna": "CO₂ RuBP se jude aur do PGA bane", "naya": "6 carbon ka pal bhar ka beech wala molecule"}
TEXTS = {"h11-7-2a": ["CO₂ stroma se RuBisCO tak aata hai.", "Yeh chloroplast hai."],
         "h11-7-2b": ["Ab CO₂ judkar PGA banta hai."]}


class Heading(unittest.TestCase):
    def test_a_heading_kosh_and_its_films_lines_make_each_films_tags(self):
        parts = {"h11-7-2a": part("h11-7-2a", [ROW_TRIP, ROW_STILL]), "h11-7-2b": part("h11-7-2b", [ROW_MAKE])}
        films = chhaya.films(kosh(), parts)
        self.assertEqual(sorted(films), ["h11-7-2a", "h11-7-2b"])
        self.assertEqual(films["h11-7-2b"]["schema"], sawaal.SCHEMA)
        self.assertEqual([{k: v for k, v in x.items() if k != "id"} for x in films["h11-7-2b"]["vastu_kosh"]],
                         kosh()["vastu_kosh"])                                          # one kosh for every film
        self.assertEqual(films["h11-7-2b"]["vastu_kosh"][0]["id"], "anu.carbon-dioxide")   # and each thing's id, by code
        self.assertEqual(chhaya.check_heading(kosh(), parts, TEXTS), [])

    def test_the_kosh_is_checked_once_and_each_films_lines_with_its_name(self):
        bad = kosh()
        bad["vastu_kosh"][0]["rang"] = ""
        rows = [dict(ROW_TRIP, kriya="udna"), ROW_STILL]
        problems = chhaya.check_heading(bad, {"h11-7-2a": part("h11-7-2a", rows)}, TEXTS)
        self.assertEqual(sum("CO₂ molecule: rang empty" in p for p in problems), 1)
        self.assertIn("h11-7-2a line 1: kriya 'udna' is not in the list", problems)
        self.assertIn("h11-7-2b: its lines file was not written", problems)


class Jaan(unittest.TestCase):
    def test_the_life_meter_of_the_golden_and_of_film_a(self):
        g = chhaya.golden_jaan()
        self.assertEqual((g["lines"], g["happening"], g["worlds_flowing"], g["asks_by_action"]), (48, 29, 4, 2))
        a = chhaya.jaan(json.loads(FILM_A.read_text(encoding="utf-8")))
        self.assertEqual((a["lines"], a["happening"]), (45, 26))

    def test_a_line_happens_when_something_goes_changes_or_acts(self):
        self.assertTrue(chhaya.happening(ROW_TRIP))
        self.assertTrue(chhaya.happening(ROW_MAKE))
        self.assertFalse(chhaya.happening(ROW_STILL))
        self.assertTrue(chhaya.happening(dict(ROW_STILL, kriya="ghoomna")))
        j = chhaya.jaan([chhaya.films(kosh(), {"a": part("a", [ROW_TRIP, ROW_STILL, ROW_MAKE])})["a"]])
        self.assertEqual((j["lines"], j["happening"], j["still"], j["trips"], j["changes"], j["naye"]), (3, 2, 1, 1, 1, 1))
        self.assertEqual((j["worlds"], j["worlds_flowing"]), (2, 1))


class Almaari(unittest.TestCase):
    def test_what_bie_already_draws_and_what_is_new(self):
        shelf = {s["naam"]: s for s in chhaya.almaari(kosh())}
        self.assertEqual((shelf["CO₂ molecule"]["kind"], shelf["CO₂ molecule"]["id"]), ("code", "CO2"))
        self.assertEqual((shelf["PGA"]["kind"], shelf["PGA"]["id"]), ("code", "3-PGA"))
        self.assertEqual(shelf["RuBisCO"]["kind"], "naya")
        self.assertEqual((shelf["Chloroplast"]["kind"], shelf["Chloroplast"]["id"]), ("picture", "v2-chloroplast"))
        self.assertIn("D8", shelf["Chloroplast"]["where"])                  # a painted picture is to learn from
        self.assertEqual(shelf["Paani ki baalti"]["kind"], "naya")          # not the water molecule at roz scale

    def test_the_golden_names_meet_the_kit(self):
        shelf = {s["naam"]: s["id"] for s in chhaya.almaari(json.loads(GOLDEN.read_text(encoding="utf-8")))}
        self.assertEqual((shelf["ATP"], shelf["H⁺"], shelf["Pᵢ"], shelf["ATP synthase"]), ("ATP", "H+", "Pi", "v2-atp"))

    def test_the_new_saanche_the_lines_asked_for(self):
        films = chhaya.films(kosh(), {"h11-7-2b": part("h11-7-2b", [ROW_MAKE])})
        self.assertEqual([(x["film"], x["n"]) for x in chhaya.naye(films)], [("h11-7-2b", 1)])


class Board(unittest.TestCase):
    def bundle(self):
        parts = {"h11-7-2a": part("h11-7-2a", [ROW_TRIP, ROW_STILL]), "h11-7-2b": part("h11-7-2b", [ROW_MAKE])}
        films = chhaya.films(kosh(), parts)
        return {"schema": "bie.chhaya/1", "heading": "11.7.2", "title": "The Calvin Cycle",
                "films": {f: {"title": "The Calvin Cycle", "lines": TEXTS[f], "tags": films[f]} for f in films},
                "problems": []}

    def test_one_frame_per_line_with_its_plain_sentence(self):
        page = chhaya_board.page(self.bundle(), {"minutes": 2.0, "usage": {"input_tokens": 1000, "output_tokens": 500}})
        self.assertEqual(page.count('<article class="cell"'), 3)
        self.assertEqual(page.count("<svg viewBox"), 3)
        self.assertIn("CO₂ stroma se tair kar RuBisCO tak pahunche", page)
        self.assertIn("patte ke andar &lt;chloroplast&gt;", page)            # the writer's words are text, not markup
        self.assertNotIn("<chloroplast>", page)
        self.assertIn("Naya saancha chahiye: 6 carbon", page)
        self.assertEqual(page.count('data-still="1"'), 1)
        self.assertIn("<title>Chhaya 11.7.2</title>", page)

    def test_a_route_moves_its_thing_and_a_world_keeps_its_flow(self):
        things = {t["naam"]: t for t in kosh()["vastu_kosh"]}
        worlds = {w["naam"]: w for w in kosh()["duniya"]}
        trip = chhaya_board.frame(ROW_TRIP, worlds["Stroma"], things, "t1")
        self.assertIn("animateMotion", trip)
        self.assertIn("RuBisCO ki ja", trip)
        self.assertIn("translate(270 98) scale(.9)", trip)                 # RuBisCO stands where the route ends
        self.assertEqual(trip.count('stroke="#3d9bff"'), 1)                  # the world's background flow
        still = chhaya_board.frame(ROW_STILL, worlds["Patta"], things, "t2")
        self.assertNotIn("animateMotion", still)
        make = chhaya_board.frame(ROW_MAKE, worlds["Stroma"], things, "t3")
        self.assertIn("CO₂ judkar do PGA bane", make)
        ids = re.findall(r'id="([^"]+)"', trip + still + make)
        self.assertEqual(len(ids), len(set(ids)))                            # ids never clash on one page

    def test_the_cost_sits_at_the_top_with_the_time_and_tokens_of_one_line(self):
        page = chhaya_board.page(self.bundle(), {"minutes": 3.0, "usage": {"input_tokens": 30000, "output_tokens": 600}},
                                 {"label": "11.6.3a Opus (purana tareeka)", "minutes": 11.8, "input": 747149,
                                  "output": 76514, "lines": 48})
        self.assertLess(page.index("Samay aur token"), page.index('<article class="cell"'))   # read before the frames
        self.assertIn("<td>Yeh chhaya</td><td>3</td><td>3.0 min</td><td>60.0 s</td>", page)
        self.assertIn("<td>14.8 s</td>", page)                                                # 11.8 min over 48 lines
        self.assertIn("<td>10.0 + 0.20 hazaar</td>", page)

    def test_four_things_in_a_row_keep_their_labels_apart(self):
        things = {n: {"naam": n, "asli_shakal": "gola", "rang": "hara"} for n in
                  ("RuBP", "CO₂", "Carbon moti", "Chhe carbon ka molecule")}
        row = dict(ROW_STILL, cheezein=list(things), kriya="judna")
        svg = chhaya_board.frame(row, {"naam": "Stroma", "scale": "anu"}, things, "t9")
        ys = set(re.findall(r'<text x="\d+" y="(12[0-9]|14[0-9])"', svg))
        self.assertEqual(ys, {"124", "140"})                                                  # two label rows
        self.assertIn("Chhe carbon ka…", svg)                                                # each label has two gaps of room

    def test_the_passed_examples_draw_whole(self):
        for path in (GOLDEN, FILM_A):
            tags = json.loads(path.read_text(encoding="utf-8"))
            texts = [row.get("says", "") for row in sorted(tags["lines"], key=lambda r: r["n"])]
            page = chhaya_board.page({"heading": path.stem, "films": {"f": {"lines": texts, "tags": tags}}})
            self.assertEqual(page.count('<article class="cell"'), len(tags["lines"]))


if __name__ == "__main__":
    unittest.main()
