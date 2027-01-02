"""A heading's pictures, ordered once for all its films (bie/brain/chitra_suchi.py): gathered over the films, asked for once, drawn and placed in the step that draws the games' pictures. The writer, the painter and the eyes are plain
objects here; the worlds are a mill and a kitchen, of no chapter."""
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)
import vm_claude_tags  # noqa: E402
import vm_khel_tasveer as vk  # noqa: E402
from bie.brain import chitra_suchi as cs  # noqa: E402


def form(film, rows, scales=None):
    """A film's form: rows of (world, things, what happens, the way)."""
    worlds = list(dict.fromkeys(r[0] for r in rows))
    return {"schema": "bie.line-tags/1", "film": film, "vastu_kosh": [{"naam": "Paani", "asli_shakal": "running water", "rang": "clear blue"}, {"naam": "Pahiya", "asli_shakal": "a wooden mill wheel", "rang": "brown"}],
            "duniya": [{"naam": w, "scale": (scales or {}).get(w, "roz"), "jagahen": [], "misaal_ka_mel": ""} for w in worlds],
            "lines": [{"n": n, "kaam": ["dava"], "shape": "kram", "duniya": w, "cheezein": things, "kriya": kriya, "shabd": "x", "raasta": way, "badlaav": "", "dekhna": "dikhe"} for n, (w, things, kriya, way) in enumerate(rows, 1)]}


ONE = form("f1", [("Chakki", ["Paani"], "aana-jaana", "nehar → pahiya"), ("Rasoi", ["Paani"], "aana-jaana", "matka → gilaas"), ("Hisaab", ["Paani"], "ginti", "")], {"Hisaab": "abstract"})
TWO = form("f2", [("Chakki", ["Paani"], "aana-jaana", "pahiya → khet"), ("Dhaara: Gaon", ["Paani"], "aana-jaana", "a → b")])
LINES = {"f1": [{"roman": "Nehar ka paani pahiye par aata hai."}, {"roman": "Matke se gilaas mein."}, {"roman": "Teen gilaas."}], "f2": [{"roman": "Phir paani khet mein jaata hai."}, {"roman": "Gaon chala."}]}
LAMBA = "A photoreal photograph of a small village mill at soft morning light, seen from the side, the canal on the left at 15 % across and 60 % down, the wheel in the middle, the field on the right, each clearly apart and whole in view"


def order(of, bie_ke=("Paani",), **more):
    """A full answer for a world: every name of its list told where it is, but for those that BIE draws itself."""
    names = [x for x in dict.fromkeys([*want()[of]["names"], *want()[of]["parts"]]) if x not in bie_ke]
    return {"world": of, "prompt": LAMBA, "kahan": {n: "the thing in the middle" for n in names}, "bie_ke": list(bie_ke), **more}


def want():
    return cs.maang({"f1": (ONE, LINES["f1"]), "f2": (TWO, LINES["f2"])})


