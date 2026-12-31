"""The thing cards (bie/brain/vastu.py): one card, any state its card allows, by code, with no new picture."""
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import vastu  # noqa: E402

LIMIT = {"tasveer": "neela", "cheezein": [
    {"naam": "number line", "card": "naap.rekha", "x": 50, "y": 36, "maan": {"se": 3.8, "tak": 3.95, "kadam": 0.01, "naam": "Δx/Δt (m/s)"}},
    {"naam": "Limit ka nishaan", "card": "naap.nishan", "par": "number line", "maan": {"maan": 3.84, "naam": "limit"}},
    {"naam": "Ratio ka bindu", "card": "naap.bindu", "par": "number line", "maan": {"maan": 3.92}},
    {"naam": "samay ki line", "card": "naap.rekha", "x": 50, "y": 74, "maan": {"se": 0, "tak": 1.2, "kadam": 0.2, "naam": "samay (s)"}},
    {"naam": "Δt patti", "card": "naap.patti", "par": "samay ki line", "maan": {"lambai": 1, "naam": "Δt", "ikai": "s"}}]}


class TheSmallLanguage(unittest.TestCase):
    def test_it_works_out_numbers_and_refuses_the_rest(self):
        for text, want in (("-2 * 3 + (4 - 1) / 2", -4.5), ("agar(a < 3, 1, 2)", 1), ("1 / 0", 0), ("mod(7, 5)", 2),
                           ("2 - -1", 3), ("clamp(9, 0, 4)", 4), ("10 - 4 - 3", 3), ("round(2.5)", 3)):
            self.assertAlmostEqual(vastu.value(text, {"a": 2}), want, places=9, msg=text)
        for bad in ("__import__('os')", "a.b", "b + 1", "open(1)", "(1", "1 2", ""):
            with self.assertRaises(vastu.VastuError, msg=bad):
                vastu.value(bad, {"a": 2})

    def test_words_carry_their_numbers(self):
        env = {"naam": "Δt", "v": 0.1000001, "w": -3.92}
        self.assertEqual(vastu.words("{naam} = {v|~4} s", env), "Δt = 0.1 s")
        self.assertEqual(vastu.words("{w|2} {w|~1}", env), "−3.92 −3.9")


class TheCards(unittest.TestCase):
    def test_every_card_draws_at_every_limit(self):
        self.assertIn("naap.rekha", vastu.cards())
        for card in vastu.cards().values():
            self.assertEqual(vastu.card_problems(card), [], card["id"])

    def test_a_card_that_cannot_be_drawn_is_named(self):
        good = vastu.cards()["naap.bindu"]
        self.assertTrue(vastu.card_problems(dict(good, banao=[{"circle": ["x", "y", "nahi_hai"]}])))
        self.assertTrue(vastu.card_problems(dict(good, maan={"maan": {"type": "number"}})))
        self.assertTrue(vastu.card_problems(dict(good, banao=[{"image": "x"}])))

    def test_a_picture_with_no_known_source_enters_no_card(self):
        good = vastu.cards()["naap.meter"]
        self.assertTrue(vastu.picture("meter-dial"))
        self.assertIsNone(vastu.picture("kahin-se"))
        self.assertIn("where it came from", " ".join(vastu.card_problems(dict(good, banao=[{"tasveer": "kahin-se", "box": ["0", "0", "1", "1"]}]))))

    def test_an_openings_walls_are_found_in_the_picture(self):
        import vastu_tasveer
        from PIL import Image, ImageDraw
        im = Image.new("RGB", (800, 450), (150, 190, 110))
        ImageDraw.Draw(im).ellipse((360, 100, 440, 350), fill=(12, 20, 10))
        got = vastu_tasveer.opening(im, [50, 50])
        mid = min(got["profile"], key=lambda r: abs(r[0] - 0.5))
        self.assertAlmostEqual(mid[1], 0.45, delta=0.01)
        self.assertAlmostEqual(mid[2], 0.55, delta=0.01)
        self.assertAlmostEqual(got["axis"][0][0], 100 / 450, delta=0.02)
        with self.assertRaises(SystemExit):
            vastu_tasveer.opening(im, [10, 10])                                # no opening in the plain leaf

    def test_no_engine_code_knows_a_card(self):
        """Astra's first engine asked "is it card 2?" in 29 places, so a fifth card needed new code (26 December 2026)."""
        player = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        for text in (player, (ROOT / "bie/brain/vastu.py").read_text(encoding="utf-8").split('"""', 2)[2]):
            for card in vastu.cards():
                self.assertNotIn(card, text)

    def test_a_property_outside_the_card_is_refused_with_the_reason(self):
        w = vastu.things(LIMIT)
        for maan, says in (({"rang": "neon"}, "colour"), ({"mota": 50}, "outside"), ({"udna": 1}, "no property"),
                           ({"lambai": "chhota"}, "number")):
            with self.assertRaises(vastu.VastuError) as got:
                vastu.change(w, "Δt patti", maan)
            self.assertIn(says, str(got.exception))
        with self.assertRaises(vastu.VastuError) as got:
            vastu.state(dict(vastu.cards()["naap.patti"], nayi_tasveer=["andar se"]), "andar se")
        self.assertIn("HOLD", str(got.exception))


