"""One step of the film player that fails does not stop the film (1 January 2027, job ph35-a: on two looks and in one MP4 the ball, the bars and the told world stood still or were not there at all, while words and marks went on)."""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def naam(page: str) -> list:
    """The steps of the player's loop by the page's own list of them (a step of a new kind needs nothing said here)."""
    row = page[page.index("const KADAM=["):]
    return sorted({*re.findall(r"\b([a-z]\w*Step|edgeCut|declutter|readable)\b", row[:row.index("];")]), "placeLabels", "placeSides"})


def chalao(body: str) -> dict:
    """The player's own loop, word for word, on a clock of our own: every 16 ms a frame, unless it was lost."""
    page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
    loop = page[page.index("const AARAM=20000"):page.index("function actorsStep(now){")]
    code = "\n".join(["let now=0,due=[],nth=0,lost=()=>false;const window={},addEventListener=()=>{},BLK=null;let token=0,si=0,ki=0,playing=true;const performance={now:()=>now};",
                      "const requestAnimationFrame=f=>{const id=++nth;if(!lost())due.push({id,at:now+16,f});return id;},cancelAnimationFrame=id=>{due=due.filter(d=>d.id!==id);};",
                      "const setTimeout=(f,ms)=>{const id=++nth;due.push({id,at:now+ms,f});return id;},clearTimeout=cancelAnimationFrame,setInterval=(f,ms)=>{const go=()=>{f();setTimeout(go,ms);};setTimeout(go,ms);};",
                      "const count={};" + "".join(f"function {n}(t){{count.{n}=(count.{n}||0)+1;if(hook.{n})hook.{n}(t);}}" for n in naam(page)), "const hook={};", loop,
                      "const chalo=ms=>{const end=now+ms;for(;;){due.sort((a,b)=>a.at-b.at);if(!due.length||due[0].at>end)break;const d=due.shift();now=d.at;d.f(now);}now=end;};", body])
    with tempfile.TemporaryDirectory() as folder:
        js = Path(folder) / "t.js"
        js.write_text(code, encoding="utf-8")
        return json.loads(subprocess.run(["node", str(js)], capture_output=True, text=True, check=True).stdout)


@unittest.skipUnless(shutil.which("node"), "node is not here")
class TheLoop(unittest.TestCase):
    def test_a_step_that_fails_is_told_and_the_others_go_on(self):
        got = chalao("hook.stageStep=()=>{throw new Error('no such shot');};agla=requestAnimationFrame(tick);chalo(1000);console.log(JSON.stringify({things:count.thingsStep,words:count.readable,galti:window.BIEGalti}));")
        self.assertGreater(got["things"], 55)
        self.assertEqual(got["things"], got["words"])
        self.assertEqual(len(got["galti"]), 1)                              # once, not at every frame
        self.assertIn("stageStep: no such shot", got["galti"][0])

    def test_a_loop_whose_frame_was_lost_is_started_again_once(self):
        got = chalao("agla=requestAnimationFrame(tick);chalo(500);const a=count.thingsStep;lost=()=>true;chalo(40);lost=()=>false;chalo(2400);const b=count.thingsStep;chalo(1000);"
                     "console.log(JSON.stringify({a,b,c:count.thingsStep,galti:window.BIEGalti}));")
        self.assertGreater(got["b"], got["a"] + 5)
        self.assertLess(got["c"] - got["b"], 70)                            # one loop, not two
        self.assertGreater(got["c"] - got["b"], 55)
        self.assertIn("stood still", got["galti"][0])

    def test_a_film_that_rests_is_left_to_rest(self):
        got = chalao("playing=false;agla=requestAnimationFrame(tick);chalo(21000);const a=count.thingsStep;chalo(5000);console.log(JSON.stringify({a,b:count.thingsStep,galti:window.BIEGalti}));")
        self.assertEqual((got["a"], got["galti"]), (got["b"], []))


if __name__ == "__main__":
    unittest.main()
