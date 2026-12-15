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
A". BIE's game was better for revision; the demo was better in some ways. Keep both (Navin did not want a cap on the
game's length or the book's names forced on the chips: 10:21):

11. **Every exam point is asked, not only shown.** Each step's product gets a question ("water is split: what else
    comes out?") and each "where" fact gets one ("where is ATP made: CF₁ or CF₀?"); a book card alone is not retrieval.
    Ask the classic exam groupings as one question (the three causes of the proton gradient), and cover the heading's
    sub-headings (a round-3 or challenge question for a side topic such as cyclic flow).
12. **A reason on every wrong answer.** Each wrong option, thing, place and pad says why it is wrong, in its own
    words; never one shared "try again" (BIE's check refuses wrong options that share one line). Hints climb: a hint
    is not the wrong answer's line said again (BIE's check refuses a hint that is the question, or a wrong answer's
    line, said again).
13. **A success line keeps the fact and its reason.** After a right step the character says what just happened and
    why, in its own lively voice: "Its H⁺ came from the stroma, so the stroma has fewer H⁺ now." Never only a cheer
    ("Well done!", "Second jump!"); no length squeeze beyond rule 10's bubble. Navin, 13 December 2026: "gyan ka
    hona, reasoning ka hona to achhi baat hai".
14. **A what-if answer says the true degree.** "ATP will go down" for a small leak, not "no ATP"; say "none" only
    where the science says none.
15. **The science is told the book's way.** Where the book gives a model, use it, even when a simpler story is
    tempting: in 11.6 the electrons PS I sends on are replaced by electrons from PS II (the book: "The electrons needed
    to replace those removed from photosystem I are provided by photosystem II"), so no line says PS I lifts "the same
    electrons" again; the gradient's breakdown causes "a conformational change in the CF₁ particle"; and the game's
    target is never said or shown as the cell's ratio (rule 8).
16. **The book card comes after the answer.** Ask first; the book's sentence for a step is shown once the learner has
    answered, as its proof. A book card said just before the question it answers gives the answer away.

For a heading like 11.6 or 11.7, rule 11 means at least these are asked: each step's products (water split: O₂, H⁺ and
electrons), where each thing happens (ATP at CF₁, not CF₀; which side H⁺ collect on), the numbers the exam asks (680 and
700 nm), the look-alikes learners mix up (NAD⁺ beside NADP⁺ as a decoy), the classic groupings (the three causes of the
proton gradient, as one question), the heading's named schemes and definitions (the Z scheme's order, what
photophosphorylation means) and its side topics (cyclic and non-cyclic flow).

## What the second AI review of kh2 and kh3 taught (13 December 2026)

A different model reviewed BIE's games of 11.7.2 (kh2) and 11.6 (kh3, blind beside kh1). The rules above worked (kh3
asked about 16 of 11.6's 20 exam points to kh1's 9), but some questions asked nothing. Navin chose (card, 13 December
2026): "Jawab na batana", "Challenge sikhaya hua hi", and for length "Sirf bekaar sawaal hatao" (no cap):