class AWorldOfThings(unittest.TestCase):
    def test_a_value_is_a_place(self):
        """The dot's place, the ring's place and the tick 3.84 are one, by the number and not by an eye on a picture."""
        w = vastu.things(LIMIT)
        self.assertEqual(vastu.spot(w, "number line: 3.84")[0], vastu.spot(w, "Limit ka nishaan: neeche")[0])
        vastu.change(w, "Ratio ka bindu", {"maan": 3.84})
        self.assertEqual(vastu.spot(w, "Ratio ka bindu"), vastu.spot(w, "number line: 3.84"))
        self.assertEqual(vastu.spot(w, "koi aur"), [])

    def test_the_bar_shrinks_and_stays_seen(self):
        """2.2b's L20 ("Δt ko zero mat banao, bas zero ki taraf le jao"): the painted bar could only fade."""
        w = vastu.things(LIMIT)
        seen = []
        for long in (1, 0.1, 0.01, 0.001):
            vastu.change(w, "Δt patti", {"lambai": long})
            bar = [g for g in vastu.draw(w["Δt patti"]["card"], w["Δt patti"]["maan"], vastu._chain(w, w["Δt patti"])[3])
                   if g["kind"] == "rect"][0]
            seen.append(bar["at"][2])
        self.assertEqual(seen, sorted(seen, reverse=True))
        self.assertGreater(seen[-1], 0.1)
        # and the camera's zoom is the line's own: 0 to 0.12 s, and the same bar is long again
        vastu.change(w, "Δt patti", {"lambai": 0.1})
        vastu.change(w, "samay ki line", {"tak": 0.12, "kadam": 0.02})
        self.assertAlmostEqual(vastu.spot(w, "Δt patti: sira")[0], 12 + 76 * 0.1 / 0.12, places=1)

    def test_a_wrong_world_is_refused(self):
        one = LIMIT["cheezein"]
        for spec, says in (([], "1 to"), ([dict(one[1])], "not a thing before it"), ([dict(one[0], card="naap.nahi")], "HOLD"),
                           ([dict(one[0]), dict(one[0])], "its own naam"), ([dict(one[4], par="")], "stands on a scale"),
                           ([dict(one[0]), dict(one[2]), dict(one[4], par="Ratio ka bindu")], "nothing can stand")):
            with self.assertRaises(vastu.VastuError) as got:
                vastu.things({"cheezein": spec})
            self.assertIn(says, str(got.exception))

    def test_a_drawing_that_leaves_the_picture_is_named(self):
        w = vastu.things({"cheezein": [dict(LIMIT["cheezein"][0], x=80)]})
        self.assertEqual(vastu.outside(w), ["number line"])
        self.assertEqual(vastu.outside(vastu.things(LIMIT)), [])

    def test_numbers_that_belong_together_are_one_truth(self):
        """Claude's preview, 26 December 2026: a meter moved beside its curve read 5.6 m/s at 4 s, where x = 0.08 t³ gives
        3.84; tied to the curve it is right at every moment."""
        graph = [{"naam": "graph", "card": "naap.graph", "x": 32, "y": 44}, {"naam": "vakra", "card": "naap.vakra", "par": "graph"}]
        meter = {"naam": "meter", "card": "naap.meter", "x": 82, "y": 64, "maan": {"tak": 9}, "jod": {"maan": "0.24 * pow({vakra.tak}, 2)"}}
        w = vastu.things({"cheezein": graph + [meter]})
        vastu.change(w, "vakra", {"tak": 4})
        self.assertAlmostEqual(w["meter"]["maan"]["maan"], 3.84)
        with self.assertRaises(vastu.VastuError) as got:
            vastu.change(w, "meter", {"maan": 5})
        self.assertIn("follows", str(got.exception))
        for bad in ({"maan": "{koi.tak}"}, {"maan": "3"}, {"rang": "{vakra.tak}"}, {"maan": "{vakra.naam}"}):
            with self.assertRaises(vastu.VastuError):
                vastu.things({"cheezein": graph + [dict(meter, jod=bad)]})

    def test_thin_strips_come_nearer_the_true_area(self):
        """"Jitne patle tukde, utna sahi jawab" is true of strips as high as the line at their start, and false of strips
        as high as its middle, which are exact at once: the card says which it draws."""
        card = vastu.cards()["naap.kshetra"]
        def area(n, kahan=0.0):
            got = vastu.draw(card, {"m": 2, "tak": 5, "tukde": n, "kahan": kahan}, vastu.STAND_IN | {"Y": lambda v: float(v)})
            return sum((g["at"][4] - g["at"][0]) * g["at"][3] for g in got if g["kind"] == "poly" and "bhara" in g)
        off = [25 - area(n) for n in (2, 10, 50)]
        self.assertTrue(off[0] > off[1] > off[2] > 0)
        self.assertAlmostEqual(area(2, 0.5), 25)

    def test_nothing_on_a_scale_runs_past_its_ends(self):
        """Claude's preview of 2.2b, L30: the line zoomed out while the bar was still long, and the bar left the picture."""
        w = vastu.things(LIMIT)
        vastu.change(w, "samay ki line", {"tak": 0.12, "kadam": 0.02})        # the bar is 1 s long, the line 0.12 s
        vastu.change(w, "number line", {"tak": 3.9})                          # and the dot's 3.92 is off its line
        self.assertEqual(vastu.outside(w), [])
        self.assertFalse([b for b in vastu.boxes(w) if b[0] == "Ratio ka bindu"])

    def test_a_word_finds_a_clear_place_among_the_things(self):
        w = vastu.things(LIMIT)
        at = vastu.free_place(w, 30, 4, [[50, 66], [50, 9]])                   # on the bar's own number, or above it all
        self.assertEqual(at, [50, 9])

    GRAPH = {"tasveer": "neela", "cheezein": [
        {"naam": "graph", "card": "naap.graph", "x": 50, "y": 36, "maan": {"x_se": 2, "x_tak": 6, "x_kadam": 0.5, "y_se": 0, "y_tak": 20,
                                                                         "y_kadam": 2, "chaudai": 64, "unchai": 30}},
        {"naam": "Curve", "card": "naap.vakra", "par": "graph", "maan": {"d": 0.08, "se": 2, "tak": 6}},
        {"naam": "P", "card": "naap.bindu", "par": "graph", "maan": {"maan": 4, "uncha": 5.12, "naam": "P", "ank": 0}}]}

    def test_a_curve_is_its_line_not_the_box_round_it(self):
        """Job ph24-a (2.2d, 27 December 2026): every place in the graph counted as taken, so words went onto the axis's
        numbers, 14 times in one film."""
        w = vastu.things(self.GRAPH)
        x, y = vastu.spot(w, "P")
        for said in ("v (4 s) = tangent ka slope", "thodi kam jhuki", "average (3.5–4.5 s)"):
            wide, high = vastu.LETTER * 2.1 * len(said) + 0.6, 2.3
            at = vastu.free_place(w, wide, high, [[x, y - 8], [x, y + 11], [x + 12, y - 8]])
            cx, cy = at[0], at[1] * vastu.HIGH / 100
            box = (cx - wide / 2, cy - high / 2, cx + wide / 2, cy + high / 2)
            solid, strokes = vastu.standing_on(w)
            self.assertFalse([b for b in solid if min(box[2], b[2]) > max(box[0], b[0]) and min(box[3], b[3]) > max(box[1], b[1])], said)
            self.assertFalse([s for s in strokes if vastu._inside(s, box)], said)
            self.assertLess(math.hypot(cx - x, cy - y * vastu.HIGH / 100), 22, said)          # and still beside its thing

    def test_a_word_on_a_line_that_asks_keeps_off_the_question_card(self):
        w = vastu.things(self.GRAPH)
        self.assertLess(vastu.free_place(w, 20, 3, [[50, 4]])[1], 12)
        foot = vastu.ASK_FOOT * vastu.HIGH / 100
        self.assertGreaterEqual(vastu.free_place(w, 20, 3, [[50, 4]], (), foot)[1] * vastu.HIGH / 100 - 1.5, foot - 0.01)

    def test_every_number_of_the_vertical_axis_is_written(self):
        """Time from 2 s: the 2 of "har 2 m par ek nishaan" was left out, being the time axis's first number (ph24-a)."""
        said = lambda maan: [g["text"] for g in vastu.draw(vastu.cards()["naap.graph"], maan) if g["kind"] == "text" and g["anchor"] == "end"]
        self.assertEqual(said(self.GRAPH["cheezein"][0]["maan"])[:3], ["0", "2", "4"])
        self.assertNotIn("0", said({"x_se": 0, "x_tak": 6, "y_se": 0, "y_tak": 20}))          # one 0 at the corner is enough
        self.assertIn("0", said({"x_se": 0, "x_tak": 6, "y_se": -10, "y_tak": 10}))

    def test_a_narrow_bar_has_its_name_beside_it(self):
        """The name stood above the bar, tied to it by a small line, and lay on the number over it (ph24-a, lines 21 to 24)."""
        def bar(shuru, lambai):
            w = vastu.things({"tasveer": "neela", "cheezein": [self.GRAPH["cheezein"][0], {"naam": "Δt patti", "card": "naap.patti", "par": "graph",
                              "dy": 25, "maan": {"shuru": shuru, "lambai": lambai, "mota": 2, "naam": "Δt", "ikai": "s"}}]})
            b = {bool(x[1]): x for x in vastu.boxes(w) if x[0] == "Δt patti"}
            self.assertEqual(vastu.crowded(w), [])
            return b[False], b[True]
        for shuru, lambai, side in ((3.75, 0.5, 1), (3.995, 0.01, 1), (5.7, 0.3, -1)):
            green, name = bar(shuru, lambai)
            self.assertGreater((name[2] - green[4]) * side if side > 0 else green[2] - name[4], 0.5)
            self.assertLess(abs((name[3] + name[5]) / 2 - (green[3] + green[5]) / 2), 1.0)

    def test_two_words_on_one_place_are_named(self):
        w = vastu.things(LIMIT)
        self.assertEqual(vastu.crowded(w), [])
        vastu.change(w, "Limit ka nishaan", {"lamba": 2})
        vastu.change(w, "Ratio ka bindu", {"maan": 3.8402})
        self.assertTrue(vastu.crowded(w))
        vastu.change(w, "Ratio ka bindu", {"ank_neeche": 1})
        self.assertEqual(vastu.crowded(w), [])


def film_of(world: dict, lines: list) -> dict:
    """A small film of one world of things: lines are the changes of each sentence."""
    s = [{"roman": f"Yeh line number {n} hai.", "voice": f"यह लाइन {n} है।", "pins": [], "arrows": [], "effects": [], "focus": [],
          "zoom": {"x": 50, "y": 50, "scale": 1}, "moves": [], "grows": [], "fuses": [], "reacts": [], "cycles": [], "acts": [],
          "step": 0, "count": {"x": 50, "y": 86, "groups": [], "then": []}, "teaches": [], "beyond": "", "part": "concept",
          "real_time": "", "to_step": -1, "words": [], "sketch": [], "unsketch": [], "board": {"add": [], "lit": ""},
          "sounds": [], "voices": [], "badlo": x} for n, x in enumerate(lines, 1)]
    return {"title": "Limit", "look": "", "shots": [{"id": "S1", "title": "Limit ki patti", "key": "Limit", "covers": [0],
            "place": "Limit ki patti", "aside": False, "visual": {"type": "cutaway", "image_prompt": "", "svg": "", "library": "",
            "same_as": "", "turn": 0, "scene3d": "", "parts": [], "steps": []}, "dive": {"x": -1, "y": -1}, "enter": "",
            "mood": "", "sentences": s, "vastu": vastu.for_player(world)}]}


