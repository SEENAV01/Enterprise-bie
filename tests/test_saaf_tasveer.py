"""A page draws as sharp as the screen it is on can keep up with (31 December 2026). BIE's games and films must run on a cheap phone and on a small laptop: where the pictures come too slowly while things
move, the page draws one step less sharp by itself; where they come in time, or nothing moves, or a machine plays the page for its MP4, nothing changes."""
import json
import re
import shutil
import subprocess
import unittest

from bie.brain import ghatna_khel as gk

BRAIN = gk.KHEL.parent


def chalao(body: str, screen: float = 2, webdriver: bool = False):
    """``body`` run on ``S`` (window.Kaal.saaf) on a screen of so many dots for a dot; ``frames(ms, how many, one right after another)`` lets that many pictures come and says at which of them the sharpness changed."""
    if not shutil.which("node"):
        raise unittest.SkipTest("node is not installed here")
    js = ("const vm=require('vm'),fs=require('fs');const w={console,Math,navigator:{webdriver:%s},devicePixelRatio:%s};w.window=w;vm.createContext(w);vm.runInContext(fs.readFileSync(%s,'utf8'),w);const S=w.Kaal.saaf;"
          "let now=1000;const frames=(ms,n,lagatar=true)=>{const out=[];for(let i=0;i<n;i++){now+=ms;if(S.dekho(now,lagatar))out.push(i);}return out;};console.log(JSON.stringify((()=>{%s})()));"
          % (json.dumps(webdriver), screen, json.dumps(str(gk.KHEL / "ghatna_kaal.js")), body))
    got = subprocess.run(["node", "-e", js], capture_output=True, text=True, timeout=60)
    assert got.returncode == 0, got.stderr[-800:]
    return json.loads(got.stdout)


class SaafTasveer(unittest.TestCase):
    def test_a_slow_screen_gets_a_less_sharp_picture_step_by_step_and_never_under_one_dot(self):
        got = chalao("const out=[S.D(2)];for(let i=0;i<6;i++){frames(90,40);out.push(S.D(2));}return out;")
        self.assertEqual([got[0], got[-1]], [2, 1])
        self.assertEqual(got, sorted(got, reverse=True))
        self.assertGreater(len(set(got)), 2)

    def test_the_first_step_is_one_that_can_be_seen(self):
        """A game draws at 1.6 at most: a step to 1.6 would change nothing, and the learner would wait for the next one."""
        self.assertEqual(chalao("const a=S.D(1.6);const at=frames(90,30);return [a,S.D(1.6),at.length];"), [1.6, 1.3, 1])

    def test_a_very_slow_page_does_not_wait_for_many_pictures(self):
        self.assertLess(chalao("S.D(2);return frames(120,60)[0];") * .12, 2.5)

    def test_what_keeps_up_stays_sharp(self):
        self.assertEqual(chalao("S.D(2);frames(16.7,2000);frames(8.3,2000);return S.D(2);"), 2)

    def test_one_slow_moment_changes_nothing(self):
        self.assertEqual(chalao("S.D(2);for(let i=0;i<8;i++){frames(60,12);frames(16.7,120);}return S.D(2);"), 2)

    def test_a_page_at_rest_is_not_slow(self):
        self.assertEqual(chalao("S.D(2);frames(50,400,false);frames(900,20);return S.D(2);"), 2)

    def test_a_film_that_a_machine_plays_stays_as_it_was_made(self):
        self.assertEqual(chalao("S.D(2);frames(90,400);return S.D(2);", webdriver=True), 2)

    def test_a_plain_screen_has_nothing_to_give(self):
        self.assertEqual(chalao("const a=S.D(2);return [a,frames(90,400).length,S.D(2)];", screen=1), [1, 0, 1])

    def test_every_page_with_a_moving_world_asks(self):
        """The world of a diary is painted by four pages; none sets its sharpness by itself."""
        for path, line in ((gk.KHEL / "ghatna_khel.js", r"function naap\(.*"), (gk.KHEL / "ghatna_film.html", r"function naap\(.*"), (BRAIN / "kitab_panna.html", r"function ghatnaStep\([\s\S]*?\nfunction "),
                           (BRAIN / "studio_player.html", r"function ghatnaStep\([\s\S]*?\n// ")):
            text = path.read_text(encoding="utf-8")
            part = re.search(line, text)[0]
            self.assertIn("Kaal.saaf.D(", part, path.name)
            self.assertNotIn("devicePixelRatio", part, path.name)
            self.assertIn("Kaal.saaf.dekho(", text, path.name)


if __name__ == "__main__":
    unittest.main()
