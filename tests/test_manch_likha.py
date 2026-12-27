"""Every road scene of BIE's own motion models can be written down as JSON.

Job ph24-b (film 2.2f, 27 December 2026) lost its film to one exact fraction in the form of its last road scene, the car
that goes 10 m every second. ``tests/test_manch_film.py`` runs on Claude's older models of 2.1 and 2.2, so this stands apart.
"""
import json
import unittest
from unittest import mock

from bie.brain import manch
from bie.brain.saancha import gati
from bie.brain.studio_script import sentences


class WrittenDown(unittest.TestCase):
    def test_every_road_scene_of_every_model(self):
        seen = {}
        for name in gati.sab():
            model = gati.lao(name)
            for d in model.get("drishya") or []:
                last = {}
                for pid, n in {x for spec in d["kahan"] for x in gati.kahan_lines(spec)}:
                    last[pid] = max(last.get(pid, 0), n)
                points = [{"id": pid, "says": [f"{pid} ki line number {k}, yahan gaadi chalti hai." for k in range(1, n + 1)]}
                          for pid, n in sorted(last.items())]
                lines = [{"roman": s, "point": p["id"]} for p in points for s in sentences(p)]
                question = {"heading": {"section": model["heading"][0]}, "course": "Physics", "teacher_lines": lines}
                with mock.patch.object(gati, "sab", lambda: [name]):
                    plan = manch.plan(question, {"parts": [{"points": points}]}, "Physics")
                for scene in plan["scenes"]:
                    film = {"shots": [{"id": "S1", "place": manch.WORLD + scene["naam"], "visual": {"type": "photo"},
                                       "sentences": [{"roman": lines[i]["roman"]} for i in scene["lines"]]}]}
                    form = manch.apply(film, dict(plan, dekha_se={}))["shots"][0]["visual"].get("manch")
                    with self.subTest(model=name, scene=scene["naam"]):
                        json.dumps(form)
                    seen[scene["naam"]] = form
        self.assertGreaterEqual(len(seen), 20)


if __name__ == "__main__":
    unittest.main()