class OnTheScreen(unittest.TestCase):
    """The player's engine in a real browser: the same numbers as Python's, and the change seen."""

    @classmethod
    def setUpClass(cls):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        import film_build
        cls.dir = tempfile.TemporaryDirectory()
        base = Path(cls.dir.name)
        vastu.plate(LIMIT["tasveer"]).save(base / "plate.jpg", quality=90)
        film = film_of(LIMIT, [[], [{"thing": "Δt patti", "maan": {"lambai": 0.1}, "on": "", "ms": 600}],
                               [{"thing": "Ratio ka bindu", "maan": {"maan": 3.86}, "on": "", "ms": 600}]])
        (base / "film.json").write_text(json.dumps(film, ensure_ascii=False), encoding="utf-8")
        (base / "spec.json").write_text(json.dumps({"film": "film.json", "out": "out", "cache": "cache",
                                                    "pictures": {"S1": "plate.jpg"}}), encoding="utf-8")
        report = film_build.build(base / "spec.json")
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch()
        cls.tab = cls.browser.new_page(viewport={"width": 1280, "height": 900})
        cls.errors = []
        cls.tab.on("pageerror", lambda e: cls.errors.append(str(e)))
        cls.tab.goto(Path(report["page"]).as_uri())
        cls.tab.wait_for_timeout(500)

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "browser"):
            cls.browser.close()
            cls.pw.stop()
            cls.dir.cleanup()

    def test_both_engines_give_one_answer(self):
        cases = []
        for card in vastu.cards().values():
            base = vastu.defaults(card)
            for name, spec in [("", {})] + list(card.get("maan", {}).items()):
                for v in ([None] if not name else [spec.get("min"), spec.get("max"), spec.get("default")] if spec["type"] == "number"
                          else ["Δt", "x = ⟦v₀⟧t + ½a⟬t²⟭"[: int(spec.get("max") or 40)]] if spec["type"] == "text" else []):
                    props = dict(base, **({name: v} if v is not None and name else {}))
                    cases.append({"card": {k: card.get(k) for k in ("banao", "hisaab", "naksha", "maan", "taar")}, "props": props, "id": card["id"], "of": name})
        lying = {"X": "v=>v*2-7", "Y": "v=>-v", "XL": "v=>-40", "XH": "v=>40", "YL": "v=>15", "YH": "v=>-15", "V": "v=>0", "KH": "v=>0"}
        standing = {"X": "v=>0", "Y": "v=>0", "XL": "v=>0", "XH": "v=>0", "YL": "v=>15", "YH": "v=>-15", "V": "v=>3-v*2", "KH": "v=>1"}      # a scale that stands up (29 December 2026)
        self.assertGreater(len(cases), 30)
        for scale in (lying, standing):
            got = self.tab.evaluate("cs=>cs.map(c=>{const up={" + ",".join(f"{k}:{v}" for k, v in scale.items()) + "};const e=thEnv(c.card,c.props,up,1.25,0);return thDraw(c.card,e);})", cases)
            up = {k: eval(v.replace("v=>", "lambda v: 0.0 + ")) for k, v in scale.items()}      # noqa: S307 (our own words, above)
            for case, theirs in zip(cases, got):
                ours = vastu.draw(vastu.cards()[case["id"]], case["props"], up, t=1.25)
                self.assertEqual(len(ours), len(theirs), case["id"] + " " + case["of"])
                for a, b in zip(ours, theirs):
                    self.assertEqual((a["kind"], a["rang"], a.get("text")), (b["kind"], b["rang"], b.get("text")))
                    for x, y in zip(a["at"], b["at"]):
                        self.assertAlmostEqual(x, y, delta=1e-6 * max(1, abs(x)), msg=case["id"] + " " + case["of"])
        self.assertEqual(self.errors, [])

    def test_one_picture_of_an_open_stoma_closes_by_code_and_the_leaf_stays_still(self):
        """BIE's own picture (job vastu-dial-a), one for every state: an image model asked again for the closed one changed a
        guard cell's width by 9.65 % (Astra, 26 December 2026); here no pixel beyond the cells' reach moves."""
        card = vastu.cards_of(["jeev.stoma"])["jeev.stoma"]
        got = self.tab.evaluate("""async(C)=>{const g=document.createElementNS(NS,'g'),out=[];wsvg.appendChild(g);const it={C,g};
            const say=k=>thPaint(it,thDraw(C,thEnv(C,{khula:k,chaudai:100},null,0,0)));say(1);
            const fo=g.querySelector('foreignObject');for(let i=0;i<60&&fo._w.need;i++)await new Promise(r=>setTimeout(r,50));
            for(const k of [1,.5,.2,0]){say(k);const {gl}=fo._w,w=gl.drawingBufferWidth,h=gl.drawingBufferHeight,row=new Uint8Array(w*4),far=new Uint8Array(40*h*4);
              gl.readPixels(0,h>>1,w,1,gl.RGBA,gl.UNSIGNED_BYTE,row);gl.readPixels(0,0,40,h,gl.RGBA,gl.UNSIGNED_BYTE,far);
              let dark=0,sum=0;for(let i=w*.35|0;i<w*.65;i++)if(row[i*4]+row[i*4+1]+row[i*4+2]<90)dark++;for(const v of far)sum=(sum*31+v)%1000003;out.push([dark/w,sum]);}g.remove();return out;}""", card)
        pore = [x[0] for x in got]
        self.assertAlmostEqual(pore[0], 0.075, delta=0.01)                     # as open as its picture
        self.assertTrue(pore[0] > pore[1] > pore[2] > pore[3], pore)
        self.assertAlmostEqual(pore[1] / pore[0], 0.5, delta=0.06)
        self.assertEqual(len({x[1] for x in got}), 1)                          # the leaf at the side: not one pixel moved
        self.assertEqual(self.errors, [])

    def test_a_written_number_arrives_visibly_and_a_light_does_not_sweep(self):
        """2.2e, line 24: the lit row ran up through the table on its way to none; a number that was only there was not seen."""
        card = vastu.cards_of(["naap.talika"])["naap.talika"]
        got = self.tab.evaluate("""C=>{const keep=TH;const base={};for(const k in C.maan)base[k]=C.maan[k].default;Object.assign(base,{khaane:3,panktiyan:2,p1:'2.0',roshan_p:5,dikhe:1,size:1});
            const g=document.createElementNS(NS,'g');wsvg.appendChild(g);const it={naam:'T',C,g,x:0,y:0,dx:0,dy:0,now:base,tw:{},jod:{},dirty:true};TH={t0:0,items:{T:it},order:[it]};
            thingsStep(1000);thingsSet({thing:'T',maan:{p1:'2.0|3.0|5.0',roshan_p:0},ms:900},1000);const lit=it.now.roshan_p;
            const size=t=>{thingsStep(t);const e=[...g.querySelectorAll('text')].find(x=>x.textContent==='3.0');return e?+e.getAttribute('font-size'):0;};
            const a=size(1016),old=+[...g.querySelectorAll('text')].find(x=>x.textContent==='2.0').getAttribute('font-size'),b=size(1700),c=size(2000);g.remove();TH=keep;return {lit,a,b,c,old,pop:!!it.pop};}""", card)
        self.assertEqual((got["lit"], got["pop"]), (0, False))
        self.assertGreater(got["a"], 1.2 * got["c"])                                             # the new number comes in larger
        self.assertAlmostEqual(got["old"], got["c"], delta=0.01)                                 # the one that stood there does not
        self.assertEqual(self.errors, [])

    def test_a_carriers_mouths_close_by_turns_and_the_membrane_stays_still(self):
        """BIE's own picture (job vastu-roop-b) of a carrier open at both ends: one picture for its three states."""
        card = vastu.cards_of(["jeev.carrier"])["jeev.carrier"]
        got = self.tab.evaluate("""async(C)=>{const g=document.createElementNS(NS,'g'),out=[];wsvg.appendChild(g);const it={C,g};
            const say=(u,n)=>thPaint(it,thDraw(C,thEnv(C,{upar:u,neeche:n,chaudai:100},null,0,0)));say(1,0);
            const fo=g.querySelector('foreignObject');for(let i=0;i<60&&fo._w.need;i++)await new Promise(r=>setTimeout(r,50));
            for(const [u,n] of [[1,0],[0,0],[0,1]]){say(u,n);const {gl}=fo._w,w=gl.drawingBufferWidth,h=gl.drawingBufferHeight,far=new Uint8Array(4*(w*.3|0)*(h*.2|0));
              const dark=y=>{const r=new Uint8Array(w*4);gl.readPixels(0,h-1-(h*y|0),w,1,gl.RGBA,gl.UNSIGNED_BYTE,r);let d=0;for(let i=w*.4|0;i<w*.6;i++)if(r[i*4+1]<60)d++;return d/w;};
              gl.readPixels(0,h*.36|0,w*.3|0,h*.2|0,gl.RGBA,gl.UNSIGNED_BYTE,far);let sum=0;for(const v of far)sum=(sum*31+v)%1000003;out.push([dark(.2),dark(.82),sum]);}g.remove();return out;}""", card)
        up, shut, down = got
        self.assertTrue(up[0] > 0.08 and up[1] < 0.03, got)                    # open above, closed below
        self.assertTrue(shut[0] < 0.03 and shut[1] < 0.03, got)
        self.assertTrue(down[0] < 0.03 and down[1] > 0.08, got)
        self.assertEqual(len({x[2] for x in got}), 1)                          # the membrane beside it: not one pixel moved
        self.assertEqual(self.errors, [])

    def test_an_enzymes_pocket_shuts_its_mouth_and_keeps_its_room(self):
        """BIE's own picture (job vastu-goli-a), its walls on a hinge at the pocket's floor (``kabza``)."""
        card = vastu.cards_of(["jeev.enzyme"])["jeev.enzyme"]
        got = self.tab.evaluate("""async(C)=>{const g=document.createElementNS(NS,'g'),out=[];wsvg.appendChild(g);const it={C,g};
            const say=u=>thPaint(it,thDraw(C,thEnv(C,{khula:u,chaudai:100},null,0,0)));say(1);
            const fo=g.querySelector('foreignObject');for(let i=0;i<60&&fo._w.need;i++)await new Promise(r=>setTimeout(r,50));
            for(const u of [1,.5,0]){say(u);const {gl}=fo._w,w=gl.drawingBufferWidth,h=gl.drawingBufferHeight,low=new Uint8Array(4*w*(h*.38|0));
              const dark=y=>{const r=new Uint8Array(w*4);gl.readPixels(0,h-1-(h*y|0),w,1,gl.RGBA,gl.UNSIGNED_BYTE,r);let d=0;for(let i=w*.38|0;i<w*.62;i++)if(r[i*4+1]<60)d++;return d/w;};
              gl.readPixels(0,0,w,h*.38|0,gl.RGBA,gl.UNSIGNED_BYTE,low);let sum=0;for(const v of low)sum=(sum*31+v)%1000003;out.push([dark(.08),dark(.45),sum]);}g.remove();return out;}""", card)
        wide, half, shut = got
        self.assertTrue(wide[0] > 0.12 and half[0] < 0.75 * wide[0] and shut[0] < 0.035, got)     # its mouth shuts
        self.assertGreater(shut[1], 0.5 * wide[1], got)                         # its room stays, for what it holds
        self.assertEqual(len({x[2] for x in got}), 1)                           # below its floor not one pixel moves: no cut line
        self.assertEqual(self.errors, [])

    def test_a_tied_number_is_right_on_the_way_too(self):
        got = self.tab.evaluate("""()=>{const G={x_se:0,x_tak:6,x_kadam:1,y_se:0,y_tak:20,y_kadam:5};
            const it=(naam,maan,jod)=>({naam,C:{maan:{},banao:[]},par:'',x:0,y:0,dx:0,dy:0,now:maan,jod:jod||{},tw:{},dirty:true,g:document.createElementNS(NS,'g')});
            const keep=TH,a=it('vakra',{tak:0}),b=it('meter',{maan:0},{maan:{e:'0.24 * pow( r0 , 2)',refs:[['vakra','tak']]}});
            TH={s:null,items:{vakra:a,meter:b},order:[a,b],t0:0};const now=performance.now(),out=[];
            thingsSet({thing:'vakra',maan:{tak:6},ms:1000},now);
            for(const u of [.2,.5,.8,1.1]){thingsStep(now+u*1000);out.push([a.now.tak,b.now.maan]);}TH=keep;return out;}""")
        for tak, maan in got:
            self.assertAlmostEqual(maan, 0.24 * tak ** 2, places=9)
        self.assertTrue(0 < got[0][0] < got[1][0] < got[2][0] < got[3][0] == 6)

    def test_the_bar_shrinks_on_the_screen_while_the_line_is_said(self):
        self.tab.evaluate("()=>{show(0,0);}")
        wide = lambda: self.tab.evaluate("()=>document.querySelector('g.things g[data-naam=\"Δt patti\"] rect').getBoundingClientRect().width")
        first = wide()
        self.tab.evaluate("()=>sentence(1)")
        self.tab.wait_for_timeout(600)
        during = wide()
        self.tab.wait_for_timeout(1400)
        last = wide()
        self.assertGreater(first, during)
        self.assertGreater(during, last)
        self.assertAlmostEqual(last / first, 0.1, delta=0.02)
        said = self.tab.evaluate("()=>[...document.querySelectorAll('text.vtx')].map(e=>e.textContent)")
        self.assertIn("Δt = 0.1 s", said)
        self.assertEqual(self.errors, [])

    def test_an_average_is_never_read_as_the_velocity_it_nears(self):
        """Job ph21-a (2.2b): at Δt = 0.2 s the road's box read 3.84 m/s, the limit itself, where the script says 3.8408."""
        got = self.tab.evaluate("[3.92, 3.86, 3.8408, 3.8402, 3.840008].map(s => +s.toFixed(msPlaces({s, at: 3.84})))")
        self.assertEqual(got, [3.92, 3.86, 3.8408, 3.8402, 3.84])
        self.assertEqual(self.tab.evaluate("msPlaces({s: 7.123456, same: true})"), 2)
        self.assertTrue(self.tab.evaluate("document.fonts.load('700 20px BIEChinh', '≠').then(f => f.length > 0)"))

    def test_a_jump_into_the_shot_keeps_what_changed_before(self):
        self.tab.evaluate("()=>show(0,2)")
        self.tab.wait_for_timeout(1800)
        said = self.tab.evaluate("()=>[...document.querySelectorAll('text.vtx')].map(e=>e.textContent)")
        self.assertIn("Δt = 0.1 s", said)
        self.assertIn("3.86", said)


