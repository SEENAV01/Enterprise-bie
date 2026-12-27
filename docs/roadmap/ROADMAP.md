# BIE Roadmap

Living plan from 19 October 2026. The why is in `docs/vision/VISION_SPEC.md`; the current task is in
`docs/roadmap/STATUS.md`.

Task numbers from 037 onward follow this roadmap. ChatGPT's earlier proposal for Tasks 037–060 is retired;
its mapping onto these phases is kept in the Vision Spec. Durations are estimates and are re-estimated at every
gate.


## Locked on 27 December 2026 (Navin, 12:32): capabilities before production

His words: "I approve the new chapter-wise pre-production approach and both of your conditions (one subject/chapter at a time + 1–2 small
test slices only for validation). However, modify the sequence by REMOVING full-chapter production (Step 4) from the main plan."

**Core goal.** "Before producing full-length Films, Revision Games, or Interactive Living Book Notes, our primary objective is to build BIE's
core capabilities, built-in system intelligence, and reusable code libraries. Execution must become deterministic and precise first, so that
scaling BIE across all subjects becomes fast and first-time-right."

1. **Close current open work.** Wording fixes for all four scripts (2.1 to 2.4); the two remaining test films (2.2d, 2.2f), verifying the open
   fixes (word-level audio sync, script-patch film reuse, deterministic visual spec pass/fail). "Hard Stop: Immediately pause all further full
   film generation after 2.2d and 2.2f."
2. **Complete pre-production prep, Physics Chapter 2,** across all three outputs, films, revision games and Living Book notes: science
   verification, motion and concept models, line-by-line visual and interaction specs, structured blueprints.
3. **Capability gap audit and reusable system building (primary focus).** From step 2 a complete capability and gap list (automating science
   checks and eliminating guesswork included), split into (a) what Claude builds and (b) what goes to Astra; every fix a reusable code
   library, a deterministic template or rule, or system-level intelligence, "not one-off manual patches".
4. **Conditional validation gate.** "Do NOT produce continuous/full Chapter 2 films, games, or notes." Only 1–2 targeted test slices, to verify
   that what step 3 built works on the first attempt.
5. **Multi-subject capability loop.** Once Physics Chapter 2 passes step 3 and the gate: steps 2, 3 and the gate on one pilot chapter per
   next subject, until the system is standardized and ready for all subjects.

**Guardrails.** No bulk or full-chapter rendering or production without his explicit approval. Every bug or gap discovered becomes a reusable
code module, rule or library upgrade. The scope stays Physics Chapter 2 until step 3 and the gate are signed off.

This replaces the order of 24 December (each heading taken end to end, films included) where they differ; the vision and the features do not
change.

## How every task runs

1. **Task card** — a short Hinglish card for Navin: what will be built, what he will see, how we know it is done.
2. **Navin says "haan"** (or asks for a change).
3. **Build** — branch `task0NN-<slug>` from current `main`; code and tests run on Linux in the cloud workspace.
4. **Show the output** — the real thing (a script, a video, a game, a report), not only test counts.
5. **PR → CI → merge** — Claude merges once every check is green (Navin approved this on 19 October 2026).
6. **Update `docs/roadmap/STATUS.md`** and show the next task card.

## Agreed on 23 December 2026 · Raasta 2, the working order (binding)

Navin, 23 December 2026, 19:08 to 23:09, in his words: "pehale hume chahiye kya wo bana lein (keval ek video tak nhi ...)
phir waisa hi bnane ki time aur cost kam krne ki koshish"; "11th aur 13th chaoter par ise run karein"; "aise hi phir
physics ki pehale har alag laag unit ki kuchh heading ... phir poore chapter par"; then (23:09) **"Raasta 2 approved hai.
Raasta 1 ko detailed master task register ke roop mein preserve rakhna, taaki koi purana kaam chhoote nahi."** Raasta 1
is the kaam register (`docs/roadmap/KAAM_REGISTER.md`, Part 2, every step in one order); Raasta 2 is the order the work
is done in, and each step of the register says its place in it. It keeps the goal and the tracks of 21 December and
changes their order: one unseen heading decides, a whole chapter comes before production, each other subject goes through
the same circle, and the books and courses work goes with each subject.

| Stage | Steps (register ids) | Done when |
|---|---|---|
| B0 Foundation | 3.5, 4.1, the three sets, L.18, 2.2 | each run's tokens, minutes and share of the week in one table; the sets written down; one model file whose ids film, game, notes and tutor read |
| B1a Biology: faults by kind, and the checks | 1.1–1.10, 1.15, 4.4–4.7, 3.4, 1.11, 2.13, 1.13 | 12.6's large fault kinds down, no new alarm on the golden films, the films made again once and seen by Navin |
| B1b Biology: every capability on 12.4.2, made by BIE | 2.1, 2.10, 2.14, 4.3, 6.7, 4.2, 2.3, 2.11, 2.4–2.6, 2.17, 2.18, 2.7, 2.8, 2.16 | each part made by BIE's own job and passed by Navin |
| B1c The gate | 1.12 | one unseen heading, one run: no blocking fault and his verdict; then the card to start production |
| B2 Cheaper and faster, quality locked | 3.1, 3.7, 3.2, 3.3, 2.15, A.7, A.1, 1.16, A.3 | a heading inside the goal's budget, or the lowest measured with its reason; the regression set as before |
| B3 Whole chapters: 11, then 13 | 3.6, A.4, 8.6, 6.1, 6.6, 6.8, 6.3, A.2 | both made whole; time, tokens and his review time measured |
| B4 Biology production | 9.3, A.6, L.22, 9.2, 8.1, 8.5, 8.3 | opens on his card any time after B1c |
| V Each other subject, one after another | 6.2, 6.5, 7.1–7.4, 6.4, 8.2, 8.4 | headings of each unit, its unseen heading, cheaper, then two whole chapters, with its books, courses and saancha-kit |

His seven adjustments (23:09), and how each is kept:

1. "BIE khud banaye (2.9) ko sirf B1 ke end mein mat rakhna. Har capability banate waqt dhyaan rahe ki woh reusable ho":
   a capability is built as BIE's own stage, schema and check from its first version; Claude's hand-made namuna only where
   the look must be agreed first. 2.9 is what every step of B1b ends with, not a step after them.
2. "Time, tokens aur resource consumption ka measurement (3.5) shuruaat se chalu rakhna": `tools/naap.py`, from B0.
3. "Abhyas, regression aur completely unseen testing alag rakhna. Har change par poora expensive test dobara mat chalana.
   Pehle affected checks chalao ... Unseen set ko baar-baar development mein istemal mat karna": the sets are in
   `bie/brain/teen_set.json`. A change first runs the checks it touches on the saved films, by code, at no cost
   (`tools/film_again.py`); a full run comes only at a stage's end; an unseen heading is run once, then it moves to the
   regression set and is never called unseen again.
4. "Scientific aur conceptual verification ki reusable capability Biology se hi zaroorat ke anusaar develop karte rehna
   ... Abhi saare subjects ki library banane mat baith jaana": 4.2, 4.3, 4.7 and Biology's part of 6.7 in B1; each other
   subject adds its own part when its turn comes.
5. "Shared scientific model aur common IDs ki foundation film, game, Living Book aur tutor ke development ke saath
   shuruaat se rakhna": L.18 and 2.2 in B0, before 2.3 to 2.6.
6. "Production-ready capabilities milte hi production shuru karne ka option khula rakhna. Advanced research aur optional
   features ki wajah se production ko anavashyak mat rokna": the production card comes right after B1c; the L steps never
   hold a stage.
7. "Kisi bhi testing ya improvement ke endless cycle mein mat phansna. Har stage ka clear completion point rakhna. Agar
   koi problem baar-baar aa rahi hai toh uska root cause aur agla practical decision bataana": the "Done when" column; a
   fault kind still there after two rounds of fixing stops being patched, and its root cause and the next practical
   decision go to Navin in the report.

The features agreed so far (Andar jao, the why-how layer, turn and isolate, his voice, predict then run, change a
condition, wrong ideas found and answered, the Campbell-level Living Book, tap to ask, the film stopping for a doubt, the
doubt register, teach-back, question bank, languages, every device, one button) have their steps; seven that had none
were added on 23 December (another subject's part opened in place, the tree of next questions, spaced revision, asking by
voice, the tutor without internet, never telling how BIE works, the concept map). Astra goes on with independent research;
implementation in this repository is Claude's.

## Agreed on 21 December 2026 · The goal, and all work in three tracks (binding)

Navin, 21 December 2026, 10:08 and his card answer (his words): "Kaam bahut faila ho gaya hai proper organise karna
padega"; "Kitabon aur courses wale kaam ko maksad, yeh naye features reaserch ke adhaar par aur fast and cost effective
banane ke liye karna hoga"; then: "kitab courses existing technology apni super intelligence ke base par research ho ya
invention experiment innovation tools libraries jodna ya banana ho wo in features ko best bnane ke liye sath hi hmara
bottle neck time aur cost jitna kam kar sakein rakhna hoga. Maksad yaani gaol - end to end quality content produxtion
with a feature rich experience nobody can give with wo pdhane ka tareeka jo khi aur na mile lekin wohi 11th ki yeh
biology book ko reference manke is kength ki books sab kuchh hone mein weekly limit ke token - maximum 50 percent best if
can reduce to 30 percent of current plan and ek single setup jo ab hmare paas hai. Usse max - 72 ghante yaani 3 din best
if 2 days tak la paaye on this current setup."

- **The goal.** A book the length of NCERT Class 11 Biology, made end to end (script, film, game, Living Book notes and
  the rest) at his quality, with a feature-rich experience and a way of teaching found nowhere else: at most 50 % of the
  week's token limit (best 30 %) and at most 72 hours (best 48), on today's single setup (one VM, the VM Claude, Codex).
  This sharpens the goal of 18 December.
- **What every piece of work is for.** Books, courses, existing technology, research, invention, experiments,
  innovation, tools and libraries are used to make these features the best and to cut the two bottlenecks, time and
  cost. Nothing is a front of its own.
