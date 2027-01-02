"""The course studio, stage 2 (Navin, 18 November 2026): one film per approved question, checked by code (said = shown,
safe SVG, coverage of the question's points) and turned into a phone film. Offline: fake maker, fake pictures, fake voice."""
from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import codex_vm  # noqa: E402
import vm_studio  # noqa: E402
from bie.brain import studio, studio_film, studio_script  # noqa: E402
from bie.brain.pages import Block, Page  # noqa: E402
from bie.model_gateway.live.messages import strict_ready  # noqa: E402

def png_bytes():
    import io
    from PIL import Image
    buffer = io.BytesIO()
    Image.new("RGB", (32, 18), (40, 120, 60)).save(buffer, "PNG")
    return buffer.getvalue()
QUESTION = {"id": "q01", "question": "Ek hi hawa kahin baadh aur kahin sookha kyun laati hai?", "hook": "Mumbai bheega, Pune sookha.",
            "points": [{"block_ids": ["p0001-b0002"], "point": "Hawa pahaad par chadhkar barasti hai", "kind": "process"},
                       {"block_ids": ["p0001-b0003"], "point": "Doosri taraf vrishti chhaya", "kind": "cause_effect"}],
            "film": {"length": "short", "showing_moment": "Hawa ka gola Ghat par chadhta hai"},
            "game_stage": {"mechanic": "drag_to_target", "idea": "Gole ko Ghat par kheencho"}}
SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 56"><defs><linearGradient id="g"><stop offset="0"/>'
       '</linearGradient></defs><rect width="100" height="56" fill="#eef"/><path id="slope" d="M0 50 L50 10 L100 50"/>'
       '<circle id="cloud" cx="40" cy="12" r="6"/>' + "".join(f'<circle cx="{5 + i * 9}" cy="52" r="2"/>' for i in range(10))
       + '</svg>')


def sentence(roman, voice, pins=(), focus=(), moves=(), grows=(), fuses=(), scale=1.1):
    return {"roman": roman, "voice": voice, "pins": [{"label": p, "x": 40, "y": 30} for p in pins],
            "arrows": [{"points": [[10, 60], [40, 30]], "label": "hawa"}], "effects": [],
            "focus": list(focus), "zoom": {"x": 50, "y": 50, "scale": scale},
            "moves": list(moves), "grows": list(grows), "fuses": list(fuses)}


CLOUDS = {"what": "drop", "colour": "blue", "label": "hawa", "points": [[10, 80], [35, 45], [55, 25]], "count": 6,
          "ms": 2600, "loop": True}


def film():
    return {"title": "Ghat aur baarish", "look": "Monsoon greens, wet stone, soft grey light, low aerial camera", "shots": [
        {"id": "s1", "title": "Ghat ki deewar", "key": "Hawa chadhti hai, baarish hoti hai", "covers": [0],
         "visual": {"type": "photo", "image_prompt": "Photorealistic wide view of the green Western Ghats escarpment in the "
                    "July monsoon with dark clouds on the windward slope and waterfalls", "svg": ""},
         "dive": {"x": -1, "y": -1},
         "sentences": [sentence("Yeh Ghat ki deewar baarish kyun rokti hai? Aaiye jaante hain.", "यह घाट की दीवार बारिश क्यों रोकती है? आइए जानते हैं।", ["Ghat"]),
                       sentence("Hawa yahan chadhkar thandi hoti hai aur barasti hai.", "हवा यहाँ चढ़कर ठंडी होती है और बरसती है।",
                                moves=[CLOUDS], scale=1.8)]},
        {"id": "s2", "title": "Kaat", "key": "Doosri taraf sookha", "covers": [1],
         "visual": {"type": "diagram", "image_prompt": "", "svg": SVG},
         "dive": {"x": 55, "y": 25},
         "sentences": [sentence("Ab pahaad ka kaat dekhiye, baadal upar.", "अब पहाड़ का काट देखिए, बादल ऊपर।", ["baadal"], ["cloud"]),
                       sentence("Doosri taraf utarti hawa sookhi rehti hai.", "दूसरी तरफ़ उतरती हवा सूखी रहती है।", [], ["slope"],
                                moves=[dict(CLOUDS, label="", loop=False)])]}]}


class FakeClient:
    def __init__(self, answers):
        self.answers = list(answers)
        self.images = 0

    def chat(self, *, model, messages, schema=None):
        return {"content": json.dumps(self.answers.pop(0), ensure_ascii=False), "usage": {"input_tokens": 10, "output_tokens": 5}}

    def generate_image(self, prompt, out, model=None):
        assert "No text" in prompt
        self.images += 1
        Path(out).write_bytes(png_bytes())
        return {"file": Path(out).name}


class FakeVoice:
    def say(self, text):
        return {"uri": "data:audio/mpeg;base64,AAAA", "dur": 2.0}


class FilmChecks(unittest.TestCase):
    def test_schema_strict(self):
        self.assertTrue(strict_ready(studio_film.SCHEMA))

    def test_good_film_passes(self):
        self.assertEqual(studio_film.problems(film(), QUESTION), [])

    def test_pin_not_spoken_and_bad_svg_and_coverage(self):
        bad = film()
        bad["shots"][0]["sentences"][0]["pins"][0]["label"] = "Thar"
        bad["shots"][1]["visual"]["svg"] = '<svg viewBox="0 0 1 1"><script>alert(1)</script></svg>'
        bad["shots"][1]["covers"] = []
        found = " | ".join(studio_film.problems(bad, QUESTION))
        self.assertIn("not spoken", found)
        self.assertIn("banned element", found)
        self.assertIn("points 1", found)

    def test_devanagari_voice_needed(self):
        bad = film()
        bad["shots"][0]["sentences"][1]["voice"] = "Hawa chadhti hai"
        self.assertIn("Devanagari", " ".join(studio_film.problems(bad, QUESTION)))


class FilmMotion(unittest.TestCase):
    """Navin, 19 November 2026: the Campbell 17 film's motion (what travels is shown travelling, the camera pushes in)."""

    def test_motion_is_checked(self):
        bad = film()
        first = bad["shots"][0]["sentences"][1]
        first["moves"] = [dict(CLOUDS, points=[[10, 180]], count=40, ms=50, label="Thar")]
        first["grows"] = [{"points": [[5, 5]], "label": "", "ms": 100}]
        first["fuses"] = [{"x": 50, "y": 50, "label": ""}]
        first["zoom"]["scale"] = 3
        bad["shots"][0]["dive"] = {"x": 20, "y": 20}
        found = " | ".join(studio_film.problems(bad, QUESTION))
        for text in ("2 to 6 points", "count is 1 to 12", "ms is 800 to 8000", "'Thar' is not spoken", "2 to 8 points",
                     "grow's ms", "needs its label", "zoom.scale must be 1.0 to 2.2", "first shot cannot dive"):
            self.assertIn(text, found)

    def test_short_labels_are_spoken_by_their_names(self):
        # Q14 remake (20 November 2026): every 'H+' label on a move was refused though the sentence said protons
        def found(label, said):
            move = dict(CLOUDS, points=[[10, 10], [40, 40]], count=4, ms=2000, label=label)
            return " ".join(studio_film.motion_problems({"moves": [move]}, studio_film._tokens(said), "s1 sentence 1"))
        self.assertNotIn("not spoken", found("H+", "Protons lumen se stroma mein laut-te hain"))
        self.assertNotIn("not spoken", found("Pi", "ADP aur Pi CF1 tak aate hain"))
        self.assertNotIn("not spoken", found("CO2", "Rubisco CO2 ko pakadta hai"))
        self.assertIn("'H+' is not spoken", found("H+", "Paani neeche behta hai"))

    def test_a_film_without_motion_is_sent_back(self):
        still = film()
        for shot in still["shots"]:
            for line in shot["sentences"]:
                line["moves"], line["grows"], line["fuses"] = [], [], []
        self.assertIn("show what travels travelling", " ".join(studio_film.problems(still, QUESTION)))

    def test_player_plays_motion(self):
        page = Path(ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for hook in ("addMove", "addGrow", "addFuse", "camTo", "toScreen", "s.dive", "SPRITE_SCALE", "/*__FILM__*/null"):
            self.assertIn(hook, page)

    def test_player_keeps_diagram_words_readable(self):
        """The first Photosynthesis films (19 Nov 2026) showed three faults on diagram shots: a zoom cut words at the frame
        edge, highlighted words got a thick red outline, and moving sprites passed over words. The player now keeps the
        diagram's words on their own top layer, fades a word the frame cuts, and highlights words without an outline."""
        page = Path(ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn(".svg text.lit,.svg .lit text{stroke:none!important", page)
        self.assertNotIn(".svg .lit{filter:drop-shadow(0 0 6px #e8a93a);stroke", page)
        self.assertIn(".svg.base svg text{visibility:hidden}", page)
        self.assertIn(".svg.tl svg text.cut{opacity:0}", page)
        build = page[page.index("function build(i)"):page.index("function show(i,k,viaDive)")]
        self.assertIn("'svg base'", build)
        self.assertLess(build.index("worldLayers()"), build.index("textLayer()"))   # words go above the sprite layer
        layer = page[page.index("function textLayer()"):page.index("function edgeCut(now)")]
        self.assertIn("e.dataset.oid=e.id;e.removeAttribute('id')", layer)          # ids stay unique in the page
        self.assertIn("[data-oid=", page)                                           # a highlight reaches the top words
        self.assertIn("const KADAM=[camStep,edgeCut,", page)
        self.assertIn("words:texts.length,cut:", page)

    def test_cutaway_is_an_ai_picture_in_cutaway_style(self):
        shot = {"visual": {"type": "cutaway", "image_prompt": "The inside of a mature ovule", "svg": ""}}
        self.assertIn("transparent cross-section", studio_film.image_prompt(shot, "", "glossy"))   # glossy (23 Nov 2026)
        self.assertIn("Realistic scientific render", studio_film.image_prompt(shot))   # his hybrid look again (24 Nov 2026)
        data = studio_film.player_data(film(), images={}, audio={}, chapter="Monsoon", question=QUESTION)
        self.assertEqual(data["shots"][1]["dive"], {"x": 55, "y": 25})
        self.assertIsNone(data["shots"][0]["dive"])
        self.assertEqual(data["shots"][0]["sentences"][1]["moves"][0]["what"], "drop")


REACT = {"inputs": [{"what": "CO2", "from": [10, 20]}, {"what": "RuBP", "from": [20, 80]}], "at": [50, 50],
         "outputs": [{"what": "3-PGA", "to": [70, 40]}, {"what": "3-PGA", "to": [70, 60]}], "label": "CO2 + RuBP → 3-PGA",
         "ms": 4000, "loop": False}
CALVIN = {"x": 55, "y": 50, "rx": 22, "ry": 30, "label": "Calvin cycle", "carriers": 2, "ms": 14000, "stations": [
    {"at": 300, "label": "fixation", "becomes": "3-PGA", "takes": ["CO2"], "gives": []},
    {"at": 90, "label": "reduction", "becomes": "G3P", "takes": ["ATP"], "gives": []},
    {"at": 200, "label": "regeneration", "becomes": "RuBP", "takes": [], "gives": []}]}
# the whole cycle in one wheel puts 8 different molecules on screen at once (the Q14 ending, 20 November 2026: "khichdi")
CALVIN_BUSY = dict(CALVIN, stations=[
    {"at": 300, "label": "fixation", "becomes": "3-PGA", "takes": ["CO2"], "gives": []},
    {"at": 90, "label": "reduction", "becomes": "G3P", "takes": ["ATP", "NADPH"], "gives": ["ADP", "NADP+", "G3P"]},
    {"at": 200, "label": "regeneration", "becomes": "RuBP", "takes": ["ATP"], "gives": ["ADP"]}])


def living_film():
    """A two-shot film in the living style: the stroma picture, a reaction and the Calvin cycle turning."""
    f = film()
    f["shots"][1]["visual"] = {"type": "cutaway", "image_prompt": "The inside of a chloroplast: stacked thylakoid discs at the "
                               "left, open fluid stroma in the centre and right, membranes with depth", "svg": ""}
    f["shots"][1]["sentences"] = [
        sentence("Stroma mein CO2 aata hai, par 3-PGA kaise banta hai? Dekhiye, RuBP se judkar 3-PGA banta hai.",
                 "स्ट्रोमा में CO2 आता है, पर 3-PGA कैसे बनता है? देखिए, RuBP से जुड़कर 3-PGA बनता है।"),
        sentence("Calvin cycle ghoomta hai: fixation, reduction aur regeneration.", "केल्विन साइकिल घूमता है: फ़िक्सेशन, रिडक्शन और रीजनरेशन।"),
        sentence("Fixation par CO2 judta hai aur 3-PGA banta hai.", "फ़िक्सेशन पर CO2 जुड़ता है और 3-PGA बनता है।"),
        sentence("Reduction par ATP lagta hai aur G3P banta hai.", "रिडक्शन पर ATP लगता है और G3P बनता है।"),
        sentence("Regeneration par RuBP wapas banta hai.", "रीजनरेशन पर RuBP वापस बनता है।")]
    f["shots"][1]["sentences"][0]["reacts"] = [dict(REACT)]
    f["shots"][1]["sentences"][1]["cycles"] = [dict(CALVIN)]
    return f


class LivingFilm(unittest.TestCase):
    """Navin, 20 November 2026, on the first three Photosynthesis films: they felt like slides, the stroma was a box with
    "CO2 fixation" written in it, and no voice reached him. One world, processes happening on AI pictures, molecules from
    BIE's kit, reactions and cycles seen happening, and a voice that plays."""

    def test_living_film_passes_and_carries_its_kit(self):
        self.assertEqual(studio_film.problems(living_film(), QUESTION), [])
        data = studio_film.player_data(living_film(), images={}, audio={}, chapter="Photosynthesis", question=QUESTION)
        self.assertEqual(set(data["kit"]["molecules"]), {"CO2", "RuBP", "3-PGA", "G3P", "ATP"})
        self.assertIn("C", data["kit"]["elements"])
        self.assertEqual(data["shots"][1]["sentences"][1]["cycles"][0]["stations"][1]["takes"], ["ATP"])

    def test_slides_are_sent_back(self):
        bad = film()
        bad["look"] = ""
        bad["shots"][0]["sentences"][0]["roman"] = "Yeh Ghat ki deewar hai."
        third = json.loads(json.dumps(bad["shots"][1]))
        third["id"], third["dive"] = "s3", {"x": -1, "y": -1}
        bad["shots"][1]["dive"] = {"x": -1, "y": -1}
        for line in third["sentences"]:
            line["moves"] = []
        bad["shots"].append(third)
        found = " | ".join(studio_film.problems(bad, dict(QUESTION, film={"length": "long", "showing_moment": "x"})))
        for text in ("2 shots cut instead of diving", "2 diagram shots", "first sentence must be the question",
                     "look is missing", "nothing moves in s3", "sentences move"):
            self.assertIn(text, found)

    def test_reacts_and_cycles_are_checked(self):
        bad = living_film()
        react = bad["shots"][1]["sentences"][0]["reacts"][0]
        react["inputs"] = react["inputs"] * 3          # six: more than a fat's glycerol and three fatty acids
        react["ms"], react["label"] = 100, "Glucose sugar"
        cycle = bad["shots"][1]["sentences"][1]["cycles"][0]
        cycle.update(x=90, rx=30, carriers=9, ms=1000)
        cycle["stations"] = [dict(cycle["stations"][0], label="carboxylation", takes=["unobtainium"])]
        found = " | ".join(studio_film.problems(bad, QUESTION))
        for text in ("1 to 3 inputs", "react's ms is 1500 to 9000", "react label 'Glucose sugar' is not spoken",
                     "must sit inside the picture", "1 to 4 carriers", "one lap", "2 to 5 stations",
                     "must be sprites or kit molecules", "station label 'carboxylation' is not spoken"):
            self.assertIn(text, found)

    def test_kit_molecules_are_well_formed(self):
        kit = json.loads((ROOT / "bie" / "brain" / "molecule_kit.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(kit["molecules"]), 18)
        for name in ("ATP", "ADP", "NADPH", "NADP+", "CO2", "RuBP", "3-PGA", "G3P", "glucose", "H+", "H2O", "O2", "PEP", "OAA",
                     "malate", "pyruvate"):
            self.assertIn(name, kit["molecules"])
            self.assertIn(name, studio_film.ACTORS)
        for name, spec in kit["molecules"].items():
            for part in spec["parts"]:
                self.assertIn(part[0], "bargto", (name, part))      # o: an atom's electron orbit (H, 1 December 2026)
                if part[0] in "ar":
                    self.assertIn(part[1], kit["elements"], (name, part))
        carbons = lambda n: sum(1 for p in kit["molecules"][n]["parts"] if p[0] == "a" and p[1] == "C")
        self.assertEqual((carbons("RuBP"), carbons("3-PGA"), carbons("G3P"), carbons("OAA")), (5, 3, 3, 4))  # count the carbons

    def test_pictures_share_the_film_look(self):
        shot = {"visual": {"type": "cutaway", "image_prompt": "The inside of a chloroplast: thylakoids and stroma", "svg": ""}}
        prompt = studio_film.image_prompt(shot, "emerald thylakoids, amber stroma glow")
        self.assertIn("Same look as the other pictures of this film: emerald thylakoids", prompt)
        self.assertIn("No text", prompt)

    def test_a_structure_is_coloured_only_on_the_pictures_that_show_it(self):
        # Q14 remake (20 November 2026): "ATP synthase: violet CF1 head" in the shared look put ATP synthase on the cell
        # picture, one scale too early; its colours now go only to pictures whose prompt names it
        look = ("Continuous photoreal journey, 16:9, golden light aur teal shadows; leaf emerald, cells translucent jade, "
                "thylakoid membrane dark green; ATP synthase: amber CF0 ring, violet six-lobed CF1 head; proton pump copper, H+ gold")
        cell = {"visual": {"type": "cutaway", "image_prompt": "Mesophyll cell with chloroplasts along the wall. No molecular proteins."}}
        membrane = {"visual": {"type": "cutaway", "image_prompt": "The thylakoid membrane with ATP synthase and a proton pump."}}
        at_cell, at_membrane = studio_film.image_prompt(cell, look), studio_film.image_prompt(membrane, look)
        self.assertIn("golden light aur teal shadows", at_cell)
        self.assertIn("cells translucent jade", at_cell)
        for absent in ("ATP synthase", "proton pump", "thylakoid membrane", "H+"):
            self.assertNotIn(absent, at_cell)
        for present in ("ATP synthase: amber CF0 ring", "proton pump copper", "thylakoid membrane dark green", "golden light"):
            self.assertIn(present, at_membrane)
        self.assertNotIn("leaf emerald", at_membrane)

    def test_player_plays_living_films_and_the_voice(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for hook in ("function molecule(name,parent,n,q)", "function addReact(", "function stepReact(", "function addCycle(",
                     "function stepCycle(", "f.type==='spin'", "classList.add('ghost')", "BIEVoice.play(", "BIEVoice.unlock()",
                     "/*__VOICE__*/", "id=\"vnote\"", "addReact(r,", "addCycle(c,", "voice:BIEVoice.state"):
            self.assertIn(hook, page)
        for gone in ("<audio", "blobURL", "au.play()"):
            self.assertNotIn(gone, page)
        voice = (ROOT / "bie" / "brain" / "studio_voice_player.js").read_text(encoding="utf-8")
        for hook in ("decodeAudioData", "createBufferSource", "el.play()", "set('blocked')", "ctx.resume()"):
            self.assertIn(hook, voice)
        play = voice[voice.index("async function play("):]
        self.assertLess(play.index("viaElement(uri"), play.index("viaContext(uri"))   # data: URI first, then Web Audio
        self.assertNotIn("createObjectURL", voice)                                   # no blob: URL a viewer can refuse

    def test_player_keeps_the_first_living_film_tidy(self):
        """What the first living film (Q14, 20 November 2026) showed: tags piled under the Calvin cycle, two ATPs for a
        moment after a react, the next picture growing as a box. The player now declutters tags every frame, hands a
        react's product over to the move that carries it on, fans a station's molecules out, and keeps the lens round."""
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn(",declutter,", page[page.index("const KADAM=["):page.index("function tick(now)")])
        self.assertIn("g.mtag", page[page.index("function declutter("):])
        self.assertIn("{class:'mtag'}", page[page.index("function molecule("):page.index("function declutter(")])
        for who, level in (("q.becomes,'gold',wsvg),3)", "carrier"), ("sprite(m.what,m.colour,wsvg,0,m.gino),1)", "move"),
                           ("sprite(w,'gold',wsvg),0)", "flyer")):
            self.assertIn(who, page, level)
        sentence = page[page.index("function sentence(k)"):page.index("function speak(")]
        self.assertLess(sentence.index("handOff(t.moves"), sentence.index("addMove(m,"))
        self.assertIn("o.goneAt&&now>=o.goneAt", page[page.index("function stepReact("):])
        cycle = page[page.index("function stepCycle("):page.index("function tick(")]
        self.assertIn("away(q,13+j*2,-1,j)", cycle)    # takes come in from the side the carrier comes from, fanned
        self.assertIn("away(q,12+j*2,1,j)", cycle)     # gives leave to the side it goes to, fanned
        show = page[page.index("function show("):page.index("function sentence(")]
        self.assertIn("camTo(50,50,1,ms*.78)", show)   # the picture fills the frame before the lens opens to the corners
        self.assertIn("lens(u<.78?18+ease(u/.78)*22:", show)

    def test_player_names_only_what_is_said_now(self):
        """Navin on 11.6.2a (23 November 2026, "steps clear na dikhe ... to kya khichdi pakti hai"): thirteen names stood on
        one line's picture, ATP, NADPH and O2 twice each (the molecule's own tag and a pin at the end of its move). A
        molecule that carries its name gets no second label. Navin on r2 of 11.6.3b (24 November 2026, "labelling bahut
        jyada kam ho gayi hai"): an earlier line's labels stay on the shot, quieter. Rule G2 (Navin, 29 November 2026,
        demos on 11.6.3 b-s3: "khali gola rakhne ka bhi koi fayda nahi", "ps1 agar structure ke upar chhote akshro mein bana
        rahe"; "haan yahi matlb tha", "theek laga"): after its line a structure's name stays as small white letters right
        on the structure, in its short form, with no box, line or ring; a moving thing's name leaves after its line; no
        limit of eight."""
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        move = page[page.index("function addMove("):page.index("function addGrow(")]
        self.assertIn("m.label&&!tagSays(m.what,m.label)", move)
        self.assertIn("moving:moverName(m.what,m.label),short:m.ls||''", move)
        self.assertIn("function tagSays(what,label)", page)
        self.assertIn("const MAX_LABELS=40;", page)
        add = page[page.index("function addLabel("):page.index("function placeLabels(")]
        self.assertIn("labels.length<=MAX_LABELS", add)
        self.assertIn("if(l.moving){dropLabel(l);l.gone=true;return;}", add)          # a moving thing's name leaves
        self.assertIn("l.box.classList.add('old');MK.fill(l.box,l.short||l.text);", add)
        self.assertIn("l.lead.classList.add('oldl');l.dot.classList.add('oldd')", add)    # no line, no ring
        self.assertIn("same.box.classList.remove('old');MK.fill(same.box,same.text)", add)   # said again: whole, bright
        self.assertIn(".pin.old{background:transparent", page)
        self.assertIn(".lead.oldl,.dot.oldd{opacity:0!important}", page)
        place = page[page.index("function placeLabels("):page.index("// --- arrows and effects")]
        self.assertIn("else if(l.box.classList.contains('old')){l.box.style.left=sx+'%'", place)   # right on its place
        sentence = page[page.index("function sentence(k)"):page.index("function speak(")]
        self.assertLess(sentence.index("labelRound++;retireLabels();"), sentence.index("addLabel(p.t"))

    def test_maker_names_the_colours_of_repeated_structures(self):
        self.assertIn("names\n  the colour of every structure that is seen in more than one picture", studio_film.INSTRUCTIONS)


# --- every book line taught (Navin, 20 November 2026, on the first living film, Q14) -----------------------------------

def page(number, blocks):
    return Page(number=number, blocks=tuple(Block(id=f"p{number:04d}-b{i:04d}", text=text, box=box)
                                            for i, (text, box) in enumerate(blocks, 1)))


LINE = lambda y: (0.30, y, 0.90, y + 0.013)
PAGES = [
    page(11, [("PHOTOSYNTHESIS IN HIGHER PLANTS 141", (0.1, 0.10, 0.9, 0.11)),
              ("Figure 11.7 ATP synthesis through chemiosmosis", (0.1, 0.12, 0.5, 0.13)),
              ("Hence protons gather in the lumen and the pH", LINE(0.18)),
              ("falls. Why are we so interested in the proton gradient? The", LINE(0.20)),
              ("gradient is broken down when protons move to the stroma through the", LINE(0.22)),
              ("2024-25", (0.4, 0.95, 0.6, 0.96))]),
    page(12, [("142 BIOLOGY", (0.1, 0.10, 0.9, 0.11)),
              ("channel of the CF of the ATP synthase. Water splits as H O on the inner side.", LINE(0.15)),
              ("0", (0.405, 0.157, 0.41, 0.166)),
              ("The ATP is used to fix CO in the stroma.", (0.30, 0.20, 0.70, 0.213)),
              ("2", (0.543, 0.207, 0.548, 0.216))]),
]
WANTED = ["p0011-b0002", "p0011-b0004", "p0011-b0005", "p0012-b0002", "p0012-b0004"]


def taught_film(teaches, beyond=("",) * 4):
    """The Monsoon film reused with the book lines it teaches (only the bookkeeping matters here)."""
    f = film()
    f["shots"][0]["sentences"][1]["roman"] = "Hawa Ghats par chadhkar thandi hoti hai (cools) aur barasti hai."
    f["shots"][1]["sentences"][1]["roman"] = "Doosri side par utarti hawa sookhi rehti hai."
    lines = [s for shot in f["shots"] for s in shot["sentences"]]
    for s, n, b, part in zip(lines, teaches, beyond, ("hook", "concept", "prerequisite", "use")):
        s["teaches"], s["beyond"], s["part"] = list(n), b, part
    return f


BOOK_Q = dict(QUESTION, book_lines=[
    {"n": 1, "text": "The wind climbs the Ghats and cools.", "page": "141", "blocks": ["p0001-b0002"]},
    {"n": 2, "text": "Air coming down the other side stays dry.", "page": "142", "blocks": ["p0001-b0003"]}],
    chapter_terms=frozenset(studio.chapter_terms(PAGES)))


class BookLines(unittest.TestCase):
    """Navin, 20 November 2026: "video ki script jo teacher samjha raha hai usse har baat cover honi chahiye" and "tum mujhe
    batao is video se NCERT ka konsa text clear hota hai". The film is checked line by line against the book."""

    def test_book_lines_are_whole_sentences_with_their_printed_page(self):
        lines = studio.book_lines(PAGES, WANTED)
        texts = [line["text"] for line in lines]
        self.assertEqual(texts[0], "Figure 11.7 ATP synthesis through chemiosmosis")          # a caption is its own line
        self.assertIn("Why are we so interested in the proton gradient?", texts)
        self.assertFalse([t for t in texts if t.startswith("Hence")], texts)                # mostly another question's line
        joined = [t for t in texts if t.startswith("The gradient is broken down")][0]       # across lines and a page break
        self.assertTrue(joined.endswith("through the channel of the CF0 of the ATP synthase."), joined)  # subscript put back
        self.assertIn("The ATP is used to fix CO2 in the stroma.", texts)
        self.assertNotIn("2024-25", " ".join(texts))
        self.assertNotIn("BIOLOGY", " ".join(texts))
        self.assertEqual([line["page"] for line in lines][:2], ["141", "141"])
        self.assertEqual(lines[-1]["page"], "142")
        self.assertEqual([line["n"] for line in lines], list(range(1, len(lines) + 1)))
        self.assertEqual(studio.book_lines(PAGES, []), [])

    def test_a_follow_up_line_without_key_words_is_taught_by_the_sentence_that_lists_it(self):
        # Photosynthesis q08 (batch 2, 21 November 2026): "If yes, which one?" has no key word, so asking for its key
        # words could never be met; the film spent all 5 rounds on it
        self.assertEqual(studio_film._content_words("If yes, which one?"), set())
        self.assertEqual(studio_film._content_words("Let us see how this happens."), set())       # the book talking
        self.assertEqual(studio_film._content_words("You are definitely right."), set())          # to the reader
        question = dict(BOOK_Q, book_lines=[dict(BOOK_Q["book_lines"][0]), {"n": 2, "text": "If yes, which one?", "page": "1"}])
        self.assertEqual(studio_film.book_problems(taught_film([[], [1], [], [2]]), question), [])
        self.assertIn("book line B2 is not taught", " | ".join(studio_film.book_problems(taught_film([[], [1], [], []]), question)))

    def test_terms_the_chapter_never_uses(self):
        known = studio.chapter_terms(PAGES)
        self.assertEqual(studio.unknown_terms("G3P banta hai; CO2, H2O, CF0 aur ATP chapter ke hain, Pi bhi", known), ["G3P"])
        self.assertEqual(studio.unknown_terms("Ab RuBP aur G3P", known), ["RuBP", "G3P"])

    def test_every_book_line_is_taught_with_its_words(self):
        good = taught_film([[], [1], [], [2]])
        self.assertEqual(studio_film.problems(good, BOOK_Q), [])
        found = " | ".join(studio_film.problems(taught_film([[], [1], [], []]), BOOK_Q))
        self.assertIn("book line B2 is not taught: Air coming down the other side stays dry.", found)
        found = " | ".join(studio_film.problems(taught_film([[2], [1], [], [9]]), BOOK_Q))
        self.assertIn("none of its key words is spoken", found)                             # B2 claimed by the opening question
        self.assertIn("teaches B9, but the book lines are B1 to B2", found)
        bad = taught_film([[], [1], [], [2]])
        del bad["shots"][0]["sentences"][0]["teaches"]
        self.assertIn("teaches is missing", " ".join(studio_film.problems(bad, BOOK_Q)))
        rich = taught_film([[], [1], [], [2]], beyond=("a", "b", "c", "d"))                  # beyond the book: welcome
        self.assertEqual(studio_film.problems(rich, BOOK_Q), [])
        flat = taught_film([[], [1], [], [2]])
        for s in flat["shots"][1]["sentences"]:
            s["part"] = "concept"
        found = " | ".join(studio_film.problems(flat, BOOK_Q))
        self.assertIn("no sentence is a prerequisite", found)
        self.assertIn("no sentence is a use", found)
        self.assertEqual(studio_film.problems(film(), QUESTION), [])                         # without book lines: as before

    def test_words_are_free_and_only_listed(self):
        """Navin, 20 November 2026: a strict rule against words outside the book would weaken "humara padhana kaise hai";
        a name the chapter never uses is not sent back, only listed on the review page."""
        free = taught_film([[], [1], [], [2]])
        free["shots"][0]["sentences"][1]["roman"] = "Hawa Ghats par chadhkar thandi hoti hai (cools), jaise G3P ki kahani, aur barasti hai."
        free["shots"][1]["sentences"][1]["moves"] = [dict(CLOUDS, what="G3P", label="", loop=False)]
        self.assertEqual(studio_film.problems(free, BOOK_Q), [])
        html = studio_film.coverage_page(free, BOOK_Q)
        self.assertIn("Kitab se bahar ke shabd (sirf jaankari, film inse rukti nahi): G3P", html)
        self.assertNotIn("Use the book's own names", studio_film.INSTRUCTIONS)
        self.assertIn("Words are free", studio_film.INSTRUCTIONS)

    def test_beyond_notes_are_in_the_course_language(self):
        """The Q14 remake (20 November 2026) wrote its beyond notes in English; Navin reads the review page in Hinglish."""
        system = studio_film.messages(BOOK_Q, course="Class 9", language="Hinglish")[0]["content"]
        self.assertIn("naming what it adds beyond the book, written in\n  Hinglish in Roman script", system)

    def test_one_thing_at_a_time_and_a_wheel_explained_station_by_station(self):
        busy = living_film()
        busy["shots"][1]["sentences"][1]["cycles"] = [dict(CALVIN_BUSY)]
        found = " | ".join(studio_film.problems(busy, QUESTION))
        self.assertIn("8 different molecules on screen at once", found)
        rushed = living_film()
        rushed["shots"][1]["sentences"] = rushed["shots"][1]["sentences"][:2]   # the whole wheel told in one sentence (Q14)
        found = " | ".join(studio_film.problems(rushed, QUESTION))
        self.assertIn("a wheel with 3 stations turns for only 0 sentence(s) after the one that starts it", found)
        vague = living_film()                       # Q14's ending: the stations made 3-PGA, G3P and RuBP, one sentence said it all
        vague["shots"][1]["sentences"][4]["roman"] = "Cycle aise hi chalta rehta hai."
        vague["shots"][1]["sentences"][4]["voice"] = "साइकिल ऐसे ही चलता रहता है।"
        found = " | ".join(studio_film.problems(vague, QUESTION))
        self.assertIn("station 'regeneration' is not explained in a sentence of its own", found)

    def test_maker_gets_numbered_lines_and_the_other_films(self):
        q = dict(BOOK_Q, other_questions=["q02: Baadal kaise bante hain?"])
        user = studio_film.messages(q, course="Class 9", language="Hinglish")[1]["content"]
        self.assertIn("B1 (page 141): The wind climbs the Ghats and cools.", user)
        self.assertIn("Taught in this course's other films (a bridge at most here):\n- q02: Baadal kaise bante hain?", user)
        for rule in ("EVERY BOOK LINE IS TAUGHT", "GO BEYOND THE BOOK WHEREVER IT MAKES THE CONCEPT CLEARER",
                     "THE WHOLE PICTURE", "CONTEXT AND BASICS", "ONE THING AT A TIME", "never invented blobs"):
            self.assertIn(rule, studio_film.INSTRUCTIONS)
        props = studio_film.SCHEMA["properties"]["shots"]["items"]["properties"]["sentences"]["items"]["properties"]
        self.assertIn("teaches", props)
        self.assertIn("beyond", props)
        self.assertEqual(props["part"]["enum"], ["hook", "prerequisite", "concept", "use", "recap"])

    def test_coverage_page_for_navin(self):
        f = taught_film([[], [1], [], []], beyond=("", "", "", "ghaat ki oonchai kitab mein nahi <b>"))
        html = studio_film.coverage_page(f, BOOK_Q, chapter="Monsoon")
        for text in ("1 / 2</b> NCERT lines film mein padhayi gayi", "NCERT page 141, 142", "learner ko nahi dikhta",
                     "✗ nahi padhaya", "Hawa Ghats par chadhkar thandi hoti hai", "ghaat ki oonchai kitab mein nahi &lt;b&gt;",
                     "Film ka dhaancha: sawaal: 1 · pehle ki baat: 1 · concept: 1 · kahan kaam aata hai / asar: 1",
                     '<span class="part">kahan kaam aata hai / asar</span>'):
            self.assertIn(text, html)
        c = studio_film.coverage(f, BOOK_Q)
        self.assertEqual((c["taught"], c["total"], len(c["beyond"])), (1, 2, 1))

    def test_player_is_one_film_not_numbered_slides(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for gone in ('id="dots"', "padStart", "b.textContent=(i+1)"):
            self.assertNotIn(gone, page)
        self.assertIn('id="bar"', page)
        self.assertIn("bar(si,k,playing)", page[page.index("function sentence(k)"):page.index("function speak(")])
        self.assertIn("freezeBar()", page[page.index("function stop()"):])
        self.assertIn("MK.fill($('sc'),s.title||'')", page)                 # the title, its small letters drawn


class LabelsOnThePicture(unittest.TestCase):
    """Navin's Q14 review (20 November 2026): labels sat on the wrong structures ("stroma aur lumen dono pins left ke green
    granum stack par lag gaye"). The maker writes points before the picture exists; a vision call moves them onto it."""

    def shot(self):
        f = living_film()
        s = f["shots"][1]
        s["sentences"][0]["pins"] = [{"label": "stroma", "x": 20, "y": 20}]
        s["sentences"][0]["zoom"] = {"x": 50, "y": 50, "scale": 1.6}
        return f, s

    def test_every_point_is_listed_with_what_it_is(self):
        f, s = self.shot()
        nxt = {"title": "Andar", "dive": {"x": 40, "y": 60}, "visual": {"image_prompt": "close-up of the membrane"}}
        items = studio_film.place_items(s, nxt)
        ids = {i["id"] for i in items}
        for iid in ("s0.pin0", "s0.react0.at", "s0.react0.in0", "s0.react0.out1", "s1.cycle0", "s0.zoom", "dive"):
            self.assertIn(iid, ids)
        pin = next(i for i in items if i["id"] == "s0.pin0")
        self.assertEqual((pin["what"], pin["points"]), ("label 'stroma'", [[20.0, 20.0]]))
        self.assertIn("close-up of the membrane", next(i for i in items if i["id"] == "dive")["what"])
        msgs = studio_film.place_messages(items, {"type": "image", "media_type": "image/jpeg", "data": "AAAA"})
        self.assertEqual(msgs[1]["content"][1]["type"], "image")
        self.assertNotIn('"set"', msgs[1]["content"][0]["text"])
        self.assertTrue(strict_ready(studio_film.PLACE_SCHEMA))

    def test_sound_points_are_written_back_and_bad_ones_refused(self):
        f, s = self.shot()
        nxt = {"title": "Andar", "dive": {"x": 40, "y": 60}, "visual": {"image_prompt": "x"}}
        items = studio_film.place_items(s, nxt)
        result = studio_film.apply_places(items, {"items": [
            {"id": "s0.pin0", "points": [[99, 70]], "visible": True},             # clamped to 97
            {"id": "s0.react0.at", "points": [[61, 44]], "visible": True},
            {"id": "s1.cycle0", "points": [[30, 30], [40, 40]], "visible": True},  # wrong count: refused
            {"id": "dive", "points": [[120, 50]], "visible": True},                # outside the picture: refused
            {"id": "s0.zoom", "points": [[50, 50]], "visible": False},              # unchanged but not in the picture
        ]})
        self.assertEqual(s["sentences"][0]["pins"][0], {"label": "stroma", "x": 97.0, "y": 70.0})
        self.assertEqual(s["sentences"][0]["reacts"][0]["at"], [61.0, 44.0])
        self.assertEqual((s["sentences"][1]["cycles"][0]["x"], nxt["dive"]["x"]), (55, 40))
        self.assertEqual((result["moved"], result["refused"]), (2, 2))
        self.assertEqual(result["missing"], ["camera target: the part this sentence talks about"])

    def test_a_label_the_picture_does_not_show_becomes_a_word_card(self):
        # review task A3 (Navin on g1: words stuck on empty places): a pin the checker cannot see is a card, not a ring
        f, s = self.shot()
        items = studio_film.place_items(s, None)
        result = studio_film.apply_places(items, {"items": [{"id": "s0.pin0", "points": [[20, 20]], "visible": False}]})
        self.assertEqual(result["missing"], ["label 'stroma'"])
        self.assertIs(s["sentences"][0]["pins"][0]["card"], True)
        msgs = studio_film.place_messages(items, {"type": "image", "media_type": "image/jpeg", "data": "AAAA"})
        self.assertNotIn('"miss"', msgs[1]["content"][0]["text"])

    def test_a_failed_call_keeps_the_makers_points(self):
        f, s = self.shot()
        class Broken:
            def chat(self, **kw):
                raise RuntimeError("plan limit")
        result = studio_film.place(Broken(), "m", s, None, {"type": "image", "media_type": "image/jpeg", "data": "AAAA"})
        self.assertEqual(s["sentences"][0]["pins"][0]["x"], 20)
        self.assertIn("plan limit", result["error"])

    def test_the_stage_places_labels_on_each_picture(self):
        with tempfile.TemporaryDirectory() as folder:
            run_dir = Path(folder) / "qrun"
            run_dir.mkdir()
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}), encoding="utf-8")
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01", out=str(Path(folder) / "out"),
                                   pages="", course="Class 9", language="Hinglish", model="", max_rounds=2)
            client = FakeClient([film(), {"items": [{"id": "s0.pin0", "points": [[62, 41]], "visible": True}]}])
            summary = vm_studio.run(args, client=client, load=None, voice_maker=lambda: (FakeVoice(), None))
            self.assertEqual(summary["status"], "ok", summary)
            made = json.loads((Path(folder) / "out" / "films" / "q01.json").read_text(encoding="utf-8"))
            self.assertEqual(made["film"]["shots"][0]["sentences"][0]["pins"][0]["x"], 62.0)
            self.assertEqual(made["placement"]["s1"]["moved"], 1)
            self.assertEqual(summary["films"][0]["points_moved"], 1)
            self.assertIn('"x": 62.0', (Path(folder) / "out" / "films" / "q01.html").read_text(encoding="utf-8").replace('"x":62.0', '"x": 62.0'))

    def test_pictures_carry_no_arrows_and_scale_grows(self):
        for suffix in (studio_film.IMAGE_SUFFIX, studio_film.CUTAWAY_SUFFIX):
            self.assertIn("no arrows or symbols", suffix)
        self.assertIn("no loose molecules", studio_film.CUTAWAY_SUFFIX)
        for rule in ("SCALE GROWS STEP BY", "drawn closed", "a leak is a clear gap", "shown\n  happening, moving"):
            self.assertIn(rule, studio_film.INSTRUCTIONS)


class BlackShots(unittest.TestCase):
    """A shot that needs a picture and has none plays as a black screen with only its labels (11.6.2's gulel shot, film
    f3, 28 November 2026): the picture is asked for again, and a shot still without one is named first."""

    def stage(self, fails):
        class Flaky(FakeClient):
            def generate_image(self, prompt, out, model=None):
                self.tries = getattr(self, "tries", 0) + 1
                if self.tries <= fails:
                    raise RuntimeError("codex:malformed: codex exec finished but no generated image was found")
                return super().generate_image(prompt, out, model)
        with tempfile.TemporaryDirectory() as folder:
            run_dir = Path(folder) / "qrun"
            run_dir.mkdir()
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}),
                                                    encoding="utf-8")
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01", out=str(Path(folder) / "out"),
                                   pages="", course="Class 9", language="Hinglish", model="", max_rounds=2)
            client = Flaky([film()])
            summary = vm_studio.run(args, client=client, load=None, voice_maker=lambda: (FakeVoice(), None))
            return summary, client

    def test_a_picture_that_did_not_come_is_asked_again(self):
        summary, client = self.stage(fails=2)
        self.assertEqual((summary["status"], client.tries, client.images), ("ok", 3, 1), summary)
        self.assertEqual(summary["films"][0]["black_shots"], [])

    def test_a_shot_still_without_a_picture_is_named_first(self):
        summary, client = self.stage(fails=99)
        self.assertEqual(client.tries, vm_studio.IMAGE_TRIES)
        self.assertEqual(summary["status"], "needs_fix")
        self.assertEqual(summary["films"][0]["black_shots"], ["s1"])
        self.assertTrue(summary["films"][0]["problems"][0].startswith("s1: no picture, so this shot is a black screen"))

    def test_only_photo_and_cutaway_shots_need_a_picture(self):
        shots = {"shots": [{"id": "s1", "visual": {"type": "photo"}}, {"id": "s2", "visual": {"type": "cutaway"}},
                           {"id": "s3", "visual": {"type": "diagram", "svg": "<svg/>"}}]}
        self.assertEqual(studio_film.missing_pictures(shots, {"s1": "data:image/webp;base64,AA"}), ["s2"])