class InTheFixedForm(unittest.TestCase):
    """The maker's form (karo) gives a world its things and changes them by their numbers; code checks and writes it."""
    LINES = {1: "Δt ko zero mat banao, bas zero ki taraf le jao.", 2: "Ratio 3.84 ke paas aata hai: yahi limit hai.",
             3: "Zero ke jitna paas chaaho, le jao."}
    CHHAYA = {"schema": "bie.chhaya/1", "film": "2.2b", "heading": "9.9", "duniya": [{"naam": "Limit ki patti", "scale": "abstract"}],
              "vastu_kosh": [], "lines": [{"n": n, "duniya": "Limit ki patti", "shape": "graph", "kriya": "bharna-khaali",
                                           "cheezein": ["Δt patti"], "dekhna": "patti sikude"} for n in (1, 2, 3)]}
    KARO = {"schema": "bie.karo/1", "duniya": {"Limit ki patti": LIMIT}, "lines": {
        "1": [{"badlo": "Δt patti", "maan": {"lambai": 0.1}, "shabd": "taraf"}, {"kaato": "samay ki line: 0", "shabd": "mat"}],
        "2": [{"chale": "Ratio ka bindu", "tak": "number line: 3.85", "shabd": "paas"}, {"chamke": "Limit ka nishaan: upar", "shabd": "limit"}],
        "3": [{"badlo": "samay ki line", "maan": {"tak": 0.12, "kadam": 0.02}, "shabd": "paas"},
              {"badlo": "Δt patti", "maan": {"lambai": 0.01}, "shabd": "jao"}]}}

    def said(self):
        return [{"roman": self.LINES[n], "voice": "यह लाइन है।"} for n in (1, 2, 3)]

    def problems(self, **lines):
        from bie.brain import chhaya_film
        karo = dict(self.KARO, lines=dict(self.KARO["lines"], **{k[1:]: v for k, v in lines.items()}))
        return chhaya_film.karo_problems(karo, {"worlds": {"Limit ki patti": {"at": {"3.84": [26, 33]}}}}, self.CHHAYA, self.said())

    def test_a_good_form_has_no_problem_and_a_wrong_one_says_why(self):
        self.assertEqual(self.problems(), [])
        self.assertIn("outside", " ".join(self.problems(l1=[{"badlo": "Δt patti", "maan": {"mota": 50}}])))
        self.assertIn("not a thing", " ".join(self.problems(l1=[{"badlo": "hari patti", "maan": {"lambai": 1}}])))
        self.assertIn("stand on each other", " ".join(self.problems(l2=[{"badlo": "Limit ka nishaan", "maan": {"lamba": 2}},
                                                                        {"badlo": "Ratio ka bindu", "maan": {"maan": 3.8402}}])))
        self.assertIn("goes to a value", " ".join(self.problems(l2=[{"chale": "Ratio ka bindu", "tak": "samay ki line"}])))

    def test_a_painted_bar_does_not_stand_beside_the_card_that_replaced_it(self):
        """Job ph20-a (2.2b): the painted 2-second bar stayed under "Δt = 0" while the two clicks met."""
        from bie.brain import chhaya_film, studio_film
        world = {"type": "photo", "at": {"3 s": [37, 71], "5 s": [70, 71]},
                 "parts": [{"id": "dt-patti", "name": "Δt patti", "looks": "a flat green bar", "box": [37, 66, 71, 69]},
                           {"id": "badal", "name": "Purani soch", "looks": "a pale thought cloud", "box": [73, 4, 96, 32]}]}
        line = {"naam": "samay patti", "card": "naap.rekha", "x": 54, "y": 72, "maan": {"se": 3, "tak": 5, "kadam": 0.5, "chaudai": 33}}
        spec = {"tasveer": "", "cheezein": [line]}
        now = vastu.things(spec)
        self.assertIn("'Δt patti' stays as it is", " ".join(chhaya_film.painted_still("Sadak", world, spec, now)))
        spec["chhupao"] = ["Δt patti"]
        self.assertEqual(chhaya_film.painted_still("Sadak", world, spec, now), [])
        self.assertIn("not a cut part", " ".join(chhaya_film.painted_still("Sadak", world, dict(spec, chhupao=["pul"]), now)))
        laid = chhaya_film.things_world(world, spec, now)
        self.assertEqual([p["name"] for p in laid["parts"]], ["Purani soch"])
        self.assertEqual([p["name"] for p in chhaya_film.things_world(laid, spec, now)["hidden"]], ["Δt patti"])      # laid twice
        clean = chhaya_film.clean_part_ids({"worlds": {"Sadak": laid}})["worlds"]["Sadak"]
        self.assertEqual([p["id"] for p in clean["hidden"]], ["dt_patti"])
        shot = {"id": "S1", "visual": {"type": "photo", "parts": [dict(clean["hidden"][0], hide=True)]}, "sentences": [{"acts": []}]}
        self.assertEqual([(r["id"], r["moves"]) for r in studio_film.part_requests(shot, {"dt_patti": {"box": [37, 66, 71, 69]}})],
                         [("dt_patti", True)])                                          # cut, and the picture made whole under it
        self.assertTrue(vastu.writes_a_scale(now))                                      # code writes no second row of numbers

    def test_a_change_ends_in_its_line_and_a_mark_waits_for_it(self):
        from bie.brain import studio_film
        bar = lambda at, ms, v: {"thing": "patti", "maan": {"lambai": v}, "at": at, "ms": ms}
        one, two = studio_film.in_the_line([bar(0.3, 2600, 2), bar(2.0, 2600, 0.5)], 4.0)
        self.assertEqual((one["at"], one["ms"]), (0.3, 1700))                            # done as the next one begins
        self.assertEqual((two["at"], two["ms"]), (2.0, 1700))
        late = studio_film.in_the_line([bar(3.9, 2000, 0.01)], 4.0)[0]
        self.assertLessEqual(late["at"] + late["ms"] / 1000, 3.7001)                      # its word came last: a little before it
        ring = studio_film.after_the_change([{"id": "r", "at": 0.5, "wait": ["patti"]}, {"id": "q", "at": 0.5}], [one], 4.0)
        self.assertEqual([(x["id"], x["at"], "wait" in x) for x in ring], [("r", 2.0, False), ("q", 0.5, False)])
        w = vastu.things(LIMIT)
        self.assertEqual(vastu.moved_by(w, "Ratio ka bindu"), ["Ratio ka bindu", "number line"])

    def test_a_part_is_named_only_when_the_line_says_its_name(self):
        from bie.brain import studio_film
        act = lambda text, **more: studio_film.act_times([dict({"part": "p", "do": "glow"}, **more)], {"p": "Purani soch"}, text, 5.0)[0]["named"]
        self.assertFalse(act("Aksar hum sochte hain ki bas Δt ko zero maan lo."))          # job ph20-a, L14
        self.assertTrue(act("Purani soch yahi thi."))
        self.assertFalse(act("Purani soch yahi thi.", named=False))                          # the form says not to
        self.assertTrue(studio_film.says_name("darwaze khul gaye", "darwaza"))
        self.assertTrue(studio_film.says_name("dono parts hile", "part"))
        self.assertFalse(studio_film.says_name("teerth yatra", "teer"))

    def test_a_small_number_is_never_written_as_zero(self):
        self.assertEqual(vastu.words("{x|~4} s", {"x": 0.00003}), "0.00003 s")
        self.assertEqual(vastu.words("{x|~4} s", {"x": 0.0}), "0 s")

    def test_a_table_fills_by_its_rows_and_a_wrong_number_is_named(self):
        """69 lines of Chapter 2 stand in a table or a list; 2.2e's 24 (job ph19e) had numbers printed over each other."""
        from bie.brain import chhaya_film
        head = "Δt (s) | t₁ (s) | t₂ (s) | x(t₁) (m) | x(t₂) (m) | Δx (m) | Δx/Δt (m/s)"
        table = {"naam": "Table 2.1", "card": "naap.talika", "x": 50, "y": 42,
                 "maan": {"khaane": 7, "panktiyan": 5, "chaudai": 92, "naam": head, "p1": "2.0", "p2": "1.0"}}
        w = vastu.things({"cheezein": [table]})
        said = lambda: [q["text"] for q in vastu.draw(w["Table 2.1"]["card"], w["Table 2.1"]["maan"]) if q["kind"] == "text"]
        self.assertEqual(said(), [x.strip() for x in head.split("|")] + ["2.0", "1.0"])                # an empty box draws nothing
        vastu.change(w, "Table 2.1", {"p1": "2.0|3.0|5.0|2.16|10.0|7.84|3.92", "roshan_p": 1, "roshan_k": 7})
        self.assertIn("3.92", said())
        self.assertEqual((vastu.outside(w), vastu.crowded(w)), ([], []))
        model = chhaya_film.motions({"heading": "2.2"})
        self.assertEqual(chhaya_film.off_the_model(w, model), [])
        for row in ("0.5|3.75|4.25|4.21875|6.14125|1.9225|3.845", "0.1|3.95|4.05|4.93039|5.31441|0.38402|3.8402",
                    "0.01|3.995|4.005|5.100824|5.139224|0.0384|3.8400", "0.5|3.75|4.25"):                 # as the book prints them
            self.assertEqual(chhaya_film.secant_row(head, row, model), "", row)
        self.assertIn("the model gives", chhaya_film.secant_row(head, "1.0|3.5|4.5|3.43|7.29|3.86|3.68", model))
        self.assertIn("Δt is", chhaya_film.secant_row(head, "1.0|3.5|5.5", model))
        self.assertEqual(chhaya_film.secant_row("Cheez | Kitna", "Sui | 40", model), "")                 # another kind of table

    def test_an_arrow_keeps_off_the_worlds_words_and_a_question_card_too(self):
        """Job ph21-b (2.2e): 31 of the first look's 63 problems were arrows from the working to a table's box, through the
        graph's numbers; and the question card stood on the bar's own number."""
        from bie.brain import chhaya_film
        w = vastu.things({"cheezein": [
            {"naam": "T", "card": "naap.talika", "x": 36, "y": 60, "maan": {"khaane": 3, "panktiyan": 2, "chaudai": 60, "naam": "Δt | t₁ | t₂", "p1": "2.0|3.0|5.0"}},
            {"naam": "B", "card": "naap.dabba", "x": 85, "y": 12, "maan": {"naam": "t₁ = 3.0 s, t₂ = 5.0 s", "chaudai": 26}}]})
        self.assertEqual(set(vastu.crossed(w, [90, 60], [8, 61])), {"2.0", "3.0", "5.0"})       # along the table's first row
        self.assertEqual(vastu.crossed(w, [4, 95], [96, 95]), [])
        self.assertEqual([x[0] for x in vastu.under_the_question(w)], ["B"])
        row = {"n": 1, "karo": [{"teer": ["B", "T"]}, {"teer": ["T: neeche", "T: daayein"]}]}
        chhaya = {"heading": "2.2", "duniya": [{"naam": "Table", "jagahen": ["T"]}],
                  "lines": [{"n": 1, "duniya": "Table", "kriya": "", "dekhna": "x"}]}
        maps = {"worlds": {"Table": chhaya_film.things_world({}, {"tasveer": "neela", "cheezein": [
            {"naam": k, "card": v["card"]["id"], "x": v["x"], "y": v["y"] * 100 / vastu.HIGH, "maan": v["maan"]} for k, v in w.items()]}, w)}}
        said = [{"roman": "Kya yeh number sahi hai?"}]
        bad = chhaya_film.karo_problems({"schema": "bie.karo/1", "lines": {"1": row["karo"]}}, maps, chhaya, said)
        self.assertTrue(any("question card" in x for x in bad), bad)

    def test_an_amount_arrives_as_its_number_is_said(self):
        from bie.brain import studio_film
        line = "Ab dono taraf barabar interval lo: 2.0 second, 1.0, 0.5, 0.1 aur 0.01 second."
        got = studio_film.in_the_line([{"thing": "patti", "maan": {"lambai": 0.01}, "at": 2.0, "ms": 1800, "dheere": True}], 10.0, line)[0]
        self.assertGreater(got["at"] + got["ms"] / 1000, 8.0)                                   # 0.01 is the line's last number
        got = studio_film.in_the_line([{"thing": "patti", "maan": {"lambai": 2.0}, "at": 2.0, "ms": 1200, "dheere": True}], 10.0, line)[0]
        self.assertLess(got["at"] + got["ms"] / 1000, 5.0)

    def test_a_board_lights_the_piece_the_voice_says(self):
        """120 of 2.4's 301 measuring lines are working on a board: "v = v₀ + at likha jaaye, har hissa apne shabd par"."""
        w = vastu.things({"cheezein": [{"naam": "Board", "card": "naap.board", "x": 50, "y": 40,
                                        "maan": {"panktiyan": 3, "p1": "v | = | v₀ | + | at"}}]})
        texts = lambda: {q["text"]: q for q in vastu.draw(w["Board"]["card"], w["Board"]["maan"]) if q["kind"] == "text"}
        self.assertEqual(list(texts()), ["v = v₀ + at"])                                # a line not said yet, and no heading: nothing
        vastu.change(w, "Board", {"roshan_p": 1, "roshan_t": 5, "p2": "t | = | (v − v₀)/a"})
        got = texts()
        self.assertEqual((got["v = v₀ + at"]["tukde"][4], got["v = v₀ + at"]["roshan"], got["t = (v − v₀)/a"]["roshan"]), ("at", 5, 0))
        vastu.change(w, "Board", {"p3": "x | = | " + "v₀t + ½at² " * 6, "kata": 3})      # a long line is written smaller, and struck
        self.assertEqual((vastu.outside(w), vastu.crowded(w)), ([], []))
        board = next(b for b in vastu.boxes(w) if not b[1])
        self.assertTrue(all(board[2] <= b[2] and b[4] <= board[4] for b in vastu.boxes(w) if b[1]))

    def test_a_fresh_films_measuring_worlds_are_asked_from_the_cards_alone(self):
        """54 % of Physics Chapter 2's lines stand in worlds that only measure: no picture, no place step, for them."""
        from bie.brain import chhaya_film
        chhaya = dict(self.CHHAYA, duniya=self.CHHAYA["duniya"] + [{"naam": "Sadak", "scale": "roz"}, {"naam": "Khaali", "scale": "abstract"}],
                      lines=self.CHHAYA["lines"][:2] + [dict(self.CHHAYA["lines"][2], duniya="Sadak")])
        self.assertEqual(chhaya_film.measuring(chhaya), ["Limit ki patti"])          # one no line uses is not asked for
        ask = lambda karo: chhaya_film.karo_problems(karo, {"worlds": {"Sadak": {"at": {"gaadi": [40, 40]}}}}, chhaya, self.said(),
                                                     only=["Limit ki patti"])
        karo = dict(self.KARO, lines={k: v for k, v in self.KARO["lines"].items() if k != "3"})
        self.assertEqual(ask(karo), [])                                              # the road's line is BIE's own to show
        self.assertIn("no drawn picture", " ".join(ask(dict(karo, duniya={}))))
        self.assertIn("no karo", " ".join(ask(dict(karo, lines={}))))

    def test_a_curve_that_is_no_motion_of_the_heading_is_asked_about(self):
        """A graph's number made up looks as true as the book's: 2.2's gaadi is x = 0.08 t³ in BIE's checked model."""
        from bie.brain import chhaya_film
        from bie.brain.saancha import gati
        model = chhaya_film.motions({"heading": "2.2"})
        self.assertTrue(any("x = 0.08 t³, v = 0.24 t²" in x for x in gati.sutr(model)), gati.sutr(model)[:9])
        self.assertIsNone(chhaya_film.motions({"heading": "9.9"}))
        graph = {"naam": "graph", "card": "naap.graph", "x": 32, "y": 44}
        for maan, wrong in (({"d": 0.08}, False), ({"c": 0.24, "d": 0}, False), ({"d": 0.09}, True), ({"b": 3, "d": 0}, False)):
            w = vastu.things({"cheezein": [graph, {"naam": "vakra", "card": "naap.vakra", "par": "graph", "maan": maan}]})
            self.assertEqual(bool(chhaya_film.off_the_model(w, model)), wrong, maan)
        self.assertEqual(chhaya_film.off_the_model(w, None), [])

    def test_code_writes_the_changes_and_each_shot_opens_as_the_last_one_left_it(self):
        from bie.brain import chhaya_film, vastu as v
        maps = {"worlds": {"Limit ki patti": {"type": "cutaway", "picture": "vastu-limit", "at": v.places(LIMIT), "areas": {},
                                              "parts": [], "vastu": LIMIT}, "Sadak": {"at": {"gaadi": [40, 40]}}}}
        chhaya = dict(self.CHHAYA, duniya=self.CHHAYA["duniya"] + [{"naam": "Sadak", "scale": "roz"}], lines=[
            dict(r, karo=self.KARO["lines"][str(r["n"])]) for r in self.CHHAYA["lines"][:1]]
            + [dict(self.CHHAYA["lines"][1], duniya="Sadak", karo=[{"chamke": "gaadi"}])]
            + [dict(self.CHHAYA["lines"][2], karo=self.KARO["lines"]["3"])])
        film, report = chhaya_film.write(chhaya, maps, self.said())
        first, road, last = film["shots"]
        by = lambda shot, naam: next(x for x in shot["vastu"] if x["naam"] == naam)["maan"]
        self.assertEqual(by(first, "Δt patti")["lambai"], 1)
        self.assertEqual([(b["thing"], b["maan"], b["on"]) for b in first["sentences"][0]["badlo"]],
                         [("Δt patti", {"lambai": 0.1}, "taraf")])
        self.assertNotIn("vastu", road)
        self.assertEqual(by(last, "Δt patti")["lambai"], 0.1)             # as line 1 left it
        self.assertEqual([b["maan"] for b in last["sentences"][0]["badlo"]], [{"tak": 0.12, "kadam": 0.02}, {"lambai": 0.01}])
        json.dumps(film)                                                  # the film is plain data
        self.assertEqual(report["karo"], [1, 2, 3])
        self.assertTrue(first["whole"] and last["whole"] and not road.get("whole"))
        self.assertEqual({s["zoom"]["scale"] for s in first["sentences"] + last["sentences"]}, {1.0})   # its ends in view
        from bie.brain import studio_film
        first["sentences"][0]["roman"] = "Dono pal paas aate hain: 2 second se 0.2 second."
        data = studio_film.player_data(film, images={}, audio={}, chapter="", question={})
        self.assertNotIn("when", data["shots"][0]["sentences"][0])         # a graph has its own seconds
        self.assertEqual(set(data["vastu"]), {"naap.rekha", "naap.nishan", "naap.bindu", "naap.patti"})

    def world_of(self, things: list, lines: list) -> list:
        """The sentences of a film whose lines are in a world of these things, as code writes them."""
        from bie.brain import chhaya_film
        chhaya = dict(self.CHHAYA, duniya=[{"naam": n, "scale": "roz"} for n in ("Graph", "Sadak")],
                      lines=[dict({"n": k, "duniya": "Graph", "shape": "graph", "kriya": "", "cheezein": [], "dekhna": ""}, **x)
                             for k, (x, _) in enumerate(lines, 1)])
        flat = lambda: {"type": "photo", "picture": "p", "at": {"ped": [30, 40]}, "areas": {}, "parts": [], "people": []}
        maps = {"worlds": {"Graph": dict(flat(), vastu={"cheezein": things}), "Sadak": flat()}}
        film, report = chhaya_film.write(chhaya, maps, [{"roman": r, "voice": "यह लाइन है।"} for _, r in lines])
        return film["shots"]

    TIKONA = [{"naam": "graph", "card": "naap.graph", "x": 50, "y": 45, "maan": {"x_se": 0, "x_tak": 6, "x_kadam": 1, "y_se": 0, "y_tak": 20,
                                                                                  "y_kadam": 5}},
              {"naam": "tikona", "card": "naap.tikona", "par": "graph", "maan": {"ank": 0}}]

    def test_the_teachers_finger_lights_what_the_line_says(self):
        """Job ph23-b (2.2c, line 25): "upar chadhna Δx hai aur aage badhna Δt" was said over a triangle that stood still."""
        lines = [({"karo": [{"badlo": "tikona", "maan": {"dikhe": 1}, "shabd": "graph"}]}, "Is graph par upar chadhna Δx hai aur aage badhna Δt."),
                 ({"karo": [{"badlo": "tikona", "maan": {"dikhe": 1}, "shabd": "interval"}]}, "Ab interval Δt = 2 s lo, jaise x(Δt) mein.")]
        one, two = [x for s in self.world_of(self.TIKONA, lines) for x in s["sentences"]]
        self.assertEqual([u["bola"] for u in one.get("ungli") or []], ["Δx", "Δt"])
        self.assertNotIn("2", [u["bola"] for u in two.get("ungli") or []])            # not the time axis's own 2

    def test_a_line_that_code_writes_asks_and_answers_as_any_other(self):
        """2.4 g: the first question stood in the corner through the whole second one, whose line code writes."""
        show = lambda word: [{"badlo": "tikona", "maan": {"dikhe": 1}, "shabd": word}]
        lines = [({"karo": show("graph"), "kaam": ["sawaal"]}, "Pehla sawaal: graph kitna upar jaata hai?"), ({"karo": show("lo"), "kaam": ["samjhaana"]}, "Ab ek interval lo."), ({"karo": show("raise"), "kaam": ["samjhaana"]}, "Uski raise dekho."),
                 ({"karo": show("time"), "kaam": ["sawaal"]}, "Doosra sawaal, yaani part (b): isme kitna time lagta hai?"), ({"karo": show("lo"), "kaam": ["samjhaana"]}, "Phir wahi interval lo.")]
        board = [x["board"] for s in self.world_of(self.TIKONA, lines) for x in s["sentences"]]
        self.assertEqual((board[0]["add"], board[3]["add"], board[3]["drop"]), (["Graph kitna upar jaata hai?"], ["Isme kitna time lagta hai?"], ["Graph kitna upar jaata hai?"]))

    PH24 = [{"naam": "graph", "card": "naap.graph", "x": 50, "y": 36, "maan": {"x_se": 2, "x_tak": 6, "x_kadam": 0.5, "y_se": 0, "y_tak": 20,
                                                                             "y_kadam": 2, "chaudai": 64, "unchai": 30}},
            {"naam": "bindu", "card": "naap.bindu", "par": "graph", "maan": {"maan": 2, "uncha": 0, "ank": 0}},
            {"naam": "tikona", "card": "naap.tikona", "par": "graph", "maan": {"dikhe": 0}}]

    def test_the_finger_goes_to_the_axis_the_line_speaks_of(self):
        """Job ph24-a (2.2d, lines 2, 11 and 12): "t = 3 s par", "har 2 m par ek nishaan" over a graph that stood still."""
        show = {"karo": [{"badlo": "bindu", "maan": {"dikhe": 1}, "shabd": "yeh"}]}
        lines = [(show, "Dekho, yeh P₁ hai, t = 3 s par, aur P₂, t = 4.5 s par: 1.5 s ka interval."),
                 (show, "Vertical axis x(m) hai, yeh har 2 m par ek nishaan."), (show, "Ab yeh 5 s ka interval lo, v = 4 m/s.")]
        one, two, three = [x for s in self.world_of(self.PH24, lines) for x in s["sentences"]]
        rings = lambda s: [(x["on"], x["points"][0]) for x in s["sketch"] if x["kind"] == "ring"]
        w = vastu.things({"cheezein": self.PH24})
        self.assertEqual([r[0] for r in rings(one)], ["3", "4.5"])                       # never the bare 1.5 s
        for (_, at), value in zip(rings(one), ("3", "4.5")):
            self.assertAlmostEqual(at[0], vastu.spot(w, f"graph: {value}")[0], delta=0.3)
        self.assertTrue(all(r[1][0] < 20 for r in rings(two)) and len(rings(two)) == 2)   # two marks of the vertical axis
        self.assertEqual([(u["bola"], u["on"]) for u in two["ungli"]], [("x (m)", "x(m)")])
        self.assertEqual(rings(three), [])

    def test_an_axis_is_looked_at_whole(self):
        """Line 33: a closer look at P cut the axis's 20 and its name off the picture."""
        (s,) = [x for sh in self.world_of(self.PH24, [({"karo": [{"camera": "bindu", "shabd": "paas"}]}, "Lines paas aati hain.")]) for x in sh["sentences"]]
        self.assertEqual(s["zoom"]["scale"], 1.0)
        self.assertEqual([x["kind"] for x in s["sketch"]], ["ring"])

    def test_a_change_no_one_sees_is_named(self):
        """Line 20: the slope's triangle got its numbers while it was hidden, so 4 s passed with nothing on the screen."""
        from bie.brain import chhaya_film
        chhaya = {"heading": "", "duniya": [{"naam": "G", "scale": "abstract"}], "lines": [{"n": 1, "duniya": "G", "kriya": "", "dekhna": "x"}]}
        maps = {"worlds": {"G": {}}}
        ask = lambda maan: chhaya_film.karo_problems({"duniya": {"G": {"tasveer": "neela", "cheezein": self.PH24}}, "lines": {"1": [
            {"badlo": "tikona", "maan": maan, "shabd": "slope"}]}}, maps, chhaya, [{"roman": "Iska slope dekho."}])
        self.assertTrue([x for x in ask({"x2": 3}) if "while it is hidden" in x])
        self.assertFalse([x for x in ask({"x2": 3, "dikhe": 1}) if "while it is hidden" in x])

    def test_a_slow_amount_goes_on_while_the_voice_does(self):
        """Line 9: the dot was along the whole curve in 2.6 s of a line of 7, and 4.5 s stood still after it."""
        from bie.brain import studio_film
        dot = {"thing": "bindu", "maan": {"maan": 6}, "at": 0.8, "ms": 2600, "dheere": True}
        said = "Isliye har t ke upar curve ka ek hi point hai, kyunki ek pal mein gaadi ek hi position par ho sakti hai."
        alone = studio_film.in_the_line([dot], 7.2, said)[0]
        self.assertGreater(alone["ms"], 5000)
        self.assertLess(alone["at"] + alone["ms"] / 1000, 7.2)
        self.assertEqual(studio_film.in_the_line([dot], 7.2, said, [4.0])[0]["ms"], 2600)              # a mark comes at 4 s: no quiet to fill
        self.assertEqual(studio_film.in_the_line([dict(dot, dheere=False)], 7.2, said)[0]["ms"], 2600)

    def test_a_world_that_comes_back_opens_as_its_line_needs_it(self):
        """Job ph23-b (2.2c, line 29): the scale and the chord of an earlier shot were undone one by one under the new line."""
        back = {"karo": [{"badlo": "tikona", "maan": {"dikhe": 0}, "shabd": "Ab"}, {"badlo": "graph", "maan": {"x_tak": 8}, "shabd": "time"}]}
        shots = self.world_of(self.TIKONA, [({"karo": [{"chamke": "graph", "shabd": "graph"}]}, "Is graph ko dekho."),
                                            ({"duniya": "Sadak", "shape": "photo", "karo": [{"chamke": "ped", "shabd": "ped"}]}, "Yeh ped dekho."),
                                            (back, "Ab hamein is time par velocity chahiye.")])
        self.assertEqual(len(shots), 3)
        self.assertEqual({t["naam"]: t["maan"].get("dikhe") for t in shots[2]["vastu"]}["tikona"], 0)
        self.assertEqual([b["maan"] for b in shots[2]["sentences"][0]["badlo"]], [{"x_tak": 8}])      # what the line does, it does

    def test_rings_down_a_road_do_not_lie_on_each_other(self):
        karo = [{"chamke": f"{k} m", "shabd": w} for k, w in ((1, "ek"), (2, "do"), (3, "teen"))]
        rekha = [{"naam": "sadak", "card": "naap.rekha", "x": 50, "y": 50, "maan": {"se": 0, "tak": 30, "kadam": 5}}]
        for k, e in enumerate(karo, 1):
            e["chamke"] = f"sadak: {k}"
        shots = self.world_of(rekha, [({"karo": karo}, "Kadam ek, do aur teen hain.")])
        rings = [x["points"] for x in shots[0]["sentences"][0]["sketch"] if x["kind"] == "ring"]
        self.assertEqual(len(rings), 3)
        self.assertLess(2 * abs(rings[0][1][0] - rings[0][0][0]), abs(rings[1][0][0] - rings[0][0][0]) + 1.7)

    def test_no_ring_goes_over_a_face(self):
        """Job ph21-a: "Zeno chamke" put a gold ring on his face; now his name comes there, and other things keep their ring."""
        from bie.brain import chhaya_film
        maps = {"worlds": {"Yunan": {"type": "photo", "picture": "yunan", "at": {"Zeno": [60, 40], "sikka": [20, 70]}, "areas": {}, "parts": [],
                                     "people": [{"face": [60, 34]}]}}}
        chhaya = dict(self.CHHAYA, duniya=[{"naam": "Yunan", "scale": "roz"}], lines=[
            {"n": 1, "duniya": "Yunan", "shape": "photo", "kriya": "", "cheezein": [], "dekhna": "Zeno", "karo": [{"chamke": "Zeno", "shabd": "Zeno"}]},
            {"n": 2, "duniya": "Yunan", "shape": "photo", "kriya": "", "cheezein": [], "dekhna": "sikka", "karo": [{"chamke": "sikka", "shabd": "sikka"}]}])
        film, _ = chhaya_film.write(chhaya, maps, [{"roman": "Yeh sawaal Zeno ne poocha.", "voice": "यह लाइन है।"},
                                                   {"roman": "Uske paas ek sikka tha.", "voice": "यह लाइन है।"}])
        one, two = [x for s in film["shots"] for x in s["sentences"]]
        self.assertFalse([k for k in one.get("sketch") or [] if k.get("kind", k.get("type")) == "ring"], one.get("sketch"))
        self.assertIn("Zeno", [p["label"] for p in one["pins"]])
        self.assertTrue(two["sketch"])

    def test_a_big_word_stands_clear_and_goes_with_its_line(self):
        """The same preview, L23 to L30: LIMIT stayed for seven lines and INFINITESIMALLY SMALL came down on the mark."""
        from bie.brain import chhaya_film, vastu as v
        maps = {"worlds": {"Limit ki patti": {"type": "cutaway", "picture": "x", "at": v.places(LIMIT), "vastu": LIMIT}}}
        chhaya = dict(self.CHHAYA, lines=[dict(self.CHHAYA["lines"][0], karo=[{"bada": "LIMIT"}]),
                                          dict(self.CHHAYA["lines"][1], karo=[{"chamke": "Limit ka nishaan"}])])
        film, _ = chhaya_film.write(chhaya, maps, self.said()[:2])
        a, b = [s for sh in film["shots"] for s in sh["sentences"]]
        self.assertEqual([(w["text"], w["do"]) for w in a["words"] + b["words"]], [("LIMIT", "show"), ("LIMIT", "gone")])
        self.assertLess(a["words"][0]["y"], 14)