class TheList(unittest.TestCase):
    def test_a_world_of_two_films_is_one_picture_with_what_both_need(self):
        got = want()
        self.assertEqual(sorted(got), ["Chakki", "Rasoi"])                        # not the counting world, not the game's own
        self.assertEqual(got["Chakki"]["films"], ["f1", "f2"])
        self.assertLessEqual({"nehar", "pahiya", "khet"}, set(got["Chakki"]["names"]))
        self.assertEqual(len(got["Chakki"]["names"]), len(set(got["Chakki"]["names"])))
        self.assertEqual(got["Chakki"]["bol"], [LINES["f1"][0]["roman"], LINES["f2"][0]["roman"]])
        said = cs.poochho(got, ONE["vastu_kosh"], "Chakki", "/w", ["Pahiya (book, figure 2):", "- dhuri lies inside pahiya"])
        self.assertIn("the 2 worlds of it that need a picture", said)
        self.assertIn("- Chakki\n  holds: nehar", said)
        self.assertIn("- dhuri lies inside pahiya", said)
        self.assertNotIn("Hisaab", said)
        self.assertNotIn("WHAT THEY ARE MADE OF", cs.poochho(got, [], "Chakki", "/w"))

    def test_a_place_that_bears_the_next_worlds_name_takes_nothing_of_that_world(self):
        """The camera goes in through such a place; while it was looked for, what the next world needs was written down for the one before, and five pictures of 11.10.4 were ordered anew for it (run an1-p, 2 January 2027)."""
        got = cs.maang({"f1": (form("f1", [("Chakki", ["Paani"], "aana-jaana", "nehar → Rasoi"), ("Rasoi", ["Paani"], "aana-jaana", "matka → gilaas")], {"Chakki": "koshika", "Rasoi": "koshika"}), LINES["f1"])})
        self.assertLessEqual({"matka", "gilaas"}, set(got["Rasoi"]["names"]))
        self.assertFalse({"matka", "gilaas"} & set(got["Chakki"]["names"]))

    def test_code_knows_what_bie_draws_itself_and_asks_for_what_will_have_to_move(self):
        rows = [("Dukaan", ["Sikke"], "aana-jaana", "galla → thaili"), ("Dukaan", ["CO₂", "Sawaal ka nishaan"], "aana-jaana", "zyada wali taraf → galla"), ("Jhilli", ["ATP"], "aana-jaana", "andar → bahar")]
        shop = form("f3", rows, {"Jhilli": "anu"})
        shop["vastu_kosh"] = [{"naam": "Sikke", "scale": "roz", "asli_shakal": "a heap of coins"}]
        lines = [{"roman": "Sikke galle se thaili mein jaate hain."}, {"roman": "CO₂ andar aata hai?"}, {"roman": "ATP bahar aata hai."}]
        got = cs.maang({"f3": (shop, lines)})
        self.assertIn("Sikke", got["Dukaan"]["parts"])                              # asked for before the picture is drawn, not found missing in it
        self.assertLessEqual({"CO₂", "Sawaal ka nishaan"} & {*got["Dukaan"]["names"], *got["Dukaan"]["parts"], *got["Dukaan"]["apna"]}, set(got["Dukaan"]["apna"]))
        self.assertNotIn("CO₂", got["Dukaan"]["names"])
        old = cs.maang({"f3": (form("f3", [("Dukaan", ["Purani soch"], "tootna", "")]), lines[:1])})["Dukaan"]      # what people think is a cloud that BIE draws and breaks: one was painted into the sky over a leaf (11.10.4)
        self.assertEqual((old["apna"], old["names"], old["parts"]), (["Purani soch"], [], []))
        self.assertIn("galla", got["Dukaan"]["names"])
        self.assertFalse(got["Jhilli"]["people"])                                   # nobody stands among molecules
        self.assertIn("BIE draws itself, never painted: ", cs.poochho(got, [], "Dukaan", "/w"))

    def test_no_gauge_is_painted_and_nothing_that_the_eye_cannot_see_there(self):
        """11.10.4 b (1 January 2027): a white dial whose needle could not move stood beside BIE's own gauge, and a round window with enzymes hung in a photograph of a flower pot."""
        rows = [("Gamla", ["Enzymes", "Patti"], "ghoomna", ""), ("Gamla", ["Paani ka meter"], "bharna-khaali", ""), ("Cell", ["Enzymes"], "dikhna", "")]
        pot = form("f5", rows, {"Cell": "koshika"})
        pot["vastu_kosh"] = [{"naam": "Enzymes", "scale": "koshika", "asli_shakal": "orange proteins"}, {"naam": "Patti", "scale": "roz", "asli_shakal": "a leaf"}, {"naam": "Paani ka meter", "scale": "roz", "asli_shakal": "a dial"}]
        got = cs.maang({"f5": (pot, [{"roman": "Patti ke enzymes dheeme."}, {"roman": "Paani ka meter neeche."}, {"roman": "Cell mein enzymes."}])})
        self.assertFalse({"Enzymes", "Paani ka meter"} & {*got["Gamla"]["names"], *got["Gamla"]["parts"]})
        self.assertNotIn("Enzymes", got["Cell"]["apna"])
        want_ = {"Gamla": {**got["Gamla"], "names": ["Patti"], "parts": []}}
        ask = lambda more: cs.parkho({"pictures": [{"world": "Gamla", "prompt": "Photoreal photograph, 16:9, a clay pot on a window sill in soft light, its leaves hanging, one leaf on the right at 70 % across and 40 % down. " + more, "kahan": {"Patti": "one leaf, 70 % across, 40 % down"}, "bie_ke": []}]}, want_)[1]
        self.assertEqual(ask("No text, labels, gauges or insets. A detective's brass magnifier and a stopwatch with a white dial lie beside it."), [])
        for more in ("In the upper left a round clean cutaway magnification disc shows a cell.", "In the corner stands a round white dial meter.", "An inset shows the cell."):
            self.assertTrue(any("one place in one view" in x for x in ask(more)), more)

    def test_a_thing_with_a_world_of_its_own_is_painted_where_it_stands_too(self):
        # 11.2 (1 January 2027): "Bell jar" was a close look of its own, and so the bell jars on Ingenhousz's table were "another world" and not in the order for it
        rows = [("Ghada", ["Paani"], "aana-jaana", "muh → tala"), ("Rasoi", ["Ghada", "Paani"], "aana-jaana", "mez → khidki"), ("Khet", ["Paani"], "aana-jaana", "nehar → mitti")]
        pot = form("f4", rows)
        pot["vastu_kosh"] = [{"naam": "Ghada", "scale": "roz", "asli_shakal": "a clay pot"}, {"naam": "Paani", "scale": "roz", "asli_shakal": "water"}]
        got = cs.maang({"f4": (pot, [{"roman": "Ghade ke muh se paani tale mein."}, {"roman": "Mez se khidki tak ghada."}, {"roman": "Nehar ka paani."}])})
        self.assertIn("Ghada", [*got["Rasoi"]["names"], *got["Rasoi"]["parts"]])
        self.assertNotIn("Ghada", got["Rasoi"]["apna"])
        self.assertNotIn("Ghada", [*got["Khet"]["names"], *got["Khet"]["parts"]])

    def test_the_moments_say_what_is_carried_and_where_to(self):
        # 11.1 (1 January 2027): one thing was taken away at a time, and no picture had it as a part of its own; "kaagaz ki sataah" and "poori patti" were in the moments and in no order
        shop = form("f5", [("Mez", ["Dhakkan"], "khulna-band", ""), ("Mez", ["Kisaan"], "aana-jaana", ""), ("Mez", ["Paani"], "aana-jaana", "")])
        shop["vastu_kosh"] = [{"naam": "Dhakkan", "scale": "roz", "asli_shakal": "an iron lid"}, {"naam": "Kisaan", "scale": "roz", "asli_shakal": "a farmer in a turban"}, {"naam": "Paani", "scale": "roz", "asli_shakal": "water"}]
        pal = {"f5": {"1": [{"cheez": "Dhakkan", "kriya": "mitna", "dikhe": "dhakkan hat jaaye"}], "2": [{"cheez": "Kisaan", "kriya": "aana-jaana", "dikhe": "kisaan khet tak jaaye", "tak": "kuen ki mundher"}],
                      "3": [{"cheez": "Paani", "kriya": "aana-jaana", "dikhe": "paani nali mein chadhe", "se": "nali ka tala", "tak": "aadhi nali"}]}}
        got = cs.maang({"f5": (shop, [{"roman": "Dhakkan hatao."}, {"roman": "Kisaan aaya."}, {"roman": "Paani chadha."}])}, pal)["Mez"]
        self.assertIn("Dhakkan", got["parts"])
        self.assertNotIn("Kisaan", got["parts"])                                      # nobody is cut out and slid over a picture
        self.assertNotIn("Paani", got["parts"])                                       # BIE draws it
        self.assertLessEqual({"kuen ki mundher", "nali ka tala"}, set(got["names"]))
        self.assertNotIn("aadhi nali", got["names"])                                  # a level, and no place
        self.assertTrue(cs.khud("Cork", "cork nali ke munh par baith jaaye") and not cs.khud("Jad", "mitti ka paani jad mein chadhe"))

    def test_the_answer_is_read_against_the_list(self):
        got = want()
        out, bad = cs.parkho({"pictures": [order("Chakki", world="chakki"), order("Rasoi", prompt="a kitchen"), {"world": "Jungle", "prompt": LAMBA}, order("Chakki")]}, got)
        self.assertEqual([p["id"] for p in out["pictures"]], ["ghar-chakki"])
        self.assertEqual(out["pictures"][0]["films"], ["f1", "f2"])
        self.assertEqual(sorted(b.split(":")[0] for b in bad), ["Chakki", "Jungle", "Rasoi"])
        out, bad = cs.parkho({"pictures": [order("Chakki"), {"world": "Rasoi", "nahi": "only a sum"}]}, got)
        self.assertEqual((bad, out["nahi"]), ([], {"Rasoi": "only a sum"}))
        self.assertEqual(cs.parkho("nothing", got)[1], ["Chakki: not ordered", "Rasoi: not ordered"])

    def test_each_name_is_in_the_picture_or_bies_own(self):
        # the lists of 11.7.2 held "more", "less", a question mark and every small molecule beside what a picture can hold (31 December 2026)
        got = {"Chakki": want()["Chakki"]}
        out, bad = cs.parkho({"pictures": [order("Chakki")]}, got)
        picture = out["pictures"][0]
        self.assertEqual((bad, picture["bie_ke"]), ([], ["Paani"]))
        self.assertNotIn("Paani", picture["need"]["names"])
        self.assertEqual(picture["need"]["kahan"]["nehar"], "the thing in the middle")
        self.assertIn("acts, so it is painted", " ".join(cs.parkho({"pictures": [order("Chakki", bie_ke=("pahiya",))]}, {"Chakki": {**got["Chakki"], "parts": ["pahiya"]}})[1]))
        out, bad = cs.parkho({"pictures": [order("Chakki", kahan={"nehar": "the canal"})]}, got)
        self.assertIn("in neither of its two lists: pahiya", bad[0])
        out, bad = cs.parkho({"pictures": [order("Chakki", kahan={})]}, got)
        self.assertEqual(out["pictures"], [])                                       # a picture of nothing that the lines speak of

    def test_nothing_that_is_named_lies_under_the_subtitles(self):
        got = {"Chakki": want()["Chakki"]}
        names = order("Chakki")["kahan"]
        bad = lambda where: cs.parkho({"pictures": [order("Chakki", kahan={**names, "nehar": where})]}, got)[1]
        self.assertIn("nehar: lower than 76 % down", " ".join(bad("a canal, 40 % across, 83 % down")))
        self.assertEqual(bad("a canal, 40 % across, 72 % down"), [])
        self.assertEqual(bad("a canal, 80 % across"), [])
        self.assertEqual(cs.upar_rakho({"aaloo": [68.0, 83.0], "patti": [50.0, 20.0], "sadak": [[80, 95], [80, 60]]}), {"aaloo": [68.0, 76.0], "patti": [50.0, 20.0], "sadak": [[80, 95], [80, 60]]})      # one that was drawn before this rule

    def test_two_worlds_never_share_a_picture_name(self):
        self.assertEqual(cs.pid("CO₂ ki dukaan"), "ghar-co2-ki-dukaan")
        self.assertEqual(cs.pid("CO2 ki dukaan", {"ghar-co2-ki-dukaan"}), "ghar-co2-ki-dukaan-b")
        self.assertEqual(cs.pid("चक्की"), "ghar-chitra")

    def test_a_film_takes_only_a_picture_that_holds_all_it_names(self):
        suchi = {"pictures": [{"id": "ghar-chakki", "world": "Chakki", "prompt": "p"}, {"id": "ghar-rasoi", "world": "Rasoi", "prompt": "q"}]}
        maps = {"worlds": {"Chakki": {"picture": "ghar-chakki", "at": {"Nehar": [1, 2], "pahiya": [3, 4]}}}}
        shots = [{"id": "S1", "world": "Chakki", "same_as": ""}, {"id": "S2", "world": "Rasoi", "same_as": ""}, {"id": "S3", "world": "Chakki", "same_as": "S1"}]
        got = cs.film_ke(suchi, maps, shots, {"Chakki": {"names": ["nehar"]}, "Rasoi": {"names": []}, "Jungle": {"names": []}})
        self.assertEqual((got["shots"], sorted(got["worlds"])), ({"S1": "ghar-chakki"}, ["Chakki"]))
        self.assertIn("not drawn", got["baaki"]["Rasoi"])
        self.assertIn("not ordered", got["baaki"]["Jungle"])
        got = cs.film_ke(suchi, maps, shots, {"Chakki": {"names": ["nehar", "khet"]}})
        self.assertEqual((got["pictures"], got["shots"]), ([], {}))
        suchi["pictures"][0]["bie_ke"] = ["khet"]                                   # a name that BIE draws itself is no reason
        self.assertEqual(cs.film_ke(suchi, maps, shots, {"Chakki": {"names": ["nehar", "khet"]}})["baaki"], {})
        suchi["pictures"][0]["bie_ke"] = []
        got = cs.film_ke(suchi, maps, shots, {"Chakki": {"names": ["nehar", "khet"]}})
        self.assertIn("khet", got["baaki"]["Chakki"])                              # its script was changed after the pictures: asked for afresh


