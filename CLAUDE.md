# CLAUDE.md — Book Intelligence Engine (BIE)

Read this file first, then:

1. `docs/roadmap/STATUS.md` — where we are right now and the current task.
2. `docs/vision/VISION_SPEC.md` — what Navin wants to build and why (product vision).
3. `docs/roadmap/ROADMAP.md` — phases, gates and the task list from Task 037 onward; the working order now is "Agreed on
   23 December 2026 · Raasta 2", and `docs/roadmap/KAAM_REGISTER.md` is the master list of every task.
4. `docs/bie/BIE_MASTER_SPEC.md` and `docs/bie/ARCHITECTURE.md` — the original engineering constitution.
5. `docs/vision/AGREEMENT_2026-11-03.md` — the agreed understanding of 3 November 2026 (after Claude's Money v2 demo): parametric saanche, the three-layer showing system, the teaching book per subject, the plan to 22 November. Newer than the files above where they differ.
6. `docs/roadmap/NIYAM.md` — every rule of the script and the film in one place, with its state (decided or still open), how it was decided and Navin's words. Read it before asking Navin anything about a rule; a decided rule is not asked again.
7. `docs/roadmap/MISSION.md` — the one list to the goal (Navin, 1 January 2027): eighteen works, each with what BIE will have, what he will see, and where it stands. Every report names the work it belongs to.
7. `docs/roadmap/ISTEMAL.md` — the istemal register (Navin, 21 December 2026: "kya fayda ... jab wo use hi na kare system jab unki jarurat ho"): which BIE code real VM jobs ran, and what was built but never ran. Read it before building anything new: reuse what runs; wire in or retire what does not. Remake it from new runs with `python -B tools/istemal.py --runs <run folders> --out docs/roadmap/ISTEMAL.md`.

## The owner

- Navin (GitHub `SEENAV01`) owns BIE. He runs an online coaching and directs the work through AI; he is not a programmer.
- Talk to him in simple Hinglish. Keep it short and honest; never inflate progress.
- Before each task, show a short task card: what will be built, what he will see, how we know it is done.
- After each task, show real output (a script, a video, a game, a report), not only test counts.
- He works from a tablet and a low-end 4 GB laptop. Never ask him to run builds, tests or renders locally; do heavy work in the cloud workspace or GitHub Actions.
- Decisions that are his: product scope, which book or subject first, model choice after the blind test, budget, teaching-quality verdicts, approval of security-sensitive changes and of process changes such as the fast lane.

## The product in one paragraph

BIE turns any book or PDF into a complete, world-class course: cinematic animated video lessons with
narration, a playable revision game from the same lesson, and assessment, for learners from class 1 to
postgraduate and competitive exams, in six languages, at a scale of 4–5 books of ~300 pages a day. BIE is an
orchestration "teaching operating system": it owns the teaching method, structure, checks and rendering, and
uses AI models (Claude, GPT, Gemini, local) as replaceable engines through `bie/model_gateway/`. No raw
Book → LLM → Remotion shortcut.

## Current reality (October 2026)

- The productized pipeline runs 11 stages end to end: SOURCE → DOCUMENT_INTELLIGENCE → KNOWLEDGE → PREREQUISITE → MATH → REASONING → PEDAGOGY → DIRECTOR → VISUAL → ANIMATION → SCENE_IR.
- Live AI connections exist (Task 038; runs only in GitHub Actions). The 11-stage pipeline's thinking stages still run on regex and fixed templates; the new brain (`bie/brain/`, Tasks 039–042) runs AI sections through one section runner and is being merged into the old engines (`docs/roadmap/TARAZU.md`).
- Keys (Navin, 22 October 2026): never use the Anthropic key; the GPT API key is off; only the Gemini key through AICredits until ChatGPT Pro is connected. Every live brain run goes through the cost guard (`max_inr`, preflight, estimate).
- There is no AUDIO stage in the pipeline, and VIDEO_CODE → COMPILE → RENDER → QA and the GAME stages are not wired after Scene IR.
- Phase 1 (from 21 October 2026) builds BIE into an AI tailored to Navin's vision, section by section, judged as one whole system; read the Vision Spec section "Agreed on 21 October 2026" and the ROADMAP section "Agreed on 22 October 2026" (BIE is the system between Navin and AI; the five points; Tasks 043–052) before any BIE work.
- Claude builds BIE; lesson content (scripts, scenes, videos, games, notes) is made only by BIE, never by hand.
- **Claude as BIE's script writer (Navin, 26 November 2026: "tumhe hi script writing ke kaam mein baitha deta hun vm ke
  raaste se"; "mujhe hubahu tumhare jaisi script chahiye").** The chapter script (and later the understanding and the
  plan before it) is written by Claude Code on the VM, signed in with Navin's own Claude plan (`sudo bie-claude-setup`),
  never with an Anthropic API key: jobs with `"maker": "claude"` run `tools/vm_claude.py`, which works through the
  skill `.claude/skills/bie-script-writer` (Navin's words, the gold standard's way, the self-check
  `tools/script_writer_check.py`) and BIE's own format and checks. Films, pictures, voice, games and notes stay with BIE
  and Codex. A script Claude writes outside that route (in a chat) is a labelled demo, not BIE output. The writer's
  new memory comes back as `YAADEIN_NEW.md` in its run folder and is folded into the skill by a reviewed PR. The writer
  is the chat Navin taught (his correction of 26 November), on the VM as a locked copy of its own file (27 November,
  "Raasta 1"): Claude refreshes it after his verdicts with a `studio` job of stage `copy`, which keeps every earlier
  copy and installs the new one only when it passes its test; the chat's words never go into the repository unlocked. From 20 December 2026 (Navin, after the blind four-heading test of Chapter 12: "abhi ke liye option 1 yaani naya
  writer") the production writer is a new session per heading (job field `fresh`), 70 % cheaper and as good or better;
  the lean way (`lean`) follows once it is made strong; the taught chat stays recoverable. The approved writer keeps its quality and should cost less (NIYAM S-18, Navin, 18 December 2026): savings come from
  how its work is run (fewer turns, one message, code applying edits, caching), never from cutting its session, memory,
  model or reasoning; a change is tried on an isolated copy, judged blind on whole headings, and needs his quality verdict.