class FilmStage(unittest.TestCase):
    def test_films_stage_makes_a_phone_film(self):
        with tempfile.TemporaryDirectory() as folder:
            run_dir = Path(folder) / "qrun"
            run_dir.mkdir()
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}), encoding="utf-8")
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01", out=str(Path(folder) / "out"),
                                   pages="", course="Class 9", language="Hinglish", model="", max_rounds=2)
            client = FakeClient([film()])
            summary = vm_studio.run(args, client=client, load=None, voice_maker=lambda: (FakeVoice(), None))
            out = Path(folder) / "out"
            self.assertEqual(summary["status"], "ok", summary)
            self.assertEqual(client.images, 1)
            page = (out / "films" / "q01.html").read_text(encoding="utf-8")
            self.assertNotIn("/*__FILM__*/null", page)
            self.assertIn("data:image/webp;base64,", page)
            self.assertIn("घाट की दीवार", (out / "films" / "q01.json").read_text(encoding="utf-8"))
            self.assertIn("const BIEVoice=", page)                     # the voice that plays (data: URI, then Web Audio)
            self.assertNotIn("/*__VOICE__*/", page)
            self.assertTrue((out / "FILMS.md").exists())

    def test_films_stage_draws_a_picture_per_state_of_a_big_change(self):
        # E2 (2): the state pictures come from the image service, one per state after the first
        made = film()
        made["shots"][0]["visual"]["steps"] = ["hand open", "fingers half closed", "a tight fist"]
        made["shots"][0]["sentences"][1]["to_step"] = 2
        with tempfile.TemporaryDirectory() as folder:
            run_dir = Path(folder) / "qrun"
            run_dir.mkdir()
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}), encoding="utf-8")
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01", out=str(Path(folder) / "out"),
                                   pages="", course="Class 9", language="Hinglish", model="", max_rounds=2)
            client = FakeClient([made])
            vm_studio.run(args, client=client, load=None, voice_maker=lambda: (FakeVoice(), None))
            page = (Path(folder) / "out" / "films" / "q01.html").read_text(encoding="utf-8")
        self.assertEqual(client.images, 3)                                       # the picture and its two later states
        data = json.loads(page.split("const F=", 1)[1].split(";const NS=", 1)[0])
        self.assertEqual(len(data["shots"][0]["steps"]), 3)
        self.assertEqual(data["shots"][0]["sentences"][1]["to_step"], 2)

    def test_films_stage_writes_the_ncert_page(self):
        lines = [{"text": "The wind climbs the Ghats and cools.", "box": LINE(0.2)},
                 {"text": "Air coming down the other side stays dry.", "box": LINE(0.22)}]
        pages = [page(1, [("HEAD 7", (0.1, 0.1, 0.9, 0.11))] + [(x["text"], x["box"]) for x in lines])]
        with tempfile.TemporaryDirectory() as folder:
            run_dir = Path(folder) / "qrun"
            run_dir.mkdir()
            other = dict(QUESTION, id="q02", question="Baadal kaise bante hain?")
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION, other]}),
                                                    encoding="utf-8")
            args = SimpleNamespace(stage="films", source="book.pdf", from_run=str(run_dir), videos="q01",
                                   out=str(Path(folder) / "out"), pages="", course="Class 9", language="Hinglish", model="",
                                   max_rounds=2)
            seen = {}

            class Client(FakeClient):
                def chat(self, *, model, messages, schema=None):
                    seen.setdefault("user", messages[1]["content"])          # the maker's call (placement comes later)
                    return super().chat(model=model, messages=messages, schema=schema)

            client = Client([taught_film([[], [1], [], [2]])])
            summary = vm_studio.run(args, client=client, load=lambda data, wanted, with_images: ("h", 1, pages),
                                    read=lambda source: b"%PDF-1.4", voice_maker=lambda: (FakeVoice(), None))
            out = Path(folder) / "out"
            self.assertEqual(summary["status"], "ok", summary)
            self.assertIn("B2 (page 7): Air coming down the other side stays dry.", seen["user"])
            self.assertIn("- q02: Baadal kaise bante hain?", seen["user"])
            self.assertIn("2 / 2</b> NCERT lines", (out / "films" / "q01-ncert.html").read_text(encoding="utf-8"))
            self.assertIn("NCERT lines 2/2", (out / "FILMS.md").read_text(encoding="utf-8"))
            self.assertEqual(len(json.loads((out / "films" / "q01.json").read_text(encoding="utf-8"))["book_lines"]), 2)

    def test_job_for_films(self):
        job = codex_vm.validate({"job": "bie.vm-job/1", "id": "studio-films-test", "section": "studio", "stage": "films",
                                 "from_run": "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs/x",
                                 "source": "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-inputs/chapters/x.pdf",
                                 "videos": "q01,q02"})
        cmd = codex_vm.argv(job, Path("/tmp/o"), "python")
        self.assertEqual(cmd[cmd.index("--from-run") + 1], job["from_run"])
        self.assertEqual(cmd[cmd.index("--videos") + 1], "q01,q02")
        self.assertNotIn("--chapter-map", cmd)
        heading = codex_vm.validate(dict(job, id="studio-films-h", videos="h11-7-2a,h11-6-3b",
                                         chapter_map="https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs/n"))
        cmd = codex_vm.argv(heading, Path("/tmp/o"), "python")       # films from a script run: the naksha run's chapter map
        self.assertEqual(cmd[cmd.index("--chapter-map") + 1], heading["chapter_map"])
        self.assertEqual(cmd[cmd.index("--videos") + 1], "h11-7-2a,h11-6-3b")
        with self.assertRaises(codex_vm.JobError):
            codex_vm.validate({"job": "bie.vm-job/1", "id": "studio-films-x", "section": "studio", "stage": "films"})


class NavinsVerdictOnG1(unittest.TestCase):
    """Job g1 (the golden film of 11.6.3 part a, 1 December 2026) and the p4 parts check: what code mends."""

    def test_a_part_seen_from_the_side_turns_about_its_own_line(self):
        from PIL import Image, ImageDraw
        from bie.brain import part_spin
        ring = Image.new("RGBA", (120, 100), (0, 0, 0, 0))
        draw = ImageDraw.Draw(ring)
        for x in range(10, 110, 8):                         # an upright ribbed ring, about as wide as tall
            draw.rectangle([x, 10, x + 5, 90], fill=(40, 70, 200, 255))
        self.assertIsNotNone(part_spin.spin_layer(ring, seen="side"))
        self.assertIsNone(part_spin.spin_layer(ring, seen="front"))

    def test_the_parts_schema_asks_how_a_turning_part_is_seen(self):
        part = studio_film.SCHEMA["properties"]["shots"]["items"]["properties"]["visual"]["properties"]["parts"]["items"]
        self.assertIn("seen", part["required"])
        self.assertEqual(part["properties"]["seen"]["enum"], ["side", "front", ""])
        self.assertIn("part is ONE real thing in the picture", studio_film.INSTRUCTIONS)

    def test_a_molecules_name_leaves_with_its_line(self):
        for name in ("ADP", "H⁺", "e⁻", "NADP⁺", "Pi", "proton"):
            self.assertTrue(studio_film.molecule_name(name), name)
        for name in ("ATP synthase", "Thylakoid", "Cytochrome b6f", "Chemi: ATP banna"):
            self.assertFalse(studio_film.molecule_name(name), name)
        data = {"shots": [{"id": "s", "parts": [], "dive": None, "sentences": [
            {"text": "ADP yahan hai.", "dur": 2.0, "pins": [{"t": "ADP", "x": 80, "y": 20}, {"t": "CF1", "x": 70, "y": 30}]}]}]}
        pins = studio_film.finish_for_player(data)["shots"][0]["sentences"][0]["pins"]
        self.assertEqual([p.get("m") for p in pins], [1, None])
        self.assertIn("moving:!!(p.w||p.m||p.b)", PLAYER_PAGE())

    def test_the_books_figure_shows_only_on_its_lines(self):
        shot = {"id": "s", "parts": [], "dive": None, "figure": {"svg": "<svg viewBox='0 0 10 10'></svg>", "title": "F"},
                "sentences": [{"text": "Electron chala.", "dur": 2}, {"text": "Ab Figure 11.7 dekho.", "dur": 2},
                              {"text": "Aage.", "dur": 2}]}
        self.assertEqual(studio_film.finish_for_player({"shots": [shot]})["shots"][0]["figure"]["lines"], [1])
        quiet = {"id": "q", "parts": [], "dive": None, "figure": {"svg": "<svg viewBox='0 0 10 10'></svg>", "title": "F"},
                 "sentences": [{"text": "a", "dur": 1}, {"text": "b", "dur": 1}, {"text": "c", "dur": 1}]}
        self.assertEqual(studio_film.figure_lines(quiet), [2])
        self.assertIn("fl.indexOf(k)>=0", PLAYER_PAGE())

    def test_a_story_scene_brings_its_later_things_on_their_line(self):
        self.assertIn('data-from="n"', studio_film.INSTRUCTIONS)
        self.assertIn("#world [data-from]", PLAYER_PAGE())

    def test_a_state_picture_edits_the_shots_own_picture(self):
        # job g1 (1 December 2026): the ball's next state was drawn afresh and came back a rugby ball in another place
        made = film()
        made["shots"][0]["visual"]["steps"] = ["ball at the foot", "ball half way up", "ball at the top"]
        made["shots"][0]["sentences"][1]["to_step"] = 2

        class EditingClient(FakeClient):
            def __init__(self, answers):
                super().__init__(answers)
                self.references = []

            def generate_image(self, prompt, out, model=None, reference=None):
                self.references.append(Path(reference).name if reference else None)
                return super().generate_image(prompt, out, model)

        with tempfile.TemporaryDirectory() as folder:
            run_dir = Path(folder) / "qrun"
            run_dir.mkdir()
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}),
                                                    encoding="utf-8")
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01", out=str(Path(folder) / "out"),
                                   pages="", course="Class 9", language="Hinglish", model="", max_rounds=2)
            client = EditingClient([made])
            vm_studio.run(args, client=client, load=None, voice_maker=lambda: (FakeVoice(), None))
        self.assertEqual(client.references[0], None)                          # the shot's own picture, drawn afresh
        self.assertEqual(len(client.references), 3)
        self.assertTrue(all(r and r.startswith("q01-") and "haal" not in r for r in client.references[1:]))

    def test_the_light_is_gentle_and_off_on_a_drawn_scene(self):
        page = PLAYER_PAGE()
        self.assertIn("dark=sh.type==='diagram'?0:(sh.light!=null&&sh.light>.55?.12:.2)", page)
        self.assertNotIn(".24:.62", page)