class NobodyIsAskedForAPlainGround(unittest.TestCase):
    """Two of the twenty-one worlds of 11.7.2 hold only what BIE draws (beads that are counted, one molecule's atoms): the order said so, and the film's maker would have been asked for a picture of them all the same (31 December 2026)."""
    TOKRI = {"naam": "Goliyon ki ginti", "scale": "roz", "jagahen": ["laal dabba", "peela dabba", "upar ki tokri", "teesri goli"], "cheezon_ki_jagah": "Baayein laal dabba, daayein neeche peela dabba; upar se tokri jhuke."}

    def test_the_places_are_where_the_form_says_they_lie(self):
        at = cs.zameen(self.TOKRI, {"names": ["Goli"], "parts": []})["at"]
        self.assertLess(at["laal dabba"][0], 30)
        self.assertGreater(at["peela dabba"][0], 70)
        self.assertGreater(at["peela dabba"][1], 60)
        self.assertLess(at["upar ki tokri"][1], 35)
        self.assertEqual(at["Goli"], at["teesri goli"])                              # what a place is called by stands in it
        self.assertEqual(len({tuple(at[n]) for n in self.TOKRI["jagahen"]}), 4)       # a place that is not told of takes a free seat
        self.assertTrue(all(5 < x < 95 and 10 < y < 85 for x, y in at.values()))

    def test_a_row_is_a_row(self):
        at = cs.zameen({"jagahen": ["pehla dibba", "doosra dibba", "teesra dibba"], "cheezon_ki_jagah": "Dibbe baayein se daayein, ek line mein."}, {})["at"]
        self.assertEqual([y for _, y in at.values()], [50.0] * 3)
        self.assertEqual(sorted(x for x, _ in at.values()), [x for x, _ in at.values()])
        self.assertLessEqual(len(cs.zameen({}, {"names": [f"cheez {i}" for i in range(40)]})["at"]), len(cs.SEATS))

    def test_it_is_made_by_code_and_only_where_the_order_said_so(self):
        suchi, shots = {"pictures": [], "nahi": {"goliyon ki ginti": "only counted"}}, [{"id": "S1", "world": "Goliyon ki ginti"}, {"id": "S2", "world": "Mela"}]
        wants = {"Goliyon ki ginti": {"names": ["Goli"], "parts": []}, "Mela": {"names": [], "parts": []}}
        got = cs.film_ke(suchi, {}, shots, wants, [self.TOKRI, {"naam": "Mela"}])
        self.assertEqual((list(got["worlds"]), got["shots"]), (["Goliyon ki ginti"], {"S1": "ghar-goliyon-ki-ginti"}))
        self.assertTrue(got["pictures"][0]["kori"])
        self.assertIn("not ordered", got["baaki"]["Mela"])
        self.assertIn("Goliyon ki ginti", cs.film_ke(suchi, {}, shots, wants)["baaki"])      # nobody knows how it lies: asked for as before

    def test_a_line_of_the_living_worlds_place_stands_on_its_picture(self):
        suchi = {"pictures": [{"id": "ghar-mandi", "world": "Mandi", "prompt": "p"}]}
        maps, shots = {"worlds": {"Mandi": {"picture": "ghar-mandi", "at": {"godaam": [1, 2], "ghoda": [5, 5]}}}}, [{"id": "S1", "world": "Mandi"}]
        zinda = [{"id": "dhaara-1", "ghar": "Mandi", "world": {"at": {"Godaam": [20, 30]}}}]
        got = cs.film_ke(suchi, maps, shots, {"Mandi": {"names": ["godaam", "Sawaal ka nishaan", "Mela"]}}, [{"naam": "Mela"}], zinda)      # another world's name is no thing of this one
        self.assertEqual((got["pictures"][0]["se"], got["worlds"]["Mandi"]["at"], got["shots"]), ("dhaara-1", {"Godaam": [20, 30]}, {"S1": "ghar-mandi-b"}))
        got = cs.film_ke(suchi, maps, shots, {"Mandi": {"names": ["godaam", "ghoda"]}}, [], zinda)
        self.assertEqual(got["shots"], {"S1": "ghar-mandi"})                         # it names what the living world does not hold: the ordered one

    def test_the_film_stage_writes_both_pictures_and_asks_for_nothing(self):
        import io, json, sys, tempfile
        from pathlib import Path
        from unittest import mock
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("no Pillow here")
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
        import vm_claude_film, vm_studio
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "pictures").mkdir()
            Image.new("RGB", (16, 9), (10, 90, 10)).save(work / "pictures" / "dhaara-1.png")
            put = lambda name, x: (work / name).write_text(json.dumps(x), encoding="utf-8")
            put("shots.json", [{"id": "S1", "world": "Goliyon ki ginti"}, {"id": "S2", "world": "Mandi"}, {"id": "S3", "world": "Mela"}])
            put("needs.json", {"Goliyon ki ginti": {"names": ["Goli"]}, "Mandi": {"names": ["Godaam"]}, "Mela": {"names": ["x"]}})
            put("chhaya.json", {"duniya": [self.TOKRI]})
            put("zinda.json", [{"id": "dhaara-1", "ghar": "Mandi", "world": {"at": {"Godaam": [20, 30]}}}, {"id": "dhaara-2", "ghar": "Mela", "world": {"at": {"x": [1, 1]}}}])
            run = {"chitra.json": {"pictures": [{"id": "ghar-x", "world": "X", "prompt": "p"}], "nahi": {"Goliyon ki ginti": "only counted"}}, "chitra-maps.json": {"worlds": {"X": {"picture": "ghar-x", "at": {}}}}}
            blue = io.BytesIO()
            Image.new("RGB", (16, 9), (10, 10, 90)).save(blue, "PNG")

            def read(source, name):                                                 # the second living world has no shot in this film: its picture lies in the run
                if name != "pictures/dhaara-2.jpg":
                    raise FileNotFoundError(name)
                return blue.getvalue()
            with mock.patch.object(vm_studio, "maybe_json", lambda source, name: run.get(name)), mock.patch.object(vm_studio, "read_bytes", read):
                self.assertEqual(vm_claude_film.heading_pictures(work, "a-run"), {"worlds": 3, "baaki": {}})
            seen = {}
            for name in ("mandi", "mela", "goliyon-ki-ginti"):
                with Image.open(work / "pictures" / f"ghar-{name}.png") as im:
                    seen[name] = (im.size, im.getpixel((3, 3)))
            self.assertEqual((seen["mandi"][1], seen["mela"][1], seen["goliyon-ki-ginti"][0]), ((10, 90, 10), (10, 10, 90), (1600, 900)))
            self.assertEqual(json.loads((work / "chitra-film.json").read_text(encoding="utf-8"))["shots"], {"S1": "ghar-goliyon-ki-ginti", "S2": "ghar-mandi", "S3": "ghar-mela"})

