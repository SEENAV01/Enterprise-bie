# How the golden film of 11.6.3a was made

Written on 3 December 2026 for a maker who did not see it being made (the VM Claude, Codex). Navin, that morning: "abhi
tum jahan khade ho claude vm ko aur chatgpt vm ko bhi apne saman barabar le aao". The chat Claude made it between 1 and
2 December 2026; Navin passed it at 20:37 on 2 December ("haan yeh sahi hai yeh golden namuna hai"). This file says
what was done, in what order and how often, and what the finished form shows when it is counted. It is not a rule
list: the rules and their reasons are in `SKILL.md` and `tippani-se-seekh.md`.

## Honest history: it took rounds, not one pass

- **1 December:** the p4 film (Codex as director) got Navin's 27 notes; then Claude's first gold film got 7 more
  ("naye sire se banao"). Those 34 notes are `tippani-se-seekh.md`. Claude then wrote a new plan from the script alone
  (`plan-11.6.3a-v2.md`), named ten things BIE lacked, and BIE got them (atoms, diffusion, smoke, rolling, water,
  corner inset, bubbles, moving story parts).
- **2 December, rounds 1-6 of the "dream film":** Claude watched its own film and wrote `film-ki-raaye.md` (5 lines
  wrong, 16 weak) before Navin did; big moving words, sketches, sound, the board, the dam as a cutaway (10/10), the
  pushed ball, the story's people alive (heads that shake, bubbles, their own voices after the teacher), the blend
  of photo frames and models, the jump and face measures. Each round was built, played whole and looked at frame by
  frame before it went to Navin.
- **The full film** was then built with one tool (`tools/film_build.py`) and watched whole at 1-2 s frames, and at
  0.5-0.9 s frames wherever something moved. A copy of the hands left behind a pushed ball was still missed at 1-2 s
  frames and found by Navin; the fix went into BIE (`kept_cut`), and line 37 was watched again every 0.9 s.

So the golden is the fruit of about seven build-watch-fix rounds and Navin's 34 notes. A maker without notes has to do
the watching he did: that is the whole point of step 7 of the skill.

## The order of work (what to copy)

1. **Read the 48 lines as one story.** Mark every line science, story, analogy, recall, question, wrong idea, new term,
   pointer. Find where the subject changes. In 11.6.3a: recall (1-7), a wrong idea (8-10), Mitchell's story (11-19),
   a new term (20-26), the proton (27-28), a general rule (29-30), incense (31-34), a ball (35-37), a dam (38-44), back
   to the membrane (45-47), the open question (48).
2. **One picture per subject, and back to it when the subject comes back.** 17 shots on 15 pictures for 48 lines:
   the membrane cutaway (lines 1-10) comes back as `same_as` for 29-30 and 45-47; every other subject has its own
   picture. About one new picture per three lines.
3. **One film `look`.** The form's top-level `look` fixes the colours of every recurring thing for all pictures:
   "Thylakoid membrane deep teal, stroma ivory, lumen gold; PS II forest green, PQ amber, cytochrome b6f copper, PC
   cyan, PS I blue-green, Fd rust, FNR violet; ATP synthase: CF0 ring amber, stalk copper, six-lobed CF1 head violet;
   electrons blue, H+ gold-orange; ...; the story as real photographs of the 1950s to 1970s with the same faces from
   frame to frame". Each image prompt repeats the colours it uses, so PS II is the same green in every picture.
4. **Ask each picture in the look of its kind** (`golden-prompts.md`): the science as a structural-biology cutaway,
   an analogy as a museum-model cutaway or a real photo, people as close story frames in a 2x2 grid.
5. **Look at every picture before placing anything.** Points (names, paths, parts, bubbles) are read off the picture
   in percent. A wrong picture is drawn again; a picture is never forced to fit the plan.
6. **Build, play whole, look, fix, build again,** until a full watch finds nothing. Frames of every line, and big
   frames every half second where a part, a hand, a ball or a face moves.

## What the finished form shows, counted

Counted from `bie/brain/namuna_film/11.6.3a/film.json`; use these as a feel for density, not as quotas.

- **Something happens on 46 of 48 lines** (a move, a meeting, a part acting, an effect, a big word, a sketch, a bubble
  or voice). The two lines with only a card or the camera are line 8 ("Is sawaal ka jawab dhoondhne se pehle ...", a
  card "Purani galatfahmi") and line 48 (the camera goes out to the chloroplast).