def PLAYER_PAGE():
    return (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")


class ThingsThatStayAndNamesInFrame(unittest.TestCase):
    """Kadam 7 (job k6, 11.6.3b): H⁺ that gather in the lumen stay where they came; a label never runs off the frame."""

    def test_a_staying_trip_goes_once_and_stays(self):
        moves = studio_film.held([{"what": "H+", "points": [[30, 60], [50, 70]], "count": 1, "ms": 1600, "loop": False,
                                   "to": "", "by": "", "size": 1.6, "stay": True}], 6.0)
        self.assertNotIn("hold", moves[0])
        self.assertEqual(moves[0]["ms"], 3600)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("keep:!!m.stay&&!m.loop", page)
        self.assertIn("if(!ac.keep)g.style.opacity", page)

    def test_a_label_slides_back_inside_the_frame(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        # and keeps 2% of the frame's width clear of the edge (job k17: "Thylakoid membrane" stood 4 px from it)
        self.assertIn("if(a.left<st.left+EDGE_GAP*SW)dx=st.left+EDGE_GAP*SW-a.left;else if(a.right>st.right-EDGE_GAP*SW)"
                      "dx=st.right-EDGE_GAP*SW-a.right;", page)
        self.assertIn("const EDGE_GAP=.02;", page)


class TheFlowPausesAndAreasLight(unittest.TestCase):
    """Kadam 8 (job k7): a line can pause the shot's running flow; a named place lights as a whole; written words stay
    in the frame."""

    def test_the_player_pauses_running_flows_and_draws_areas(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("HUSH=t.hush?{on:true", page)
        self.assertIn("if(ac.loop&&!ac.crowd){const h=hushOf(now)", page)   # a crowd a line asks for plays through (kadam 10)
        self.assertIn("it.kind==='area'&&P.length>2", page)
        self.assertIn("wsvg.querySelectorAll('g.skg text.skt')", page)
        self.assertIn("area", studio_film.SKETCH_KINDS)

    def test_the_player_shrinks_a_picture_sent_away_and_counts_with_a_label(self):
        # kadam 9 (job k7, L15 and L31/L37)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("if(t.shrink)camTo(t.shrink.x,t.shrink.y", page)
        self.assertIn("const host=it.screen?$('ssvg'):wsvg", page)
        self.assertIn("lb=(w.text&&isNaN(+w.text))?w.text+' ':''", page)
        self.assertIn("if(lb)e.dataset.t=w.text;", page)                 # "gone" finds a labelled counter by its label
        self.assertIn("font-size:clamp(.8rem,calc(2cqw*var(--rk,1)),2.4rem)", page)   # the counter, read on a phone (part 6)
        self.assertIn(".tbl{position:absolute;left:50%;bottom:20%", page)  # the table above the subtitles

    def test_the_player_takes_a_shone_thing_along_and_lets_a_word_ride(self):
        # kadam 10 (job k8, L19-L26: the electron that jumped stood on above PS II; L21's TRANSPORT stood at the trip's end)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("if(m.from_kept)actors.forEach(a=>{if(a.kind==='move'&&a.keep&&a.what===m.what)a.keep=false;});", page)
        self.assertIn("const rideL=m.ride&&m.label&&n===1?addLabel(", page)
        self.assertIn("if(i===0&&ac.rideL){ac.rideL.x=p[0];ac.rideL.y=p[1]/.5625;}", page)


class NoWordCutByTheFrame(unittest.TestCase):
    """Claude's demo v2 against job k10 (9 December 2026): "INTERMEMBRANE SPACE" and "ACTIVATION OF ELECTRONS" stood half
    off the frame while the camera was close, and the screen check never saw it (it looked at names and cards only)."""

    def test_the_player_keeps_written_words_in_and_the_check_sees_them(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        edge = page[page.index("function skEdge("):page.index("function edgeCut(")]
        self.assertIn("M=Math.max(6,S.width*.015)", edge)       # a margin the word's outline fits in
        self.assertNotIn("keepTextsIn", page)                    # one pass only: two passes fought over one transform (k11)
        audit = page[page.index("audit:()=>"):page.index("state:()=>")]
        self.assertIn("skEdge(performance.now(),true)", audit)  # the check sees what playing shows
        self.assertIn("#stage text.skt", audit)


class TheEndAndTheDive(unittest.TestCase):
    """Job k14 (10 December 2026): the MP4 ended 1.8 s into the last line with its water still splitting, and on a dive the
    words on the picture ran off the frame and came back huge on the picture zooming past."""

    def setUp(self):
        self.page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")

    def test_the_last_picture_holds_after_the_last_word(self):
        body = self.page[self.page.index("function next(){"):self.page.index("function stop(){")]
        self.assertIn("END_HOLD", body)
        self.assertNotIn("return;}stop();}", body)
        self.assertIn("const END_HOLD=2000", self.page)

    def test_an_arrow_through_three_points_bends_smoothly(self):
        # L8's exam-swap arrows met as a red rhombus of straight strokes
        body = self.page[self.page.index("else if(it.kind==='arrow'&&P.length===3)"):][:600]
        self.assertIn("Q${C[0]", body)

    def test_words_go_before_a_dive_and_never_ride_the_zoom(self):
        self.assertIn("classList.add('diving')", self.page)
        self.assertIn(".diving .pin", self.page)
        self.assertIn("canvas.alive,canvas.deep,'+WRITTEN", self.page)
        written = self.page[self.page.index("const WRITTEN="):].split("\n", 1)[0]
        for cls in (".pin", ".skt", ".words", ".bigw", ".beads", ".flab"):
            self.assertIn(cls, written)


class RoundOutlines(unittest.TestCase):
    """Job k12 (9 December 2026): the eyes keep a round place in a few points and the player joined them with straight
    lines (the balloon of "balti mein gubbara" ringed by a polygon); Claude's demo v2 drew a round line. Corners stay."""

    def ring(self, points):
        import math, shutil, subprocess
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not installed")
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        code = page[page.index("function ringPath("):page.index("function sketchDo(")]
        script = code + """
const P=JSON.parse(process.argv[1]),d=ringPath(P),out=[];
const nums=d.replace(/[MCZL]/g,' ').trim().split(/\\s+/).map(Number);
if(d.includes('L')){console.log(JSON.stringify({d,points:P}));process.exit(0);}
let x=nums[0],y=nums[1];for(let i=2;i+5<nums.length;i+=6){const [a,b,c,e,g,h]=nums.slice(i,i+6);
  for(let s=0;s<16;s++){const t=s/16,u=1-t;out.push([u*u*u*x+3*u*u*t*a+3*u*t*t*c+t*t*t*g,u*u*u*y+3*u*u*t*b+3*u*t*t*e+t*t*t*h]);}
  x=g;y=h;}
console.log(JSON.stringify({d,points:out}));"""
        done = subprocess.run([node, "-e", script, json.dumps(points)], capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout)

    def test_a_circle_kept_in_eight_points_is_drawn_round(self):
        import math
        c, r = (50.0, 28.0), 15.0                                 # screen units: the player's viewBox is 100 × 56.25
        octagon = [[c[0] + r * math.cos(i * math.pi / 4), c[1] + r * math.sin(i * math.pi / 4)] for i in range(8)]
        got = self.ring(octagon)
        self.assertEqual(got["d"].count("C"), 8)
        off = max(abs(math.hypot(q[0] - c[0], q[1] - c[1]) - r) for q in got["points"]) / r
        self.assertLess(off, 0.03)                                # within 3 % of round; straight sides came 7.6 % in

    def test_corners_stay_and_straight_sides_stay_straight(self):
        water = [[20.0, 10.0], [50.0, 10.0], [80.0, 10.0], [80.0, 30.0], [80.0, 50.0], [50.0, 50.0], [20.0, 50.0],
                 [20.0, 30.0]]                                    # a bucket's water with points along its sides
        got = self.ring(water)
        for q in got["points"]:
            self.assertLessEqual(min(abs(q[0] - 20), abs(q[0] - 80), abs(q[1] - 10), abs(q[1] - 50)), 0.02, q)
        for corner in ([20.0, 10.0], [80.0, 10.0], [80.0, 50.0], [20.0, 50.0]):
            self.assertTrue(any(abs(q[0] - corner[0]) < 1e-6 and abs(q[1] - corner[1]) < 1e-6 for q in got["points"]))
        self.assertEqual(self.ring([[1, 1], [5, 1], [3, 4]])["d"], "M1.00 1.00L5.00 1.00L3.00 4.00Z")   # too few: as before

    def test_the_area_sketch_draws_with_it(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        area = page[page.index("if(it.kind==='area'"):page.index("if(it.kind==='icon'")]
        self.assertIn("d:ringPath(P)", area)



def said(roman, voice, pins=()):
    return sentence(roman, voice, pins)


class TeacherVoice(unittest.TestCase):
    """Navin rewrote the Q14 script (20 November 2026): sentences a teacher would say, a question told apart from its
    answer, the respectful "aap" voice, an invitation after the opening question, and his own lines kept when he gives
    them."""

    def lines_of(self, *pairs):
        bad = film()
        bad["shots"][0]["sentences"] = [said(r, v) for r, v in pairs]
        return bad

    def test_a_question_running_into_its_answer_is_sent_back(self):
        bad = self.lines_of(("Yeh Ghat baarish kyun rokti hai? Aaiye jaante hain.", "यह घाट बारिश क्यों रोकती है? आइए जानते हैं।"),
                            ("Hawa itni thandi kyun—kyunki upar dabav kam hai.", "हवा इतनी ठंडी क्यों—क्योंकि ऊपर दबाव कम है।"))
        found = " | ".join(studio_film.teacher_problems(bad, QUESTION))
        self.assertIn("s1 sentence 2: the question runs straight into its answer", found)
        self.assertIn("s1 sentence 2: the line asks a question; in voice end the question with ?", found)

    def test_navins_way_passes(self):
        good = self.lines_of(("Yeh Ghat baarish kyun rokti hai? Aaiye jaante hain.", "यह घाट बारिश क्यों रोकती है? आइए जानते हैं।"),
                             ("Par pehle, hawa itni thandi kyun? Iski wajah jaan lete hain: aisa isliye hai kyunki upar dabav kam hai.",
                              "पर पहले, हवा इतनी ठंडी क्यों? इसकी वजह जान लेते हैं: ऐसा इसलिए है क्योंकि ऊपर दबाव कम है।"),
                             ("Ek sawaal ab bhi banta hai ki baadal kahan jaate hain—iska seedha sa jawab hai pahaad ke paar.",
                              "एक सवाल अब भी बनता है कि बादल कहाँ जाते हैं? इसका सीधा सा जवाब है पहाड़ के पार।"))
        self.assertEqual(studio_film.teacher_problems(good, QUESTION), [])

    def test_orders_are_sent_back_and_the_aap_voice_passes(self):
        bad = self.lines_of(("Yeh Ghat baarish kyun rokti hai? Aaiye jaante hain.", "यह घाट बारिश क्यों रोकती है? आइए जानते हैं।"),
                            ("Pehle jagah pehchaan lo, phir yahan dekho.", "पहले जगह पहचान लो, फिर यहाँ देखो।"))
        found = " | ".join(studio_film.teacher_problems(bad, QUESTION))
        self.assertIn("'pehchaan lo' orders the learner", found)
        good = self.lines_of(("Yeh Ghat baarish kyun rokti hai? Aaiye jaante hain.", "यह घाट बारिश क्यों रोकती है? आइए जानते हैं।"),
                             ("Aaiye pehle jagah pehchaan lete hain, phir yahan dekhiye.", "आइए पहले जगह पहचान लेते हैं, फिर यहाँ देखिए।"))
        self.assertEqual(studio_film.teacher_problems(good, QUESTION), [])

    def test_the_opening_question_invites(self):
        bad = self.lines_of(("Yeh Ghat baarish kyun rokti hai?", "यह घाट बारिश क्यों रोकती है?"),
                            ("Hawa yahan chadhti hai.", "हवा यहाँ चढ़ती है।"))
        self.assertIn('invite the learner ("Aaiye jaante hain.")', " ".join(studio_film.teacher_problems(bad, QUESTION)))

    def test_the_teachers_own_lines_are_kept_word_for_word(self):
        lines = [{"roman": "Yeh Ghat ki deewar baarish kyun rokti hai? aayiye jaante hai"},
                 {"roman": "Hawa yahan chadhkar thandi hoti hai aur barasti hai.", "note": "yahan baadal ki misaal do"},
                 {"roman": "Doosri taraf hawa sookhi utarti hai."}, {"roman": "Isliye Pune sookha rehta hai."}]
        q = dict(QUESTION, teacher_lines=lines, earlier_film=film())
        made = film()
        made["shots"][0]["sentences"][0]["roman"] = "Yeh Ghat ki deewar baarish kyun rokti hai? Aaiye jaante hain."
        rest = [s for shot in made["shots"] for s in shot["sentences"]][2:]
        self.assertEqual(len(rest), 2)
        rest[0]["roman"], rest[1]["roman"] = lines[2]["roman"], lines[3]["roman"]
        self.assertEqual([p for p in studio_film.teacher_problems(made, q) if "teacher" in p], [])
        rest[1]["roman"] = "Aur baarish ka paani nadi mein jaata hai, jahan se khet seenche jaate hain."
        self.assertIn("is not the teacher's line L4", " ".join(studio_film.teacher_problems(made, q)))
        made["shots"][1]["sentences"].pop()
        self.assertIn("the film has 3 sentences and the teacher's script 4 lines", " ".join(studio_film.teacher_problems(made, q)))
        user = studio_film.messages(q, course="Class 9", language="Hinglish")[1]["content"]
        self.assertIn("THE TEACHER'S SCRIPT", user)
        self.assertIn("L2: Hawa yahan chadhkar thandi hoti hai aur barasti hai.\n    NOTE: yahan baadal ki misaal do", user)
        self.assertIn('"title": "Ghat aur baarish"', user)               # the earlier film rides along
        self.assertNotIn("THE TEACHER'S SCRIPT", studio_film.messages(QUESTION, course="Class 9", language="Hinglish")[1]["content"])

    def test_the_teachers_lines_skip_style_but_not_the_voice_question_mark(self):
        lines = [{"roman": "Yeh Ghat ki deewar baarish kyun rokti hai? Aaiye jaante hain."},
                 {"roman": "Hawa thandi kyun—kyunki upar dabav kam hai."}, {"roman": "Doosri taraf hawa sookhi utarti hai."},
                 {"roman": "Isliye Pune sookha rehta hai, dekho."}]
        made = film()
        flat = [s for shot in made["shots"] for s in shot["sentences"]]
        for s, line in zip(flat, lines):
            s["roman"] = line["roman"]
        flat[1]["voice"] = "हवा ठंडी क्यों—क्योंकि ऊपर दबाव कम है।"
        found = " | ".join(studio_film.teacher_problems(made, dict(QUESTION, teacher_lines=lines)))
        self.assertNotIn("runs straight into", found)
        self.assertNotIn("orders the learner", found)
        self.assertIn("s1 sentence 2: the line asks a question; in voice end the question with ?", found)

    def test_a_voiced_line_carries_its_gap_and_a_sign_the_voice_cannot_say_is_caught(self):
        from bie.brain import studio_voice
        audio = {("s1", 0): {"uri": "data:audio/mpeg;base64,AA", "dur": 3.0}, ("s1", 1): {"uri": "data:audio/mpeg;base64,AA", "dur": 4.0},
                 ("s2", 0): {"uri": "data:audio/mpeg;base64,AA", "dur": 3.0}}
        data = studio_film.player_data(film(), images={}, audio=audio, chapter="Monsoon", question=QUESTION)
        said = [t for shot in data["shots"] for t in shot["sentences"]]
        self.assertEqual(said[0]["after"], studio_voice.SENTENCE_PAUSE)        # "...kyun rokti hai? Aaiye jaante hain."
        self.assertEqual(said[1]["after"], studio_voice.SENTENCE_PAUSE)        # before s2, which opens by a dive (1.6 s)
        self.assertEqual(said[2]["after"], studio_voice.SENTENCE_PAUSE)
        self.assertNotIn("after", said[3])                                     # not voiced: timed by its text
        template = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("t.after!=null?t.after*1000:450", template)
        made = film()
        made["shots"][0]["sentences"][1]["voice"] = "हवा 3 ATP/2 NADPH के हिसाब से चढ़ती है।"
        found = " | ".join(studio_film.teacher_problems(made, QUESTION))
        self.assertIn("s1 sentence 2: the voice cannot say /", found)

    def test_the_voice_speaks_a_question_on_its_own_with_a_pause(self):
        from bie.brain import studio_voice
        self.assertEqual(studio_voice.parts("बंद मेम्ब्रेन क्यों चाहिए? इसका सीधा सा जवाब है जमाव।"),
                         [("बंद मेम्ब्रेन क्यों चाहिए?", studio_voice.QUESTION_PAUSE), ("इसका सीधा सा जवाब है जमाव।", 0.0)])
        self.assertEqual(studio_voice.parts("सीधी बात।"), [("सीधी बात।", 0.0)])
        self.assertGreater(studio_voice.QUESTION_PAUSE, 0.2)

    def test_the_stage_reads_the_teachers_script(self):
        with tempfile.TemporaryDirectory() as folder:
            run_dir = Path(folder) / "qrun"
            (run_dir / "teacher").mkdir(parents=True)
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}), encoding="utf-8")
            lines = [{"roman": s["roman"]} for shot in film()["shots"] for s in shot["sentences"]]
            lines[1]["note"] = "baadal ki misaal do"
            (run_dir / "teacher" / "q01.json").write_text(json.dumps({"lines": lines, "film": film()}), encoding="utf-8")
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01", out=str(Path(folder) / "out"),
                                   pages="", course="Class 9", language="Hinglish", model="", max_rounds=2)
            seen = {}

            class Client(FakeClient):
                def chat(self, *, model, messages, schema=None):
                    seen.setdefault("user", messages[1]["content"])
                    return super().chat(model=model, messages=messages, schema=schema)

            summary = vm_studio.run(args, client=Client([film()]), load=None, voice_maker=lambda: (FakeVoice(), None))
            self.assertEqual(summary["status"], "ok", summary)
            self.assertIn("NOTE: baadal ki misaal do", seen["user"])
            self.assertEqual(summary["films"][0]["teacher_lines"], 4)
            self.assertIn("teacher ki 4 lines", (Path(folder) / "out" / "FILMS.md").read_text(encoding="utf-8"))


class TeacherStudyDrawing(unittest.TestCase):
    """The teacher study (22 November 2026; Navin's yes to F1, F2, F3, judged on a BIE video): a process built step by step
    on one picture, amounts counted with beads, an analogy on its own everyday picture, and films cut from the script."""

    def stepped(self):
        made = film()
        made["shots"][0]["sentences"] += [sentence("Phir hawa thandi hoti hai aur baadal bante hain.", "फिर हवा ठंडी होती है और बादल बनते हैं।"),
                                          sentence("Aakhir mein baadal Ghat par baraste hain.", "आख़िर में बादल घाट पर बरसते हैं।")]
        for n, line in enumerate(made["shots"][0]["sentences"][1:], 1):
            line["step"] = n
        return made

    def test_a_process_is_numbered_in_order_on_one_picture(self):
        made = self.stepped()
        self.assertTrue(studio_film.stepped_shot(made["shots"][0]))
        self.assertEqual(studio_film.teaching_problems(made, QUESTION), [])
        made["shots"][0]["sentences"][2]["step"] = 3
        found = " | ".join(studio_film.teaching_problems(made, QUESTION))
        self.assertIn("s1 sentence 3: step 3 comes where step 2 is due", found)
        made = self.stepped()
        bare = made["shots"][0]["sentences"][2]
        for key in ("arrows", "pins", "moves", "grows", "fuses", "focus"):
            bare[key] = []
        self.assertIn("s1 sentence 3: step 2 adds nothing to the picture", " | ".join(studio_film.teaching_problems(made, QUESTION)))

    def test_a_process_question_needs_its_steps_and_a_stepped_shot_may_be_longer(self):
        many = dict(QUESTION, points=[dict(QUESTION["points"][0]) for _ in range(3)])
        self.assertIn("the question has 3 process points; tell the process on one picture",
                      " | ".join(studio_film.teaching_problems(film(), many)))
        made = self.stepped()
        self.assertEqual([p for p in studio_film.teaching_problems(made, many) if "process points" in p], [])
        extra = [sentence(f"Yeh kadam {n} hai, jahan hawa aage badhti hai.", f"यह कदम {n} है, जहाँ हवा आगे बढ़ती है।") for n in range(4, 8)]
        for n, line in enumerate(extra, 4):
            line["step"] = n
        made["shots"][0]["sentences"] += extra
        found = " | ".join(studio_film.problems(made, QUESTION))
        self.assertNotIn("sentences; write 2 to", found)                   # 8 sentences, allowed on a stepped shot
        plain = film()
        plain["shots"][0]["sentences"] += [dict(x, step=0) for x in extra + extra[:1]]
        self.assertIn("s1: 7 sentences; write 2 to 6", " | ".join(studio_film.problems(plain, QUESTION)))

    def test_a_count_is_seen_and_keeps_its_atoms(self):
        made = film()
        line = made["shots"][1]["sentences"][1]
        line["roman"] = "Paanch carbon aur ek naya carbon: five plus one equals three plus three."
        self.assertIn("s2 sentence 2: the sentence counts (five plus one equals)", " | ".join(studio_film.teaching_problems(made, QUESTION)))
        line["count"] = {"x": 50, "y": 86, "groups": [{"n": 5, "label": "RuBP", "colour": "green"}, {"n": 1, "label": "CO2", "colour": "red"}],
                         "then": [{"n": 3, "label": "PGA", "colour": "green"}, {"n": 2, "label": "PGA", "colour": "green"}]}
        self.assertIn("the count has 6 beads before = and 5 after", " | ".join(studio_film.teaching_problems(made, QUESTION)))
        line["count"]["then"][1]["n"] = 3
        self.assertEqual(studio_film.teaching_problems(made, QUESTION), [])
        data = studio_film.player_data(made, images={}, audio={}, chapter="", question=QUESTION)
        self.assertEqual(data["shots"][1]["sentences"][1]["count"]["groups"][1]["n"], 1)
        self.assertEqual(data["shots"][0]["sentences"][0]["step"], 0)
        template = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for part in ("function quiet()", "function stepMark(t)", "function countAdd(c)", ".ar.old", ".beads"):
            self.assertIn(part, template)

    def test_an_analogy_has_its_own_picture_and_cuts_out_and_back(self):
        made = film()
        aside = {"id": "a1", "title": "Baandh", "key": "Baandh paani rokta hai, jaise Ghat hawa", "covers": [], "aside": True,
                 "visual": {"type": "photo", "image_prompt": "Photorealistic wide view of a concrete dam holding back a deep "
                            "blue reservoir in the monsoon, water spilling through one open gate", "svg": ""},
                 "dive": {"x": -1, "y": -1},
                 "sentences": [sentence("Ghat ko ek baandh samajhiye jo hawa rokta hai.", "घाट को एक बाँध समझिए जो हवा रोकता है।", ["baandh = Ghat"], moves=[CLOUDS]),
                               sentence("Jaise baandh paani rokta hai, waise Ghat hawa ko rokta hai.", "जैसे बाँध पानी रोकता है, वैसे घाट हवा को रोकता है।")]}
        made["shots"].insert(1, aside)
        made["shots"][2]["dive"] = {"x": -1, "y": -1}
        found = " | ".join(studio_film.problems(made, QUESTION))
        self.assertNotIn("shots cut instead of diving", found)
        self.assertEqual(studio_film.teaching_problems(made, QUESTION), [])
        made["shots"][1]["sentences"][0]["pins"] = [{"label": "baandh", "x": 40, "y": 30}]
        made["shots"][2]["dive"] = {"x": 50, "y": 40}
        found = " | ".join(studio_film.teaching_problems(made, QUESTION))
        self.assertIn("a1: the aside maps the analogy in a pin", found)
        self.assertIn("s2: after an aside the film cuts back to its world", found)

    def test_answers_do_not_all_open_alike(self):
        # the final script round (22 Nov 2026): "Dekho," opened nearly every answer; Navin, 23 Nov: "Tum wali chalegi",
        # the voice stays, only the openers vary
        def asked(opener):
            return sentence(f"Yeh hawa kyun ruk jaati hai? {opener} Ghat use upar dhakel deta hai, aur woh thandi hoti hai.",
                            "यह हवा क्यों रुक जाती है? घाट उसे ऊपर धकेल देता है, और वह ठंडी होती है।")
        made = film()
        made["shots"][0]["sentences"] += [asked("Dekho,") for _ in range(3)]
        made["shots"][1]["sentences"] += [asked("Dekho,"), asked("Iska seedha sa jawab hai,")]
        found = " | ".join(studio_film.teaching_problems(made, QUESTION))
        self.assertIn("4 of the film's 6 answers open with \"Dekho\"; open some with another teacher's opener", found)
        made["shots"][0]["sentences"][-1] = asked("Aisa isliye hai kyunki")
        self.assertEqual(studio_film.teaching_problems(made, QUESTION), [])                 # 3 of 6: not more than half
        self.assertEqual(studio_film.answer_openers(["Kyun?", "Kaise?", "Dekho, aisa hai.", "Ruko.", "Iska jawab hai."]),
                         ["dekho"])                                               # a question after a question is no answer
        script = dict(QUESTION, script_lines=True, teacher_lines=[{"roman": "x"}])
        navin = dict(QUESTION, teacher_lines=[{"roman": "x"}])
        made["shots"][0]["sentences"][-1] = asked("Dekho,")
        # the script's lines and Navin's own lines are said as written (B8, 26 November 2026): no opener is changed
        self.assertFalse(any("answers open with" in p for p in studio_film.teaching_problems(made, script)))
        self.assertFalse(any("answers open with" in p for p in studio_film.teaching_problems(made, navin)))  # his own lines
        part = studio_film._teacher_part(dict(QUESTION, script_lines=True,
                                              teacher_lines=[{"roman": "Dekho, aisa hai.", "note": "explain"}]))
        self.assertIn("Add nothing to a line", part)
        self.assertNotIn("Two changes are yours", part)

    def test_the_script_is_cut_into_heading_films(self):
        chapter = {"items": {"i1": {"content": "Hawa chadhti hai", "content_type": "process", "block_ids": ["b1"]},
                             "i2": {"content": "Vrishti chhaya", "content_type": "cause_effect", "block_ids": ["b2"]}}}
        says = [f"Yeh line {n} hai jo hawa ke baare mein baat karti hai." for n in range(60)]
        script = {"chapter_title": "Monsoon", "parts": [
            {"section": "1.2", "title": "Ghat", "bridge": "Ab dekhte hain doosri taraf kya hota hai.",
             "points": [{"id": f"1.2-k{n}", "kind": "analogy" if n == 1 else "explain", "teaches": ["i1" if n < 3 else "i2"],
                         "says": says[n * 10:(n + 1) * 10], "screen": f"screen {n}"} for n in range(6)]}]}
        naksha = {"A": {"films": [{"id": "a1", "section": "1.2", "question": "Ghat par baarish kyun hoti hai?", "teaches": ["i1"]},
                                  {"id": "a2", "section": "1.2", "question": "Doosri taraf sookha kyun?", "teaches": ["i2"]}]}}
        plan = studio_script.film_questions(script, chapter, naksha)
        self.assertEqual([q["id"] for q in plan["questions"]], ["h1-2a", "h1-2b"])
        first, second = plan["questions"]
        # B8 (26 November 2026): the film opens on the script's own first line; the plan's question is its title only
        self.assertEqual(first["teacher_lines"][0], {"roman": says[0], "note": "explain · screen: screen 0",
                                                     "kind": "explain", "point": "1.2-k0"})
        self.assertEqual(first["question"], "Ghat par baarish kyun hoti hai?")
        self.assertEqual(second["question"], "Doosri taraf sookha kyun?")
        self.assertEqual(second["teacher_lines"][-1]["roman"], "Ab dekhte hain doosri taraf kya hota hai.")
        self.assertNotIn("Ab dekhte hain", first["teacher_lines"][-1]["roman"])
        self.assertTrue(first["script_lines"] and first["naksha"] is True)
        self.assertEqual(len(first["teacher_lines"]) + len(second["teacher_lines"]) - 1, 60)      # every line, and the bridge
        self.assertEqual([q["id"] for q in studio_script.film_questions(script, chapter, naksha, ["h1-2b"])["questions"]], ["h1-2b"])
        self.assertEqual(len(studio_script.film_questions(script, chapter, naksha, ["1.2"])["questions"]), 2)
        self.assertIn("THE CHAPTER'S SCRIPT", studio_film.messages(first, course="Class 9", language="Hinglish")[1]["content"])
        # an analogy line of the script is said on an aside shot
        made = film()
        lines = [{"roman": x["roman"], "kind": "analogy" if k == 1 else "explain", "point": "1.2-k1" if k == 1 else "1.2-k0"}
                 for k, x in enumerate(s for shot in made["shots"] for s in shot["sentences"])]
        q = dict(QUESTION, teacher_lines=lines, script_lines=True)
        self.assertIn("the script's analogy 1.2-k1 is not on its own picture", " | ".join(studio_film.teaching_problems(made, q)))

    def test_the_films_stage_reads_a_script_run(self):
        with tempfile.TemporaryDirectory() as folder:
            run_dir, map_dir = Path(folder) / "srun", Path(folder) / "nrun"
            run_dir.mkdir()
            map_dir.mkdir()
            lines = [s["roman"] for shot in film()["shots"] for s in shot["sentences"]]
            (run_dir / "script.json").write_text(json.dumps({"chapter_title": "Monsoon", "parts": [
                {"section": "1", "title": "Ghat", "bridge": "", "points": [
                    {"id": "1-k1", "kind": "explain", "teaches": ["i1", "i2"], "says": lines, "screen": "Ghat aur baadal"}]}]}),
                encoding="utf-8")
            (map_dir / "chapter_map.json").write_text(json.dumps({"items": {
                "i1": {"content": "Hawa chadhti hai", "content_type": "process", "block_ids": ["b1"]},
                "i2": {"content": "Vrishti chhaya", "content_type": "cause_effect", "block_ids": ["b2"]}}}), encoding="utf-8")
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), chapter_map=str(map_dir), videos="h1",
                                   out=str(Path(folder) / "out"), pages="", course="Class 9", language="Hinglish", model="",
                                   max_rounds=1)
            seen = {}

            class Client(FakeClient):
                def chat(self, *, model, messages, schema=None):
                    seen.setdefault("user", messages[1]["content"])
                    return super().chat(model=model, messages=messages, schema=schema)

            summary = vm_studio.run(args, client=Client([film()]), load=None, voice_maker=lambda: (FakeVoice(), None))
            self.assertIn("THE CHAPTER'S SCRIPT", seen["user"])
            self.assertIn("NOTE: explain · screen: Ghat aur baadal", seen["user"])
            self.assertEqual((summary["films"][0]["qid"], summary["films"][0]["teacher_lines"]), ("h1", 5))   # the opening line is two sentences


class ReviewFindings(unittest.TestCase):
    """The review of the third Q14 film (20 November 2026): flows that stop, labels on top of each other, a structure
    changing sides between pictures, two shots of 54 seconds."""

    def test_two_pins_on_one_spot_are_sent_back(self):
        bad = film()
        line = bad["shots"][0]["sentences"][1]
        line["roman"] = "Thylakoid ke andar lumen hai aur hawa barasti hai."
        line["pins"] = [{"label": "thylakoid", "x": 64, "y": 58}, {"label": "lumen", "x": 65, "y": 61}]
        found = " | ".join(studio_film.problems(bad, QUESTION))
        self.assertIn("labels 'thylakoid' and 'lumen' are 3% apart", found)
        line["pins"][1].update(x=72, y=70)
        self.assertNotIn("apart, on top of each other", " | ".join(studio_film.problems(bad, QUESTION)))

    def test_a_structure_keeps_its_side_from_picture_to_picture(self):
        def shot(sid, pump, synthase):
            return {"id": sid, "sentences": [{"pins": [{"label": "proton pump", "x": pump, "y": 50},
                                                       {"label": "ATP synthase", "x": synthase, "y": 40}]}]}
        flipped = {"shots": [shot("s4", 30, 72), shot("s5", 50, 50), shot("s6", 89, 25)]}
        found = studio_film.layout_problems(flipped)
        self.assertEqual(len(found), 1)
        self.assertIn("s6: 'proton pump' is left of 'atp synthase' in s4 but right of it here", found[0])
        self.assertEqual(studio_film.layout_problems({"shots": [shot("s4", 30, 72), shot("s6", 20, 80)]}), [])

    def test_a_long_shot_is_split(self):
        bad = film()
        bad["shots"][0]["sentences"][1]["roman"] = "Hawa yahan chadhkar thandi hoti hai aur barasti hai. " * 12
        self.assertIn("s1: ", " ".join(p for p in studio_film.problems(bad, QUESTION) if "characters of narration" in p))

    def test_a_short_flow_keeps_flowing_while_its_sentence_is_spoken(self):
        short = {"what": "dot", "points": [[0, 0], [9, 9]], "count": 1, "ms": 2000}
        long_trip = dict(short, ms=8000)
        looping = dict(short, loop=True)
        moved = studio_film.held([short, long_trip, looping], 10.0)
        self.assertEqual([m.get("hold") for m in moved], [True, None, None])
        self.assertNotIn("hold", short)                                  # the film itself is not changed
        made = film()
        made["shots"][0]["sentences"][1]["moves"] = [short]
        data = studio_film.player_data(made, images={}, audio={("s1", 1): {"uri": "", "dur": 9.0}}, chapter="", question=QUESTION)
        self.assertTrue(data["shots"][0]["sentences"][1]["moves"][0]["hold"])
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for hook in ("until:m.hold&&!m.loop&&until?until:0", "addMove(m,now+(m.at!=null?m.at*1000:300),now+300+(t.dur||0)*1000)", "if(!rep&&ac.until)"):
            self.assertIn(hook, page)


class TwoFilmsOf1163b(unittest.TestCase):
    """Navin on the two 11.6.3b films (23 November 2026): the first explained the mechanism better ("bolte huye screen par
    wahi step par dhyan jata hai jo ho rha hai"), its turbine was a real one, the second felt more khichdi."""

    def test_a_pin_and_a_move_start_as_their_name_is_said(self):
        roman = "Pehle pump kaam karta hai, phir H⁺ CF₀ se stroma mein lautte hain."
        self.assertIsNone(studio_film.said_at(["NADPH"], roman, 6.0))
        early, late = studio_film.said_at(["pump"], roman, 6.0), studio_film.said_at(["H+"], roman, 6.0)
        self.assertLess(early, late)
        self.assertLessEqual(studio_film.said_at(["stroma"], roman, 6.0), 6.0 - 1.5)     # room to finish in its line
        said = studio_film.word_times({"pins": [{"label": "stroma", "x": 50, "y": 20}, {"label": "lumen", "x": 50, "y": 80}],
                                       "moves": [{"what": "H+", "points": [[1, 1], [2, 2]]}]}, roman, 6.0)
        self.assertIn("at", said["pins"][0])
        self.assertNotIn("at", said["pins"][1])                  # never said: the player starts it with the line
        self.assertIn("at", said["moves"][0])
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("addLabel(p.t,p.x,p.y,p.w?'pin word':p.b?'pin new bubble':'pin new',now+(p.at!=null?p.at*1000:0),{short:p.s||'',moving:!!(p.w||p.m||p.b)})", page)
        self.assertIn("born=now+(m.at!=null?m.at*1000:300)", page[page.index("function handOff("):])

    def test_the_camera_stays_unless_the_line_brings_something_new(self):
        z = lambda x, y, s: {"x": x, "y": y, "scale": s}
        lines = [{"roman": "Dekho CF0.", "zoom": z(60, 60, 1.6), "pins": [{"label": "CF0"}]},
                 {"roman": "Kyun?", "zoom": z(30, 30, 1.4), "pins": [{"label": "x"}]},              # a question: still
                 {"roman": "Iska jawab aage.", "zoom": z(20, 20, 2.0)},                              # nothing new: still
                 {"roman": "Ab H+ chalta hai.", "zoom": z(62, 61, 1.65), "moves": [{"what": "H+"}]},  # a tiny shift: still
                 {"roman": "Ab stroma.", "zoom": z(40, 20, 1.2), "pins": [{"label": "stroma"}]}]
        got = [(c["x"], c["y"], c["scale"]) for c in studio_film.steady_camera(lines)]
        # (1.6 asked, played at SOFT since rule F1, Navin, 29 November 2026: "halka sa zoom just like adjusting camera
        # angle", demo f1d passed; at CAM_MAX from 24 November)
        self.assertEqual(got, [(60, 60, studio_film.CAM_TURN)] * 4 + [(40, 20, min(1.2, studio_film.CAM_TURN))])
        data = studio_film.player_data(film(), images={}, audio={}, chapter="", question=QUESTION)
        self.assertTrue(all(set(s["zoom"]) == {"x", "y", "scale"} for s in data["shots"][0]["sentences"]))

    def test_a_picture_draws_no_crowd_and_a_photo_no_model(self):
        made = film()
        made["shots"][0]["visual"]["image_prompt"] = "a thylakoid with visibly higher proton population space below"
        self.assertIn("crowd of molecules", " ".join(studio_film.crowd_problems(made)))
        made["shots"][0]["visual"]["image_prompt"] = "a thylakoid; leave the lumen clear for the protons BIE moves"
        self.assertEqual(studio_film.crowd_problems(made), [])
        # r4a (asli look): a crowd word on a structure is the look, not loose ions
        for fine in ("Retain curved crowded membrane and clear ion approach space below.",
                     "clear ion approach space below the densely packed proteins",
                     "a membrane crowded with protein complexes, ions moved by BIE"):
            made["shots"][0]["visual"]["image_prompt"] = fine
            self.assertEqual(studio_film.crowd_problems(made), [], fine)
        for crowd in ("a lumen packed with protons", "dense H⁺ ions near the channel", "many molecules in the stroma"):
            made["shots"][0]["visual"]["image_prompt"] = crowd
            self.assertIn("crowd of molecules", " ".join(studio_film.crowd_problems(made)), crowd)
        dam = {"id": "s6", "visual": {"type": "photo", "image_prompt": "16:9 photoreal glossy hydroelectric teaching model"}}
        self.assertIn("not a model", " ".join(studio_film.photo_problems({"shots": [dam]})))
        self.assertNotIn("glossy", studio_film.image_prompt(dam, "Glossy scientific realism, warm light"))
        real = {"id": "s7", "visual": {"type": "photo", "image_prompt": "a real dam; small scientific model inset upper right"}}
        self.assertEqual(studio_film.photo_problems({"shots": [real]}), [])
        cut = {"id": "s2", "visual": {"type": "cutaway", "image_prompt": "glossy ATP synthase in a membrane"}}
        self.assertNotIn("glossy ATP", studio_film.image_prompt(cut, "", "mixed"))      # another look is not also glossy
        self.assertIn("glossy ATP", studio_film.image_prompt(cut, "", "glossy"))

    def test_the_rest_dims_when_the_camera_closes_in(self):
        """Navin, 23 November 2026: "zoom sahi jagah, roshni sahi jagah"; the ATP synthase demo he passed dimmed all but
        the part in its close-up. Rule F1 (29 November 2026, "3 tez roshni", then "paas hai halka zoom aur roshni wali"):
        a strong light sits on the place the voice names (the line's light track) and glides to the next one; it no longer
        follows the zoom point (the old light, centred there and gentle on light pictures, was hardly seen and once lit
        empty stroma)."""
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn('<div class="spot" id="spot"></div>', page)
        cam = page[page.index("function camStep("):page.index("function toScreen(")]
        self.assertIn("spotlight();", cam)
        self.assertIn("if(cam.litAt){const c=toScreen(cam.litAt.x,cam.litAt.y);", cam)      # glides to the named place
        spot = page[page.index("function spotlight("):]
        self.assertIn("Math.min(1,cam.litK||0)", spot)                           # no light on a line naming nothing
        self.assertIn("'radial-gradient(ellipse 21% 30% at '+cam.lx.toFixed(1)+'% '+cam.ly.toFixed(1)+'%", spot)
        sentence = page[page.index("function sentence(k)"):page.index("function speak(")]
        self.assertIn("cam.litAt={x:p.x,y:p.y};camTo(p.x,p.y,SOFT,1800)", sentence)   # the slight turn goes with it

    def test_a_picture_leaves_room_for_the_checklist_and_never_draws_it(self):
        made = film()
        made["shots"][0]["visual"]["image_prompt"] = "a membrane; open space for an upper-center four-item checklist"
        self.assertIn("four-item", " ".join(studio_film.overlay_problems(made)))
        made["shots"][0]["visual"]["image_prompt"] = "a membrane; the upper centre is left clear"
        self.assertEqual(studio_film.overlay_problems(made), [])
        text = studio_film.messages(QUESTION, course="Geography", language="Hinglish")[0]["content"]
        self.assertIn("checklist, a panel, an", text)        # D6 (29 November 2026) adds insets and small pictures