class AKitThingStandsOnPlainGround(unittest.TestCase):
    def test_a_road_from_a_molecule_the_picture_does_not_paint_has_its_start(self):
        from bie.brain.chhaya_film import Writer
        shadow = form("f4", [("Jhilli", ["NADPH", "Electron"], "aana-jaana", "NADPH → sira")], {"Jhilli": "anu"})
        maps = lambda clear: {"worlds": {"Jhilli": {"picture": "p", "type": "cutaway", "at": {"sira": [70, 40]}, "clear": clear}}}
        said = [{"roman": "NADPH apna electron sire ko deta hai."}]
        kept = maps([[10, 70], [71, 42], [50, 30], [60, 95]])
        w = Writer(shadow, kept, said)
        w.shots()
        self.assertEqual(w.worlds["jhilli"]["at"]["NADPH"], [50, 30])                # near the other end; not on it, not under the subtitle
        self.assertEqual(w.gaps, [])
        self.assertEqual(kept, maps([[10, 70], [71, 42], [50, 30], [60, 95]]))       # the map that was given stays as it was
        w = Writer(shadow, maps([]), said)
        w.shots()
        self.assertIn("has no place 'NADPH'", " ".join(w.gaps))


class TheWriterIsAskedOnce(unittest.TestCase):
    def ask(self, answers):
        self.told = []

        def ask(task, sitting):
            self.told.append((task, sitting))
            (self.work / "chitra.json").write_text(json.dumps(answers.pop(0)), encoding="utf-8")
            return "one", {}
        return ask

    def go(self, answers, before=None):
        with tempfile.TemporaryDirectory() as tmp:
            self.work = Path(tmp)
            (self.work / "banavat.json").write_text("{}", encoding="utf-8")
            questions = [{"id": k, "teacher_lines": v} for k, v in LINES.items()]
            out = vm_claude_tags.chitra_kaam(self.ask(answers), self.work, "Chakki", questions, {"f1": ONE, "f2": TWO}, {}, "", before or {})
            path = self.work / "chitra.json"
            return out, json.loads(path.read_text(encoding="utf-8")) if path.exists() else None

    def test_one_question_for_all_the_films_and_one_more_for_what_is_wrong(self):
        good = {"pictures": [order("Chakki"), order("Rasoi")]}
        out, suchi = self.go([{"pictures": good["pictures"][:1]}, good])
        self.assertEqual((out["worlds"], out["asked"], out["calls"], out["pictures"]), (2, 2, 2, 2))
        self.assertIn("Rasoi: not ordered", self.told[1][0])
        self.assertEqual(self.told[1][1], "one")                                    # in the same sitting
        self.assertNotIn("baaki", out)
        # the same form again: nothing new to order, nobody is asked
        out, again = self.go([], before=suchi)
        self.assertEqual((out["calls"], out["kept"], again["pictures"]), (0, 2, suchi["pictures"]))
        # an order of before in which something that will have to move was left out of the picture: that one is ordered again, and only that one
        old = json.loads(json.dumps(suchi))
        shop = next(p for p in old["pictures"] if p["world"] == "Chakki")
        acts = want()["Chakki"]["parts"] or want()["Chakki"]["names"][:1]
        for key in ("names", "parts"):
            shop["need"][key] = [x for x in shop["need"][key] if x not in acts]
        out, again = self.go([{"pictures": [order("Chakki")]}], before=old)
        self.assertEqual((out["calls"], out["kept"], out["asked"], sorted(p["world"] for p in again["pictures"])), (1, 1, 1, ["Chakki", "Rasoi"]))

    def test_a_picture_that_holds_what_bie_moves_itself_now_is_ordered_again(self):
        """31 December 2026: the shop of 11.7.2 was kept with three heaps of coins painted in it, after code had learnt to lay and move those coins itself: they would have lain there twice."""
        painted = {"pictures": [order("Chakki"), order("Rasoi")]}
        _, suchi = self.go([painted])
        thing = next(p for p in suchi["pictures"] if p["world"] == "Chakki")["need"]["names"][0]
        now = {k: dict(v, names=[n for n in v["names"] if n != thing], parts=[], apna=[*v["apna"], thing]) if k == "Chakki" else v for k, v in want().items()}
        with mock.patch.object(cs, "maang", return_value=now):
            out, again = self.go([{"pictures": [order("Chakki", bie_ke=("Paani", thing))]}], before=suchi)
        self.assertEqual((out["asked"], out["kept"], out["calls"]), (1, 1, 1))
        self.assertNotIn(thing, next(p for p in again["pictures"] if p["world"] == "Chakki")["need"]["names"])

    def test_the_name_of_a_living_world_is_no_thing_to_paint(self):
        # "Stroma ka chakkar" was to be drawn again with "Dhaara: Glucose ka hisaab" in it: a world of BIE's own, into which a thing goes
        one = form("f1", [("Chakki", ["Paani"], "aana-jaana", "nehar → Dhaara: Gaon"), ("Chakki", ["Pahiya"], "ghoomna", "")])
        got = cs.maang({"f1": (one, LINES["f1"])})
        self.assertNotIn("Dhaara: Gaon", [*got["Chakki"]["names"], *got["Chakki"]["parts"]])

    def test_what_was_told_to_be_no_picture_is_not_asked_again(self):
        """31 December 2026: with one shop to be ordered again, two worlds of 11.7.2 that BIE draws whole (beads that are counted) would have been asked about a second time."""
        said = {"pictures": [order("Chakki")], "nahi": {"Rasoi": "beads that are counted"}}
        with mock.patch.object(cs, "maang", return_value={k: dict(v, parts=[] if k == "Rasoi" else v["parts"]) for k, v in want().items()}):
            first, suchi = self.go([{"pictures": [order("Chakki"), {"world": "Rasoi", "nahi": "beads that are counted"}]}])
            self.assertEqual((first["asked"], suchi["nahi"]), (2, said["nahi"]))
            out, again = self.go([], before=suchi)
        self.assertEqual((out["calls"], out["asked"], out["nahi"], again["nahi"]), (0, 0, said["nahi"], said["nahi"]))
        with mock.patch.object(cs, "maang", return_value={k: dict(v, parts=["matka"] if k == "Rasoi" else v["parts"]) for k, v in want().items()}):      # now a thing of it has to be cut out and moved
            out, _ = self.go([{"pictures": [dict(order("Rasoi"), kahan={**order("Rasoi")["kahan"], "matka": "the pot in the middle"})]}], before=suchi)
        self.assertEqual((out["asked"], out["kept"]), (1, 1))

    def test_what_is_still_wrong_is_told_and_the_rest_stands(self):
        half = {"pictures": [order("Chakki")]}
        out, suchi = self.go([half, half])
        self.assertEqual(([p["world"] for p in suchi["pictures"]], out["baaki"]), (["Chakki"], ["Rasoi: not ordered"]))