class LaidInTheRun(unittest.TestCase):
    def test_the_worlds_ground_is_made_by_code_and_the_eyes_have_nothing_to_find(self):
        import vm_claude_film
        with tempfile.TemporaryDirectory() as d:
            work = Path(d)
            self.assertEqual(vm_claude_film.lay_things(work), {})         # no form: nothing changes
            (work / "karo.json").write_text(json.dumps(InTheFixedForm.KARO, ensure_ascii=False), encoding="utf-8")
            (work / "maps.json").write_text(json.dumps({"worlds": {"Limit ki patti": {"picture": "limit-patti", "at": {"3.84": [26, 33]},
                                            "parts": [{"id": "dt_patti", "box": [1, 2, 3, 4]}]}}}), encoding="utf-8")
            (work / "pictures.json").write_text(json.dumps({"pictures": [{"id": "limit-patti", "prompt": "x"}],
                                                            "shots": {"S1": "limit-patti", "S2": "sadak"}}), encoding="utf-8")
            (work / "shots.json").write_text(json.dumps([{"id": "S1", "world": "Limit ki patti"}, {"id": "S2", "world": "Sadak"}]),
                                             encoding="utf-8")
            self.assertEqual(vm_claude_film.lay_things(work), {"worlds": {"Limit ki patti": 5}})
            world = json.loads((work / "maps.json").read_text(encoding="utf-8"))["worlds"]["Limit ki patti"]
            shots = json.loads((work / "pictures.json").read_text(encoding="utf-8"))["shots"]
            self.assertEqual((world["picture"], world["parts"], shots), ("vastu-limit-ki-patti", [], {"S1": "vastu-limit-ki-patti", "S2": "sadak"}))
            self.assertNotIn("3.84", world["at"])
            self.assertTrue((work / "pictures" / "vastu-limit-ki-patti.png").exists())

    def test_the_makers_task_names_every_card_and_its_json_can_be_read(self):
        import vm_claude_film
        task = vm_claude_film.karo_task(Path("/w"))
        for card in vastu.film_cards():
            self.assertIn(f"- {card}:", task)
        self.assertNotIn("{{", task)
        some = vm_claude_film.karo_task(Path("/w"), ["Limit ki patti", "v–t graph"])
        self.assertIn("Limit ki patti; v–t graph", some)
        self.assertNotIn("does not begin", some)
        self.assertFalse(vm_claude_film.FRESH_CARDS)                       # off until a BIE run with the cards meets its bar
        self.assertEqual(json.loads(task.strip().splitlines()[-2].replace(", ...]", "]"))["schema"], "bie.karo/1")


if __name__ == "__main__":
    unittest.main()