class LookWordsAndLabelGaps(unittest.TestCase):
    """The two Q14 remakes of 20 November 2026: a look line with "copper left" and "central stalk" matched a cell picture's
    "upper left open" and "central vacuole", so ATP synthase was drawn on the cell again; and a move's label ended on a
    pin ("Patta" and "Dhoop" on one spot)."""

    LOOK = ("16:9 realistic journey, golden light aur teal shadows; leaf emerald, mesophyll cell translucent jade, chloroplast "
            "envelope sage green, thylakoid membrane dark green, stroma ivory-teal; proton pump copper left, ATP synthase right "
            "with amber CF0 ring, silver central stalk and violet six-lobed CF1 head facing stroma; H+ gold")

    def test_place_and_size_words_do_not_bring_a_structure_in(self):
        cell = ("Transparent cutaway of one mesophyll cell, large central vacuole, chloroplasts along the wall. Selected "
                "chloroplast right at 70,52. No molecular proteins. Leave upper left open for light.")
        grana = "Inside one chloroplast: thylakoid membrane stacks and the stroma around them, no proteins."
        membrane = "The thylakoid membrane with a proton pump at left and ATP synthase at right, stroma above."
        for prompt in (cell, grana):
            shared = studio_film.look_for(prompt, self.LOOK)
            for absent in ("ATP synthase", "proton pump", "central stalk", "CF1 head"):
                self.assertNotIn(absent, shared, (prompt[:30], shared))
        self.assertIn("mesophyll cell translucent jade", studio_film.look_for(cell, self.LOOK))
        self.assertIn("stroma ivory-teal", studio_film.look_for(grana, self.LOOK))
        shared = studio_film.look_for(membrane, self.LOOK)
        for present in ("proton pump copper left", "ATP synthase right with amber CF0 ring", "silver central stalk"):
            self.assertIn(present, shared)

    def test_a_pin_label_moves_off_a_wheels_name(self):
        # Photosynthesis q05 (batch 1, 21 November 2026): the "6 H2O" pin sat on the "Water-hisaab" wheel name for about
        # 15 seconds, because the keep-apart step skipped centre (math) labels; now they are fixed obstacles
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        place = page[page.index("function placeLabels("):page.index("// --- arrows and effects")]
        self.assertIn("fixed=labels.filter(l=>l.box.style.opacity==='1'&&l.math)", place)
        self.assertIn("...fixed.map(l=>l.box.getBoundingClientRect())", place)
        self.assertIn("querySelectorAll('.step')", place)              # G2: small names keep clear of the step numbers
        self.assertIn("for(let pass=0;pass<4;pass++)", place)

    def test_a_label_whose_place_left_the_screen_waits(self):
        # r4m of 11.6.3b (24 November 2026): the question's push-in left three labels squeezed on the bottom edge
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        place = page[page.index("function placeLabels("):page.index("// --- arrows and effects")]
        self.assertIn("inView=sx>=.5&&sx<=99.5&&sy>=.5&&sy<=99.5", place)
        # rule G4 (Navin, 29 November 2026): a name hides only when its place is off the screen; while the camera turns
        # slightly the names stay (before, every name hid on any lean)
        self.assertIn("cam.fade>=.98&&inView", place)
        self.assertNotIn("cam.s>=.98&&inView", place)

    def test_a_move_label_ending_on_a_pin_is_sent_back(self):
        bad = film()
        line = bad["shots"][0]["sentences"][1]
        line["roman"] = "Yeh patta dhoop le raha hai aur hawa barasti hai."
        line["pins"] = [{"label": "Patta", "x": 60, "y": 50}]
        line["moves"] = [dict(CLOUDS, label="Dhoop", points=[[10, 10], [60, 50]])]
        self.assertIn("labels 'Patta' and 'Dhoop' are 0% apart", " ".join(studio_film.problems(bad, QUESTION)))
        line["moves"][0]["points"] = [[10, 10], [30, 20]]
        self.assertNotIn("'Patta' and 'Dhoop'", " ".join(studio_film.problems(bad, QUESTION)))


class PictureCupboard(unittest.TestCase):
    """The almaari (Navin, 21 November 2026): the best picture of a scene is kept and used again; a new one is drawn only
    when no kept picture fits."""

    def cupboard(self, folder):
        run = Path(folder) / "run"
        (run / "films" / "img").mkdir(parents=True)
        made = film()
        made["shots"][0]["sentences"][1]["pins"] = [{"label": "Ghat", "x": 40, "y": 55}]
        (run / "films" / "q01.json").write_text(json.dumps({"film": made, "images": {"s1": "q01-s1.png"}}), encoding="utf-8")
        (run / "films" / "img" / "q01-s1.png").write_bytes(png_bytes())
        sys.path.insert(0, str(ROOT / "tools"))
        import picture_library
        return picture_library.build(Path(folder) / "qrun", [f"{run}|q01|s1|ghat-wall|mountain wall"], approved="Navin, 21 Nov 2026")

    def test_a_kept_picture_carries_what_it_shows_and_where(self):
        with tempfile.TemporaryDirectory() as folder:
            library = self.cupboard(folder)
            kept = library["pictures"][0]
            self.assertEqual((kept["id"], kept["file"], kept["scale"]), ("ghat-wall", "library/ghat-wall.png", "mountain wall"))
            self.assertIn({"label": "Ghat", "x": 40, "y": 30}, kept["places"])          # the first place a label is pinned
            self.assertTrue((Path(folder) / "qrun" / "library" / "ghat-wall.png").exists())
            self.assertEqual(vm_studio.kept_pictures(str(Path(folder) / "qrun"))[0]["id"], "ghat-wall")

    def test_the_maker_sees_the_cupboard_and_names_only_what_is_in_it(self):
        q = dict(QUESTION, library=[{"id": "ghat-wall", "type": "cutaway", "scale": "wall", "shows": "Mountain wall in rain",
                                     "places": [{"label": "Ghat", "x": 40, "y": 55}], "file": "library/ghat-wall.png"}])
        user = studio_film.messages(q, course="Class 9", language="Hinglish")[1]["content"]
        self.assertIn("THE PICTURE CUPBOARD", user)
        self.assertIn("- ghat-wall (cutaway, set -, scale: wall): Mountain wall in rain\n  labelled places: Ghat (40,55)", user)
        made = film()
        made["shots"][0]["visual"]["library"] = "ghat-wall"
        self.assertEqual(studio_film.library_problems(made, q), [])
        made["shots"][0]["visual"]["library"] = "sea-wall"
        self.assertIn("s1: no kept picture 'sea-wall'", " ".join(studio_film.library_problems(made, q)))
        self.assertNotIn("PICTURE CUPBOARD", studio_film.messages(QUESTION, course="Class 9", language="Hinglish")[1]["content"])

    def test_the_stage_uses_a_kept_picture_instead_of_drawing(self):
        with tempfile.TemporaryDirectory() as folder:
            self.cupboard(folder)
            run_dir = Path(folder) / "qrun"
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}), encoding="utf-8")
            made = film()
            made["shots"][0]["visual"].update(type="cutaway", library="ghat-wall", image_prompt="Mountain wall in monsoon rain, clouds climbing the western slope, wet green forest, painterly 3D.")
            client = FakeClient([made])
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01", out=str(Path(folder) / "out"),
                                   pages="", course="Class 9", language="Hinglish", model="", max_rounds=2)
            summary = vm_studio.run(args, client=client, load=None, voice_maker=lambda: (FakeVoice(), None))
            self.assertEqual(summary["status"], "ok", summary)
            self.assertEqual(summary["films"][0]["kept_pictures"], 1)
            self.assertEqual(client.images, 0)                          # nothing was drawn for the kept scene
            self.assertIn("almaari se 1 tasveer", (Path(folder) / "out" / "FILMS.md").read_text(encoding="utf-8"))

    def test_a_job_names_its_own_cupboard(self):
        """Navin, 24 November 2026: the first 11.6.3b film's real dam "almari mein bhi thi", yet the remake drew a new one,
        because a cupboard was read only beside the script run. A job now names its cupboard (``library``)."""
        with tempfile.TemporaryDirectory() as folder:
            self.cupboard(folder)                                    # the cupboard sits in qrun/
            script_run = Path(folder) / "srun"
            script_run.mkdir()
            (script_run / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}),
                                                       encoding="utf-8")
            made = film()
            made["shots"][0]["visual"].update(type="cutaway", library="ghat-wall", image_prompt="Mountain wall in monsoon rain, clouds climbing the western slope, wet green forest, painterly 3D.")
            client = FakeClient([made])
            args = SimpleNamespace(stage="films", source="", from_run=str(script_run), library=str(Path(folder) / "qrun"),
                                   videos="q01", out=str(Path(folder) / "out"), pages="", course="Class 9",
                                   language="Hinglish", model="", max_rounds=2)
            summary = vm_studio.run(args, client=client, load=None, voice_maker=lambda: (FakeVoice(), None))
            self.assertEqual((summary["status"], summary["films"][0]["kept_pictures"], client.images), ("ok", 1, 0))
            self.assertEqual([e["id"] for e in vm_studio.cupboard(args)], ["ghat-wall"])
        import codex_vm
        job = {"section": "studio", "stage": "films", "max_rounds": 5, "from_run": "https://x/s6",
               "library": "https://raw.githubusercontent.com/o/r/codex-jobs/prompts/c116-3b"}
        cmd = codex_vm.argv(job, Path("/tmp/out"), "python")
        self.assertEqual(cmd[cmd.index("--library") + 1], job["library"])

    def test_a_kept_picture_keeps_its_words(self):
        """A kept picture is already made and was chosen: its description is not sent back for its words."""
        made = film()
        made["shots"][0]["visual"].update(type="photo", library="dam", image_prompt="a photoreal hydroelectric model with "
                                          "a dense proton population and a four-item checklist")
        self.assertEqual(studio_film.crowd_problems(made) + studio_film.photo_problems(made) + studio_film.overlay_problems(made), [])
        made["shots"][0]["visual"]["library"] = ""
        self.assertEqual(len(studio_film.crowd_problems(made) + studio_film.photo_problems(made) + studio_film.overlay_problems(made)), 3)

    def test_a_moving_part_moves_enough_to_be_seen(self):
        """Navin, 24 November 2026: "photorealistic hisse abhi bhi nahi hilte": the turbine's sheen rolled but its wheel never
        turned, and a 19% wide CF1 head opened by 2.8%. A wheel facing us turns for real; a jaw moves with its size."""
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn(".part.p-wheel .pb{animation:spin", page)
        act = page[page.index("function doAct"):page.index("function addRiders")]
        self.assertIn("if(wheelLike(P))P.el.classList.add('p-wheel')", act)
        self.assertIn("const k=jawScale(P)", act)
        self.assertIn("function wheelLike(P)", page)
        self.assertIn("size/10", page[page.index("function jawScale(P)"):])

    def test_a_part_seen_from_the_side_turns_on_its_frames(self):
        """r2 of 11.6.3b (24 November 2026): the dam's turbine runner, seen from the side, did not move by a pixel. BIE
        draws its turn as frames (part_spin.py) and the player runs them while it spins, in place of the rotation."""
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("@keyframes rollframes", page)
        self.assertIn(".part.p-roll .roll img{animation-play-state:running}", page)
        self.assertIn(".part.p-roll .pb>img,.part.p-roll .sheen{opacity:0}", page)
        maker = page[page.index("function rollEl(s)"):]
        for said in ("im.style.width=(s.n*100)+'%'", "'steps('+s.n+')'", "(+s.pitch||60)/120"):
            self.assertIn(said, maker[:600])
        act = page[page.index("function doAct"):page.index("function addRiders")]
        self.assertIn("if(P.roll)P.el.classList.add('p-roll');else if(wheelLike(P))", act)
        self.assertIn("classList.remove('p-spin','p-wheel','p-roll')", act)
        self.assertIn("roll:!!roll", page[page.index("function partEl"):page.index("function rollEl")])


class LearnedFromFilmA(unittest.TestCase):
    """Navin compared every Q14 film (21 November 2026) and chose that BIE learn from his film A: a question before every
    mechanism, everyday pictures through the film, the whole mechanism shown (a turning machine turns, a returning process
    is a wheel), molecules meeting one at a time, named as they meet and timed to the word ("achhe coordination ke saath,
    khichdi si na pake"), and one picture set per machine."""

    def shot_with(self, roman, voice, **extra):
        made = film()
        line = made["shots"][1]["sentences"][0]
        line.update(roman=roman, voice=voice, **extra)
        return made

    def test_a_turning_machine_turns(self):
        made = self.shot_with("H+ ke flow se stalk ghoomta hai aur CF1 ki shape badalti hai.", "एच प्लस के फ़्लो से स्टॉक घूमता है।")
        self.assertIn("show it turning: the turning part of the picture turns", " ".join(studio_film.mechanism_problems(made)))
        made["shots"][1]["sentences"][0]["effects"] = [{"type": "spin", "x0": 40, "x1": 60, "y0": 30, "y1": 60}]
        self.assertNotIn("show it turning", " ".join(studio_film.mechanism_problems(made)))
        # on a photo or cutaway the stalk itself turns (routeS, 23 November 2026): a turn act shows it as well
        made["shots"][1]["sentences"][0]["effects"] = []
        made["shots"][1]["sentences"][0]["acts"] = [{"part": "stalk", "do": "turn", "toward": [], "turns": -120, "rider": ""}]
        self.assertNotIn("show it turning", " ".join(studio_film.mechanism_problems(made)))

    def test_made_again_needs_a_wheel(self):
        made = self.shot_with("Akhir mein RuBP dobara banta hai.", "आख़िर में आरयूबीपी दोबारा बनता है।")
        self.assertIn("show the return as a wheel", " ".join(studio_film.mechanism_problems(made)))

    def test_molecules_meet_one_at_a_time_and_named(self):
        meeting = dict(REACT)
        made = self.shot_with("Pehle CO2 aata hai, phir kuch banta hai.", "पहले CO2 आता है।", reacts=[meeting, dict(REACT)],
                              moves=[dict(CLOUDS), dict(CLOUDS)])
        found = " ".join(studio_film.mechanism_problems(made))
        self.assertIn("2 meetings in one sentence; one meeting at a time", found)
        self.assertIn("a meeting and 2 other flows", found)
        self.assertIn("RuBP takes part in the meeting but the line does not name it", found)
        self.assertIn("a mechanism is shown here but no question is asked", found)
        good = self.shot_with("Par 3-PGA kaise banta hai? Dekhiye, CO2 RuBP se judkar 3-PGA banata hai.",
                              "पर 3-PGA कैसे बनता है? देखिए, CO2 RuBP से जुड़कर 3-PGA बनाता है।", reacts=[meeting])
        self.assertEqual([p for p in studio_film.mechanism_problems(good) if "s2" in p], [])

    def test_the_flash_comes_when_the_product_is_named(self):
        meeting = {"inputs": [{"what": "ADP", "from": [10, 40]}, {"what": "Pi", "from": [10, 60]}], "at": [50, 40],
                   "outputs": [{"what": "ATP", "to": [80, 30]}], "label": "", "ms": 4000, "loop": False}
        roman = "ATP synthase ke CF1 par ADP aur Pi aate hain, aur aakhir mein yahan ATP banta hai."
        delay = studio_film.timed([meeting], roman, 10.0)[0]["delay"]
        word = roman.lower().index("yahan atp") + len("yahan ") 
        self.assertAlmostEqual(delay + 0.45 * 4.0, word / len(roman) * 10.0, places=1)     # the flash on "ATP", not "ATP synthase"
        self.assertNotIn("delay", studio_film.timed([meeting], "Kuch hota hai.", 5.0)[0])
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("addReact(r,now+300+(r.delay!=null?r.delay*1000:i*1400))", page)

    def test_a_question_in_half_the_shots_and_everyday_pictures(self):
        made = film()
        extra = json.loads(json.dumps(made["shots"][1]))
        for n in range(3, 6):
            made["shots"].append(dict(json.loads(json.dumps(extra)), id=f"s{n}"))
        found = " ".join(studio_film.mechanism_problems(made))
        self.assertIn("questions in 1 of 5 shots", found)
        self.assertIn("everyday picture(s) in the film", found)

    def test_glow_and_spin_are_placed_by_looking(self):
        shot = {"id": "s6", "sentences": [{"roman": "Stalk ghoomta hai.", "effects": [{"type": "spin", "x0": 70, "x1": 90, "y0": 20, "y1": 40}]}]}
        items = studio_film.place_items(shot)
        spin = [i for i in items if i["id"] == "s0.effect0"][0]
        self.assertEqual(spin["points"], [[80.0, 30.0]])
        studio_film.apply_places(items, {"items": [{"id": "s0.effect0", "visible": True, "points": [[50, 45]]}]})
        self.assertEqual(shot["sentences"][0]["effects"][0], {"type": "spin", "x0": 40, "x1": 60, "y0": 35, "y1": 55})

    def test_one_machine_keeps_one_picture_set(self):
        library = [{"id": "a-channel", "set": "A", "scale": "ATP synthase close up: channel"},
                   {"id": "b-head", "set": "B", "scale": "ATP synthase close up: head"},
                   {"id": "a-head", "set": "A", "scale": "ATP synthase close up: head"}]
        made = film()
        made["shots"][0]["visual"].update(type="cutaway", library="a-channel")
        made["shots"][1]["visual"].update(type="cutaway", library="b-head")
        self.assertIn("atp synthase close up comes from set 'B' here and from set 'A' in s1",
                      " ".join(studio_film.library_problems(made, {"library": library})))
        made["shots"][1]["visual"]["library"] = "a-head"
        self.assertEqual(studio_film.library_problems(made, {"library": library}), [])


class FirstHeadingFilms(unittest.TestCase):
    """The first two films cut from the chapter's script (11.7.2 part a, 11.6.3 part b, 23 November 2026) ended
    needs_fix after five rounds. Most rounds went to BIE's own misreadings: CO₂ and CF₀ written with subscripts were not
    found, a wheel station that became a 'dot' waited for "dot", the script's workshop analogy on two asides counted as
    0 everyday pictures, a plain "dobara" forced a wheel, a 'motor' kept picture that never existed, and the look's
    workshop clause put a motor into the chloroplast picture. The player ran an 18-carbon count off both sides and
    showed a pin and a wheel station of one name twice."""

    def wheel_shot(self, stations, *lines):
        cycle = {"x": 50, "y": 50, "rx": 20, "ry": 20, "label": "", "carriers": 1, "ms": 14000, "stations": stations}
        first = {"roman": "H⁺ CF₀ se lumen se stroma ko jaate hain.", "voice": "एच प्लस सीएफ़ ज़ीरो से जाते हैं।", "cycles": [cycle]}
        return {"shots": [{"id": "s5", "sentences": [first] + [{"roman": r, "voice": "कुछ।"} for r in lines]}]}

    def test_a_subscript_names_what_it_writes(self):
        self.assertEqual(studio_film._tokens("CO₂ aur CF₀"), studio_film._tokens("CO2 aur CF0"))
        self.assertIn("proton", studio_film._spoken_words("H⁺ jama hote hain"))
        made = LearnedFromFilmA().shot_with("Par 3-PGA kaise banta hai? Ek RuBP aur ek CO₂ milkar 3-PGA banate hain.",
                                            "पर 3-PGA कैसे बनता है? एक आरयूबीपी और एक सीओटू मिलकर 3-PGA बनाते हैं।", reacts=[dict(REACT)])
        self.assertNotIn("takes part in the meeting", " ".join(studio_film.mechanism_problems(made)))

    def test_a_wheel_station_with_a_short_name_or_a_plain_dot(self):
        stations = [{"at": 180, "label": "", "becomes": "H+", "takes": [], "gives": []},
                    {"at": 0, "label": "CF₀", "becomes": "H+", "takes": [], "gives": []}]
        made = self.wheel_shot(stations, "Return ke liye dobara proton pumping kyun nahi?", "Isliye CF₀ se return downhill hai.")
        self.assertEqual([p for p in studio_film.screen_problems(made, {}) if "station" in p], [])
        dot = [{"at": 0, "label": "RuBP", "becomes": "RuBP", "takes": [], "gives": []},
               {"at": 180, "label": "", "becomes": "dot", "takes": [], "gives": []}]
        found = " ".join(studio_film.screen_problems(self.wheel_shot(dot, "RuBP pool dobara banta hai.", "Aage badhte hain."), {}))
        self.assertNotIn("station 'dot'", found)
        self.assertIn("a station of the wheel is a plain dot with no label; label it", found)

    def test_an_aside_is_an_everyday_picture_and_a_script_film_keeps_the_scripts(self):
        made = film()
        extra = json.loads(json.dumps(made["shots"][1]))
        for n in range(3, 7):
            made["shots"].append(dict(json.loads(json.dumps(extra)), id=f"s{n}"))
        self.assertIn("0 everyday picture(s)", " ".join(studio_film.mechanism_problems(made)))
        self.assertNotIn("everyday picture(s)", " ".join(studio_film.mechanism_problems(made, {"script_lines": True})))
        made["shots"][3]["aside"] = made["shots"][4]["aside"] = True
        self.assertNotIn("everyday picture(s)", " ".join(studio_film.mechanism_problems(made)))

    def test_made_again_needs_a_making_word(self):
        shot = LearnedFromFilmA().shot_with
        for line in ("Lekin acceptor dobara kaise milta hai?", "Ab RuBP pool dobara banata hai.", "Pathway RuBP ko regenerate karta hai."):
            self.assertIn("show the return as a wheel", " ".join(studio_film.mechanism_problems(shot(line, "दोबारा।"))), line)
        self.assertNotIn("show the return as a wheel", " ".join(studio_film.mechanism_problems(
            shot("Return ke liye dobara proton pumping ki energy kyun nahi lagani?", "दोबारा प्रोटॉन पम्पिंग क्यों नहीं?"))))

    def test_the_everyday_look_stays_on_the_aside(self):
        look = ("16:9 realistic macro journey, warm soft light and matte hydrated textures; stroma cream, Rubisco teal; "
                "everyday workshop has a matte steel reusable mould and a charcoal electric motor.")
        world = "Chloroplast cutaway, cream stroma, matte biological textures, open centre for a bookkeeping wheel."
        aside = "Photorealistic everyday workshop: a steel reusable mould on a bench and an electric motor, warm light."
        self.assertNotIn("motor", studio_film.look_for(world, look))
        self.assertIn("stroma cream", studio_film.look_for(world, look))
        self.assertNotIn("motor", studio_film.look_for(world + " A workshop mould is drawn later.", look, aside=False))
        self.assertIn("reusable mould and a charcoal electric motor", studio_film.look_for(aside, look, aside=True))
        made = {"visual": {"type": "photo", "image_prompt": world + " Workshop mould shape."}, "aside": False}
        self.assertNotIn("electric motor", studio_film.image_prompt(made, look))

    def test_an_empty_cupboard_clears_a_named_picture(self):
        made = film()
        made["shots"][0]["visual"]["library"] = "motor"
        record = studio_film.write(FakeClient([made]), "m", QUESTION, max_rounds=1)
        self.assertEqual(record["film"]["shots"][0]["visual"]["library"], "")
        self.assertNotIn("no kept picture", " ".join(record["problems"]))
        kept = film()
        kept["shots"][0]["visual"]["library"] = "motor"
        self.assertIn("no kept picture 'motor'", " ".join(studio_film.library_problems(
            studio_film.without_empty_cupboard(kept, {"library": [{"id": "ghat"}]}), {"library": [{"id": "ghat"}]})))

    def test_a_wheel_moved_by_looking_stays_inside_the_picture(self):
        made = self.wheel_shot([{"at": 0, "label": "CF₀", "becomes": "H+", "takes": [], "gives": []}], "CF₀ se.")
        shot = made["shots"][0]
        items = studio_film.place_items(shot)
        wheel = [i for i in items if i["id"].endswith(".cycle0")][0]
        studio_film.apply_places(items, {"items": [{"id": wheel["id"], "visible": True, "points": [[90, 95]]}]})
        cycle = shot["sentences"][0]["cycles"][0]
        self.assertEqual((cycle["x"], cycle["y"]), (78.0, 78.0))
        self.assertNotIn("must sit inside the picture", " ".join(studio_film.motion_problems(shot["sentences"][0], set(), "s5")))

    def test_the_player_fits_a_count_and_keeps_one_label_per_name(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for part in ("function fitBeads(box)", "scale(var(--fit,1))", ".beads.wrap", "!like(g,groups[i+1])",
                     "Math.hypot(l.x-x,l.y-y)<12", "l.k!==labelRound", "labelRound++", "a.dim=true", "if(ac.dim)",
                     "fxBox.querySelectorAll('.beads').forEach(o=>"):
            self.assertIn(part, page)


class SectionFilmsLook(unittest.TestCase):
    """Navin on the first heading film (23 November 2026): "starting mein chamkti arrow line agar kis cheej ki taraf flow ya
    movement ka raasta hi dikhana hai to dusra mechanism ho" (card: "Cheez khud chale"), "kheechdi si pak gayi ... wo kadi
    nhi ban paati", and "pehale wale chamakdaar tarike se hi banao video"."""

    def test_a_route_is_the_thing_itself_moving_not_a_growing_line(self):
        grow = {"points": [[20, 70], [50, 50], [80, 40]], "label": "", "ms": 3000}
        route = {"roman": "Lumen ke H⁺ ATP synthase se stroma ki taraf lautte hain.", "voice": "एच प्लस लौटते हैं।", "grows": [grow]}
        self.assertIn("show the moving thing itself travelling on the route (moves), with no line",
                      " ".join(studio_film.motion_problems(route, set(), "s2 sentence 1")))
        tube = dict(route, roman="Pollen tube style se hokar ovule ki taraf badhti hai.")
        self.assertNotIn("growing line", " ".join(studio_film.motion_problems(tube, set(), "s2 sentence 1")))
        self.assertIn('"Cheez khud chale"', studio_film.INSTRUCTIONS)
        self.assertNotIn("a root tip, a signal", studio_film.INSTRUCTIONS)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for part in ("const TAIL=[", "tails.push(TAIL.map(", "(ac.tails[i]||[]).forEach((c,j)=>", "const hide=()=>"):
            self.assertIn(part, page)

    def test_a_glossy_picture_is_not_asked_to_be_matte(self):
        look = "16:9 macro journey, warm soft light and matte hydrated textures; stroma cream"
        shot = {"visual": {"type": "cutaway", "image_prompt": "Stroma close up, matte non-reflective proteins, cream fluid."}}
        made = studio_film.image_prompt(shot, look, "glossy")
        self.assertNotIn("matte", made.lower())
        self.assertNotIn("non-reflective", made)
        self.assertIn("warm soft light and hydrated textures", made)
        self.assertTrue(made.endswith(studio_film.CUTAWAY_SUFFIX))
        self.assertIn("matte", studio_film.image_prompt(shot, look, "mixed"))      # his 22 Nov look keeps its words
        self.assertIn("never write matte, non-reflective", studio_film.look_rule("glossy"))
        self.assertIn("{look_rule}", studio_film.INSTRUCTIONS)

    def test_a_picture_shows_what_its_lines_talk_about(self):
        made = film()
        made["shots"][0]["visual"].update(type="cutaway", image_prompt="Leaf mesophyll cutaway, cellulose walls, a large "
                                          "vacuole and chloroplasts along the wall, soft light.")
        line = made["shots"][0]["sentences"][1]
        line["roman"] = "Lumen ke H⁺ ka ATP synthase se stroma ki taraf return energy deta hai."
        self.assertIn("s1: its lines talk about ATP synthase but its picture is a whole-structure view",
                      " ".join(studio_film.picture_problems(made)))
        made["shots"][0]["visual"]["image_prompt"] = "Close molecular cutaway of the thylakoid membrane with ATP synthase right."
        self.assertEqual(studio_film.picture_problems(made), [])
        made["shots"][0]["visual"]["image_prompt"] = "Leaf mesophyll cutaway, cellulose walls, a large vacuole, soft light."
        line["part"] = "hook"                       # the opening question may ask before the journey
        self.assertEqual(studio_film.picture_problems(made), [])


class StuckCalls(unittest.TestCase):
    """The first 11.6 section job (23 November 2026) failed whole: one codex call did not finish in 30 minutes, and the
    films stage stopped with no film made."""

    def test_a_stuck_call_is_asked_once_more_and_a_later_failure_keeps_the_last_round(self):
        from bie.model_gateway.live.errors import ProviderError

        class Flaky(FakeClient):
            def __init__(self, answers, fail):
                super().__init__(answers); self.fail = list(fail); self.calls = 0
            def chat(self, *, model, messages, schema=None):
                self.calls += 1
                if self.fail and self.fail.pop(0):
                    raise ProviderError("timeout", "codex exec did not finish within 1800 s", provider="codex")
                return super().chat(model=model, messages=messages, schema=schema)

        once = Flaky([film()], [True, False])
        record = studio_film.write(once, "m", QUESTION, max_rounds=1)
        self.assertEqual(once.calls, 2)
        self.assertIsNotNone(record["film"])
        bad = film(); bad["shots"][0]["key"] = ""
        later = Flaky([bad], [False, True, True])
        record = studio_film.write(later, "m", QUESTION, max_rounds=3)
        self.assertEqual(record["film"]["shots"][0]["key"], "")
        self.assertIn("round 2: the maker's call failed", " ".join(record["problems"]))
        never = Flaky([], [True, True])
        with self.assertRaises(ProviderError):
            studio_film.write(never, "m", QUESTION, max_rounds=1)
        refused = Flaky([], [False]); refused.chat = lambda **k: (_ for _ in ()).throw(ProviderError("auth", "no", provider="codex"))
        with self.assertRaises(ProviderError):
            studio_film.write(refused, "m", QUESTION, max_rounds=1)

    def test_one_failed_film_does_not_stop_the_others(self):
        from bie.model_gateway.live.errors import ProviderError
        with tempfile.TemporaryDirectory() as folder:
            run_dir = Path(folder) / "qrun"; run_dir.mkdir()
            second = dict(QUESTION, id="q02")
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION, second]}), encoding="utf-8")
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01,q02", out=str(Path(folder) / "out"),
                                   pages="", course="Class 9", language="Hinglish", model="", max_rounds=1)

            class Client(FakeClient):
                def chat(self, *, model, messages, schema=None):
                    if "Ek hi hawa" in messages[1]["content"] and not hasattr(self, "q2"):
                        if not getattr(self, "n", 0) >= 2:
                            self.n = getattr(self, "n", 0) + 1
                            raise ProviderError("timeout", "codex exec did not finish within 1800 s", provider="codex")
                    return super().chat(model=model, messages=messages, schema=schema)

            summary = vm_studio.run(args, client=Client([film(), film()]), load=None, voice_maker=lambda: (FakeVoice(), None))
            rows = {r["qid"]: r for r in summary["films"]}
            self.assertTrue(rows["q01"].get("failed"))
            self.assertIn("the film was not made", rows["q01"]["problems"][0])
            self.assertFalse(rows["q02"].get("failed"))
            self.assertEqual(summary["status"], "needs_fix")
            self.assertTrue((Path(folder) / "out" / "films" / "q02.html").exists())