class Painter:
    """Draws plain grounds, and sees every name but those of ``blind`` (the first time only)."""
    def __init__(self, blind=()):
        self.blind, self.orders, self.asked = list(blind), [], 0

    def generate_image(self, prompt, target, reference=None):
        self.orders.append(prompt)
        Image.new("RGB", (320, 180), (190, 180, 160)).save(target)

    def chat(self, *, model, messages, schema=None):
        self.asked += 1
        said = messages[0]["content"][0]["text"]
        names = [x[2:] for x in said.splitlines() if x.startswith("- ")]
        cut = [p for p in said.split("cut out and moved: ")[1].split(". view:")[0].split(", ") if not p.startswith("none")]
        gone = self.blind.pop(0) if self.blind and any(n.startswith(self.blind[0]) for n in names) else "nobody"      # two pictures are in hand at once
        return {"content": json.dumps({"kind": "photo", "places": [{"name": n, "seen": not n.startswith(gone), "ordered": True, "points": [{"x": 10 + 7 * k, "y": 50}]} for k, n in enumerate(names)],
                                       "parts": [{"name": p, "seen": True, "ordered": True, "view": "front", "looks": "a thing", "box": [40, 40, 60, 60], "inside": [{"x": x, "y": 50} for x in (45, 50, 55)], "outside": [{"x": 38, "y": 50}]} for p in cut], "people": [], "levels": [], "flow": [],
                                       "clear": [{"x": 50, "y": 10}], "wrong": ""})}


