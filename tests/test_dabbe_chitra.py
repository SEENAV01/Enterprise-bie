"""A small picture in each box of a board (bie/brain/dabbe_chitra.py, NIYAM TG-227; 1 January 2027). Boards, pictures and sentences are our own."""
import copy
import json
import re
import sys
import tempfile
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import vm_claude_film  # noqa: E402
import vm_claude_tags  # noqa: E402
import vm_khel_tasveer as vk  # noqa: E402

from bie.brain import dabbe_chitra as dc  # noqa: E402
from bie.brain import shaakha, soch_karo, vastu, zameen  # noqa: E402
from tests.test_saamaan import W, pal  # noqa: E402
from tests.test_shaakha import BOXES, ROWS, B, K, M, S, form  # noqa: E402

TEXTS = {"f1": [r[0] for r in ROWS]}
FORMS = {"f1": {"saamaan": {"Baarish ka board": BOXES, "Akela": BOXES[:1]}, "lines": form(ROWS)}}
HAI = {"tez baarish": "a small block of ground under heavy slanting rain, seen from the side", "sadak band": "a short piece of tarred road broken in the middle by brown flood water", "khet doobe": "a small block of a green paddy field standing under brown water"}


def patta(things, ground=(213, 222, 228), lines=False):
    """An order as an image model gives it: {place: how it is drawn}, a grain on everything."""
    import numpy as np
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (1536, 864), ground)
    d = ImageDraw.Draw(im)
    for j, draw in things.items():
        draw(d, (j % 3) * 512 + 256, (j // 3) * 432 + 216)
    if lines:
        for x in (512, 1024):
            d.line((x, 0, x, 864), fill=(170, 176, 180), width=5)
        d.line((0, 432, 1536, 432), fill=(170, 176, 180), width=5)
        d.rectangle((0, 0, 1535, 863), outline=(170, 176, 180), width=4)
    a = np.asarray(im).astype(int) + np.random.default_rng(3).integers(-3, 4, (864, 1536, 1))
    return Image.fromarray(a.clip(0, 255).astype("uint8"))


def gola(colour, r=120):
    return lambda d, x, y: d.ellipse((x - r, y - r, x + r, y + r), fill=colour)


class WhichBoxes(unittest.TestCase):
    def test_boxes_of_a_board_that_lead_to_one_another_are_asked_for_once(self):
        want = dc.kaunse({**FORMS, "f2": copy.deepcopy(FORMS["f1"])}, {**TEXTS, "f2": TEXTS["f1"]})
        self.assertEqual(list(want), ["tez baarish", "sadak band", "khet doobe", "sabzi mehngi"])
        self.assertEqual([d["film"] for d in want["khet doobe"]["dabbe"]], ["f1", "f2"])
        self.assertIn("Band sadak se aur doobe khet se, dono se sabzi kam", want["sadak band"]["bol"])
        alone = {"f1": {"saamaan": {"x": BOXES}, "lines": form([("Chaar baatein", pal("Chaar", B, seen="chaaron dabbe ek line mein"))])}}
        self.assertEqual(dc.kaunse(alone, {"f1": ["Chaar baatein"]}), {})                         # boxes that lead nowhere
        said = dc.poochho(want, "Baarish", "/w")
        self.assertIn('- Sadak band (pul dooba): ', said)
        self.assertEqual(said.count("- Sadak band"), 1)

    def test_what_is_wrong_in_the_answer_is_told(self):
        want = dc.kaunse(FORMS, TEXTS)
        rows = [{"naam": "Tez baarish", "hai": HAI["tez baarish"]}, {"naam": "Sadak band", "hai": HAI["tez baarish"]}, {"naam": "Khet doobe", "hai": "a field"}, {"naam": "Aasman", "nahi": "x"}]
        got, bad = dc.parkho({"dabbe": rows}, want)
        self.assertEqual([b.split(":")[0] for b in bad], ["Khet doobe", "Aasman", "Sadak band", "Sabzi mehngi"])
        rows = [{"naam": n, "hai": HAI[dc.norm(n)]} for n in ("Tez baarish", "Sadak band", "Khet doobe")] + [{"naam": "Sabzi mehngi", "nahi": "a price is a number"}]
        got, bad = dc.parkho({"dabbe": rows}, want)
        self.assertEqual(bad, [])
        made = dc.suchi(want, got)
        self.assertEqual([c["id"] for c in made["chitra"]], ["tez-baarish", "sadak-band", "khet-doobe"])
        self.assertEqual((made["kis"]["f1"]["Baarish ka board"][K], made["nahi"]), ("khet-doobe", {"Sabzi mehngi": "a price is a number"}))
        naya = dc.suchi(want, {**got, "khet doobe": {"hai": "a small block of a dry field with cracks in it"}}, made)
        self.assertEqual([c["id"] for c in naya["chitra"]], ["tez-baarish", "sadak-band", "khet-doobe-2"])      # another picture has another name


class SixInOneOrder(unittest.TestCase):
    def test_the_order_says_what_stands_where(self):
        ones = [{"hai": v} for v in HAI.values()]
        said = dc.hukm(ones)
        self.assertIn("- Top right: " + HAI["khet doobe"] + ".", said)
        self.assertEqual(said.count("only the plain ground, empty"), 3)
        self.assertNotEqual(dc.hukm(ones, 1), said)                                                # drawn again, on another ground
        self.assertEqual([len(p) for p in dc.patte(list(range(14)))], [6, 6, 2])

    def test_each_is_cut_alone_with_its_holes_and_its_own_white(self):
        import numpy as np

        def chhalla(d, x, y):                                                                         # a ring: the ground is seen through it
            gola((150, 40, 30))(d, x, y)
            gola((213, 222, 228), 50)(d, x, y)

        def anda(d, x, y):                                                                            # an egg: its white is not the ground's, though near it
            gola((120, 70, 30))(d, x, y)
            gola((244, 240, 228), 70)(d, x, y)
        for lines in (False, True):                                                                   # also when lines were drawn that were asked not to be there
            cut, bad = dc.kaato(patta({0: chhalla, 1: anda, 4: gola((30, 90, 40), 60)}, lines=lines), 5)
            self.assertEqual((sorted(cut), sorted(bad)), ([0, 1, 4], [2, 3]), bad)
            a = {j: np.asarray(im)[..., 3] for j, im in cut.items()}
            mid = dc.NAAP // 2
            self.assertEqual((a[0][mid, mid], a[1][mid, mid], a[0][2, 2]), (0, 255, 0))
            self.assertGreater(a[0][mid, 40], 250)
            self.assertEqual(cut[4].size, (dc.NAAP, dc.NAAP))                                         # a small one is as large as the others
            self.assertGreater((a[4] > 250).mean(), 0.7)
        self.assertLess(len(dc.webp(cut[0])), 30000)

    def test_what_cannot_be_used_says_why(self):
        beech = lambda d, x, y: d.ellipse((x + 130, y - 90, x + 390, y + 90), fill=(90, 30, 20))      # lies over the line between two places
        many = lambda d, x, y: [d.ellipse((x - 240 + 120 * (i % 4), y - 110 + 120 * (i // 4), x - 136 + 120 * (i % 4), y - 6 + 120 * (i // 4)), fill=(40, 40, 90)) for i in range(8)]
        kinara = lambda d, x, y: d.ellipse((x - 120, y - 330, x + 120, y - 90), fill=(90, 30, 20))
        _, bad = dc.kaato(patta({0: beech, 4: many, 2: kinara}), 5)
        self.assertRegex(bad[0] + bad.get(1, ""), "place beside it|nothing stands")
        self.assertRegex(bad[4], "8 separate things")
        self.assertRegex(bad[2], "cut off")
        import numpy as np
        from PIL import Image
        noise = Image.fromarray(np.random.default_rng(1).integers(0, 255, (864, 1536, 3)).astype("uint8"))
        self.assertEqual(set(dc.kaato(noise, 2)[1].values()), {"the ground is not one plain even colour"})
        self.assertGreater(dc.andhera(patta({}, ground=(20, 20, 20))), 0.9)

    def test_the_look_is_not_told_which_is_which(self):
        ones = [{"hai": v} for v in HAI.values()]

        def chat(model, messages, schema=None):
            said = messages[0]["content"][0]["text"]
            letter = {v: re.search(rf"(?m)^([A-F]): {re.escape(v)}$", said).group(1) for v in HAI.values()}
            a, b, c = HAI.values()
            self.assertNotIn("Tez baarish", said)
            return {"content": json.dumps({"places": [{"place": "top left", "letter": letter[a], "wrong": ""}, {"place": "top middle", "letter": letter[c], "wrong": ""}, {"place": "top right", "letter": "none", "wrong": "two"}]})}
        with tempfile.TemporaryDirectory() as tmp:
            at = Path(tmp) / "p.png"
            patta({0: gola((1, 2, 3))}).save(at)
            bad = dc.dekho(types.SimpleNamespace(chat=chat), "m", at, ones)
        self.assertEqual(sorted(bad), [1, 2])
        self.assertIn(HAI["khet doobe"], bad[1])


class OnTheBoard(unittest.TestCase):
    KIS = {"Baarish ka board": {B: "tez-baarish", S: "sadak-band", K: "khet-doobe"}}

    def karo(self, boxes=BOXES, rows=ROWS):
        fm = {"kiska": {}, "saamaan": {W: copy.deepcopy(boxes)}, "lines": [{"n": i, "pal": list(r[1:]), "maan": []} for i, r in enumerate(rows, 1)]}
        tags = {"duniya": [{"naam": W, "scale": "abstract"}], "lines": [{"n": i, "duniya": W} for i in range(1, len(rows) + 1)]}
        return soch_karo.likho(fm, tags, [r[0] for r in rows])["karo"]

    def test_each_has_room_for_its_picture_and_its_arrows_still_end_at_its_edge(self):
        karo = self.karo()
        plain = copy.deepcopy(karo)
        self.assertEqual(dc.lagao(karo, {W: self.KIS["Baarish ka board"]}, {"tez-baarish", "khet-doobe"}), {W: 2})      # one was not drawn: it keeps its word
        world = vastu.things(karo["duniya"][W])
        self.assertEqual({k: x["maan"].get("chitra") for k, x in world.items() if x["card"]["id"] == shaakha.DABBA}, {B: "dabba:tez-baarish", S: "", K: "dabba:khet-doobe", M: ""})
        self.assertGreater(world[B]["maan"]["unchai"], world[S]["maan"]["unchai"])
        for a, b in ((B, S), (B, K), (S, M), (K, M)):
            x, y = vastu.spot(world, f"{a} → {b}: sira")
            m, (bx, by) = world[b]["maan"], vastu.spot(world, f"{b}: beech")
            outside = max(abs(x - bx) - m["chaudai"] / 2, abs(y - by) * vastu.HIGH / 100 - m["unchai"] / 2)
            self.assertTrue(0 < outside < 2.5, (a, b, outside))
        self.assertEqual(karo["lines"], plain["lines"])                                                # what happens on the lines is as it was
        self.assertEqual(dc.lagao(copy.deepcopy(plain), {W: self.KIS["Baarish ka board"]}, set()), {})
        self.assertEqual(dc.lagao(self.karo(), {"another": {B: "x"}}, {"x"}), {})

    def test_a_box_that_is_still_a_question_shows_no_picture(self):
        card, up = vastu.cards()["naap.dabba"], {k: (lambda v: 0.0) for k in ("X", "Y", "XL", "XH", "YL", "YH", "V", "KH")}
        drawn = lambda **m: vastu.draw(card, {**vastu.defaults(card), "chitra": "dabba:x", **m}, up)
        pics = lambda g: [q for q in g if q["kind"] == "tasveer"]
        self.assertEqual(pics(drawn(naam="?")), [])
        for naam, neeche, high in (("Khet doobe", "", 10.7), ("Mitti ka purana ghada", "paani bahut thanda rakhta hai", 10.7), ("Ghada", "khaali", 19), ("Sabse lamba naam yahan hai", "aur uske neeche bhi kaafi lamba", 8)):
            g = drawn(naam=naam, neeche=neeche, chaudai=25, unchai=high)
            (box,) = pics(g)
            x, y, w, h = box["at"]
            self.assertTrue(x >= -12.5 and x + w <= 12.5 and y >= -high / 2 and y + h <= high / 2, box)
            self.assertEqual(" ".join(q["text"] for q in g if q["kind"] == "text"), f"{naam} {neeche}".strip())
            for q in g:
                if q["kind"] == "text":
                    half = vastu.lambai(q["text"]) * 0.56 * q["size"] / 2
                    self.assertTrue(q["at"][0] - half > -12.5 and q["at"][0] + half < 12.5, q)
                    self.assertTrue(-high / 2 < q["at"][1] - q["size"] * .75 and q["at"][1] < high / 2, (q, high))
                    self.assertTrue(q["at"][0] - half > x + w - .3 or q["at"][1] - q["size"] * .7 > y + h - .6, (q, box))      # beside the picture or under it
        self.assertEqual(vastu.do_pankti("Mitti ka ghada"), ["Mitti", "ka ghada"])
        self.assertEqual(vastu.do_pankti("Ghada"), ["Ghada"])

    def test_what_leads_only_from_a_ring_stands_within_it(self):
        names = [f"d{i}" for i in range(6)]
        ring = [*zip(names[:5], names[1:5]), (names[4], names[0])]
        at, wide, high = shaakha.jagah(names, [*ring, (names[2], names[5])])
        self.assertEqual((shaakha.andar(names, [*ring, (names[2], names[5])]), at[names[5]][0]), ([names[5]], 50))
        self.assertEqual({n: at[n] for n in names[:5]}, shaakha.jagah(names[:5], ring)[0])            # the ring itself is as it was
        self.assertEqual(shaakha.andar(names[:5], ring), [])
        for n in names[:5]:
            self.assertTrue(abs(at[n][0] - 50) >= (wide + shaakha.ANDAR[0]) / 2 or abs(at[n][1] - at[names[5]][1]) * vastu.HIGH / 100 >= (high + shaakha.ANDAR[1]) / 2 + 1.5, (n, at))

    def test_the_page_brings_them(self):
        karo = self.karo()
        dc.lagao(karo, {W: {B: "tez-baarish", K: "khet-doobe"}}, {"tez-baarish", "khet-doobe"})
        shot = {"shots": [{"vastu": vastu.for_player(karo["duniya"][W])}]}
        with tempfile.TemporaryDirectory() as tmp:
            at = Path(tmp) / "dabba-tez-baarish.webp"
            at.write_bytes(b"RIFF")
            got, gone = zameen.hisse(shot, {"dabba-tez-baarish": at})
        self.assertEqual((list(got), len(gone)), (["dabba:tez-baarish"], 1))
        zameen.bina(shot, got)
        self.assertEqual(sorted(x["maan"]["chitra"] for x in shot["shots"][0]["vastu"] if x["maan"].get("chitra")), ["dabba:tez-baarish"])


class TheSteps(unittest.TestCase):
    def ask(self, answers, work):
        told = []

        def ask(task, sitting=""):
            told.append(task)
            (work / "dabbe.json").write_text(json.dumps(answers.pop(0)), encoding="utf-8")
            return "s", {}
        return ask, told

    ROWS_ = [{"naam": n, "hai": HAI[dc.norm(n)]} for n in ("Tez baarish", "Sadak band", "Khet doobe")] + [{"naam": "Sabzi mehngi", "nahi": "a price"}]

    def test_asked_once_and_not_again_in_the_next_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            ask, told = self.ask([{"dabbe": self.ROWS_[:3]}, {"dabbe": self.ROWS_}], work)
            out = vm_claude_tags.dabbe_kaam(ask, work, "Baarish", FORMS, TEXTS, {})
            self.assertEqual((out["calls"], out["chitra"], out["nahi"]), (2, 3, 1))
            self.assertIn("Sabzi mehngi: nothing is said of it", told[1])
            before = json.loads((work / "dabbe.json").read_text(encoding="utf-8"))
            out = vm_claude_tags.dabbe_kaam(None, work, "Baarish", FORMS, TEXTS, before)
            self.assertEqual((out["calls"], out["asked"], json.loads((work / "dabbe.json").read_text(encoding="utf-8"))), (0, 0, before))
            self.assertEqual(vm_claude_tags.dabbe_kaam(None, work, "x", {"f1": {"saamaan": {}, "lines": []}}, TEXTS, {}), {})

    def test_drawn_once_more_when_not_recognised_kept_by_the_next_and_brought_to_the_film(self):
        colours = [(40, 70, 160), (120, 60, 30), (40, 120, 50)]

        class Painter:
            def __init__(self, galat=1):
                self.orders, self.galat = [], galat

            def generate_image(self, prompt, target, reference=None):
                self.orders.append(prompt)
                patta({j: gola(colours[j]) for j in range(3) if prompt.count("only the plain ground, empty") <= 5 - j}).save(target)

            def chat(self, *, model, messages, schema=None):
                said = messages[0]["content"][0]["text"]
                letter = {v: m.group(1) for v in HAI.values() if (m := re.search(rf"(?m)^([A-F]): {re.escape(v)}$", said))}
                self.galat -= 1
                ones = [v for v in HAI.values() if v in letter]
                return {"content": json.dumps({"places": [{"place": dc.JAGAH[j], "letter": "none" if self.galat >= 0 and j == 1 else letter[v], "wrong": ""} for j, v in enumerate(ones)]})}
        want = dc.kaunse(FORMS, TEXTS)
        suchi = dc.suchi(want, dc.parkho({"dabbe": self.ROWS_}, want)[0])
        with tempfile.TemporaryDirectory() as tmp:
            run, one, two, work = (Path(tmp) / x for x in ("run", "one", "two", "work"))
            [x.mkdir() for x in (run, one, two, work)]
            (run / "dabbe.json").write_text(json.dumps(suchi), encoding="utf-8")
            painter, summary = Painter(), {}
            vk.run(types.SimpleNamespace(from_run=str(run), course=""), painter, "m", one, summary)
            self.assertEqual((summary["status"], summary["dabbe"]["patte"], summary["dabbe"]["hain"], summary["dabbe"]["baaki"]), ("ok", 2, 3, {}))
            self.assertIn(HAI["sadak band"], painter.orders[1])
            self.assertNotIn(HAI["khet doobe"], painter.orders[1])                                   # only what did not come is asked for again
            (one / "dabbe.json").write_text(json.dumps(suchi), encoding="utf-8")
            painter, summary = Painter(), {}
            self.assertEqual(vk.dabbe(str(one), painter, "m", two, summary)["kept"], 3)
            self.assertEqual(painter.orders, [])
            coded = {"karo": OnTheBoard().karo()}
            coded["karo"]["duniya"]["Baarish ka board"] = coded["karo"]["duniya"].pop(W)
            self.assertEqual(vm_claude_film.dabbon_ki_tasveer(work, str(one), "f1", coded), {"Baarish ka board": 3})
            self.assertEqual(sorted(p.name for p in (work / "pictures").iterdir()), ["dabba-khet-doobe.webp", "dabba-sadak-band.webp", "dabba-tez-baarish.webp"])
            self.assertEqual(vm_claude_film.dabbon_ki_tasveer(work, str(run), "f1", {"karo": OnTheBoard().karo()}), {})


if __name__ == "__main__":
    unittest.main()