- **Word cards on 9 of 48 lines**, and only for a name, a year, a new term, a short result or what comes next ("Do
  raaste", "Sirf ATP, NADPH ✕", "Purani galatfahmi", "Peter Mitchell · 1961", "Chemistry Nobel · 1978", "Hypothesis =
  samjhaane wala vichaar", "H⁺ ko pehchano", "+ = positive charge", "Bijli kharch"). Everything else is shown.
- **The camera moves in on 16 lines, all on cutaways** (the membrane, the lab model, the CF1 head, the proton), to the
  thing the line names, at scale 1.05-1.3 (1.7 once, for a single H⁺ on line 26); the photos and the dam stay at 1.0
  and let their parts act.
- **Molecules meet (`reacts`) on 8 lines**, each where a line says a thing is made: water into electrons (2), NADP⁺
  into NADPH (3), ADP + Pi into ATP at the CF1 head (4, 16, 18, 23, 25), water into 2 H + O and then H into e⁻ + H⁺ as
  one chain (27).
- **Many movers for "many"**: line 45 sends six streams of H⁺ (5+5+5+5+5+2) on the lumen side and few on the other;
  line 47 makes the crowd flow towards fewer. A crowd is shown as a crowd.
- **A new term is choreographed with `words`**: CHEMIOSMOTIC HYPOTHESIS shown (20), split (22), CHEMI flies to the CF1
  head (23), OSMOTIC to the membrane (24), joined as "H⁺ aar-paar → ATP" (25), gone when the next idea comes (26).
  DIFFUSION (34), APNE AAP NAHI → ENERGY (36-37), GRADIENT → GRADIENT = DHALAAN (43-44), PROTON GRADIENT (46-47).
- **A wrong idea** is drawn in the faint `thought` style exactly as people think it (9) and shattered on "Par aisa
  nahi hai" (10); the scientists' wrong idea the same way inside a cloud (11), shattered on Mitchell's "no" (15).
- **The story speaks after the teacher**: bubbles 1-4 words at the mouth, the same words in a side voice (`voices`),
  murmur for the doubting hall, applause and chime for the Nobel, a sparkle for an idea.
- **Sounds are tied to what acts**: `hum` when CF1 or the turbine spins (16, 41), `match` when the incense is lit (31),
  `pump` when the pump works (42), `chime` when an experiment proves Mitchell right (18).
- **Effects only where the line has the thing**: `smoke` + `haze` for the incense on all four of its lines (31-34),
  `glow` when the turbine makes power (41) and when H⁺ want to flow (47).
- **A refusal is shown on the thing**: the still fan with two red strokes and the pin "Dhakka nahi" (32); "kabhi nahi
  chhua" as red lines between the electron's road and ADP (5).
- **A pointer forward** is a branching gold arrow on empty space: "Aage: ATP kaise banta" splitting into "Kis jagah"
  and "Kis tareeke se" (6).
- **Coming in**: the camera dives from a thought cloud into the lab model (12) and from Mitchell's head into the
  membrane (16); the last shot comes in with `enter: zoom_out` from the membrane to the chloroplast (48).

## What the golden had that the VM film of 3 December lacked

Navin's verdict on the VM Claude's film of 11.6.3a (3 December, 09:44): "golden namune ke aas paas bhi nhi hai".
Line by line against the golden, the gaps were: proteins asked in the museum look (toys, not structural shapes); the
turbine drawn at an angle and spun in its plane; no haze on the incense; no cross on the fan; word cards on 29 of 48
lines; one build-watch-review round where the golden had about seven. The skill and BIE now carry the first five (a
check for each); the last is the maker's own job: watch the built film like Navin would, and fix before sending.

## The pictures

The golden's 15 pictures are in `bie/brain/namuna_film/11.6.3a/pictures/` (JPEG, 1280 px wide), named as in its
`pictures.json`. Look at them to see the look each kind of line was asked in: the structural membrane, PS II and the CF1
head (`v2-*`), the dam's cutaway with a face-on turbine, the incense room with its ceiling fan, the ball on the slope,
the lab, the doubting hall and the Nobel frames. The membrane on the lab bench (`d-dio-lab`, `d-dio-mitchell`) is a
museum model because it belongs to the story's diorama, the thing the scientists were thinking about; the science shots
of their own are structural. Learn the look; never use a golden picture in another heading's film (rule D8: every
picture is made for its own script).