class DrawnOnce(unittest.TestCase):
    def test_drawn_and_placed_once_the_wrong_one_again_and_the_good_one_kept(self):
        suchi, bad = cs.parkho({"pictures": [order("Chakki"), order("Rasoi")]}, want())
        self.assertEqual(bad, [])
        with tempfile.TemporaryDirectory() as tmp:
            run, out, more = (Path(tmp) / x for x in ("run", "out", "more"))
            for f in (run, out, more):
                f.mkdir()
            (run / "chitra.json").write_text(json.dumps(suchi), encoding="utf-8")
            painter, summary = Painter(["pahiya"]), {}
            vk.run(types.SimpleNamespace(from_run=str(run), course=""), painter, "m", out, summary)          # no game wants a picture: the films' do
            self.assertEqual((summary["status"], summary["chitra"]["drawn"], summary["chitra"]["baaki"]), ("ok", 3, {}))
            self.assertEqual(sum("COULD NOT BE USED: pahiya: not found" in o for o in painter.orders), 1)
            maps = json.loads((out / "chitra-maps.json").read_text(encoding="utf-8"))["worlds"]
            self.assertEqual(list(maps), ["Chakki", "Rasoi"])                                            # in the order they were asked for
            self.assertEqual(maps["Chakki"]["picture"], "ghar-chakki")
            self.assertEqual(sorted(p.name for p in (out / "chitra").iterdir()), ["ghar-chakki.jpg", "ghar-rasoi.jpg"])
            painter, summary = Painter(), {}
            vk.run(types.SimpleNamespace(from_run=str(out), course=""), painter, "m", more, summary)         # the next run of this step, from that one
            self.assertEqual((summary["chitra"]["kept"], painter.orders, painter.asked), (2, [], 0))
            self.assertTrue((more / "chitra" / "ghar-rasoi.jpg").exists())
            anew = json.loads((more / "chitra.json").read_text(encoding="utf-8")) if (more / "chitra.json").exists() else json.loads(json.dumps(suchi))
            anew["pictures"][0]["prompt"] += " A second wheel leans on the wall."
            (more / "chitra.json").write_text(json.dumps(anew), encoding="utf-8")
            painter, summary, last = Painter(), {}, Path(tmp) / "last"
            last.mkdir()
            vk.run(types.SimpleNamespace(from_run=str(more), course=""), painter, "m", last, summary)        # one is ordered anew: it alone is drawn anew
            self.assertEqual((summary["chitra"]["kept"], summary["chitra"]["drawn"]), (1, 1))

    def test_while_one_is_looked_at_the_next_is_drawn(self):
        """Job an1-c, 1 January 2027: twenty pictures took 18 minutes, each drawn after the one before it had been looked at."""
        import threading
        meet, ek_ek, pehla = threading.Barrier(2, timeout=10), threading.Lock(), threading.Lock()

        class Slow(Painter):
            def generate_image(self, prompt, target, reference=None):
                with ek_ek:                                # one drawing at a time, as the real one has it
                    super().generate_image(prompt, target, reference)
                    if len(self.orders) == 2:
                        meet.wait()                        # the second is drawn while the first is still looked at, or nobody comes here

            def chat(self, *, model, messages, schema=None):
                with pehla:
                    first, self.asked = not self.asked, self.asked + 1
                if first:
                    meet.wait()
                return super().chat(model=model, messages=messages, schema=schema)
        suchi = cs.parkho({"pictures": [order("Chakki"), order("Rasoi")]}, want())[0]
        with tempfile.TemporaryDirectory() as tmp:
            run, out = Path(tmp) / "run", Path(tmp) / "out"
            run.mkdir()
            out.mkdir()
            (run / "chitra.json").write_text(json.dumps(suchi), encoding="utf-8")
            summary = {}
            vk.run(types.SimpleNamespace(from_run=str(run), course=""), Slow(), "m", out, summary)
        self.assertEqual((summary["chitra"]["drawn"], summary["chitra"]["baaki"]), (2, {}))

    def test_a_picture_that_lacks_only_two_levels_is_kept_after_a_second_try(self):
        """Job an1-c: a dry field was ordered with two levels of water, which it cannot have; the picture was right and was thrown away, and the film had to order its own."""
        need = {"Rasoi": dict(want()["Rasoi"], levels=True)}
        suchi = cs.parkho({"pictures": [order("Rasoi")]}, need)[0]
        with tempfile.TemporaryDirectory() as tmp:
            run, out = Path(tmp) / "run", Path(tmp) / "out"
            run.mkdir()
            out.mkdir()
            (run / "chitra.json").write_text(json.dumps(suchi), encoding="utf-8")
            painter, summary = Painter(), {}
            vk.run(types.SimpleNamespace(from_run=str(run), course=""), painter, "m", out, summary)
            maps = json.loads((out / "chitra-maps.json").read_text(encoding="utf-8"))["worlds"]
        self.assertEqual((len(painter.orders), summary["chitra"]["baaki"], summary["chitra"]["bina"]), (2, {}, {"Rasoi": "levels: two are needed"}))
        self.assertEqual(maps["Rasoi"]["levels"], {})

    def test_a_picture_that_never_comes_right_is_left_to_the_film(self):
        suchi = cs.parkho({"pictures": [order("Rasoi")]}, {"Rasoi": want()["Rasoi"]})[0]
        with tempfile.TemporaryDirectory() as tmp:
            run, out = Path(tmp) / "run", Path(tmp) / "out"
            run.mkdir()
            out.mkdir()
            (run / "chitra.json").write_text(json.dumps(suchi), encoding="utf-8")
            summary = {}
            vk.run(types.SimpleNamespace(from_run=str(run), course=""), Painter(["matka", "matka"]), "m", out, summary)
            self.assertEqual(summary["status"], "needs_fix")
            self.assertIn("matka", summary["chitra"]["baaki"]["Rasoi"])
            self.assertEqual(json.loads((out / "chitra-maps.json").read_text(encoding="utf-8"))["worlds"], {})
            more, painter, summary = Path(tmp) / "more", Painter(), {}                    # turned down then; today's look finds it good: nothing is drawn (the kitchen of bi7-e, that stood a little to the left)
            more.mkdir()
            vk.run(types.SimpleNamespace(from_run=str(out), course=""), painter, "m", more, summary)
            self.assertEqual((summary["chitra"]["kept"], summary["chitra"]["drawn"], painter.orders), (1, 0, []))
            self.assertEqual((more / "chitra" / "ghar-rasoi.jpg").read_bytes(), (out / "chitra" / "ghar-rasoi.jpg").read_bytes())