17. **A question never hands over its answer.** The stem does not name the right place or thing ("PS I needs its own
    light. Drag the sunlight to it." asks nothing: "The tired electrons are here. Which photosystem needs light now?");
    the right option does not repeat the stem's words when no wrong option does ("3 ATP, only 2 NADPH: which flow makes
    up the extra ATP?" with "Cyclic: ATP, but no NADPH"); a hint points the way (a cause, a count, a picture from life)
    and never says the answer, even in other words ("Hint: a patch closes a hole", "it is numbered II", "a cycle ends
    where it began"). The shown example (`demo`) is where the answer is given. BIE's check refuses a stem or hint that
    names the right place or thing and no wrong one, or says the right option's own words.
18. **Ask what the child must recall, not what the game just said.** A question right after a line, card or judge
    that states its answer is an echo ("Why did the cycle stop?" right after "no RuBP is left to hold CO₂"); after a
    what-if, ask a new step of the reasoning or move on (BIE's check refuses an echo). A question that only moves a
    named thing onto a named place, or repeats another, is cut: this is how a game stays as long as it needs and no
    longer.
19. **The challenge asks only what the play taught.** Every pick's answer was said in the play (a what-if is reasoned,
    so it may be new); every book blank is a card the child saw in the play, with one word gone; every item has three
    options at least, each a mistake a learner really makes ("lumen / stroma / thylakoid membrane", never "unstable"
    for "a stable ____ intermediate"). A word from another heading ("ketose", "intermembrane space") is first taught
    in the play or left out. BIE's check refuses each of these.
20. **One line never contradicts another.** Read the game through once as the child hears it: "RuBP joins CO₂ easily"
    and "alone I join CO₂ far too slowly" cannot both be said (one of them is wrong, and rule 15 holds for each).
21. **No one names the book.** A character never says "the book says", "the book calls", "NCERT" or "kitaab" (Navin,
    13 December 2026: "Never mention book name when explaining something"); it says the thing in its own words, which
    come out of its mouth word by word on the screen, the key words in their own colours. BIE's check refuses it.
22. **The mechanisms are BIE's choice.** Write each question's shape and answers; BIE's code plays a drag of a thing as
    a sling, a launcher or a conveyor (a choose question whose options are things' labels, with a place as its
    `focus`, too), a why question as a debate or true-or-false, a basket as a catch (a balance when `need_n` gives
    counts), a gate with a `from` as a railway switch, the later rounds in the dark or against a clock, the challenge
    as a boss fight or a fast round, a different one in each round (Navin: "even with limited effects and mechanism we can design games in
    different possible combinations"). Your time goes on what to ask; write `en` only, BIE's language step writes the
    Hinglish and the voice.
    Navin, 14 December 2026 ("mechanism ke questions abhi bhi bahut kam hai"): BIE now plays a question plain only
    where no mechanism fits. So write a choose or tick question's options as things or molecules where the answer is
    one (a molecule's name as the kit or the script writes it: "HCO₃⁻", "OAA", "Malic acid"), and statements where it
    is a statement; give every wrong option its own reason, as always, for a debate, a true-or-false row or a decoy.
23. **A reaction is shown with its formulas.** Where the world makes a molecule from others (a join or a split the
    heading teaches), give the act its `eq` (form.md); BIE balances it with the kit's formulas and shows a molecule's
    formula after its name the first time a character says it, so never write formulas into the lines yourself.
24. **Every way teaches what it shows** (Navin, 14 December 2026: "increase the playness engageness interactive
    learning experience ... boring bhi na feel ho ... completely put the concept in his mind"). Where the heading has
    them, give the world its walls, a debate its `proof`, a false statement its `fix`, a scale what it `makes` and a
    predict its `try` (form.md). BIE adds the rest by itself: a hand that shows each new way once, a caught molecule's
    formula and carbons, a wrong track's lost rider, a wrong shot's thud, the challenge's order on a factory line, and
    the questions a learner got wrong asked again in the challenge.
25. **Your own facts are welcome; mark them** (Navin, 14 December 2026, after reading what the 11.8 game added: "sach
    mein B mein soch samajh ke bahut achhi achhi cheejen judi hai ... concept ke base par examples soche ja rahe hai";
    "game jaise sochta hai ab waise bnta rahe, game se nikli baatein bhi script mein add ho jaayein"). Keep thinking
    on the concept for a wrong answer's reason, a hint's example or a success line's why ("wheat is a cool-season
    crop", "soda water fizzes: CO₂ in water becomes an ion with a minus charge"). Give every line whose fact, example
    or number is not in lines.md or book.md `"naya": true` (form.md). BIE's code registers check each such line (a
    known book error, a dated fact, a misconception, a wrong term or unit) and write them to NAYA.md for the heading's
    script record and its notes. A question's wording, an instruction or a feeling is not naya; a book line never is.
26. **The words never pick the answer** (GPT-6.3 Astra's review for Navin, 15 December 2026). When the question says
    a term of the game (PEP) and the right option repeats it ("PEP carboxylase"), a wrong option says it too ("PEP
    itself"), or the question asks without it; otherwise a learner picks the right option from the words alone.
    BIE's code refuses a question whose term only the right options repeat.