## How work is done

- One task at a time, as listed in `docs/roadmap/ROADMAP.md`. Branch `task0NN-<slug>` from current `main`; open a PR; never commit directly to `main`.
- Claude merges a PR itself once all its CI checks are green (Navin approved this on 19 Oct 2026). A red check is diagnosed, never merged around.
- Never force-push, rewrite published history or delete branches you did not create.
- Update `docs/roadmap/STATUS.md` in the same PR when a task changes state.
- Before pushing from a shallow clone: `git fetch origin main` and rebase if needed.
- **Seekh → BIE (standing approval, Navin, 23 Oct 2026; replaces the narrower "seekh → code").** After every live run, Claude uses what the run taught to build whatever BIE needs to make what Navin wants at the quality he wants, and to make it cheaper: any code, architecture, tools, libraries or resources. Build what is missing, improve what exists, and move work from AI to code wherever code can do it; code checks for repeated reviewer findings are one part of this, not the whole. No need to ask first. Every change ships with tests, must not break any output that passed before (re-checked against the earlier passed outputs in `tests/fixtures/passed_outputs/` before it is merged), and is measured before and after (quality, first-try pass rate, rounds, tokens, ₹ per page). `docs/roadmap/SEEKH_LOG.md` is the running log: what each run taught, what changed in BIE, and the measured effect; every run report lists the changes. Still Navin's to decide: security-sensitive changes, budget, teaching-quality verdicts and locking accepted examples.
- **Learning track (Navin, 30 Oct 2026).** From a YouTube reference video Claude may make a demo to learn a way of showing
  things; every demo is labelled "Claude's demo, not BIE output". A demo never goes into `tests/fixtures/passed_outputs/` and is
  not a BIE capability until BIE makes the same kind of video itself, through its own sections.
