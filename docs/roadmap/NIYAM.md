# BIE ke niyam: every rule in one place

Navin's rules for BIE's script and film, each with its state, how it was decided and his words. Started 29 November
2026 after a mix-up: three script rules (N3, N4, N7) were asked again as film rules, because the decisions were spread
over `STATUS.md`, the writer's `navin-ki-baatein.md`, an artifact page and memory.

**How this file is used**

- Read it before asking Navin anything about a rule. A rule marked **TAY** is not asked again; build to it.
- Every new decision goes in here in the same PR that records it in `STATUS.md`, with the date and his words.
- States: **TAY** decided · **BAAKI** still to talk through · **NAHI** looked at and not chosen · **BADLA** replaced (the
  newer entry says by what). "Gold se" means decided by the gold standard or a locked benchmark: since 26 November,
  every script rule follows the gold standard ("golden output hmare paas hai to niyam uske hisab se decide ho chuke hai").
- The full words and history of the script rules stay in `.claude/skills/bie-script-writer/references/navin-ki-baatein.md`;
  of the film rules, in `STATUS.md` (sections of 18–29 November). This file is the index and the state.
- "In code" after TAY means IMPLEMENTED with offline tests; it counts as INTEGRATED only when BIE's next real film is made
  with it.
- Demos (Claude's, learning track) never go into `tests/fixtures/passed_outputs/`; a demo's verdict decides a rule, and
  the rule counts in BIE only when BIE makes the same kind of output itself.

## 1. Script (the writer)

| Code | Rule | State | Decided by, when |
|---|---|---|---|
| S-1 | The script is the whole knowledge for the child: every single thing of the chapter explained in the teacher's own words, in the right order, so a deeper book makes sense later ("script wo poora gyan hai jo hume bache ko dena hai") | TAY | Navin, 22 Nov |
| B1 | The teacher's way: not a translation of the NCERT line; how a well-read teacher who knows the whole book explains it (start from the known, plain words before the term, a picture, the "kyon") ("bilkul yahi tha") | TAY | Claude's CF₁ example, 25 Nov |
| S-2 | Padhai pehle: nothing of the book dropped; every line taught and every word known; word count is not the measure; English is kept low only in everyday words, the book's terms stay and are opened | TAY | Navin, 25 Nov |
| S-3 | The gold standard: Claude's 11.6.3 c2–c3 ("bilkul passed hai meri taraf se"); a rule that sends it back changes, the gold does not | TAY | Navin, 25–26 Nov |
| S-4 | Benchmarks for a whole heading: 11.7.2 (job c3 fixed in c6) and 11.6.2 (Claude's, fixed in c7); learn the way, never copy, never open while that heading is written | TAY | "Haan, pakka karo", 27 Nov |
| S-5 | No fixed rules per class or level; one gold sample per level and Navin's verdict on it set the way | TAY | Navin, 26 Nov |
| S-6 | The writer is the taught chat's locked copy on the VM, not a new session from the skill | TAY | Navin, 26 Nov |
| S-7 | No per-heading packet, no `--needs` for the writer | TAY | Navin, 27 Nov ("khi usse kuchh negative effect na ho jaaye") |
| A4 | The first sentence is the last film's review plus today's question; every answer opens with its question's words | TAY | rules form, 25 Nov |
| B3 | Recap of 3–4 sentences with "yaad rakhein" and "aage hum dekhenge"; the end asks the opening question again and answers it, and leaves the next question open, never half answered; pointers inside a film ("wahi … jo abhi dekha", "yaad karo", "yeh aage … mein dekhenge"); the bridge (raasta A) | TAY | 25 Nov; ends and bridge 27 Nov |
| B4 | No fixed formula for what was taught before or comes later; the context decides, the gold untouched | TAY | 26 Nov (replaced a fixed list) |
| B7 | "Dekho", "socho", "yaad rakho" are fine (hukum wali) | TAY | 25 Nov (replaced the respectful-voice rule) |
| B8 | The film says the script's lines exactly, in order, adding, changing and cutting nothing | TAY | 25 Nov |
| C1 | Before every machine or meeting of molecules, a short question | TAY | rules form |
| C2, C3 | A question says what it rose from (seen → odd → question); the answer opens with the question's words | TAY | rules form |
| H3 | "Pehle khud socho": 1–2 in a film at the most important turn, a clue before it, the answer opens "aapne socha hoga ki …"; on screen a 3 s pause, a "?" and a small clock | TAY (on screen in code: `studio_voice.THINK_ASK_PAUSE`, the player's clock) | rules form |
| N1 | Galat-fahmi: a small wrong idea inside a concept, tied to its NCERT line, 0–2 a film; one big one may open the film when its own NCERT lines answer it | TAY | rules form |
| D1-06 | Caution and fact-check lines ("maan lijiye", "illustrative", "the source does not say") never reach the learner's screen or voice; only the records and review pages | TAY | 30 Oct |
| S-8 | Exam ki baareek baatein: where the book's words hide an exam trap, open it in a line or two at that moment | TAY | 27 Nov |
| N3 | Shabdon ka niyam: everyday words in Hindi; the book's terms stay as they are and are opened | TAY | Navin, 29 Nov (card) |
| N4 | Exam se jod: as the gold and the benchmarks do (S-8) | TAY, gold se | Navin, 29 Nov ("script ke niyamo mein taya ho chuke the") |
| N7 | Prayog ki kahani: as the gold teacher does (k2's 11.2 tells the experiments as a detective's file) | TAY, gold se | Navin, 29 Nov |
| S-9 | One NCERT heading = one film, made in pieces and shown as one; no pause markers inside the film for now; the 48-line cut dropped | TAY | Navin, 27 Nov |

## 2. Film

| Code | Rule | State | Decided by, when |
|---|---|---|---|
| F-0a | Dikhaya = bola: the picture speaks with the narration; every NCERT line the question covers is taught; going beyond the book is welcome; words outside the book are free | TAY | Navin, 18–20 Nov |
| F-0b | Pictures in the Hybrid look (`mixed`, the films' default); `asli` and `asli_mixed` only as a job's choice. (Was: glossy, not matte; the 23 Nov look test kept glossy, then the Hybrid card replaced it) | BADLA → TAY | Navin, 23 Nov; Hybrid by card 24 Nov |
| F-0c | "Cheez khud chale": a route is shown by the thing moving, not a glowing line | TAY | Navin, 23 Nov (card) |
| F-0d | Films speak in Navin's own voice, and it must sound good; the work starts from his recording (cleaning it or a better recording), the engine after. (Was: the female voice for now) | BADLA → TAY | Navin, 23 Nov; his own voice 1 Dec |
| F-0e | No paid AI video model, not even for a test; ₹0 ways to move things | TAY | Navin, 29 Nov |
| J1 | One heading, one film, in the chapter map's order; made in parts, joined as one; headings joined by B3 | TAY | 28 Nov |
| X3 | The script sets the film's length; the film cuts nothing | TAY | 28 Nov |
| X1 | An inset (the dam with the membrane) when an analogy's mapping is shown; the clean dam picture in the cupboard | TAY | 28 Nov |
| X2 | Real 3D protein models (PDB beads) | NAHI | "X2 ka demo pasand nhi aaya", 28 Nov |
| — | TripoSR meshes for moving parts | NAHI | 28 Nov |
| B2 | Beyond the book where it helps understanding; the "beyond the book" note only on the review page | TAY | 28 Nov |
| B9 | No caution line or book name on screen (with D1-06) | TAY | 28 Nov |
| D9 | A living world (membranes ripple, proteins sway) for the inside of living things, by subject (not in maths or economics) | TAY | 28 Nov |
| D8 | Pictures are made for the script; inside one film one clean picture is reused with code changes (labels, droplets, light, inset); the cupboard (almaari) is memory to learn from, never to copy, plus a store per heading for notes and games; no "look in the cupboard first" for films; each entry keeps its line, verdict and why | TAY | 28 Nov |
| A7 | The misaal comes from the script; the film shows the script's misaal in its own picture with mapping labels; no count of how often | TAY (in code: a script film has no count of everyday pictures) | 28 Nov |
| E2 | Moving parts move the picture's own pixels (bend, close and open, stretch, roll, turn on a cylinder), the place under a cut part filled first; a big change of shape by about 5 step pictures; a speck-sized cut part stops the film; a line that only names a part lights it, never moves it; breaking and spreading as events; a molecule a line names drawn from its real structure (RDKit) | TAY (in code so far: the kit's molecules drawn from RDKit 3D structures, `molecule_real.py`; a speck-sized part's picture is drawn once more with the part large and the film stops only when it is still a speck (`vm_studio.enlarge`, job p4); `naming_act_problems` turns a naming line's act into a light; a part that opens or closes bends its own pixels about its hinge (`part_bend.py`, frames closed, rest, open); the turn on a cylinder (`part_spin`) and the filled place under a part (`picture_parts.plate`) were already in code; breaking as a react with one input and its pieces, spreading and a rising level as the effects `spread` and `level`; `stretch` like a spring; a big change of shape as `visual.steps`, one picture per state drawn by the image service and crossed through on the line's `to_step`) | 28 Nov (demo clips passed) |
| N2 | One colour key for the whole book; related things in one colour family (filled dark, empty light); a colour a line names is the colour on screen; a clash stops the film; BIE chooses, Navin sees one page and changes any | TAY | 28 Nov |
| A5 | No count of lines per picture: the picture stays while the script talks about the same place or mechanism; every line brings something new on it (label, move, camera, light), only what the line says | TAY (in code for script films: no count of lines or characters per picture; `still_line_problems` asks for something new on every line) | Demo A/B, 29 Nov |
| A6 | A process on one picture, a numbered step per line; one part's inner working or a very fine step goes into a close-up picture and comes back with every label kept (player work); an ordinary step gets the light and the slight turn (see F1) | TAY (amended by F1; in code: the player brings a picture's names back after a close-up) | Demo, 29 Nov |
| E5 | One event per line with all its molecules; two separate events never at once; no limit on the number of molecules | TAY (in the director's instructions for script films) | from demo c1, 29 Nov |
| E6 | When a line says a count, the event is seen happening and the beads before and after match | TAY (in code since 22 November: a counting line shows beads, and the beads before and after match) | 29 Nov |
| D6 | The image model never paints an inset, a small picture or empty boxes into a picture; BIE lays an inset over it when needed | TAY (in the director's instructions) | 29 Nov |
| G2 | The line's names in gold boxes with a line to the place; afterwards a structure's name stays as small white letters right on the structure, in its short form, for the whole picture; no box, line or ring; a moving thing's name leaves after its line; a name said again turns gold; names keep clear of each other and of step numbers; no limit of 8 | TAY (in code: player) | Demos, 29 Nov ("haan yahi matlb tha", "theek laga") |
| C4 | After a question the card stays 2 seconds, then goes as the answer starts (H3's "pehle khud socho" keeps its 3 s) | TAY (in code: `studio_voice.ASK_PAUSE`) | Demo 1 s / 2 s, 29 Nov |
| F1 | A strong light on the part the line names, gliding to the next part as the voice names it; on a road or process the camera only turns slightly toward it (1.1x); going far in only for one part's inner working, through a close-up picture | BADLA (Navin, 1 Dec, after job p4: "roshni zoom ke latest niyam bhi hata do jo tab chal rahe the unhe hi chalne do"; off in code behind `studio_film.CAMERA_RULES_29NOV = False`; the camera of 24 Nov leans in up to 1.3x and the light sits gently on its point) | Demo f1d: "paas hai halka zoom aur roshni wali", 29 Nov |
| F1-T | The director's table, chosen by code from each line's role and the parts it names: road or process step by step → 1.1x and light; meeting a whole system or the closing recap → the whole picture, light step by step on a recap; two far parts or a comparison → the whole picture, no light; one part's inner working → the close-up picture, light on that part; a question → camera still, light on the part asked about, 2 s | BADLA (Navin, 1 Dec, after job p4: "roshni zoom ke latest niyam bhi hata do jo tab chal rahe the unhe hi chalne do"; off in code behind `studio_film.CAMERA_RULES_29NOV = False`; the camera of 24 Nov leans in up to 1.3x and the light sits gently on its point) | "Table theek lagi", 29 Nov |
| F2 | The camera turns slightly toward the named part, follows a moving thing to its next stop, and shows the whole picture at the shot's end | BADLA (Navin, 1 Dec, after job p4: "roshni zoom ke latest niyam bhi hata do jo tab chal rahe the unhe hi chalne do"; off in code behind `studio_film.CAMERA_RULES_29NOV = False`; the camera of 24 Nov leans in up to 1.3x and the light sits gently on its point) | 29 Nov (card) |
| G4 | A name hides only when its place is off the screen; when the camera turns slightly the names stay | TAY (in code: player) | 29 Nov (card) |
| E1 | A moving thing's path ends at the part the line names; otherwise the film stops and names the fault | TAY (in code: a move's `to` names its end place; `path_end_problems` checks the line says it and the path ends on its pin) | 29 Nov (card) |
| E3 | "Pakdo, le jao, chhodo" is one general move for every subject (carrier, enzyme, bank, charge), in video and game | TAY (in code for films: a move's `by` names the part that carries it; the part grips at the path's start, travels with it, lets go at the end and goes back; in games still to build) | 29 Nov (card) |
| E4 | One joining per line; before it, an inset shows where both came from, as a very short mechanism or road where possible, else a line | TAY (in code: `joining_problems` allows one joining per line; `came_from` takes each input's origin from the same shot (an earlier move, reaction or cycle station), else the director's `came` or `road`; the player shows it top-left as a short road with a travelling dot, else one line, until a moment after the flash) | 29 Nov (card, with Navin's addition) |
| E8 | Movement only when the line speaks of moving or changing; otherwise labels, light or the camera keep the picture alive | TAY (in code: the director's instructions; `unspoken_move_problems` finds a move its line does not speak of; the every-shot-moves checks are off for script films) | 29 Nov (card) |
| K1 | Kriya dikhe: what the script says is seen happening wherever it can be: a part grips, presses, turns, opens and closes, carries, joins, as the line says it (acts, moves with by, reacts, steps); a label, a light or a camera move never stands in for an action the line tells; a structure the line opens up is shown from inside in a close-up picture, each part doing what the line says (ATP synthase: H⁺ enter CF₀ and turn it, the stalk turns, CF₁ seen from the top opens and closes, takes ADP and Pi in, presses them into ATP, lets ATP go, as in the demo passed on 28 Nov) | TAY (in the director's instructions for script films: "WHAT THE SCRIPT SAYS IS SEEN HAPPENING") | Navin, 1 Dec: "script jo bol rahi hai wo hota dikhe jahan ho sake ... kriya hoti dikhe internal details mechanism saaf dikahyi de" |
| G3 | A word is a card, not a pin: a term, name, year or meaning that is not a thing in the picture comes as a small card near the top while its line is spoken and goes with the line; only things in the picture keep their small names (G2) | TAY (in code: a pin's `card`, the player's word card) | Navin, 1 Dec, on p4 ("kab vaigyanik ki baat aayi to sirf labels chipka diye gaye khali jagah par") and Claude's demo |
| GF | The golden film first: after the script, a golden film of a heading is made to Navin's own screen plan, and the film rules are written from it; for that film the checks that stopped good showing in p4 are off (D6, A5's something-new, E8, E2's naming glow, E5/E4's every molecule named, the one-diagram limit) | TAY (in code: a job's `plan`, `question.golden`) | Navin, 1 Dec: "jab script ka kaam pura huwa output banwana chahiye tha film ka golden namune ka aur phir output se cheejen final hoti"; "golden output banwao vm par" |
| I2 | A record of every picture's cut parts (what, where it bends, what it does in which line); reused when the same picture comes again in the film or heading; for a new picture of the same kind it tells how to cut, never pastes old pixels | TAY (in code for a film: `parts_record` writes `films/parts/<qid>/record.json`; the same picture again with the same parts is cut once; `earlier_parts` gives the placement call the same-named parts of an earlier picture as a guide; across a heading's films still to build) | 29 Nov (card) |
| F-1 | Subtitles: the voice stays Hinglish; the line under the film is the English of the same line (technical words as they are), only English, from BIE's autodub | TAY (in code: player and `tools/studio_rewrap.py --english`; the English dub of each film still to run) | 29 Nov ("2 aur 3 matlb ke hai") |
| F-2 | Full screen: a full-screen button, full screen when a phone or tablet turns sideways, the subtitle in a dark band under the picture (iPhone Safari fills the page instead) | TAY (in code: player; the controls fade while the film plays) | 29 Nov |
| F-3 | Black shots: a missing picture is asked for up to three times; still missing, the film names it first among its problems | TAY (in code: `vm_studio.draw`, `studio_film.missing_pictures`) | 28 Nov |
| F-4 | Every move timed to its word (found: a move without `at` started with its line) | TAY (in code: `MOVER_WORDS`, a move starts on the word the line uses for it) | found 29 Nov |
| N5 | Exam wala diagram: the book's figure (a simple 2D diagram) is drawn by BIE itself in the book's layout and labels, and fitted into the film where it suits, for a while in a side panel or in the recap; no line is spoken about it (no "kitab mein aise bana hai"); the notes carry it too, drawn by BIE, explained, and joined to the photoreal picture | TAY (in code: `figure`, BIE's own SVG of the book's figure in a right-hand panel, its parts lit by id; in the notes still to build) | Navin, 29 Nov: "kitab ke figure two d simple diagram hai inhe khud bnake film mein sahuliyat ke hisab se fit kar sakte hai kuchh der ke liye side pan par ya recap mein" |
| N6 | Tulna ka scene: when the script compares two things (cyclic and non-cyclic, C₃ and C₄), the screen splits in two with the same frame on both sides; as the script names each difference, that part lights on both sides together; at the end a small table of the differences, for the recap and the notes. The same split screen serves N5: the photoreal picture on one side, BIE's drawing of the book's figure on the other, a named part lighting on both | TAY (in code: a split shot (`split`, both halves in one picture), pins on both halves lit together, a table of differences at the shot's end) | Navin, 29 Nov: "N6 pakka karo aur yeh to hum pichhle diagram wale niyam ke liye bhi use kar sakte hain" |
| N8 | Samay ka paimana: when a process is shown far slower or faster than it really is, a small corner mark gives the real time ("asli mein: 1 second ka hazaarvan hissa", "asli mein: kai hafte"), only when the real time is known and the gap could mislead, never on every shot; history and economics get a thin timeline band of years; the script is unchanged (B8), and a line that says a time brings its mark | TAY (in code for science films: the director's `real_time`, else a time span the line says, shown as a corner mark "Asli mein: ..."; for history and economics `timeline` gives each line the year it says and the film a thin band of its years, a mark on the line's year) | Navin, 29 Nov: "haan tumhare sujhav ke according shi matlb" |

## 3. Demo verdicts (learning track, not BIE output)

| What | Verdict | When |
|---|---|---|
| Van Helmont film v3 (tight masks; no edge moving behind the hand, no flicker, the jug's spout moving with it) | "haan yeh sahi bani hai" | 29 Nov |
| A ₹0 3D balance built in code (three.js, LaMa fill) | "paas" | 29 Nov |
| E2 clips f3, c1, b6, a7, r3, g7, c2, e3; the five step pictures; the stalk's pixel turn | passed ("kuchh to fark pada", "sahi laga") | 28 Nov |
