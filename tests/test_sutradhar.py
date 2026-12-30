"""Who comes next (bie/brain/sutradhar.py). The first tests play the week's own history again: at each step the planner must name the very job that was written by hand then (11.6, part c, 30 December 2026)."""
import sys
import unittest
from pathlib import Path

from bie.brain import sutradhar as su

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import codex_vm  # noqa: E402

R = "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs"
RUN = "vm-{}-brain-studio".format
BASE = RUN("fx13-photosynthesis-ch11-atp-link")
CH = {"naam": "ph11", "script": BASE, "naksha": BASE, "runs": R, "course": "Class 11 Biology, Chapter 11", "language": "Hinglish", "units": ["h11-6c"], "haan": {"h11-6c": "film"}}


def run(id_, stage, videos=None, status="ok", summary=None, minutes=5.0, maker="claude", **urls):
    job = {"job": "bie.vm-job/1", "id": id_, "section": "studio", "stage": stage, "maker": maker, **({"videos": videos} if videos else {}), **{k: f"{R}/{v}" for k, v in urls.items()}}
    return {"run": RUN(id_), "job": job, "status": status, "minutes": minutes, "summary": summary or {}}


KHEL = {"points": 1, "bane": 1, "nahi": {}, "dhaara": 1}
SCRIPT = run("bi6-b", "script", "h11-6", from_run=RUN("bi6-a"))
HISTORY = [run("fx13-photosynthesis-ch11-atp-link", "chapter"),
           run("bi6-a", "script", "h11-6", from_run=BASE), SCRIPT,
           run("bi6-c", "tags", "h11-6c,khel,k5", summary={"films": ["h11-6c"], "khel": {"points": 1, "bane": 0, "nahi": {}}}, from_run=SCRIPT["run"], chapter_map=BASE),
           run("bi6-d", "tags", "h11-6c,khel,k5", summary={"films": ["h11-6c"], "khel": KHEL}, from_run=SCRIPT["run"], chapter_map=BASE, chhaya=RUN("bi6-c")),
           run("bi6-e", "tasveer", maker="codex", from_run=RUN("bi6-d")),
           run("bi6-f", "film", "h11-6c", status="needs_fix", from_run=SCRIPT["run"], chapter_map=BASE, chhaya=RUN("bi6-e"))]
BINDU = lambda run, unit: ["11.6-k5"]


def agle(n, chapter=CH, history=HISTORY, **more):
    return su.agle(chapter, history[:n], bindu=BINDU, **more)


def same(job, by_hand):
    """The same work: the stage, whose it is and what it is made from."""
    return {k: job.get(k) for k in ("stage", "maker", "from_run", "chapter_map", "chhaya", "videos")} == {k: by_hand.get(k) for k in ("stage", "maker", "from_run", "chapter_map", "chhaya", "videos")}


class TheWeekPlayedAgain(unittest.TestCase):
    def test_each_job_that_was_written_by_hand_is_the_one_it_names(self):
        for n in (4, 5, 6):                                                      # after the form, the slip, the picture
            got = agle(n)
            self.assertEqual(len(got["jobs"]), 1, n)
            self.assertTrue(same(got["jobs"][0], HISTORY[n]["job"]), (got["jobs"][0], HISTORY[n]["job"]))
        first = agle(3)["jobs"][0]                                               # by hand the form and the slip were asked in one job; it asks the form first
        self.assertEqual((first["stage"], first["videos"], first["from_run"].split("/")[-1]), ("tags", "h11-6c", SCRIPT["run"]))
        self.assertEqual((agle(7)["poore"], agle(7)["jobs"], agle(7)["rows"]), (["h11-6c"], [], []))

    def test_the_vm_would_take_every_job_of_it(self):
        for n in range(3, 7):
            for job in agle(n)["jobs"]:
                codex_vm.validate(job)

    def test_a_job_that_came_back_is_not_sent_again_as_it_was(self):
        bad = HISTORY[:6] + [{**HISTORY[6], "status": "failed"}]
        got = agle(7, history=bad)
        self.assertEqual((got["jobs"], [r["haal"] for r in got["rows"]]), ([], ["ruka"]))
        self.assertIn(RUN("bi6-f"), got["rows"][0]["kyun"])
        self.assertTrue(same(agle(7, history=bad, phir=[RUN("bi6-f")])["jobs"][0], HISTORY[6]["job"]))      # its cause has been mended since

    def test_a_new_script_makes_the_form_and_all_after_it_old(self):
        got = agle(8, history=HISTORY + [run("bi6-g", "script", "h11-6", from_run=SCRIPT["run"])])
        self.assertEqual((got["jobs"][0]["stage"], got["jobs"][0]["from_run"]), ("tags", f"{R}/{RUN('bi6-g')}"))
        self.assertEqual([r["kadam"] for r in got["rows"]], ["soch", "slip", "tasveer", "film"])
        other = agle(8, history=HISTORY + [run("trial", "script", "h11-6", from_run=RUN("another-chapters"))])
        self.assertEqual(other["poore"], ["h11-6c"])                             # a script that does not come from this chapter's own changes nothing