class PassedFilms(unittest.TestCase):
    """Seekh → BIE (CLAUDE.md): a film Navin passed must still pass every code check after any change. The first is Q14
    "A jaisi" (Navin, 21 November 2026: "isko pass maankar")."""

    def test_every_passed_film_still_passes(self):
        import gzip
        found = sorted((ROOT / "tests" / "fixtures" / "passed_outputs" / "studio").glob("*.json.gz"))
        self.assertTrue(found)
        for path in found:
            with gzip.open(path, "rt", encoding="utf-8") as f:
                kept = json.load(f)
            self.assertIn("Navin", kept["accepted"])
            self.assertEqual(studio_film.problems(kept["film"], kept["question"]), [], path.name)


class HybridRemakeOf1163b(unittest.TestCase):
    """Navin, 24 November 2026, on r2 of 11.6.3b: the same film in his hybrid look (matte + controlled light + structure),
    the camera tied to the words, each route drawn as a structure, parts that press, pull and grip, and enough labels."""

    def test_a_job_chooses_its_look(self):
        job = codex_vm.validate({"job": codex_vm.JOB_SCHEMA, "id": "r3-hybrid-test", "section": "studio", "stage": "films",
                                 "from_run": "https://example.org/runs/x", "look": "mixed"})
        self.assertIn("--look", codex_vm.argv(job, Path("/tmp/out"), "python"))
        with self.assertRaises(codex_vm.JobError):
            codex_vm.validate({"job": codex_vm.JOB_SCHEMA, "id": "r3-hybrid-test", "section": "studio", "stage": "films",
                               "from_run": "https://example.org/runs/x", "look": "neon"})
        hybrid = studio_film.messages({"id": "q", "question": "?", "points": []}, course="Biology", language="Hinglish",
                                      look="mixed")[0]["content"]
        self.assertIn("hybrid look (22 November 2026)", hybrid)
        self.assertNotIn("The pictures are glossy", hybrid)
        self.assertIn("hybrid look (22 November 2026)", studio_film.messages({"id": "q", "question": "?", "points": []},
                                                                           course="Biology", language="Hinglish")[0]["content"])
        self.assertIn("The pictures are glossy", studio_film.messages({"id": "q", "question": "?", "points": []},
                                                                      course="Biology", language="Hinglish",
                                                                      look="glossy")[0]["content"])
        machine = {"visual": {"type": "cutaway", "image_prompt": "ATP synthase in the thylakoid membrane, glossy"}, "sentences": []}
        whole = {"visual": {"type": "cutaway", "image_prompt": "a whole chloroplast, no individual proteins"}, "sentences": []}
        close, wide = studio_film.image_prompt(machine, "", "mixed"), studio_film.image_prompt(whole, "", "mixed")
        self.assertIn("real lipid bilayer with visible thickness", close)
        self.assertIn("controlled satin sheen", close)
        self.assertNotIn("membrane, glossy", close)                               # the maker's own "glossy" is taken out
        self.assertIn("every membrane with its real thickness", wide)

    def test_each_route_is_drawn_as_a_structure(self):
        shot = {"visual": {"type": "cutaway", "image_prompt": "ATP synthase in the membrane", "parts": []},
                "sentences": [{"pins": [{"label": "CF₀", "x": 48, "y": 58}],
                               "moves": [{"what": "H+", "label": "H⁺", "points": [[20, 85], [48, 55], [60, 20]]}]},
                              {"pins": [], "moves": [{"what": "H+", "label": "H⁺", "points": [[22, 84], [60, 22]]}]}]}
        clause = studio_film.route_clause(shot)
        self.assertIn("a real open channel in that structure", clause)
        self.assertIn("the channel through the CF₀ that H⁺ pass through, from the lower left to the upper centre", clause)
        self.assertEqual(clause.count("the channel through"), 1)                 # the same route once
        self.assertIn("draw no tube, pipe or ribbon", clause)
        self.assertIn(clause, studio_film.image_prompt(shot, "", "mixed"))
        photo = dict(shot, visual={"type": "photo", "image_prompt": "a dam"})
        self.assertEqual(studio_film.route_clause(photo), "")                    # a photo shows the real thing as it is
        self.assertEqual(studio_film.route_clause({"visual": {"type": "cutaway"}, "sentences": [{"moves": []}]}), "")

    def test_no_tube_for_things_in_open_fluid(self):
        """r3 of 11.6.3b (24 November 2026): routes of ATP, NADPH and sugar through the open stroma were drawn as invented
        tubes between the proteins. Only a route that passes a carrier gets a passage."""
        shot = {"visual": {"type": "cutaway", "image_prompt": "stroma with Rubisco", "parts": []},
                "sentences": [{"pins": [{"label": "stroma", "x": 50, "y": 40}, {"label": "biosynthetic reactions", "x": 60, "y": 50}],
                               "moves": [{"what": "ATP", "label": "ATP", "points": [[80, 30], [60, 45], [40, 50]]},
                                         {"what": "NADPH", "label": "NADPH", "points": [[10, 60], [50, 50]]}]}]}
        self.assertEqual(studio_film.route_clause(shot), "")
        shot["sentences"][0]["pins"].append({"label": "proton pump", "x": 30, "y": 55})
        shot["sentences"][0]["moves"].append({"what": "H+", "label": "H⁺", "points": [[30, 80], [30, 55], [30, 30]]})
        clause = studio_film.route_clause(shot)
        self.assertIn("the channel through the proton pump that H⁺ pass through", clause)
        self.assertNotIn("ATP pass", clause)

    def test_a_big_part_is_not_pushed_into_and_a_light_picture_dims_gently(self):
        big = [{"id": "lobe", "box": [20, 0, 78, 58]}]
        line = {"dur": 6.0, "acts": [{"part": "lobe", "do": "squeeze", "at": 1.0}], "moves": [], "reacts": []}
        self.assertEqual(studio_film.camera_track(line, big), [])                # already fills the frame
        import base64, io
        from PIL import Image
        def uri(colour):
            out = io.BytesIO()
            Image.new("RGB", (32, 18), colour).save(out, "PNG")
            return "data:image/png;base64," + base64.b64encode(out.getvalue()).decode()
        self.assertGreater(studio_film.lightness(uri((240, 232, 215))), 0.85)   # r3's cream
        self.assertLess(studio_film.lightness(uri((10, 40, 50))), 0.2)          # the glossy films' dark teal
        self.assertIsNone(studio_film.lightness(""))
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("const dark=.5;", page)       # rule F1's strong light on every picture (29 November 2026)

    def test_the_camera_goes_where_the_voice_is(self):
        layers = [{"id": "head", "box": [50, 20, 70, 50]}]
        line = {"dur": 6.0, "acts": [{"part": "head", "do": "squeeze", "at": 2.0}],
                "moves": [{"what": "H+", "points": [[20, 80], [40, 50], [60, 30]], "at": 3.5, "ms": 2500}], "reacts": []}
        track = studio_film.camera_track(line, layers)
        self.assertEqual((track[0]["at"], track[0]["x"], track[0]["y"]), (1.7, 60.0, 35.0))    # the head, as it is named
        self.assertTrue(studio_film.TRACK_MIN <= track[0]["scale"] <= studio_film.TRACK_MAX)
        moving = studio_film.camera_track({"dur": 6.0, "acts": [], "reacts": [],
                                           "moves": [{"what": "H+", "points": [[20, 80], [60, 30]], "at": 1.0, "ms": 2500}]}, [])
        self.assertEqual([(c["x"], c["y"]) for c in moving], [(20, 80), (60, 30)])              # followed to where it goes
        self.assertEqual(studio_film.camera_track(dict(line), layers, question=True), [])        # a question holds still
        end = studio_film.camera_track({"dur": 6.0, "acts": [], "moves": [], "reacts": []}, [], last=True)
        self.assertEqual((end[-1]["x"], end[-1]["y"], end[-1]["scale"]), (50.0, 50.0, 1.0))   # the shot ends on the whole
        self.assertLessEqual(len(studio_film.camera_track(line, layers, last=True)), 3)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        sentence = page[page.index("function sentence(k)"):page.index("function speak(")]
        self.assertIn("tr.forEach(c=>setTimeout(()=>{if(my===token&&ki===k){", sentence)
        self.assertIn("camTo(c.x,c.y,Math.min(TURN,Math.max(1,c.scale||1)),c.ms||1200,!!c.light)", sentence)

    def test_parts_press_pull_and_grip(self):
        import sys as _sys
        _sys.path.insert(0, str(ROOT / "tests"))
        from test_film_parts import acts_film
        made = acts_film()
        lines = made["shots"][0]["sentences"]
        lines[1]["acts"][1].update(do="grab", rider="ADP")
        lines[2]["acts"].append({"part": "beta_top", "do": "suck", "toward": [60, 40], "turns": 0, "rider": ""})
        said = " ".join(studio_film.parts_problems(made))
        self.assertIn("suck on 'beta_top' needs rider: the molecule it pulls in", said)
        self.assertNotIn("grab on 'beta_top' needs rider", said)
        for act in ("squeeze", "suck", "grab"):
            self.assertIn(act, studio_film.DOES)
            self.assertIn(act, studio_film.ACT_WORDS)
        self.assertIn("squeeze (the part is pressed and gives", studio_film.INSTRUCTIONS)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        act = page[page.index("function doAct"):page.index("function addRiders")]
        self.assertIn("if(a.do==='squeeze'){if(!instant){squash(P,now,T,.8,1500)", act)
        self.assertIn("if(a.do==='suck'&&T){if(!instant)suction(P,T,a.rider,now);return;}", act)
        self.assertIn("holdAt(T,a.rider,now,instant,P)", act)
        self.assertIn("squash(P,now+1350,T,.88,700)", act)                       # a part that sticks gives on contact
        self.assertIn("addLabel(P.name,P.c[0]", act)                              # named as it acts
        self.assertIn("scale(${(n.s*chew*px).toFixed(4)},${(n.s*chew*py).toFixed(4)})", page)

    def test_part_names_reach_the_player(self):
        film = {"shots": [{"id": "s1", "visual": {"type": "cutaway", "parts": [{"id": "head", "name": "CF₁ head"}]},
                           "sentences": [{"roman": "CF₁ head dabta hai.", "acts": [{"part": "head", "do": "squeeze"}]}]}]}
        data = studio_film.player_data(film, images={}, audio={}, chapter="", question={"id": "q"},
                                       parts={"s1": [{"id": "head", "img": "data:x", "box": [40, 20, 60, 50]}]})
        shot = data["shots"][0]
        self.assertEqual(shot["parts"][0]["name"], "CF₁ head")
        self.assertEqual(shot["sentences"][0]["acts"][0]["do"], "squeeze")
        self.assertTrue(shot["sentences"][0]["track"])                          # the camera goes to the head, then the whole


def _membrane_film():
    """A small cutaway film under the 24 November 2026 rules (its shots name their place)."""
    pins = [{"label": "Proton pump", "x": 22, "y": 55}, {"label": "CF₀", "x": 70, "y": 58}]
    return {"title": "Pump aur synthase", "look": "hybrid", "shots": [
        {"id": "s1", "title": "Membrane", "key": "Pump H⁺ andar bhejta hai", "covers": [0], "place": "Thylakoid membrane",
         "visual": {"type": "cutaway", "image_prompt": "Thylakoid membrane with a proton pump at left and ATP synthase with "
                    "its CF0 channel at right", "svg": "", "library": "",
                    "parts": [{"id": "pump", "name": "Proton pump", "looks": "teal complex in the membrane at left"}]},
         "dive": {"x": -1, "y": -1}, "aside": False,
         "sentences": [{"roman": "Thylakoid ke andar H⁺ kaise jama hote hain?", "pins": [], "moves": [], "acts": []},
                       {"roman": "Proton pump H⁺ ko stroma se pakadkar lumen mein chhodta hai.", "pins": pins[:1],
                        "moves": [], "acts": [{"part": "pump", "do": "carry", "toward": [22, 80], "turns": 0, "rider": "H+"}]},
                       {"roman": "Ab aap poochhenge ki CF₀ se H⁺ kaise lautte hain?", "pins": pins[1:], "moves": [],
                        "acts": []}]},
        {"id": "s2", "title": "Channel", "key": "CF₀ ka raasta", "covers": [0], "place": "CF₀",
         "visual": {"type": "cutaway", "image_prompt": "Close-up of the CF0 ring of ATP synthase in the membrane", "svg": "",
                    "library": "", "parts": []},
         "dive": {"x": 70, "y": 58}, "aside": False,
         "sentences": [{"roman": "Dekhiye, H⁺ CF₀ ke raaste se stroma mein lautte hain.", "pins": [],
                        "moves": [{"what": "H+", "label": "H⁺", "points": [[70, 85], [70, 40]], "count": 3, "ms": 2000,
                                   "loop": False}], "acts": []}]}]}


class LivingWorldAndQuestions(unittest.TestCase):
    """Navin, 24 November 2026, after r3 of 11.6.3b passed its hybrid look: a living membrane, a proton pump that grips H⁺
    and lets it go in the lumen, questions said as questions and shown on the screen with the camera on what they ask
    about, and a clear zoom when the film goes inside a part."""

    def test_a_question_says_that_a_question_comes(self):
        made = _membrane_film()
        self.assertEqual(studio_film.question_problems(made), [])
        made["shots"][0]["sentences"][2]["roman"] = "CF₀ se H⁺ kaise lautte hain?"
        found = studio_film.question_problems(made)
        self.assertEqual(len(found), 1)
        self.assertIn("Ab aapke man mein sawaal utha hoga", found[0])
        self.assertIn("s1 sentence 3", found[0])
        made["shots"][0]["sentences"][2]["roman"] = "Ab aapke man mein sawaal utha hoga ki CF₀ se H⁺ kaise lautte hain?"
        self.assertEqual(studio_film.question_problems(made), [])
        for shot in made["shots"]:          # a film made before these rules (no place) keeps the rules it was passed under
            shot.pop("place")
        made["shots"][0]["sentences"][2]["roman"] = "CF₀ se H⁺ kaise lautte hain?"
        self.assertEqual(studio_film.question_problems(made), [])
        self.assertIn("Ab aap poochhenge", studio_film.INSTRUCTIONS)

    def test_the_question_is_on_the_screen_and_the_camera_goes_to_what_it_asks_about(self):
        data = studio_film.player_data(_membrane_film(), images={}, audio={}, chapter="Photosynthesis", question=QUESTION)
        asked = data["shots"][0]["sentences"][2]
        self.assertEqual(asked["ask"]["q"], "CF₀ se H⁺ kaise lautte hain?")       # the opener stays in the voice only
        self.assertEqual((asked["ask"]["x"], asked["ask"]["y"]), (70.0, 58.0))      # CF₀, pinned in this shot
        self.assertEqual(asked["track"], [{"at": 0.15, "x": 70.0, "y": 58.0, "scale": studio_film.ASK_SCALE, "ms": 1300}])
        opening = data["shots"][0]["sentences"][0]
        self.assertEqual(opening["ask"]["q"], "Thylakoid ke andar H⁺ kaise jama hote hain?")
        self.assertNotIn("ask", data["shots"][0]["sentences"][1])
        self.assertEqual(studio_film.question_subject("Ab sawaal uthta hai ki yeh kyun hota hai?", {}, []), None)
        self.assertEqual(studio_film.camera_track({"ask": {"q": "?"}}, [], question=True), [])

    def test_a_pump_grips_what_it_moves_and_lets_it_go(self):
        made = _membrane_film()
        self.assertEqual(studio_film.carry_problems(made), [])
        self.assertEqual(studio_film.parts_problems(made), [])
        line = made["shots"][0]["sentences"][1]
        line["acts"] = []
        line["moves"] = [{"what": "H+", "label": "H⁺", "points": [[22, 30], [22, 55], [22, 80]], "count": 2, "ms": 2000,
                          "loop": False}]
        found = studio_film.carry_problems(made)
        self.assertEqual(len(found), 1)
        self.assertIn("carry", found[0])
        line["roman"] = "H⁺ yahan pump ke bina CF₀ se lautte hain."            # a line about not pumping is left alone
        line["pins"] = []
        self.assertEqual(studio_film.carry_problems(made), [])
        bad = _membrane_film()
        bad["shots"][0]["sentences"][1]["acts"][0].update(rider="", toward=[])
        said = " ".join(studio_film.parts_problems(bad))
        self.assertIn("carry on 'pump' needs toward", said)
        self.assertIn("needs rider", said)
        self.assertIn("carry (the part grips the rider on its near side", studio_film.INSTRUCTIONS)
        fresh = _membrane_film()
        items = studio_film.place_items(fresh["shots"][0], fresh["shots"][1])      # BIE places the let-go point too
        self.assertTrue(any("lets the molecule go" in it["what"] for it in items))
        self.assertTrue(any(it["what"].startswith("the point the next shot dives into: CF₀") for it in items))
        self.assertIn("pakadkar us paar chhodta hai", studio_film.ACT_WORDS["carry"])

    def test_a_dive_goes_inside_a_new_place_that_the_picture_before_shows(self):
        made = _membrane_film()
        self.assertEqual(studio_film.place_problems(made), [])
        made["shots"][1]["place"] = "Thylakoid membrane"
        self.assertIn("same place", studio_film.place_problems(made)[0])
        made["shots"][1]["place"] = "Mitochondria"
        self.assertIn("does not show", studio_film.place_problems(made)[0])
        made["shots"][1]["place"] = ""
        self.assertIn("1 to 4 words", studio_film.place_problems(made)[0])
        self.assertIn("GOING INSIDE", studio_film.INSTRUCTIONS)

    def test_the_player_gets_the_path_of_places_and_the_living_world(self):
        made = _membrane_film()
        made["shots"].append({"id": "s3", "title": "Baandh", "key": "Baandh jaisa", "covers": [0], "place": "Baandh",
                              "visual": {"type": "photo", "image_prompt": "A real dam", "svg": "", "library": "", "parts": []},
                              "dive": {"x": -1, "y": -1}, "aside": True, "sentences": made["shots"][1]["sentences"]})
        biology = dict(QUESTION, course="NEET + Class 11 Biology (NCERT), Chapter 11: Photosynthesis in Higher Plants")
        data = studio_film.player_data(made, images={}, audio={}, chapter="Photosynthesis", question=biology)
        self.assertEqual([s["path"] for s in data["shots"]], [["Thylakoid membrane"], ["Thylakoid membrane", "CF₀"], None])
        self.assertEqual([s["alive"] for s in data["shots"]], [True, True, False])
        physics = studio_film.player_data(made, images={}, audio={}, chapter="Motion", question=dict(QUESTION, course="Class 11 Physics"))
        self.assertEqual([s["alive"] for s in physics["shots"]], [False, False, False])   # a graph does not wave (job ph19c)
        for course in ("", "Class 11 Chemistry", "Class 11 Geography, Climate", "Rajniti Vigyaan"):       # nothing says it lives
            still = studio_film.player_data(made, images={}, audio={}, chapter="", question=dict(QUESTION, course=course))
            self.assertFalse(any(s["alive"] for s in still["shots"]), course)
        made["shots"][0]["abstract"] = True                                                  # a pH strip in a Biology film
        strip = studio_film.player_data(made, images={}, audio={}, chapter="Photosynthesis", question=biology)
        self.assertEqual([s["alive"] for s in strip["shots"]], [False, True, False])
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for needed in ("function aliveStep(", "function carry(", "function askStep(", "function setPath(",
                       "camTo(s.dive.x,s.dive.y,2,750)", "canvas.alive"):
            self.assertIn(needed, page)
        self.assertIn("living, flexible sheet", studio_film.CUTAWAY_STYLES["close_up"])


class QuestionPauseAndGentleCamera(unittest.TestCase):
    """Navin, 24 November 2026, 19:21, on r4: a question is on the screen while asked, a second's pause after it, then it
    goes; and the camera no longer hides most of the picture to show the part being talked about."""

    def test_every_camera_move_keeps_the_picture_in_view(self):
        made = _membrane_film()
        for shot in made["shots"]:
            for sentence in shot["sentences"]:
                sentence["zoom"] = {"x": 60, "y": 50, "scale": 2.0}         # a maker that still asks to go close
        data = studio_film.player_data(made, images={}, audio={}, chapter="Photosynthesis", question=QUESTION)
        scales = [s["zoom"]["scale"] for shot in data["shots"] for s in shot["sentences"]]
        scales += [c["scale"] for shot in data["shots"] for s in shot["sentences"] for c in s.get("track") or []]
        self.assertTrue(scales)
        self.assertLessEqual(max(scales), studio_film.CAM_TURN)
        layers = [{"id": "head", "box": [55, 25, 60, 30]}]                   # a small part: once a 2.0 push-in
        track = studio_film.camera_track({"dur": 5.0, "acts": [{"part": "head", "do": "squeeze", "at": 1.0}],
                                          "moves": [{"what": "H+", "points": [[10, 80], [70, 20]], "at": 2, "ms": 2000}],
                                          "reacts": [{"at": [40, 40], "delay": 3}]}, layers)
        self.assertLessEqual(max(c["scale"] for c in track), studio_film.CAM_MAX)
        self.assertIn("{zoom_rule}", studio_film.INSTRUCTIONS)
        self.assertIn("scale 1.0 to 1.1", studio_film.ZOOM_RULE_29NOV)       # rule F1 (29 November 2026), off since 1 December
        self.assertIn("scale 1.0 to 1.3", studio_film.zoom_rule())
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("const CAM_MAX=1.3,SOFT=1.1;", page)
        self.assertNotIn("Math.min(2.2,", page)
        self.assertIn("camTo(s.dive.x,s.dive.y,2,750)", page)                 # a dive still goes inside

    def test_the_question_waits_a_second_then_goes(self):
        from bie.brain import studio_voice
        line = lambda text, dur=3.0: {"text": text, "dur": dur}
        found = studio_voice.gaps([line("Ab sawaal uthta hai ki CF₀ kya karta hai?"), line("Woh H⁺ ko lautata hai."),
                                   line("Ruko, pehle khud socho: kyun?"), line("Isliye."), line("Aakhri.")])
        self.assertEqual(round(found[0] + studio_voice.QUESTION_PAUSE, 2), studio_voice.ASK_PAUSE)
        self.assertEqual(round(found[2] + studio_voice.THINK_PAUSE, 2), studio_voice.THINK_ASK_PAUSE)
        # rule C4 (Navin, 29 November 2026, demos of 1 s and 2 s on 11.6.3 d-s7: "2 second"); rule H3, a think question
        # ("Ruko, pehle khud socho"), waits three seconds with a "?" and a small clock
        self.assertEqual(studio_voice.ASK_PAUSE, 2.0)
        self.assertEqual(studio_voice.THINK_ASK_PAUSE, 3.0)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        step = page[page.index("function askStep("):page.index("function sentence(")]
        self.assertIn("if(ask&&(ask.si!==si||k!==ask.k))askGone();", step)   # gone as the next line starts
        self.assertIn(".qcard.gone{animation:qout .55s both}", page)
        self.assertNotIn(".qcard.old", page)


class SeekhFromR4(unittest.TestCase):
    """What r4 of 11.6.3b taught (24 November 2026): the question opener and the script's lines fought for two rounds, a
    mechanism question could not be added to a film told in the script's lines, a line said a question came but ended
    without ?, and two pictures carried a small picture of another place."""

    def test_a_film_told_in_lines_asks_where_its_lines_ask(self):
        made = _membrane_film()
        for sentence in made["shots"][0]["sentences"]:
            sentence["roman"] = sentence["roman"].replace("?", ".")
            sentence["voice"] = sentence["roman"]
        made["shots"][0]["sentences"][1]["reacts"] = [{"inputs": [], "at": [50, 50], "outputs": []}]
        self.assertTrue(any("no question is asked" in p for p in studio_film.mechanism_problems(made, {})))
        lined = {"teacher_lines": [{"roman": "x"}], "script_lines": True}
        self.assertFalse(any("no question is asked" in p for p in studio_film.mechanism_problems(made, lined)))
        self.assertIn("Where the script asks, the film asks", studio_film.SCRIPT_PART)
        self.assertIn("Ab aap poochhenge", studio_film.SCRIPT_PART)
        self.assertIn("Ab aap poochhenge", studio_film.TEACHER_PART)

    def test_a_line_that_says_a_question_comes_ends_with_its_question_mark(self):
        made = _membrane_film()
        made["shots"][0]["sentences"][2]["roman"] = "Ab aap poochhenge ki CF₀ se H⁺ kaise lautte hain"
        found = studio_film.question_problems(made)
        self.assertEqual(len(found), 1)
        self.assertIn("does not end with ?", found[0])
        made["shots"][0]["sentences"][2]["roman"] = "Ab sawaal banta hai, aur iska jawab CF₀ mein hai."
        self.assertEqual(studio_film.question_problems(made), [])        # no question word: not a question

    def test_a_picture_shows_one_place_without_an_inset(self):
        made = _membrane_film()
        made["shots"][0]["visual"]["image_prompt"] += ". Small upper-left anatomical inset of the whole thylakoid."
        found = studio_film.overlay_problems(made)
        self.assertEqual(len(found), 1)
        self.assertIn("shows one place", found[0])


