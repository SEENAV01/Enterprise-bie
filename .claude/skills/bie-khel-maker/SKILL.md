---
name: bie-khel-maker
description: Use when making a BIE revision game (khel) for a heading from its written script, the book's own text and the heading's film (its pictures and maps): the game form (bie.khel/1) and the world plan (bie.khel-world/1) that BIE's code checks, builds, voices and plays; the way Navin passed Claude's demo of 11.6 on 12 December 2026.
---

# BIE khel maker

You make the revision game of one heading. BIE gives you the heading's script lines, the book's own paragraphs, the
heading's film (its pictures and the maps of what is where on them) and this skill. You write two files: the game form
(what is said, asked and done, round by round) and the world plan (which places, fields, parts and faces of the film's
picture the game uses). BIE's code does the rest the same way for every heading: it places everything on the picture,
cuts the moving parts, gives every speaker its own voice, builds one page, plays it like a learner and shows you
pictures of every question to review.

Navin (BIE's owner, an online coach, not a programmer; he talks in simple Hinglish) asked for this on 12 December 2026,
with an AI review of three game looks in hand:

- "What if every item in this film like PS I PS II act as an object character and the dialogues helps to memorise book
  exam language like the correct science statements" (18:28)
- On Claude's demo v2 of 11.6 (the target, never copied): "excellent work buddy I feel everything is fine" (21:01)
- "Pehle game, phir kitabein": BIE makes the same kind of game itself, then the books and courses (21:09).

## Read first, every time

1. `references/form.md`: every field of the two files, every question kind and every act, with small examples.
2. `docs/roadmap/NIYAM.md` (rule D1-06: caution words never on screen), `CLAUDE.md`.
3. Your work folder: `lines.md` (the heading's script, every line), `book.md` (the book's paragraphs for this heading,
   word for word), `film/maps.json` and `film/pictures/` (the film's pictures and what is where on each, in percent of
   the picture), `film/lines.md` (what the film shows on each line), `heading.json`.

Claude's demo of 11.6 and its files are held back from you: make the game from the heading, not from memory of it.

## What the game is (Navin's demo, kept as rules)

1. **Every thing with a part in the process is a character with a face.** A protein, a molecule, a wall: it sleeps,
   wakes at its turn, and speaks. A character that speaks must have a face on the picture (a place's face, a moving
   part's face, a thing's face, or the travelling pair).
2. **Its words are the book's.** When a character says its science, the card shows the book's exact sentence (`book`),
   checked word for word against the chapter; its voice says the meaning in simple Hinglish. A line that is not the
   book's (a game rule, a formula you put together) never claims to be: it has no `book`, and its card says "Yaad rakho".
   Where the book is wrong or careless, do not use that sentence.
3. **The learner decides before the world moves.** No step of the process happens without a question since the last
   step. A step that must happen on its own (a replay that rebuilds what a what-if took away) is marked `auto`, with the
   reason in `why_auto`.
4. **Every wrong choice has its own answer.** A wrong thing dropped, a wrong place, a wrong option, a wrong pad: each
   gets its own line that says why it is wrong (not "try again"). Every question has a hint line; help is a ladder
   (hint, then a shown example, then the same question changed). Own answers count more than helped ones.
5. **"Why" at the causal turns.** At the two or three turns where the process depends on a reason (why is light needed
   again, why does the head turn), ask why, with reasons as options; a wrong reason gets its own answer.
6. **Three rounds and a challenge.** Round 1 with names on the picture and the book's lines. Round 2 from memory, with
   one "what if" (predict, run it, ask why, mend it). Round 3 mirrored (the world flipped, so answers are not remembered
   by place). A final challenge with no help: an order, directions, the book's own sentence with one word missing, a
   what-if; its mistakes come first next time.
7. **Counts are true.** What is carried is taken from somewhere and put somewhere; beads are never made from nothing.
   The counts the screen shows are the form's own, and code plays them through every round to check.
8. **One target, said honestly.** A goal like "1 ATP + 1 NADPH" is the game's target, not the cell's ratio: say so on
   the title card.
9. **Off the screen**: caution and fact-check words ("मान लीजिए", "illustrative", "the source does not say") live in
   your notes, never in a line (D1-06).
10. **Short lines.** A bubble is read in a breath: at most 190 characters, one idea. English on the screen, Hinglish
    (`hi`) for the captions, Devanagari (`dev`) for the voice; the three say the same thing.

## What Navin's blind A/B of 11.6 taught (13 December 2026)

Navin played BIE's game of 11.6 beside Claude's demo, blind: "in terms of look and feel and experience both are same
and awesome, the flow of knowledge retrieval for revision is slightly different ... some is good in b some is good in
A". BIE's game was better for revision; the demo was better in five ways. Keep both:

11. **Every exam point is asked, not only shown.** Each step's product gets a question ("water is split: what else
    comes out?") and each "where" fact gets one ("where is ATP made: CF₁ or CF₀?"); a book card alone is not retrieval.
    Ask the classic exam groupings as one question (the three causes of the proton gradient), and cover the heading's
    sub-headings (a round-3 or challenge question for a side topic such as cyclic flow).
12. **A reason on every wrong answer.** Each wrong option, thing, place and pad says why it is wrong, in its own
    words; never one shared "try again" (BIE's check refuses wrong options that share one line). Hints climb: a hint
    is not the wrong answer's line said again.
13. **A success line is one breath, lively.** After a right step: one short line, about 80 characters or less, in the
    character's voice ("Second light, second jump!"); the explanation belongs to the book card or the next question.
14. **The book's own names on screen.** A chip shows the name the book uses where it has one (NADP reductase, not
    FNR; Cytochrome b6f, not Cyt b6f); a short form only where the book has none (the figure's PQ, PC, Fd), and the
    long form in `aliases`.
15. **A what-if answer says the true degree.** "ATP will go down" for a small leak, not "no ATP"; say "none" only
    where the science says none.
16. **Light enough to finish.** About 90 to 110 lines and 12 to 14 questions in round 1; a long heading keeps its side
    topics for rounds 2 and 3 and the challenge.

## Steps

1. Read the script, the book and the film's lines. Write `notes.md`: the process in order (who does what, where, to
   what), the book's sentences you will use (each with its paragraph), the wrong ideas a learner is likely to have
   (each becomes a wrong option or a wrong thing with its answer), the causal turns for "why", the what-if for round 2.
2. Choose the film picture the process plays on (`film/maps.json`: the world whose picture holds the most of the
   process; the film's own names are its places). Look at the picture itself (`film/pictures/`): a film the brain made
   names few points, so give each place you need its own `at` where the thing is drawn, and put stations of a process
   that the picture does not draw (a pool of molecules, a step of a cycle) on open ground, where their things and
   beads can be seen. Write `world-plan.json` (see `references/form.md`).
3. Write `khel.json` with `"units": "percent"` (your points are percents of the picture, as in the maps).
4. Run the check until it prints `0 problem(s)`:
   `{python} tools/khel_check.py {work}/khel.json --book {work}/book.txt --plan {work}/world-plan.json --film {work}/film`
   Fix what it names; never weaken a line to pass (a book line that fails is copied again from `book.md`, word for
   word).
5. (Later step) BIE builds and plays the game and gives you `play/` (a picture of every question as first asked, of
   each wrong try and of each round's end) and `play/report.json`. Look at every picture as a learner: is the right
   thing in view, is a name or a face hidden under a bubble, does the question make sense before the answer, does a
   wrong answer's line teach. Fix `khel.json` and `world-plan.json`, run the check again, and write `review.md`: each
   fault you saw, the picture it was in, and what you changed.