- **Fast track to one button (Navin, 30 Oct 2026).** Section by section: before building a section, ask Navin what he expects
  from it (in his words), then build it to that.
- **Decision cards (Navin, 5 Nov 2026).** In his words: "kaam ke beech mera faisla chahiye ho to AskUserQuestion se 2–4
  options wala card bhejo, sujhaya option pehle "(Recommended)" ke saath, taaki main tap karke chun sakun. Jo kaam faisle
  par nirbhar nahi, woh pehle poora karo; card uske baad. Badla ja sakne wala faisla ho aur main jawab na doon, to sujhaya
  option lekar aage badho aur report mein likho. Paise, security aur quality verdict mere bina kabhi nahi. Kaam ke beech
  mera bheja message naya kaam nahi hai: use chal rahe kaam ke saath padho aur kaam mat roko, jab tak main "ruko" na kahun."
  So: a decision that is his goes to him as a tappable card (2–4 options, the recommended one first); work that does not
  wait on it is finished first; a reversible decision left unanswered proceeds on the recommended option and the report
  says so; money (budget, paid routes), security-sensitive changes and quality verdicts always wait for his answer; a
  message he sends mid-task is read into the running task, and only "ruko" stops it.
- **The gold-standard script (Navin, 26 Nov 2026).** In his words: "ab hmare paas gold standard namuna script hai to wo
  sabhi niyam jo pdhane se script se jude hai uske hisab se taya hone chahiye". The 11.6.3 rewrite he passed
  (`bie/brain/namuna/script_11.6.3.json`) is the gold standard for the teaching script: every script rule is set by it,
  a rule that would send it back is changed (never the namuna), and `tests/test_studio_script.py` (KahaniPehle) fails
  if any script check rejects it.
- **One list of rules (29 Nov 2026).** Every decision on a script or film rule goes into `docs/roadmap/NIYAM.md` in the same PR that records it in `docs/roadmap/STATUS.md`, with the date and Navin's words. Before asking him about a rule, check that file.
- **Reports and disagreements (Navin, 17 Dec 2026).** A progress report says, in simple language: (1) what was attempted,
  (2) what actually worked, (3) what failed, (4) the measured improvement, (5) the working output or evidence, (6) what
  remains, (7) the decisions genuinely needed from him; related decisions are put together. His decisions also include
  strategic direction, licence uncertainty, privacy-sensitive changes and other consequential changes. When Astra and
  Claude disagree, Claude weighs the evidence, runs the experiment that settles it and explains the difference; neither
  AI's recommendation is accepted automatically. No needless documents or repeated planning talks.