- **Three tracks** (Claude's organisation, his answer above):
  1. **Production never stops.** Now 12.6 end to end (script, film, game, notes, one combined review, real time
     measured), then chapter by chapter.
  2. **The saancha-kit, the new features and the speed together.** A saancha is one verified scientific model made by
     code that film, game, Living Book notes and the tutor (levels 1 and 2) all use: the learner turns it where a 3D
     model exists, goes inside it at the moment he taps (Andar jao, R1), changes a condition, predicts and runs the
     experiment (R4 to R6), one model for all (R3). Films and games then come from code, with AI only for the chhaya and
     a few pictures, so the same work cuts time and tokens; one saancha serves many chapters (the membrane, its carriers
     and ATP synthase in Chapters 11 and 12). The first is 12.4.2 (the ETS and ATP: Claude's choice, his card question
     left open). This replaces "the saancha-kit after the books and the courses" of 10 December.
  3. **Verification beside them, never a long project of its own.** Every mistake production finds becomes a check (as
     PRs #523 and #526 did), and every saancha's rules are checked against the book and the science before code may
     answer from them: code is right only when its rules are (Astra, 21 December). Reading any written sentence for its
     truth stays Astra's research until it is proven; tutor level 3 (new reasoning, paid AI) waits for a measured cost
     and his decision.
- **Astra** researches, experiments and reviews on its own and changes nothing in the repository; Claude brings into BIE
  what is proven, at the stage it helps.
- **Andar jao on his phone:** his "haan" (21 December): the demo runs for him on the phone browser. It becomes a BIE
  capability only when BIE makes it, in the first saancha.

### Navin, 21 December 2026, 10:37 to 11:21 · One path: passed namune first (binding)

His words (10:37): "Dusra option yeh ho sakta hai ek baar har cheej try kar lein ... script mein uske sath fir film mein
phir game mein notes mein aawaj mein tutor wale kaam mein astra ki research mein usko ek do passed namuno tak bna lein
taaki pta rahe ki ab jo karna hai wo kya karne ke liye karna hai"; (11:19) "Kitab aur courses wala kaam waise hi rahega
... saancha kit ka kaam bhi balki passed demos se outputs se yeh pata lagega krna kya hai inme ... 2 2 chaoters par kaam
karna sirf isiliye hai ki reserach kitab courses invention experiment saancha kit tools libraries banana jodna kis disha
mein karna hai ... vlear ho"; (11:21) "Ab haan bolun tumhe kaam karne ke liye kaam par lago".

1. **Namune:** one or two passed namune of every part of a book's making, on one heading (12.4.2, the ETS and ATP):
   the script with every field the later parts need; one model of the heading (membrane, carriers, H⁺, O₂, ATP synthase)
   whose rules are checked; the film from it with Andar jao and his voice; the game with conditions and experiments; the
   Living Book notes; the tutor (levels 1-2) in film, game and notes; more languages; the exam pattern and question
   bank. Each is first Claude's namuna (labelled a demo), passed by him, then made by BIE itself.
2. **The books and courses work and the saancha-kit** as agreed before; the passed namune show what they must do.
3. **Two chapters of each other subject**, only to make clear the direction of research, books, courses, invention,
   experiments, the saancha-kit, tools and libraries for that subject.
4. **Production.**

Astra researches on its own throughout. Production work on hand (12.6 end to end) is finished first.

## Agreed on 17 December 2026 · Navin's consolidated decisions (binding)

Navin, 17 December 2026, 05:23, after reviewing the list of his pending decisions with GPT-6.3 Astra: "BIE —
consolidated founder decisions, research, innovation and execution direction". Approved decisions, working capabilities,
benchmarks and rules stand unless changed here. The message came in two parts: sections 1 to 12 at 05:23 (cut inside section 12),
the rest of section 12 and sections 13 to 16 at 06:33, ending "Proceed accordingly."

1. **The vision.** BIE becomes an independent, intelligent educational production system: it understands books and
   subjects deeply, reasons about knowledge, finds prerequisites, researches beyond the textbook where needed, and makes
   exceptional content by itself: book and subject understanding, knowledge and prerequisite graphs, mathematical and
   scientific reasoning, teacher-quality lesson plans, explanatory scripts, visually exceptional films, interactive games,
   independent Living Books, assessment and active recall, scientific simulations, a context-aware tutor, reusable
   knowledge and assets, and in the end one-button course production. The whole intelligence pipeline is kept.
2. **Lakshya Suchi.** All 23 suggestions accepted (16 December numbering), with his refinements (doc "BIE Lakshya Suchi",
   17 December): quality first and AI review reduced only where code is shown to be as reliable or more; the seventh
   level's criteria; the 56 % recorded as computed visual saliency, real learners' attention unverified; meaningful silent
   movement allowed in the research idea; film rule E8 stays for BIE films until a demo proves silent movement, then the rule may change (Navin's card, 17 December: "Pehle aazmao, phir niyam badlo"); PS II recorded as the
   first hand-made scientific model prototype, osmosis kept as a later independent reuse test; the consistency research
   widened (scientific state, visual state, narration, equations, counters, movements, learner actions, simulation rules);
   the Unseen Chapter Challenge kept independent, after a full rehearsal on known material, with its criteria fixed
   first, first-attempt results kept for ever, and material later used for development never again called unseen; not
   started. Twelve goals stay; other directions go to the research register.
3. **Seven maturity levels** in `CLAUDE.md` (Implemented, Integrated, Technically verified, Scientifically or
   subject-matter verified, Founder accepted, Learner validated, Production proven), compatible with old records; nothing
   promoted without evidence; a hand-made demo is never a BIE capability.
4. **Benchmarks.** Film b6c of 11.6.3d is locked as a regression benchmark; improvements are made separately and compared
   with it. Other approved films, games, Living Books and benchmarks are kept the same way.
5. **PS II (Computer Graphics).** Option B, then A: the architecture is approved; a focused demo v2 first, fixing the
   eight findings of Astra's run (after reproducing them): a pause that stops the science too, state kept and restored,
   modes isolated, stale timers cancelled, reset, portrait and landscape layouts, labels, counters that follow the
   science (the calcium-depleted case checked against the literature; DCMU's electron held at QA kept), and a page that
   fails gracefully without WebGL. Each claim marked as established structure, interpretation, simplification or
   uncertain; the why and how of water oxidation (light, P680, TyrZ, the Mn₄CaO₅ cluster) at the learner's depth. After
   the prototype is verified, its reusable graphics capabilities join BIE in the roadmap's order. The full live tutor is
   not built now; a real-device test and his acceptance are still to come.
6. **The future intelligent player (Koncepto).** One verified scientific model will serve film, exploration, game,
   Living Book, tutor, assessment, revision and a teacher's classroom screen. Kept as foundations: persistent object
   identities, links to source and concepts, object properties and interactions, scientific state, action permissions,
   exact state restoration, camera and interaction controls, cross-subject links, tap-to-ask, voice-driven exploration,
   question graphs, adaptive depth, misconception detection, teach-back, concepts inside concepts and a return to the
   original context. The tutor chooses among verified actions and explanations; tested models and validated rules govern
   the science. Phone first, adaptable to tablet, laptop, TV and classroom; rendering by capability (high-quality 3D,
   light 3D, interactive 2.5D, an educational 2D fallback) is to be investigated. Directions only; the scope of today's
   work does not grow.
7. **A permanent research and invention programme** (`CLAUDE.md`, "Research and invention, always"): application,
   innovation and invention for each course, knowledge beyond the courses, sources and licences checked, a prior-work
   review before calling anything an invention.
8. **The research register** is the existing `SEEKH_LOG.md`, with an 18-field record for important experiments,
   proportional to their importance, failures kept, no duplicate documents.
9. **Research directions R1–R8**, in the register: continuous multi-scale exploration; educational mutation testing;
   reusable scientific process models; parallel scientific worlds; the cause of every movement; the student as
   scientist; scientific self-challenge; comparative teaching intelligence. Directions, not tasks to do at once.
10. **Course directions** for Visual Communication Design, Deep Learning for Computer Vision (the 62 % CLIP experiment
    kept as evidence), Geometric Algorithms and Computer Graphics, in the register; working experiments and measured
    results first.
11. **Data bank.** One private copy of the index (327 runs, about 1.5 MB) on the existing VM: index only, restricted
    access, no media moved, no credentials, no new privileges, no paid resource; integrity, count and permissions
    checked. The bank grows over time to keep sources and permissions, interpretations, graphs, reasoning, solutions,
    pedagogy, plans, scripts, scene plans, animations, models, games, Living Books, assessments, code, approved and
    rejected outputs with reasons, his feedback, before-and-after corrections, model, prompt and code versions, checks,
    time and cost, experiments and failed approaches, with the links between a task, its failures, corrections, checks and
    the accepted result, and permitted originals kept retrievable.
    **Backups (Navin's card, 17 December 2026, 09:15 and after):** the VM keeps the working copy; an encrypted,
    versioned backup goes to a separate private GitHub repository he owns (`bie-vault`), approved for the encrypted
    index and manifest only. The master key is made and kept by him alone (never with an AI agent, in GitHub Secrets, in
    logs or on the VM); the VM holds only his public lock and a deploy key that reaches that repository alone, kept by a
    separate user (`bievault`, set up once by him with `bie-vault-setup` from a pinned, hash-checked commit) that BIE's
    own jobs cannot read; they may only ask it to back up or verify. His review of 10:04 (verified hand-over, complete
    versus partial verification, an offline tool with a published SHA-256 and a strict CSP, a key-file recovery test, a
    trust record and offline copies against substitution and rollback) is met in the vault file before he makes his key. Versions
    are only added, never replaced or deleted; every place is verified against the machine's ledger; a restore test and
    a hand-over to a new machine's own lock run in his browser. GitHub is not BIE's permanent storage: the backup tool's
    places are configurable (git, folder; Google Drive, S3-compatible storage, another VM or BIE's own machines later),
    several at once, with no change to BIE's intelligence or production. No paid service, nothing destructive.
12. **Training (B6 updated).** Navin consulted his lawyer and was advised that training is permissible within the scope
    they discussed. Approved: training-oriented organisation, collection and dataset preparation within that scope and
    the existing resources; training eligibility recorded separately per source and content category; material whose
    permission is not confirmed stays excluded; source, knowledge, teaching, visual, scientific, correction, preference
    and research collections kept apart from training, validation and independent evaluation datasets, with no
    information leaking between training and independent evaluation. Which sources the lawyer's scope covers is to come
    from Navin; until then every source is "not confirmed". **Navin's card (17 December, about 04:40): his own material
    (verdicts, golden namune, his rules and notes), BIE's outputs, the AI-written parts (with the AI companies' own terms
    named on the card) and the NCERT book's parts are within the scope: training-eligible, confirmed.** Eligibility,
    verified quality and actual permission to train stay three separate things (his review note of 09:15): only
    verified material goes into a training set, and actual training stays a later decision. Before the first set is
    built, the exact-file leakage check grows to source, chapter, related-run and near-duplicate checks (register,
    "Independent review observations"). Kept as a direction: specialised BIE intelligence for book
    understanding, knowledge extraction, reasoning, mathematics, pedagogy, visual direction, scientific representation,
    code generation, educational quality verification and Koncepto tutoring, by whatever fits each (retrieval, existing
    models, fine-tuning, specialised models, deterministic engines); not every capability needs its own trained model.
    Verified training examples are to be studied through failure analysis, independent corrections, counterexamples and
    comparative evaluations; nothing generated and unverified is trained on automatically. Actual training jobs, paid
    GPUs, new infrastructure, deployment and student data collection are separate later decisions.
13. **Security and intellectual property (B8).** The repository stays public for now. A read-only inventory of what is
    publicly exposed (proprietary educational outputs, benchmark material, production records, evaluation data, internal
    methods, future training material, sensitive project assets), the `blindtest-results` branch included, with the
    practical risks and the private-storage options. No visibility change, deletion, history rewrite or migration of
    original assets without his separate approval; the security and licence rules stand. **Inventory done (17
    December, read-only):** main 25,648 files (code, methods, skills, benchmarks, the 62 khakas with NCERT quotes),
    `blindtest-results` 327 runs and 4.99 GB (85 film MP4s, 367 players, games and Living Books, 5,186 pictures, 1,059
    voices, 649 scripts and reports), `codex-jobs` 608 files (jobs, prompts, plans), 491 branches; no real key in main,
    the jobs' texts or 525 run logs and summaries; no student data. Risks told to Navin: copying, AI crawlers (so
    evaluation material in the public repo would stop being unseen), NCERT text republished, deletion not undoing
    history; going private would exceed the free CI minutes (at least 38,770 minutes in the last 30 days). **Navin's
    card: option 1, new sensitive material (evaluation and Unseen sets, training datasets, student data, his recordings)
    only in private storage, never in the public repo;** his questions on a rented VM's safety, his own access and a
    future VM or Claude plan reading the bank were answered (a private page for him; a locked backup off the VM with a
    restore job), the backup's place to be his decision.
14. **Deferred until their stage:** B2 (final founder wording and priorities), B4 (more infrastructure and
    subscriptions), B5 (voice engine), B7 (real student experiments), B9 (starting the Unseen Chapter Challenge), B10
    (future AI work distribution), B11 (the final Living Book redesign), B12 (live tutor budget and timing), B13
    (business and marketing), B14 (another image model). B6 is as in point 12.
15. **Execution priority.** After recording, back to implementation and experiment on the agreed roadmap: (1) the
    remaining existing course commitments; (2) PS II's verified problems reproduced and corrected; (3) reusable Computer
    Graphics capabilities shown; (4) educational mutation testing and scientific self-challenge on suitable existing
    development material; (5) reusable templates and production engines as in the roadmap; (6) integrated end-to-end
    production on known development material; (7) the protected Unseen Chapter Challenge at its approved stage; (8)
    improvement measured and shown bottlenecks removed. Research ideas do not interrupt production without need; the
    roadmap is not redesigned again without new evidence; what works is kept while weak areas improve.
16. **Autonomy and reporting** (`CLAUDE.md`, "Reports and disagreements"): routine technical decisions within the
    authorised scope stay Claude's; educational quality acceptance, strategic direction, material spending, licence
    uncertainty, security- and privacy-sensitive changes and other consequential changes are his. When Astra and Claude
    disagree, the evidence is weighed, experiments run and the difference explained; neither AI is followed
    automatically. Reports in seven plain parts; related decisions put together; no needless documents or repeated
    planning.

### Navin, 17 December 2026, 10:04 · PS II verdict, the next graphics capability, disaster recovery (binding)

- **PS II v2: conceptual and architectural approval.** One reusable scientific model serving the film, interactive
  exploration, games, Living Books and the future tutor is approved as a long-term BIE capability. Final educational,
  visual, device-performance and production acceptance is still pending. Astra's four new findings are fixed and kept
  as regression checks (v2.1; `SEEKH_LOG.md`, PS II record).
- **Next graphics capability (priority 3), small and complete:** identify an object inside an educational scene, enter
  its inner structure, keep the scientific and visual context, explore its parts, explain a process, return to the same
  educational moment, and reuse the same mechanism on a second suitable object, not built for PS II or Biology alone.
  Do not build the whole Koncepto player, a live tutor or a full virtual laboratory now; keep the interfaces. A Claude
  demonstration stays apart from BIE output.
- **Disaster recovery, a future requirement:** the index backup is one part. Later planning covers source code and
  algorithms, research records, approved and rejected outputs, training datasets, model weights, founder verdicts,
  original assets, voice recordings, configuration and recovery documents. Not built now; storage kept portable and
  reversible.
- **Continuity:** the vault setup, his Android test and other pending founder decisions never block independent
  engineering. Reports separate completed work, new improvements, verified results, limits, blockers, decisions and
  the next experiment.

**Navin, 17 December 2026, 12:15 (after Astra's third review; binding, same scope).**
- PS II v2.1: the engineering direction approved; Astra's three new findings fixed as regression checks (v2.2: a
  story step carries the experiment on or says it is a separate one; the tutor reopened from the film shows no earlier
  answer; water oxidation told in its stages, with the unsettled parts apart). The learning goes into the reusable
  capability; final educational, device and production acceptance pending.
- Vault: every mandatory structure (CHECK, MANIFEST, meta.json, records, offline copy, trust record) is checked
  whole; missing, null, malformed or mistyped fails. The separate `bievault` user is approved in principle; before
  the permanent VM setup, Claude explains the exact command and the real permission boundaries.
- The second object for "andar jao" stays the hydrogen atom; an electric motor is a later independent example. The
  frozen-checker mutation test continues with independently built, unseen errors (detection rate, false alarms,
  generalisation, later safe automatic repair).
- **Future research (recorded, not built now):** interactive forward and reverse experiments on the same verified
  model. Forward: the learner picks energy levels, predicts and works out the emitted wavelength, then sees the
  spectrum. Reverse: from observed lines, the learner infers the transitions. Energy-level pictures are kept apart from
  literal electron paths. Its stage: when the shared model drives games and the Living Book (the game in every
  subject's view, below).

### Navin, 17 December 2026, 17:26 · Batch 3 and the independent review (binding)

- Freeze the scientific checker and run Batch 3 before looking at its cases. Keep the first results permanently, and
  keep the batch private and out of training. Report the detection rate, false alarms, strict paired accuracy, misses
  and limits.
- After the first measurement: reproduce the further Andar Jao and vault findings, and fix the confirmed ones with
  reusable rules and regression tests. Permanent vault setup stays pending until those are resolved and the final setup
  instructions are reviewed.
- Research direction: connect each claim to its object, quantity, unit, relationship, cause, direction, event and
  scientific state. Explore mathematical verification, structured knowledge, reasoning, papers and independent
  verification. No hardcoded test examples. No more polishing of standalone demos. Keep the engineering sequence
  towards BIE making interactive educational objects through its own pipeline.
- Navin's card (17 December): private batches are never sent to any AI model. An independent AI verifier is tried only
  on Claude's own and BIE's public sentences; private batches get code checks only.

### Navin, 18 December 2026, 18:31 · When a course is complete, and true lines checked for wrong ideas (binding)

His card on Claude's reconciliation of the courses with the saancha-kit: "Chaar hisse wali kasauti". Then, at 18:31:
"Both Option 1 decisions are approved."

- **A course is complete for 2c** when four things hold:
  - (a) its lecture list is checked against NPTEL's own page, and it is read deeply;
  - (b) its Application, Innovation and Invention questions are answered in the research register;
  - (c) every opportunity that can be tested today has at least one measured experiment, kept whether it succeeded or
    failed;
  - (d) every other opportunity is parked with its reason and its trigger.

  2c is complete when every course meets (a) to (d). The saancha-kit then starts with 2d, as agreed on 10 December.
  Parked implementation is done at its own stage and does not hold the saancha-kit back. No course is dropped, and
  neither the sequence nor the scope changes.
- **His clarification (18:31):**
  - "Every successful, sufficiently verified experiment that can improve BIE today using existing approved resources
    should also be integrated into BIE where appropriate, with tests and measurable evidence. Do not stop at
    demonstrations, research notes or experiments alone."
  - "Deferred implementation must have an explicit reason and a future activation trigger."
  - "Preserve advanced research, innovation and invention beyond the courses."
- **Chemiosmosis:** "let BIE's writer clarify the distinction from ordinary water osmosis and explain the proton
  movement, its direction and its connection with ATP synthesis at the appropriate learner level". This is job `fx12`.
- **A general teaching principle:** "scientifically accurate statements should also be checked for potential learner
  misconceptions" (NIYAM S-17).
- "Continue the existing engineering sequence."

## Navin, 14 December 2026 (21:50, 22:00) · The game in every subject's view (his direction; a plan to follow)

After the 11.8 game passed ("Is game ke liye jo ab ban chuke hai 10 out of 10 marks"), his words: the books' work covers
other subjects, so "game ko bhi apne najariye mein shamil rakhna including scripts living book and films for the
subjects"; another subject "may get need more or different type of game and gameplay mechanisms"; for physics,
economics or history "we will have more world like setup with characters in it and it may a story type game mechanism,
it can be 3d (but rendering mein time na lage) ya phir bahut hi behatar dhang se interactive way 2d".
- **The script is the root.** It holds a heading's everything: from zero, prerequisites, reasoning and logic, extra
  gyan, applications in the real world, the reasons and the words explained; it stays bound to the book's concepts and
  lays the foundation for advanced study. The living book notes are extra gyan's best home.
- **The game revises from every angle without a question for every fact:** where the child picks C₄ plants' features,
  the bubbles carry the script's chain (they tolerate heat → why: no photorespiration → what photorespiration is → how
  PEPcase keeps it away); a separate question or mechanism only where the extra gyan needs one.
- **Each subject's own world and ways**, built with that subject's first scripts and films (half B): characters and
  story where the subject is people, choices and their results; a game runs live in the browser, so 3D adds no render
  wait (it must stay light enough for a phone); the shared ways (true-or-false, debate, scale) carry over.
- **Decided (his, 14 December 2026).** Shown what the 11.8 game had added beyond its script and book (formulas and
  reactions he had asked for; nine small facts and examples in its hints and wrong-answer reasons, all right), he
  found them good thinking (22:21: "game jaise ban raha hai waise hi bnega to hi shi rahega"): the game keeps making
  its own reasons and examples. The order is **script → film → game → notes** (22:43: notes last), so the game's new
  facts reach the living notes; they are also written into the heading's script record, for a later version of the
  heading (22:52). They are checked by BIE's code only, which takes seconds; no AI time is added for them (23:3x: "I
  cannot afford 40-50 minute for just jaanch purpose on a single game"), and the game stage's AI review is to be
  removed once code catches what it catches. Until then it stays (15 December 2026, 06:02, told that the review was 7.3
  of 11.8's 48 minutes and the plan 27.2: "abhi game mein ai ka jaanch rehne dete hai jab tak ki hum code ko fully is
  layak nhi bana dete"; games so far cover a few headings of one chapter). The "naya" mark is the maker's own; a new
  fact it forgets to mark is caught today only by that review. Later, with the script writer: "why not" contrasts for
  the likely wrong answers ("wheat is a cool-season crop"), written into the script itself, measured for length.

## Navin, 15 December 2026 (16:15) · The long road: BIE's own model, the embedded doubt-tutor, and leads to check

**BIE's own model** (his direction; `docs/vision/VISION_SPEC.md`, "The destination"): one day BIE is a model that
takes a book and gives the whole course, and teaches live because it is embedded in the system. Order: make many
courses with the present system and keep a data bank of every run (input, output, checks, verdict) → small tasks to
BIE's own small models where thousands of checked examples exist → more tasks → the BIE model. Training waits for
data (a few books passed per subject); GPU spending is his decision.

**The embedded doubt-tutor** (13:22, his idea: a learner stops the film, the game or the notes and asks; the answer
comes on its own screen): tied to the chapter, never a side chatbot. A question first meets a bank of answers BIE
wrote, checked and voiced while building the course (₹0 a question); what the bank lacks goes to a small model with
that moment's packet (the line, the concept, the book's words, the known wrong ideas), never the video's frames; the
answer replays that scene slowly with the thing marked (the scene is code); the tutor asks "what did you try?" before
a hint, gives hints in steps without the answer, then a new question of the same kind; a mastery number per concept
(Bayesian knowledge tracing, a few lines of code) chooses what to revise; new questions join the bank for the next
build. Built with the app, after the course line (script, film, game, notes) is whole.
Navin's refinements (15 December 2026, 21:53 and 22:32, on Claude's demo): the tutor sits inside the film's code and
plays any part of the film as the doubt needs, through the player's own small action language (play a stretch, freeze a
moment, zoom, mark, draw an arrow, label, say), which the player runs: the tutor never reaches code, data or BIE's
insides. The frozen frame opens on a separate explaining screen where it explains step by step. Every doubt goes to a
register (where, what, who answered, whether the check was right), which shows the lines that confuse most and the
answers that fail; the tutor is given the script's why-and-how chain, not only the narrator's lines, and must answer
the how or why asked. It never tells how the film or BIE is made: such questions are stopped by code before any AI,
marked in the register, and its answers are checked for leaks; what never leaves BIE's servers is the pipeline, the
rulebooks, the prompts, the data bank and the models. The offline tutor on a cheap phone (a small model with the
course's doubt bank) is a later step of the own-model road.

**From GPT-6.3 Astra's chat with Navin (15 December; he shared it).** The repository stays public for now (his
decision, 18:51); it is looked at again near production. Two points join the long road: training rights (training a
model on a publisher's books, and selling it, is a copyright question to settle before any training; not legal
advice), and the data bank's fields (permitted source and references, concepts, prerequisites, checked solutions,
lesson plans, approved narration, scene specifications, code before and after correction, rendered films, rejected
outputs, Navin's feedback, teacher evaluations, learners' outcomes without their personal data; each with provenance,
licence, model and software versions and quality scores). Ideas left with him: BIE as a product of its own for
publishers and institutions beside Koncepto for learners; Astra for Koncepto's marketing, business and research
while Claude builds BIE (one maker per kind of work).

**Leads from Navin's daily AI digest (Meta AI, 11–15 December), by where they would help.** Leads, not facts: two
were checked on the web (GPT-6.3 Astra; the 19-university trial of instructor-designed AI, arXiv 2611.19099); the rest
are checked before use.
- Teaching (courses, now): metacognitive prompt before a hint; worked examples broken into steps; transfer and
  rephrased questions in tests, not repeats (a learner may know an answer only in one wording); a syllabus-grounded
  tutor kept out-of-syllabus ideas from 38 % to 7 % (BIE's bound-to-the-book checks); engagement, not the model, is
  the bottleneck (Khanmigo: a third of practice days), which the games answer; personalised explanation did no
  better than a generic one.
- Cost and speed of making (factory): a cheap model drafts and a strong one corrects only where needed (BIE's maker
  and checker, with a cheaper maker); effort chosen per task; learning from failures alone (BIE's seekh loop).
- Self-improving BIE: agents that run research on their own still pass only a few per cent of long tasks
  (Mini-Frontier-Lab 3.4 %, SpecBench 8.7 %): keep code's checks and his verdicts; judge a change by learners'
  unassisted results once the app has learners.
- Pictures for subject worlds: an open image model that keeps a character the same across up to ten reference
  pictures and makes transparent cut-outs (Qwen-Image-2.1; its commercial licence to be checked) for the story worlds
  of physics, history and economics; AI video (Kling) stays out by his rule.
- Languages: transcription in 93 languages with word timestamps (Gemini Transcribe 1) for timing screen words to
  voice in the six languages; a compact Indian-knowledge model (IKS-Instruct).
- Models and machines: open models with few active parameters (Qwen4-35B-A3B, Apache 2.0; DeepSeek-V4.1-Flash, MIT)
  for BIE's own GPU in production, through the model gateway after a blind test; portable skills and AGENTS.md, which
  BIE already uses, keep BIE's knowledge movable between Claude and Codex.
- The app's security (later): labs are moving to post-quantum cryptography by mid-2027; the app uses current
  libraries.

## Navin, 15 December 2026 (10:45) · Speed later, without a mismatch in quality (his direction)

Asked how consistency, level, quality and BIE's own learning hold when speed comes from many plans, VMs and GPUs, he
said: one maker per kind of work, as now (Claude writes the scripts; Codex makes the pictures and its other jobs), and
speed from several sessions of the same model on different VMs; a session (a VM) per subject, so that everything of
physics stays with one session; and all of it when BIE reaches production grade ("abhi ke liye to hume yhi hai hmare
paas claude codex ek vm"). Claude's view, which he left to Claude ("tum kya sochte ho kb kya krna chahiye"):
- a subject's knowledge lives in BIE's files (its naksha, registers, golden examples, its taught chat), the session's
  memory only a convenience, so a lost or new session loses nothing;
- every worker runs from one `main` and writes into one fault register; seekh → BIE reaches every worker on its next job;
- sessions of one plan share that plan's limit, so real speed needs more plans or VMs: money, his decision;
- scale only what passes again and again (for example three headings in a row passing his verdict with no new kind of
  fault) and only when waiting for jobs is the real bottleneck; until then one VM.

## Agreed on 12 December 2026 · The game first, then the books (binding)

Navin, 12 December 2026, on Claude's game demo v2 of 11.6 (Thylakoid ki factory, film look; every protein a character
that says its NCERT line; the child decides before the world moves; a help ladder; rounds with names, from memory with a
leak "what if", and mirrored; a final challenge): 21:01 "excellent work buddy I feel everything is fine". Asked whether BIE
should make this game itself before the books and the courses or after them ("tumko to ek baar yeh bie se banane ke baad
yeh phir aage kitabon wala kaam aur courses wala kaam pura karen ya tum btao"), on Claude's view that this is part 6's
step 5 ("the same kit in the games"), his card (21:09): "Pehle game, phir kitabein". So, before the rest of 2c and 2d:
1. **Part 1:** the khel player, the game form (`bie.khel/1`), its code checks and its page (`bie/brain/khel.py`,
   `bie/brain/khel/`); the demo written as a form is the target example (`tests/fixtures/khel/demo-11.6/`), Claude's demo,
   never in `passed_outputs`.
2. **Part 2:** the game stage on the VM: the world from a film's map and pictures (places, faces, regions, cut parts),
   the form written by the VM Claude from the section's book text, script and film map with BIE's checks, every line
   voiced (Kokoro), a playtest bot that plays every round and the challenge, and the brain's review of the screenshots.
3. **Proof:** 11.6 by BIE beside the demo, blind, for Navin; then 11.7, a section BIE's game rules never saw.
Bigger game inventions (3D, games on real pictures, the saancha-kit) stay after the books and the courses, as he said
("kitabon aur courses wala kaam khatam karne ke baad ... naye tools bhi code bhi bie mein judenge jisse ... behtar game
banana asan hoga"). Money, security, quality verdicts and locking accepted examples stay his.

## Agreed on 11 December 2026 · The books and the courses first, with full focus (binding)

Navin, 11 December 2026, 13:25, after b2 continued passed ("Ok move ahead") and the talk on speed: "Lets do kitabo wala kaam
and courses work with full focus and dedication before doing anything else in this way i feel you will do the best for our
maksad and revolutionary invention takes full focus". This changes the order of 10 December in one way: the film line
waits (the chapter-once design, the rest of Chapter 11's films), and Raasta 2d (half A) and 2c come first, each part of
2d taking its tool from a course where one fits. The order, Claude's (NIYAM TG-7), each part measured on the books' 94
files before and after:
1. The page's layout: two-column reading order (29 findings) and tables (25), by the page's own lines (a plane sweep,
   Geometric Algorithms), the page image where the lines do not say.
2. Equations printed as images (17), pages with no text (8), figure labels and captions (27): OCR and layout detection
   (Computer Vision), licence-checked, on the CPU.
3. The rest of the chemistry notation (charges, ion formulas), minus signs, superscripts and subscripts, √ and ½, with
   an equation grammar and balance check.
4. The checks and registers still missing of the 18 kinds (2d ii) and the writer's misprint and misconception lists.
5. The libraries and data (2d iii), each licence-checked, pinned and tested.
6. The courses' own inventions for the film: one placement engine for words, names and arrows (Geometric Algorithms,
   Computer Graphics) and a check of the screen's visual hierarchy (Visual Communication Design).
Money, security, quality verdicts and licence and boundary decisions stay Navin's.

### Part 6 as Navin sees it (11 December 2026, evening, after Claude's demos of a membrane and an electron)

His words, asked what he expects of the screen: "screen par aane wale words thode proper readable size mein ho; jis
colour ki cheej hai us colour mein ho aur thoda dhyan kheenchne wale interactive style mein ho, thoda animative style
mein"; arrows, rings, boundary marking, direction and movement, and the icons (a dialogue bubble, a bulb) "properly script
ke hisab se use ho, thoda interactive animated lage"; for the oily layer that does not let H⁺ through, "oily effect ya
membrane khud bole, I will not let you go, charge ka effect dikhe"; "activation of the electron, path follow". On Claude's
demos (22:19 to 22:36): a line a thing says is a short English sentence, heard spoken in its feeling; the electron wakes
"jaise koi admi soke uthta hai" and says "Subah ho gayi, mamu"; the gag must not take the electron's own work away ("subha
ho gayi mamu ke chakkar mein electron hi gayab kyu kar diya"); and a walking character must be known for what it is ("yeh
kaise pata chalega yeh chalta phirta emoji ek electron hai"). 22:36: the same talking characters will turn revision into
games, quick light ones or on real pictures and 3D models ("bahut raaste khulte hai"). 22:39: "I have a big vision ... I
hope you know better so do it go ahead and try to make games a fun way when their design ki baat aayengi".

So part 6 is BIE's screen language, built once as a shared kit that the film player, the game player and the notes all
draw from (reuse, not one kit per player), in this order:
1. Words a phone can read, in the colour of the thing they name, and every character's identity first: its scientific
   mark (e⁻, H⁺, ATP) large and readable on it, its name tagged where it first comes, as the narration names it.
2. Motion by the kind of line the script says: a thing that stops another (bump, bounce back, the barrier's shimmer), a
   path followed (a trail), a thing excited (a jump, a ring), a charge felt (a pulse).
3. Characters' expressions (asleep, waking, firm, glad) and speech bubbles: a short English line with its feeling, spoken in
   a character voice apart from the narrator's (a voice engine with a cost or a licence comes to Navin first).
4. One placement engine so that words, names, arrows, bubbles and marks never land on one another.
5. The same kit in the games, made fun when their design comes.
Rules from his notes: a character's science comes first and the gag with it, never instead of it; every new way of showing
is first checked by Claude in a real browser before Navin sees it. Every step is measured on the passed films (k18, b2) and
may break none of their rules.

## Agreed on 10 December 2026 · The film line and the books and courses side by side (binding)

Navin, 10 December 2026, after Claude's view that the books work has two halves (11:21, 11:28): "haan mai sehmat hun abhi wala
kaam chalata rahe beech mein kitabon aur courses wala kaam chalta rahe mera yeh kehna hai ab tum us saare kaam ko kitne
hisso mein kis kram mein kab karte ho yeh mai tumpe chhodta hun par karna sab kuchh hai jo bhi socha hai ya sochoge invent
kroge experiment kroge jo bhi matlb kisi kaam ki vajah se dusra kaam chhute na dono kaam par poora focus krke soch samjhke
tasali se karo". This changes the order below in one way:
- **The film line goes on** (Raasta 1: 11.6.3b at the demo's level, Navin's blind A/B, then 1b, 1c).
- **Beside it, in the waits of the film line** (a VM run, a CI gate), the books and the courses:
  - 2d **half A, on the book's text**: reading guards (2d i), the checks and registers (2d ii), the misprint and
    misconception lists for the writer, the libraries and data with their licences (2d iii). Each is proven on the real
    chapters now, without films, starting with biology and Chapter 11.
  - 2d **half B, in the film**: each subject's line kinds and saanche (2d iv). Each comes with that subject's films, where
    it can be proven.
  - 2c **the courses**: what they teach is used beyond them, by invention and experiment, measured before and after. The
    first was eyes v5 (PR #370).
- The parts, their order and their timing are Claude's (NIYAM TG-7). Everything thought of is done, and no work is dropped
  for another. Money, security, quality verdicts and the licence and boundary decisions stay Navin's.
- **The saancha-kit comes after the books and the courses** (Navin, 10 December 2026, 17:41: "yeh cheej kab karein jab
  kitabon wala aur courses wala kaam pura ho jaaye ... invent word yaad rakhna"). The saancha-kit is BIE's own kit of
  things built in code that open, cut and work (Anatomy's idea, MIT, and beyond: a short blueprint the code builds, parts
  per subject, real-data shapes, one saancha in film, game and notes). It is built once 2c and 2d are complete. "Invent"
  is part of the courses work (2c): the courses are used to invent and experiment, not only read. Claude's study notes
  on Anatomy are kept for then; nothing of it is built before.

## Agreed on 9 December 2026 · The path to the maksad (binding)

Navin, 9 December 2026: "shuru se end tak sirf ek video ki baat nahi hai maksad tak task by task kya plan rahega" (16:08); the
courses and the subject books go into the roadmap, worked like "suljhe huye technical ceo ki tarah", and the path must be the
sure one (16:27); on the card to write it (17:02): "option 1 par tum ho technical ceo kbhi to clear ho jaao ki kaise karna hai
buisness ka maksad pata hai to technically wha tak kaise pahunchna hai wo bhi pata hoga". This section orders the work from
here to the maksad; where Phases 2–4 below say otherwise, this order wins. Claude decides the technical how; money, security,
quality verdicts and the India boundary source stay Navin's. One step at a time, done properly and shown as real output.

No plan is certain. The known risk is rules made to fit one video, so each next video brings a new fault. The guard: rules are
made for a family of lines, not one video; every step is tested on headings the rules never saw; money goes only where it
buys generality.

1. **Raasta 1 · the film, in biology.**
   - **1a.** The three headings of 11.6.3. The lessons of Claude's demo v2 go into code:
     - a close-up dive into a thin space, with the big word inside;
     - a word split with its meaning;
     - names joined onto the thing;
     - cannot-cross (name card, ✕, bounce);
     - analogy mapping, part to part;
     - exam swap arrows;
     - no word cut at the frame's edge.
     Then job k11, Claude's line-by-line check, and Navin's blind A/B beside the demo (TG-4).
   - **1b.** All of Chapter 11, one film per heading, measured with TG-5's numbers.
   - **1c.** Three or four more biology chapters, the readiest first (`docs/vision/khaka/TAIYAARI.md`), after biology's share
     of 2d: names and taxonomy, sourced facts and species-verified pictures, Summary against body, qualifiers, colour
     conventions (`docs/vision/khaka/SAB.md`).
2. **Raasta 2 · the books and the courses, beside Raasta 1.**
   - **2a. The bridge.** One computed-block place in the film player where BIE's own old-toolbox blocks run, each with its
     checks: function_graph, xy_lines, tree_build, flow_build, timeline_build, model_3d and molecule_3d, wave, orbits and
     earth_section, world_points, and the gauge and bar saanche. It is first proven on Chapter 11's graphs (the light curve,
     the spectra), so it serves Raasta 1 too. TAIYAARI counts it: 8 of 62 chapters ready today, 30 with the bridge.
   - **2b. The engines,** in the order that unlocks the most chapters: physics motion, chemistry structures, weather and wind,
     vectors and forces, India's map (after Navin's boundary-source decision), landforms, heat and particles, the number
     engine. Each is proven on one golden heading of its subject: script by BIE's writer, film by BIE, Navin's verdict.
   - **2c. The courses.** Every course Navin gave (`docs/vision/courses/SUCHI.md`: four groups of NOC courses, eight
     Special Series schools, the four-week checklist, and Applied Accelerated AI) is read deeply, the checklist's four
     first: Visual Communication Design, Deep Learning for Computer Vision, Computer Graphics, Geometric Algorithms. Each
     course's lecture list is checked against NPTEL's own page first. Each insight becomes code (a rule, a check or a tool)
     with a measured before and after, logged in `SEEKH_LOG.md`.
   - **2d. Reading the book right and keeping it right** (Navin, 10 December 2026, 07:29: "kuchh miss mat karna kitabon wale
     kaam mein"; `docs/vision/khaka/SAB.md` gives every finding of the 62 khakas a place):
     - (i) reading guards for what the text layer loses (290 findings: symbol fonts, superscripts, tables, equations as
       images, two-column order, pages with no text);
     - (ii) checks and registers for the 600 predicted faults, in 18 kinds (number engine and constants, fact, term and
       dated-facts registers, a claims store across chapters, Summary against body, coverage against the syllabus, ledgers
       that balance, qualifiers, timelines, sensitive language), and each chapter's misprint and misconception lists for
       the writer;
     - (iii) libraries and data sources with their licences (45: living things, PDB, taxonomy, gazetteer, data sets);
       data behind a token or licence terms (IUCN, Conservation International) and India's boundary are Navin's decisions;
     - (iv) each subject's line kinds (936 items) in the chhaya's questions and the film code, before that subject's
       first chapter.
     Each part is built where a real chapter needs it: biology's share before 1c, each other subject's share before its
     first chapter in Milan.
3. **Milan · the other subjects.** The same ladder as biology: video → heading → chapter → book. It starts with the readiest
   chapter of each other subject after the bridge (TAIYAARI) and that subject's share of 2d, then one whole book, then the
   remaining subjects.
4. **The rest of the course.**
   - Voice: Navin's own voice, from his samples.
   - Notes: the Campbell Living Book is the bar.
   - The game, the test, and measuring what the learner understood.
   - The factory: one button, six languages, many workers (Phase 3).
5. **Kaam par lagana (Navin's point 4).** BIE is put to work at its maksad: many books at speed.
   - Mistakes will come and good things will be found.
   - BIE's own checks write every fault into one register, and the repeated ones are fixed in code.
   - Claude and Navin sit beside it. After that much work BIE has what it needs to become near perfect ("kaam kr kr ke bie khud
     behtar ho, sath mein tum baithe ho mai baitha hun").
   - Then launch (Phase 4).

Measured at every step:
- minutes per film;
- whether an AI reviewer ran;
- new pictures made outside the almaari;
- the fault register's counts;
- Navin's blind A/B where a golden exists.

## Phase 0 · Foundation (about 2–3 days)

**037A · Repository memory** — `CLAUDE.md`, Vision Spec, this roadmap and the status file in the repo.
Docs only; no code changes. Done when merged.

**037B · Fast lane and CI debts** — approved by Navin on 19 October 2026.
- Before: every PR to `main` ran three all-path heavy workflows (Post-DIR canonical about 45 min, Section 16 QA combined, Section 18 about 42 min) plus the matching producer workflows, even for a documentation change.
- Fast lane: changes only to `CLAUDE.md`, `docs/roadmap/**` and `docs/vision/**` skip the three heavy gates; every other change still runs all of them; they also run on every push to `main` and nightly. No gate is weakened, deleted or made non-blocking for code it covers.
- Remove the Task 036 runtime review lock (approved by Navin): Scene IR records hashes of the code that actually runs instead of refusing to run when reviewed bytes change.
- F-08 (Section 18 browser `CDP_TIMEOUT:Page.navigate` before the first product assertion): find the cause, add a regression test and remove the rerun rule FR-1 once it is closed.
- M1 `verify` took 35m35s of its 45 min limit; raise the limit to 60 min on that timing evidence.

**037C · Let working source evolve** — approved by Navin on 20 October 2026.
- `scripts/audit_canonical.py` byte-pins every migrated source file listed in `manifests/lossless_migration.csv`, including `bie/model_gateway/`, `bie/knowledge_intelligence/`, `bie/prerequisite_intelligence/` and `bie/reasoning/`; `scripts/verify_post_dir.py` does the same for adopted VISUAL/ANIMATION/DSL/COMPILER files. Tasks 038–041 must edit these files.
- Proposal: keep the original bytes checked inside the archived ZIPs (provenance stays provable) and keep `batches/`, `historical/`, `backups/` and `docs/evidence/` byte-frozen, but let working source under `bie/`, `apps/` and `tests/` change through normal reviewed PRs, with one evolution register instead of a new amendment module per change.
- Done when: a deliberate edit to a pinned `bie/model_gateway/` file passes the canonical gate, and an edit to frozen evidence still fails it.

**038 · Live AI and the blind test**
- Real provider adapters (Claude, OpenAI, Gemini) behind the existing `bie/model_gateway/` interface; keys only from environment or GitHub Actions secrets, never in the repo or chat.
- Structured output with schema validation, bounded retries, response caching, and token and cost logging per call.
- A deterministic fake provider keeps every existing test offline and repeatable.
- Blind-test harness: one real chapter → lesson plan, narration script and 5 questions per provider → anonymised A/B/C report for Navin.
- Result (21 October 2026): the connections work, but Navin rejected the blind-test lessons as summaries
  ("ek summary overview lagi bas"), so its ranking is not used. Models are chosen per section by test
  instead (see the Vision Spec, "Agreed on 21 October 2026").

## Phase 1 · BIE as one whole system on the tissue chapter

Agreed with Navin on 21 October 2026 (Vision Spec, "Agreed on 21 October 2026"). BIE is built section by
section in the order a chapter flows through it. Every section does its full job from the start; Claude tests
each one internally, and Navin judges only the whole package that one run produces. Test chapter: "10. Tissues
and Its Types" (Science and Technology, UPSC / State PCS, Hinglish).

**039 · The brain frame and understanding the book**
- Vision rulebook inside BIE: Navin's vision as versioned rules and checklists that every section and the
  reviewer load.
- One section runner: instructions and source (text and page images) → the AI writes its thinking and its
  output → code checks → reviewer AI from another provider → bounded remake → full process record and ledger.
- Section 1: two-eye reading, item inventory with locations, question-based understanding, content types,
  prerequisites, PYQ links, chapter map and coverage. Replaces the regex knowledge scan.

**040 · Lesson plan and teacher script** — videos per chapter, order, prerequisites taught first, Hinglish
spoken script in beats, stories and analogies only where they fit, length from content.

**041 · Director** — the universal question frame, visual mathematics and subject styles; scene descriptions
for every beat.

**042 · Visual library and animation blocks** — biology first: 3D models, detailed SVG and illustrations with
licences, a fast online asset fetch, AI images only for gaps; blocks written by AI, compiled to Remotion code,
locked after review.

Tasks 039–042 were built together and merged in PR #41 (22 October 2026). The old entries 043 Voice,
044 Render, 045 Game, 046 Notes and 047 Review are superseded by the plan agreed on 22 October below: Voice is
now 047, Render 048, Game 049, Notes 050, Review 051–052.

### Agreed on 22 October 2026: BIE is the system between Navin and AI (binding)

BIE must (1) understand the whole book as a chapter map; (2) tell the AI exactly what to make, through compact
task cards and fixed output formats (`docs/roadmap/TASK_CARD.md`); (3) check every AI output with code and a
second AI; (4) build video, game and notes with its own engines, the AI only filling data; (5) record and lock
whatever passes, so it gets more exact with every book. It is not a prompt wrapper. Lesson content is made only
by BIE, never by hand.

**The tarazu (five points).** Every section must meet: 1 understanding, 2 teaching and video, 3 game, 4 notes,
5 review and lock. The audit of every old section and brain module, with its gap, decision (use, extend, or
replace and retire) and fixing task, is `docs/roadmap/TARAZU.md`.

**Order.**
1. Make every section meet the five points, merging the brain code into the old BIE code: one BIE, no parallel
   systems. For each old engine: use it, extend it, or replace it and retire the old one explicitly.
2. Connect ChatGPT Pro early (Codex, on a private machine).
3. After each section: run it on the tissue chapter plus 4–5 chapters from other subjects; Navin judges.
4. Wire everything into a one-button software.
5. Only then: decide the heavy or light method, optimise cost, and later train BIE's own model.

**Seekh → BIE (standing approval, Navin, 23 October 2026; replaces the narrower "seekh → code").** After every live
run, what the run taught is used to build whatever BIE needs to make what Navin wants at the quality he wants, and to
make it cheaper: any code, architecture, tools, libraries or resources. Build what is missing, improve what exists, and
move work from AI to code wherever code can do it; code checks for repeated reviewer findings are one part of this, not
the whole. Claude does it without asking. Every change has tests, must not break outputs that passed before, and is
measured before and after (quality, first-try pass rate, rounds, tokens, ₹ per page) in `docs/roadmap/SEEKH_LOG.md`.
Still Navin's: security-sensitive changes, budget, teaching-quality verdicts and locking accepted examples.

**Cost.** Target ₹50–300 per book. Optimisation comes later, but the cost guard is in place from Task 043:
estimate before a run, preflight, hard cap (`max_inr`, default 300), rupees per section and per page after.

**Keys.** Never use the Anthropic key. The GPT API key is off. Only the Gemini key (AICredits) until ChatGPT
Pro is connected. Nothing runs on Navin's laptop; heavy work runs in GitHub Actions.

**043 · Cost guard, tarazu audit, content-type map, task-card design** (this plan)
- Cost guard ("pahra"): preflight call per route; estimate "Andaaza ₹X, seema ₹Y"; hard cap; rupees per
  section and per page in SUMMARY.json; a slot for the real dashboard bill (`docs/roadmap/COST_LOG.md`).
- `docs/roadmap/TARAZU.md`; `bie/brain/rulebook/content_types.json`; `docs/roadmap/TASK_CARD.md` with its
  JSON schema.
- Research: batch mode and prompt caching on AICredits and Gemini; the Gemini models on the key; a maker and a
  different checker model (same company, temporary, marked in records).

**044 · ChatGPT Pro engine** — Codex as a maker route on a private machine. First check whether Navin's
JioPC (an Ubuntu cloud PC that shuts down 15 minutes after disconnect) can host it; otherwise a small cloud VM,
with its monthly cost shown to Navin before anything is bought. The Gemini API stays as the checker. Done when a
brain section runs with Codex as maker and Gemini as checker, under the cost guard, recorded like any route.
Decided on 22 October 2026 (`deployment/codex-vm/README.md`): Codex cloud works only as a slow hand-off and JioPC
shuts down, so the maker runs with `codex exec` on a small private machine (recommended AWS Lightsail Mumbai,
about ₹1,340 a month), never in this public repository's Actions. The route, the cost-guard update and the
machine kit are built first; the live test runs once Navin has said yes and signed the machine in.
Machine (22 October 2026): Navin chose Hostinger KVM 2 in Mumbai (Ubuntu 24.04, about ₹1,300 a month, 1-month term,
30-day refund) instead of Lightsail and finished `bie-setup`; the Step 5 live test (tissue pages 1, 7, 11, 13, cap ₹30)
runs after his yes to its estimate. Done 23 October 2026: all 4 pages passed with the Codex maker (Gemini ₹23.55, plan
0% → 1%); the map check was stopped by the cap.
Task 044c (22 October 2026, report only, `docs/roadmap/SIWC_FEASIBILITY.md`): the Codex route stays primary;
Sign in with ChatGPT is an optional later route, only after a one-time probe (needs Navin's yes) and an answer
from OpenAI on where tokens may be stored.

**045 · Understanding and script on the tarazu** — a compact chapter map shared by all sections; content-type
detection in code (`content_types.json`) compared with the AI's type; task cards for Sections 1 and 2; merge
with the old KI, PR, RE and PED engines as code checks (TARAZU rows). Run: tissue + 4–5 chapters of other
subjects; Navin judges.
PR A (22 October 2026, branch `task045-understanding-script`): the naksha (`bie/brain/naksha.py`), type detection
(`bie/brain/content_types.py`), task cards (`bie/brain/cards.py`), the KI, PR, RE and PED engines as checks
(`bie/brain/engines.py`) and Section 2 on the card, tested offline with the fake AI. PR B: the live runs, only after
Navin's yes to the estimate, the checker choice and the five chapter PDFs.
PR B, Navin's decision (23 October 2026): the tissue chapter first, all 14 pages, the chapter map and the script; maker
Codex (ChatGPT plan, no rupee cap; the plan's own limit stops a run, which is resumable), checker Gemini 4 Argon with a
₹250 cap for the whole chapter. The other five chapters wait until Navin has judged this one.

Tissue run decisions (Navin, 23 October 2026), built as seekh → BIE before the map trim and the script run again (Gemini cap ₹150): narration 6–8 minutes per book page (up to 25% over for a dense page with the reason stated; must_cover stays); only direct prerequisites, taught in one 5–8 minute "pehle yeh jaan lo" video per chapter, at most 1–2 reminder beats in a topic video; printed typos kept with the right word shown; mixed book/outside answers split in two; brackets only on genuinely difficult words and never inside an idiom; the caching probe; CI rule CI-2.

Task 045d · teaching soul (Navin, 24 October 2026; `docs/vision/TEACHING_SOUL.md`): the tissue scripts restated the book, so
every book line is now opened, for every subject: Section 1 writes an `unpack` per teachable item (terms with their plain meaning
and an everyday image, a why chain from a need with its basis, an example or place, a consequence; rule S1-15); level profiles
(`level_profiles.json`: school, neet_11_12, upsc_pcs, revision) chosen from the course setting and the book's own text, a
disagreement stops the run for Navin; flexible pattern steps with a stated reason and a family pattern for a classification;
the script opens every line (question first, yaani with an image, a why or an example; complete sentences; one recap per part;
rule S2-07) with the code checks "dohraav pakad" and the `dohraav` measure; the teacher example bank
(`teacher_examples.json`) in every prefix; the explanation library (`explanations.json`) locked only by Navin's verdict; rules
G-06 and G-07 (BIE is the link; two layers). Run after merge: the tissue understanding and script again (maker Codex, Gemini
checker cap ₹200), old v2 against new v2 and the dohraav number before and after; nothing ACCEPTED until Navin's verdict.

Navin's verdict (25 October 2026): he read old v2 (epithelial, `vm-t045c-tissue-lesson-v9`) against the new epithelial script
(new v3, `vm-t045d-tissue-lesson-resume2`; the new plan splits videos differently, so topics are compared by topic, not by video
id) and chose to **go forward with the NEW scripts. Task 045 is complete for now.** 045e (completeness and full sentences) is not
done now: if, after the one-button software (051), a real book's output shows a gap in any section (teaching, video, narration,
notes), Navin opens a new improvement task then. The reviewer stays a permanent part of BIE; from 25 October 2026 it runs on
Navin's free Google AI Studio key on the VM (`gemini-3.8-flash`, direct route; sample content only, never student data). His
observations, for the record only: the new scripts use more examples and analogies; the old ones had fuller sentences and more
completeness; some new sentences feel clipped. The next task (046a, the tool house) starts only after Navin says so.

**046a · Auzaar-ghar (toolbox)** — started 25 October 2026 on Navin's brief, cost ₹0 (no AI calls), three PRs. Every library,
tool and asset source BIE may need to show what a scene plan asks for is joined into BIE, wired and proven: `bie/toolbox/`
holds the registry (`registry.json` + schema + loader: kind, subjects, content types, capabilities, role, render path, pinned
version, licence with share-alike/GPL/custom flags, source, install group, status from installed to used_on_real_book, proof),
the fixed capability vocabulary (`capabilities.json`: Navin's 41 capabilities plus `split_compare` from the benchmark, tied to
the content types and the 045d visual verbs) and a resolver (capability, subject, level, path → the tools that draw, compute and
supply assets, with a fallback path; a capability nothing provides is logged as "missing" for seekh → BIE and the 046 merge
path). Two render paths, one bridge: the web path (BIE blocks for Remotion, previewed by remotion-lite, with three.js through
@remotion/three, React Three Fiber and drei; KaTeX, D3, 3Dmol.js, Mol*, matter.js, cannon-es) and the Python/offline path
(compute libraries return JSON; Blender headless exports glTF for route C; Manim renders clips). Large files are fetched on
demand into the asset cache with licence and credit, never into git. Every tool is proven by a 3–5 s silent demo clip made by
BIE code (with a contact sheet) or by a test; the status words are claims the demos lane checks on every run. Batch 1: core +
biology, chemistry, maths, physics, computer science; batch 2: electrical, mechanical/civil, earth, astronomy, aerospace;
batch 3: geography/history/polity, economics, law, psychology/education/sociology, languages, and the UGC NET / GATE
mapping (`bie/toolbox/exam_map.json`: the official lists of 25 October 2026 have 86 UGC NET subjects plus Paper I, not 84, and
30 GATE papers). After each batch Navin sees the toolbox page (`docs/toolbox/TOOLBOX.md`), the clips, what is blocked and why, and the
missing capabilities. Batches 1–3 merged (PR #69, #70, #71). Repo visibility stays Navin's decision.

**046a-L · Licence gate** — Navin's decision, 25 October 2026, in his words: "Final videos mein sirf CC0 aur CC BY assets
lein; CC BY-SA nahi; NC bilkul nahi." One PR, cost ₹0. One policy file, `bie/toolbox/licence_policy.json` (versioned and
dated, his words in it), is the only source of truth; every licence decision (the asset library, the toolbox sources, the
registry checks, the resolver, the toolbox page) reads it through `bie/toolbox/licence.py`, and no verdict is written per
tool by hand. Lesson content (anything seen or heard in a lesson video, game or notes): allowed = CC0, public domain (the
Public Domain Mark, US government works stated as public domain) and CC BY of any version with author, licence, licence URL
and source page; refused = CC BY-SA and every share-alike licence, any NC, any ND, a missing or unreadable licence; needs
Navin = own terms (India Code, Hipparcos/ESA, BodyParts3D, citation-only data such as SRTM15+, anything the registry marks
custom), blocked until he approves the source by name in the file; per item = NASA, Commons, Openverse, NIH 3D, PubChem,
Sketchfab-type sources, checked file by file (a NASA file with third-party rights is refused). India's political boundary
(any map or asset that draws it, Natural Earth's India view included) needs Navin until he approves a boundary matched to
the Survey of India map. Software is not content: a program's licence governs the program, not what BIE draws with it;
GPL-family programs run only in the cloud, CI or VM and never ship inside `apps/` (a test fails otherwise); data a tool ships
with is content. The gate (`lesson_licence_check`) runs before any lesson output is rendered or packaged — the visual section
(before layout and before a VideoSpec is written), the game builder, the Scene IR asset resolution, the compiler's asset
bundle, and `AssetLibrary.require_lesson`, the hook the 046 director calls — and stops that output with the reason; nothing
is swapped silently; every passing output gets a credits list from the asset fields. The share-alike switch is gone. The
resolver lists sources a lesson may not use as "not for lessons" and logs a capability left without an allowed source as
missing, for seekh → BIE. Proof clips with refused or needs-Navin content stay as evidence, marked "internal proof, not for
lessons" (9 of 51). IMPLEMENTED; not used on a real book yet. Still Navin's: India Code, Hipparcos/ESA, BodyParts3D,
citation-only data, India's boundary, and the Remotion licence (free for individuals and companies of up to 3 people, paid
above that). Task 046 starts only after Navin says so.

**046 · Director, video blocks and the benchmark video** — the presentation layer, built to the benchmark
(`bie/brain/rulebook/benchmarks/epithelium_animation.json`, rule S3-06): one spoken sentence is one shot of 3–5 s (Navin's approval, 26 October 2026; 2–4 s before); about
40–50 s per family member; said = shown, a function sentence shows motion; a term opened with "yaani" on first use and every
name given its reason; one "A → B" summary line per member on a board that fills; the spoken words on top with the English
terms coloured; "where found" by a zoom from the organ; a focus glow; one dark style; the depth of what is shown follows the
level profile, the visual grammar follows the benchmark. The presentation is the same skilled quality for every learner (G-07).
- **Blocks** (code, tested, reused): `cell_sheet`, `particle_flow`, `organ_zoom`, `focus_glow`, `kinetic_caption`,
  `concept_arrow`, `board_build`, `mnemonic_card`; planned next: `tree`, `split_compare`, `cause_chain`. The director maps every
  script sentence to one shot and one block, with the beat's `visual_verb` from the unpack.
- **Two render routes, both code, no AI video model.** Route A: three.js scenes rendered through Remotion (the Scene IR and the
  COMP compiler of Sections 13–16 extended, not replaced). Route C: 3D models made once, by Blender Python scripts or from
  licensed models in the asset library (licence and credit recorded), animated by BIE code; the same block API renders through
  either route. The asset finder v2 (library first, then Wikimedia Commons and Openverse, SVG preferred, a vision AI chooses, an
  AI-drawn SVG last) feeds route A's flat assets and route C's textures.
- **Head to head:** BIE's own engine against AI-written block code on the same benchmark, judged by Navin on the same
  sentences. **Merge path:** an AI writes a block's code once, BIE tests it (frame checks, the said = shown check, the licence
  check), Navin approves it, and the block joins the library and is reused for every later book.
- One scene format decision (Scene IR vs VideoSpec, Navin's video path). Output: silent videos of the tissue chapter rendered
  through both routes on the benchmark's shots, judged against the benchmark shot by shot. Navin judges.

**Navin's decisions, 26 October 2026 (Task 046 brief), in his words:**
- "Task 46 will surpass even the tarazu point 'video kaisi ho' level on its full completion, implementing things required."
- Chain: content decides the scene plan; the scene plan decides which visual level the video code is made at. BIE itself must
  be capable up to L5a. "90 se 99 percent videos L3 ya isse upar ke level ki ho."
- Verdict of 25 October: present the book's knowledge with completeness, teacher style, examples and analogies, "like a truly
  class animated video" (the epithelium benchmark). Video length stays open, driven by completeness.
- Narration never says "book के अनुसार", "किताब कहती है", "book says" or any wording that points at the book. BIE teaches as a
  teacher; Navin accepts the copyright position.
- Lesson assets: only CC0, public domain and CC BY (the 046a-L gate). Reference videos are for calibration only; no frame,
  footage, logo or text from them enters the repo (the repo is public).

**The visual level ladder** (`docs/vision/VISUAL_LEVELS.md`, `bie/brain/rulebook/visual_levels.json`): L1 teacher at a board
(never a BIE target), L2 clean 2D, L3 rich 2D/2.5D, L4 stylized 3D (one world per topic, cutaway, exploded view, flow), L5a
photoreal micro or machine 3D (the benchmark level), L5b photoreal humans and Pixar-grade acting (outside BIE's output; a plan
that asks for it fails). Every shot carries `level` ∈ {L2, L3, L4, L5a}; a capability's default level lives in
`capabilities.json`. **The level rule has two stars (Navin, 26 October 2026, after the reference-video level cards):** A, the
chapter or book target: "90 se 99 percent videos L3 ya isse upar ke level ki ho — kitaab se banne wali kul videos ki baat hai,
aur ye koshish ka target hai, blocker nahi"; every video reports its main level (most shot-seconds), the chapter report counts
videos per main level and the share at L3+, and below the target names the video and the reason. B, inside a video: "scene plan
ke hisaab se kisi video ka kuch hissa L2 ka ho sakta hai aur usi mein koi baat L5 se dikhani ho sakti hai; poori video ek
level ki bane, ye zaroori nahi"; the level is per shot, L3+ where the content allows, L2 only where it shows the point better
with the reason on the shot; no video is blocked for its level. **The pace** is the visual-change rate (block or camera
change): micro biology 3–5 s, engineering and physics 10–20 s; VG-01 checks it and the director adds camera moves where the
picture would hold longer.

**The visual grammar** (`bie/brain/rulebook/visual_grammar.json`, VG-01…VG-11 on top of the benchmark's B-01…B-12): one topic
one 3D world with the camera moving between parts; labels as code text with leader lines; inside by cutaway or exploded view;
size by scale comparison; equations step by step beside the picture; self-drawing graphs; split screen for comparison; flow for
processes; one dark background, one accent per concept, one camera language; a lit timeline for history and polity, maps only
through the licence gate's map rule; a 2D guide character only where topic and level ask. Plus **W-01**, the wording rule, as
a soul.py check with the word list in the rulebook.

**Three PRs.** Part A (the code director: ladder, grammar, W-01, capability levels and blocks, `bie/brain/shots.py`, the
offline proof on v3, VM job 1 = the W-01 wording patch on v3 at ₹0) — done 26 October 2026, IMPLEMENTED (STATUS, "Task 046 ·
Part A"; VM job 1 done 26 October 2026: v3's five book-pointing beats rewritten and reviewed at ₹0). Part B (blocks as code with
frame checks and demo clips — the L4 blocks `cutaway`, `exploded_view`, `flow_arrows` demoed on a procedural Earth wedge and bar
magnet, Navin 26 October 2026 — route A three.js through Remotion and route C Blender models in the same block, the eSpeak
placeholder voice driving the timing, the epithelium family segment of v3 rendered in CI, cost table, 24-rule table shot by shot
with frame numbers, a ≤ 720p review copy on `blindtest-results` and the review page) — done 26 October 2026, IMPLEMENTED (STATUS,
"Task 046 · Part B") — then stop for Navin's verdict.
Part C after the verdict (fixes, all of v3, the head-to-head VM job 2, seekh → BIE). Status words: IMPLEMENTED until Navin
says ACCEPTED.
Navin rejected Part B (26 October 2026). Before Part C, the **one-shot quality test** (draft PR #76): one shot (b37.2) made
two ways — Route 1 a studio-grade Blender recipe, Route 2 an AI still from Codex through the ChatGPT plan moved in 2.5D by BIE
code — judged side by side with the benchmark, with LOOK-01 (a reviewer with image input, advice only) in the rule table.
Both routes done on 26 October 2026 (LOOK-01: Route 2 7.0 “same class”, Route 1 5.3 “close”; STATUS, "Task 046 ·
One-shot quality test"); stop for Navin's verdict.

**Part C (Economy), Navin's decision of 27 October 2026, in his words: "B DEFAULT KE SATH KAHANI WALE HISSON MEIN C."** Every
economy part is a build-up canvas with L3 touches (B) by default; a story part with actors in a place (a shop and its buyers, a
bank and its borrowers, a factory and its workers, a port, a farm) is an L3 world (C); a B shot reports as "L2 + touches", a C
shot as L3; the 90–99 % L3+ target stays a target, never a blocker. CC0 and CC BY only for lesson assets, W-01 holds, lesson
content is made only by BIE, keys and the cost guard as CLAUDE.md; maker Codex on the VM at ₹0, reviewer on the free Google
key, any paid call capped at ₹50 and listed. The economy kit of the asset intake (27 October 2026: the build-up canvas, the
story graph, the 2.5D world, the canvas rules CV-01…CV-12 measured on 20 reference videos, the director card) joins BIE, one
PR per piece (`task046c-…`, merged only when every CI check is green): **(1) the kit inside BIE** — the blocks in the toolbox
bundle, the compilers `bie/brain/canvas.py` and `bie/brain/video/world.py`, the danda fix in `timing.py`, one caption place,
Twemoji and Font Awesome Free as CC BY 4.0 icon sources through the licence policy with the credit roll — done 27 October
2026, IMPLEMENTED (STATUS, "Task 046 · Part C (Economy), PR 1"); **(2)** the director's canvas (B) and world (C) modes: the
subject profile picks the canvas default, a story part with a place that has a kit goes to world mode (else canvas and a
missing-capability line), the AI step writes the plans from the director card through the SectionRunner and the cost guard, a
refused plan goes back with the exact code error (no reviewer round for layout), first-try passes and rounds counted per part
— done 27 October 2026, IMPLEMENTED offline with the fake maker (STATUS, "PR 2"); **(3)** world kits for the chosen video's places only, the rest logged missing; **(4)** render speed: parallel chunks in CI
joined to one MP4, static layers pre-drawn, no per-frame SVG filters, a 5–8 minute video in under 60 minutes wall-clock,
measured before and after — done 27 October 2026, IMPLEMENTED and measured (0.62 → 0.26, 0.86 → 0.30 and 1.61 → 0.37 s a frame; a
6-minute video in about 12 minutes wall-clock on 8 runners; STATUS, "PR 4"); **(5)** ONE real video from Navin's sample economy chapter (the PDF on `blindtest-inputs`;
understand → lesson → one video with both story and graph parts → plans by BIE, B default and C for the story parts →
compile and check → 1920×1080 in CI, silent with captions; the full MP4 in CI artifacts, a ≤ 720p review copy on
`blindtest-results`, the review page with each part's mode and level, first-try passes and rounds, AI ₹, render minutes,
missing world kits and the credit lines), then STOP for his verdict. The kit is INTEGRATED only when the real chapter's plans
flow through it into a rendered video; nothing is ACCEPTED before the verdict.

**Addition to Part C, Navin, 27 October 2026, in his words: "in videos se economics padhane ke tarike mein ek cheej daalni hai
ki economic concepts ko explain karne ke liye real world mein apply karke samjhao, jaise demand pull inflation wale concept
ko dukandar, bazar, log, sugar wale example se samjhaya tha."** Built into the director/script PR (PR 2), before the real
run: **(1) the teaching method** — `teacher_examples.json` 2026-10-27.1 carries `real_world_application` (every economics
concept is first APPLIED in an everyday Indian situation, then named: a place such as a bazaar, kirana shop, mandi, bank,
factory, petrol pump or farm; actors such as the shopkeeper, buyers, farmer, worker, bank, RBI or government; real goods or
money such as sugar, onion, petrol, a salary, a loan, an EMI; numbers that change, ₹50 → ₹65, buyers 2 → 12 → 3; the story
runs the mechanism step by step; the term comes after the story, "isliye ise demand-pull inflation kehte hain"; then the
book's definition; then one line on where the learner meets it in real life); `content_types.json` 2026-10-27.1 gives every
definition, cause_effect and process item of an economics chapter the required unpack slot `real_world_example` (place,
actors, goods, numbers before → after, steps each mapped to a link of the concept's mechanism, the naming sentence, the
real-life link); **(2) code checks, no extra reviewer round** — S1-16: the slot is filled (a place, an actor, the goods, at
least one number that changes, two or more steps with their mechanism links, the naming sentence, the real-life link);
S2-08: in the script the item's example beats come BEFORE the beat that names the term and carry its numbers; the existing
reviewer's checklist carries both rules and checks that the example is economically correct and fits the learner's level
(UPSC: the real Indian link, for example repo rate → home-loan EMI, only from the book or a dated source); **(3) the
director** — the example's beats of a concept are that part's STORY: world mode (C) when a kit exists for the place,
otherwise B with crowd, value and icon elements; the missing-capability log lists the places without a kit (a petrol pump
is now a known place); **(4) proof before the real run** — the understanding and script steps run again on the sample
chapter and Navin sees, per concept, the example BIE chose (one line each) with the check results and the first-try
counts, in MAP.md and SCRIPT.md; then the video as planned. Locking a good example into `explanations.json` stays Navin's
decision (the lock tool).

**Navin's decisions, 29 October 2026, in his words (recorded the same day; STATUS "Navin's decisions of 29 October 2026"):**
1. **Lock v1's examples.** "V1 ke sabhi examples lock ho. Jo cheejen BIE tayar kar rha hai wo to sabhi cheejen iske record
   mein honi hi chahiye tabhi to seekhega aur cheejen khud ke paas hone se AI par nirbharta kam hogi." Done with
   `tools/lock_explanations.py --what examples`: the real-world examples of the 11 of v1's 13 items that carry one (the two
   `facts_numbers` items take none by S1-16) are locked in `explanations.json` 2026-10-24.2 (place, actors, goods, numbers,
   steps, the term after the story); their narration wording is NOT locked (it waits for the narration work; `narration_locked`
   false, the version recorded). BIE reads the library first: an item whose term is locked gets the example by code and the AI
   is not asked for it; `MAP.md` and `SUMMARY.json` count library hits against AI examples. `docs/bie/CONTRACTS.md` lists every
   record a run writes and how a locked item points back to its run.
2. **PRs #75 and #76** closed with a comment naming what replaced them; their branches stay as evidence.
3. **One-shot test: Route 2** (an AI still made through the ChatGPT plan, moved in 2.5D by BIE code) is chosen for science
   hero shots. Images generated through the ChatGPT plan may be used in lessons, with the provenance recorded on the asset
   ("generated by BIE through the ChatGPT plan", the prompt, the date): `licence_policy.json` → `generated_images`,
   `tools/vm_image.py`.
4. **Licences, Navin's yes** (`licence_policy.json` 2026-10-29.1): india-code allowed with the source acknowledged
   (s. 52(1)(q)); gmt-earth-relief (SRTM15+) allowed with the citation; bodyparts3d allowed as CC BY 4.0 with the credit, as
   its licence page states; hipparcos: yes given, but ESA's commercial terms still apply, so it stays out of lessons until
   ESA's terms are checked and the Yale Bright Star Catalogue (public domain) is the default star source; India's political
   boundary: yes on the condition the law sets, so Natural Earth's India-view file is approved only after a side-by-side
   check against the Survey of India political map, shown to Navin with the review; Remotion: Navin runs a one-person
   company (26 October 2026), the free licence applies, the open decision is closed.

**Navin's verdict on Money v1, 29 October 2026, in his words:** "achha laga ki us concept ko real world example se samjhaya
gaya ... thoda kaam hume explain krne ke jo text lines screen par dikh rahi hai us par karna padega yaani teacher ki naration
uske sentence aise poore ho ki banawati na lage aur cheejen samjhane ki process us par depend hai to unka complete tarike se
istemal hona jaruri hai ... baaki kaam ki disha theek hai, is type ke outputs se economy samjh aa jaayegi bacho ko." He also
asked to see, for every video, which lines of the book it taught, so he can judge completeness. The direction (B default, C for
story parts, the real-world rule) is confirmed; nothing is ACCEPTED yet. **The work after it (works A to E, one PR per piece,
STATUS section "Navin's verdict on Money v1 and the work after it"):** A, on-screen text as complete phrases the narration
explains and narration that speaks like a teacher (CV-13 to CV-16, S2-09; v1 run again through BIE with the before/after on
its page; then v1's locked examples get their narration wording locked); B, "which book lines did this video teach" on every
review page, by code, with the lines not covered in red and a chapter page; C, the whole Money chapter through BIE (the five
failing scripts fixed in BIE first, then plans, renders, review copies and pages for every passed video; library hits against
AI calls; ₹50 cap on paid routes); D, the video path's formats locked (schemas with ids and versions, validators at every
section boundary, the voice fields reserved for Task 047, the fields the game and the notes will read, the change rule); E,
the canvas section's preflight without a reviewer route. Then STOP for his verdict.

**Navin's verdict on the whole Money chapter, 30 October 2026, in his words:** "Hum level 2 ki videos bna rahe hai phir bhi ek
hi setup use kare hai wahi bank 4 admi aur screen par ubharta text on boards ... its not an engaging video"; "Agar puri video
mein sirf text hi text screen par dikha to video, video nhi ek book ban jaayegi"; "jo bola ja rha hai screen ke visuals se wo
baat clear ho ... visuals tarike se user ko teacher ki baat aankhon ke jariye dimag tak pahunchate ho, is parkar se naration ka
scene plan bnana hai". The timeline was only an example: "kya pata dusre pages mein kya naya aa jaaye use present karne ka tarika
... bie ko khud sochna padega". "yuan milestone compulsory wali line ke liye reject krne ki baat ko cross se darshaya ja sakta
tha"; "shershah suri ke paise ka jikr aaya to year, shershah suri ki photo aur uske mohar wale sikke ka photo yeh to common sense
hai ... bie ne jo duniya bnayi hai uske bahar sochke wo cheejen ikathi hi nhi kar rha". Page 2: "dekho kaise icons ka use kiya ja
rha hai khud samjh aa rha hai ki neeche likhe text ka matlb kya hai". "background mein ek check hai, visuals par to yeh cheejen na
dikhe". Nothing is ACCEPTED.

**Part D1 (branch `task046d-visual-thinking`, one PR; STATUS "Task 046 · Part D1"): the director's dikhane ki soch, the needs
list and the gathering of things.** (A) Before any layout, the canvas section writes per beat the idea, the relation from a
closed list (`bie/brain/rulebook/visual_verbs.json`, Navin adds entries), the things, people and places, what is seen and on
which word; the picture type is decided by code first (the book's own diagram or table is drawn as itself; then the card part's
type; then the maker); screen text is a name or a short phrase; the dikhane ki list of every video is a page Navin sees before
the render; the canvas director reads `visual_grammar.json`. (B) The maker names things and code finds them in the full icon
index and the asset library (synonyms, Hindi, emoji names; religious symbols only when asked); `needs.json` records each thing
found nowhere; a fetch step in GitHub Actions brings images from open sources the licence policy allows (CC0, PD, CC BY with
credit; never BY-SA or NC), licence-checked, tagged and credited, into the shared library the next run reads first; a source
that needs a key is Navin's to approve (it is a secret); real people stay under card rule 8 (historical figures such as Sher
Shah's portrait are Navin's decision; coins and objects from CC0 museum collections are fine); missing kits and blocks go to a
missing-capability log for Part D2. (C) No world by keyword: a world only for a story with actors at a place taken from the
beat's own example. (D) Code checks D1-01 to D1-06 (a non-text thing on every beat's words, no text-only screen over 10 s, short
phrases on a 2 × 28 board, every book picture drawn, never the same kit in two consecutive parts, caution and fact-check lines
never on screen), a per-video report, and LOOK-D1 (one still per part judged by the reviewer route under the cost guard, report
only). (E) Proof: the director run again on Money v2 and v4 with the narration locked, rendered, before/after pages and the
dikhane ki list published, measured (bank + shop share, distinct icons, text-only time, book pictures, first-try pass, rounds,
tokens, ₹ per page), nothing that passed before broken. Then STOP for Navin's verdict. **Part D2** builds the missing kits and
blocks the log names.

**Part D2 (Navin's verdict on the D1 videos, 1 November 2026; branch `task046d2-process-saanche`, one PR; STATUS "Task 046 ·
Part D2"):** "bie ne ek duniya bna li jaise bank shop par usko jyo ka tyo use kiya, baat ho rahi hai kapda khareedne ki namak
khareedne ki aur wo wahi cheeni ko show kar rha hai"; "process show nahi ho rahi hai, like upi payment ka jikar hai shop par, par
agar wo visuals se clear ho jaise scanner phone scan, tab maja hai"; "mera meaning hai ki visuals dekhkar concept clear ho aur
user narration se connect kar sake". (A) Story goods from the story: no hard-coded good; the shop's stock, the bags and the
pans are the beat's things; a thing no source has goes to needs.json. (B) Kriya ke saanche: hand over, pay and get change,
barter with the "do they both want it?" moment, UPI (QR stand, phone scan, paid, received), card tap, cheque (written, handed
to the bank, balances change), coins counted to a limit meter, refuse (head shake, cross), accept (nod, tick), count; in world
and canvas; code does the timing, the camera moves in and back out; the visual-idea step picks a template per beat; a new
process goes to the missing-capability log. (C) Characters: actors about a quarter of the frame tall or more, hands holding
things, a phone in hand, moods, one main character per video. (D) Layout checks in every mode: no overlap, one short label at a
time in a world with numbers on objects, a reserved subtitle zone, frame fill. (E) Meaning checks: every relation of the
dikhane ki list realised (a refusal puts a cross on that thing), a struck value with an arrow only for the same quantity, change
by the change template, icons that fit era and concept (reported). (F) Better pictures: Fluent Emoji 3D (MIT, pinned, credited)
and BIE's own coins, notes and objects, clearly not replicas (RBI's rules recorded). (G) LOOK-D2: per beat noun and relation,
"visible? happening?", the score from those answers, report only. (H) Sound effects deferred to Task 047. (I) Proof: Money v2
and v4 again with the narration locked, rendered, pages and the dikhane ki list, measured against D1 (LOOK 5.25, worlds 3.6,
boards in world parts, overlaps, relations realised, elements under the subtitle strip, text-only time, distinct icons,
first-try pass, rounds, tokens, ₹ per page), nothing that passed before broken; then STOP for Navin's verdict.

**Part D3 (Navin's verdict on the D2 addendum proof, 3 November 2026; branch `task046d3-general-fixes`, one PR; STATUS "Task
046 · Part D3"):** "better than D1 ... but not accepted: frames often nearly empty with small icons and tiny labels; the shop
world still hosts non-shop scenes (v6 mints, British Act, Mumbai bank); one gold "bank" coin for every coin; salt shaker for
salt; $ bag for digital money; wrong objects in v8 (envelope, box); long tables (v2 ~2 min, v6 period table twice); overlapping
labels (v4 3:50)." His answers: no metaphor drawings (abstract ideas through their concrete example or a diagram; the coder draws
only real objects); a GENERAL "parts of a whole / unit conversion" block for every subject; BIE's notes unlike RBI designs but
recognisable, a large BIE-drawn note with labelled feature positions allowed as a diagram. Next, in his words: Claude (planning
chat) makes hand-made DEMO videos of Money v2, v4, v6, v8 with BIE's workflow, labelled "Claude's demo, not BIE output"; what he
passes becomes BIE's rules and saanche; "Until then do not change the visual process. Meanwhile: fix only these general issues
(minimum on-screen text size readable on a phone, no world for a place that is not that world, label overlap in every mode),
then start the render/player and one-button plumbing (Task 048). Stop for review at the end with the single report file."

**Navin's process decisions, 30 October 2026 (also in `CLAUDE.md`):** (1) **Learning track**: from YouTube reference videos
Claude may make demos, each labelled "Claude's demo, not BIE output"; they never go into `tests/fixtures/passed_outputs/` and
are not a BIE capability until BIE makes the same kind of video itself. (2) **Fast track to one button**: section by section,
ask Navin what he expects from the section, then build it. (3) **Caution and fact-check lines** are background checks, never on
screen.

**047 · Voice** — extend Section 14: tested natural voices including a cloned voice (Navin chooses by ear);
word timestamps drive the animation; close the AUDIO reconciliation.

**048 · Render and interactive player** — real Remotion render through the COMP compiler in the cloud, frame
checks (Section 16 video QA and a reviewer AI); the same code as an interactive player (pause questions,
tap-to-explore).
First slice (3 November 2026, branch `task048-render-checks`; STATUS "Task 048 · first slice"): the text check on every render
(texts under 36 px and texts on each other, measured on the drawn frames, in the report), respec before a render (the plans
compiled again with the current code), and one VM chain job from the book to the canvas director's video specs
(`--with-canvas`). Next slices: the interactive player, the real Remotion render, the Section 16 video QA and a reviewer AI on
the frames, the coder and the render in the one chain.

**049 · Game** — the Section 15 decision (one engine), the builder, the bot playtest on a phone screen, and the
book world that joins chapter games as levels.

**050 · Notes** — the full summariser design: question-based slides in three depths, "kitaab mein nahi bataya
gaya", source pages, "book says" separate from "latest update" (link and date checked), code-drawn
infographics, slides and PDF; an engine the summariser app can reuse.

**051 · One-button software and review page** — extend the Section 18 operator app: upload a book, run every
section under the cost guard, then watch, play, read and give a verdict in Navin's words; fail comments become
rules Navin approves; passes lock examples with their process records.

**052 · Real test** — the tissue chapter plus one chapter per content type, end to end; Navin decides the heavy
or light method; then cost optimisation (batch, caching, locked blocks) and, later, BIE's own model.

**Gate 1:** one BIE run turns the tissue chapter into video, game and notes; Navin judges the whole package;
the real cost per page is read from the ledger and compared with the dashboard bill.

### Agreed on 3 November 2026 · Phase 1 end to end on the new showing engine

The agreement is `docs/vision/AGREEMENT_2026-11-03.md` (read it before any BIE work). Goal: one button turns a book
PDF into a review page with videos, notes and a game for its chapters, every section connected and running, on the
showing system of the Money v2 demo ("yeh huyi na baat"); quality is not final in this phase. Claude works in as many
PRs as it needs and merges on green itself (Navin, 3 November 2026). Target 22 November. This reshapes how Tasks
047–052 are built; their goals stand. Parts:

- **A · The showing engine inside BIE** — the v2 demo's engine, characters and drawings rebuilt as BIE's video engine
  (`bie/brain/video/engine/`), on BIE's existing render path: the same window API as the preview page, the chunked CI
  render, the text audit. One renderer only; the old canvas/world blocks keep rendering the old specs until the new
  engine passes part F, then are retired explicitly. The Money v2 gold example as code
  (`bie/brain/gold/money_v2/`, `tools/gold_money_v2.py`), labelled Claude's demo, never a passed output.
- **B · The slots** — versioned schemas in `docs/bie/CONTRACTS.md` with validators: **B1** saanche (a parametric
  drawing function + manifest + CI still + a searchable library; the demo's drawings and Fluent Emoji as first
  entries), **B2** the scene-plan language (the vocabulary as JSON, a compiler to the engine spec that refuses with
  the exact error, checks: cue words exist, no overlap, the subtitle strip clear, the text floor, nothing >2 s
  without the thing being shown, dikhane-ki-list coverage, valid saancha parameters; the v2 plan as the gold
  example), **B3** the game mechanics (five, a level format, phone-friendly, extending `bie/brain/game*.py`),
  **B4** the notes pages (one question per page, extending `bie/brain/notes*.py`).
- **C · BIE's AI writes** — narration rules with the v2 gold script as the example; the director writes scene plans
  (Codex on the VM) in the plan language; the coder writes new saanche; the AI writes the notes question lists and
  the game plans and levels.
- **D · Voice (interim)** — Chatterbox Multilingual (MIT, pinned) with Navin's reference clip, pitch −2 semitones,
  an STT check per sentence. The clip only from a private VM path or an Actions secret, never the public repo;
  Navin's yes is needed first; until then, captions only.
- **E · One button** — one workflow + the operator app button: PDF → understanding → narration → scene plans →
  voice → render → notes → game → one review page per book; chapter by chapter, resumable, under the cost guard.
- **F · The decision test** — BIE makes Money v4 by itself end to end on the new system (nothing hand-made); one
  page: v4 beside Claude's v2, the notes, one game level, and the numbers (said=shown ≥ 95 %, text-only seconds,
  overlaps 0, broken renders 0, first-try rate, rounds, tokens, ₹ per minute and per page); the report in
  `docs/roadmap/reports/`; STOP for Navin's verdict.

## Phase 2 · Every kind of subject

- Chapters from other subject families (history, mathematics, geography, law and more), then full UGC NET
  books: Navin and the reviewer AI review, rules lock, libraries grow per subject; real cost and time per page
  measured from the ledger.
- Model choice per section by test on the locked chapters.
- Navin's "gold lessons" are BIE outputs he passed; story mode for suitable topics.
- Bigger building-block library; the asset intelligence layer (Wikimedia Commons and other open sources, licence tracking, SVG part tagging, restyling, cache).
- Auto-repair of failed renders and QA; quality benchmark.
- One full ~300-page book end to end.
- **Gate 2:** students prefer a BIE lesson to a normal class.

## Phase 3 · Course factory

- Course assembly (book → modules → chapters → lessons → videos → quizzes → revision) and multi-book reconciliation.
- Six languages: English, Hindi, Hinglish, Tamil, Marathi, Spanish.
- Reuse memory: retrieve and adapt proven lessons, scenes and blocks.
- Admin dashboard (extend the Section 18 operator app); batch scheduler, parallel cloud workers, checkpoint and resume, cost dashboard.
- **Gate 3:** 4–5 books of ~300 pages processed in one day.

## Phase 4 · Launch

- Publish to the learner app; family subscription with per-profile access and device-based pricing.
- Security, tenancy, secrets, deployment and final acceptance.
- **Security hardening before launch** (Navin's decision, 20 October 2026: development speed and quality first, full security once the product is ready):
  - Review repository visibility (public now for free CI); move to private if the code or plans need protecting.
  - GitHub branch protection with required checks, so nothing reaches `main` without green CI.
  - Signed release manifests: every shipped file fingerprinted, and the deployed build verified against it (the right kind of anti-tamper seal).
  - Classify the remaining Section 15 GAME, AUDIO and EVAL runtime seals: keep real protections (sandbox, vendored-library integrity), turn freeze-only checks into recorded provenance.
  - Keep the BIE engine server-side; protect learner-facing content with account-based access and licence terms; secrets audit.
- Then the public self-serve tool.