class PictureColours(unittest.TestCase):
    """r4 of 11.6.3b (24 November 2026): the film gave CF₀ amber and one picture drew it blue. Code reads each part's
    colour from the film's own words, looks at the drawn picture around its label, and draws the picture once more
    with the colours written out; the redraw is kept only when it is right."""

    FIX = ROOT / "tests" / "fixtures" / "film_colours"

    def setUp(self):
        from bie.brain import picture_colours
        self.pc = picture_colours
        self.real = json.loads((self.FIX / "r4-s4.json").read_text(encoding="utf-8"))

    def picture(self, path, part=(30, 110, 230), ground=(235, 225, 200), ring=None, size=(320, 180)):
        """A plain picture with one coloured disc at (50%, 50%), and if asked a ring of another colour around it."""
        from PIL import Image, ImageDraw
        image = Image.new("RGB", size, ground)
        draw = ImageDraw.Draw(image)
        if ring:
            draw.ellipse([size[0] / 2 - 26, size[1] / 2 - 26, size[0] / 2 + 26, size[1] / 2 + 26], fill=ring)
        draw.ellipse([size[0] / 2 - 9, size[1] / 2 - 9, size[0] / 2 + 9, size[1] / 2 + 9], fill=part)
        image.save(path)
        return path

    def shot(self, prompt, label="CF₀", kind="cutaway", library=""):
        return {"id": "s4", "visual": {"type": kind, "image_prompt": prompt, "library": library},
                "sentences": [{"pins": [{"label": label, "x": 50, "y": 50}]}]}

    def test_colours_are_read_from_the_film_words_both_ways(self):
        look = ("Deep-teal thylakoid membranes, enclosed gold lumen, granular ivory stroma, amber CF₀, copper stalk, "
                "violet six-lobed CF₁ aur dark-red proton transport complex")
        names = ["CF₀", "CF₁", "Lumen", "Stroma", "Thylakoid membrane", "Proton pump", "ATP synthase"]
        prompt = ("Amber CF0 at 65,73 spans deep-teal thylakoid membrane; violet six-lobed alpha3 beta3 CF1 at 65,30; "
                  "enclosed gold lumen below; granular ivory stroma above; proton pump rust red")
        found = self.pc.stated_colours(prompt, look, names)
        self.assertEqual(found["cf0"], "amber")
        self.assertEqual(found["cf1"], "violet")
        self.assertEqual(found["lumen"], "gold")
        self.assertEqual(found["thylakoid membrane"], "teal")
        self.assertEqual(found["proton pump"], "rust-red")          # a name, then its colour
        self.assertNotIn("stroma", found)                           # ivory says nothing about hue

    def test_a_place_word_a_verb_or_another_colour_ends_the_run(self):
        names = ["Lumen", "Stroma", "Thylakoid membrane", "ATP synthase", "Chlorophyll a"]
        found = self.pc.stated_colours("deep-teal membrane encloses gold lumen; many gold proton spheres in stroma; "
                                       "ATP synthase amber ring–silver stalk–violet head; pale aqua stroma; "
                                       "blue-green chlorophyll a", "", names)
        self.assertEqual(found.get("lumen"), "gold")                # not the teal before 'encloses'
        self.assertNotIn("stroma", found)                           # 'in' ends gold's run; 'pale aqua' is a tint
        self.assertNotIn("atp synthase", found)                     # a part of many colours gets none
        self.assertEqual(found.get("chlorophyll a"), "blue-green")
        self.assertTrue(self.pc._in(__import__("numpy").array([180.0]), self.pc.bands("blue-green")).all())

    def test_a_look_colour_is_checked_only_where_the_shot_draws_that_part(self):
        look = "electrons red and NADP+/NADPH violet"
        self.assertEqual(self.pc.stated_colours("PS I right; acceptor machinery at 84,34", look, ["NADPH"]), {})
        self.assertEqual(self.pc.stated_colours("NADPH forms at 84,34", look, ["NADPH"]), {"nadph": "violet"})

    def test_the_real_r4_picture_is_caught_and_the_amber_one_passes(self):
        blue = self.pc.colour_problems(self.real["r4"]["shot"], self.FIX / "r4-s4-cf0-blue.jpg", self.real["r4"]["look"])
        self.assertEqual([(p["label"], p["stated"], p["seen"]) for p in blue], [("CF₀", "amber", "blue")])
        self.assertIn("drawn again", blue[0]["text"])
        amber = self.pc.colour_problems(self.real["r4m"]["shot"], self.FIX / "r4m-s4-cf0-amber.jpg", self.real["r4m"]["look"])
        self.assertEqual(amber, [])
        self.assertIn("CF₀ is amber, never blue", self.pc.recolour_note(blue))

    def test_only_a_clear_wrong_colour_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            shot = self.shot("amber CF0 in the membrane")
            wrong = self.picture(Path(tmp) / "blue.png")
            self.assertEqual(len(self.pc.colour_problems(shot, wrong)), 1)
            right = self.picture(Path(tmp) / "amber.png", part=(230, 160, 30))
            self.assertEqual(self.pc.colour_problems(shot, right), [])
            # a blue cofactor glowing inside an amber protein: the wider ring holds the stated colour
            inside = self.picture(Path(tmp) / "inside.png", ring=(230, 160, 30))
            self.assertEqual(self.pc.colour_problems(shot, inside), [])
            # the label point rests on the picture's own background (water, stroma): nothing to judge
            water = self.picture(Path(tmp) / "water.png", part=(30, 110, 230), ground=(30, 110, 230))
            self.assertEqual(self.pc.colour_problems(shot, water), [])
            # a kept picture and an everyday photo are not checked
            self.assertEqual(self.pc.colour_problems(self.shot("amber CF0", library="atp-1"), wrong), [])
            self.assertEqual(self.pc.colour_problems(self.shot("amber CF0", kind="photo"), wrong), [])

    def recolour_with(self, colours, place_moves=True):
        """vm_studio.recolour with a fake image maker that draws the given part colours in turn."""
        test = self

        class Maker:
            def __init__(self):
                self.prompts = []

            def generate_image(self, prompt, out, model=None):
                self.prompts.append(prompt)
                if not colours:
                    raise RuntimeError("image service down")
                test.picture(Path(out), part=colours.pop(0))
                return {"file": Path(out).name}

        def fake_place(client, model, shot, nxt, part):
            if place_moves:
                shot["sentences"][0]["pins"][0]["moved"] = True
            return {"items": 1, "moved": 1, "usage": {"input_tokens": 7, "output_tokens": 3}}

        return Maker(), fake_place

    def run_recolour(self, colours, tmp):
        maker, fake_place = self.recolour_with(colours)
        shot = self.shot("16:9 cutaway. Amber CF0 at 50,50. No text.")
        before = json.loads(json.dumps(shot))
        first = self.picture(Path(tmp) / "q-s4.png")                 # CF₀ drawn blue
        original = studio_film.place
        studio_film.place = fake_place
        try:
            result = vm_studio.recolour(maker, "m", shot, before, None, first, "", None, {"moved": 0})
        finally:
            studio_film.place = original
        return maker, shot, result

    def test_a_redraw_that_fixes_the_colour_is_kept(self):
        with tempfile.TemporaryDirectory() as tmp:
            maker, shot, (saved, placed, said, usage, drawn) = self.run_recolour([(230, 160, 30)], tmp)
            self.assertEqual(saved.name, "q-s4-rang.png")
            self.assertEqual((said, drawn, usage["input_tokens"]), ([], 1, 7))
            self.assertTrue(shot["sentences"][0]["pins"][0].get("moved"))  # placed afresh on the new picture
            self.assertIn("Colour key, kept exactly: CF₀ is amber, never blue.", maker.prompts[0])

    def test_a_redraw_no_better_leaves_the_first_picture(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, shot, (saved, placed, said, _, drawn) = self.run_recolour([(30, 110, 230)], tmp)
            self.assertEqual((saved.name, placed, drawn), ("q-s4.png", {"moved": 0}, 1))
            self.assertIn("no better, so the first stays", said[0])
            self.assertNotIn("moved", shot["sentences"][0]["pins"][0])

    def test_a_failed_redraw_leaves_the_first_picture(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, _, (saved, _, said, _, drawn) = self.run_recolour([], tmp)
            self.assertEqual((saved.name, drawn), ("q-s4.png", 1))
            self.assertIn("the redraw failed", said[0])

    def test_a_right_picture_is_not_drawn_again(self):
        with tempfile.TemporaryDirectory() as tmp:
            maker, fake_place = self.recolour_with([(230, 160, 30)])
            shot = self.shot("Amber CF0 at 50,50")
            right = self.picture(Path(tmp) / "q-s4.png", part=(230, 160, 30))
            saved, placed, said, usage, drawn = vm_studio.recolour(maker, "m", shot, shot, None, right, "", None, {})
            self.assertEqual((saved, said, drawn, maker.prompts), (right, [], 0, []))


class FilmSaysTheScript(unittest.TestCase):
    """Navin, 26 November 2026, B8: "koi chhut nahi", a film made from the chapter's script says the script's lines as
    written, nothing put in front of them and nothing left out; and "har heading ki ek poori film"."""

    def lined(self, made, script=True):
        lines = [{"roman": s["roman"], "kind": "explain"} for shot in made["shots"] for s in shot["sentences"]]
        return dict(QUESTION, teacher_lines=lines, script_lines=script)

    def test_a_script_film_puts_no_words_in_front_of_a_line(self):
        made = film()
        q = self.lined(made)
        self.assertEqual(studio_film.teacher_problems(made, q), [])
        made["shots"][1]["sentences"][1]["roman"] = "Iska seedha sa jawab hai: doosri taraf utarti hawa sookhi rehti hai."
        found = " | ".join(studio_film.teacher_problems(made, q))
        self.assertIn("s2 sentence 2 adds words the script's line L4 does not say (Iska seedha sa jawab)", found)
        self.assertEqual(studio_film.teacher_problems(made, dict(q, script_lines=False)), [])   # Navin's own lines
        made["shots"][1]["sentences"][1]["roman"] = "Doosri taraf utarti hawa sukhi rehti hai."       # a spelling slip
        self.assertEqual(studio_film.teacher_problems(made, q), [])
        self.assertEqual(studio_film.added_words("Yeh hawa kyun rukti hai?", "Ab sawaal uthta hai ki yeh hawa kyun rukti hai?"),
                         ["Ab", "sawaal", "uthta"])

    def test_a_script_film_opens_on_its_own_first_line(self):
        made = film()
        made["shots"][0]["sentences"][0].update(roman="Pichhli film mein humne Ghat ki deewar dekhi thi.",
                                                voice="पिछली फ़िल्म में हमने घाट की दीवार देखी थी।")
        opening = "the film's first sentence must be the question that opens it"
        self.assertIn(opening, " | ".join(studio_film.problems(made, QUESTION)))
        self.assertNotIn(opening, " | ".join(studio_film.problems(made, self.lined(made))))

    def test_a_script_film_asks_in_the_script_s_words(self):
        made = _membrane_film()
        made["shots"][0]["sentences"][2]["roman"] = "CF₀ se H⁺ kaise lautte hain?"
        self.assertEqual(len(studio_film.question_problems(made)), 1)
        self.assertEqual(studio_film.question_problems(made, {"script_lines": True}), [])
        self.assertIn("no question opener", studio_film.SCRIPT_PART)
        self.assertIn("the film opens on the\nscript's first line and ends on its last", studio_film.SCRIPT_PART)
        self.assertIn("not in a film made from the chapter's script", studio_film.INSTRUCTIONS)

    def test_no_opening_question_is_put_in_front_of_the_script(self):
        chapter = {"items": {"i1": {"content": "Hawa chadhti hai", "content_type": "process", "block_ids": ["b1"]}}}
        says = ["Pichhli film mein humne hawa dekhi thi.", "Aaj ek naya sawaal hai.", "Hawa pahaad par chadhti hai."]
        script = {"parts": [{"section": "1.3", "title": "Ghat", "goal": "Ghat par hi baarish kyun hoti hai?", "bridge": "",
                             "points": [{"id": "1.3-c1", "kind": "recap", "teaches": ["i1"], "says": says}]}]}
        naksha = {"B": {"films": [{"section": "1.3", "question": "Plan ka sawaal kya hai?"}]}}
        film_q = studio_script.film_questions(script, chapter, naksha)["questions"][0]
        self.assertEqual([x["roman"] for x in film_q["teacher_lines"]], says)
        self.assertEqual(film_q["question"], "Ghat par hi baarish kyun hoti hai?")        # the goal, as the film's title
        script["parts"][0]["goal"] = ""
        self.assertEqual(studio_script.film_questions(script, chapter, naksha)["questions"][0]["question"],
                         "Plan ka sawaal kya hai?")

    def test_the_parts_of_a_heading_play_as_one_film(self):
        part = studio_film.player_data(film(), images={}, audio={}, chapter="Monsoon", question=QUESTION)
        whole = studio_film.joined([dict(part, qid="h1a"), dict(part, qid="h1b")], qid="h1", question="Kyun?", title="1 Ghat")
        self.assertEqual([s["id"] for s in whole["shots"]], ["h1a-s1", "h1a-s2", "h1b-s1", "h1b-s2"])
        self.assertEqual((whole["qid"], whole["title"], whole["parts"], whole["chapter"]), ("h1", "1 Ghat", ["h1a", "h1b"], "Monsoon"))

    def test_the_films_stage_makes_the_whole_heading_film(self):
        with tempfile.TemporaryDirectory() as folder:
            run_dir, map_dir = Path(folder) / "srun", Path(folder) / "nrun"
            run_dir.mkdir()
            map_dir.mkdir()
            says = [f"Yeh line {n} hai jo hawa ke baare mein baat karti hai." for n in range(60)]
            (run_dir / "script.json").write_text(json.dumps({"chapter_title": "Monsoon", "parts": [
                {"section": "1", "title": "Ghat", "bridge": "", "points": [
                    {"id": f"1-k{n}", "kind": "explain", "teaches": ["i1"], "says": says[n * 30:(n + 1) * 30], "screen": "Ghat"}
                    for n in range(2)]}]}), encoding="utf-8")
            (map_dir / "chapter_map.json").write_text(json.dumps({"items": {
                "i1": {"content": "Hawa chadhti hai", "content_type": "process", "block_ids": ["b1"]}}}), encoding="utf-8")
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), chapter_map=str(map_dir), videos="h1",
                                   out=str(Path(folder) / "out"), pages="", course="Class 9", language="Hinglish", model="",
                                   max_rounds=1)

            class Client:                      # words only: no pictures, so every chat call is a film
                def chat(self, *, model, messages, schema=None):
                    return {"content": json.dumps(film(), ensure_ascii=False), "usage": {"input_tokens": 1, "output_tokens": 1}}

            summary = vm_studio.run(args, client=Client(), load=None, voice_maker=lambda: (FakeVoice(), None))
            self.assertEqual([r["qid"] for r in summary["films"]], ["h1a", "h1b"])       # "h1" brings both parts
            self.assertEqual(summary["whole_films"][0]["parts"], ["h1a", "h1b"])
            page = (Path(folder) / "out" / "films" / "h1.html").read_text(encoding="utf-8")
            self.assertIn('"h1b-s2"', page)
            self.assertIn("poori film (1 Ghat): hisse h1a, h1b", (Path(folder) / "out" / "FILMS.md").read_text(encoding="utf-8"))

    def test_a_heading_is_cut_into_the_fewest_even_films(self):
        def points(*sizes):
            return [{"says": [f"Line {n}." for n in range(size)]} for size in sizes]
        cut = studio_script._cut(points(9, 9, 9, 9, 9, 9, 9))                   # a greedy cut gave 45 and 18
        self.assertEqual(sorted(sum(len(p["says"]) for p in film) for film in cut), [27, 36])
        cut = studio_script._cut(points(30, 17, 20, 20, 20, 20, 20, 20, 20, 8))  # never a last film of a few lines
        sizes = [sum(len(p["says"]) for p in film) for film in cut]
        self.assertEqual((len(cut), sum(sizes)), (5, 195))
        self.assertTrue(min(sizes) >= 28 and max(sizes) <= studio_script.FILM_LINES, sizes)
        self.assertEqual([len(f) for f in studio_script._cut(points(60, 5))], [1, 1])  # a long point is a film by itself
        self.assertEqual(studio_script._cut([]), [])


class FiveProducts(unittest.TestCase):
    def test_two_waters_give_four_h_plus_and_an_oxygen_in_one_meeting(self):
        made = film()
        s = made["shots"][0]["sentences"][0]
        s["reacts"] = [{"inputs": [{"what": "H2O", "from": [40, 70], "came": "", "road": []},
                                   {"what": "H2O", "from": [58, 72], "came": "", "road": []}], "at": [49, 64],
                        "outputs": [{"what": "H+", "to": [28, 82]}, {"what": "H+", "to": [38, 88]}, {"what": "H+", "to": [62, 88]},
                                    {"what": "H+", "to": [72, 82]}, {"what": "O2", "to": [66, 66]}],
                        "label": "", "ms": 4000, "loop": False, "leave": 2, "size": 0}]
        found = " | ".join(studio_film.problems(made, QUESTION))
        self.assertNotIn("1 to 3 inputs", found)
        self.assertNotIn("in 0..100", found)
        s["reacts"][0]["outputs"].append({"what": "e-", "to": [50, 40]})              # six: too many
        self.assertIn("1 to 5 outputs", " | ".join(studio_film.problems(made, QUESTION)))


