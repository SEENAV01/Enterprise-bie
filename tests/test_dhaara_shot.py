"""The film stage's chain shots (bie/brain/dhaara_shot.py): a heading's chain that has its game is filmed on that game's own world, and no AI writes what moves where. The
village and its lines are those of test_ghatna_film, of no book."""
import io
import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from unittest import mock

from bie.brain import chhaya_film, dhaara_shot, manch
from tests.test_dhaara_parchi import WORLD
from tests.test_ghatna_film import LINES, line, parchi
from tests.test_ghatna_khel import ANAJ

KAHIN = line(10, "Yeh waisa hi hai jaise jhoola neeche aakar phir upar jaata hai.", ("jhoola", "Jhoola", "aana-jaana", None, "upar", "jhoola upar jaaye"))
SAB = [*LINES, KAHIN]
NAAM = "Dhaara: Aata kaise pahunchta hai"


def png() -> bytes:
    from PIL import Image
    box = io.BytesIO()
    Image.new("RGB", (160, 90), (200, 190, 170)).save(box, "PNG")
    return box.getvalue()


def run_(slip=None, **more) -> dict:
    """The files of a run of the stage ``tasveer``: {name: bytes}."""
    soch = {"films": {"g1": {"lines": [{"n": x["n"], "pal": x["pal"]} for x in SAB]}}}
    said = "== g1: Gaon (10 lines) ==\n" + "\n".join(f"{x['n']}. [mill] {x['bol']}" for x in SAB)
    js = lambda d: json.dumps(d, ensure_ascii=False).encode()
    return {"slips/khel-dhaara.json": js({"khel": [{"parchi": slip or parchi()}]}), "slips/soch.json": js(soch), "slips/lines.md": said.encode(),
            "khel/dhaara-1.world.json": js(WORLD), "pictures/dhaara-1.png": png(), **more}


def chhaya() -> dict:
    """The writer's chhaya: the village's own picture on every line, the swing on another."""
    return {"duniya": [{"naam": "Gaon"}, {"naam": "Mela"}], "lines": [{"n": i, "duniya": "Mela" if x is KAHIN else "Gaon", "kriya": "dikhna"} for i, x in enumerate(SAB, 1)]}


def lao(files: dict) -> dict:
    return dhaara_shot.lao(lambda n: json.loads(files[n]), lambda n: files[n])


class WhichLinesGoThere(unittest.TestCase):
    def test_a_chain_comes_with_its_picture_or_says_why_not(self):
        plan = lao(run_())
        self.assertEqual([(k["id"], k["world"]["at"]) for k in plan["khel"]], [("dhaara-1", WORLD["at"])])
        self.assertEqual(plan["nahi"], [])
        for gone in ("pictures/dhaara-1.png", "khel/dhaara-1.world.json", "slips/soch.json"):
            left = lao({k: v for k, v in run_().items() if k != gone})
            self.assertEqual((left["khel"], len(left["nahi"])), ([], 1), gone)
        bad = parchi()
        bad["hisse"][1]["leta"] = {"aata@kahin": 1}                      # one that its own game refuses is no film's either
        self.assertEqual((lao(run_(bad))["khel"], len(lao(run_(bad))["nahi"])), ([], 1))
        self.assertEqual(lao({})["khel"], [])

    def test_a_runs_own_form_goes_before_the_copy_of_an_older_one(self):
        # film 11.6 part c, 31 December 2026: the run that mended three lines went on from a picture run that kept a copy of the form before them, and the copy was read
        old = run_()
        new = json.loads(old["slips/soch.json"])
        new["mera"] = "naya"
        self.assertEqual(lao({**old, "soch.json": json.dumps(new)})["soch"].get("mera"), "naya")
        self.assertNotIn("mera", lao(old)["soch"])

    def test_code_that_is_broken_stops_the_film_and_asks_nobody(self):
        """31 December 2026, in a rehearsal: two functions of one name, and the film of 11.6 was built without its world, with the molecules' lines on the roller coaster. In a job a painter and a maker would have been asked for all of it."""
        from unittest import mock
        from bie.brain import ghatna_film
        lines = [{"roman": x["bol"]} for x in SAB]
        with mock.patch.object(ghatna_film, "banao", side_effect=TypeError("aage() missing 1 required positional argument")), self.assertRaises(TypeError):
            dhaara_shot.on_stage(chhaya(), lao(run_()), lines)
        with mock.patch.object(ghatna_film, "banao", side_effect=ValueError("the slip says two things of one seat")):
            plan = lao(run_())
            dhaara_shot.on_stage(chhaya(), plan, lines)
            self.assertEqual((plan["shots"], len(plan["nahi"])), ({}, 1))

    def test_the_lines_it_can_show_go_to_its_world_and_the_others_keep_their_picture(self):
        plan = lao(run_())
        out = dhaara_shot.on_stage(chhaya(), plan, [{"roman": x["bol"]} for x in SAB])
        where = [r["duniya"] for r in out["lines"]]
        self.assertEqual(where, [NAAM] * 9 + ["Mela"])
        self.assertEqual([d["naam"] for d in out["duniya"]], ["Gaon", "Mela", NAAM])
        self.assertEqual({b["n"]: b["chain par"] for b in plan["baaki"]}, {7: True, 10: False})      # the kite is not in this world: its line stays, for the place is the same, and it is told
        self.assertEqual(plan["shots"][NAAM]["lines"]["2"], SAB[1]["pal"])

    def test_a_line_of_another_place_is_not_held(self):
        there = chhaya()
        there["lines"][6]["duniya"] = "Aasmaan"                          # the kite has a picture of its own
        plan = lao(run_())
        out = dhaara_shot.on_stage(there, plan, [{"roman": x["bol"]} for x in SAB])
        self.assertEqual([r["duniya"] for r in out["lines"]], [NAAM] * 6 + ["Aasmaan"] + [NAAM] * 2 + ["Mela"])

    def test_its_world_is_not_cut_into_itself_for_its_length(self):
        """bi6-g: twelve lines and two more of one membrane were two shots, and between them a ghost of the second view lay over the first. A picture that stands is cut after a while; a world in which things go on happening is not."""
        from bie.brain import chhaya_film
        said = [{"roman": f"Yeh chakki ki baat number {i} hai, " + "aur isse aata banta hai, " * 4} for i in range(20)]
        cut = lambda world: len(chhaya_film.Writer({"duniya": [{"naam": world}], "lines": [{"n": i, "duniya": world, "kriya": "dikhna"} for i in range(1, 21)]}, {"worlds": {}}, said).shots())
        self.assertEqual(cut(NAAM), 1)
        self.assertGreater(cut("Gaon"), 1)

    def test_a_film_without_its_lines_is_left_as_it_is(self):
        plan = lao(run_())
        there = {"duniya": [{"naam": "x"}], "lines": [{"n": 1, "duniya": "x"}]}
        self.assertEqual(dhaara_shot.on_stage(there, plan, [{"roman": "Kuchh aur."}]), there)
        self.assertEqual((plan["shots"], dhaara_shot.pictures(plan)), ({}, {}))