class WhatTheHeadingHasNot(unittest.TestCase):
    """Job an1-e, 1 January 2027: one of a film's seven worlds had no picture from its heading, and the planner read BIE's skill and code for 2.09 million tokens to order it."""

    def film(self, run, orders, maps, painter, answers=(), film=ONE):
        """The film stage's part of it, on film f1: (what heading_pictures says then, what the summary says, the messages the writer got, the work folder's files)."""
        import vm_claude_film as vf
        told = []
        with tempfile.TemporaryDirectory() as tmp:
            source, work = Path(tmp) / "run", Path(tmp) / "work"
            (source / "chitra").mkdir(parents=True)
            work.mkdir()
            for p in maps:
                Image.new("RGB", (320, 180), (10, 90, 10)).save(source / "chitra" / f"{maps[p]['picture']}.jpg")
            put = lambda at, name, x: (at / name).write_text(json.dumps(x), encoding="utf-8")
            put(source, "chitra.json", {"pictures": orders})
            put(source, "chitra-maps.json", {"worlds": maps})
            put(work, "chhaya.json", film)
            put(work, "shots.json", [{"id": "S1", "world": "Chakki"}, {"id": "S2", "world": "Rasoi"}])
            put(work, "needs.json", {w: {"names": x["names"], "parts": x["parts"]} for w, x in cs.maang({"f1": (film, LINES["f1"])}).items() if w in ("Chakki", "Rasoi")})
            got, answers = vf.heading_pictures(work, str(source)), list(answers)

            def baithak(name, task, sitting, effort=""):
                told.append((name, task, sitting))
                put(work, "chitra.json", answers.pop(0))
                return "one"
            folder, said = vf.ghar_ke_baaki(work, str(source), got["baaki"], {"teacher_lines": LINES["f1"], "heading": {"title": "Chakki"}}, client=painter, model="m", baithak=baithak)
            after = vf.heading_pictures(work, str(source), folder) if folder else got
            film_of = json.loads((work / "chitra-film.json").read_text(encoding="utf-8"))
            return after, said, told, {p.name for p in (work / "pictures").iterdir()}, film_of

    def test_an_order_that_stands_is_drawn_again_and_nobody_is_asked(self):
        suchi, _ = cs.parkho({"pictures": [order("Chakki"), order("Rasoi")]}, want())
        mill = {"picture": "ghar-chakki", "type": "photo", "at": {n: [20, 40] for n in want()["Chakki"]["names"]}}
        after, said, told, files, film_of = self.film(None, suchi["pictures"], {"Chakki": mill}, Painter())
        self.assertEqual((after, told, said["orders"], said["calls"]), ({"worlds": 2, "baaki": {}}, [], 1, 0))
        self.assertEqual((files, film_of["shots"]), ({"ghar-chakki.png", "ghar-rasoi.png"}, {"S1": "ghar-chakki", "S2": "ghar-rasoi"}))

    def test_one_that_was_never_ordered_is_asked_for_in_one_short_message(self):
        mine = cs.maang({"f1": (ONE, LINES["f1"])})
        suchi, _ = cs.parkho({"pictures": [order("Chakki")]}, {"Chakki": want()["Chakki"]})
        mill = {"picture": "ghar-chakki", "type": "photo", "at": {n: [20, 40] for n in want()["Chakki"]["names"]}}
        answer = {"pictures": [dict(order("Rasoi"), kahan={n: "on the shelf" for n in mine["Rasoi"]["names"] if n != "Paani"})]}
        after, said, told, files, film_of = self.film(None, suchi["pictures"], {"Chakki": mill}, Painter(), [answer])
        self.assertEqual((after, said["calls"], len(told)), ({"worlds": 2, "baaki": {}}, 1, 1))
        self.assertIn("Open no other file", told[0][1])
        self.assertNotIn("Chakki:", told[0][1].split("THE WORLDS:")[1])
        self.assertLess(len(told[0][1]), 9000)
        self.assertEqual(film_of["worlds"]["Rasoi"]["picture"], "ghar-rasoi")

    def test_a_thing_the_old_order_did_not_know_is_ordered_anew_under_another_name(self):
        suchi, _ = cs.parkho({"pictures": [order("Chakki"), order("Rasoi")]}, want())
        mill = {"picture": "ghar-chakki", "type": "photo", "at": {n: [20, 40] for n in want()["Chakki"]["names"]}}
        kitchen = {"picture": "ghar-rasoi", "type": "photo", "at": {"matka": [20, 40]}}                       # no glass in it: the form names one now
        old = json.loads(json.dumps(suchi))
        old["pictures"][1]["bie_ke"] = []
        after, said, told, files, film_of = self.film(None, old["pictures"], {"Chakki": mill, "Rasoi": kitchen}, Painter(), [{"pictures": [order("Rasoi")]}])
        self.assertEqual((after["baaki"], len(told), film_of["worlds"]["Rasoi"]["picture"]), ({}, 1, "ghar-rasoi-b"))

    def test_what_goes_wrong_leaves_it_to_the_planner(self):
        suchi, _ = cs.parkho({"pictures": [order("Chakki")]}, {"Chakki": want()["Chakki"]})
        mill = {"picture": "ghar-chakki", "type": "photo", "at": {n: [20, 40] for n in want()["Chakki"]["names"]}}
        after, said, told, files, film_of = self.film(None, suchi["pictures"], {"Chakki": mill}, Painter(), [{"pictures": []}, {"pictures": []}])
        self.assertEqual((list(after["baaki"]), len(told)), (["Rasoi"], 2))


if __name__ == "__main__":
    unittest.main()