class FilmRulesOf29November(unittest.TestCase):
    """Navin's film rules of 29 November 2026 (docs/roadmap/NIYAM.md), decided on Claude's demos on BIE's own shot 11.6.3
    b-s3: F1 (a strong light on the part the voice names, the camera only turning slightly; "paas hai halka zoom aur
    roshni wali") and the director's table ("table theek lagi"), F2, G2 (names stay small on their structures), G4, C4
    and H3 (question pauses), A6 (a picture seen again keeps its names), English subtitles and full screen."""

    def test_the_light_goes_to_each_place_the_voice_names(self):
        line = {"dur": 8.0, "pins": [{"t": "PS II", "x": 14, "y": 47, "at": 1.0}, {"t": "PQ", "x": 27, "y": 46, "at": 2.5}],
                "acts": [{"part": "b6f", "do": "carry", "at": 4.0}], "moves": [], "reacts": []}
        lights, wide = studio_film.light_track(line, [{"id": "b6f", "box": [35, 30, 45, 60]}])
        self.assertFalse(wide)
        self.assertEqual([(l["at"], l["x"], l["y"]) for l in lights], [(1.0, 14.0, 47.0), (2.5, 27.0, 46.0), (4.0, 40.0, 45.0)])
        asked = studio_film.light_track({"dur": 3.0, "ask": {"q": "?", "x": 60, "y": 40}}, [])[0]
        self.assertEqual((asked[0]["at"], asked[0]["x"]), (0.15, 60.0))           # a question: on what it asks about

    @mock.patch.object(studio_film, "CAMERA_RULES_29NOV", True)        # the 29 November light (off since 1 December)
    def test_two_far_places_named_at_once_keep_the_whole_picture(self):
        """The director's table: two parts far apart or a comparison keep the whole picture and no light (the demo's
        line 5, "Membrane mein PS II aur PS I baithe hain")."""
        line = {"dur": 6.0, "pins": [{"t": "PS II P680", "x": 14, "y": 45, "at": 1.0},
                                     {"t": "PS I P700", "x": 65, "y": 48, "at": 1.0}], "moves": [], "acts": [], "reacts": []}
        self.assertEqual(studio_film.light_track(line, []), ([], True))
        data = {"shots": [{"id": "s1", "parts": [], "dive": None, "sentences": [dict(line, text="Dono baithe hain.",
                 zoom={"x": 14, "y": 45, "scale": 1.3}, track=[{"at": 0.5, "x": 14, "y": 45, "scale": 1.3, "ms": 900}])]}]}
        done = studio_film.finish_for_player(data)["shots"][0]["sentences"][0]
        self.assertEqual(done["zoom"], {"x": 50.0, "y": 50.0, "scale": 1.0})
        self.assertEqual(done["track"], [])
        self.assertEqual(done["lights"], [])

    def test_a_moving_things_own_name_does_not_take_the_light(self):
        line = {"dur": 6.0, "pins": [{"t": "PS II", "x": 14, "y": 61, "at": 3.2}], "acts": [], "reacts": [],
                "moves": [{"what": "H2O", "label": "paani", "points": [[9, 67], [14, 61]], "at": 2.1, "ms": 2200},
                          {"what": "light", "label": "roshni", "points": [[12, 19], [14, 43]]}]}
        self.assertEqual([(l["x"], l["y"]) for l in studio_film.light_track(line, [])[0]], [(14.0, 61.0)])
        named = {"dur": 6.0, "pins": [], "acts": [], "reacts": [],
                 "moves": [{"what": "e-", "label": "PQ plastoquinone", "points": [[14, 48], [27, 48]], "at": 3.9, "ms": 1300}]}
        self.assertEqual([(l["x"], l["y"]) for l in studio_film.light_track(named, [])[0]], [(27.0, 48.0)])   # F2: its stop
        self.assertTrue(studio_film.mover_name("light", "roshni"))
        self.assertFalse(studio_film.mover_name("e-", "PQ plastoquinone"))

    def test_a_name_keeps_its_short_form(self):
        self.assertEqual(studio_film.short_name("PQ plastoquinone"), "PQ")
        self.assertEqual(studio_film.short_name("Fd: ferredoxin"), "Fd")
        self.assertEqual(studio_film.short_name("PC plastocyanin"), "PC")
        for whole in ("NADP reductase", "cytochrome b6f", "PS II P680", "Thylakoid membrane", "Lumen high H⁺"):
            self.assertEqual(studio_film.short_name(whole), whole)

    @mock.patch.object(studio_film, "CAMERA_RULES_29NOV", True)        # the 29 November light (off since 1 December)
    def test_the_finishing_pass(self):
        made = film()
        audio = {(shot["id"], k): {"uri": "data:audio/mpeg;base64,AA", "dur": 3.0}
                 for shot in made["shots"] for k, _ in enumerate(shot["sentences"])}
        made["shots"][0]["sentences"][0]["pins"] = [{"label": "PQ plastoquinone", "x": 30, "y": 40}]
        data = studio_film.player_data(made, images={}, audio=audio, chapter="", question=QUESTION,
                                       english={("s1", 1): "Here the air rises, cools and rains."})
        lines = [t for s in data["shots"] for t in s["sentences"]]
        scales = [t["zoom"]["scale"] for t in lines] + [c["scale"] for t in lines for c in t["track"]]
        self.assertLessEqual(max(scales), studio_film.CAM_TURN)                     # F1: a slight turn at most
        self.assertTrue(all("lights" in t for t in lines))
        self.assertEqual(lines[0]["pins"][0]["s"], "PQ")                        # G2's short form
        self.assertEqual(lines[1]["en"], "Here the air rises, cools and rains.")  # the English under the film
        self.assertNotIn("en", lines[0])
        from bie.brain import studio_voice
        ask = studio_voice.gaps([{"text": "Kyun?", "dur": 2}, {"text": "Isliye.", "dur": 2}])[0]
        think = studio_voice.gaps([{"text": "Ruko, pehle khud socho: kyun?", "dur": 2}, {"text": "Isliye.", "dur": 2}])[0]
        self.assertEqual(round(ask + studio_voice.QUESTION_PAUSE, 2), 2.0)       # C4
        self.assertEqual(round(think + studio_voice.THINK_PAUSE, 2), 3.0)        # H3
        self.assertTrue(studio_voice.think_question("Ruko, pehle khud socho: van Helmont ka wazan kahan se aaya?"))
        self.assertFalse(studio_voice.think_question("Toh ATP bana kaise?"))
        data2 = studio_film.finish_for_player({"shots": [{"id": "s", "parts": [], "dive": None, "sentences": [
            {"text": "Ruko, pehle khud socho: kyun?", "dur": 3, "audio": "x"}, {"text": "Isliye.", "dur": 2, "audio": "x"}]}]})
        self.assertTrue(data2["shots"][0]["sentences"][0]["think"])

    def test_the_player_carries_the_rules(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for needed in ("const CAM_MAX=1.3,SOFT=1.1;", "cam.tx=cl((50-cam.ox)*.6*f", "'translate('+cam.tx.toFixed(3)+'%,'",
                       "MK.fill($('sub'),t.en||t.text)", "if(t.think){const clock=el('i','qclock')", ".qclock{",
                       'id="full"', "requestFullscreen", ".film:fullscreen", "@media (orientation:landscape) and (max-height:540px)",
                       "screen.orientation.lock('landscape')", "function remember()", "function recall(i)", "recall(i);lastBuilt=i;",
                       "function moverName(what,label)"):
            self.assertIn(needed, page)
        # the think clock runs the whole wait: the silence at the end of the question's own voice and the gap after it
        from bie.brain import studio_voice
        self.assertIn(f"const THINK_TAIL={studio_voice.THINK_PAUSE:g};".replace("0.", "."), page)
        # full screen and a phone held sideways: the controls fade while the film plays, the place tag leaves the subtitle
        for needed in (".film.calm:fullscreen .ctl{opacity:0;pointer-events:none}", ".film:fullscreen .path{bottom:auto;top:9%}",
                       "function wake()", "if(playing)r.classList.add('calm')"):
            self.assertIn(needed, page)
        camera = page[page.index("function camStep("):page.index("function toScreen(")]
        self.assertIn("cam.s>1.0001&&cam.s<=CAM_MAX+1e-6", camera)              # a dive goes through its point as before
        self.assertIn("camTo(s.dive.x,s.dive.y,2,750)", page)

    def test_an_old_film_is_wrapped_again_with_the_rules(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import studio_rewrap
        made = film()
        audio = {(shot["id"], k): {"uri": "data:audio/mpeg;base64,AA", "dur": 3.0}
                 for shot in made["shots"] for k, _ in enumerate(shot["sentences"])}
        template = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        old = studio_film.html(studio_film.player_data(made, images={}, audio=audio, chapter="", question=QUESTION), template)
        for shot in studio_rewrap.film_data(old)["shots"]:            # an old page: no light track, a close zoom
            for t in shot["sentences"]:
                t.pop("lights", None)
        record = {"language": "en", "question": {"id": "q01"},
                  "film": {"shots": [{"id": "s2", "sentences": [{"roman": "Now look at the cut."}, {"roman": "Dry air."}]}]}}
        page, given = studio_rewrap.rewrap(old, template, english=studio_rewrap.english_lines([record]))
        data = studio_rewrap.film_data(page)
        self.assertEqual(given, 2)
        self.assertEqual(data["shots"][1]["sentences"][0]["en"], "Now look at the cut.")
        self.assertTrue(all("lights" in t for s in data["shots"] for t in s["sentences"]))
        with self.assertRaises(ValueError):
            studio_rewrap.film_data("<html>no film</html>")


class DirectorRulesOf29November(unittest.TestCase):
    """Film build part 2 (Navin, 29 November 2026): rules A5, E8, E5 and D6 in the director's instructions and checks."""

    def test_a_script_film_has_no_count_of_lines_per_picture(self):
        made = film()
        long_shot = made["shots"][0]
        long_shot["sentences"] = [sentence(f"Yeh Ghat ki deewar ka hissa {n} hai aur hawa yahan chadhti hai.",
                                           "यह घाट की दीवार का हिस्सा है और हवा यहाँ चढ़ती है।", ["Ghat"], moves=[CLOUDS])
                                  for n in range(14)]
        plain = " | ".join(studio_film.problems(made, QUESTION))
        self.assertIn("14 sentences; write 2 to 6", plain)
        self.assertIn("characters of narration", plain)
        scripted = " | ".join(studio_film.problems(made, dict(QUESTION, script_lines=True, teacher_lines=[{"roman": "x"}])))
        self.assertNotIn("sentences; write 2 to", scripted)
        self.assertNotIn("characters of narration", scripted)

    def test_a_script_film_moves_only_where_its_line_moves(self):
        made = film()
        for shot in made["shots"]:
            for s in shot["sentences"]:
                s["moves"], s["grows"], s["fuses"] = [], [], []
        self.assertIn("nothing moves in", " | ".join(studio_film.problems(made, QUESTION)))
        scripted = " | ".join(studio_film.problems(made, dict(QUESTION, script_lines=True, teacher_lines=[{"roman": "x"}])))
        self.assertNotIn("nothing moves in", scripted)

    def test_every_line_brings_something_new_on_its_picture(self):
        made = film()
        shot = made["shots"][0]
        shot["sentences"] = [sentence("Yeh Ghat ki deewar hai.", "यह घाट की दीवार है।", ["Ghat"]),
                             sentence("Isliye baarish yahin hoti hai.", "इसलिए बारिश यहीं होती है।"),
                             sentence("Yeh Ghat bahut ooncha hai.", "यह घाट बहुत ऊँचा है।")]
        for s in shot["sentences"][1:]:
            s["arrows"] = []
        found = studio_film.still_line_problems(made)
        self.assertEqual(len([x for x in found if x.startswith("s1 ")]), 1)              # line 3 names the pinned Ghat
        self.assertIn("s1 sentence 2: nothing new on the picture", found[0])
        shot["sentences"][1]["zoom"] = {"x": 30, "y": 40, "scale": 1.1}                  # a camera turn is something new
        self.assertEqual([x for x in studio_film.still_line_problems(made) if x.startswith("s1 ")], [])

    def test_a_word_or_a_drawing_is_something_new_and_a_word_going_is_not(self):
        made = film()
        shot = made["shots"][0]
        shot["sentences"] = [sentence("Yeh Ghat ki deewar hai.", "यह घाट की दीवार है।", ["Ghat"]),
                             sentence("Inter yaani beech.", "इंटर यानी बीच।"),
                             sentence("Isliye baarish yahin hoti hai.", "इसलिए बारिश यहीं होती है।"),
                             sentence("Sawaal yeh hai.", "सवाल यह है।"),
                             sentence("Bas itna.", "बस इतना।")]
        for s in shot["sentences"][1:]:
            s["arrows"] = []
        shot["sentences"][1]["words"] = [{"text": "INTERMEMBRANE SPACE", "do": "split", "on": "Inter", "x": 50, "y": 60,
                                          "parts": ["INTER", "MEMBRANE", "SPACE"], "to": []}]
        shot["sentences"][2]["sketch"] = [{"id": "x", "kind": "icon", "points": [[50, 40]], "icon": "x", "on": "yahin"}]
        shot["sentences"][3]["board"] = {"add": ["Kaise?"], "lit": ""}
        shot["sentences"][4]["words"] = [{"text": "INTER", "do": "gone", "on": ""}]
        found = [x for x in studio_film.still_line_problems(made) if x.startswith("s1 ")]
        self.assertEqual(found, ["s1 sentence 5: nothing new on the picture while it is said; give it what the line speaks "
                                 "of (a label, a move, a part's act, a camera turn) or let it name a part already on the "
                                 "picture, which BIE lights"])

    def test_a_move_starts_on_the_word_the_line_uses_for_it(self):
        # F-4: "e-" is said "electron", a drop is said "paani"; both started with their line before
        line = "Pehle electron aage badhta hai, phir paani girta hai."
        said = studio_film.word_times({"pins": [], "moves": [{"what": "e-", "label": "", "points": [[10, 10], [50, 50]]},
                                                             {"what": "drop", "label": "", "points": [[10, 10], [50, 50]]}]},
                                      line, 6.0)
        first, second = (m["at"] for m in said["moves"])
        self.assertLess(first, second)
        self.assertGreater(second, 2.0)

    def test_a_move_the_line_does_not_speak_of_is_found(self):
        made = film()
        shot = made["shots"][0]
        h = {"what": "H+", "colour": "gold", "label": "", "points": [[10, 60], [60, 40]], "count": 3, "ms": 2000, "loop": False}
        shot["sentences"] = [sentence("Is jagah ko intermembrane space kehte hain.", "इस जगह को इंटरमेम्ब्रेन स्पेस कहते हैं।",
                                      ["intermembrane space"], moves=[h]),
                             sentence("Woh seedhe lumen mein hi chhoot jaate hain.", "वो सीधे ल्यूमेन में ही छूट जाते हैं।",
                                      moves=[h])]
        found = studio_film.unspoken_move_problems(made)
        self.assertEqual([x for x in found if x.startswith("s1 ")],
                         ["s1 sentence 1: H+ moves but the line neither names it nor speaks of moving (rule E8); remove the "
                          "move: the light, labels and camera keep the picture alive"])

    def test_a_path_ends_on_the_place_its_line_names(self):
        # E1: the director names the end place in "to"; the line says it; the path's last point sits on its pin
        made = film()
        shot = made["shots"][0]
        e = {"what": "e-", "colour": "gold", "label": "", "points": [[20, 60], [50, 40]], "count": 1, "ms": 2000,
             "loop": False, "to": "PQ"}
        first = sentence("Yeh PS II hai aur yeh PQ hai.", "यह पी एस टू है और यह पी क्यू है।", ["PS II"])
        first["pins"].append({"label": "PQ", "x": 70, "y": 30})
        shot["sentences"] = [first, sentence("Electron PS II se PQ tak jaata hai.", "इलेक्ट्रॉन पी एस टू से पी क्यू तक जाता है।",
                                             moves=[e])]
        found = [x for x in studio_film.path_end_problems(made) if x.startswith("s1 ")]
        self.assertEqual(len(found), 1)
        self.assertIn("goes to 'PQ' but its path ends at 50, 40", found[0])
        e["points"][-1] = [68, 31]
        self.assertEqual([x for x in studio_film.path_end_problems(made) if x.startswith("s1 ")], [])
        e["to"] = "lumen"
        self.assertIn("which the line does not say", studio_film.path_end_problems(made)[0])
        e["to"] = ""
        self.assertEqual([x for x in studio_film.path_end_problems(made) if x.startswith("s1 ")], [])
        self.assertIn("rule E1", studio_film.INSTRUCTIONS)
        # job k13: a crowd spread through the place's own lit outline ends in that place, though off its one pin
        e.update(to="lumen", points=[[20, 60], [44, 62]])
        first["roman"] = "Yeh lumen hai."
        first["pins"].append({"label": "lumen", "x": 60, "y": 60})
        shot["sentences"][1]["roman"] = "Electron lumen mein jaata hai."
        self.assertEqual(len([x for x in studio_film.path_end_problems(made) if x.startswith("s1 ")]), 1)
        first["sketch"] = [{"id": "area1", "kind": "area", "style": "gold", "on": "lumen",
                            "points": [[40, 50], [75, 50], [75, 72], [40, 72]]}]
        self.assertEqual([x for x in studio_film.path_end_problems(made) if x.startswith("s1 ")], [])
        moves = studio_film.SCHEMA["properties"]["shots"]["items"]["properties"]["sentences"]["items"]["properties"]["moves"]
        self.assertIn("to", moves["items"]["required"])
    def test_the_real_time_gets_a_corner_mark(self):
        # N8: the director's real_time, else the time span the line itself says; never a sentence
        self.assertEqual(studio_film.time_mark({"text": "Yeh chhalang ek second ke hazaarven hisse mein hoti hai."}),
                         "ek second ke hazaarven hisse")
        self.assertEqual(studio_film.time_mark({"text": "1961 mein Mitchell ne kaha."}), "")
        self.assertEqual(studio_film.time_mark({"text": "Electron uchhalta hai.", "real_time": "1 second ka hazaarvan hissa"}),
                         "1 second ka hazaarvan hissa")
        made = film()
        made["shots"][0]["sentences"][0]["real_time"] = "Yeh bahut tez hota hai aur hum ise dheere dikha rahe hain"
        self.assertIn("real_time is a short time span", " ".join(studio_film.time_problems(made)))
        props = studio_film.SCHEMA["properties"]["shots"]["items"]["properties"]["sentences"]["items"]
        self.assertIn("real_time", props["required"])
        self.assertIn("rule N8", studio_film.INSTRUCTIONS)
        data = studio_film.finish_for_player({"shots": [{"sentences": [{"text": "Isme kai hafte lagte hain.", "dur": 3}]}]})
        self.assertEqual(data["shots"][0]["sentences"][0]["when"], "kai hafte")
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn('<div class="when" id="when"></div>', page)
        self.assertIn("w.textContent='Asli mein: '+t.when", page)

    def test_two_things_compared_on_one_split_picture(self):
        # N6: both halves named and drawn; what a line names is pinned on both halves and lit together; a short table
        made = film()
        shot = made["shots"][0]
        shot["split"] = {"left": "Cyclic", "right": "Non-cyclic"}
        shot["table"] = [{"left": "sirf ATP", "right": "ATP aur NADPH"}]
        self.assertIn("draws the left half", " ".join(studio_film.compare_problems(made)))
        base = shot["visual"]["image_prompt"]
        shot["visual"]["image_prompt"] = base + "; Split screen ek hi paimane par: baayein cyclic, daayein non-cyclic"
        self.assertEqual(studio_film.compare_problems(made), [])          # the chhaya's Hinglish halves (job k13, S8)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("placeLabels();placeSides();", page)               # the halves' names follow the camera (demo L1)
        shot["visual"]["image_prompt"] = base + "; the picture is split: left half cyclic, right half non-cyclic, same frame"
        self.assertEqual(studio_film.compare_problems(made), [])
        shot["split"]["right"] = ""
        found = " ".join(studio_film.compare_problems(made))
        self.assertIn("names both halves", found)
        self.assertIn("belongs to a split shot", found)
        data = studio_film.finish_for_player({"shots": [{"split": {"left": "Cyclic", "right": "Non-cyclic"}, "parts": [],
                                                         "sentences": [{"text": "Dono mein PS I hai.", "dur": 3,
                                                                        "pins": [{"t": "PS I", "x": 30, "y": 50},
                                                                                 {"t": "PS I", "x": 80, "y": 50}]}]}]})
        line = data["shots"][0]["sentences"][0]
        self.assertEqual(line["both"], [{"x": 30.0, "y": 50.0}, {"x": 80.0, "y": 50.0}])
        self.assertEqual(line["lights"], [])

    def test_the_books_figure_in_a_panel(self):
        # N5: BIE's own drawing of the book's figure; its parts light by id when a line names them
        made = film()
        shot = made["shots"][0]
        shot["figure"] = {"svg": SVG, "title": "Figure 11.7"}
        shot["sentences"][0]["focus"] = ["slope"]
        self.assertNotIn("focus ids not in the svg", " ".join(studio_film.problems(made, QUESTION)))
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for needed in ("function sideLayers(s)", "function showTable(s)", "function spotMany()", ".fig{", ".world .split{"):
            self.assertIn(needed, page)
        self.assertIn("rule N6", studio_film.INSTRUCTIONS)
        self.assertIn("rule N5", studio_film.INSTRUCTIONS)

    def test_the_director_is_told_the_rules(self):
        part = studio_film.SCRIPT_PART
        for needed in ("rule A5", "EVERY LINE BRINGS SOMETHING NEW", "rule E8", "rule E5"):
            self.assertIn(needed, part)
        self.assertIn("rule D6", studio_film.INSTRUCTIONS)


def _react(inputs, outputs, label="", **extra):
    return dict({"inputs": [dict({"what": w, "from": [10, 20]}, **e) for w, e in inputs],
                 "at": [50, 50], "outputs": [{"what": w, "to": [70, 50]} for w in outputs], "label": label, "ms": 4000,
                 "loop": False}, **extra)


class JoiningAndWhereItCameFrom(unittest.TestCase):
    """Rule E4 (Navin, 29 November 2026): one joining per line; before it, an inset shows where both came from, as a very
    short road where possible, else a line."""

    def test_one_joining_per_line(self):
        line = {"reacts": [_react([("ADP", {}), ("Pi", {})], ["ATP"])], "fuses": [{"x": 1, "y": 2, "label": ""}]}
        self.assertEqual(studio_film.joinings(line), 2)
        self.assertEqual(studio_film.joinings({"reacts": [_react([("H2O", {})], ["O2", "H+"])]}), 0)   # a split
        self.assertEqual(studio_film.joinings({"acts": [{"part": "pi", "do": "stick"}, {"part": "a", "do": "turn"}]}), 1)
        made = film()
        made["shots"][0]["sentences"][1].update(line)
        self.assertIn("2 joinings in one line", " | ".join(studio_film.joining_problems(made)))

    def test_where_it_came_from_is_taken_from_the_film_itself(self):
        shots = [{"id": "s1", "sentences": [
            {"pins": [{"label": "stroma", "x": 20, "y": 30}, {"label": "PQ", "x": 45, "y": 50}],
             "moves": [{"what": "H+", "points": [[20, 31], [44, 52], [70, 70]], "to": "lumen"}]},
            {"reacts": [_react([("ADP", {}), ("Pi", {})], ["ATP"], "ADP + Pi → ATP")]},
            {"cycles": [{"label": "Calvin cycle", "stations": [{"at": 90, "gives": ["NADP+"]}]}]},
            {"reacts": [_react([("NADP+", {}), ("H+", {})], ["NADPH"])]},
            {"reacts": [_react([("ATP", {}), ("CO2", {"came": "hawa se, stomata ke raaste"})], ["3-PGA"])]}]}]
        missing = studio_film.came_from(shots)
        self.assertEqual(missing, ["s1 sentence 2: ADP", "s1 sentence 2: Pi"])     # nothing earlier shows them arriving
        nadph = shots[0]["sentences"][3]["reacts"][0]["inputs"]
        self.assertEqual(nadph[0]["came"], "Calvin cycle se")                       # a station that gave it: one line
        self.assertEqual(nadph[1]["road"], ["stroma", "PQ", "lumen"])               # a move: the pins it passed, its end
        pga = shots[0]["sentences"][4]["reacts"][0]["inputs"]
        self.assertEqual(pga[0]["road"], ["ADP + Pi", "ATP"])                       # a reaction that made it
        self.assertEqual(pga[1]["came"], "hawa se, stomata ke raaste")              # the director's own words stay

    def test_an_input_with_no_known_origin_stops_a_script_film(self):
        made = film()
        made["shots"][0]["sentences"][1]["reacts"] = [_react([("ADP", {}), ("Pi", {"came": "stroma mein pehle se"})], ["ATP"])]
        found = " | ".join(studio_film.joining_problems(made))
        self.assertIn("s1 sentence 2: ADP joins here but the film never shows where it came from", found)
        self.assertNotIn(": Pi joins", found)
        made["shots"][0]["sentences"][1]["reacts"][0]["inputs"][0]["road"] = ["Calvin cycle", "stroma"]
        self.assertEqual(studio_film.joining_problems(made), [])
        made["shots"][0]["sentences"][1]["reacts"][0]["inputs"][0]["road"] = ["x"] * 5
        self.assertIn("2 to 4 short place names", " ".join(studio_film.joining_problems(made)))
        scripted = " | ".join(studio_film.problems(made, dict(QUESTION, script_lines=True, teacher_lines=[{"roman": "x"}])))
        self.assertIn("rule E4", scripted)
        self.assertNotIn("rule E4", " | ".join(studio_film.problems(made, QUESTION)))

    def test_the_player_lays_the_inset_before_the_joining(self):
        data = studio_film.finish_for_player({"shots": [{"parts": [], "sentences": [
            {"text": "H+ lumen mein jaata hai.", "dur": 3, "pins": [{"t": "lumen", "x": 70, "y": 70}],
             "moves": [{"what": "H+", "points": [[20, 30], [70, 70]], "to": "lumen"}]},
            {"text": "NADP+ aur H+ milkar NADPH banate hain.", "dur": 4,
             "reacts": [_react([("NADP+", {"came": "Calvin cycle se"}), ("H+", {})], ["NADPH"])]}]}]})
        inputs = data["shots"][0]["sentences"][1]["reacts"][0]["inputs"]
        self.assertEqual(inputs[1]["came"], "lumen se")                             # one known place: one line
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for needed in ("function cameInset(t)", ".came{", "@keyframes came", "cameInset(t);"):
            self.assertIn(needed, page)
        self.assertIn("rule E4", studio_film.INSTRUCTIONS)
        self.assertIn('"came"', json.dumps(studio_film.SCHEMA))


class TimelineBandOfYears(unittest.TestCase):
    """N8 (Navin, 29 November 2026): history and economics get a thin timeline band of years."""

    def data(self, tint, lines):
        return {"tint": tint, "shots": [{"parts": [], "sentences": [{"text": x, "dur": 3} for x in lines]}]}

    def test_a_history_film_gets_its_band_and_each_line_its_year(self):
        made = studio_film.finish_for_player(self.data("#8a3b2e", [
            "1857 mein vidroh hua.", "Iske baad 1858 mein Company ka raj khatam hua.", "Aur yeh sab kyun hua?",
            "1885 mein Congress bani, aur 2000 rupaye ka chanda aaya."]))
        self.assertEqual(made["years"], [1857, 1885])
        self.assertEqual([t.get("year") for t in made["shots"][0]["sentences"]], [1857, 1858, None, 1885])

    def test_money_counts_and_other_subjects_get_no_band(self):
        econ = studio_film.finish_for_player(self.data("#9a6b1f", ["2000 rupaye aur 1500 log.", "1991 mein sudhaar hue."]))
        self.assertNotIn("years", econ)                              # one year only: no band
        bio = studio_film.finish_for_player(self.data("#3f7d4e", ["1961 mein Peter Mitchell ne kaha.", "1978 mein Nobel mila."]))
        self.assertNotIn("years", bio)
        self.assertNotIn("year", bio["shots"][0]["sentences"][0])

    def test_the_player_draws_the_band(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for needed in ("function yearsStep(t)", ".years{", "yearsStep(t);"):
            self.assertIn(needed, page)
        self.assertEqual(studio_film.TIMELINE_TINTS, {"#9a6b1f", "#8a3b2e"})


class MovingPartsOf28November(unittest.TestCase):
    """Rule E2 (Navin, 28 November 2026), the checks: a line that only names a part lights it, never moves it."""

    def test_a_line_that_only_names_a_part_lights_it(self):
        made = film()
        line = made["shots"][0]["sentences"][0]
        line["roman"] = "Yeh NADP reductase naam ka enzyme hai."
        line["acts"] = [{"part": "reductase", "do": "squeeze", "toward": [], "turns": 0, "rider": ""}]
        found = studio_film.naming_act_problems(made)
        self.assertEqual(len(found), 1)
        self.assertIn("only names reductase", found[0])
        line["acts"][0]["do"] = "glow"
        self.assertEqual(studio_film.naming_act_problems(made), [])
        line["acts"][0]["do"] = "grab"
        line["roman"] = "Yeh enzyme NADP+ ko pakadta hai."
        self.assertEqual(studio_film.naming_act_problems(made), [])
        line["roman"] = "Stalk ghoomta hai aur head ke hisse dabte hain."
        line["acts"][0]["do"] = "squeeze"
        self.assertEqual(studio_film.naming_act_problems(made), [])

    def test_kit_molecules_are_drawn_from_their_real_structures(self):
        # E2: "a molecule a line names is drawn from its real structure" (Claude's first NADPH used three balls)
        kit = json.loads((ROOT / "bie" / "brain" / "molecule_kit.json").read_text(encoding="utf-8"))
        from bie.brain import molecule_real
        for name, spec in kit["molecules"].items():
            if name in ("H+", "e-", "H", "O"):
                self.assertNotIn("smiles", spec)                     # particles and single atoms, not molecules
                continue
            self.assertEqual(spec["smiles"], molecule_real.SMILES[name])
            self.assertIn("RDKit", spec["drawn_from"])
        formula = {n: kit["molecules"][n]["formula"] for n in ("NADPH", "NADP+", "ATP", "glucose", "RuBP")}
        self.assertEqual(formula, {"NADPH": "C21H30N7O17P3", "NADP+": "C21H29N7O17P3+", "ATP": "C10H16N5O13P3",
                                   "glucose": "C6H12O6", "RuBP": "C5H12O11P2"})
        atoms = lambda n, e: sum(1 for p in kit["molecules"][n]["parts"] if p[0] == "a" and p[1] == e)
        self.assertEqual((atoms("ATP", "P"), atoms("ADP", "P"), atoms("NADPH", "N"), atoms("glucose", "C")), (3, 2, 7, 6))
        glow = lambda n: [p[4] for p in kit["molecules"][n]["parts"] if p[0] == "g"]
        self.assertEqual((glow("ATP"), glow("NADPH"), glow("NADP+")), (["P"], ["H"], []))   # the energy stays where it was

    def test_the_real_drawing_is_the_same_on_every_run(self):
        try:
            import rdkit  # noqa: F401
        except ImportError:
            self.skipTest("RDKit is in the studio extra")
        from bie.brain import molecule_real
        kit = json.loads((ROOT / "bie" / "brain" / "molecule_kit.json").read_text(encoding="utf-8"))
        for name in ("CO2", "3-PGA", "NADPH"):
            made, kept = molecule_real.parts(name)["parts"], kit["molecules"][name]["parts"]
            self.assertEqual([p[0] for p in made], [p[0] for p in kept])
            for a, b in zip(made, kept):                              # the same drawing, give or take float rounding
                for x, y in zip(a[1:], b[1:]):
                    if isinstance(x, float):
                        self.assertAlmostEqual(x, y, delta=0.03)
                    else:
                        self.assertEqual(x, y)

    def test_breaking_and_spreading_are_events(self):
        # E2 (4): tootna and failna as events: a break is a react with one input; spreading and a rising level are effects
        self.assertIn("spread", studio_film.EFFECTS)
        self.assertIn("level", studio_film.EFFECTS)
        self.assertIn("BREAKING AND SPREADING AS EVENTS", studio_film.INSTRUCTIONS)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for needed in (".spread i{", "@keyframes spreadout", ".level i{", "@keyframes levelup", "f.type==='spread'"):
            self.assertIn(needed, page)

    def test_pakdo_le_jao_chhodo_is_one_move_for_every_carrier(self):
        # E3 (Navin, 29 November 2026): a part grips a thing, takes it along its path and lets it go
        made = film()
        shot = made["shots"][0]
        shot["visual"]["type"] = "cutaway"
        shot["visual"]["parts"] = [{"id": "bank", "name": "bank", "looks": "a small stone bank building on the green slope"}]
        shot["visual"]["image_prompt"] += ", a small stone bank building on the green slope"
        move = dict(CLOUDS, loop=False, count=1, by="bank")
        shot["sentences"][1]["moves"] = [move]
        found = " | ".join(studio_film.problems(made, QUESTION))
        self.assertNotIn("'bank' is listed but nothing happens to it", found)        # carrying is something happening
        self.assertNotIn("rule E3", found)
        self.assertEqual([p["id"] for p in studio_film.acted_parts(shot)], ["bank"])  # so it is cut from the picture
        move.update(loop=True)
        self.assertIn("is one trip (count 1, no loop) (rule E3)", " | ".join(studio_film.problems(made, QUESTION)))
        move.update(loop=False, by="vault")
        self.assertIn("carried by 'vault', which this shot's visual.parts does not list", " | ".join(studio_film.problems(made, QUESTION)))
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("function carrierStep(ac,t,now)", page)
        self.assertIn("PAKDO, LE JAO, CHHODO", studio_film.INSTRUCTIONS)

    def test_a_big_change_of_shape_goes_through_pictures_of_its_states(self):
        # E2 (2): a hand into a fist uses pictures of the same thing in steps, gone through on the line's word
        made = film()
        shot = made["shots"][0]
        shot["visual"]["steps"] = ["hand open", "fingers half closed", "a tight fist"]
        shot["sentences"][1]["to_step"] = 2
        shot["sentences"][0]["to_step"] = -1
        self.assertEqual(studio_film.step_problems(made), [])
        shot["sentences"][1]["to_step"] = 3
        self.assertIn("to_step 3 is not one of this picture's steps", " ".join(studio_film.step_problems(made)))
        shot["visual"]["steps"] = ["open", "fist"]
        self.assertIn("3 to 5 short states", " ".join(studio_film.step_problems(made)))
        shot["visual"]["steps"] = ["hand open", "fingers half closed", "a tight fist"]
        prompt = studio_film.step_prompt(shot, "monsoon greens", None, 2)
        self.assertIn("THE SAME PICTURE", prompt)
        self.assertIn("a tight fist (state 3 of 3, after fingers half closed)", prompt)
        shot["sentences"][1]["to_step"] = 2
        data = studio_film.player_data(made, images={"s1": "data:a"}, audio={}, chapter="", question=QUESTION,
                                       steps={"s1": ["data:a", "data:b", "data:c"]})
        self.assertEqual(data["shots"][0]["steps"], ["data:a", "data:b", "data:c"])
        self.assertEqual([t["to_step"] for t in data["shots"][0]["sentences"]], [-1, 2])
        self.assertEqual([t["to_step"] for t in data["shots"][1]["sentences"]], [-1, -1])   # no steps, no state
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for needed in ("function stepTo(target,startMs,times)", "img.stepimg", "stepTo(t.to_step,400,t.step_at)"):
            self.assertIn(needed, page)

    def test_a_thing_that_goes_round_and_comes_back_shows_ghoom(self):
        # 11.6.3a line 4: "electron ghoom kar wapas P 700 par laut aata hai" is the electron's own round road (Navin,
        # 1 December 2026, 18:13), not a machine part turning
        made = film()
        s = made["shots"][0]["sentences"][0]
        s["roman"] = "Gol raaste mein electron ghoom kar wapas P 700 par laut aata hai."
        s["moves"] = [{"what": "e-", "colour": "blue", "label": "", "points": [[56, 59], [62, 46], [36, 60], [45, 72], [56, 61]],
                       "count": 1, "ms": 5000, "loop": False, "to": "", "by": ""}]
        self.assertFalse(any("says something turns" in p for p in studio_film.mechanism_problems(made)))
        s["moves"][0]["points"] = [[56, 59], [62, 46], [36, 60], [69, 44]]      # one way only: still asked to turn
        self.assertTrue(any("says something turns" in p for p in studio_film.mechanism_problems(made)))
        self.assertFalse(studio_film.round_trip({"points": [[1, 1], [2, 2]]}))

    def test_a_word_card_is_not_where_a_path_ends(self):
        # 11.6.3a line 2: the card "Paani → NADP⁺" stands near the top; the electron's path ends at FNR, not at the card
        made = film()
        s = made["shots"][0]["sentences"][0]
        s["roman"] = "Seedhe raaste mein electron paani se chal kar NADP⁺ tak jaata hai."
        s["pins"] = [{"label": "Paani → NADP⁺", "x": 50, "y": 12, "card": True}]
        s["moves"] = [{"what": "e-", "colour": "blue", "label": "", "points": [[14, 58], [71, 40]], "count": 1, "ms": 4000,
                       "loop": False, "to": "NADP⁺", "by": ""}]
        self.assertEqual(studio_film.path_end_problems(made), [])
        s["pins"][0]["card"] = False                    # a pin on the picture is a place: the path must end on it
        self.assertEqual(len(studio_film.path_end_problems(made)), 1)

    def test_a_word_pointing_back_names_the_part_of_the_line_before(self):
        # 11.6.3a lines 36-37: "... cheez apne aap nahi jaati." then "Use dhakelne mein zor lagti hai."
        made = film()
        shot = made["shots"][0]
        shot["visual"]["type"] = "photo"
        shot["visual"]["parts"] = [{"id": "gend", "name": "cheez", "looks": "a football on the grass", "seen": ""}]
        shot["sentences"][0]["roman"] = "Kam wali jagah se zyada wali jagah mein cheez apne aap nahi jaati."
        shot["sentences"][0]["acts"] = [{"part": "gend", "do": "arrive", "toward": [70, 38], "turns": 0, "rider": ""}]
        shot["sentences"][1]["roman"] = "Use dhakelne mein zor, yaani energy, lagti hai."
        shot["sentences"][1]["acts"] = [{"part": "gend", "do": "leave", "toward": [66, 40], "turns": 0, "rider": ""}]
        said = [p for p in studio_film.parts_problems(made) if "does not name it" in p]
        self.assertEqual(said, [])
        shot["sentences"][1]["roman"] = "Dhakelne mein zor, yaani energy, lagti hai."     # no word pointing back
        self.assertTrue(any("does not name it" in p for p in studio_film.parts_problems(made)))

    def test_the_tools_of_the_fresh_gold_plan(self):
        # Navin, 1 December 2026, 21:10: water into 2 H + O, then an H loses its electron; the scent wanders; the ball rolls;
        # water flows; the dam beside the membrane in a small corner; Mitchell's words at his mouth; each branch on its word
        self.assertIn("H", studio_film.ACTORS)
        self.assertIn("O", studio_film.ACTORS)
        self.assertEqual(studio_film.KIT["molecules"]["H"]["name"], "hydrogen")
        split = {"inputs": [{"what": "H2O", "from": [10, 80]}], "at": [14, 74], "outputs": [{"what": "H", "to": [20, 70]},
                 {"what": "H", "to": [8, 70]}, {"what": "O", "to": [14, 86]}], "label": "", "ms": 3000}
        lose = {"inputs": [{"what": "H", "from": [20, 70]}], "at": [20, 70], "outputs": [{"what": "e-", "to": [14, 60]},
                {"what": "H+", "to": [22, 74]}], "label": "", "ms": 2400}
        self.assertTrue(studio_film.chained([split, lose]))
        self.assertFalse(studio_film.chained([lose, split]))
        line = "Pichhli filmon mein humne dekha tha ki hydrogen ke atom se uska electron nikal jaaye, toh sirf ek proton bachta hai."
        first, second = studio_film.timed([split, lose], line, 7.0)
        self.assertLess(first["delay"], second["delay"])                     # the H atoms first, then the electron leaves
        made = film()
        shot = made["shots"][0]
        shot["sentences"][0]["reacts"] = [split, lose]
        self.assertFalse(any("meetings in one sentence" in p for p in studio_film.mechanism_problems(made)))
        # word-timed arrows and the speech bubble reach the player
        s = {"pins": [{"label": "Koi molecule nahi!", "x": 40, "y": 30, "card": False, "bubble": True}],
             "arrows": [{"points": [[10, 10], [20, 10]], "label": "Kis jagah"}]}
        said = studio_film.word_times(s, "Aage hum dekhenge ki ATP kis jagah banta hai.", 4.0)
        self.assertEqual(said["pins"][0]["b"], 1)
        self.assertGreater(said["arrows"][0]["at"], 1.0)
        # the inset: an earlier picture in a corner; a later or unknown shot is named
        made["shots"][1]["figure"] = {"svg": "", "title": "Baandh", "on": [1], "shot": "s1", "corner": "top-right"}
        made["shots"][0]["visual"]["type"] = "photo"
        self.assertEqual(studio_film.figure_problems(made), [])
        self.assertEqual(studio_film.inset_of(made["shots"][1], {"s1": "data:x"})["img"], "data:x")
        made["shots"][1]["figure"]["shot"] = "s9"
        self.assertTrue(studio_film.figure_problems(made))
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        for needed in ("function addStream(", "function addField(", "F.type==='diffuse'", "F.type==='smoke'", "a.do==='go'",
                       "P.ez==='fall'", "c-top-right", ".pin.bubble", "k==='o'", "P.seen==='front'&&wheelLike(P)"):
            self.assertIn(needed, page)
        for word in ("go (the part moves", "diffuse is grains", "smoke is wisps", "water is a stream", "figure.corner"):
            self.assertIn(word, studio_film.INSTRUCTIONS)

    def test_a_frame_part_acts_after_its_frame_and_is_named_only_when_said(self):
        # the fresh gold film's first build: Mitchell's hand pushed before his "no" frame showed, and "medal" stood over the
        # clapping crowd before the medal frame came
        acts = studio_film.act_times([{"part": "haath", "do": "stretch"}], {"haath": "haath"}, "Unhone kaha ki aisa koi nahi.", 4.0)
        self.assertFalse(acts[0]["named"])
        later = studio_film.framed_acts(acts, {"haath": 2}, [0.8, 1.6], 0, 2)
        self.assertGreaterEqual(later[0]["at"], 2.2)                       # after state 2 appears (1.6 s) and a breath
        said = studio_film.act_times([{"part": "medal", "do": "glow"}], {"medal": "Nobel medal"},
                                     "Unhe chemistry ka Nobel Prize mila.", 4.0)
        self.assertTrue(said[0]["named"])
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("a.named!==false", page)

    def test_a_script_film_takes_a_shot_for_each_subject(self):
        # Navin, 1 December 2026, 15:06: "agar har vakya ek screen par nhi dikhaya ja sakta to us vakya ke liye alag se shot bane"
        made = film()
        base = made["shots"][0]
        made["shots"] = [dict(base, id=f"s{n}", sentences=base["sentences"] * 3) for n in range(14)]
        q = dict(QUESTION, script_lines=True)
        self.assertFalse(any("shots; this" in p for p in studio_film.problems(made, q)))
        self.assertTrue(any("shots; this" in p for p in studio_film.problems(made, QUESTION)))

    def test_an_everyday_machine_works_without_its_name(self):
        # Navin, 1 December 2026: "kya turbine ghuma" (the turbine was taken out because the line did not name it)
        made = film()
        shot = made["shots"][0]
        shot["aside"] = True
        shot["visual"]["type"] = "photo"
        shot["visual"]["parts"] = [{"id": "turbine", "name": "turbine", "looks": "the wheel", "seen": "front"}]
        shot["sentences"][0]["roman"] = "Paani hamesha oonchai se neeche ki taraf bahna chahta hai."
        shot["sentences"][0]["acts"] = [{"part": "turbine", "do": "spin", "toward": [], "turns": 0, "rider": ""}]
        self.assertFalse(any("does not name it" in p for p in studio_film.parts_problems(made)))
        shot["aside"] = False
        self.assertTrue(any("does not name it" in p for p in studio_film.parts_problems(made)))

    def test_a_state_comes_as_the_line_names_it(self):
        # Claude's gold film of 11.6.3a: the faces changed 0.4 s into each line; a state now comes on its own word
        made = film()
        shot = made["shots"][0]
        shot["visual"]["steps"] = ["scientists at work", "dhoondhte, magnifier se", "mila hi nahi, khaali haath"]
        shot["sentences"][0]["roman"] = "Woh saalon tak aise molecule ko dhoondhte rahe."
        shot["sentences"][0]["to_step"] = 1
        shot["sentences"][1]["roman"] = "Bahut kaam hua, par aisa koi molecule kabhi mila hi nahi."
        shot["sentences"][1]["to_step"] = 2
        data = studio_film.player_data(made, images={"s1": "data:a"}, audio={}, chapter="", question=QUESTION,
                                       steps={"s1": ["data:a", "data:b", "data:c"]})
        first, second = data["shots"][0]["sentences"][:2]
        self.assertEqual(len(first["step_at"]), 1)
        self.assertGreater(first["step_at"][0], 1.0)              # on "dhoondhte", not at the line's start
        self.assertGreater(second["step_at"][0], 2.0)             # on "mila", late in the line
        # a jump over a state times each state on its own word; one never said keeps the player's beat (None)
        self.assertEqual(studio_film.step_times(["a", "zzz", "mila hi nahi"], 0, 2, "Par kuch mila hi nahi.", 3.0)[0], None)
        self.assertIsNotNone(studio_film.step_times(["a", "zzz", "mila hi nahi"], 0, 2, "Par kuch mila hi nahi.", 3.0)[1])
        self.assertEqual(studio_film.step_times(["a", "b", "c"], 2, 0, "x y z", 3.0), [None, None])   # back, unnamed
        self.assertNotIn("step_at", data["shots"][1]["sentences"][0])

    def test_a_part_stretches_like_a_spring(self):
        # E2 (1): stretch like a spring toward a point, then spring back
        self.assertIn("stretch", studio_film.DOES)
        self.assertIn("stretch", studio_film.TOWARD)
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("if(a.do==='stretch')", page)
        made = film()
        line = made["shots"][0]["sentences"][1]
        line["roman"] = "Yeh spring khinchta hai."
        line["acts"] = [{"part": "spring", "do": "stretch", "toward": [60, 40], "turns": 0, "rider": ""}]
        self.assertEqual(studio_film.naming_act_problems(made), [])


def two_pictures():
    """The test film with a big change of shape in s1 and a photo in s2 too (job p4's 11.6.3f, in small)."""
    made = film()
    made["shots"][0]["visual"]["steps"] = ["hand open", "fingers half closed", "a tight fist"]
    made["shots"][0]["sentences"][1]["to_step"] = 2
    made["shots"][1]["visual"] = {"type": "photo", "image_prompt": "Photorealistic view of the dry leeward side of the "
                                  "Western Ghats with brown fields", "svg": ""}
    for line in made["shots"][1]["sentences"]:
        line["focus"] = []
    return made


def films_run(folder, client):
    run_dir = Path(folder) / "qrun"
    run_dir.mkdir()
    (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}), encoding="utf-8")
    args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01", out=str(Path(folder) / "out"),
                           pages="", course="Class 9", language="Hinglish", model="", max_rounds=2)
    return vm_studio.run(args, client=client, load=None, voice_maker=lambda: (FakeVoice(), None))