class TheShots(unittest.TestCase):
    def test_codes_shots_in_that_world_are_played_on_it(self):
        plan = lao(run_())
        out = dhaara_shot.on_stage(chhaya(), plan, [{"roman": x["bol"]} for x in SAB])
        film, report = chhaya_film.write(out, {"worlds": {}}, [{"roman": x["bol"], "voice": ""} for x in SAB])
        film = dhaara_shot.apply(film, plan)
        chain = [s for s in film["shots"] if s.get("ghatna")]
        self.assertEqual(sum(len(s["sentences"]) for s in chain), 9)
        self.assertEqual([p for s in chain for p in s["ghatna"]["pal"]], [x["pal"] for x in SAB[:9]])      # each line with what is to be seen on it
        self.assertEqual({s["place"] for s in chain}, {NAAM})
        self.assertTrue(all(s["visual"]["type"] == "photo" and not s.get("dive") for s in chain))
        self.assertEqual(set(dhaara_shot.shot_pictures(film, plan).values()), {"dhaara-1"})
        self.assertEqual([g for g in manch.off_stage_gaps(report["gaps"], out) if "Dhaara" in g], [])
        from bie.brain import studio_film
        audio = {(s["id"], k): {"uri": "data:audio/mp3;base64,", "dur": 4.0} for s in film["shots"] for k in range(len(s["sentences"]))}
        data = studio_film.player_data(film, images={s["id"]: "data:image/png;base64,AA==" for s in film["shots"]}, audio=audio, chapter="1", question={"id": "q", "question": "?"})
        played = [s["ghatna"] for s in data["shots"] if s.get("ghatna")]
        self.assertEqual(len(played), len(chain))
        self.assertEqual([x for g in played for x in g["jaanch"]], [])                              # every ask of the world is met on its word

    def test_the_forms_check_does_not_ask_of_it_what_is_asked_of_a_picture(self):
        from bie.brain import studio_film
        q = {"length": "long", "script_lines": True, "teacher_lines": [], "points": []}
        shot = {"id": "S1", "place": NAAM, "visual": {"type": "photo", "image_prompt": "x"}, "sentences": [{"roman": x["bol"], "voice": "गाँव"} for x in SAB]}
        words = lambda s: [x for x in studio_film.problems({"shots": [s]}, q) if "zoom.scale" in x or "shots; this" in x]
        self.assertEqual(len(words(shot)), len(SAB) + 1)
        self.assertEqual(words({**shot, "ghatna": {"parchi": {}}}), [])

    def test_a_living_world_needs_no_picture(self):
        lines = [line(1, "Bailgaadi khet se boriyan lekar chali.", ("khet se", "bori", "le jaana", "Khet", "Mandi", "gaadi chale"), point="anaj"), line(2, "Mandi mein boriyan utar gayin.", ("utar", "bori", "aana-jaana", None, "Mandi", "bori utre"), point="anaj")]
        files = {"soch.json": {"films": {"g": {"lines": [{"n": x["n"], "pal": x["pal"]} for x in lines]}}}, "khel-dhaara.json": {"khel": [{"parchi": deepcopy(ANAJ)}]}}
        said = "== g: G (2 lines) ==\n" + "\n".join(f"{x['n']}. [anaj] {x['bol']}" for x in lines)
        plan = dhaara_shot.lao(lambda n: files[n], lambda n: {"lines.md": said.encode()}[n])
        self.assertEqual([k["tasveer"] for k in plan["khel"]], [None])
        dhaara_shot.on_stage({"lines": [{"n": 1, "duniya": "a"}, {"n": 2, "duniya": "a"}]}, plan, [{"roman": x["bol"]} for x in lines])
        self.assertEqual(list(dhaara_shot.pictures(plan)), ["dhaara-1"])