class OnlyWithHisYes(unittest.TestCase):
    def test_without_it_nothing_is_laid(self):
        got = agle(4, chapter={**CH, "haan": {}})
        self.assertEqual((got["jobs"], got["haan_chahiye"]), ([], ["h11-6c"]))
        self.assertEqual(agle(4, chapter={**CH, "haan": {"h11-6c": "slip"}})["jobs"][0]["stage"], "tags")
        self.assertEqual(agle(6, chapter={**CH, "haan": {"h11-6c": "tasveer"}})["jobs"], [])      # as far as he said, and no farther

    def test_what_runs_is_not_laid_twice(self):
        got = agle(6, chal=[{**HISTORY[6]["job"], "id": "now"}])
        self.assertEqual(([r["haal"] for r in got["rows"]], got["jobs"]), (["chal raha"], []))
        got = agle(5, chal=[HISTORY[5]["job"]])
        self.assertEqual([r["haal"] for r in got["rows"]], ["chal raha", "baad"])


class AWholeChapter(unittest.TestCase):
    """Two headings: one whose worlds need no picture, one with two films."""
    CH = {**CH, "units": ["h3-1", "h3-2"], "script": RUN("s"), "naksha": RUN("s"), "haan": {"h3-1": "film", "h3-2": "film"}}

    def runs(self, *more):
        return [run("s", "chapter"), *more]

    def test_a_heading_begun_is_finished_before_the_next_is_begun(self):
        got = su.agle(self.CH, self.runs(run("a", "tags", "h3-2", summary={"films": ["h3-2a", "h3-2b"]}, from_run=RUN("s"))), bindu=lambda r, u: ["3.2-k1", "3.2-k2"])
        self.assertEqual([j["videos"] for j in got["jobs"]], ["h3-2,khel,k1,k2"])
        self.assertEqual([(r["video"], r["kadam"]) for r in got["rows"]][-3:], [("h3-2", "tasveer"), ("h3-2a", "film"), ("h3-2b", "film")])

    def test_no_picture_is_asked_where_no_world_waits_for_one(self):
        got = su.agle(self.CH, self.runs(run("a", "tags", "h3-1", summary={"films": ["h3-1"]}, from_run=RUN("s")), run("b", "tags", "h3-1,khel,k1", summary={"films": ["h3-1"], "khel": {"points": 1, "bane": 1}}, from_run=RUN("s"), chhaya=RUN("a"))),
                      bindu=lambda r, u: ["3.1-k1"])
        self.assertEqual((got["jobs"][0]["stage"], got["jobs"][0]["chhaya"]), ("film", f"{R}/{RUN('b')}"))
        self.assertNotIn(("h3-1", "tasveer"), [(r["video"], r["kadam"]) for r in got["rows"]])

    def test_a_point_without_its_world_has_one_more_try_and_then_the_better_run_is_taken(self):
        half = lambda id_, made: run(id_, "tags", "h3-1,khel,k1,k2", summary={"films": ["h3-1"], "khel": {"points": 2, "bane": made}}, from_run=RUN("s"), chhaya=RUN("a"))
        form = run("a", "tags", "h3-1", summary={"films": ["h3-1"]}, from_run=RUN("s"))
        two = lambda r, u: ["3.1-k1", "3.1-k2"]
        self.assertEqual(su.agle(self.CH, self.runs(form, half("b", 1)), bindu=two)["jobs"][0]["stage"], "tags")
        self.assertEqual(su.agle(self.CH, self.runs(form, half("b", 1), half("c", 0)), bindu=two)["jobs"][0]["chhaya"], f"{R}/{RUN('b')}")

    def test_both_belts_go_side_by_side_and_their_time_is_told(self):
        slips = lambda u, id_: [run(id_, "tags", u, summary={"films": [u]}, from_run=RUN("s")), run(id_ + "k", "tags", u + ",khel,k1", summary={"films": [u], "khel": KHEL}, from_run=RUN("s"), chhaya=RUN(id_))]
        got = su.agle(self.CH, self.runs(*slips("h3-1", "a")), bindu=lambda r, u: ["k1"])
        self.assertEqual(sorted((j["maker"], j["stage"]) for j in got["jobs"]), [("claude", "tags"), ("codex", "tasveer")])      # the picture of the one, the form of the other
        time = su.samay(got["rows"], {"script": 20, "soch": 10, "slip": 5, "tasveer": 5, "film": 25})
        self.assertEqual((time["claude"], time["codex"]), (round(65 / 60, 1), round(10 / 60, 1)))
        self.assertLess(time["ghante"], time["claude"] + time["codex"])          # side by side
        self.assertGreaterEqual(time["ghante"], time["claude"])

    def test_pictures_that_all_the_films_share_are_drawn_before_the_films(self):
        form = run("a", "tags", "h3-1", summary={"films": ["h3-1a", "h3-1b"], "chitra": {"pictures": 3}}, from_run=RUN("s"))
        self.assertEqual([(j["stage"], j["from_run"].rsplit("/", 1)[-1]) for j in su.agle(self.CH, self.runs(form))["jobs"] if j["maker"] == "codex"], [("tasveer", RUN("a"))])          # a heading with no game at all
        drawn = run("p", "tasveer", "", from_run=RUN("a"))
        got = su.agle({**self.CH, "mp4": ["h3-1b"]}, self.runs(form, drawn))
        films = [r["job"] for r in got["rows"] if r["kadam"] == "film" and r["video"].startswith("h3-1") and r.get("job")]
        self.assertEqual([(j["videos"], j["chhaya"].rsplit("/", 1)[-1], j.get("mp4")) for j in films], [("h3-1a", RUN("p"), None), ("h3-1b", RUN("p"), True)])

    def test_a_film_is_its_page_and_an_mp4_only_when_it_is_asked_for(self):
        self.assertNotIn("mp4", su.FILM)
        film = {**run("m", "film", "h3-1", minutes=22.4, summary={"times": {"claude: plan": 7.4, "render mp4": 7.1, "mp4": 0.4}})}
        film["job"] = {**film["job"], **su.FILM, "mp4": True}
        self.assertEqual(su.minute([film])["film"], 14.9)

    def test_how_long_a_step_takes_is_read_from_its_last_good_runs(self):
        film = lambda k, m, status="needs_fix", **how: (lambda r: {**r, "job": {**r["job"], **how}})(run(str(k), "film", "h3-1", status=status, minutes=m))
        took = su.minute([film(1, 90), *[film(k, m, **su.FILM) for k, m in ((2, 20), (3, 22), (4, 30))], film(5, 0.2, "failed", **su.FILM), run("a", "tags", "h3-1", minutes=15, summary={"films": ["h3-1a", "h3-1b", "h3-1c"]})])
        self.assertEqual((took["film"], took["soch"]), (22, 5.0))                # what was asked for in another way is not counted, nor what failed; the form, for each of its films


if __name__ == "__main__":
    unittest.main()