- **Research and invention, always (Navin, 17 Dec 2026).** Research, experiment, innovation, invention, independent
  reasoning and measured improvement are a permanent part of BIE's work, not a phase. Courses and books are starting
  points: for each relevant course Claude asks three questions, Application (what known knowledge improves BIE directly),
  Innovation (what combination with other fields and techniques solves a BIE problem better) and Invention (which unsolved
  BIE problem needs an original algorithm, representation, mathematical model, teaching method or engineering approach),
  and goes beyond the courses (papers, scientific literature, open-source work, new models, learning science, Navin's AI
  digest, Astra's research talks), checking sources, current capability, licences and evidence. A method is called an
  invention only after a prior-work review; no invention is forced where a known solution is enough. Important
  experiments are recorded in the research register of `docs/roadmap/SEEKH_LOG.md`, in proportion to their importance;
  failed experiments are kept as evidence. Production changes still come only through a PR, tests and, for quality,
  Navin's verdict. Each opportunity follows one loop (Navin, 17 Dec, 10:04): the problem, the baseline, existing
  solutions, alternative hypotheses, the smallest useful experiment, the measurement, failures and limits, comparison
  with the baseline, then integration where proven; promising ideas not yet ready are kept. Novelty, complexity or
  advanced technology is never evidence of improvement: educational effect, scientific correctness, reliability and
  measured gain are.
- **Capabilities before production (locked by Navin, 27 Dec 2026).** The order of work is ROADMAP's "Locked on 27 December 2026": close the
  open work, pre-production of one chapter for films, games and notes, the capability gap list and its reusable building, one or two small
  test slices, then the next subject's pilot chapter. No full film after 2.2d and 2.2f and no bulk or full-chapter production without his
  explicit approval; every fault found becomes a reusable module, rule or library upgrade.
- **Caution lines stay off the screen (Navin, 30 Oct 2026).** Caution and fact-check lines ("मान लीजिए", "illustrative",
  "the source does not say") are background checks: they live in the records and the review pages, never on the learner's
  screen (rule D1-06 in `bie/brain/rulebook/visual_verbs.json`).

## Engineering rules (binding)

- **Honest status words: seven maturity levels (Navin, 17 Dec 2026).** A capability is named by the highest level its evidence supports, and each level is claimed only with its evidence:
  1. IMPLEMENTED: the code exists, with tests.
  2. INTEGRATED: a real run's upstream produces its inputs and its downstream consumes its outputs on a real book.
  3. TECHNICALLY VERIFIED: code checks and tests pass on real outputs, and the earlier passed outputs still pass.
  4. SCIENTIFICALLY OR SUBJECT-MATTER VERIFIED: the subject content (facts, reasoning, directions, counts, equations) is checked against sources.
  5. FOUNDER ACCEPTED: Navin's verdict. The word ACCEPTED in records before 17 December 2026 means this level.
  6. LEARNER VALIDATED: evidence from permitted learners (understanding, retention, transfer, fewer misconceptions).
  7. PRODUCTION PROVEN: repeated success on unfamiliar material, real-device reliability, operational stability, failure recovery, measured cost, regression protection, security and privacy, and sustainable production performance.
  Older records keep their words; nothing is moved to a higher level without its evidence. A demo made by hand ("Claude's demo, not BIE output") is never counted as a BIE capability at any level; only what BIE makes through its own sections is. A simulated render is not a render; a test count is not product completion; synthetic providers prove execution, not quality.
- **Real-book proof decides.** A capability counts only when its real upstream produces its inputs and its real downstream consumes its outputs on a real book.
- **Preserve history and evidence.** `batches/`, `historical/`, `backups/`, `docs/evidence/` and the manifests under `manifests/` are immutable evidence. Earlier work is continued, never recreated from descriptions.
- **Reuse, do not duplicate.** Sections 14–18 already provide AUDIO (`bie/audio/`), GAME (`bie/game_engine/`), QA, EVAL and the operator app (`apps/operator/`, `apps/web/operator/`). Extend them instead of building parallel systems.
- **Build freedom (Navin, 22 Oct 2026).** To make BIE better, even beyond the five-point tarazu, Claude may write any amount of code (thousands or lakhs of lines) and add the tools, resources, code libraries and subject-specific libraries BIE needs (for example SciPy, RDKit, three.js). Nothing is left out because it is "too much". Everything joins the existing BIE (use, extend, or replace and retire explicitly); nothing becomes a separate parallel system. Guardrails: every new library is licence-checked for BIE's use (licence recorded), pinned and tested; every new part ships with tests and counts only when proven on a real book, with the same maturity levels (above); the cost guard and "reuse, do not duplicate" still apply, extending existing code is preferred, and a replacement retires the old code explicitly (evidence is never deleted); this rule does not widen what is Claude's to decide: security-sensitive changes, budget and quality verdicts still need Navin's yes.
- **Working source** is `bie/`; applications are in `apps/` (`api`, `android`, `operator`, `web`); `app/bie` is compatibility code only.
- **Secrets** come only from environment variables or GitHub Actions secrets. Never write keys into the repo, logs, evidence files or chat.
- **Fail closed, but stay light.** Keep checks that protect correctness; do not add new sealed-review or binding-record ceremonies for ordinary tasks.
- **Source evolution (Task 037C).** Working source (`bie/`, `apps/`, `tests/`, `tools/`, `scripts/`) may change through reviewed PRs. The adoption ledgers still verify every original archive member and every recorded before-image byte for byte, but a working-source file whose bytes differ from its adoption record is reported as "evolved", not failed (`scripts/source_evolution.py`). Ledger-recorded evidence (`batches/`, `historical/`, `backups/`, recorded `docs/` evidence and before-images, `manifests/`, `metadata/`) never evolves, and a deleted working-source file still fails. The sealed compiler amendment chain authenticates the baseline copies in `docs/evidence/source-baseline-037c/` instead of the live files. Inventory checks that forbid new files inside some sealed folders (for example `bie/qa/`, `tests/qa_*`) and a few runtime identity checks in `bie/` remain; see `docs/roadmap/STATUS.md`.

## Tests and CI

- Python ≥ 3.11 (CI uses 3.13.5). Tests are mostly `unittest`; run focused suites for what you change, for example `python -B tools/run_task036_tests.py` for the Scene IR producer.
- The full canonical gate is `python scripts/integrated_check.py` (Linux, about 40 minutes); prefer letting CI run it.
- **Film lane (Navin, 11 Dec 2026, left to Claude as technical CEO: "Tum batao technical ceo kya karna chahiye"; "Ok go ahead").** A PR that changes only the film, eyes and book-reading code (`bie/brain/chhaya_film.py`, `studio_film.py`, `studio_player.html`, `aankh.py`, `picture_parts.py`, `part_spin.py`, `film_frame.py`, `sawaal_banao.py`, `imtihaan.py`, `reading.py`, `naam.py`, `ank.py`, `rang_kunji.py`; `tools/film_render.py`, `film_look.py`, `film_faults.py`, `film_build.py`, `film_check.py`), their tests and fixtures and docs, is merged once the film, look, reading and passed-output suites pass in the cloud workspace and the PR's quick checks (`offline`, `native-render`, `section16-regression`) are green; the canonical-regression gates then run on `main` (they run on every push to `main`). A red gate on `main` is fixed before any other merge. The VM runner, job validation, security, model gateway and workflow code never take this lane.
- Fast lane (Task 037B): a PR that changes only `CLAUDE.md`, `docs/roadmap/**` or `docs/vision/**` skips the three heavy gates (`post-dir-canonical-catchup.yml`, `qa-section16-combined.yml`, `section18-implementation.yml`). Any other change runs all three, plus the path-matched producer workflows. The heavy gates also run on every push to `main` and nightly. A newer push to the same PR cancels its older PR run.
- Rule FR-1 until F-08 is closed: one rerun per job is allowed only for the Section 18 independent browser gate failing with `CDP_TIMEOUT:Page.navigate` or `CDP_SOCKET_CLOSED:Page.navigate` before the first product assertion. Record every use with the run's "Section 18 browser failure" annotation in `docs/roadmap/STATUS.md`. Any other failure: stop and diagnose.
- Rule CI-2 (Navin, 23 Oct 2026): a CI job that is cancelled or times out before any test has run (the setup or install stage) may be rerun once, after its cause is written in `docs/roadmap/STATUS.md`. Any failure after tests have started: diagnose and fix, no rerun (FR-1's browser-gate case is the only exception until F-08 is closed). Flaky jobs are seekh → BIE work: their real cause is fixed in its own small PR.
- GitHub job logs and artifacts cannot be downloaded from the cloud workspace; read run, job, step and annotation data through `gh api` (REST). Each heavy job prints a failure summary as annotations (`tools/ci_failure_annotation.py`).
- Generated Remotion projects have no lockfile; CI and the M1 render runner resolve their npm installs as of the date in `tools/npm_before.txt`. Move that date only in a reviewed PR, after checking the "Remotion tree … canary" annotation.

## Historical files

`AGENTS.md` (Codex instructions), `BIE_CONTEXT_HANDOFF.md`, `docs/bie/CURRENT_STATE.md`,
`task_registry/continuation.json` and the root `CONTINUATION.json` describe earlier checkpoints (Sections
15–18 era). Their rules about preservation and acceptance still apply, but their "next step" text is
historical. The current position is always `docs/roadmap/STATUS.md`.