class TheStage(unittest.TestCase):
    """The same through the film job's own steps (tools/vm_claude_film.py), and what the stage before it hands on."""
    def test_the_job_puts_the_lines_there_and_the_builder_finds_their_picture(self):
        import vm_claude_film as job
        import vm_studio
        files = run_()
        question = {"teacher_lines": [{"roman": x["bol"]} for x in SAB], "heading": {"title": "Gaon"}, "course": "x"}
        with tempfile.TemporaryDirectory() as box, mock.patch.object(vm_studio, "read_json", lambda s, n: json.loads(files[n])), mock.patch.object(vm_studio, "read_bytes", lambda s, n, most=0: files[n]):
            work = Path(box)
            shadow, said = job.chain_lines("a-run", chhaya(), question, work)
            self.assertEqual((said["shots"], said["unseen"]), ({NAAM: 9}, 2))
            report = job.code_form(work, shadow, question)
            self.assertEqual([n for n in report["gaps"] if "Dhaara" in str(n)], [])
            self.assertTrue(report["dhaara"]["shots"])
            (work / "q.json").write_text(json.dumps(question), encoding="utf-8")
            film = json.loads((work / "film.json").read_text(encoding="utf-8"))
            spec = json.loads(job.spec_of(work, film, {"pictures": [], "shots": {}}, {}, python="python", question_file=work / "q.json").read_text(encoding="utf-8"))
            self.assertEqual({spec["pictures"][s] for s in report["dhaara"]["shots"]}, {"pictures/dhaara-1.png"})
            self.assertTrue((work / "pictures" / "dhaara-1.png").exists())
            self.assertNotIn("tasveer", (work / "dhaara.json").read_text(encoding="utf-8").split('"soch"')[0])
            nothing, said = job.chain_lines("a-run", chhaya(), {"teacher_lines": [{"roman": "Kuchh aur."}]}, work)
            self.assertEqual((nothing, said["shots"]), (chhaya(), {}))
            # the worlds of the headings before, whether a line of the film stands in one of them or not: the notes' questions go on into them
            from bie.brain import duniya_almaari, kitab_panna
            earlier = {"id": "h1-dhaara-1", "pehle": "1", "parchi": {"hisse": []}, "world": {"at": {}}, "tasveer": files["pictures/dhaara-1.png"], "ghar": "", "naqshe": []}
            with mock.patch.object(duniya_almaari, "lao", lambda *a, **k: [earlier]), mock.patch.object(job, "_jpeg", lambda f: f.read_bytes()[:4]), mock.patch.object(kitab_panna, "film_ka", return_value=("x", {})) as made:
                job.chain_lines("a-run", chhaya(), question, work)
                self.assertEqual(job.notes_page(work, work, question, "g"), {})
            self.assertEqual([(k["h"], k["id"], k["tasveer"][:23]) for k in made.call_args.kwargs["pehle"]], [("1", "h1-dhaara-1", "data:image/jpeg;base64,")])
        self.assertIn("dhaara.json", job.PUBLISH)
        self.assertIn("dhaara.json", job.TAKE_BACK)

    def test_the_stage_that_draws_hands_the_chhaya_on(self):
        import vm_khel_tasveer as stage
        import vm_studio
        files = {"SUMMARY.json": json.dumps({"films": ["g1", "../x"]}).encode(), "tags-g1.json": b"{}", "soch.json": b"{}", "chhaya.json": b"{}", "board.html": b"<p>"}
        with tempfile.TemporaryDirectory() as box, mock.patch.object(vm_studio, "read_json", lambda s, n: json.loads(files[n])), mock.patch.object(vm_studio, "read_bytes", lambda s, n, most=0: files[n]):
            summary = {}
            stage.aage("a-run", Path(box), summary)
            self.assertEqual(sorted(p.name for p in Path(box).iterdir()), ["chhaya.json", "soch.json", "tags-g1.json"])
        self.assertEqual(summary, {"films": ["g1"]})


if __name__ == "__main__":
    unittest.main()