class FixesOfJobP4(unittest.TestCase):
    """What the first real 11.6.3 film of the film build (job p4, 30 November 2026) taught."""

    def test_state_pictures_never_leave_a_later_shot_black(self):
        from unittest import mock
        self.assertEqual(studio_film.problems(two_pictures(), QUESTION), [])
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(vm_studio, "MAX_IMAGES_PER_FILM", 3):
            client = FakeClient([two_pictures()])
            summary = films_run(folder, client)
            data = json.loads((Path(folder) / "out" / "films" / "q01.html").read_text(encoding="utf-8")
                              .split("const F=", 1)[1].split(";const NS=", 1)[0])
        self.assertEqual(client.images, 2)                       # both shots drawn, the two state pictures not
        self.assertEqual(data["shots"][0].get("steps") or [], [])
        self.assertTrue(data["shots"][1].get("img"))
        problems = " | ".join(summary["films"][0]["problems"])
        self.assertIn("s1: its change of shape plays on one picture", problems)
        self.assertNotIn("black screen", problems)

    def test_state_pictures_drawn_when_the_later_shots_still_fit(self):
        from unittest import mock
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(vm_studio, "MAX_IMAGES_PER_FILM", 4):
            client = FakeClient([two_pictures()])
            summary = films_run(folder, client)
        self.assertEqual(client.images, 4)
        self.assertEqual(summary["films"][0]["problems"], [])

    def speck_run(self, still_speck):
        from unittest import mock
        calls = []

        def cut(film_, placed, paths, folder, *, python=None, run=None, states=None):
            calls.append(dict(paths))
            speck = still_speck or len(calls) == 1
            report = {"wanted": 0, "cut": 0, "problems": [], "reused": {},
                      "parts": {"s1.cloud": {"area": 0.03, "problems": ["the cut is a speck (0.03% of the picture)"]
                                             if speck else []}},
                      "stops": ["s1: part cloud is a speck in its picture (the cut is a speck (0.03% of the picture)); "
                                "the film is not ready (rule E2)"] if speck else []}
            return {}, {}, report
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(vm_studio, "cut_parts", cut):
            client = FakeClient([film()])
            summary = films_run(folder, client)
            record = json.loads((Path(folder) / "out" / "films" / "q01.json").read_text(encoding="utf-8"))
            redrawn = (Path(folder) / "out" / "films" / "img" / "q01-s1-bada.png").exists()
        return client, summary, record, calls, redrawn

    def test_a_speck_part_is_drawn_again_large_and_the_film_goes_on(self):
        client, summary, record, calls, redrawn = self.speck_run(still_speck=False)
        self.assertEqual(client.images, 2)                       # the picture, then once more with the part large
        self.assertTrue(redrawn)
        self.assertEqual(len(calls), 2)                          # cut again from the new picture
        self.assertTrue(calls[1]["s1"].name.endswith("-bada.png"))
        self.assertEqual(record["parts"]["speck_redraws"], {"s1": True})
        self.assertEqual(summary["films"][0]["problems"], [])

    def test_a_speck_that_stays_a_speck_still_stops_the_film(self):
        client, summary, record, calls, redrawn = self.speck_run(still_speck=True)
        self.assertEqual(client.images, 2)
        self.assertEqual(record["parts"]["speck_redraws"], {"s1": False})
        self.assertIn("(drawn again with it large, still a speck)", summary["films"][0]["problems"][0])
        self.assertEqual(summary["status"], "needs_fix")

    def test_speck_parts_from_the_cutters_report(self):
        report = {"parts": {"s2.lamp": {"problems": ["the cut is a speck (0.03% of the picture)"]},
                            "s2.turbine": {"problems": []}, "s5.rotor": {"problems": ["edges ragged"]}}}
        self.assertEqual(vm_studio.speck_parts(report), {"s2": ["lamp"]})

    def test_a_line_taught_in_another_part_of_the_heading(self):
        # 11.6.3b was refused 5 rounds for a line part a teaches; the heading's parts are one film for its book lines
        line = "The chemiosmotic hypothesis has been put forward to explain the mechanism."
        part_a = {"shots": [{"id": "s1", "sentences": [
            {"roman": "Mitchell ke is samjhaane wale vichaar ko chemiosmotic hypothesis kehte hain.", "teaches": []}]}]}
        part_b = {"shots": [{"id": "s1", "sentences": [{"roman": "Ab proton gradient dekhiye.", "teaches": [1]}]}]}
        lines_b = [{"n": 1, "text": "Protons accumulate inside the lumen."}, {"n": 2, "text": line}]
        found = studio_film.heading_lines([("h1a", part_a, []), ("h1b", part_b, lines_b)])
        self.assertEqual(found["h1b"][0]["line"], 2)
        self.assertEqual(found["h1b"][0]["qid"], "h1a")
        self.assertNotIn("h1a", found)
        # a sentence with only a word or two of the line in common is not taken for it
        self.assertIsNone(studio_film.taught_elsewhere(line, [("h1c", {"shots": [{"sentences": [
            {"roman": "Is mechanism ko dhyan se dekhiye."}]}]})]))

    def test_the_maker_is_not_asked_again_for_an_earlier_parts_line(self):
        line = "The chemiosmotic hypothesis has been put forward to explain the mechanism."
        part_a = {"shots": [{"id": "s1", "sentences": [
            {"roman": "Mitchell ke is samjhaane wale vichaar ko chemiosmotic hypothesis kehte hain."}]}]}
        made = film()
        for shot in made["shots"]:
            for s in shot["sentences"]:
                s["teaches"] = []
        question = dict(QUESTION, book_lines=[{"n": 1, "text": line}])
        self.assertIn("book line B1 is not taught", " ".join(studio_film.book_problems(made, question)))
        question["earlier_parts"] = [("h11-6-3a", part_a)]
        self.assertNotIn("book line B1 is not taught", " ".join(studio_film.book_problems(made, question)))

    @mock.patch.object(studio_film, "CAMERA_RULES_29NOV", True)        # the 29 November light (off since 1 December)
    def test_a_pin_naming_only_the_figure_lights_nothing(self):
        """11.6.3c shot "figure": "Ab Figure 11.7 par ungli rakho" pinned "Figure 11.7" on an empty spot at the top, and
        the light there dimmed the whole diagram."""
        for name in ("Figure 11.7", "Fig. 11.7", "fig 11.7a", "चित्र 11.7", "Chitra 4"):
            self.assertTrue(studio_film.figure_name_pin({"t": name}), name)
        for part in ("Thylakoid membrane", "PS II", "Figure ka PS II", "11.7"):
            self.assertFalse(studio_film.figure_name_pin({"t": part}), part)
        data = {"shots": [{"id": "figure", "parts": [], "dive": None, "sentences": [
            {"text": "Ab Figure 11.7 par ungli rakho.", "dur": 4.0, "pins": [{"t": "Figure 11.7", "x": 50, "y": 7, "at": 0.4}],
             "moves": [], "acts": [], "reacts": [], "zoom": {"x": 50, "y": 50, "scale": 1}},
            {"text": "Beech mein Thylakoid membrane hai.", "dur": 4.0, "moves": [], "acts": [], "reacts": [],
             "pins": [{"t": "Figure 11.7", "x": 50, "y": 7, "at": 0.2}, {"t": "Thylakoid membrane", "x": 87, "y": 69, "at": 1.2}],
             "zoom": {"x": 50, "y": 50, "scale": 1}}]}]}
        first, second = studio_film.finish_for_player(data)["shots"][0]["sentences"]
        self.assertEqual((first["pins"], first["lights"]), ([], []))
        self.assertEqual([p["t"] for p in second["pins"]], ["Thylakoid membrane"])
        self.assertEqual([(l["x"], l["y"]) for l in second["lights"]], [(87.0, 69.0)])


class NavinsVerdictOnP4(unittest.TestCase):
    """Navin, 1 December 2026, after the p4 film ("ekdum bakwas"): the 29 November light and camera rules are taken off and
    the camera of 24 November runs again ("roshni zoom ke latest niyam bhi hata do jo tab chal rahe the unhe hi chalne
    do"), and what the script says is seen happening ("kriya hoti dikhe, internal details mechanism saaf dikhayi de")."""

    def test_the_29_november_light_and_turn_are_off(self):
        self.assertFalse(studio_film.CAMERA_RULES_29NOV)
        self.assertEqual(studio_film.cam_turn(), studio_film.CAM_MAX)
        line = {"text": "PS II se electron PQ tak jaata hai.", "dur": 4.0, "moves": [], "acts": [], "reacts": [],
                "pins": [{"t": "PS II", "x": 14, "y": 47, "at": 1.0}], "zoom": {"x": 14, "y": 47, "scale": 1.3},
                "track": [{"at": 0.5, "x": 14, "y": 47, "scale": 1.3, "ms": 900}]}
        data = studio_film.finish_for_player({"shots": [{"id": "s", "parts": [], "sentences": [line]}]})
        done = data["shots"][0]["sentences"][0]
        self.assertEqual((done["lights"], done["zoom"]["scale"], done["track"][0]["scale"]), ([], 1.3, 1.3))
        self.assertNotIn("camera29", data)
        with mock.patch.object(studio_film, "CAMERA_RULES_29NOV", True):
            again = studio_film.finish_for_player({"shots": [{"id": "s", "parts": [], "sentences": [dict(line)]}]})
        self.assertTrue(again["camera29"])
        self.assertEqual(again["shots"][0]["sentences"][0]["zoom"]["scale"], 1.1)
        self.assertEqual(studio_film.TRACK_MAX, studio_film.CAM_MAX)
        self.assertEqual((studio_film.FOLLOW_SCALE, studio_film.REACT_SCALE, studio_film.ASK_SCALE), (1.2, 1.25, 1.2))

    def test_the_player_has_the_light_of_24_november_back(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("const CAM29=typeof F!=='undefined'&&!!F.camera29,TURN=CAM29?SOFT:CAM_MAX;", page)
        self.assertIn("if(!CAM29)return oldSpot();", page)
        self.assertIn("ellipse 40% 52% at '+cam.ox", page)
        self.assertIn("const f=CAM29&&cam.s>1.0001", page)

    def test_the_director_is_told_to_show_the_action_and_the_mechanism(self):
        messages = studio_film.messages(dict(QUESTION, script_lines=[{"n": 1, "roman": "CF₁ khulta hai."}]), course="NEET",
                                        language="Hinglish")
        text = messages[0]["content"] + messages[1]["content"]
        self.assertIn("scale 1.0 to 1.3", text)
        self.assertNotIn("BIE puts a strong light on", text)
        joined = studio_film.SCRIPT_PART
        self.assertIn("WHAT THE SCRIPT SAYS IS SEEN HAPPENING", joined)
        self.assertIn("A label, a light or a camera move never stands in for an action the line tells", joined)
        self.assertIn("seen from the top, the head CF₁ opens and\ncloses", joined)


class GoldenFilmPlan(unittest.TestCase):
    """Navin, 1 December 2026: "in 6 shots par aapki raaye aur mere comments aur pichhle message ka mera vision milake golden
    output banwao vm par". The golden screen plan reaches the director as each line's NOTE, the checks that stopped good
    showing in job p4 are off for that film, and a word is a card, not a pin on an empty place."""

    def test_the_plan_reaches_each_line_and_the_film(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import tempfile
        import vm_studio
        plan = {"brief": "Jeevant aur sahi.", "look": "membrane deep teal, lumen gold, stroma ivory",
                "parts": {"h11-6-3a": {"1": "Paani tootkar electron bane.", "3": "NADPH FNR par bane."}}}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "plan.json"
            path.write_text(json.dumps(plan), encoding="utf-8")
            qs = [{"id": "h11-6-3a", "script_lines": True, "teacher_lines": [{"roman": "a", "note": "fact"}, {"roman": "b"},
                                                                             {"roman": "c", "note": "picture"}]},
                  {"id": "h11-6-3b", "teacher_lines": [{"roman": "d", "note": "fact"}]}]
            done = vm_studio.with_golden_plan(qs, str(path))
        self.assertEqual([l.get("note") for l in done[0]["teacher_lines"]],
                         ["fact · GOLDEN PLAN: Paani tootkar electron bane.", "", "picture · GOLDEN PLAN: NADPH FNR par bane."])
        self.assertEqual(done[0]["golden"]["look"], plan["look"])
        self.assertNotIn("golden", done[1])
        self.assertEqual(done[1]["teacher_lines"], qs[1]["teacher_lines"])
        text = studio_film._teacher_part(done[0])
        self.assertIn("THE SCENE PLAN", text)
        self.assertIn("NOTE: fact · GOLDEN PLAN: Paani tootkar electron bane.", text)
        self.assertIn("Jeevant aur sahi.", text)
        self.assertIn("lumen gold", text)
        self.assertEqual(vm_studio.with_golden_plan(qs, ""), qs)

    def test_the_checks_that_stopped_good_showing_are_off_for_a_golden_film(self):
        film = {"look": "x" * 30, "shots": [{"id": "s1", "visual": {"type": "photo", "image_prompt": "a dam with a small inset of the membrane",
                                                                    "svg": "", "parts": [], "steps": []},
                                             "sentences": [{"roman": "Baandh ka paani dekho yahan.", "voice": "बाँध का पानी देखो यहाँ।",
                                                            "pins": [], "moves": [], "acts": []}]}]}
        self.assertTrue(any("inset" in p for p in studio_film.overlay_problems(film)))
        question = dict(QUESTION, script_lines=True, teacher_lines=[{"roman": "Baandh ka paani dekho yahan."}])
        found = " ".join(studio_film.problems(film, question))
        self.assertIn("inset", found)
        golden = " ".join(studio_film.problems(film, dict(question, golden={"brief": ""})))
        self.assertNotIn("asks for a 'inset'", golden)
        cut = {"look": "x" * 30, "shots": [dict(film["shots"][0], id=f"s{i}", dive={"x": -1, "y": -1}) for i in range(1, 4)]}
        self.assertIn("shots cut instead of diving", " ".join(studio_film.problems(cut, question)))
        self.assertNotIn("shots cut instead of diving", " ".join(studio_film.problems(cut, dict(question, golden={"brief": ""}))))

    def test_a_word_is_a_card_near_the_top_that_leaves_with_its_line(self):
        said = studio_film.word_times({"pins": [{"label": "Peter Mitchell · 1961", "x": 20, "y": 30, "card": True},
                                                {"label": "membrane", "x": 40, "y": 70, "card": False}]},
                                      "1961 mein Peter Mitchell ne membrane ki baat kahi.", 4.0)
        self.assertEqual([p.get("w") for p in said["pins"]], [1, None])
        data = studio_film.finish_for_player({"shots": [{"id": "s", "parts": [], "sentences": [
            {"text": "x", "dur": 3.0, "pins": said["pins"], "moves": [], "acts": [], "reacts": []}]}]})
        card, place = data["shots"][0]["sentences"][0]["pins"]
        self.assertEqual((card["x"], card["y"]), (50.0, studio_film.CARD_Y))
        self.assertEqual((place["x"], place["y"]), (40, 70))
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("p.w?'pin word':p.b?'pin new bubble':'pin new'", page)
        self.assertIn("moving:!!(p.w||p.m||p.b)", page)
        self.assertIn("l.word?[l.x,l.y]:toScreen(l.x,l.y)", page)
        film = {"shots": [{"id": "s1", "sentences": [{"roman": "Phir 1961 mein Peter Mitchell aaye.", "voice": "फिर १९६१ में पीटर मिचेल आए।",
                                                      "pins": [{"label": "Peter Mitchell · 1961", "x": 50, "y": 50, "card": True},
                                                               {"label": "Nobel", "x": 52, "y": 50, "card": True}]}]}]}
        self.assertNotIn("apart", " ".join(studio_film.problems(film, QUESTION)))
        self.assertIn("card 'Nobel' is not spoken", " ".join(studio_film.problems(film, QUESTION)))
        self.assertIn('"card"', json.dumps(studio_film.SENTENCE))

    def test_a_job_carries_the_plan_to_the_films_stage(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import codex_vm
        job = codex_vm.validate({"job": "bie.vm-job/1", "id": "g1-golden-1163a", "section": "studio", "stage": "films",
                                 "from_run": "https://raw.githubusercontent.com/x/y/z/runs/k2", "videos": "h11-6-3a",
                                 "plan": "https://raw.githubusercontent.com/x/y/codex-jobs/plans/g1.json", "maker": "codex",
                                 "reviewer": "codex"})
        cmd = codex_vm.argv(job, Path("/tmp/out"), "python")
        self.assertEqual(cmd[cmd.index("--plan") + 1], "https://raw.githubusercontent.com/x/y/codex-jobs/plans/g1.json")
        with self.assertRaises(codex_vm.JobError):
            codex_vm.validate(dict(job, plan="file:///etc/passwd"))


class OnePicturePerPlace(unittest.TestCase):
    """Rule D8 (the review of 1 December 2026; job g1: one membrane came back as four different pictures): a place seen
    again is the earlier shot's picture, named by visual.same_as, never a second drawing."""

    def again(self):
        made = film()
        back = copy.deepcopy(made["shots"][0])
        back.update(id="s3", title="Phir Ghat", dive={"x": -1, "y": -1})
        back["visual"]["same_as"] = "s1"
        made["shots"].append(back)
        return made

    def test_schema_and_instructions(self):
        self.assertTrue(strict_ready(studio_film.SCHEMA))
        visual = studio_film.SCHEMA["properties"]["shots"]["items"]["properties"]["visual"]
        self.assertIn("same_as", visual["required"])
        self.assertIn("visual.same_as (rule D8", studio_film.INSTRUCTIONS)
        self.assertIn('sets visual.same_as to "G1"', studio_film.GOLDEN_PART)

    def test_same_as_names_an_earlier_picture(self):
        self.assertEqual(studio_film.same_as_problems(self.again()), [])
        made = self.again()
        made["shots"][2]["visual"]["same_as"] = "s2"
        self.assertIn("s3: same_as 's2' is a diagram, not a picture", studio_film.same_as_problems(made))
        made["shots"][2]["visual"]["same_as"] = "s9"
        self.assertIn("s3: same_as 's9' is not an earlier shot of this film", studio_film.same_as_problems(made))
        self.assertTrue(studio_film.drawn_elsewhere(self.again()["shots"][2]))
        self.assertFalse(studio_film.drawn_elsewhere(film()["shots"][0]))
        self.assertTrue(studio_film.drawn_elsewhere({**film()["shots"][0], "ghatna": {"parchi": {}}}))

    def test_the_stage_draws_the_place_once(self):
        with tempfile.TemporaryDirectory() as folder:
            run_dir = Path(folder) / "qrun"
            run_dir.mkdir()
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}),
                                                    encoding="utf-8")
            client = FakeClient([self.again()] * 3)
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01", out=str(Path(folder) / "out"),
                                   pages="", course="Class 9", language="Hinglish", model="", max_rounds=2)
            summary = vm_studio.run(args, client=client, load=None, voice_maker=lambda: (FakeVoice(), None))
            row = summary["films"][0]
            self.assertEqual((client.images, row["same_pictures"]), (1, 1), summary)
            self.assertIn("1 shot pehle wali tasveer par (D8)", (Path(folder) / "out" / "FILMS.md").read_text(encoding="utf-8"))
            page = (Path(folder) / "out" / "films" / "q01.html").read_text(encoding="utf-8")
            data = json.loads(page.split("const F=", 1)[1].split(";const NS=", 1)[0])
            pictures = {s["id"]: s.get("img") for s in data["shots"]}
            self.assertEqual(pictures["s1"], pictures["s3"])


class WordCardsKeepOffTheScene(unittest.TestCase):
    """Job g1, 11.6.3a line 13: the word card "Molecule nahi mila" sat on the drawn scene's "e- \u2192 ? \u2192 ADP"; a word card
    now keeps off the scene's own words and the question card (the review of 1 December 2026, task A4)."""

    def test_the_player_counts_the_scenes_words_as_taken_places(self):
        page = vm_studio.PLAYER.read_text(encoding="utf-8")
        self.assertIn("querySelectorAll('svg text')", page)
        # since b2 continued (11 December 2026, L4: "Thylakoid membrane" under "NADP reductase = FNR") every name, not
        # only a word card, keeps off the scene's words (scene holds the question cards too)
        self.assertIn("...scene,...shown.slice(0,i)", page)
        self.assertIn(".concat(qcards)", page)
        # kadam 3's rehearsal look (11.6.3a line 7): every label, not only a word card, keeps off the question card
        self.assertIn("const qcards=[...$('stage').querySelectorAll('.qcard')]", page)


class TheInset(unittest.TestCase):
    """Rule X1 made real (the review of 1 December 2026): the book's figure panel is also BIE's inset, shown on the lines
    the director gives it (figure.on); the book of ways names it as the tool."""

    def shot(self, on):
        lines = [{"text": "Baandh ka paani ooncha hai."}, {"text": "Neeche nadi hai."}, {"text": "Yahi baat membrane par."}]
        return {"sentences": lines, "figure": {"svg": "<svg/>", "title": "Energy ki dhalaan", "on": on}}

    def test_the_inset_shows_on_its_lines(self):
        self.assertEqual(studio_film.figure_lines(self.shot([2, 3])), [1, 2])
        self.assertEqual(studio_film.figure_lines(self.shot([])), [2])          # the book figure's rule: the last line
        self.assertEqual(studio_film.figure_lines(self.shot([9])), [2])         # a line the shot does not have is ignored
        self.assertTrue(strict_ready(studio_film.SCHEMA))
        self.assertIn("INSET (rule X1", studio_film.INSTRUCTIONS)

    def test_the_book_of_ways_names_the_inset_tool(self):
        from bie.brain import dikhana
        self.assertTrue(any("figure.on" in t for t in dikhana.ways()["urja"]["auzaar"]))
        self.assertTrue(any("figure.on" in t for t in dikhana.ways()["misaal"]["auzaar"]))


class ThePumpsMouth(unittest.TestCase):
    """Navin on job p4 (1 December 2026): "protein poora na phoole, sirf munh hile": a carry gulps at the pump's opening
    and the body only stirs."""

    def test_carry_gulps_at_the_mouth(self):
        page = vm_studio.PLAYER.read_text(encoding="utf-8")
        self.assertIn("function mouth(P,at,now,ms)", page)
        self.assertIn("squash(P,n,O,.97,700);mouth(P,E,n,700)", page)
        self.assertNotIn("squash(P,n,O,.84,700)", page)


class APartIsOneThing(unittest.TestCase):
    """Job p4 (1 December 2026): "teeno kaam" was cut as a part and took half a membrane with four proteins; the rule
    "a part is ONE real thing" is now checked by code (review task A4)."""

    def test_a_job_or_a_group_is_not_a_part(self):
        for pid, name in (("teeno_kaam", "teeno kaam"), ("ghoomna", "ghoomna"), ("both_heads", "dono heads"),
                          ("flow", "proton flow")):
            self.assertTrue(studio_film.NOT_ONE_THING.search(f"{pid.replace('_', ' ')} {name}"), name)
        for pid, name in (("ring", "CF0 ring"), ("stalk", "gamma stalk"), ("head", "CF1 ka catalytic hissa"),
                          ("runner", "turbine runner"), ("pq", "plastoquinone"), ("hand", "haath"), ("ball", "gend")):
            self.assertIsNone(studio_film.NOT_ONE_THING.search(f"{pid} {name}"), name)

    def test_the_film_check_names_it(self):
        made = {"shots": [{"id": "s1", "visual": {"type": "cutaway", "image_prompt": "a membrane with three proteins",
                                                   "parts": [{"id": "teeno_kaam", "name": "teeno kaam",
                                                              "looks": "three proteins in the membrane", "seen": ""}]},
                           "sentences": [{"roman": "teeno kaam", "acts": [{"part": "teeno_kaam", "do": "glow", "toward": []}]}]}]}
        self.assertTrue(any("named as a job or a group" in p for p in studio_film.parts_problems(made)))


class TheFilmFollowsThePlan(unittest.TestCase):
    """A7 (the review of 1 December 2026): each line's planned way (and a refusal) is seen in the film, checked by code;
    Navin on g1: "baaki kucch cheejen to tumne hi final kar di"."""

    NOTES = ["NEW SHOT G1 (photo: x). WAY naam (Naam). ON SCREEN: Ghat named. TOOLS: pins",
             "WAY ghatna (Ghatna). ON SCREEN: clouds rise. TOOLS: moves",
             "WAY tulna (Tulna). ON SCREEN: two halves. TOOLS: split",
             "WAY galatfahmi (Galat-fahmi). ON SCREEN: a cross. RELATION reject: a cross mark. TOOLS: card"]

    def film_and_lines(self, notes=None):
        made = film()
        lines = [{"roman": s.get("roman") or "", "note": "GOLDEN PLAN: " + n}
                 for s, n in zip((s for shot in made["shots"] for s in shot["sentences"]), notes or self.NOTES)]
        return made, dict(QUESTION, teacher_lines=lines)

    def test_each_planned_way_is_checked_on_its_line(self):
        made, q = self.film_and_lines()
        said = " | ".join(studio_film.plan_problems(made, q))
        self.assertNotIn("(line 1)", said)                                  # the name is pinned
        self.assertNotIn("(line 2)", said)                                  # the clouds move: the event happens
        self.assertIn("(line 3): the scene plan shows this line by the way 'tulna'", said)
        self.assertIn("(line 4): the plan says this line refuses something", said)

    def test_an_everyday_example_on_a_cutaway_and_a_still_event_are_named(self):
        made, q = self.film_and_lines(["WAY ghatna (Ghatna). ON SCREEN: x", "WAY misaal (Misaal). ON SCREEN: y"])
        made["shots"][0]["visual"]["type"] = "cutaway"
        said = " | ".join(studio_film.plan_problems(made, q))
        self.assertIn("(line 1): the scene plan shows this line by the way 'ghatna'", said)   # line 1 moves nothing
        self.assertIn("(line 2): the scene plan shows this line by the way 'misaal'", said)

    def test_a_film_that_follows_the_plan_passes(self):
        made, q = self.film_and_lines()
        made["shots"][1]["split"] = {"left": "Hawa ki taraf", "right": "Doosri taraf"}
        made["shots"][1]["sentences"][1]["pins"] = [{"label": "\u2715 baarish nahi", "x": 50, "y": 20}]
        self.assertEqual(studio_film.plan_problems(made, q), [])
        self.assertEqual(studio_film.plan_problems(made, QUESTION), [])    # no teacher lines: nothing to follow


class TheBOnePlayer(unittest.TestCase):
    """The player's two new behaviours for job b1 (10 December 2026): a counter that steps by tens shows each value in
    turn (b1's frames read "H⁺ 154" mid-count), and a carrier held since an earlier line, with what it holds, goes from
    where it rests as it flies into its meeting (no second NADP⁺ left behind); a code film's scale or graph and a shot
    that pulls out of a close-up are not cuts."""

    page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")

    def test_a_stepping_counter_shows_only_its_values(self):
        self.assertIn("else if(w.do==='count'&&(w.parts||[]).length>2){const vs=w.parts.map(String)", self.page)
        self.assertIn("e.textContent=lb+vs[i]", self.page)

    def test_a_held_input_releases_its_resting_copy(self):
        # every resting one of its kind and of what it holds goes, but where one of them rests just where it sets out, of its kind that one alone (2 January 2027: the water that came last went with the two that were split)
        self.assertIn("mine=actors.filter(ac=>ac.kind==='move'&&ac.keep&&(ac.what===x.what||(x.holds||[]).includes(ac.what))),near=mine.filter(ac=>ac.what===x.what&&yahin(ac));"
                      "for(const ac of near.length?[...near,...mine.filter(a=>a.what!==x.what)]:mine)ac.freeAt=born+250;", self.page)
        self.assertIn("else if(ac.freeAt&&now>=ac.freeAt)", self.page)

    def test_side_pictures_and_pull_outs_are_not_cuts(self):
        def shot(sid, **extra):
            return dict({"id": sid, "key": "the takeaway line", "visual": {"type": "cutaway", "image_prompt": "x" * 80},
                         "dive": {"x": -1, "y": -1}, "sentences": []}, **extra)
        film = {"look": "one look for every picture of the film, soft light", "shots": [
            shot("S1"), shot("S2", enter="zoom_out", enter_at={"x": 70, "y": 20}), shot("S3", abstract=True), shot("S4")]}
        found = [p for p in studio_film.problems(film, {"teacher_lines": [], "script_lines": True, "points": [],
                                                        "film": {"length": "long"}}) if "cut instead of diving" in p]
        self.assertEqual(found, [])
        film["shots"][1].pop("enter")
        found = [p for p in studio_film.problems(film, {"teacher_lines": [], "script_lines": True, "points": [],
                                                        "film": {"length": "long"}}) if "cut instead of diving" in p]
        self.assertEqual(found, [])                                   # one cut is allowed
        film["shots"][2].pop("abstract")
        found = [p for p in studio_film.problems(film, {"teacher_lines": [], "script_lines": True, "points": [],
                                                        "film": {"length": "long"}}) if "cut instead of diving" in p]
        self.assertTrue(found)

    def test_an_examples_reading_maps_like_an_analogy(self):
        self.assertTrue(studio_film.MAPPING.search("Nimbu ≈ pH 2"))
        self.assertTrue(studio_film.MAPPING.search("deewaar = membrane"))
        self.assertFalse(studio_film.MAPPING.search("Nimbu"))


class NamesKeepOffStrokes(unittest.TestCase):
    """b2 continued (11 December 2026, L4-L10): the arrow to "stroma side" ran through FNR's small name on its enzyme.
    The player marks the form's arrows and lines and slides a name a stroke runs through off it, across the stroke."""

    def test_the_player_marks_strokes_and_moves_names_off_them(self):
        page = vm_studio.PLAYER.read_text(encoding="utf-8")
        self.assertIn("n.dataset.stroke='1'", page)
        self.assertIn("function strokeSamples()", page)
        self.assertIn("const crossings=strokeSamples();", page)
        # read once in the stroke's own units, moved to the screen each frame
        self.assertIn("STROKE_PTS.set(p,pts)", page)
        # and off a part that turns (b6: the dam's name on the turning turbine)
        self.assertIn("querySelectorAll('.part.p-spin .pb')", page)
        # sideways, away from the part's middle, never off the frame's foot (job b6b: S9's name was pushed out)
        self.assertIn("const t=turning.find(", page)
        self.assertIn("up=a.bottom-(st.bottom-EDGE_GAP*SW)", page)


class AskedMotionIsShown(unittest.TestCase):
    """Navin, 25 December 2026, 19:15, on 2.1's four films: the chhaya asked for motion that the screen did not show."""

    def film(self, **sentence):
        return {"shots": [{"id": "S1", "visual": {"type": "photo", "steps": ["a", "b"]},
                           "sentences": [dict({"roman": "Train chal padti hai."}, **sentence)]}]}

    def test_a_moving_kriya_needs_something_that_moves(self):
        self.assertTrue(studio_film.asked_motion_problems(self.film(kriya="aana-jaana")))
        self.assertTrue(studio_film.asked_motion_problems(self.film(kriya="aana-jaana", acts=[{"part": "t", "do": "glow"}])))
        for shown in ({"moves": [{"what": "dot", "points": [[1, 1], [9, 9]]}]}, {"acts": [{"part": "t", "do": "go"}]},
                      {"to_step": 1}, {"effects": [{"kind": "spread"}]}):
            self.assertEqual(studio_film.asked_motion_problems(self.film(kriya="aana-jaana", **shown)), [], shown)

    def test_a_still_kriya_or_no_chhaya_is_not_asked(self):
        self.assertEqual(studio_film.asked_motion_problems(self.film(kriya="dikhna")), [])
        self.assertEqual(studio_film.asked_motion_problems(self.film()), [])


if __name__ == "__main__":
    unittest.main()
