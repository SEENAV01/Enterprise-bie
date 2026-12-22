# BIE ka kaam register (Hissa 1 aur Hissa 2)

Banaya 2026-12-22 (Navin, 21 December 2026, 22:06: "ek list nikalo ab tak ke kaam mein ... phir ek list aisi hi bnao minute se minute work ki"; 22 December, 07:22 aur card: "Register par kaam karo pooora focus hoke"). Page: artifact "BIE ka kaam register". Poora data (har function, check, PR): `kaam_register/data.json.gz`; likhe hue kaam: `kaam_register/kaam.json`, `kaam_register/aage.json`.

Har naya kaam shuru karne se pehle yahan dekho: bana hai? chala? kahan judega? (Hissa 2, kadam 0.2: register har PR par taaza.)

## Poorapan

- bie/brain ki Python files kisi kaam mein: 117/117; tools: 159/159; purane packages: 1777/1777.
- Functions: 8800 (bie/brain 2489); 21 December se recorded VM runs (23) mein chale: 679. Code check messages: 1018.
- NIYAM ke 97 rows mein 88 ka code-ghar likha (baaki demo aur BIE-output verdict rows).
- Samay-rekha: 526 merged PRs, 273 SEEKH_LOG entries.
- bie/brain files jinka koi function 21 Dec se recorded run mein nahi chala (82): ank.py, assets.py, band.py, canvas.py, canvas_director.py, cards.py, chapter_file.py, coder.py, common.py, content_types.py, cost.py, coverage.py, dikhana.py, director.py, engines.py, explanations.py, fake.py, fake_codex.py, film_review.py, formats.py, game.py, game_build.py, game_levels.py, game_runtime.py, ganit.py, gold/money_v2/__init__.py, gold/money_v2/builder.py, gold/money_v2/script_data.py, graph_data.py, hinglish.py, jeev.py, khel.py, khel_jod.py, khel_world.py, kitab_jaanch.py, lesson.py, level.py, look.py, mel.py, naam.py, naksha.py, notes.py, notes_pages.py, notes_render.py, pages.py, part_bend.py, prerequisites.py, pyq_bio.py, pyq_chem.py, pyq_math.py, pyq_models.py, reading.py, regression.py, rulebook.py, runner.py, saanche.py, shots.py, show_director.py, show_writers.py, soul.py, studio_dub.py, studio_game.py, studio_pyq.py, studio_student.py, taaza.py, tathya.py, understanding.py, video/box_rules.py, video/boxes.py, video/econ_graph.py, video/models3d.py, video/narration.py, video/render.py, video/saanche.py, video/screen_text.py, video/shown_said.py, video/showplan.py, video/text_audit.py, video/timing.py, video/world.py, visual.py, visual_thinking.py. Faisla: Hissa 2, charan 5.
- 12.2 aur 12.6 ki 13 filmon ki galtiyan kind ke hisaab se: molecule naam nahi liya (F-0a) 171; screen der tak ruki (A5) 66; kahan se aaya nahi dikha (E4) 64; bina bole chala (E8) 62; shabd ek doosre par / teer shabd par 40; anya 38; chalti cheez label ke neeche chhupi 30; screen ke shabd: koi table nahi (unshown) 24; bahut molecule ek saath 23; shabd zameen se kam alag (contrast) 19; phone khada: line toot-ti 17; move ki cheez kit se bahar 16; picture line ke level ki nahi 16; baaki unshown 14; MP4 khaali stretch 13; ginti: counter nahi (unshown) 12; bade shabd zyada 8; shots ki ginti / use sentence 6; raasta pin par khatam nahi (E1) 5; line kehti hai part, kuch nahi hila (K1) 3.

## Hissa 1: ab tak ka kaam

### 01 Neev: brain ka dhaancha

#### K001 · Section runner (runner.py)

- **Maksad:** L12 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-11-20
- **Kyon laaya:** Har section ek hi tarah chale: maker AI likhe, BIE ka code jaanche, reviewer AI dekhe, record bane (Tasks 039–042, 22 Oct). Navin: BIE system hai Navin aur AI ke beech (22 Oct).
- **Kya karta:** Ek step = ek section ka ek kaam. Maker ko niyam aur source deta hai, code checks chalata hai, reviewer se blocking/minor findings leta hai, 3 round tak patch karwata hai, har round ka process record likhta hai.
- **Kahan use hua:** Oct–Nov ke brain runs: tissue chapter (Section 1 aur 2), Money chapter (economy), studio ke purane stage. Dec ki studio jobs isse nahi chalti (vm_claude*.py apna loop chalate hain).
- **Darja (saboot):** 2 INTEGRATED (Oct–Nov). Dec film/tags runs mein nahi chala (ISTEMAL 0).
- **Haal:** Hai. Naye VM stages (script, tags, film, khel) iske bina chalte hain; runner purane brain sections (understand, lesson, director, visual, notes) ka dil hai.
- **BIE mein kahan, kab, kaise:** bie/brain/runner.py · SectionRunner; tools/run_brain.py aur vm_studio ke purane stage bulate hain.
- **Kya deta:** Section ka output + records/*.json (har round: prompt hash, model, code findings, reviewer findings, samay, token).
- **Aage:** Jab understanding/naksha stage dobara chalega (naye chapter ka pehla kadam), yahi loop. Lambi soch: sab stages ka ek runner (L12 one button).
- **Code (3 files):** `bie/brain/runner.py` (411 lines, chale 0/16, tests 10); `bie/brain/common.py` (50 lines, chale 0/7, tests 2); `bie/brain/__init__.py` (8 lines, chale 0/0, tests 108)
- **PRs (12):** #41, #42, #43, #45, #53, #57, #64, #65, #85, #88, #140, #159

#### K002 · Vision rulebook (rulebook.py + rulebook/*.json)

- **Maksad:** L2, L3, L12 · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-10-22 → 2026-12-01
- **Kyon laaya:** Navin ka vision niyamon ki tarah, version ke saath, taaki har section aur reviewer wahi niyam padhe (21–22 Oct).
- **Kya karta:** 38+ niyam (G, S1–S7, R): har niyam maker ke liye 'rule' aur reviewer ke liye haan/na 'check'. Saath mein content types, level profiles, simple Hindi, visual verbs (D1-06), explanations, places, saanche, dikhane ki kitaab.
- **Kahan use hua:** Har brain section run (Oct–Nov); dikhane_ki_kitaab aur visual_verbs film director tak.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (21 test files).
- **Haal:** Hai. Dec ke niyam NIYAM.md mein hain, rulebook JSON mein sab nahi.
- **BIE mein kahan, kab, kaise:** bie/brain/rulebook.py · load() har section; rulebook ka digest har record mein.
- **Kya deta:** Niyam ka text, check, version.
- **Aage:** NIYAM.md ke tay niyam yahan machine-readable roop mein aayein, taaki koi bhi brain unhe padhe (W6).
- **NIYAM:** D1-06
- **Code (1 files):** `bie/brain/rulebook.py` (106 lines, chale 0/7, tests 21)
- **PRs (8):** #41, #42, #48, #60, #74, #119, #206, #270

#### K003 · Task cards (cards.py) aur content types (content_types.py)

- **Maksad:** L8, L12 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-10-27
- **Kyon laaya:** AI ko saaf batana kya banana hai: chhota card, lambi prose nahi (Task 045, 22–24 Oct; docs/roadmap/TASK_CARD.md).
- **Kya karta:** cards: har maker/reviewer call ka ek jaisa roop (prefix, niyam, schema, hash). content_types: page ke har block ka type code se propose (9 types).
- **Kahan use hua:** Task 045 ke tissue runs.
- **Darja (saboot):** 2 INTEGRATED (Oct). Dec mein nahi chala.
- **Haal:** Hai; naye VM stages skill files se chalte hain, cards se nahi.
- **BIE mein kahan, kab, kaise:** bie/brain/cards.py, content_types.py · understanding aur lesson section.
- **Kya deta:** Card (system + user message), block type.
- **Aage:** Lean writer ke 'heading card' (PR #519) mein yahi soch; samajh stage dobara jagane par.
- **Code (2 files):** `bie/brain/cards.py` (237 lines, chale 0/16, tests 2); `bie/brain/content_types.py` (306 lines, chale 0/22, tests 8)
- **PRs (3):** #45, #53, #85

#### K004 · Cost guard (cost.py + model_gateway/live/budget.py)

- **Maksad:** L8 · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-10-22 → 2026-11-04
- **Kyon laaya:** Har live AI run se pehle ₹ ka andaaza aur hard cap; Navin: paisa hamesha unka faisla (Task 043, 22 Oct).
- **Kya karta:** Pages × ₹/page ka estimate, preflight, max_inr par rukna, section aur page ke hisaab se ₹.
- **Kahan use hua:** Gemini/AICredits ke live runs (Oct); Codex/Claude plan wale VM runs ₹0 hote hain par guard chalta hai.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED.
- **Haal:** Hai. Abhi zyada kaam plan par (₹0), isliye token ka hisaab ab SUMMARY se hota hai, ₹ se nahi.
- **BIE mein kahan, kab, kaise:** bie/brain/cost.py; bie/model_gateway/live/budget.py · har gateway call se pehle.
- **Kya deta:** Andaaza, cap ki rukawat, ledger.
- **Aage:** Token ka guard bhi chahiye: hafte ke limit ka % (lakshya: kitaab ≤50%).
- **Code (1 files):** `bie/brain/cost.py` (132 lines, chale 0/5, tests 5)
- **PRs (9):** #42, #43, #53, #84, #85, #121, #127, #133, #134

#### K005 · Model gateway (bie/model_gateway)

- **Maksad:** L12 · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-09-09 → 2026-12-01
- **Kyon laaya:** AI models badle ja sakein (Claude, GPT, Gemini, local), BIE ka tareeka na badle (CLAUDE.md).
- **Kya karta:** Adapters, schema validation, retry, provenance; live clients (Anthropic, OpenAI, Gemini, AICredits), ledger, disk cache; Codex route (codex_client).
- **Kahan use hua:** Task 038 blind test, Oct ke brain runs, Codex maker route.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED.
- **Haal:** Hai. Anthropic key kabhi nahi (Navin); GPT key band; Gemini sirf guard se. VM Claude/Codex apne CLI se chalte hain.
- **BIE mein kahan, kab, kaise:** bie/model_gateway/ · runner aur run_brain.
- **Kya deta:** AI ka jawab + ledger record.
- **Aage:** Apna model (L10) aaya to yahin judega.
- **Code (47 files):** `bie/model_gateway/availability.py` (13 lines, chale 0/2, tests 2); `bie/model_gateway/capability_router.py` (8 lines, chale 0/1, tests 1); `bie/model_gateway/capability_taxonomy.py` (9 lines, chale 0/2, tests 1); `bie/model_gateway/claude_adapter.py` (10 lines, chale 0/2, tests 7); `bie/model_gateway/context_budget.py` (11 lines, chale 0/2, tests 1); `bie/model_gateway/decision_evidence.py` (11 lines, chale 0/1, tests 1); `bie/model_gateway/deterministic_tool_first.py` (8 lines, chale 0/1, tests 1); `bie/model_gateway/embeddings_contract.py` (11 lines, chale 0/1, tests 1); `bie/model_gateway/fallback_router.py` (11 lines, chale 0/1, tests 1); `bie/model_gateway/gateway_audit.py` (24 lines, chale 0/3, tests 1); `bie/model_gateway/gemini_adapter.py` (10 lines, chale 0/2, tests 7); `bie/model_gateway/gpt_adapter.py` (10 lines, chale 0/2, tests 10); +35 aur
- **PRs (18):** #37, #38, #41, #42, #43, #53, #64, #67, #77, #80, #81, #85, #135, #136, #159, #220, #224, #270

#### K006 · Fake maker aur fake codex (fake.py, fake_codex.py)

- **Maksad:** L12 · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-10-22 → 2026-11-21
- **Kyon laaya:** Bina AI aur bina paise ke poori chain CI mein chale (Oct).
- **Kya karta:** Prompt se hi jawab banata hai, taaki code checks, reviewer, records offline chalein. Sirf chalna saabit karta hai, quality nahi.
- **Kahan use hua:** CI tests (10 test files).
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (sirf test ke liye).
- **Haal:** Hai, sirf tests mein.
- **BIE mein kahan, kab, kaise:** bie/brain/fake.py, fake_codex.py · tests.
- **Kya deta:** Nakli maker/reviewer jawab.
- **Aage:** Tests mein rahega.
- **Code (2 files):** `bie/brain/fake.py` (633 lines, chale 0/32, tests 10); `bie/brain/fake_codex.py` (201 lines, chale 0/10, tests 0)
- **PRs (24):** #41, #42, #43, #45, #53, #60, #77, #80, #85, #93, #101, #104, #111, #115, #119, #120, #121, #126, #133, #143, #149, #154, #161, #189

#### K007 · Video path ke formats (formats.py)

- **Maksad:** L12 · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-10-30 → 2026-11-11
- **Kyon laaya:** Har section ka hand-over ek JSON file, ek schema ke saath, taaki koi section doosre ko galat na samjhe (Task 046C work D, 29 Oct).
- **Kya karta:** chapter map, lesson plan, scene plan, video spec ke schema aur unki jaanch.
- **Kahan use hua:** Money chapter (Oct–Nov) ke runs.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (14 test files, 24 files isse padhti hain).
- **Haal:** Hai; studio path ke apne formats (film.json, chhaya.json) hain.
- **BIE mein kahan, kab, kaise:** bie/brain/formats.py.
- **Kya deta:** Schema check.
- **Aage:** Naye formats (bie.khel/1, chhaya) bhi ek jagah aayein.
- **Code (1 files):** `bie/brain/formats.py` (464 lines, chale 0/17, tests 14)
- **PRs (10):** #105, #111, #121, #131, #132, #127, #142, #146, #149, #161

#### K008 · Purane engines brain ke andar (engines.py)

- **Maksad:** L12 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-10-24
- **Kyon laaya:** Ek hi BIE: purane KI/PR/RE/PED engines brain ke output ko jaanchein, alag na chalein (Task 045, TARAZU).
- **Kya karta:** Purane prerequisite graph, reasoning cycle check, pedagogy QA ko brain ke chapter map par chalata hai; candidates.py, pr_reasoning.py, pedagogy_plan.py, pedagogy_slice.py retired.
- **Kahan use hua:** Task 045 runs (Oct).
- **Darja (saboot):** 2 INTEGRATED (Oct).
- **Haal:** Hai; Dec mein nahi chala.
- **BIE mein kahan, kab, kaise:** bie/brain/engines.py · understanding/lesson ke checks.
- **Kya deta:** Cycle, order, pedagogy findings.
- **Aage:** Samajh stage dobara chale to; prerequisites ka cross-chapter graph (L9 tutor ke liye).
- **Code (1 files):** `bie/brain/engines.py` (218 lines, chale 0/6, tests 1)
- **PRs (2):** #45, #53

### 02 Kitaab padhna

#### K009 · Page reader (reading.py)

- **Maksad:** L1 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-12-16
- **Kyon laaya:** AI se pehle kitaab ko code se padhna, taaki PDF ki text-layer ki galtiyan (tooti ⁺, ₂, √, ½, tables) script tak na pahunchen (Navin, 21 Nov: "book ko dekh bhi sake"; card: "Mukabla nahi, BIE banao").
- **Kya karta:** Har page layout ke saath: columns aur bands, ruled tables cell dar cell, tasveer mein chhape shabd (OCR), roots, fractions, charges, chhote akshar, sideways text, underline, bullet font ke chinh, printer ke kate shabd, degree, nuclides, bold shabd.
- **Kahan use hua:** Chapter 11 aur 12 ke chapter map runs (r1, VM ocr1/ocr2); kitabon ki 94 files (62 khaka chapters) par naapa: poppler se mel 85.6% → 90.2%; text-layer mein na mile 4,597 shabd mein 63.8% pakde.
- **Darja (saboot):** 2 INTEGRATED (understand/naksha stage se pehle). Film/tags runs mein nahi (wahan zaroorat nahi).
- **Haal:** Hai, 2,475 lines, 93 functions. Tests 1 file (badi).
- **BIE mein kahan, kab, kaise:** bie/brain/reading.py · pages.py aur understanding isse bulate hain; VM par vm_studio naksha banate waqt.
- **Kya deta:** Page blocks: text, table, figure ke shabd, ganit, bold, location (p0003-b0007).
- **Aage:** Har nayi kitaab ka pehla kadam; Physics/Chemistry/Geography (tables, ganit, naksha). Unseen Chapter Challenge ka pehla stage.
- **Code (2 files):** `bie/brain/reading.py` (2475 lines, chale 0/93, tests 1); `bie/brain/pages.py` (130 lines, chale 0/6, tests 9)
- **PRs (18):** #41, #189, #386, #389, #375, #379, #395, #401, #402, #403, #406, #445, #437, #438, #439, #443, #444, #447

#### K010 · Ganit reader (ganit.py)

- **Maksad:** L1 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-15 → 2026-12-15
- **Kyon laaya:** Kuch kitaabein equation drawing ki tarah chhaapti hain; unhe formula ki tarah padhna (Navin ka card, 15 Dec: "Math reader banao").
- **Kya karta:** pix2tex (ONNX, MIT, sha256 jaancha) se drawing wali equation ko formula; jo na padh sake, page note mein naam.
- **Kahan use hua:** 94 files mein 32 aisi equations mili, 5 sahi padhi (Einstein, Balmer, ∆G, viscosity, expansion); VM job ocr2 par chala.
- **Darja (saboot):** 2 INTEGRATED (VM par ek baar, ocr2).
- **Haal:** Hai; 32 mein 27 abhi sirf note.
- **BIE mein kahan, kab, kaise:** bie/brain/ganit.py · reading.py page padhte waqt.
- **Kya deta:** Equation ka text.
- **Aage:** Physics/Chemistry scripts aur filmon mein formula; behtar model aaye to baaki 27.
- **Code (1 files):** `bie/brain/ganit.py` (323 lines, chale 0/18, tests 2)
- **PRs (1):** #439

#### K011 · Chhote akshar screen aur awaaz mein (studio_marks.py + studio_marks.js)

- **Maksad:** L1, L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-16 → 2026-12-16
- **Kyon laaya:** A_y, v_av, n_f jaise chinh jinka Unicode subscript nahi; screen par chhote dikhein aur awaaz sahi bole (16 Dec).
- **Kya karta:** '_' aur '^' wale chinh ko film, Living Book, game aur khadi film mein chhota/upar likhta hai; awaaz 'A y' bolti hai.
- **Kahan use hua:** Film runs (w8, w10, w11) mein chala; 94 files ki 302 marked lines.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_marks.py, studio_marks.js · har player ke /*__MARKS__*/ slot mein; studio_voice bolte waqt.
- **Kya deta:** Chinh ka screen roop aur bolne ka roop.
- **Aage:** Physics ke har chapter mein.
- **Code (1 files):** `bie/brain/studio_marks.py` (148 lines, chale 2/11, tests 1)
- **PRs (1):** #446

#### K012 · Bold shabd aur kitabon ki suchi (kitab_bold, kitab_suchi)

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-15 → 2026-12-16
- **Kyon laaya:** Kitaab ke bold shabd chapter ke key terms hain; script unhe na chhode. 'Unit 12', 'Chapter 8' jaise hawale asli suchi se jaanchein (14–16 Dec).
- **Kya karta:** 60 chapter ke 1,442 bold shabd; har heading ke bold writer ke self-check ko. Kitabon ki content suchi mel.reaches ke liye.
- **Kahan use hua:** Chapter 11 ki passed script par: 29 mein 26 bole gaye (3 sirf zor ke liye bold). Script runs ka self-check.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai (data files .json.gz).
- **BIE mein kahan, kab, kaise:** tools/kitab_bold.py, kitab_suchi.py · kitab_jaanch.bold_for_heading; mel.book_refs.
- **Kya deta:** Har heading ke key terms; kitab ki content suchi.
- **Aage:** Har nayi kitaab: pehle yeh dono files.
- **Code (2 files):** `tools/kitab_bold.py` (67 lines, chale 0/2, tests 0); `tools/kitab_suchi.py` (81 lines, chale 0/3, tests 0)
- **PRs (2):** #434, #447

#### K013 · VM par OCR (vm_tesseract.py)

- **Maksad:** L1 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-11 → 2026-12-11
- **Kyon laaya:** Tasveer ki tarah chhape shabd (tables) VM par padhna, bina root (Navin ka card 11 Dec: "BIE khud laaye").
- **Kya karta:** VM par tesseract khud unpack karke chalata hai.
- **Kahan use hua:** Job ocr1: Physics 8 page 4 ki Table 8.1 ki rows VM ne padhi.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/vm_tesseract.py · VM runner.
- **Kya deta:** Tasveer wale shabd.
- **Aage:** Scan ki kitaabein, PYQ papers.
- **Code (1 files):** `tools/vm_tesseract.py` (109 lines, chale 0/4, tests 1)
- **PRs (1):** #407

### 03 Kitaab ki jaanch

#### K014 · Number engine (ank.py) — R2

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-10 → 2026-12-15
- **Kyon laaya:** Kitaab ke numbers, units, constants code se jaanchna; 62 chapter mein 67 aisi galtiyan ka andaaza (SAB R2).
- **Kya karta:** Units, constants, kitaab ki rounding, conversions, dimensions; kelvin ka chhota k, Pa→atm ka galat kadam.
- **Kahan use hua:** 94 files par 17 findings, har ek padha. Script writer ka self-check (kitab_jaanch.by_code).
- **Darja (saboot):** 2 INTEGRATED (script stage se pehle ki jaanch).
- **Haal:** Hai, 980 lines. Physics answer keys ke solver abhi nahi.
- **BIE mein kahan, kab, kaise:** bie/brain/ank.py · kitab_jaanch.by_code → writer ko har heading par.
- **Kya deta:** Galat number/unit ki list, kahan aur kyun.
- **Aage:** Physics/Chemistry numericals, PYQ lab, notes ke numbers; answer key solver.
- **Code (1 files):** `bie/brain/ank.py` (980 lines, chale 0/46, tests 1)
- **PRs (2):** #376, #434

#### K015 · Ledger engine (hisaab.py) — R3

- **Maksad:** L1, L2, L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-10 → 2026-12-10
- **Kyon laaya:** Equation balance code se: atoms, charge, carriers, carbons; 18 aisi galtiyon ka andaaza (SAB R3).
- **Kya karta:** Kitaab ya script ki equation ka har element aur charge ginta hai; kitaab ki 3 unbalanced equations pakdi (sab asli galti).
- **Kahan use hua:** Script self-check; film_faults ki 'written equation balance nahi' jaanch; game ka eq (RDKit sutra); molecule_hisaab sutra padhne ke liye isi ka atoms().
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/hisaab.py · kitab_jaanch, film_faults, khel, molecule_hisaab.
- **Kya deta:** Kaunsa element ya charge balance nahi.
- **Aage:** Chemistry ke reaction chapters; RQ jaisa hisaab (12.7).
- **Code (1 files):** `bie/brain/hisaab.py` (352 lines, chale 2/13, tests 1)
- **PRs (2):** #376, #378

#### K016 · Naam register (naam.py) — R6

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-10 → 2026-12-21
- **Kyon laaya:** Galat spelling (jo awaaz bhi galat bolegi), badle naam, ek cheez ke do naam (SAB R6, 67 andaaza).
- **Kya karta:** Misprints, badle hue jagah/mantralay ke naam, synonyms, confused terms; 90 text-layer misprints.
- **Kahan use hua:** Script self-check; 12.5 ke 'Fructose1' jaise jhoothe flag PR #526 mein theek.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/naam.py · kitab_jaanch.by_code.
- **Kya deta:** Galat naam aur sahi roop.
- **Aage:** Har subject ki script; voice ke uchharan ke saath jodna.
- **Code (1 files):** `bie/brain/naam.py` (338 lines, chale 0/11, tests 1)
- **PRs (7):** #378, #405, #414, #434, #447, #521, #523

#### K017 · Jeevon ke vaigyanik naam (jeev.py) — R6 taxonomy

- **Maksad:** L1 · **Darja:** 1 IMPLEMENTED · **Tareekh:** 2026-12-11 → 2026-12-11
- **Kyon laaya:** Kitaab ke italic binomial GBIF Backbone se: purane naam (Rana tigrina), galat case (11 Dec).
- **Kya karta:** 95 naam GBIF (CC BY 4.0) se milata hai; screen par italic.
- **Kahan use hua:** 94 files ke naam; script self-check.
- **Darja (saboot):** 1 IMPLEMENTED (data ke saath); script stage mein judaa.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/jeev.py, jeev_naam.json.
- **Kya deta:** Sahi binomial.
- **Aage:** Biology ke har chapter (Ch 1–4 khaas).
- **Code (1 files):** `bie/brain/jeev.py` (96 lines, chale 0/7, tests 1)
- **PRs (1):** #407

#### K018 · Chemistry ke naam OPSIN se (rasayan.py) — R6 IUPAC

- **Maksad:** L1, L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-16 → 2026-12-22
- **Kyon laaya:** Har systematic naam OPSIN (MIT) se padhna; jo na padha jaaye woh misprint ya tuta naam (16 Dec).
- **Kya karta:** 94 files: 278 naam, 270 padhe; 4 misprint (cholorethane…), 2 jaanbujh galat, 1 inorganic. 21 Dec se molecule_hisaab ki doosri raay (carbon ginti). 22 Dec se VM par Java (jdk4py) aur OPSIN jar.
- **Kahan use hua:** Script self-check; chhaya molecule jaanch (w10, w11).
- **Darja (saboot):** 2 INTEGRATED. VM par Java PR #535 ke baad.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/rasayan.py · kitab_jaanch; molecule_hisaab.named(); java() VM poll mein.
- **Kya deta:** Naam → structure (SMILES); misprint suchna.
- **Aage:** Chemistry Class 11 ke organic chapters; chhaya ke har molecule ki doosri raay.
- **Code (1 files):** `bie/brain/rasayan.py` (297 lines, chale 1/19, tests 2)
- **PRs (2):** #448, #535

#### K019 · Purane facts (taaza.py) — R4

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-10 → 2026-12-16
- **Kyon laaya:** Kitaab jo 'aaj' ki tarah kehti hai par badal gaya (38 ATP, Kyoto, coastline 7,517 km) (SAB R4, 24 andaaza).
- **Kya karta:** 15+ dated facts, source aur tareekh ke saath; India coastline: Survey of India 11,098.81 km (2024).
- **Kahan use hua:** Script self-check.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/taaza.py · kitab_jaanch.
- **Kya deta:** Purana fact, naya fact, source.
- **Aage:** Geography aur Economics mein sabse zyada.
- **Code (1 files):** `bie/brain/taaza.py` (122 lines, chale 0/2, tests 1)
- **PRs (3):** #378, #434, #454

#### K020 · Facts, claims, qualifiers, history, misconceptions (tathya.py) — R5 R7 R10 R11 R12 R16 R18

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-11 → 2026-12-18
- **Kyon laaya:** Kitaab ki woh baatein jinpar writer ko dhyaan chahiye, source ke saath (SAB: 600 andaaze mein kai kinds).
- **Kya karta:** 63+ entries: sourced facts, cross-chapter claims, 'hamesha/sab' qualifiers, history, sensitive words, misconceptions (R18: osmotic_not_water, photon ka 'mass').
- **Kahan use hua:** Script self-check; S-17 (osmotic) job fx12.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/tathya.py · kitab_jaanch.
- **Kya deta:** Dhyaan-suchi har heading ke liye.
- **Aage:** Har nayi kitaab mein badhegi; notes ke 'common galti' panne.
- **NIYAM:** S-17
- **Code (1 files):** `bie/brain/tathya.py` (368 lines, chale 0/3, tests 1)
- **PRs (4):** #405, #434, #447, #490

#### K021 · Chapter apne aap se (mel.py) — R8 R9

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-11 → 2026-12-15
- **Kyon laaya:** 2023 ke NCERT cuts ne hawale tod diye ('From Table 9.1'); Summary aur exercises ke shabd jo body nahi sikhati (SAB R8, R9).
- **Kya karta:** Kate/naye number wale items ke hawale, Summary vs body, exercises ke technical shabd, 'Unit 12'/'Chapter 8' asli suchi se.
- **Kahan use hua:** Script self-check; 94 files.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/mel.py · kitab_jaanch.
- **Kya deta:** Tute hawale, chhoote shabd.
- **Aage:** Har chapter.
- **Code (1 files):** `bie/brain/mel.py` (781 lines, chale 0/35, tests 1)
- **PRs (2):** #405, #434

#### K022 · Kitaab ki jaanch writer tak (kitab_jaanch.py)

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-10 → 2026-12-16
- **Kyon laaya:** Claude ki poori kitaab padhai (62 khaka) ki galtiyan aur code ki findings, script likhne se pehle writer ko (Navin, 10 Dec: "kuchh miss mat karna"; S-13, S-14).
- **Kya karta:** Har heading ke liye: JAANCH.md ke book errors, sab registers (ank, hisaab, naam, taaza, tathya, mel, rasayan), bold shabd.
- **Kahan use hua:** Har script job ka jaanch.json; khaka ki 121 galtiyan: code 13 → 112 pakadta hai.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/kitab_jaanch.py · vm_claude script stage, script_writer_check.
- **Kya deta:** jaanch.json (dhyaan-suchi).
- **Aage:** Har chapter. Naya subject: pehle uske registers (SAB 2d).
- **NIYAM:** S-13, S-14
- **Code (1 files):** `bie/brain/kitab_jaanch.py` (365 lines, chale 0/19, tests 2)
- **PRs (6):** #373, #405, #407, #434, #448, #447

#### K023 · Kitaab ki ek rang-kunji (rang_kunji.py) — R14

- **Maksad:** L1, L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-10 → 2026-12-10
- **Kyon laaya:** Ek cheez har film mein ek hi rang (Navin, 27 Nov: '...changed colours'; SAB R14, 52 andaaza).
- **Kya karta:** Golden film ke look se kitaab ki rang-kunji; related cheezein ek rang parivaar mein (N2).
- **Kahan use hua:** Film runs (w8, w10, w11) mein chala.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/rang_kunji.py · film stage.
- **Kya deta:** Cheez → rang.
- **Aage:** Har kitaab ki ek kunji; Navin ek page dekh kar badal sakein (N2).
- **NIYAM:** N2
- **Code (1 files):** `bie/brain/rang_kunji.py` (194 lines, chale 13/15, tests 1)
- **PRs (1):** #383

#### K024 · Unseen Chapter Challenge ki band saamagri (band.py)

- **Maksad:** V · **Darja:** 1 IMPLEMENTED · **Tareekh:** 2026-12-16 → 2026-12-16
- **Kyon laaya:** Class 12 NCERT kabhi development mein na aaye, taaki asli generalisation naapi jaaye (Navin ka card, 16 Dec).
- **Kya karta:** Band saamagri ki suchi; koi job usse chhue to rok.
- **Kahan use hua:** Abhi kisi run mein nahi (challenge shuru nahi).
- **Darja (saboot):** 1 IMPLEMENTED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/band.py.
- **Kya deta:** Band hai ya nahi.
- **Aage:** Unseen Chapter Challenge (poori production, pehli koshish ka naap).
- **Code (1 files):** `bie/brain/band.py` (50 lines, chale 0/2, tests 1)
- **PRs (1):** #454

### 04 Samajh aur naksha

#### K025 · Kitaab ki samajh, Section 1 (understanding.py)

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-12-16
- **Kyon laaya:** Har page do aankhon se (text + tasveer), har padhane layak cheez teacher ke sawaalon se (kya, kyun, kaise...) (Task 039, 21–22 Oct).
- **Kya karta:** Page → items (location ke saath) → teacher questions → chapter map; resume; code checks.
- **Kahan use hua:** Tissue chapter (10/14 pages passed, 525 items, 1,091 sawaal); Money chapter; chapter 11 aur 12 ki samajh (r1 Codex se).
- **Darja (saboot):** 2 INTEGRATED. tissue Section 1 ka passed output locked (tests/fixtures/passed_outputs).
- **Haal:** Hai, 1,205 lines, 17 test files.
- **BIE mein kahan, kab, kaise:** bie/brain/understanding.py · run_brain --section understand; vm_studio stage understand.
- **Kya deta:** chapter_map.json, MAP.md.
- **Aage:** Har naye chapter ka pehla kadam.
- **Code (1 files):** `bie/brain/understanding.py` (1205 lines, chale 0/39, tests 17)
- **PRs (17):** #41, #42, #43, #45, #51, #53, #61, #60, #85, #87, #88, #99, #105, #161, #189, #190, #447

#### K026 · Naksha: chhoti chapter map (naksha.py)

- **Maksad:** L2, L12 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-10-24
- **Kyon laaya:** Har baad wale section ko poora bhaari chapter map na bhejna pade (kharcha aur bhatakna) (Task 045, 24 Oct).
- **Kya karta:** Har item ka stable id, type, zaroori sawaal; chhota versioned map.
- **Kahan use hua:** Task 045 runs.
- **Darja (saboot):** 2 INTEGRATED (Oct).
- **Haal:** Hai; studio path studio_naksha use karta hai.
- **BIE mein kahan, kab, kaise:** bie/brain/naksha.py.
- **Kya deta:** naksha.json.
- **Aage:** Ek hi naksha format ho (studio_naksha ke saath milan).
- **Code (1 files):** `bie/brain/naksha.py` (188 lines, chale 0/12, tests 2)
- **PRs (2):** #45, #60

#### K027 · Chapter ka teaching naksha (studio_naksha.py)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-22 → 2026-11-23
- **Kyon laaya:** Poora chapter kaise padhana hai, film dar film, script se pehle tay ho taaki dohraav na ho (Navin, 21 Nov, chapter 11 audit ke baad).
- **Kya karta:** Headings, unke points (teaches), kram, prerequisites, ★ terms; code checks (29 check messages).
- **Kahan use hua:** Chapter 11; chapter 12 (r2-naksha); 12.5 ka ★ slip (PR #518 se theek).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_naksha.py · vm_studio stage naksha.
- **Kya deta:** naksha.json (headings → points → book lines).
- **Aage:** Har chapter ka script se pehla stage.
- **Code (1 files):** `bie/brain/studio_naksha.py` (513 lines, chale 2/15, tests 1)
- **PRs (3):** #198, #190, #191

#### K028 · Student ke sawaal, studio stage 1 (studio.py)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-15
- **Kyon laaya:** Har point ek student ke sawaal ki tarah padhaya jaaye; film pehle, uski lambai point se (Navin, 18 Nov).
- **Kya karta:** Chapter ke points se sawaal; har sawaal ek film (purana studio path).
- **Kahan use hua:** Studio runs (chapter 11 Q14 waghera, Nov); Dec film runs mein iske kuch functions chale.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai; ab film heading se banti hai (S-9: ek heading = ek film).
- **BIE mein kahan, kab, kaise:** bie/brain/studio.py · vm_studio stage questions.
- **Kya deta:** questions.json.
- **Aage:** Notes aur game ke sawaal; tutor (L9).
- **NIYAM:** S-9
- **Code (1 files):** `bie/brain/studio.py` (539 lines, chale 5/25, tests 4)
- **PRs (5):** #166, #176, #188, #189, #443

#### K029 · Chapter file (chapter_file.py)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-11-22 → 2026-11-22
- **Kyon laaya:** Poora chapter ek file mein, jo AI ek baar mein padh sake (Navin, 21 Nov: "codex ko ek output file do").
- **Kya karta:** BIE ki samajh ko ek padhne layak file banata hai.
- **Kahan use hua:** Codex ke Nov ke runs.
- **Darja (saboot):** 2 INTEGRATED (Nov).
- **Haal:** Hai; abhi kam use.
- **BIE mein kahan, kab, kaise:** bie/brain/chapter_file.py.
- **Kya deta:** chapter file.
- **Aage:** Naye writer ko chapter dena ho to.
- **Code (1 files):** `bie/brain/chapter_file.py` (246 lines, chale 0/8, tests 1)
- **PRs (1):** #190

#### K030 · Prerequisites chhaantna (prerequisites.py)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-24 → 2026-10-24
- **Kyon laaya:** Sirf woh jo chapter ko seedha chahiye, prerequisite ka prerequisite nahi (Navin, 23 Oct; S1-12, S2-03).
- **Kya karta:** Chapter map ke prerequisites ko seedhi zaroorat tak chhota karta hai.
- **Kahan use hua:** Tissue runs (30 → kam).
- **Darja (saboot):** 2 INTEGRATED (Oct).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/prerequisites.py.
- **Kya deta:** Chhoti prerequisite suchi.
- **Aage:** Tutor (L9) ke liye cross-chapter graph.
- **Code (1 files):** `bie/brain/prerequisites.py` (174 lines, chale 0/7, tests 1)
- **PRs (1):** #53

#### K031 · Level (level.py)

- **Maksad:** L2 · **Darja:** 1 IMPLEMENTED · **Tareekh:** 2026-10-24 → 2026-10-24
- **Kyon laaya:** Teacher layer kitna khole, level ke hisaab se: school, NEET, UPSC, revision (Navin, 24 Oct).
- **Kya karta:** level_profiles.json se terms, kyun ke kadam, exam beats.
- **Kahan use hua:** Oct ke runs.
- **Darja (saboot):** 1 IMPLEMENTED.
- **Haal:** Hai; S-5 (26 Nov) ke baad: koi fixed level niyam nahi, har level ka ek gold namuna.
- **BIE mein kahan, kab, kaise:** bie/brain/level.py.
- **Kya deta:** Level profile.
- **Aage:** Doosre level (class 1 se PG) ke gold namune aane par.
- **NIYAM:** S-5
- **Code (1 files):** `bie/brain/level.py` (169 lines, chale 0/8, tests 1)
- **PRs (1):** #60

### 05 Script

#### K032 · Script stage: VM Claude writer (vm_claude.py, stage script/chapter)

- **Maksad:** L2 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-11-26 → 2026-12-21
- **Kyon laaya:** Script Navin ke sikhaye Claude jaisi ho: "tumhe hi script writing ke kaam mein baitha deta hun vm ke raaste se", "hubahu tumhare jaisi script chahiye" (26 Nov). Navin ke Claude plan se, Anthropic API key ke bina.
- **Kya karta:** Work folder banata hai (chapter map, plan, script so far, jaanch.json, briefs), Claude Code ko sirf zaroori tools ke saath bulata hai, plan limit par rukta aur reset ke baad aage chalta hai (chapter job: ek heading ek call), likhe heading leta hai, BIE ke checks chalata hai, run folder (script.json, SCRIPT.md/.html, record.json, YAADEIN_NEW.md) publish karta hai, turn log likhta hai.
- **Kahan use hua:** Chapter 11: k1, k2 (17 headings, 628 M input tokens, 1,782 turns), fx1–fx13; Chapter 12: r3–r5b, u1–u6, v1b/v1c/v2b/v2c, x-series, 12.6 (w-series ka script). Chapter 11 ki script FOUNDER ACCEPTED (5 Dec, fx10; fx13 ab record ki script).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (Chapter 11 script). ISTEMAL mein abhi 0, kyunki 21 Dec ke baad koi script job nahi chala (VM Claude ka sign-in naya karna hai).
- **Haal:** Hai, 1,542 lines. Writer abhi: new-session writer (Navin, 20 Dec 18:49). Taught chat recoverable.
- **BIE mein kahan, kab, kaise:** tools/vm_claude.py · VM job {"stage":"script"|"chapter", "maker":"claude"}; codex_vm.argv se; skill .claude/skills/bie-script-writer.
- **Kya deta:** script.json (heading → points → says lines → teaches), SCRIPT.html (har line ke saath NCERT line, S-16), record.json, turn log, YAADEIN_NEW.md.
- **Aage:** Har chapter, har subject. Agla: 12.4.2 namuna (one path) ke saare fields; lean way majboot karke production mein (Navin ka 20 Dec ka raasta).
- **NIYAM:** S-1, S-6, S-7, S-9, S-16, B8
- **Code (1 files):** `tools/vm_claude.py` (1542 lines, chale 8/51, tests 2)
- **PRs (39):** #225, #226, #227, #228, #229, #233, #234, #236, #280, #281, #286, #289, #292, #294, #298, #316, #320, #328, #330, #340, #355, #373, #392, #405, #415, #457, #463, #492, #497, #498, #512, #514, #518, #501, #507, #509, #519, #523, #531

#### K033 · Review fix sirf naam wali lines badle: line guard (vm_claude.guard, verdicts, fixes) — S-12

- **Maksad:** L2 · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-11-26 → 2026-12-21
- **Kyon laaya:** "yaad rahe pdhaane ka andaaj bahut badhiya hai wo na badal jaaye khi" (Navin, 4 Dec 16:06). Fix sirf woh lines badle jinka naam liya.
- **Kya karta:** Verdict/fix job mein har heading ki baaki lines word-for-word wahi rahein; badli lines ka hisaab; jo na naam ki line badli ho woh writer ko wapas (strays). 18 Dec: lines jagah se pehchani jaati hain, nayi line sirf naam wali line ke paas (PR #492). `fixes`: checker ki findings, checker ke shabd ki tarah (PR #519).
- **Kahan use hua:** fx1: 93 lines badli, 2,732 waisi; fx2–fx13; sab 82 purane headings par replay, wahi faisla.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (82 headings par replay).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/vm_claude.py guard(), changes(), strays(), guarded(), read_verdicts(), read_fixes() · job field verdicts/fixes.
- **Kya deta:** Bachaayi gayi script + badlav ki suchi.
- **Aage:** Har review fix job (script, aage chhaya aur notes ke liye bhi).
- **NIYAM:** S-12, S-13
- **Code (1 files):** `tools/vm_claude.py` (1542 lines, chale 8/51, tests 2)
- **PRs (39):** #225, #226, #227, #228, #229, #233, #234, #236, #280, #281, #286, #289, #292, #294, #298, #316, #320, #328, #330, #340, #355, #373, #392, #405, #415, #457, #463, #492, #497, #498, #512, #514, #518, #501, #507, #509, #519, #523, #531

#### K034 · Sikhayi chat ki locked copy (stage copy, unlock, slim)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-26 → 2026-12-21
- **Kyon laaya:** Writer wahi chat ho jise Navin ne sikhaya, VM par locked copy (S-6, "Raasta 1", 27 Nov); chat ke shabd repo mein khule kabhi nahi.
- **Kya karta:** Copy AES-256 se locked; nayi copy tabhi lagti hai jab uska test paas ho; purani copies rakhi jaati hain; fork karke sawaal; slim copy (sirf tool outputs kaate) test ke liye.
- **Kahan use hua:** Copy jobs (27 Nov se); m1 slim copy; m2 slim copy ka heading (Navin: "thik hai y par hi chalte hai" — slim nahi).
- **Darja (saboot):** 2 INTEGRATED. Slim copy NAHI chuni (19 Dec).
- **Haal:** Hai. 20 Dec se production writer new-session writer hai; taught chat recoverable.
- **BIE mein kahan, kab, kaise:** tools/vm_claude.py install_copy, install_slim, unlock, ask, slim_copy · stage copy.
- **Kya deta:** Chat ki copy (VM par, private).
- **Aage:** Sirf recover karne ke liye; naye writer ki yaadein skill PR se.
- **NIYAM:** S-6, S-18
- **Code (1 files):** `tools/vm_claude.py` (1542 lines, chale 8/51, tests 2)
- **PRs (39):** #225, #226, #227, #228, #229, #233, #234, #236, #280, #281, #286, #289, #292, #294, #298, #316, #320, #328, #330, #340, #355, #373, #392, #405, #415, #457, #463, #492, #497, #498, #512, #514, #518, #501, #507, #509, #519, #523, #531

#### K035 · Writer ka kharcha kam: per-heading layout, new-session writer, lean way

- **Maksad:** L2, L8 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-26 → 2026-12-21
- **Kyon laaya:** Script sabse mehnga AI kaam tha (Chapter 11: 628 M input tokens). Navin, 18 Dec: "30 percent usage of weekly limit within 3 days"; S-18: quality kabhi kam nahi, token kam ka raasta.
- **Kya karta:** (1) per_heading layout: har heading ki file (−33% token) — Navin ka blind verdict "X behtar" (purana tareeka), isliye band. (2) New-session writer: skill + gold + benchmarks + yaadein, bina sikhayi memory (−57% se −71%). (3) Lean: heading card, JSON form, poore writes, batched fixes (−68% se −77%).
- **Kahan use hua:** w1a2/w1b/w1c/w1d (11.7.1), n2–n4, Chapter 12 ke 7 headings blind (Gemini + ChatGPT), v1b/v1c/v2b/v2c (12.2, 12.4).
- **Darja (saboot):** 2 INTEGRATED. Navin, 20 Dec: new writer production mein; lean baad mein, jab majboot ho.
- **Haal:** Hai. Lean: job field `lean`; fixes: `fixes`.
- **BIE mein kahan, kab, kaise:** tools/vm_claude.py write_briefs, lay_out, take_new, file_name · job fields layout, fresh, lean, fixes.
- **Kya deta:** Wahi script, kam token: new 8.5–13.4 M/heading, lean 2.7–7.4 M.
- **Aage:** Lakshya: chapter ki script ~1 ghanta, hafte ka 1–2%. Lean ko blind test se majboot karke production.
- **NIYAM:** S-18
- **Code (1 files):** `tools/vm_claude.py` (1542 lines, chale 8/51, tests 2)
- **PRs (39):** #225, #226, #227, #228, #229, #233, #234, #236, #280, #281, #286, #289, #292, #294, #298, #316, #320, #328, #330, #340, #355, #373, #392, #405, #415, #457, #463, #492, #497, #498, #512, #514, #518, #501, #507, #509, #519, #523, #531

#### K036 · Script writer ki skill (.claude/skills/bie-script-writer)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED
- **Kyon laaya:** Writer ka tareeka ek jagah: Navin ke shabd, gold ka tareeka, self-check, yaadein (26 Nov se). Project ki files bhi yahi (SKILL.md, navin-ki-baatein, jode, yaadein).
- **Kya karta:** SKILL.md (kaise likhna), references: navin-ki-baatein.md (har niyam unke shabdon mein), jode.md, yaadein.md (har verdict ki seekh), benchmark 11.6.2 aur 11.7.2.
- **Kahan use hua:** Har script job; chat Claude (Bie Script Writer project).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai; YAADEIN_NEW.md har run se aata hai, reviewed PR se judta hai.
- **BIE mein kahan, kab, kaise:** .claude/skills/bie-script-writer/ · VM writer job ke work folder mein.
- **Kya deta:** Writer ka gyaan.
- **Aage:** Har naye subject ke gold namune ke baad nayi yaadein.
- **NIYAM:** S-3, S-4, B1, S-2

#### K037 · Gold namuna aur benchmarks (namuna/script_11.6.3.json, benchmark 11.6.2, 11.7.2)

- **Maksad:** L2 · **Darja:** 5 FOUNDER ACCEPTED
- **Kyon laaya:** "ab hmare paas gold standard namuna script hai to wo sabhi niyam jo pdhane se script se jude hai uske hisab se taya hone chahiye" (Navin, 26 Nov).
- **Kya karta:** 11.6.3 c2–c3 (Claude ka, Navin: "bilkul passed") gold; 11.7.2 (c3→c6) aur 11.6.2 (c7) poori heading ke benchmark; koi niyam gold ko wapas bheje to niyam badle.
- **Kahan use hua:** Har script job (seekhne ke liye, nakal nahi); KahaniPehle test.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (gold aur dono benchmark).
- **Haal:** Hai; locked.
- **BIE mein kahan, kab, kaise:** bie/brain/namuna/script_11.6.3.json; skill references; tests/test_studio_script.py (KahaniPehle).
- **Kya deta:** Teacher ka tareeka (namuna).
- **Aage:** Har subject aur level ka apna ek gold (S-5).
- **NIYAM:** S-3, S-4, S-5

#### K038 · Script ka roop aur BIE ke checks (studio_script.py)

- **Maksad:** L2 · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-11-22 → 2026-12-21
- **Kyon laaya:** Poora chapter ek teacher ke shabdon mein pehle, phir film, notes, game (Navin, 22 Nov: "mai apni ek script banaunga poore chapter par").
- **Kya karta:** Headings, terms (★ pehli baar, baad wale), exercises, memory (pehle kya kaha), padhai pehle (S-2) ke checks, teacher ka tareeka (B1), bolchaal/kholo shabd, kitaab dohraana, figure lines (S-10 advice), unsaid names, look_again, teacher_brief; SCRIPT.html (S-16); film mein kaatna.
- **Kahan use hua:** Har script job aur self-check (script_writer_check); Chapter 11 aur 12.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (gold ko koi check wapas nahi bhejta: KahaniPehle).
- **Haal:** Hai, 2,052 lines, 67 functions; 7 functions film runs mein chale (film_id, film_questions).
- **BIE mein kahan, kab, kaise:** bie/brain/studio_script.py · vm_claude.bie_checks, script_writer_check, vm_studio (film cut).
- **Kya deta:** Problems ki suchi (writer ke shabdon mein), SCRIPT.md/.html.
- **Aage:** Har script; naye subject ke kinds (SAB 2d iv).
- **NIYAM:** S-2, B1, S-10, S-14, S-16, B3, C2, C3, N1, A4
- **Code (1 files):** `bie/brain/studio_script.py` (2052 lines, chale 7/67, tests 5)
- **PRs (28):** #192, #195, #197, #198, #200, #215, #216, #217, #218, #219, #220, #221, #222, #223, #228, #229, #232, #235, #246, #298, #299, #384, #490, #518, #521, #523, #526, #528

#### K039 · Writer ka self-check (script_writer_check.py)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-11-26 → 2026-12-21
- **Kyon laaya:** Writer heading BIE ko dene se pehle khud jaanche (26 Nov).
- **Kya karta:** Ek heading par studio_script.problems, kitab_jaanch registers, bold shabd kahan bole, look_again lines, S-10 advice chhaapta hai.
- **Kahan use hua:** Har script job mein writer chalata hai.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/script_writer_check.py · writer ka ek read-only command.
- **Kya deta:** Self-check report.
- **Aage:** Har script.
- **Code (1 files):** `tools/script_writer_check.py` (222 lines, chale 0/5, tests 1)
- **PRs (15):** #225, #228, #229, #298, #373, #376, #378, #405, #407, #448, #447, #459, #497, #518, #523

#### K040 · Teacher brief aur galatfahmi suchi (teacher_brief, galatfahmi.json, look_again) — 20 Dec

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-22 → 2026-12-21
- **Kyon laaya:** Gemini aur ChatGPT ke har review (Chapter 11, 12) ki seekh BIE mein (Navin ka 20 Dec 22:52 ka order, step 1; PR #523).
- **Kya karta:** Har heading ka brief: reviewers baar-baar kya pakadte the (analogy ki apni physics vs science, S-14 ke dono hisse, jaal); self-check mein 'dobara dekho' lines (SURE, OVERSTATED, dohraav).
- **Kahan use hua:** v1b, v1c, v2b, v2c (12.2, 12.4) — dono writer brief ke saath; ek line v1b2 mein theek.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_script.py teacher_brief, look_again; bie/brain/galatfahmi.json · vm_claude.write_briefs.
- **Kya deta:** brief/<heading>.md.
- **Aage:** Har naye review ki seekh yahan judti rahe.
- **NIYAM:** S-14, S-17
- **Code (1 files):** `bie/brain/studio_script.py` (2052 lines, chale 7/67, tests 5)
- **PRs (28):** #192, #195, #197, #198, #200, #215, #216, #217, #218, #219, #220, #221, #222, #223, #228, #229, #232, #235, #246, #298, #299, #384, #490, #518, #521, #523, #526, #528

#### K041 · AI student aur blind reviewer (studio_student.py)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-04 → 2026-12-05
- **Kyon laaya:** "10th class ke bache ki tarah review karna" (Navin, 4 Dec); doosra blind reviewer.
- **Kya karta:** AI student batata hai kya samjha nahi; blind reviewer galtiyan; code student ke gaps chhaantta hai.
- **Kahan use hua:** Chapter 11 (rv1, st1, rv2, rv3).
- **Darja (saboot):** 2 INTEGRATED tab. Blind reviewer BAND (S-15, 5 Dec: "yeh andha reviewer hatao").
- **Haal:** Hai, band. Sirf Navin ke kehne par kisi chapter ke liye.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_student.py · stage reviewer (band).
- **Kya deta:** Student ke gaps, reviewer findings.
- **Aage:** Naye subject (Physics/Chemistry) ke pehle chapter par Navin bole to.
- **NIYAM:** S-15
- **Code (1 files):** `bie/brain/studio_student.py` (650 lines, chale 0/32, tests 1)
- **PRs (2):** #301, #302

#### K042 · Teaching soul aur explanation library (soul.py, explanations.py)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-24 → 2026-10-30
- **Kyon laaya:** Navin ka verdict (24 Oct): script kitaab dohra rahi thi; BIE kitaab ko kholta hai (term ka matlab, roz ki misaal, kyun). Passed explanations dobara use hon, AI kam lage.
- **Kya karta:** soul: unpack (term, misaal, kyun chain) ke niyam aur checks. explanations: Navin ke lock kiye matlab/misaal/analogy rulebook/explanations.json mein.
- **Kahan use hua:** Task 045d runs (tissue, Oct).
- **Darja (saboot):** 2 INTEGRATED (Oct). Studio path mein seedha nahi.
- **Haal:** Hai; Dec mein nahi chala.
- **BIE mein kahan, kab, kaise:** bie/brain/soul.py, explanations.py; tools/lock_explanations.py.
- **Kya deta:** Unpack ke niyam; locked explanations.
- **Aage:** Explanation library ko naye writer ke saath jodna (har passed misaal dobara kaam aaye, token bache).
- **Code (3 files):** `bie/brain/soul.py` (682 lines, chale 0/42, tests 9); `bie/brain/explanations.py` (308 lines, chale 0/21, tests 2); `tools/lock_explanations.py` (100 lines, chale 0/1, tests 2)
- **PRs (10):** #64, #60, #61, #62, #74, #85, #99, #101, #104, #106

#### K043 · Purana lesson plan aur teacher script, Section 2 (lesson.py)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-11-11
- **Kyon laaya:** Chapter map se videos ki yojana aur har video ki bolne wali script beats mein (Task 039–045, Oct).
- **Kya karta:** Kitni videos, kaunse concepts, prerequisites pehle, beats mein Hinglish script, har beat kaunse items cover karta hai (code check).
- **Kahan use hua:** Tissue (Oct), Money chapter (Oct–Nov).
- **Darja (saboot):** 2 INTEGRATED (Oct–Nov); tissue lesson ka passed output locked.
- **Haal:** Hai; studio_script ne jagah le li (22 Nov se).
- **BIE mein kahan, kab, kaise:** bie/brain/lesson.py · run_brain --section lesson.
- **Kya deta:** lesson_plan.json, SCRIPT.md.
- **Aage:** Retire karna ya studio_script mein milana (ek hi script path).
- **Code (1 files):** `bie/brain/lesson.py` (1396 lines, chale 0/55, tests 12)
- **PRs (21):** #41, #42, #45, #48, #51, #53, #57, #58, #64, #60, #61, #62, #74, #85, #89, #94, #101, #104, #105, #106, #161

#### K044 · Hinglish niyam aur dohraav naap (hinglish.py, dohraav.py)

- **Maksad:** L2, L7 · **Darja:** 1 IMPLEMENTED · **Tareekh:** 2026-10-23 → 2026-10-27
- **Kyon laaya:** Mixed script (S2-04, 23 Oct); script sirf kitaab na dohraaye (24 Oct).
- **Kya karta:** hinglish: Devanagari + Roman niyam, simple_hindi suchi. dohraav: script ka kitna hissa kitaab ka dohraav.
- **Kahan use hua:** Oct ke brain runs.
- **Darja (saboot):** 1 IMPLEMENTED (studio path mein script Roman Hinglish hai, isliye hinglish.py ab kam).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/hinglish.py, tools/dohraav.py.
- **Kya deta:** Niyam check, dohraav %.
- **Aage:** Dohraav naap har nayi script par sasta check ban sakta hai.
- **Code (2 files):** `bie/brain/hinglish.py` (235 lines, chale 0/19, tests 6); `tools/dohraav.py` (97 lines, chale 0/4, tests 1)
- **PRs (6):** #48, #53, #64, #60, #61, #85

### 06 Chhaya

#### K045 · Chhaya writer, stage tags (vm_claude_tags.py)

- **Maksad:** L3, L8 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-05 → 2026-12-21
- **Kyon laaya:** Film banne se pehle har line ka pakka blueprint, taaki film maker ko andaaza na lagana pade: "Chhaya sirf padhne ka note nahi, balki BIE ke engines ka pakka blueprint" (Navin, 6 Dec 09:26; TG-2). Script kabhi nahi badalti.
- **Kya karta:** Ek message mein poori heading ki chhaya: har line ka kaam, shape, duniya, cheezein, kriya, raasta, badlaav, dekhna; vastu-kosh; 21 Dec se molecule ka smiles/sutra aur hisaab. Golden chhaya example deta hai (jab woh heading khud na ho). Opus xhigh (TG-1).
- **Kahan use hua:** tg1/tg2 blind tag tests; ch1–ch4 (11.6.3, 11.7.2); w1 (12.6: 28.5 min, 2.2 M); w10 (12.2); w11 (12.6 dobara).
- **Darja (saboot):** 2 INTEGRATED (ISTEMAL: 11/11 functions chale).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/vm_claude_tags.py · VM job {"stage":"tags"}.
- **Kya deta:** tags-<film>.json, chhaya.json, board.html.
- **Aage:** Har heading: script ke baad, film se pehle. Naye subject ke kinds (SAB 2d iv) yahan judenge.
- **NIYAM:** TG-1, TG-2, TG-3
- **Code (1 files):** `tools/vm_claude_tags.py` (311 lines, chale 11/11, tests 3)
- **PRs (9):** #320, #316, #317, #324, #326, #328, #486, #496, #534

#### K046 · Sawaal-suchi aur chhaya ki jaanch (sawaal.py, sawaal_suchi.json 1.6)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-05 → 2026-12-21
- **Kyon laaya:** "kya dikhana hai perfect ... ai ka andaja completely kam" (Navin, 5 Dec). Band suchiyan, taaki code samjhe.
- **Kya karta:** Band suchiyan (kaam, shape, kriya, …); har line ke tags ki jaanch (25 check messages); film ke sentences ko wapas inhi shabdon mein padhna; writer ke tags vs bani film ki tulna.
- **Kahan use hua:** Har chhaya run; tg1/tg2 tulna.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai; v1.6 (21 Dec: smiles, sutra, hisaab).
- **BIE mein kahan, kab, kaise:** bie/brain/sawaal.py, sawaal_suchi.json · vm_claude_tags, chhaya_film.
- **Kya deta:** Problems suchi; tulna.
- **Aage:** Har subject ki line kinds (Physics: asli niyam, Geography: jagah) suchi mein.
- **NIYAM:** TG-2
- **Code (1 files):** `bie/brain/sawaal.py` (335 lines, chale 5/11, tests 5)
- **PRs (8):** #316, #317, #318, #324, #332, #411, #486, #534

#### K047 · Chhaya ka dhaancha (chhaya.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-06 → 2026-12-06
- **Kyon laaya:** Heading ki chhaya ek file mein, film se pehle (padav 2, route B).
- **Kya karta:** Chhaya padhna, vastu-kosh, duniya, parts record ka raasta.
- **Kahan use hua:** Film runs (ISTEMAL: 11/11 chale).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/chhaya.py · chhaya_film, vm_claude_film.
- **Kya deta:** Chhaya data.
- **Aage:** Har film.
- **Code (1 files):** `bie/brain/chhaya.py` (192 lines, chale 11/11, tests 1)
- **PRs (1):** #324

#### K048 · Molecule hisaab (molecule_hisaab.py) — 21 Dec

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-21 → 2026-12-21
- **Kyon laaya:** Kisi bhi chapter ka molecule bina haath ki list ke: AI likhe (smiles, sutra, hisaab), code banaye aur jaanche. Navin, 21 Dec: "video dar video kaam kru hai na yaar", "jaise hi dusra subject ya chapter aayega sab fail hai".
- **Kya karta:** RDKit smiles padhe; heavy atoms = sutra; OPSIN naam se carbon ki doosri raay; carbon pehle = baad; har todna/judna/roop badalna line par hisaab zaroori.
- **Kahan use hua:** 12.2 (w10): 28 molecule sab sahi; 53 mein 45 line par hisaab (8 molecule nahi). 12.6 (w11): 27 molecule, 65 mein 64.
- **Darja (saboot):** 2 INTEGRATED (molecules ke liye, ek unseen heading par).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/molecule_hisaab.py · sawaal.check (chhaya ki jaanch); chhaya_film.by_hisaab.
- **Kya deta:** Problems writer ko; har line ka pehle/baad hisaab.
- **Aage:** Biology aur Chemistry ke har todne-jodne wale chapter. Agla: doosre kinds (charge, energy) ka hisaab.
- **NIYAM:** E2, E5, E6
- **Code (1 files):** `bie/brain/molecule_hisaab.py` (231 lines, chale 14/14, tests 1)
- **PRs (1):** #534

#### K049 · Storyboard (chhaya_board.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-06 → 2026-12-06
- **Kyon laaya:** Chhaya ko film se pehle ek nazar mein dekhna (6 Dec); Navin ka verdict nahi lena (TG-4: woh sirf finished film dekhte hain).
- **Kya karta:** Har line ka chhota frame chhaya se code se, neeche ek seedha vakya.
- **Kahan use hua:** Har chhaya run (board.html).
- **Darja (saboot):** 2 INTEGRATED (ISTEMAL: 12/14 chale).
- **Haal:** Hai; Claude ki jaanch ke liye.
- **BIE mein kahan, kab, kaise:** tools/chhaya_board.py · tags stage ke ant mein.
- **Kya deta:** board.html.
- **Aage:** Claude ki review page.
- **NIYAM:** TG-4
- **Code (1 files):** `tools/chhaya_board.py` (493 lines, chale 12/14, tests 1)
- **PRs (2):** #324, #325

#### K050 · Kriya kosh (kriya_kosh.py + kriya_kosh.json)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-12 → 2026-12-12
- **Kyon laaya:** Line ki kriya se cheez kaise hile (part 6 step 2, Navin 12 Dec).
- **Kya karta:** 94 files mein gine 38,869 verbs, 33 families, 22 ka chaal-dhang player bajata hai; line ka apna verb batata hai cheez kaise chale.
- **Kahan use hua:** Film runs (ISTEMAL: 6/8 chale); k18: 21 mein 16 chalti lines.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/kriya_kosh.py · chhaya_film.
- **Kya deta:** Kriya ka roop (manner).
- **Aage:** Har film; game ke mechanisms.
- **NIYAM:** K1, E8
- **Code (1 files):** `bie/brain/kriya_kosh.py` (116 lines, chale 6/8, tests 2)
- **PRs (2):** #409, #411

#### K051 · Chhaya ka apna imtihaan (sawaal_banao.py) aur imtihaan (imtihaan.py)

- **Maksad:** L3, V · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-10
- **Kyon laaya:** "ek video to baatcheet krke golden banwa leta hun par agli bhi golden hogi iski surity nhi rehati" (Navin, 9 Dec). Reviewer ke fixes sawaal ban jaayein jo film form ko paas karne hon (TG-5).
- **Kya karta:** imtihaan: AI reviewer ke har fix (cf5r/s/t, k6, k7) ka sawaal aur checks. sawaal_banao: har heading ki chhaya se code khud sawaal banaye.
- **Kahan use hua:** Film runs (ISTEMAL: imtihaan 14/30, sawaal_banao 4/6); k18 42/42, b2 20/20.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (passed films ke floors).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/imtihaan.py, sawaal_banao.py, imtihaan_sawaal/*.json · film stage aur tests.
- **Kya deta:** Exam score (kitne sawaal paas).
- **Aage:** Har film ka code-review; review band rakhne ka aadhaar.
- **NIYAM:** TG-5
- **Code (2 files):** `bie/brain/imtihaan.py` (885 lines, chale 14/30, tests 3); `bie/brain/sawaal_banao.py` (163 lines, chale 4/6, tests 2)
- **PRs (9):** #336, #337, #339, #343, #344, #345, #347, #384, #367

#### K052 · Daave: writer ke jaanchne layak science daave (daave.py)

- **Maksad:** V · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-18 → 2026-12-18
- **Kyon laaya:** Approach B (three-approach experiment, 18 Dec): "structured, source-grounded claims created during content production".
- **Kya karta:** Writer chhaya ke saath har line ke daave slots mein likhe; code jaanche.
- **Kahan use hua:** Experiment run 1: B ne 30/30 pakde (21 writer ke apne shak se, 9 code se), 0/10 jhoothe.
- **Darja (saboot):** 2 INTEGRATED (experiment mein). Production tagging se hataaya (PR #496, sawaal-suchi 1.5).
- **Haal:** Hai, production mein band.
- **BIE mein kahan, kab, kaise:** bie/brain/daave.py.
- **Kya deta:** Daave ki suchi.
- **Aage:** Science verification track (L3 tisra track) mein wapas aa sakta hai, saboot ke saath.
- **Code (1 files):** `bie/brain/daave.py` (221 lines, chale 1/12, tests 1)
- **PRs (2):** #488, #486

### 07 Film: form aur dimaag

#### K053 · Film stage ka dimaag (vm_claude_film.run_film)

- **Maksad:** L3, L8, L12 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-03 → 2026-12-21
- **Kyon laaya:** "yess for the claude film step" (Navin, 2 Dec 22:47): Claude dimaag, BIE banaye. W6: koi bhi dimaag (Claude ya Codex) usi level par.
- **Kya karta:** Ek film part ka poora raasta: machine ki baari, Codex se pehle poochhna kya woh draw kar sakta hai (PR #524), Claude ka plan (scene plan + needs), Codex ki tasveerein, jodi naapna, Claude ka placing (maps), dobara tasveer/placing, aankh, code form, build, look, MP4, publish; har kadam ka samay SUMMARY mein; form.unshown aur for_navin.ready.
- **Kahan use hua:** cf1–cf5t, k3–k18, b1–b6c, kf1/kf2, w5a–g, w6, w8a–g (code-only), w10a–f (12.2), w11a–g (12.6).
- **Darja (saboot):** 5 FOUNDER ACCEPTED outputs: k18 (11.6.3b), b2 / b6c (11.6.3d), film A of 11.6.3c. ISTEMAL: 32/40 functions chale.
- **Haal:** Hai. Ek part ~23–48 min; plan ~13–20 min aur ~5 M token, place ~3–10 min aur ~4.4 M (t1b/t1c).
- **BIE mein kahan, kab, kaise:** tools/vm_claude_film.py · VM job {"stage":"film", "maker":"claude"|"codex"}; resume_from, form_again, mp4 fields.
- **Kya deta:** Run folder: film.json, film.html, film.mp4, SUMMARY.json (times, problems, form.unshown, for_navin), pictures, maps, look.
- **Aage:** Lakshya: film AI sirf chhaya aur kuch tasveeron ke liye; plan/place ka token kam (saancha-kit). Har heading.
- **NIYAM:** W6, GF, TG-4
- **Code (1 files):** `tools/vm_claude_film.py` (1358 lines, chale 32/40, tests 9)
- **PRs (37):** #280, #281, #282, #284, #286, #288, #289, #291, #292, #328, #330, #331, #332, #333, #334, #340, #343, #344, #347, #350, #355, #362, #384, #390, #391, #366, #367, #374, #381, #383, #392, #397, #459, #509, #512, #524, #534

#### K054 · Film form code se (chhaya_film.write, code_form) — padav 4

- **Maksad:** L3, L8 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-03 → 2026-12-22
- **Kyon laaya:** Job cf4 (7 Dec): AI maker ka plan 28.7 min, 70 turns, 180 k output token sirf form likhne mein. Form chhaya aur maps se code likhe, AI nahi (TG-5).
- **Kya karta:** Chhaya + maps + tasveerein → film.json: shots, worlds, har line ke sentence, pins, moves, reacts, words, sketches, camera; needs (maps ko kya dena hai); planner ke fixes.json; theek (pakdo to theek karo).
- **Kahan use hua:** Har film run padav 4 se (code: form 0.01–0.02 min). w8a–g: bina AI ke 7 filmein dobara.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18, b2 code-form films locked). ISTEMAL: 157/211 chhaya_film functions chale.
- **Haal:** Hai, 5,456 lines.
- **BIE mein kahan, kab, kaise:** bie/brain/chhaya_film.py write(), needs(), apply_fixes(), theek() · vm_claude_film.code_form.
- **Kya deta:** film.json (form), gaps (jo na dikh saka), needs.
- **Aage:** Har heading. Naye subject ke shapes (graph, sim, naksha) yahan judenge.
- **NIYAM:** TG-5, B8
- **Code (2 files):** `bie/brain/chhaya_film.py` (5456 lines, chale 157/211, tests 10); `tools/vm_claude_film.py` (1358 lines, chale 32/40, tests 9)
- **PRs (64):** #280, #281, #282, #284, #286, #288, #289, #291, #292, #328, #330, #331, #332, #333, #334, #337, #339, #340, #341, #343, #344, #345, #346, #347, #350, #351, #355, #358, #359, #361, #362, #365, #366, #367, #369, #370, #371, #374, #377, #381 …

#### K055 · Molecule todna-jodna kisi bhi chapter ka (chhaya_molecules, by_hisaab, splitting, meeting)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-22
- **Kyon laaya:** Navin, 21 Dec 19:36: "Yeh kaabililiyat kyu nahi hai ... rd kit jodi thi". Haath ki list nahi; chhaya ka hisaab se.
- **Kya karta:** Chhaya ke molecule smiles se kit mein (structure se kit ke apne molecule pehchane); hisaab se: ek whole tute to split, kai jude to meeting, baaki react; dikhaya=bola (line jo naam le wahi molecule, PR #536); count ke hisaab se kitne dikhen (shown).
- **Kahan use hua:** 12.2 (w10a–f): 45/45 molecule lines dikhi. 12.6 (w11a–g): 64/64. Re-form ke baad unshown 44 → 12 (12.2), problems 156 → 131 (12.6, PR #539).
- **Darja (saboot):** 2 INTEGRATED (molecules, ek unseen heading par naapa).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py chhaya_molecules, named_in, heavy_atoms, shown, Writer.hisaab_sides, by_hisaab, splitting, joining, meeting, recipes, recipe · Writer.sentence se.
- **Kya deta:** Reacts (meeting/split) film.json mein; film['molecules'].
- **Aage:** Biology/Chemistry ke har reaction chapter. Look: molecule ke size se layout, bade helper (CoA, NAD) chhote token (12.6 ki kami).
- **NIYAM:** E2, E4, E5, E6, F-0a, K1
- **Code (1 files):** `bie/brain/chhaya_film.py` (5456 lines, chale 157/211, tests 10)
- **PRs (41):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K056 · Ginti, counter aur hisaab card (counting, count_cards, per_unit, two_ways, times_steps, crowd_count)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-22
- **Kyon laaya:** E6: line ginti bole to hota hua dikhe aur pehle-baad ki ginti mile (29 Nov). Navin ka card 16 Dec: "Pehle ginti theek".
- **Kya karta:** Ginti beads, counter (har cheez par −1), do taraf (ek ghate ek badhe), ×10 kadam, bheed; 21 Dec se badlaav ki koi bhi ginti counter card.
- **Kahan use hua:** b1/b2 (11.6.3d); 12.2/12.6 (unshown 'ginti: counter nahi' 12 → kam after #536).
- **Darja (saboot):** 2 INTEGRATED. b2 FOUNDER ACCEPTED.
- **Haal:** Hai. 12.6 mein bhatke counter (kami).
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.counting, count_cards, per_unit, two_ways, scale_at, times_steps, crowd_count.
- **Kya deta:** Counter pins, beads, count cards.
- **Aage:** Physics/Chemistry ke ank (ankon ka engine, TAIYAARI N-calc).
- **NIYAM:** E6
- **Code (1 files):** `bie/brain/chhaya_film.py` (5456 lines, chale 157/211, tests 10)
- **PRs (41):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K057 · Jagah, bharna-khaali, level, raasta (containers, filling, emptying, levels, journey, takes)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-22
- **Kyon laaya:** Kriya dikhe (K1): bharna, khaali hona, paani ka level, cheez ka safar, carrier ka le jaana (E3 'pakdo, le jao, chhodo').
- **Kya karta:** Jagah mein cheezein jama, khaali, level upar-neeche, raasta par safar (har stretch), carrier electron/proton leta, deewaar se takraana, aar-paar na jaana.
- **Kahan use hua:** 11.6.3 ke films (k18, b2, b6c), 12.x.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18, b2 mein yeh sab).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.containers, gather, filling, emptying, level_rise, level_fall, levels, journey, takes, taking, to_the_wall, cannot_cross, from_to, route.
- **Kya deta:** Moves aur effects.
- **Aage:** Physics (bahav, dabav), Geography (paani, hawa) — wahan naye engines chahiye (TAIYAARI N-sim, N-atmos).
- **NIYAM:** K1, E1, E3
- **Code (1 files):** `bie/brain/chhaya_film.py` (5456 lines, chale 157/211, tests 10)
- **PRs (41):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K058 · Shabd, naam aur card screen par (screen_words, label, words_on_things, word_part, meanings, names_by)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-22
- **Kyon laaya:** G2/G3: naam sahi jagah, shabd card; Navin 12 Dec (jagah): "baat khi ki ho rahi ho aur cheej khi ho aisa na ho".
- **Kya karta:** Bade shabd (sirf naye terms), naam pin, word card, shabd ke hisse ('AN' of Anaerobic), har hisse ka matlab, ek cheez ke kai naam, exam ka mark, table, ishaare.
- **Kahan use hua:** Sab film runs; 12.2/12.6: 'screen ke shabd: koi table nahi' 24 unshown → #536 ke baad kam.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai. 12.6 mein shabd ek doosre par (40 baar) aur purana label (kami).
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.screen_words, label, words_on_things, word_part, meanings, place_meanings, names_by, joined_to, exam_mark, exam_swap, table, word_life, clear_words, referent.
- **Kya deta:** Words, pins, cards.
- **Aage:** Har film; placement engine ke saath milkar overlap 0.
- **NIYAM:** G2, G3, G4
- **Code (1 files):** `bie/brain/chhaya_film.py` (5456 lines, chale 157/211, tests 10)
- **PRs (41):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K059 · Galatfahmi, daava, sawaal, tulna (thought, breaking, never, sides, halves, open_question)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-22
- **Kyon laaya:** N1 galatfahmi; H3 'pehle khud socho'; N6 tulna; analogy ka matlab (X1).
- **Kya karta:** Galat idea dhundhla bana kar uske shabd par todna; 'kabhi nahi' daava; ek taraf zyada ek taraf kam; do halves; sawaal corner board par; analogy pins; ghost (soch mein).
- **Kahan use hua:** 11.6.3 films (k7, k18, b2).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18, b2).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.thought, breaking, never, cross, sides, side_words, both_crowds, both_membranes, open_question, analogy_map, analogy_pin, ghost, searching, forward, shrink_away; halves().
- **Kya deta:** Sketches, split shots.
- **Aage:** Har subject ki galatfahmiyan (R18); tutor ke liye.
- **NIYAM:** N1, H3, N6, X1, C1
- **Code (1 files):** `bie/brain/chhaya_film.py` (5456 lines, chale 157/211, tests 10)
- **PRs (41):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K060 · Chaal-dhang, bhaav, log, camera (manners, feelings, people_say, camera, alive, spin_wheels)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-22
- **Kyon laaya:** Part 6 (12 Dec): kriya kosh se chaal; bhaav 'masale ki tarah' (Navin 08:52: "good to go"); kahani ke log (W2); camera jo dikhata hai woh kaate nahi.
- **Kya karta:** Line ke verb se chaal; kuch moड़ par chehra aur bulbula apni awaaz mein; log bolte; camera line ki cheezon tak; khaali line par ek nishaan; pahiya bahav se ghoome.
- **Kahan use hua:** k18 (3 bhaav 40 lines mein), b3/b6c turbine, 12.x.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18, b6c).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.manners, feelings, feeling_bubble, people, persons, people_say, bubble_at, camera, alive, spin_wheels, background, hushed, flow_begun, atp_turns, part_act, acted.
- **Kya deta:** Acts, bubbles, camera track.
- **Aage:** Har film; game ke characters.
- **NIYAM:** W2, D9, E8
- **Code (1 files):** `bie/brain/chhaya_film.py` (5456 lines, chale 157/211, tests 10)
- **PRs (41):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K061 · Graph, needle, scale, teer, push (graph, needles, scale_numbers, teer, push, arrow_line)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-22
- **Kyon laaya:** Raasta 2a ka bridge part 2 (graph code se, AI ka andaaza nahi); b1 ka pH patti; do bal ek dhakka.
- **Kya karta:** Graph ke curve aur bindu apne shabd par; scale par needle ek reading se doosri; scale par number; teer jo dekhna maange; do teer ek dhakka.
- **Kahan use hua:** b1/b2 (11.6.3d pH, bal), graph headings (Chapter 11).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (b2).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.graph, needles, reading, needle_tip, scale_numbers, measuring, teer, push, arrow_line, off_words, at_end, put, end_for.
- **Kya deta:** Graph/needle/arrow moves.
- **Aage:** Physics aur Economics graphs (TAIYAARI P-graph 101 ideas).
- **Code (1 files):** `bie/brain/chhaya_film.py` (5456 lines, chale 157/211, tests 10)
- **PRs (41):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K062 · Badlav jo kriya na dikhaye, todna, phailna, mitna (change, breaking, spreading, vanishing)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-22
- **Kyon laaya:** Line jo bole woh ho (K1): roop badalna, tootna, phailna (dhuaan), mit jaana.
- **Kya karta:** Badlaav ki tables se change; tootna (galat idea ya cheez); dhuaan aur haze; cheez apne shabd par gayab.
- **Kahan use hua:** 11.6.3, 12.6 (pehle 21 tootna gaps, hisaab ke baad kam).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai. Tables (name tables) ki jagah hisaab aaya molecules ke liye; baaki cheezon ke liye tables.
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.change, breaking, spreading, vanishing, thing_in, tool_does, place_word.
- **Kya deta:** Effects.
- **Aage:** Unshown 'judna/tootna nothing BIE can split' (non-molecule) ke liye general roop.
- **NIYAM:** K1
- **Code (1 files):** `bie/brain/chhaya_film.py` (5456 lines, chale 157/211, tests 10)
- **PRs (41):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K063 · Jagah ki geometry (area_of, in_poly, into, spots_in, close_ups, walled_space)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-22
- **Kyon laaya:** Cheez apni jagah ke andar (jagah engine, 12 Dec); patli jagah ka close-up (demo v2, L10–11).
- **Kya karta:** Aankh ki outline mein point, area, patli jagah, close-up tasveer, SAM se poori jagah, word ke liye khuli jagah.
- **Kahan use hua:** Sab film runs.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py area_of, in_poly, _edge, into, spots_in, close_ups, Writer.area_at/area_mark/area_share/skin_at/skin_middle/soft_lit/light_area/walled_space.
- **Kya deta:** Points aur outlines.
- **Aage:** Har film; game ki world bhi isi par.
- **Code (1 files):** `bie/brain/chhaya_film.py` (5456 lines, chale 157/211, tests 10)
- **PRs (41):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K064 · Placement engine (jagah.py)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-12 → 2026-12-12
- **Kyon laaya:** Navin, 12 Dec 09:41: "screen ke space mein har cheej properly placed ho khichdi na pake ... baat khi ki ho rahi ho aur cheej khi ho aisa na ho".
- **Kya karta:** Chhaya se padhta hai har line ki cheez kahan hai; likhi film par ek pass: cheez apni jagah ke andar, line khatam hone se pehle pahunche; naam, card, bulbule picture ke parts se door; do cheezein ek doosre par nahi.
- **Kahan use hua:** Film runs (ISTEMAL 16/31); k18 3 → 0 faults, b2 4 → 1. Navin 11:42: "hmm placement ab theek hai".
- **Darja (saboot):** 5 FOUNDER ACCEPTED (Navin ki haan).
- **Haal:** Hai. 12.6 mein abhi bhi overlap (40) — bade molecules par fit nahi.
- **BIE mein kahan, kab, kaise:** bie/brain/jagah.py · chhaya_film.write ke baad; tools/film_jagah.py screen par jaanch.
- **Kya deta:** Theek ki hui film.json.
- **Aage:** Molecule size ke hisaab se layout (12.6 ki kami); game ki world.
- **Code (2 files):** `bie/brain/jagah.py` (662 lines, chale 16/31, tests 1); `tools/film_jagah.py` (83 lines, chale 0/2, tests 1)
- **PRs (2):** #412, #413

#### K065 · Bridge: toolbox blocks film mein (film_bridge.py, graph_data.py)

- **Maksad:** L3, L6 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-09 → 2026-12-09
- **Kyon laaya:** Raasta 2a (9 Dec): purane toolbox ke demo-proven blocks (graph, chart, wave, timeline, orbits, map) film player mein; TAIYAARI: bridge se 8 → 30 chapter ready.
- **Kya karta:** Toolbox ke React blocks ko film player ke bie-bridge.js mein chalata hai; graph ke numbers code se (graph_data).
- **Kahan use hua:** Film runs (ISTEMAL: 2/6 chale); Chapter 11 ki graph headings.
- **Darja (saboot):** 2 INTEGRATED (part 1).
- **Haal:** Hai; 12 blocks mein kitne film mein aaye — sirf graph ka saboot.
- **BIE mein kahan, kab, kaise:** bie/brain/film_bridge.py, graph_data.py, almaari/bie-bridge.js · chhaya shape 'graph'.
- **Kya deta:** Block ka spec player mein.
- **Aage:** Baaki blocks (wave, orbits, earth_section, world_points, gauge) film mein; Physics/Geography ke liye pehla kadam.
- **Code (2 files):** `bie/brain/film_bridge.py` (143 lines, chale 2/6, tests 1); `bie/brain/graph_data.py` (97 lines, chale 0/8, tests 1)
- **PRs (2):** #361, #359

#### K066 · Koi bhi dimaag (film_brain.py) aur Codex ka khula namuna (vm_free_film.py)

- **Maksad:** L3, L12 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-01 → 2026-12-04
- **Kyon laaya:** W6, Navin 3 Dec: "dimaag koi bhi ho, kaam usi level par ho ... tumhara weekly usage khatam ho gaya to codex wo kaam kar paaye". Khula namuna: bina BIE niyam ke Codex kya banata (1 Dec).
- **Kya karta:** film_brain: Codex ko read-only agent ki tarah wahi skill, references, golden, files; BIE uske maange files padhe/jaanche (30 replies tak). free film: niyam ke bina ek check.
- **Kahan use hua:** cx5 (Codex test 2, 11.6.3c); free1.
- **Darja (saboot):** 2 INTEGRATED (ek baar).
- **Haal:** Hai; production mein Claude dimaag.
- **BIE mein kahan, kab, kaise:** tools/film_brain.py · job maker codex; tools/vm_free_film.py stage free.
- **Kya deta:** Film form Codex se.
- **Aage:** Claude ka hafta khatam ho to backup.
- **NIYAM:** W6
- **Code (2 files):** `tools/film_brain.py` (490 lines, chale 2/24, tests 3); `tools/vm_free_film.py` (302 lines, chale 0/12, tests 1)
- **PRs (7):** #261, #264, #289, #290, #291, #295, #286

#### K067 · Scene planner (dikhana.py) aur scene planner skill

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-01 → 2026-12-01
- **Kyon laaya:** Navin, 1 Dec: "sab tools honge par director ko pata hi nhi hoga is scene ko kaise dikhana hai". Har line ka dikhane ka tareeka aur tool pehle tay.
- **Kya karta:** Har line: kaunsa tareeka (Tareeka 1 / 4), tool, kyun. Skill: vyakaran, tools, golden prompts, verdicts, kya try kiya, yaadein.
- **Kahan use hua:** Golden film 11.6.3a (g1), cf-series; ab chhaya ne yeh kaam le liya.
- **Darja (saboot):** 2 INTEGRATED (Dec shuru).
- **Haal:** dikhana.py Dec ke baad kam (ISTEMAL 0); skill film maker ke paas.
- **BIE mein kahan, kab, kaise:** bie/brain/dikhana.py; .claude/skills/bie-scene-planner/.
- **Kya deta:** Scene plan.
- **Aage:** Skill har film maker ka gyaan; dikhana.py retire ya chhaya mein milana.
- **NIYAM:** W1, GF
- **Code (1 files):** `bie/brain/dikhana.py` (315 lines, chale 0/16, tests 2)
- **PRs (1):** #270

#### K068 · Aatma ki almaari (aatma.py, lock_aatma.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-23 → 2026-11-30
- **Kyon laaya:** Navin, 23 Nov: "passed output ke features, wo kin general baaton se bana tha jo subject specific words par depend nahi karti".
- **Kya karta:** Passed film ke tareeke (bina vishay ke shabd) rulebook/aatma.json mein; nayi film ko unse naapna.
- **Kahan use hua:** 11.6.3b ki film lock (24 Nov); film runs (3/19 chale).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/aatma.py; tools/lock_aatma.py · studio_film._aatma_problems.
- **Kya deta:** Aatma entries.
- **Aage:** Har passed film ki aatma; naye subject mein wahi tareeke.
- **Code (2 files):** `bie/brain/aatma.py` (356 lines, chale 3/19, tests 1); `tools/lock_aatma.py` (70 lines, chale 0/2, tests 1)
- **PRs (4):** #206, #209, #211, #245

### 08 Film: tasveer aur aankh

#### K069 · Tasveer Codex se (vm_image.py, vm_studio.draw, vm_claude_film.draw)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-10-26 → 2026-12-21
- **Kyon laaya:** Paid AI video nahi (F-0e); tasveer Navin ke ChatGPT plan se (26 Oct). F-3: kaali shot nahi, 3 baar maango.
- **Kya karta:** Codex image_gen se har shot ki tasveer; grid (2x2 story frames) kaatna; science tasveer matte; rang ke shabd jo kunji se ladein.
- **Kahan use hua:** Har film run ('codex: pictures' 1.4–7.2 min); 20 Dec: free plan ki wajah se ruka, prolite par chala.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai. Codex plan par nirbhar (Navin ka subscription).
- **BIE mein kahan, kab, kaise:** tools/vm_image.py; vm_claude_film.draw, science_look, colour_key, room · film stage.
- **Kya deta:** pictures/*.jpg.
- **Aage:** Almaari se dobara (TG-5: har book ke baad nayi tasveerein kam).
- **NIYAM:** F-0e, F-3, D6
- **Code (3 files):** `tools/vm_image.py` (137 lines, chale 2/5, tests 2); `tools/grid_split.py` (73 lines, chale 2/3, tests 1); `tools/vm_claude_film.py` (1358 lines, chale 32/40, tests 9)
- **PRs (41):** #77, #80, #99, #278, #280, #281, #282, #284, #286, #288, #289, #291, #292, #328, #330, #331, #332, #333, #334, #340, #343, #344, #347, #350, #355, #362, #384, #390, #391, #366, #367, #381, #374, #383, #392, #397, #459, #512, #509, #524 …

#### K070 · Aankh: tasveer mein kya hai (aankh.py) — padav 5

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-08 → 2026-12-21
- **Kyon laaya:** Navin, 8 Dec: "Pehle aankh, card saath" — code ki aankh pehle saabit, har tasveer ka card.
- **Kya karta:** Tasveer ki jagahen, outlines (SAM v5), chehre, pahiya (face-on disc), card par ek baar likha.
- **Kahan use hua:** Har film run ('eyes' 0.1–0.6 min); k14–k17 (v5), SAM VM par k16.
- **Darja (saboot):** 2 INTEGRATED (ISTEMAL 24/34).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/aankh.py · vm_claude_film.lay_cards; picture card.
- **Kya deta:** maps.json (outlines, faces).
- **Aage:** Har film; game ki world; naye subjects ki tasveerein.
- **Code (1 files):** `bie/brain/aankh.py` (820 lines, chale 24/34, tests 3)
- **PRs (11):** #339, #340, #352, #344, #346, #369, #370, #374, #392, #397, #531

#### K071 · Hilne wale parts (picture_parts.py, part_bend.py, part_spin.py, picture_parts_worker.py)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-21
- **Kyon laaya:** Navin, 23 Nov: "photorealistic cheej bhi pixels mein hisso mein batte taki parts move kr saken" (routeS: AI tasveer + SAM 2). E2: apne pixel moden.
- **Kya karta:** SAM se parts kaatna, neeche ki jagah LaMa se bharna (plate), part ka hinge par mudna (bend), cylinder par ghoomna (spin), speck-size part par dobara draw.
- **Kahan use hua:** r-series (11.6.3b), k-series, b3/b6c turbine; ISTEMAL picture_parts 0, part_spin 1.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (b6c turbine, E2 clips passed).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/picture_parts.py, part_bend.py, part_spin.py; tools/picture_parts_worker.py; vm_studio.cut_parts.
- **Kya deta:** Parts ki layers (WebP alpha), plates.
- **Aage:** Har film jahan cheez khud chale (F-0c).
- **NIYAM:** E2, F-0c, I2
- **Code (5 files):** `bie/brain/picture_parts.py` (419 lines, chale 3/25, tests 1); `bie/brain/part_bend.py` (145 lines, chale 0/6, tests 1); `bie/brain/part_spin.py` (198 lines, chale 1/9, tests 2); `tools/picture_parts_worker.py` (76 lines, chale 0/1, tests 1); `tools/vm_studio.py` (1727 lines, chale 16/59, tests 15)
- **PRs (49):** #166, #169, #171, #174, #176, #177, #179, #181, #183, #184, #185, #188, #190, #191, #192, #199, #200, #203, #204, #207, #208, #209, #212, #214, #215, #223, #237, #253, #254, #255, #260, #261, #262, #266, #270, #271, #272, #273, #274, #275 …

#### K072 · Tasveer ke rang ki jaanch (picture_colours.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-24 → 2026-11-24
- **Kyon laaya:** r4 (24 Nov): CF₀ ek tasveer mein neela, baaki mein amber. Har naam wala part film ke rang mein ho.
- **Kya karta:** Drawn tasveer mein har naam wale part ka rang jaanchta; galat ho to dobara draw.
- **Kahan use hua:** Film runs (ISTEMAL 8/19).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/picture_colours.py · vm_studio.recolour.
- **Kya deta:** Rang ki galti.
- **Aage:** Har film.
- **NIYAM:** N2
- **Code (1 files):** `bie/brain/picture_colours.py` (311 lines, chale 8/19, tests 1)
- **PRs (1):** #214

#### K073 · Film ki almaari: rang, nishaan, formula, haath ki lakeer (film_almaari.py, almaari/)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-03 → 2026-12-09
- **Kyon laaya:** Navin, 3 Dec: "yeh hara rango ka code hua ... aur bhi kayi basic cheejen effects, tools ... sab ki libraries bhi jod do".
- **Kya karta:** Icons (lucide), rough.js lakeeren, formula drawing, chitra (tasveer cards), LICENCES.json.
- **Kahan use hua:** Film runs (ISTEMAL 12/15).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai (1.3 MB).
- **BIE mein kahan, kab, kaise:** bie/brain/film_almaari.py, almaari/ · studio_film.with_cupboard.
- **Kya deta:** Almaari data player mein.
- **Aage:** Har subject ka saaman (icons, formula) yahan; TG-5 ka 'almaari se lo'.
- **NIYAM:** D8, TG-5
- **Code (1 files):** `bie/brain/film_almaari.py` (235 lines, chale 12/15, tests 2)
- **PRs (2):** #288, #359

#### K074 · Picture cupboard: rakhi tasveerein (picture_library.py, vm_studio.kept_pictures)

- **Maksad:** L3, L8 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-11-21 → 2026-11-21
- **Kyon laaya:** Navin, 21 Nov: "Haan, BIE mein banao" — achhi tasveer dobara kaam aaye.
- **Kya karta:** Library.json mein tasveer, uski line, verdict; nayi film use naam se le.
- **Kahan use hua:** Nov studio runs.
- **Darja (saboot):** 2 INTEGRATED (Nov). D8 (28 Nov): almaari yaad hai, nakal nahi; film ke liye 'pehle almaari' nahi.
- **Haal:** Hai; kam use.
- **BIE mein kahan, kab, kaise:** tools/picture_library.py; vm_studio.kept_pictures, cupboard.
- **Kya deta:** Rakhi tasveer.
- **Aage:** Notes aur game ke liye heading store.
- **NIYAM:** D8
- **Code (1 files):** `tools/picture_library.py` (82 lines, chale 0/3, tests 1)
- **PRs (2):** #181, #183

#### K075 · Story frames ke beech ke frames (film_tween.py) aur 3D/depth (film_3d.py, film_depth.py)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · **Tareekh:** 2026-12-02 → 2026-12-03
- **Kyon laaya:** Navin, 2 Dec: sir hilna "ajeeb ... ai ka kaam hai"; W3 jump check. 2.5D camera ("2.5 d camera kyu nahi bana").
- **Kya karta:** FILM model se in-between frames; jump/face_jump naap (YuNet); 3D scenes (NAHI: "Koi sa bhi achha ni laga"); depth maps (Depth Anything V2 Small).
- **Kahan use hua:** Golden film 11.6.3a ki kahani (W1–W4); depth film runs mein.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (golden film: "haan yeh sahi hai yeh golden namuna hai").
- **Haal:** tween hai (ISTEMAL 0 abhi); 3D people NAHI.
- **BIE mein kahan, kab, kaise:** tools/film_tween.py, film_3d.py, film_depth.py; vm_studio.story_tweens, depth_maps.
- **Kya deta:** Frames, depth maps.
- **Aage:** Itihaas/kahani wale subjects (Tareeka 1).
- **NIYAM:** W1, W3
- **Code (3 files):** `tools/film_tween.py` (176 lines, chale 0/9, tests 1); `tools/film_3d.py` (95 lines, chale 0/2, tests 1); `tools/film_depth.py` (41 lines, chale 0/1, tests 1)
- **PRs (6):** #274, #275, #276, #278, #279, #280

### 09 Film: player, look aur render

#### K076 · Film form ka roop aur player data (studio_film.py: player_data, finish_for_player, timing)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-21
- **Kyon laaya:** Film-first course studio stage 2 (Navin, 18 Nov). Har sentence par screen par kya (pins, moves, reacts) aur shabd par samay.
- **Kya karta:** Player JSON: shots, visual, pins, moves, reacts, words, sketches, camera track, roshni, figure panel, time mark (N8), timeline, word/act times, held moves, in_time, woken; kit sirf film ke molecule; film['molecules'] (take_molecules).
- **Kahan use hua:** Har film (ISTEMAL 97/157 studio_film functions).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18, b2, film A, golden).
- **Haal:** Hai, 4,365 lines.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_film.py player_data, finish_for_player, html, tall_html · film_build.
- **Kya deta:** Player data, film.html.
- **Aage:** Har film; tutor (L9) isi data par rukega.
- **NIYAM:** G2, N8, F-4, C4, H3
- **Code (1 files):** `bie/brain/studio_film.py` (4365 lines, chale 97/157, tests 23)
- **PRs (75):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

#### K077 · Film player (studio_player.html, studio_tall.html, studio_voice_player.js)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED
- **Kyon laaya:** Film ek page par: phone/tablet, full screen (F-2), English subtitle (F-1), sawaal ka card aur ghadi (C4, H3), naam (G2, G4).
- **Kya karta:** Shots chalata hai, parts hilata, reacts flash, words/cards, bubbles, sounds, camera; khadi phone ke liye tall page; controls fade.
- **Kahan use hua:** Har film; Navin ke passed films isi par.
- **Darja (saboot):** 5 FOUNDER ACCEPTED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_player.html, studio_tall.html · studio_film.html().
- **Kya deta:** film.html.
- **Aage:** Tutor (rukna, tap par sawaal: Lakshya L9 'Ungli se poochho').
- **NIYAM:** F-1, F-2, G2, G4, C4, H3

#### K078 · Film build (film_build.py), page dobara (page_again.py, studio_rewrap.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-30 → 2026-12-12
- **Kyon laaya:** Film page usi tarah banana jaise Navin ke passed films (2 Dec); passed film aaj ke player mein (studio_rewrap).
- **Kya karta:** Form + build spec → film page (voice, tasveerein, flip-books, sounds); purani film nayi form ke saath dobara.
- **Kahan use hua:** Har film run ('build 1' 0.9–2.5 min); b6c.
- **Darja (saboot):** 2 INTEGRATED (ISTEMAL 7/10).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/film_build.py, page_again.py, studio_rewrap.py · vm_claude_film.spec_of.
- **Kya deta:** film.html.
- **Aage:** Har film.
- **Code (3 files):** `tools/film_build.py` (292 lines, chale 7/10, tests 2); `tools/page_again.py` (60 lines, chale 0/0, tests 0); `tools/studio_rewrap.py` (90 lines, chale 0/4, tests 1)
- **PRs (10):** #245, #278, #279, #280, #281, #288, #285, #350, #367, #412

#### K079 · Film ko bina chalaye dekhna (film_look.py) aur dekhna (film_watch.py)

- **Maksad:** L3, V · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-02 → 2026-12-21
- **Kyon laaya:** Navin, 3 Dec 19:33: "scene planner ko pata hai kis frame par cheej hilni hai to seedha wahan pahuncho"; 2 Dec: "mere batane ki bajaye tum khud video dekho".
- **Kya karta:** Har line ke frames seedhe, size naap (phone par padhne layak), contrast (WCAG), words on words; poora dekhna aur MP4.
- **Kahan use hua:** Har film run ('look 1' 0.8–3.1 min).
- **Darja (saboot):** 2 INTEGRATED (ISTEMAL 2/2).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/film_look.py, film_watch.py · vm_claude_film.look_film.
- **Kya deta:** look.json (problems, advice), frames.
- **Aage:** Har film; course VCD ki jaanch.
- **Code (2 files):** `tools/film_look.py` (353 lines, chale 2/2, tests 2); `tools/film_watch.py` (380 lines, chale 2/13, tests 3)
- **PRs (14):** #273, #276, #277, #290, #292, #282, #297, #349, #350, #393, #412, #449, #452, #531

#### K080 · MP4 render frame dar frame (film_render.py, film_frame.py)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-10 → 2026-12-22
- **Kyon laaya:** Navin, 10 Dec (k17 vs demo): "film b is neat and smooth ... thoda neat and smooth". Camera jo dikhata hai woh kabhi na kaate.
- **Kya karta:** Page apni ghadi par frame dar frame record; do aadhe saath (8.5 → 5.6 min); har shot par tasveerein decode ka intezaar (PR #538, ~17% dheema); khaali stretch dobara render; camera frame ke andar.
- **Kahan use hua:** Har film run (render 4–15.6 min); 12.6 w11: 0 khaali stretch.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18 'b behtar').
- **Haal:** Hai. MP4 sirf Navin ko dikhane wali filmon ke liye (22 Dec ki maanyata).
- **BIE mein kahan, kab, kaise:** tools/film_render.py; bie/brain/film_frame.py · VM job field mp4.
- **Kya deta:** film.mp4, tall.mp4 (9:16).
- **Aage:** Render time kam (12.6: 311 mein 61 min render).
- **Code (2 files):** `tools/film_render.py` (409 lines, chale 15/15, tests 1); `bie/brain/film_frame.py` (302 lines, chale 13/14, tests 1)
- **PRs (6):** #385, #391, #381, #398, #531, #538

#### K081 · Film ki dhwani aur music (film_sound.py)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-02 → 2026-12-02
- **Kyon laaya:** Navin ka card, 2 Dec: "Awaazein + halka music".
- **Kya karta:** Paani, turbine, meeting, galatfahmi tootna, hall, taali, music bed — sab numpy se, koi library nahi.
- **Kahan use hua:** Film runs (ISTEMAL 13/14).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (golden film).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/film_sound.py · vm_studio.film_sounds.
- **Kya deta:** Sounds (data URIs).
- **Aage:** Game ki awaazein.
- **NIYAM:** W2
- **Code (1 files):** `bie/brain/film_sound.py` (268 lines, chale 13/14, tests 1)
- **PRs (3):** #273, #274, #277

#### K082 · Film ka per-line review page (film_review.py)

- **Maksad:** L3, V · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-01 → 2026-12-01
- **Kyon laaya:** 1 Dec ka review (task A6): har line ke teen frames, line, aur plan kya kehta tha.
- **Kya karta:** Review page.
- **Kahan use hua:** p4, g1 review.
- **Darja (saboot):** 2 INTEGRATED (Dec shuru).
- **Haal:** Hai; ab film_look aur Claude ki jaanch.
- **BIE mein kahan, kab, kaise:** bie/brain/film_review.py.
- **Kya deta:** Review HTML.
- **Aage:** Navin ke blind A/B pages ke saath.
- **Code (1 files):** `bie/brain/film_review.py` (133 lines, chale 0/6, tests 1)
- **PRs (1):** #270

### 10 Film: jaanch

#### K083 · Film form ke niyam checks (studio_film.problems aur rule checks)

- **Maksad:** L3, V · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-21
- **Kyon laaya:** NIYAM ke film niyam code se: E1, E4, E8, A5, E2, D8, F-3, N5/N6/N8, W4; ek waqt ek cheez (MAX_KINDS).
- **Kya karta:** 189 check messages: kaali shot, almaari, motion, joining/came_from (E4), path end (E1), bina bole chaal (E8), naming act (E2), still line (A5), sawaal, carry, place, parts, picture, teaching, teacher, plan, mechanism, layout, book lines, screen (MAX_KINDS), crowd, overlay, aatma, photo, compare, time, dream, figure.
- **Kahan use hua:** Har film run; 12.2/12.6 ke 647 issues inhi se.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (passed films ke floors: k18 30, imtihaan 42/42).
- **Haal:** Hai. E8 aur E2 sirf report (golden film ko chhoot).
- **BIE mein kahan, kab, kaise:** bie/brain/studio_film.py problems() aur *_problems · film_check, vm_claude_film.
- **Kya deta:** Problems ki suchi (SUMMARY.json).
- **Aage:** 12.2/12.6 ke 4 bade kinds (F-0a 171, A5 66, E4 64, E8 62) ka general hal (Hissa 2).
- **NIYAM:** E1, E4, E8, A5, E2, D8, F-3, N5, N6, N8, W4, E5, D6
- **Code (1 files):** `bie/brain/studio_film.py` (4365 lines, chale 97/157, tests 23)
- **PRs (75):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

#### K084 · Galti ki jaatiyan (film_faults.py) — W7

- **Maksad:** L3, V · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-12-04 → 2026-12-16
- **Kyon laaya:** Navin, 4 Dec 14:23: "in galtiyo ko bade level par geralise krke in galtiyo ka type jaanke ... nayi galtiyan kya ho sakti hai". Nau vaade (promises).
- **Kya karta:** Copies chhoot gayi, carrier wapas, likhi equation balance nahi, shabd par shabd, chalti cheez par naam, words ke neeche chalti cheez, chaal na dikhi.
- **Kahan use hua:** Film runs (ISTEMAL 27/28).
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (galat film par pakadta, golden par chup).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/film_faults.py · film_look, film_check.
- **Kya deta:** Faults by promise.
- **Aage:** Har nayi galti ki jaati yahan pehle test ke saath.
- **NIYAM:** W7
- **Code (1 files):** `tools/film_faults.py` (571 lines, chale 27/28, tests 1)
- **PRs (5):** #297, #349, #393, #449, #452

#### K085 · Film maker ka self-check (film_check.py)

- **Maksad:** L3, V · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-03 → 2026-12-17
- **Kyon laaya:** Navin, 2 Dec 22:47: film step ka maker khud BIE ke checks chalaye.
- **Kya karta:** Form par studio_film.problems + film_faults chhaapta.
- **Kahan use hua:** Har film run (ISTEMAL 6/7).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/film_check.py · maker ka read-only command.
- **Kya deta:** Self-check report.
- **Aage:** Har film.
- **Code (1 files):** `tools/film_check.py` (190 lines, chale 6/7, tests 4)
- **PRs (9):** #280, #281, #290, #285, #286, #297, #343, #383, #459

#### K086 · Sach: film ko settled science se challenge (sach.py) aur gyaan (gyaan.py)

- **Maksad:** L3, V · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-12-17 → 2026-12-18
- **Kyon laaya:** Mutation testing (17 Dec) ne dikhaya checks science ki galti nahi pakadte; Navin aur Astra: "beyond keyword matching".
- **Kya karta:** sach: shabd, charge, look-alike, raasta, naam ko process ke tay sach se; gyaan: daave ko structure (kaun/kya/kahan/kitna) mein padhkar knowledge data se (supported/contradicted/unverified).
- **Kahan use hua:** Film runs (ISTEMAL sach 21/21, gyaan 19/30). Mutation: charge 63 → 138/139, molecule 5 → 8/8, side 11 → 23/29, naam 1 → 6/7; numbers 2/41.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (mutation par). Naye wordings par generalise nahi kiya (Batch 3: 1/30).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/sach.py, gyaan.py · film stage problems.
- **Kya deta:** Science findings.
- **Aage:** Teesra track (verification): har saancha ke niyam pehle kitaab aur science se jaanche.
- **Code (2 files):** `bie/brain/sach.py` (405 lines, chale 21/21, tests 2); `bie/brain/gyaan.py` (838 lines, chale 19/30, tests 2)
- **PRs (5):** #470, #472, #474, #459, #477

### 07 Film: form aur dimaag

#### K087 · Director ki hidayat aur tasveer ke prompt (studio_film: messages, look_for, image_prompt)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-21
- **Kyon laaya:** Film maker (AI) ko ek jaisi hidayat: Navin ke film niyam, aatma, naksha, golden, kitaab; tasveer ka look ek (F-0b Hybrid; science matte).
- **Kya karta:** Maker ke messages (niyam, golden, almaari, teacher, kitaab ke hisse); tasveer ka prompt (look, close view, structure words, route clause, E2 step prompt); purane studio path ka write/_ask.
- **Kahan use hua:** Film runs (plan step ka message); Nov studio films.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_film.py messages, look_rule, zoom_rule, _aatma_part, _naksha_part, _overview_part, _library_part, _teacher_part, golden_part, _book_part, look_for, style_for, close_view, image_prompt, step_prompt, route_clause.
- **Kya deta:** Prompt text.
- **Aage:** Formats pehle se dene se token kam (Hissa 2: 3.2).
- **NIYAM:** F-0b, D6, K1
- **Code (1 files):** `bie/brain/studio_film.py` (4365 lines, chale 97/157, tests 23)
- **PRs (75):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

#### K088 · NCERT line → film: coverage (studio_film.coverage, coverage_page, taught_elsewhere)

- **Maksad:** L3, L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-21
- **Kyon laaya:** Navin, 29 Oct: "har video ke saath dikhao ki kitaab ki kaun-si lines usne padhaayi"; F-0a: har NCERT line padhai jaaye.
- **Kya karta:** Har book line kaunse sentence ne padhayi, kya kitaab se aage; heading ke parts milake jaanch; Navin ke liye NCERT-to-film page.
- **Kahan use hua:** Film runs; heading films (vm_studio.heading_book_lines).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_film.py coverage, coverage_page, taught_elsewhere, heading_lines, figure_lines.
- **Kya deta:** Coverage map, review page.
- **Aage:** Har film; notes ke liye bhi.
- **NIYAM:** F-0a, B2
- **Code (1 files):** `bie/brain/studio_film.py` (4365 lines, chale 97/157, tests 23)
- **PRs (75):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

### 08 Film: tasveer aur aankh

#### K089 · Points rakhna aur parts maangna (studio_film: place_items, apply_places, part_requests, parts_record)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-21
- **Kyon laaya:** Maker tasveer par points rakhe (place step); I2: har tasveer ke kate parts ka record, dobara kaam aaye.
- **Kya karta:** Shot ke har point ki suchi, checker ke points wapas (sahi hon to), kaun part katna hai, cutter ke liye requests, parts record, pehle ke parts ka guide, acts page.
- **Kahan use hua:** Film runs (place step).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai; heading ke films ke paar I2 baaki.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_film.py place_items, add, acted_parts, place_messages, _within, apply_places, pointed_parts, _molecule_part, part_requests, place, _part_key, earlier_parts, parts_record, acts_page.
- **Kya deta:** Points, part requests, record.json.
- **Aage:** Almaari: kate parts dobara.
- **NIYAM:** I2
- **Code (1 files):** `bie/brain/studio_film.py` (4365 lines, chale 97/157, tests 23)
- **PRs (75):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

### 11 Awaaz aur bhasha

#### K090 · Narrator ki awaaz (studio_voice.py)

- **Maksad:** L7 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-16
- **Kyon laaya:** Film Hinglish mein, teacher ke ruk-ruk ke saath; F-0d: Navin ki apni awaaz, achhi lage (1 Dec).
- **Kya karta:** Kokoro (MIT/Apache) Hindi/Hinglish aur English; teacher pauses (full stop, ';', sawaal 2 s C4, socho 3 s H3); word timings; Navin ka tone colour (jab set ho).
- **Kahan use hua:** Har film (ISTEMAL 16/37); Navin ki pasand: hf_alpha (Monsoon) awaaz.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (films ki awaaz). Navin ki apni awaaz: abhi nahi lagi.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_voice.py · film build.
- **Kya deta:** Awaaz (WAV/data), word times.
- **Aage:** Chhe bhashayein (L7); Navin ki apni awaaz (IndicF5 / recording se).
- **NIYAM:** F-0d, C4, H3
- **Code (1 files):** `bie/brain/studio_voice.py` (626 lines, chale 21/37, tests 5)
- **PRs (16):** #166, #174, #179, #184, #185, #186, #193, #190, #199, #213, #216, #245, #247, #277, #411, #446

#### K091 · Hinglish line ek saans mein (bolna.py, bolna_shabd.json)

- **Maksad:** L7 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-11-30 → 2026-12-01
- **Kyon laaya:** Navin, 30 Nov: "vakya toota toota sa ho jata hai"; har shabd apni awaaz mein.
- **Kya karta:** Roman Hinglish line ko Hindi aur English shabdon mein baant kar ek baar mein bolna; ड़/ढ़ espeak ki awaaz.
- **Kahan use hua:** Film runs (ISTEMAL 10/13).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (films).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/bolna.py · studio_voice.
- **Kya deta:** Bolne ka roop.
- **Aage:** Har Hinglish film; doosri bhashaon ke mix.
- **Code (1 files):** `bie/brain/bolna.py` (237 lines, chale 10/13, tests 1)
- **PRs (3):** #247, #259, #269

#### K092 · Chapter ke shabdon ka uchharan (uchharan.py)

- **Maksad:** L7 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-01 → 2026-12-01
- **Kyon laaya:** Navin, 30 Nov: "right and clear pronounciation of english and hindi words ... Indian accent".
- **Kya karta:** Chapter ki shabd-suchi banata, faster-whisper se sun kar jaanchta (voice step 2).
- **Kahan use hua:** Chapter 11 voice step 2 (ISTEMAL 1/12).
- **Darja (saboot):** 2 INTEGRATED (ek chapter).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/uchharan.py · vm_studio.said_words, hearer.
- **Kya deta:** Uchharan suchi.
- **Aage:** Har naye chapter se pehle (~1 ghanta, Navin ne poocha tha).
- **Code (1 files):** `bie/brain/uchharan.py` (190 lines, chale 1/12, tests 1)
- **PRs (2):** #254, #259

#### K093 · Autodub aur English subtitle (studio_dub.py, studio_revoice.py)

- **Maksad:** L7 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-11-21 → 2026-11-30
- **Kyon laaya:** Navin, 21 Nov: "bolne wali voice autodub ho jaaye dusri bhasha ke mix mein", bina kharche. F-1: subtitle English.
- **Kya karta:** Bani film ko doosri bhasha mix mein; English subtitle; film ko doosri awaaz se dobara bolna.
- **Kahan use hua:** en1 (11.6.3 ke English dub); revoice tests.
- **Darja (saboot):** 2 INTEGRATED (en1).
- **Haal:** Hai; har film ka English dub abhi chalana baaki (F-1).
- **BIE mein kahan, kab, kaise:** bie/brain/studio_dub.py; tools/studio_revoice.py · stage dub.
- **Kya deta:** english.json, dubbed page.
- **Aage:** Chhe bhashayein (Tamil, Telugu, Malayalam, Marathi …).
- **NIYAM:** F-1
- **Code (2 files):** `bie/brain/studio_dub.py` (304 lines, chale 0/13, tests 1); `tools/studio_revoice.py` (199 lines, chale 0/9, tests 1)
- **PRs (5):** #184, #185, #199, #205, #252

#### K094 · Navin ki apni awaaz (vm_voice.py, vm_voice_worker.py, voice_tone.py)

- **Maksad:** L7 · **Darja:** 1 IMPLEMENTED · **Tareekh:** 2026-11-11 → 2026-11-21
- **Kyon laaya:** Navin ki recording VM par private (5 Nov cards); F-0d: films unki awaaz mein, achhi lage.
- **Kya karta:** Upload page (ek baar), Chatterbox Multilingual clone, CPU naap; tone colour sirf saaf hisson se.
- **Kahan use hua:** Clone voice ki CPU naap (20 Nov), Q14 Chatterbox conversion (21 Nov), IndicF5 test (30 Nov).
- **Darja (saboot):** 1 IMPLEMENTED (tests). Production mein nahi.
- **Haal:** Hai; Navin ki nayi recording/engine ka faisla baaki.
- **BIE mein kahan, kab, kaise:** tools/vm_voice.py, vm_voice_worker.py, voice_tone.py; deployment/codex-vm/bie-voice-upload.
- **Kya deta:** Clone awaaz.
- **Aage:** Navin ka faisla (awaaz ka engine) ke baad har film.
- **NIYAM:** F-0d
- **Code (3 files):** `tools/vm_voice.py` (522 lines, chale 0/24, tests 1); `tools/vm_voice_worker.py` (166 lines, chale 0/6, tests 0); `tools/voice_tone.py` (106 lines, chale 0/5, tests 1)
- **PRs (5):** #158, #160, #159, #184, #185

### 12 Game (khel)

#### K095 · Game form aur uske checks (khel.py, bie.khel/1)

- **Maksad:** L4 · **Darja:** 5 FOUNDER ACCEPTED · **Tareekh:** 2026-12-13 → 2026-12-16
- **Kyon laaya:** Navin, 12 Dec (demo v2 par): "excellent work buddy"; card: "Pehle game, phir kitabein". BIE wahi game khud banaye.
- **Kya karta:** Game form: kitaab ki lines shabdshah, har galat choice ka kaaran, har chaal se pehle sawaal, ginti kabhi khaali se nahi; checks: jawab na batana, challenge sikhaya hua hi, bekaar sawaal, NCERT naam nahi, mechanism shape ke hisaab se; naya: line par naam ke registers.
- **Kahan use hua:** kh1–kh6 (11.6, 11.7.2, 11.8); 12.6 ka game (24 M, 55.8 min).
- **Darja (saboot):** 5 FOUNDER ACCEPTED: kh6 (11.8) "yeh game passed hai" (14 Dec), locked.
- **Haal:** Hai, 910 lines.
- **BIE mein kahan, kab, kaise:** bie/brain/khel.py · vm_claude_khel, tools/khel_check.py.
- **Kya deta:** Problems; NAYA.md (game ke naye facts).
- **Aage:** Har heading; doosre subjects ke characters/story mechanisms (Navin, 14 Dec).
- **Code (2 files):** `bie/brain/khel.py` (910 lines, chale 0/32, tests 3); `tools/khel_check.py` (90 lines, chale 0/3, tests 1)
- **PRs (13):** #414, #415, #416, #418, #421, #422, #423, #426, #428, #429, #435, #446, #442

#### K096 · Game player aur mechanisms (khel/*.js, khel_shell.html)

- **Maksad:** L4 · **Darja:** 5 FOUNDER ACCEPTED · **Tareekh:** 2026-12-13 → 2026-12-13
- **Kyon laaya:** Navin, 13–14 Dec: "500 games ... same na lage"; gun/sling/balance/railway/conveyor/debate; "gulel ya gun ke andar sahi molecule bharke shoot".
- **Kya karta:** Player: shabd muh se bulbule mein, key word apne rang mein (tap = cheez chamke), sparks; mechanisms: sling, launcher (gun), catch, balance (dukaan), railway switch, conveyor, debate, true/false judge, boss, fast round, dominoes; reaction tap (RDKit balance); dost sirf mechanism ke andar.
- **Kahan use hua:** kh4–kh6; 12.6 ka game.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (kh6).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/khel/khel_core.js, khel_mech.js, khel_art.js, khel_world.js, khel.css, khel_shell.html · tools/khel_build.py.
- **Kya deta:** game.html.
- **Aage:** Har heading; 3D/interactive 2D (doosre subjects).
- **Code (1 files):** `tools/khel_build.py` (81 lines, chale 0/1, tests 0)
- **PRs (3):** #414, #415, #423

#### K097 · Game ki duniya code se (khel_world.py)

- **Maksad:** L4 · **Darja:** 5 FOUNDER ACCEPTED · **Tareekh:** 2026-12-13 → 2026-12-14
- **Kyon laaya:** Game film ki tasveer aur map par; brain sirf point bataye, code duniya banaye (12–13 Dec).
- **Kya karta:** Har jagah cheez ke beech, naam chips ek doosre ko na dhakein, chehre, bead slots, phone par poore view, spin frames.
- **Kahan use hua:** kh1–kh6 (k18 ke map par demo ki har jagah 30 units ke andar).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (kh6).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/khel_world.py · vm_claude_khel.
- **Kya deta:** World data.
- **Aage:** Har game.
- **Code (1 files):** `bie/brain/khel_world.py` (497 lines, chale 0/18, tests 1)
- **PRs (4):** #415, #418, #420, #429

#### K098 · Khel jod: mechanism code chune (khel_jod.py)

- **Maksad:** L4 · **Darja:** 5 FOUNDER ACCEPTED · **Tareekh:** 2026-12-13 → 2026-12-14
- **Kyon laaya:** Navin, 13 Dec: "different possible combinations so that student does not feel the same".
- **Kya karta:** Har sawaal ka mechanism round dar round, har round alag, sab ek baar pehle, deterministic; padosi headings alag.
- **Kahan use hua:** kh4–kh6 (kh5 ka form: 12/31 → 28/31 sawaal mechanism ke saath).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (kh6).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/khel_jod.py · khel build.
- **Kya deta:** Mechanism choice.
- **Aage:** Har game.
- **Code (1 files):** `bie/brain/khel_jod.py` (283 lines, chale 0/13, tests 2)
- **PRs (6):** #423, #424, #426, #428, #429, #430

#### K099 · Play-tester aur game ki aankh (khel_play.py, khel_eye_test.py)

- **Maksad:** L4, V · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-12-13 → 2026-12-19
- **Kyon laaya:** Bot har round khel le (Lakshya L4 naap); AI picture review (~16.5 M of 25 M) code se ghate (Navin, 15 Dec: tab tak review rahe).
- **Kya karta:** Asli browser mein drag/tap, har round aur challenge, galat pehle; shots mein: cheez dhaki, kinare se kati, khaali kagaz, code dikhe; mutation test: 5/5 pakde.
- **Kahan use hua:** kh1–kh6; 52 review fixes mein ~38 isi kind ke.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED.
- **Haal:** Hai; AI review abhi bhi chalta hai.
- **BIE mein kahan, kab, kaise:** tools/khel_play.py, khel_eye_test.py · stage khel.
- **Kya deta:** Play report, shots.
- **Aage:** Game ka AI review hata dena jab code utna pakde.
- **Code (2 files):** `tools/khel_play.py` (746 lines, chale 0/24, tests 2); `tools/khel_eye_test.py` (103 lines, chale 0/6, tests 1)
- **PRs (9):** #415, #416, #423, #426, #428, #429, #430, #450, #502

#### K100 · Game stage on VM (vm_claude_khel.py) aur maker skill (bie-khel-maker)

- **Maksad:** L4 · **Darja:** 5 FOUNDER ACCEPTED · **Tareekh:** 2026-12-13 → 2026-12-19
- **Kyon laaya:** Navin ka security card (13 Dec): stage khel, ek read-only command (khel_check), Claude ka demo chhupa.
- **Kya karta:** Plan → BIE check → kaat → world → awaazein (language step alag) → page → play → review → publish.
- **Kahan use hua:** kh1 (57 min), kh2 (66), kh3 (76), kh4 (40), kh5 (48), kh6 (57); 12.6 game (55.8 min, 24 M).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (kh6).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/vm_claude_khel.py · VM job {"stage":"khel"}; .claude/skills/bie-khel-maker.
- **Kya deta:** game.html, NAYA.md.
- **Aage:** Har heading; kharcha 25 M → kam (review code se).
- **Code (1 files):** `tools/vm_claude_khel.py` (623 lines, chale 0/25, tests 1)
- **PRs (7):** #415, #416, #420, #423, #435, #508, #509

#### K101 · Purane game rasta (game.py, game_build.py, game_runtime.py, game_levels.py, studio_game.py, game_bot.mjs)

- **Maksad:** L4 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-12-16
- **Kyon laaya:** Oct: "learning itself is the game" (Section 6); Nov: video ki kahani game level; studio stage 3.
- **Kya karta:** Game design, 3 engines (drag, branch, slider), bot; game levels (5 mechanics); studio game (film photo par).
- **Kahan use hua:** Oct–Nov offline/Money; Phase 1 game level passed (Money, Entry 45).
- **Darja (saboot):** 2 INTEGRATED (Nov). Dec ke khel ne jagah li.
- **Haal:** Hai; Dec mein nahi chala.
- **BIE mein kahan, kab, kaise:** bie/brain/game*.py, studio_game.py.
- **Kya deta:** Purane game data.
- **Aage:** Retire karna ya khel mein milana (TARAZU: do runtimes).
- **Code (5 files):** `bie/brain/game.py` (217 lines, chale 0/7, tests 2); `bie/brain/game_build.py` (263 lines, chale 0/8, tests 3); `bie/brain/game_runtime.py` (400 lines, chale 0/2, tests 1); `bie/brain/game_levels.py` (410 lines, chale 0/12, tests 3); `bie/brain/studio_game.py` (294 lines, chale 0/12, tests 2)
- **PRs (10):** #41, #42, #72, #132, #140, #142, #146, #155, #166, #446

### 13 Living Book (notes)

#### K102 · Living Book, studio stage 4 (studio_book.py, studio_book_player.html)

- **Maksad:** L5 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-16
- **Kyon laaya:** Navin, 18 Nov: films pehle, phir game, phir notes jo films ko sahara dein (Monsoon notes jaisa); 3 Dec: nayi film stage ki heading ke notes.
- **Kya karta:** Har sawaal/heading ke notes: film ki tasveerein, sawaal-jawab; book player.
- **Kahan use hua:** Monsoon (demo), Q14, 11.6.3 heading notes (3 Dec), 12.6 notes (Codex, 12.2 min).
- **Darja (saboot):** 2 INTEGRATED. Quality: 12.6 ke notes saade cards, 6 sawaal ek jaise (Claude ki raay): Living Book bar se door.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_book.py · vm_studio.heading_book, book.
- **Kya deta:** book.html.
- **Aage:** L5: bachcha bina film ke samajh le; namuna 12.4.2 (one path).
- **NIYAM:** N5
- **Code (1 files):** `bie/brain/studio_book.py` (167 lines, chale 2/8, tests 2)
- **PRs (3):** #166, #283, #446

#### K103 · Purane notes (notes.py, notes_render.py, notes_pages.py, show_writers.py)

- **Maksad:** L5 · **Darja:** 1 IMPLEMENTED · **Tareekh:** 2026-10-22 → 2026-11-11
- **Kyon laaya:** Navin ka summariser design (Section 7): sawaal-based slides, teen gehraai; Phase 1 notes page slot.
- **Kya karta:** Slides (kya/kyun/kaise…), quick/samjho/gehraai, source pages, 'kitaab mein nahi', infographic; notes page slot (ek sawaal ek page).
- **Kahan use hua:** Oct offline; Money (Phase 1, Entry 45: notes ko shape saamne chahiye).
- **Darja (saboot):** 1 IMPLEMENTED / 2 INTEGRATED (Nov).
- **Haal:** Hai; Dec mein nahi chala.
- **BIE mein kahan, kab, kaise:** bie/brain/notes.py, notes_render.py, notes_pages.py, show_writers.py.
- **Kya deta:** Notes deck.
- **Aage:** Living Book ke design mein seedha kaam aaye (teen gehraai, source pages, latest update).
- **Code (4 files):** `bie/brain/notes.py` (227 lines, chale 0/6, tests 2); `bie/brain/notes_render.py` (169 lines, chale 0/1, tests 2); `bie/brain/notes_pages.py` (173 lines, chale 0/5, tests 2); `bie/brain/show_writers.py` (210 lines, chale 0/11, tests 2)
- **PRs (9):** #41, #42, #132, #133, #140, #142, #143, #146, #155

### 14 Subjects aur PYQ lab

#### K104 · Toolbox: auzaar-ghar (bie/toolbox, 3 batches)

- **Maksad:** L6 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-25 → 2026-11-02
- **Kyon laaya:** Task 046a (25 Oct): har subject ke dikhane ke auzaar (graph, chart, wave, ECG, timeline, orbits, map, beam…), licence gate ke saath.
- **Kya karta:** Registry, resolver, sources, demo clips; electrical, mechanical, civil, earth, astronomy, aerospace, geography, history, polity, economics, law, psychology, languages; licence_policy.json.
- **Kahan use hua:** Toolbox demos (Oct); bridge se film mein (Dec).
- **Darja (saboot):** 2 INTEGRATED (demos); film mein sirf graph.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/toolbox/; tools/toolbox_demos.py, toolbox_page.py, toolbox_setup.py; artifact 'BIE Auzaar-ghar'.
- **Kya deta:** Blocks, licensed data.
- **Aage:** Bridge ke zariye Physics/Geography films (TAIYAARI: 8 → 30 chapter).
- **Code (35 files):** `bie/toolbox/__init__.py` (15 lines, chale 0/0, tests 11); `bie/toolbox/adapters/__init__.py` (4 lines, chale 0/0, tests 3); `bie/toolbox/adapters/aero.py` (78 lines, chale 0/2, tests 1); `bie/toolbox/adapters/astro.py` (169 lines, chale 0/6, tests 3); `bie/toolbox/adapters/base.py` (115 lines, chale 0/5, tests 2); `bie/toolbox/adapters/behaviour.py` (50 lines, chale 0/2, tests 1); `bie/toolbox/adapters/biology.py` (75 lines, chale 0/2, tests 1); `bie/toolbox/adapters/blender.py` (74 lines, chale 0/4, tests 2); `bie/toolbox/adapters/chemistry.py` (110 lines, chale 0/4, tests 1); `bie/toolbox/adapters/earth.py` (244 lines, chale 0/7, tests 2); `bie/toolbox/adapters/economics.py` (62 lines, chale 0/2, tests 1); `bie/toolbox/adapters/electrical.py` (121 lines, chale 0/4, tests 1); +23 aur
- **PRs (18):** #69, #70, #71, #72, #74, #78, #82, #83, #91, #93, #99, #102, #111, #112, #114, #115, #120, #121

#### K105 · PYQ lab (studio_pyq.py, pyq_math, pyq_chem, pyq_bio, pyq_models)

- **Maksad:** L6 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-11-19 → 2026-11-20
- **Kyon laaya:** Navin, 19 Nov: PYQ sawaal concept ki visual jaanch ka darwaza; physics, chemistry, biology.
- **Kya karta:** Paanch stage; pyq_math (exact fractions, units, kadam), pyq_chem (RDKit par curly arrows), pyq_bio (n + n = 2n), pyq_models (projectile waghera ek interface).
- **Kahan use hua:** PYQ lab ke pehle VM runs (19 Nov: physics, chemistry, biology).
- **Darja (saboot):** 2 INTEGRATED (Nov).
- **Haal:** Hai; Dec mein nahi chala.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_pyq.py, pyq_*.py · vm_studio stage pyq.
- **Kya deta:** PYQ investigation page.
- **Aage:** Exam pattern aur question bank (one path ka hissa); Chemistry ke mechanism (TAIYAARI N-chem).
- **Code (5 files):** `bie/brain/studio_pyq.py` (417 lines, chale 0/12, tests 1); `bie/brain/pyq_math.py` (387 lines, chale 0/27, tests 1); `bie/brain/pyq_chem.py` (550 lines, chale 0/29, tests 1); `bie/brain/pyq_bio.py` (232 lines, chale 0/4, tests 1); `bie/brain/pyq_models.py` (194 lines, chale 0/7, tests 1)
- **PRs (2):** #171, #174

#### K106 · Kit ke molecule RDKit se (molecule_real.py, molecule_kit.json)

- **Maksad:** L6, L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-11-30 → 2026-12-21
- **Kyon laaya:** E2 (Navin, 28 Nov): line jo molecule naam le, woh asli structure se bane; NADPH teen balls par Navin ne pakda.
- **Kya karta:** Kit ke har molecule ka 2D drawing RDKit 3D se; 21 Dec: kisi bhi SMILES ka drawing, lambi chain seedhi, fat ka 'E' layout.
- **Kahan use hua:** Film runs (ISTEMAL 10/12); game ke reactions.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (r3 NADPH demo passed; films).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/molecule_real.py · studio_film.KIT, chhaya_film.
- **Kya deta:** Molecule drawing (atoms, bonds).
- **Aage:** Chemistry ki banawat (Lewis, VSEPR) TAIYAARI N-chem.
- **NIYAM:** E2
- **Code (1 files):** `bie/brain/molecule_real.py` (267 lines, chale 10/12, tests 2)
- **PRs (3):** #253, #428, #534

#### K107 · Economics graph aur 3D models (video/econ_graph.py, video/models3d.py)

- **Maksad:** L6 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-11-11 → 2026-11-12
- **Kyon laaya:** Sloman book (5–11 Nov): graph economics se, haath ke points se nahi; Navin 5 Nov: "3d models objects duniya process bna sakte ho".
- **Kya karta:** Demand/supply se equilibrium, surplus, tax wedge; parametric 3D (factory, port, city, farm).
- **Kahan use hua:** Sloman pilot (Nov).
- **Darja (saboot):** 2 INTEGRATED (Nov).
- **Haal:** Hai; Dec mein nahi chala.
- **BIE mein kahan, kab, kaise:** bie/brain/video/econ_graph.py, models3d.py; tools/models3d_stills.py.
- **Kya deta:** Graph/3D spec.
- **Aage:** Economics chapters (Class 11 Economics).
- **Code (3 files):** `bie/brain/video/econ_graph.py` (609 lines, chale 0/51, tests 3); `bie/brain/video/models3d.py` (200 lines, chale 0/15, tests 2); `tools/models3d_stills.py` (120 lines, chale 0/3, tests 1)
- **PRs (2):** #155, #164

### 15 VM aur jobs

#### K108 · VM job runner (codex_vm.py) aur setup (deployment/codex-vm)

- **Maksad:** L12 · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-10-22 → 2026-12-22
- **Kyon laaya:** Navin ki private machine: ChatGPT Pro (Codex) aur Claude plan se kaam, public repo ke workflows kabhi nahi (Task 044, 22 Oct).
- **Kya karta:** codex-jobs branch se job padhna (har 2 min), validate (har field), argv (shell nahi), do workers saath (assembly line), paused chapter jobs, results blindtest-results par, bank aur backup sections, ganit files, Java/OPSIN fetch, tesseract.
- **Kahan use hua:** Har VM job (Oct se ~400+ runs; 327 runs data bank mein).
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (27 test files).
- **Haal:** Hai. Security-sensitive: naya stage/command Navin ki haan se.
- **BIE mein kahan, kab, kaise:** tools/codex_vm.py (systemd bie-codex-poll.timer); deployment/codex-vm/setup.sh, bie-setup, bie-claude-setup, bie-vault-setup.
- **Kya deta:** Run folders (runs/vm-<id>-<stage>).
- **Aage:** One button (L12): ek job se poori kitaab; 'kaam par lagana' (TG-6 point 5).
- **NIYAM:** W6
- **Code (1 files):** `tools/codex_vm.py` (821 lines, chale 0/23, tests 27)
- **PRs (59):** #43, #67, #77, #80, #84, #85, #106, #111, #121, #127, #133, #166, #171, #160, #185, #190, #192, #200, #207, #209, #212, #225, #226, #227, #229, #233, #239, #260, #261, #270, #271, #280, #281, #283, #286, #289, #292, #298, #301, #316 …

#### K109 · Course studio stages (vm_studio.py)

- **Maksad:** L12 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-21
- **Kyon laaya:** VM job section studio (Navin, 18 Nov): questions, naksha, script, films, games, book, dub, pyq, student/reviewer.
- **Kya karta:** Stages: questions, naksha, script (purana Codex), films (purana), games, book, dub, pyq, review layers; tasveer, parts kaatna, depth, sounds, uchharan.
- **Kahan use hua:** Nov–Dec studio jobs; Dec mein film/tags ka kaam vm_claude_* mein gaya (ISTEMAL 16/59).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai, 1,727 lines.
- **BIE mein kahan, kab, kaise:** tools/vm_studio.py · VM job section studio.
- **Kya deta:** Stage ke outputs.
- **Aage:** Purane stages ko retire ya vm_claude_* mein milana; naksha/book/dub stages chalte rahenge.
- **Code (1 files):** `tools/vm_studio.py` (1727 lines, chale 16/59, tests 15)
- **PRs (47):** #166, #169, #171, #174, #176, #177, #179, #181, #183, #184, #185, #188, #190, #191, #192, #199, #200, #203, #204, #207, #208, #209, #212, #214, #215, #223, #237, #253, #254, #255, #260, #261, #262, #266, #270, #271, #272, #273, #274, #275 …

#### K110 · GitHub Actions ke live runs aur one-button (task038-live-ai.yml, p1-one-button.yml, run_brain.py, run_blind_test.py)

- **Maksad:** L12 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-20 → 2026-12-15
- **Kyon laaya:** Live AI sirf Actions mein (Task 038, 20 Oct); Phase 1 ka 'ek button' (Task 048, 3 Nov).
- **Kya karta:** run_brain: sections (understand, lesson, director, visual, notes, game) asli chapter par; blind test (keys probe, smoke, blind); one-button plumbing.
- **Kahan use hua:** Task 038 blind test; Oct–Nov brain runs; Money one-button (Entry 46).
- **Darja (saboot):** 2 INTEGRATED (Oct–Nov).
- **Haal:** Hai; Dec mein VM path.
- **BIE mein kahan, kab, kaise:** tools/run_brain.py, run_blind_test.py; .github/workflows/task038-live-ai.yml, p1-one-button.yml.
- **Kya deta:** Run folders.
- **Aage:** Unseen Chapter Challenge mein poori chain.
- **Code (2 files):** `tools/run_brain.py` (532 lines, chale 0/8, tests 6); `tools/run_blind_test.py` (361 lines, chale 0/11, tests 3)
- **PRs (23):** #37, #41, #42, #43, #45, #51, #53, #60, #67, #74, #84, #85, #94, #100, #105, #111, #118, #121, #127, #133, #134, #161, #442

### 16 Data bank aur vault

#### K111 · Data bank ka index (data_bank.py)

- **Maksad:** L10 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-16 → 2026-12-17
- **Kyon laaya:** Navin, 15 Dec (The long road): har run ka record (input, output, verdict), apne model ki neev; training default 'nahi'.
- **Kya karta:** Har run ek record: kya, kisne, kharcha, status, kahan se aaya, har file content address se, Navin ka verdict; collections (visual 179, teaching 50, …); eligibility, leak check; sirf public repo ke bahar.
- **Kahan use hua:** 327 runs, 11 verdict ke saath, 0 training ke liye; VM par private copy (bank-copy-1, bank-refresh-1).
- **Darja (saboot):** 2 INTEGRATED (VM par private copy).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/data_bank.py · VM job section bank.
- **Kya deta:** Index (private).
- **Aage:** L10 apna model; evaluation set alag; vakil ke scope ke andar.
- **Code (1 files):** `tools/data_bank.py` (603 lines, chale 0/29, tests 2)
- **PRs (3):** #454, #457, #461

#### K112 · Encrypted backup vault (bank_backup.py, vault/restore.html, vault/release.py)

- **Maksad:** L10 · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-12-17 → 2026-12-18
- **Kyon laaya:** Navin, 17 Dec: alag private repo mein encrypted backups; master key sirf unke paas; page kabhi auto-update nahi.
- **Kya karta:** age (pyrage) se Navin ke public lock par seal; har version har jagah; verify chhe haal; offline restore page (key banana, poora version jaanchna); release ek kadam mein (CSP hash, fingerprint, pins); bievault user sirf do sudo commands.
- **Kahan use hua:** Tests aur offline browser test; VM par permanent setup Navin ki haan ka intezaar.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED. Permanent setup baaki (Navin ki explicit haan + Astra review).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/bank_backup.py, tools/vault/restore.html, tools/vault/release.py; deployment/codex-vm/bie-vault-setup.
- **Kya deta:** Encrypted versions.
- **Aage:** Navin ki haan ke baad VM par.
- **Code (2 files):** `tools/bank_backup.py` (746 lines, chale 0/40, tests 3); `tools/vault/release.py` (164 lines, chale 0/10, tests 2)
- **PRs (5):** #471, #473, #463, #476, #479

### 17 Speed, kharcha aur istemal

#### K113 · Istemal register (istemal.py, docs/roadmap/ISTEMAL.md)

- **Maksad:** L8 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-21 → 2026-12-21
- **Kyon laaya:** Navin, 21 Dec 12:11: "kya fayda hai kitabon wale kaam se courses se ... jab wo use hi na kare system jab unki jarurat ho".
- **Kya karta:** Har VM job (aur uske eyes/look/render) ne BIE ke kaunse functions chalaye, ISTEMAL.json; usse register: kya chala, kya nahi.
- **Kahan use hua:** 23 runs: bie/brain 50 modules chale (518/2,305 functions), tools 15, purane packages 2.
- **Darja (saboot):** 2 INTEGRATED (film aur tags stage).
- **Haal:** Hai. Script/khel jobs ka record VM Claude login ke baad.
- **BIE mein kahan, kab, kaise:** tools/istemal.py · har VM job ke ant mein.
- **Kya deta:** ISTEMAL.json, ISTEMAL.md.
- **Aage:** Har bani cheez ka 'wire karo ya retire karo' faisla (Hissa 2).
- **Code (1 files):** `tools/istemal.py` (382 lines, chale 3/18, tests 1)
- **PRs (2):** #531, #532

#### K114 · Passed outputs bane rahein (regression.py, passed_outputs.py, tests/fixtures/passed_outputs)

- **Maksad:** V · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-10-24 → 2026-12-17
- **Kyon laaya:** Seekh → BIE (23 Oct): har badlaav ke baad pehle pass hua output pass hi rahe.
- **Kya karta:** Aaj ke checks purane passed outputs par: tissue understand/lesson, Q14, 11.7.2 scripts (c3, fx2, fx10), film A, k18, b2, b6c (benchmark), kh6.
- **Kahan use hua:** Har PR ke tests.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/regression.py; tools/passed_outputs.py; tests/fixtures/passed_outputs/.
- **Kya deta:** Pass/fail.
- **Aage:** Har naya passed output yahan (Navin ke verdict ke baad lock).
- **Code (2 files):** `bie/brain/regression.py` (215 lines, chale 0/9, tests 7); `tools/passed_outputs.py` (107 lines, chale 0/4, tests 3)
- **PRs (8):** #53, #60, #74, #85, #101, #104, #106, #470

#### K115 · Seekh naap (seekh_measure.py) aur SEEKH_LOG

- **Maksad:** L8 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-24 → 2026-10-25
- **Kyon laaya:** Har live run ek hi tarah naapo: quality, pehli baar paas, rounds, token, ₹/page (CLAUDE.md seekh → BIE).
- **Kya karta:** Run folders ke records se naap.
- **Kahan use hua:** Oct runs; ab SUMMARY.json times + turn log.
- **Darja (saboot):** 2 INTEGRATED (Oct).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/seekh_measure.py; docs/roadmap/SEEKH_LOG.md.
- **Kya deta:** Naap table.
- **Aage:** Har run report.
- **Code (1 files):** `tools/seekh_measure.py` (138 lines, chale 0/7, tests 1)
- **PRs (2):** #53, #64

### 18 Research aur experiments

#### K116 · Educational mutation testing (film_mutation.py, mutation_heldout.py) — R2

- **Maksad:** V · **Darja:** 1 IMPLEMENTED · **Tareekh:** 2026-12-17 → 2026-12-18
- **Kyon laaya:** Navin, 17 Dec: passed films mein jaanbujh galtiyan daal kar naapo checks kya pakadte (R2).
- **Kya karta:** 495 galat copies; frozen checker par anjaan galtiyan; batches: run 1 (unseen 5/24), batch 2, batch 3 (1/30, 2 jhoothe aarop), batch 4 (target claims 2/60).
- **Kahan use hua:** 17–18 Dec experiments; private batches kabhi kisi AI ko nahi.
- **Darja (saboot):** 1 IMPLEMENTED; experiment ka saboot (fail bhi).
- **Haal:** Hai; frozen.
- **BIE mein kahan, kab, kaise:** tools/film_mutation.py, mutation_heldout.py; tests/fixtures/mutation_heldout.
- **Kya deta:** Detection naap.
- **Aage:** Har naye check ka naap anjaan galtiyon par.
- **Code (2 files):** `tools/film_mutation.py` (354 lines, chale 0/14, tests 2); `tools/mutation_heldout.py` (223 lines, chale 0/13, tests 1)
- **PRs (4):** #469, #459, #477, #467

#### K117 · Teen raaste ka experiment aur claims (abc_experiment.py, claim_eval.py, claim_meaning.py, claim_sample.py)

- **Maksad:** V · **Darja:** 1 IMPLEMENTED · **Tareekh:** 2026-12-18 → 2026-12-18
- **Kyon laaya:** Navin, 18 Dec: A code extraction, B production mein likhe daave, C final narration ki alag jaanch — kaunsa galti pakadta.
- **Kya karta:** C (blind reviewer) 30/30, 0/10 jhoothe; B 30/30; A 3/30. Claims: coverage aur accuracy alag; recall meaning se (slot by slot); seeded sample.
- **Kahan use hua:** Run 1 (public batch 1, 11.6.3 mein); recall sample 2 (109 claims, 0.9%).
- **Darja (saboot):** 1 IMPLEMENTED; frozen for held-out.
- **Haal:** Hai. C band rahega (S-15) jab tak kathin batch na ho.
- **BIE mein kahan, kab, kaise:** tools/abc_experiment.py, claim_*.py.
- **Kya deta:** Experiment naap.
- **Aage:** Science verification track ke liye kaunsa raasta.
- **NIYAM:** S-15
- **Code (4 files):** `tools/abc_experiment.py` (352 lines, chale 0/18, tests 1); `tools/claim_eval.py` (108 lines, chale 0/4, tests 1); `tools/claim_meaning.py` (479 lines, chale 0/25, tests 1); `tools/claim_sample.py` (182 lines, chale 0/9, tests 1)
- **PRs (7):** #477, #481, #483, #485, #486, #488, #491

### 19 Purana BIE: dikhane ka engine (Oct–Nov)

#### K118 · Scene plan language aur director (video/showplan.py, show_director.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-11-04 → 2026-11-20
- **Kyon laaya:** Agreement 3 Nov (Money v2 demo ke baad): parametric saanche, scene plan language, BIE ka director.
- **Kya karta:** bie.scene-plan/1: scenes, steps (plan_vocab), cue words; compiler; Codex director plan likhe.
- **Kahan use hua:** Money v4/v5, Sloman pilot (Nov).
- **Darja (saboot):** 2 INTEGRATED (Nov). Money v4 FOUNDER ACCEPTED nahi (box rule ke baad v5).
- **Haal:** Hai; studio film path ne jagah li (18 Nov se).
- **BIE mein kahan, kab, kaise:** bie/brain/video/showplan.py, show_director.py.
- **Kya deta:** Video spec.
- **Aage:** Saancha-kit (track 2) mein yahi soch: ek model, code se film.
- **Code (2 files):** `bie/brain/video/showplan.py` (873 lines, chale 0/87, tests 9); `bie/brain/show_director.py` (289 lines, chale 0/12, tests 4)
- **PRs (10):** #132, #133, #145, #149, #154, #156, #157, #155, #162, #159

#### K119 · Saanche aur kriya ke saanche (saanche.py, video/saanche.py, video/boxes.py, video/box_rules.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-11-01 → 2026-11-20
- **Kyon laaya:** Agreement 3 Nov decision 2: assets parametric saanche; Navin 2 Nov: "process show nahi ho rahi" → general motion parts; dabba-niyam 5 Nov: "Takraav v2 se ~13 guna".
- **Kya karta:** Saancha manifest (anchor, params, Hindi/English naam); processes general motion parts se; har cheez ka box, reserved zones, compiler overlap mana karta.
- **Kahan use hua:** Money v5: 36 → 3 overlap seconds.
- **Darja (saboot):** 2 INTEGRATED (Nov).
- **Haal:** Hai; Dec mein nahi chala.
- **BIE mein kahan, kab, kaise:** bie/brain/saanche.py, video/saanche.py, video/boxes.py, video/box_rules.py; tools/saanche_stills.py, saancha_min_w.py.
- **Kya deta:** Saancha drawings, box checks.
- **Aage:** Naya saancha-kit (track 2, 12.4.2) — purane saanche aur box rule ka reuse.
- **Code (6 files):** `bie/brain/saanche.py` (131 lines, chale 0/6, tests 11); `bie/brain/video/saanche.py` (750 lines, chale 0/32, tests 3); `bie/brain/video/boxes.py` (106 lines, chale 0/7, tests 4); `bie/brain/video/box_rules.py` (794 lines, chale 0/41, tests 3); `tools/saanche_stills.py` (75 lines, chale 0/2, tests 2); `tools/saancha_min_w.py` (84 lines, chale 0/4, tests 1)
- **PRs (13):** #115, #117, #119, #123, #132, #145, #149, #156, #157, #155, #162, #164, #159

#### K120 · Dikhaya-bola aur screen text (video/shown_said.py, video/screen_text.py, video/text_audit.py, coverage.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-29 → 2026-11-12
- **Kyon laaya:** Navin 5 Nov: "jo bola, woh dikhe" (card: "Boli cheez usi line mein"); 29 Oct: screen ke shabd samjhaaye jaayein; 3 Nov: phone par padhne layak, overlap nahi; kaunsi kitaab lines padhayi.
- **Kya karta:** Line jo naam le woh screen par; padhne layak text; text audit (size, overlap); video coverage (kaunsi lines).
- **Kahan use hua:** Money v5, Sloman (Nov).
- **Darja (saboot):** 2 INTEGRATED (Nov).
- **Haal:** Hai; studio_film mein ye niyam naye roop mein (F-0a, B8, book_problems).
- **BIE mein kahan, kab, kaise:** bie/brain/video/shown_said.py, screen_text.py, text_audit.py, coverage.py; tools/text_audit.py.
- **Kya deta:** Checks.
- **Aage:** Retire ya studio_film ke checks mein milana.
- **NIYAM:** F-0a
- **Code (5 files):** `bie/brain/video/shown_said.py` (466 lines, chale 0/23, tests 3); `bie/brain/video/screen_text.py` (202 lines, chale 0/10, tests 3); `bie/brain/video/text_audit.py` (191 lines, chale 0/10, tests 5); `bie/brain/coverage.py` (215 lines, chale 0/12, tests 1); `tools/text_audit.py` (69 lines, chale 0/1, tests 1)
- **PRs (14):** #101, #103, #105, #111, #115, #117, #119, #131, #126, #127, #149, #154, #162, #164

#### K121 · Canvas aur world director (canvas.py, canvas_director.py, video/world.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-27 → 2026-11-03
- **Kyon laaya:** Task 046 Part C (27 Oct): economy kit; Navin: "B default ke saath kahani wale hisson mein C".
- **Kya karta:** Build-up canvas (grid, cue word), world scene (props, people, effects, camera), first-try checks code se.
- **Kahan use hua:** Money v1–v5 (Oct–Nov).
- **Darja (saboot):** 2 INTEGRATED (Oct–Nov).
- **Haal:** Hai; Dec mein nahi.
- **BIE mein kahan, kab, kaise:** bie/brain/canvas.py, canvas_director.py, video/world.py; rulebook canvas_profile, world_director_card.
- **Kya deta:** Video spec.
- **Aage:** Economics/History films ka seekha hua.
- **Code (3 files):** `bie/brain/canvas.py` (1123 lines, chale 0/44, tests 10); `bie/brain/canvas_director.py` (1098 lines, chale 0/28, tests 7); `bie/brain/video/world.py` (732 lines, chale 0/31, tests 8)
- **PRs (17):** #82, #85, #93, #95, #96, #101, #103, #105, #111, #112, #115, #117, #118, #119, #120, #123, #126

#### K122 · Dikhane ki soch aur shot director (visual_thinking.py, shots.py, director.py, visual.py, assets.py, coder.py, look.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-11-03
- **Kyon laaya:** Navin, 30 Oct: "visuals tarike se user ko teacher ki baat aankhon ke jariye dimag tak"; Task 046 Part A code director; LOOK-01 (Part B reject 26 Oct).
- **Kya karta:** Visual idea step, needs list; ek sentence ek shot (code); Section 3/4 director aur visual; Wikimedia assets licence ke saath; SVG coder; look check (image reviewer).
- **Kahan use hua:** Money (Oct–Nov); tissue offline.
- **Darja (saboot):** 2 INTEGRATED (Oct–Nov).
- **Haal:** Hai; Dec mein nahi.
- **BIE mein kahan, kab, kaise:** bie/brain/visual_thinking.py, shots.py, director.py, visual.py, assets.py, coder.py, look.py; tools/shot_list.py, task046d_*.py, vm_look.py.
- **Kya deta:** Plans, assets.
- **Aage:** Assets licence (W5 asli chehre), coder (SVG) naye subjects mein.
- **Code (13 files):** `bie/brain/visual_thinking.py` (1331 lines, chale 0/73, tests 5); `bie/brain/shots.py` (937 lines, chale 0/35, tests 2); `bie/brain/director.py` (275 lines, chale 0/8, tests 3); `bie/brain/visual.py` (597 lines, chale 0/31, tests 1); `bie/brain/assets.py` (478 lines, chale 0/30, tests 10); `bie/brain/coder.py` (352 lines, chale 0/16, tests 2); `bie/brain/look.py` (232 lines, chale 0/14, tests 3); `tools/shot_list.py` (58 lines, chale 0/1, tests 1); `tools/task046d_fetch_needs.py` (249 lines, chale 0/11, tests 1); `tools/task046d_ideas_page.py` (154 lines, chale 0/3, tests 0); `tools/task046d_look_request.py` (90 lines, chale 0/3, tests 1); `tools/task046d2_pick_videos.py` (76 lines, chale 0/4, tests 1); +1 aur
- **PRs (22):** #41, #42, #69, #71, #72, #74, #77, #82, #83, #102, #111, #112, #114, #115, #117, #118, #119, #120, #121, #123, #124, #126

#### K123 · Render, timing, narration (video/render.py, video/timing.py, video/narration.py, render_spec.py, respec_video.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-11-12
- **Kyon laaya:** Preview renderer (remotion-lite), chunks mein render (Task 046C PR 4), narration timeline (Money v2 gold).
- **Kya karta:** Bundle ek baar, stills/MP4; beats → frames; narration ki asli timings.
- **Kahan use hua:** Money render (Oct–Nov).
- **Darja (saboot):** 2 INTEGRATED (Oct–Nov).
- **Haal:** Hai; Dec mein film_render.
- **BIE mein kahan, kab, kaise:** bie/brain/video/render.py, timing.py, narration.py; tools/render_spec.py, respec_video.py, render_run.py; task046c-render.yml.
- **Kya deta:** MP4.
- **Aage:** Retire ya saancha-kit ke render mein.
- **Code (6 files):** `bie/brain/video/render.py` (210 lines, chale 0/13, tests 7); `bie/brain/video/timing.py` (102 lines, chale 0/8, tests 4); `bie/brain/video/narration.py` (133 lines, chale 0/10, tests 6); `tools/render_spec.py` (347 lines, chale 0/19, tests 2); `tools/respec_video.py` (118 lines, chale 0/4, tests 1); `tools/render_run.py` (70 lines, chale 0/3, tests 1)
- **PRs (16):** #41, #51, #53, #69, #82, #86, #105, #111, #112, #115, #131, #126, #127, #133, #155, #164

#### K124 · Money v2 gold example (gold/money_v2, gold_money_v2.py) — Claude ka demo

- **Maksad:** L3 · **Darja:** Claude ka demo · **Tareekh:** 2026-11-04 → 2026-11-05
- **Kyon laaya:** Navin, 3 Nov: "yeh huyi na baat, achhi bani hai video" — gold example jisse BIE ka AI seekhe. Claude ka demo, BIE output nahi.
- **Kya karta:** Narration, timeline, scene plan (plan language mein).
- **Kahan use hua:** Phase 1 ka seekhne ka namuna.
- **Darja (saboot):** D Claude ka demo (FOUNDER ACCEPTED as demo; BIE capability nahi).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/gold/money_v2/; tools/gold_money_v2.py.
- **Kya deta:** Gold files.
- **Aage:** Economics ke liye namuna.
- **Code (5 files):** `bie/brain/gold/money_v2/__init__.py` (29 lines, chale 0/2, tests 8); `bie/brain/gold/money_v2/builder.py` (545 lines, chale 0/6, tests 0); `bie/brain/gold/money_v2/script_data.py` (137 lines, chale 0/3, tests 0); `bie/brain/gold/money_v2/timeline.py` (4 lines, chale 0/0, tests 0); `tools/gold_money_v2.py` (74 lines, chale 0/2, tests 1)
- **PRs (5):** #131, #132, #133, #149, #154

#### K125 · Review pages (p1_review_page.py, task046c_page.py, task046c_chapter_page.py, studio_course.py, look_test.py, trim_chapter_map.py)

- **Maksad:** L3, V · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-23 → 2026-11-24
- **Kyon laaya:** Navin ko dekhne, padhne, khelne ke liye ek page (Phase 1 part E); kitaab ki kaunsi line kis video mein (29 Oct).
- **Kya karta:** Chapter review page, video review page, chapter page, course folder, look test.
- **Kahan use hua:** Money, Q14, look test (22 Nov).
- **Darja (saboot):** 2 INTEGRATED (Nov).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/p1_review_page.py, task046c_page.py, task046c_chapter_page.py, studio_course.py, look_test.py, trim_chapter_map.py.
- **Kya deta:** HTML pages.
- **Aage:** Blind A/B pages ke liye.
- **Code (7 files):** `tools/p1_review_page.py` (161 lines, chale 0/7, tests 1); `tools/task046c_page.py` (438 lines, chale 0/19, tests 0); `tools/task046c_chapter_page.py` (126 lines, chale 0/4, tests 0); `tools/studio_course.py` (103 lines, chale 0/3, tests 1); `tools/look_test.py` (60 lines, chale 0/2, tests 1); `tools/trim_chapter_map.py` (80 lines, chale 0/3, tests 1); `tools/render_run.py` (70 lines, chale 0/3, tests 1)
- **PRs (12):** #51, #53, #97, #101, #103, #105, #108, #134, #166, #194, #196, #212

### 20 Purana BIE: Sections 1–18

#### K126 · 11-stage pipeline aur productization (bie/productization)

- **Maksad:** L12, P · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-05 → 2026-10-20
- **Kyon laaya:** Original BIE (Sep–Oct): SOURCE → DOCUMENT_INTELLIGENCE → … → SCENE_IR durable run.
- **Kya karta:** 11 stages ki durable pipeline, persistence, fencing, recovery; thinking stages lexical/template (KI, PR, PED retired, Task 045).
- **Kahan use hua:** Task 036 (scene_ir producer), CI gates.
- **Darja (saboot):** 2 INTEGRATED (technical pipeline). Production BIE isse nahi chalta (ISTEMAL: purane packages ke 2 files chale).
- **Haal:** Hai; TARAZU ke hisaab se thinking stages replace.
- **BIE mein kahan, kab, kaise:** bie/productization/; CI workflows (*-producer.yml).
- **Kya deta:** Pipeline artifacts.
- **Aage:** TARAZU: persistence/recovery rakhna, thinking stages brain se.
- **Code (26 files):** `bie/productization/__init__.py` (2 lines, chale 0/0, tests 1); `bie/productization/animation_contract.py` (86 lines, chale 0/6, tests 1); `bie/productization/animation_intents.py` (310 lines, chale 0/2, tests 1); `bie/productization/animation_plan.py` (475 lines, chale 0/4, tests 1); `bie/productization/animation_slice.py` (271 lines, chale 0/9, tests 7); `bie/productization/candidates.py` (134 lines, chale 0/4, tests 5); `bie/productization/contracts.py` (150 lines, chale 0/10, tests 18); `bie/productization/director_contract.py` (89 lines, chale 0/5, tests 3); `bie/productization/director_slice.py` (260 lines, chale 0/9, tests 8); `bie/productization/director_storage.py` (334 lines, chale 0/9, tests 8); `bie/productization/durable_slice.py` (429 lines, chale 0/23, tests 8); `bie/productization/math_evidence.py` (221 lines, chale 0/11, tests 2); +14 aur
- **PRs (9):** #22, #23, #24, #25, #26, #27, #28, #29, #32

#### K127 · Document, knowledge, prerequisite, math, reasoning, pedagogy intelligence (bie/*_intelligence, reasoning, pedagogy)

- **Maksad:** P · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-09-09 → 2026-12-10
- **Kyon laaya:** Original engines (TARAZU rows BI, KI, PR, MATH, RE, PED).
- **Kya karta:** BI: real PDF text runtime (abhi bhi pages.py ka upstream); KI/PR/PED producers retired; MATH: units, dimensions; RE: cycles, order.
- **Kahan use hua:** pages.py (real_pdf_text_runtime) har chapter map mein; engines.py.
- **Darja (saboot):** 2 INTEGRATED (BI text runtime). Baaki CI mein.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/document_intelligence, knowledge_intelligence, prerequisite_intelligence, math_intelligence, notation_intelligence, reasoning, pedagogy, misconception_intelligence, readiness_intelligence.
- **Kya deta:** Contracts aur checks.
- **Aage:** MATH engine ank.py ke saath (units); RE ka causal graph R5 ke liye.
- **Code (449 files):** `bie/document_intelligence/adversarial_document_benchmark.py` (10 lines, chale 0/1, tests 1); `bie/document_intelligence/appendix_structure.py` (9 lines, chale 0/1, tests 1); `bie/document_intelligence/block_provenance.py` (6 lines, chale 0/1, tests 2); `bie/document_intelligence/callout_detection.py` (11 lines, chale 0/1, tests 1); `bie/document_intelligence/caption_linking.py` (14 lines, chale 0/1, tests 1); `bie/document_intelligence/chapter_structure.py` (13 lines, chale 0/1, tests 2); `bie/document_intelligence/citation_normalization.py` (8 lines, chale 0/1, tests 1); `bie/document_intelligence/completeness_qa.py` (7 lines, chale 0/1, tests 1); `bie/document_intelligence/coordinate_provenance.py` (7 lines, chale 0/1, tests 1); `bie/document_intelligence/cross_page_provenance.py` (10 lines, chale 0/1, tests 1); `bie/document_intelligence/cross_page_reconstruction.py` (9 lines, chale 0/1, tests 1); `bie/document_intelligence/cross_reference_resolution.py` (11 lines, chale 0/1, tests 1); +437 aur
- **PRs (7):** #3, #4, #5, #7, #6, #173, #375

#### K128 · Director, visual, animation, Scene IR, compiler (bie/director, visual_intelligence, animation_intelligence, scene_ir, compiler, video_compiler)

- **Maksad:** P · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-09-09 → 2026-10-26
- **Kyon laaya:** Original video path: template director, subject grammars, motion QA, typed Scene IR, Remotion compiler.
- **Kya karta:** Visual grammars (biology, chemistry, maps…), layout solver, label placement, contrast; animation attention, easing, motion QA; Scene IR schema; Remotion codegen aur render (CI 48 frames).
- **Kahan use hua:** CI fixtures (native-render, Task 036).
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (CI). Production film path nahi.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/director, visual_intelligence, animation_intelligence, scene_ir, compiler, video_compiler.
- **Kya deta:** Scene IR, Remotion project.
- **Aage:** Visual grammars aur motion QA ko film checks mein lana (TARAZU 'Extend').
- **Code (432 files):** `bie/director/__init__.py` (2 lines, chale 0/0, tests 0); `bie/director/age_level_qa.py` (156 lines, chale 0/3, tests 3); `bie/director/annotated_directing.py` (119 lines, chale 0/11, tests 3); `bie/director/annotation_review.py` (171 lines, chale 0/10, tests 4); `bie/director/annotation_window_context.py` (129 lines, chale 0/6, tests 4); `bie/director/assessment_prompts.py` (11 lines, chale 0/1, tests 3); `bie/director/authenticated_assessment.py` (200 lines, chale 0/5, tests 1); `bie/director/context_bridges.py` (175 lines, chale 0/4, tests 1); `bie/director/context_windows.py` (246 lines, chale 0/21, tests 10); `bie/director/contextual_teaching.py` (163 lines, chale 0/6, tests 3); `bie/director/contract_validation.py` (60 lines, chale 0/5, tests 0); `bie/director/curiosity_gaps.py` (10 lines, chale 0/1, tests 2); +420 aur
- **PRs (4):** #20, #29, #55, #72

#### K129 · Audio (Section 14), Game engine (15), QA (16), Eval (17), App (18), Infra (bie/audio, game_engine, qa, section16, evaluation, infrastructure, bie_core, apps/)

- **Maksad:** P · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-09-09 → 2026-12-13
- **Kyon laaya:** Original sections 14–18: AUDIO, GAME, QA, EVAL, operator app; infra (queue, artifact store, leases).
- **Kya karta:** Audio: eSpeak, ElevenLabs adapter, lexicon, alignment, mix; Game: 17 mechanic types, mastery; QA: suites (source … release); Eval: benchmarks; App: operator service, web UI, Android; Infra: durable queue, lineage.
- **Kahan use hua:** CI gates (canonical-regression, section16, section18); QA ka tesseract runner books ke OCR mein (PR books-pictures).
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (CI). Production mein nahi (ISTEMAL 0, sirf QA ka tesseract runner).
- **Haal:** Hai; reuse, do not duplicate (CLAUDE.md).
- **BIE mein kahan, kab, kaise:** bie/audio, game_engine, qa, section16, evaluation, infrastructure, bie_core; apps/api, android, operator, web.
- **Kya deta:** CI evidence.
- **Aage:** Navin ke review page ke liye operator app; locked test set (Eval); mastery (game).
- **Code (790 files):** `bie/audio/__init__.py` (3 lines, chale 0/0, tests 0); `bie/audio/acoustic_assessment.py` (121 lines, chale 0/4, tests 2); `bie/audio/acoustic_calibration.py` (144 lines, chale 0/5, tests 2); `bie/audio/acoustic_contract.py` (221 lines, chale 0/10, tests 15); `bie/audio/acoustic_evidence.py` (208 lines, chale 0/5, tests 3); `bie/audio/acoustic_io.py` (96 lines, chale 0/3, tests 2); `bie/audio/acoustic_repair.py` (68 lines, chale 0/3, tests 1); `bie/audio/acoustic_runtime.py` (134 lines, chale 0/5, tests 3); `bie/audio/acoustic_worker.py` (170 lines, chale 0/4, tests 0); `bie/audio/acronym_pronunciation.py` (63 lines, chale 0/3, tests 3); `bie/audio/animation_sync.py` (122 lines, chale 0/5, tests 2); `bie/audio/caption_alignment.py` (156 lines, chale 0/8, tests 4); +778 aur
- **PRs (5):** #17, #19, #20, #24, #419

#### K130 · Purane test runners aur diagnostics (tools/run_section17_*, section18_*, run_task0xx_tests, diagnose_*, validate_*, verify_*, rebuild_*)

- **Maksad:** P · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-09-30 → 2026-12-18
- **Kyon laaya:** Sections 17–18 aur Tasks 029–046 ke test lanes, fault controls, diagnostics (Sep–Oct).
- **Kya karta:** Unique-count test receipts, fault injection controls, browser diagnostics, Money inspection rechecks, archive verify.
- **Kahan use hua:** CI.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (CI).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/run_*.py, section18_*.py, diagnose_*.py, validate_*.py, verify_*.py, rebuild_*.py, ci_failure_annotation.py, remotion_tree_report.py.
- **Kya deta:** CI receipts, annotations.
- **Aage:** CI mein rahenge.
- **Code (82 files):** `tools/run_section16_native_campaign_regression.py` (27 lines, chale 0/1, tests 0); `tools/run_section17_batch003_fault_controls.py` (56 lines, chale 0/7, tests 0); `tools/run_section17_batch003_metric_diagnostics.py` (41 lines, chale 0/1, tests 0); `tools/run_section17_batch004_collectors.py` (56 lines, chale 0/2, tests 0); `tools/run_section17_batch004_diagnostics.py` (40 lines, chale 0/1, tests 0); `tools/run_section17_batch004_fault_controls.py` (50 lines, chale 0/6, tests 0); `tools/run_section17_batch005_diagnostics.py` (88 lines, chale 0/3, tests 0); `tools/run_section17_batch005_fault_controls.py` (49 lines, chale 0/1, tests 0); `tools/run_section17_batch005_tests.py` (81 lines, chale 0/10, tests 0); `tools/run_section17_fault_controls.py` (49 lines, chale 0/2, tests 0); `tools/run_section17_h1_diagnostics.py` (84 lines, chale 0/5, tests 0); `tools/run_section17_h1_fault_controls.py` (65 lines, chale 0/3, tests 0); +70 aur
- **PRs (74):** #19, #20, #22, #23, #24, #25, #26, #27, #28, #29, #32, #34, #37, #41, #42, #43, #45, #53, #60, #67, #69, #72, #74, #80, #82, #85, #86, #87, #88, #89, #90, #94, #111, #115, #120, #121, #123, #126, #127, #131 …

### 21 Kitabon aur courses ka kaam

#### K131 · 62 khaka (docs/vision/khaka/*.md)

- **Maksad:** L1, L6 · **Darja:** Kaam aur disha
- **Kyon laaya:** Navin: kitabein padh kar har subject ki taiyaari (Biology 19, Chemistry 9, Physics 14, Geography 20 chapter = 62); har chapter mein golden film kaisi ho, kya galti aayegi, kya tool chahiye.
- **Kya karta:** Har chapter: section by section golden film ideas (1,187), predicted faults (600), tools aur BIE status (321), reading findings (290), naye line kinds (936), ideas (258).
- **Kahan use hua:** TAIYAARI (film ideas), SAB (sabko jagah), JAANCH (book errors), kitab_jaanch (writer).
- **Darja (saboot):** Kaam aur disha (code nahi). Inse bane registers 2 INTEGRATED.
- **Haal:** Hai (62 files).
- **BIE mein kahan, kab, kaise:** docs/vision/khaka/kebo1xx (Biology), kech (Chemistry), keph (Physics), kegy (Geography).
- **Kya deta:** Har chapter ka khaka.
- **Aage:** Har subject ka pehla chapter: uske khaka se registers, kinds, golden heading (S-5).

#### K132 · Kitaab ki galtiyan (JAANCH.md): 307 daave, 84 asli galtiyan

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED
- **Kyon laaya:** Script mein kitaab ki galti na jaaye (S-13, S-14): Claude ne poori kitaab padhi.
- **Kya karta:** Har chapter ke misprint, galat science, purane facts; writer ko har heading par.
- **Kahan use hua:** Chapter 11 ka script review; kitab_jaanch.
- **Darja (saboot):** 2 INTEGRATED (script stage ke through).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** docs/vision/khaka/JAANCH.md · bie/brain/kitab_jaanch.py.
- **Kya deta:** Book-error register.
- **Aage:** Har nayi kitaab ki JAANCH.
- **NIYAM:** S-13, S-14

#### K133 · Sab kuchh: har khaka finding ki jagah (SAB.md)

- **Maksad:** L1, L3, L6 · **Darja:** Kaam aur disha
- **Kyon laaya:** Navin, 10 Dec 07:29: "kuchh miss mat karna kitabon wale kaam mein".
- **Kya karta:** 600 faults → 18 kinds of check (R1–R18) aur unka BIE haal; 290 reading findings → reading guards; 45 libraries/data (GBIF, PB2002, PREM, NOAA, OPSIN …); 936 line kinds → chhaya ke sawaal; 258 ideas groups.
- **Kahan use hua:** Books half A (10–16 Dec): R2, R3, R4, R5–R12, R14, R16, R18 register bane; reading guards.
- **Darja (saboot):** Kaam aur disha. 2d (i) aur (ii) ka bada hissa bana; 2d (iii) data aur 2d (iv) kinds baaki.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** docs/vision/khaka/SAB.md.
- **Kya deta:** Kahan kya jaana hai ki suchi.
- **Aage:** Har subject se pehle uska hissa (2d i–iv) — Hissa 2 mein.

#### K134 · Taiyaari: film line kya dikha sakti (TAIYAARI.md, taiyaari.json)

- **Maksad:** L3, L6 · **Darja:** Kaam aur disha
- **Kyon laaya:** Navin, 9 Dec: "Kitabo wale kaam mein ab ki samjh se kuchh aur bhi nikalna ho ... nikal lo": kaunse missing piece se sabse zyada chapter khulenge.
- **Kya karta:** 1,187 ideas ko label: Y (film line kar sakti), P (BIE mein kahin aur), N (banana hai), G (game). Aaj 8/62 chapter ready (31% ideas). Bridge se 30; phir engines: N-sim (119 ideas), P-graph (101), N-chem (78), N-calc (63), N-imap (61), N-vec (58), P-chart, P-gauge, N-land, N-atmos, N-wave …
- **Kahan use hua:** Raasta 2a (bridge) ka kram; artifact 'Kitaabon ki Taiyaari'.
- **Darja (saboot):** Kaam aur disha.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** docs/vision/khaka/TAIYAARI.md, taiyaari.json.
- **Kya deta:** Engine ka kram.
- **Aage:** Saancha-kit aur doosre subjects ke engines ka kram (Hissa 2).

#### K135 · Courses (docs/vision/courses/SUCHI.md) aur research register R1–R8

- **Maksad:** V, L3, L9 · **Darja:** Kaam aur disha
- **Kyon laaya:** Navin, 10 Dec 09:02: courses ek naksha, seema nahi; "tum kuchh invent kar pao experiment kar paao"; 17–18 Dec: har course ke Application/Innovation/Invention, complete tabhi jab (a)–(d).
- **Kya karta:** Checklist ke 4: VCD (contrast check bana; saliency nahi), DL4CV (eyes v5 SAM; CLIP 62% nahi apnaya), Geometric Algorithms (placement engine), Computer Graphics (sirf PS II demo). Kaam se chhue: Software Testing (mutation), KR&R (gyaan), IR (almaari index). Baaki groups A–D aur 8 Special Series: padhe nahi.
- **Kahan use hua:** SEEKH_LOG research register; R1 (multi-scale, Andar jao), R2 (mutation), R3 (ek model kai jagah), R5 (har chaal ka kaaran), R6 (bachcha vaigyanik), R7 (self-challenge), R8 (tulna).
- **Darja (saboot):** Kaam aur disha. Koi course 'complete' (a–d) nahi.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** docs/vision/courses/SUCHI.md; SEEKH_LOG.md research register.
- **Kya deta:** Course ki disha.
- **Aage:** Har course (a)–(d) tak; Hissa 2 mein.

### 22 Claude ke demos (BIE output nahi)

#### K136 · Pehle demos: Meristem Mission (20 Oct), Money v2 (3 Nov), Monsoon (18 Nov)

- **Maksad:** L3, L4 · **Darja:** Claude ka demo
- **Kyon laaya:** Learning track (30 Oct): reference se dikhane ka tareeka seekhna; demo kabhi BIE capability nahi.
- **Kya karta:** Meristem Mission (game); Money v2 (Navin: "yeh huyi na baat" → agreement 3 Nov, parametric saanche); Monsoon: Bharat ka Monsoon film, Living Lesson, Lab, Living Book (Campbell jaisa).
- **Kahan use hua:** Agreement 3 Nov; studio method 18 Nov (film HTML page).
- **Darja (saboot):** D demo (verdict mila; BIE ne Money/Monsoon jaisa khud banaya — aanshik).
- **Haal:** Artifacts mein.
- **BIE mein kahan, kab, kaise:** Artifacts: AcTKB189xhPSJ2kTkNSQ8s, FLK6Nd7iF856J1UERffcPA (v5), 1xKEBF1cpewp9ZcJdgHJSc, U24Fjze3ZwD2SN55fwWuw9, NgQbesK9etPQUq61hJLW21, CaWNqffQojNVmvb2z6MooP.
- **Kya deta:** Seekh.
- **Aage:** Living Book ka Campbell level abhi BIE mein nahi (Navin, 3 Dec: "aas paas bhi nhi").

#### K137 · Film demos: golden film 11.6.3a, dream film, E2 clips, Van Helmont, 3D balance, 11.6.3b demo v2

- **Maksad:** L3 · **Darja:** Claude ka demo
- **Kyon laaya:** Golden film pehle (GF, Navin 1 Dec): "golden output banwao"; phir niyam us se.
- **Kya karta:** Golden 48 lines ("haan yeh sahi hai yeh golden namuna hai", 2 Dec); dream film ("10 mein se 9", baandh "10 mein se 10"); kahani Tareeka 1+4 ("achha bana hai blend"); E2 clips (passed); Van Helmont v3 ("haan yeh sahi bani hai"); ₹0 3D balance ("paas"); demo v2 of 11.6.3b (k12 A/B: demo thoda behtar; k18 se haara: "film b behtar hai passed").
- **Kahan use hua:** NIYAM ke film niyam isi se; scene planner skill; golden film BIE folder mein (namuna_film/11.6.3a).
- **Darja (saboot):** D demo; golden film BIE ki benchmark.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/namuna_film/11.6.3a/; .claude/skills/bie-scene-planner/references.
- **Kya deta:** Niyam aur benchmark.
- **Aage:** Har subject ka golden heading (S-5).
- **NIYAM:** GF, W1, W2, W3, E2

#### K138 · Game demos: Thylakoid ki factory v1/v2, Revision ke khel, Calvin variations, Khel A/B, C4 pathway

- **Maksad:** L4 · **Darja:** Claude ka demo
- **Kyon laaya:** Navin, 12 Dec: game demo v2 par "excellent work buddy" → "Pehle game, phir kitabein".
- **Kya karta:** 11.6 demo v2 (BIE ka target, fixture tests/fixtures/khel/demo-11.6); Calvin ke bolne ke tareeke (card, bulbula, naam-patti: "naam patti hi shi hai"); Khel A/B blind ("both are same and awesome").
- **Kahan use hua:** khel.py, khel player, maker skill.
- **Darja (saboot):** D demo; BIE ne kh6 khud banaya (FOUNDER ACCEPTED).
- **Haal:** Artifacts mein.
- **BIE mein kahan, kab, kaise:** Artifacts J3Vv7iAsM2n4RDqu7gfVV3, A33PAtvAn5ztCTmMyaWh92, 5TdsxkWzDx1RKHxyLbLmpp, Calvin set, J3mG3hQUHAfsUYqhzo2LM4, CPpYSfJZrwtpYVbHLuePZf.
- **Kya deta:** Seekh.
- **Aage:** Doosre subjects ke game demos (characters, story mechanisms).

#### K139 · Doubt tutor demo (Doubt beech film, 15 Dec)

- **Maksad:** L9, L3 · **Darja:** Claude ka demo
- **Kyon laaya:** Navin, 15 Dec 21:53: embedded doubt-tutor — film ruke, wahi pal dobara, tasveer par samjhaye.
- **Kya karta:** Code film jo doubt par rukti, pal dobara chalati, kadam dar kadam samjhati, doubt register; v2 mein script ki why-how chain ("paani kaise tootta hai" chhe baar fail tha).
- **Kahan use hua:** Lakshya L9 ka pehla saboot.
- **Darja (saboot):** D demo (BIE capability nahi).
- **Haal:** Artifact 7uMRZVqrSJBzpotHYyPPU5.
- **BIE mein kahan, kab, kaise:** Artifact.
- **Kya deta:** Seekh.
- **Aage:** Tutor levels 1–2 (one path namune mein, 12.4.2).

#### K140 · PS II ke andar (v1/v2) aur Andar jao (16–17 Dec)

- **Maksad:** L3, L9, L4 · **Darja:** Claude ka demo
- **Kyon laaya:** Computer Graphics course + R1 (multi-scale), R3 (ek model), R6; Astra ki 8 findings v1 par.
- **Kya karta:** PS II model PDB 3WU2 se, electron ledger, film aur sandbox alag, 2D fallback; Andar jao: ek engine, leaf → thylakoid → PS II, H tube → atom; 22% object-specific code.
- **Kahan use hua:** Astra review; Navin ki 'haan' phone par (21 Dec).
- **Darja (saboot):** D demo (technical acceptance provisional; device/educational verdict baaki).
- **Haal:** Artifacts HLwtnj9LK3iqsWGxV7Gho9, 7U93oKsUDZaxsCtchtiUxQ.
- **BIE mein kahan, kab, kaise:** Artifacts; SEEKH_LOG experiment record.
- **Kya deta:** Seekh.
- **Aage:** Saancha-kit ka pehla saancha (12.4.2: ETS aur ATP) — BIE khud banaye tab capability.

#### K141 · 12.6 ka Living Book aur game page (21 Dec)

- **Maksad:** L5, L4 · **Darja:** 2 INTEGRATED
- **Kyon laaya:** 12.6 end to end (kadam 0): notes aur game ki shakal dekhna.
- **Kya karta:** 12.6 Amphibolic Pathway game (BIE ka game, railway duniya); BIE Living Book page.
- **Kahan use hua:** 12.6 end to end naap.
- **Darja (saboot):** 2 INTEGRATED (BIE output). Game: verdict baaki; Living Book: Claude ki raay — Living Book bar se door.
- **Haal:** Artifacts 6gky1n7huBu4wQNBzWc5pW, 4LXSuxsgtQL3noFNQYGCHp.
- **BIE mein kahan, kab, kaise:** Artifacts.
- **Kya deta:** Naap.
- **Aage:** One path ke namune.

### 23 Navin ke verdict aur faisle

#### K142 · Passed BIE outputs (FOUNDER ACCEPTED, locked)

- **Maksad:** L2, L3, L4 · **Darja:** 5 FOUNDER ACCEPTED
- **Kyon laaya:** Real-book proof: Navin ka verdict hi FOUNDER ACCEPTED.
- **Kya karta:** Script: Chapter 11 (fx10 → fx13), 11.7.2 (c3, fx2, fx10), 11.6.2; Film: film A 11.6.3c (VM Claude), k18 (11.6.3b), b2 aur b6c (11.6.3d; b6c regression benchmark); Game: kh6 (11.8); Studio: Q14 (21 Nov); tissue understand/lesson (Oct).
- **Kahan use hua:** tests/fixtures/passed_outputs — har PR inpar chalta hai.
- **Darja (saboot):** 5 FOUNDER ACCEPTED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tests/fixtures/passed_outputs/; regression.py.
- **Kya deta:** Floors.
- **Aage:** 12.x ke outputs (scripts blind par, films/game/notes) ke verdict.

#### K143 · Niyam ki ek suchi (docs/roadmap/NIYAM.md)

- **Maksad:** V · **Darja:** Kaam aur disha
- **Kyon laaya:** 29 Nov: N3, N4, N7 dobara pooche gaye kyunki faisle bikhre the. Ek jagah, tay niyam dobara nahi poochhe jaate.
- **Kya karta:** Script ke 30+ niyam (S-1…S-18, A4, B1–B9, C1–C4, H3, N1–N7, D1-06), film ke 45+ (F-0a…F-4, J1, X1–X3, D6–D9, A5–A7, E1–E8, G2–G4, K1, GF, I2, N2/N5/N6/N8, W1–W7, TG-1…TG-7), demo aur BIE output ke verdict.
- **Kahan use hua:** Har kaam se pehle padhna.
- **Darja (saboot):** Kaam aur disha.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** docs/roadmap/NIYAM.md.
- **Kya deta:** Tay niyam.
- **Aage:** Har naya faisla isi PR mein (CLAUDE.md).

#### K144 · Raaste ke faisle (ROADMAP: 9, 10, 11, 12, 14, 15, 17, 21 Dec)

- **Maksad:** L12 · **Darja:** Kaam aur disha
- **Kyon laaya:** Kaam ka kram Navin tay karte hain.
- **Kya karta:** 9 Dec: maksad ka raasta (Raasta 1 film, 2 bridge+engines+courses, Milan, baaki course, kaam par lagana); 11 Dec: kitabein aur courses pehle; 12 Dec: game pehle; 14 Dec: game har subject mein; 15 Dec: lamba raasta (apna model, doubt tutor); 17 Dec: 23 suggestions, 7 darje, research hamesha; 18 Dec: course complete (a–d), S-17; 21 Dec: lakshya aur teen track, ek raasta (passed namune pehle, 12.4.2).
- **Kahan use hua:** Har task.
- **Darja (saboot):** Kaam aur disha.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** docs/roadmap/ROADMAP.md.
- **Kya deta:** Kram.
- **Aage:** Hissa 2 isi kram mein.
- **NIYAM:** TG-6, TG-7

#### K145 · Lakshya Suchi (L1–L12) aur 7 darje

- **Maksad:** V, L12 · **Darja:** Kaam aur disha
- **Kyon laaya:** Navin, 16–17 Dec: har idea tabhi kaam ka jab kisi lakshya ko aage badhaaye; har kshamta ka darja alag.
- **Kya karta:** 12 lakshya naap ke saath; ~35 ideas/experiments (Claude, Astra, Meta digest, courses); Unseen Chapter Challenge; kram; kaam ka tareeka (18 khaane ka experiment record).
- **Kahan use hua:** Har task card.
- **Darja (saboot):** Kaam aur disha.
- **Haal:** Artifact SSVvM6qusq3UUAgi9cTq5A.
- **BIE mein kahan, kab, kaise:** Claude Docs artifact; CLAUDE.md (7 darje).
- **Kya deta:** Lakshya aur naap.
- **Aage:** Is register ka har kaam ek lakshya se juda.

#### K146 · Astra (GPT-6.3) ke reviews aur research

- **Maksad:** V · **Darja:** Kaam aur disha
- **Kyon laaya:** Navin: Astra research kare, Claude BIE mein laaye; dono ki raay saboot se tay (17 Dec).
- **Kya karta:** BIE ka read-only review (15 Dec: failed_parts, rule 26); Lakshya review (8 innovations, 23 suggestions); PS II 8 findings; vault findings (CSP, warm checkout); mutation batches 2–4; recall sample; blind reviews (11.7.1, Chapter 12). 18 Dec 22:26: Astra kaam se hataaya ("cycle mein fas gaye"); 21 Dec: Astra research apne aap, repo nahi badalta.
- **Kahan use hua:** PRs #463–#483, #523.
- **Darja (saboot):** Kaam aur disha.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** Project doc claude/astra-lakshya-review.md; SEEKH_LOG.
- **Kya deta:** Findings.
- **Aage:** Hard reviewer test parked (trigger: Navin bole).

#### K147 · Vision ke documents (VISION_SPEC, AGREEMENT 3 Nov, TEACHING_SOUL, VISUAL_LEVELS, STUDIO_METHOD, TARAZU)

- **Maksad:** V · **Darja:** Kaam aur disha
- **Kyon laaya:** Navin ka vision ek jagah: product, parametric saanche, teen layer, film-first studio, 5 point tarazu.
- **Kya karta:** Six bhashayein, 4–5 kitaab roz, class 1 se PG; saanche; video-game-notes ek base; L3+ visuals; studio method; tarazu.
- **Kahan use hua:** Sab tasks ka aadhaar.
- **Darja (saboot):** Kaam aur disha.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** docs/vision/*.md, docs/roadmap/TARAZU.md.
- **Kya deta:** Vision.
- **Aage:** Ek-do jagah purane (AGREEMENT ke kuch hisse studio ne badle) — naye faisle ke saath milaana.

#### K148 · Kaam ka tareeka: decision cards, reports, fast lane, film lane, CI-2, FR-1

- **Maksad:** L12 · **Darja:** Kaam aur disha
- **Kyon laaya:** Navin: 5 Dec decision cards; 17 Dec saat hisse ki report; film lane (11 Dec); docs fast lane (037B).
- **Kya karta:** Card par 2–4 options; ulta jaa sakne wala faisla bina jawab sujhaye option par; paisa/security/quality sirf Navin; report: koshish, chala, nahi chala, naap, saboot, baaki, faisle.
- **Kahan use hua:** Har task.
- **Darja (saboot):** Kaam aur disha.
- **Haal:** CLAUDE.md.
- **BIE mein kahan, kab, kaise:** CLAUDE.md.
- **Kya deta:** Tareeka.
- **Aage:** Naya vaada (21 Dec): unseen heading ka number ke bina 'har chapter par chalega' nahi kehna.

### 22 Claude ke demos (BIE output nahi)

#### K149 · Astra (ChatGPT) ka Living Book V2/V3 (21–22 Dec) — Astra ka demo

- **Maksad:** L5, L9, L3 · **Darja:** Claude ka demo
- **Kyon laaya:** Navin ne Astra se poocha: living book mein kya features (andar jao, tap karke andar, sawaal poochhna).
- **Kya karta:** V2: Andar jao, Kya/Kyun/Kaise, Yahin poochho, Khud prayog karo, 3D exploration, film ke andar sawaal, mere sawaal, wahin lauto. Research se 8: Mujhe dikhao, Why chain, Galatfahmi pehchaano, Cross-subject, Meri prayogshala, Mujhe padhaakar dikhao, Personal revision, Film-game-book ki shared memory. V3 (Campbell Ch 17 ke tareeke se): 12.4.2 'Electron kahaan gaya?' (raasta, cytochrome c par ruko, 'Aisa kyun?', oxygen hatao, usi haalat mein game), 12.6 'Sugar se tel kaise bana?' (sarson ke beej se fatty acid tak). Astra ke apne shabd: jawab existing knowledge se, live AI tutor nahi, asli Android jaanch baaki; Claude ki repo aur VM nahi chhuye.
- **Kahan use hua:** Navin ki screenshots (22 Dec 08:08–08:09).
- **Darja (saboot):** D demo (Astra ka; BIE output nahi). Navin ka verdict nahi.
- **Haal:** Astra ke paas (zip aur link); Claude ke paas sirf screenshots.
- **BIE mein kahan, kab, kaise:** Bahar (ChatGPT).
- **Kya deta:** Features ki suchi.
- **Aage:** 12.4.2 ke namune (2.5 Living Book, 2.6 tutor, 2.10 why-how chain, 2.11 tap parat) mein seedha; Navin ki haan se zip/source mangwa kar seekhna.

## Hissa 2: aage ka kaam (minute level)

### 0 Abhi

#### 0.1 · Yeh register poora aur repo mein

- **Kya karega:** Hissa 1 (har bana kaam, har function, har check, har niyam), Hissa 2 (yeh suchi), samay-rekha (har PR), poorapan ki jaanch; artifact update; docs/roadmap/KAAM_REGISTER.md aur data repo mein (docs PR).
- **Maksad:** "Phir yeh na bolo ki yeh wahi tak tha ... yeh chhoot gaya" (Navin, 21 Dec 22:06). Har naye kaam se pehle yahan dekhna: bana hai? chala? kahan judega?
- **Hissa:** Sab
- **Kahan judega:** docs/roadmap/KAAM_REGISTER.md, tools/kaam_register.py (code facts har PR par taaza)
- **Daayra:** Poora BIE
- **Samay:** Aaj (8–12 ghante, chal raha).
- **Kaise pata chalega:** Poorapan: bie/brain aur tools ki har file kisi kaam mein; har NIYAM niyam ka code-ghar; har passed output; har ankahi baat ka haal.
- **Saboot:** Navin ka 21 Dec ka spec
- **Kis par tika:** —
- **Kadam:** Code facts nikaale (2,053 modules, 8,800 functions, 1,018 check messages) → Istemal (23 runs) se 'chala/nahi chala' → Git se har file ke PR aur tareekh (526 merged PRs) → 145+ kaam likhe, har ek ke saath kyon/kya/kahan/aage → NIYAM → code ki table → Hissa 2 saboot se → Page + data artifact par → Repo copy (docs PR, 0 checks)

#### 0.2 · Register har PR par khud taaza (tools/kaam_register.py)

- **Kya karega:** Code facts, istemal aur git ka hissa script se banta rahe; Claude sirf naye kaam ka kyon/aage likhe. CI mein ek chhota test: har naya bie/brain ya tools file register mein kisi kaam se juda ho, warna PR laal.
- **Maksad:** Bhoolna band: naya kaam bina register ke merge hi na ho.
- **Hissa:** Neev
- **Kahan judega:** tools/kaam_register.py, tests/test_kaam_register.py
- **Daayra:** Har PR
- **Samay:** Claude ~2 ghante (code + test).
- **Kaise pata chalega:** Naya file register ke bina → test fail.
- **Saboot:** Navin ka 'bhool gaya/chhoot gaya' wala dard
- **Kis par tika:** 0.1
- **Kadam:** Builder ko repo mein lana → Test: har file covered → Docs fast lane ka dhyaan (data file docs mein)

#### 0.3 · VM Claude ka sign-in samay par naya (Navin ka kaam)

- **Kya karega:** VM Claude abhi chal raha hai (22 Dec subah 12.6 ki w11 filmein usi se bani). 26 Nov ka sign-in lagbhag 4 hafte chalta hai (21–24 Dec tak); beech job mein na ruke, isliye pehle hi naya: hPanel → VPS → Browser terminal; logout aur `sudo bash /var/lib/bie/repo/deployment/codex-vm/bie-claude-setup`; link tablet par, code wapas. Script aur game jobs ruki nahi hain; 21 Dec ke baad bas koi script/game job queue nahi hua, isliye unka istemal record khaali hai.
- **Maksad:** Production beech mein na ruke; script/khel jobs ka istemal record bhi aaye.
- **Hissa:** VM
- **Kahan judega:** deployment/codex-vm/bie-claude-setup
- **Daayra:** Sab Claude stages
- **Samay:** Navin ~5–10 minute.
- **Kaise pata chalega:** Agla Claude job chale; ek script job ISTEMAL.json likhe.
- **Saboot:** STATUS 26 Nov (sign-in ~4 hafte); w11 jobs (22 Dec) Claude se chale
- **Kis par tika:** Navin

### 1 12.6 ki kamiyan, sab filmon ke liye hal

#### 1.1 · Molecule ke size se layout (chhota token, bada formula)

- **Kya karega:** Har molecule ka 'shown' size heavy atoms se; 30+ atom wale (CoA, NAD⁺, fat, acetyl CoA) poore atom ke bajaye ek chhota token (rang ka gola + naam + chhota formula) jab line unki banawat nahi kholti; ek shot ki jagah ka budget (kitne bade molecule ek saath).
- **Maksad:** 12.6 mein CoA ka dher, fat ka bachaa label, overlap — Claude ki apni dekh (21 Dec). Bachcha cheez pehchane, dher na dikhe.
- **Hissa:** Film form
- **Kahan judega:** chhaya_film.splitting/meeting/shown, molecule_real.drawing, jagah.py
- **Daayra:** Har chapter (Biology + Chemistry)
- **Samay:** Claude ~4 ghante (code + test); VM 12.6 re-form ~2 ghante (7 parts, code-only, MP4 nahi).
- **Kaise pata chalega:** 12.6 ke frames: koi molecule dher nahi; 'words cover each other' 40 → <10; 12.2 ke floors girein nahi.
- **Saboot:** 12.6 w11 ki look; fault class 'shabd ek doosre par' 40, 'bahut molecule ek saath' 23
- **Kis par tika:** —
- **Kadam:** Test: 12.6b fixture mein CoA wala split → heavy_atoms se token/structure ka faisla → Token drawing (rang, naam, formula) → Shot budget jagah.py mein → 12.6 aur 12.2 re-form local → Frames dekhna

#### 1.2 · Toota whole ka bacha label hatna

- **Kya karega:** Jo cheez split ya meeting mein khatam ho, uska pin/label usi pal jaaye; word_life mein 'consumed' ka niyam.
- **Maksad:** 12.6: 'Fat molecule' ka label tootne ke baad bhi.
- **Hissa:** Film form + player
- **Kahan judega:** chhaya_film.Writer.word_life, label; studio_film.finish_for_player
- **Daayra:** Har film
- **Samay:** Claude ~1.5 ghante.
- **Kaise pata chalega:** 12.6b/c frames: toote fat ka label 0.
- **Saboot:** 12.6 look (Claude, 21–22 Dec)
- **Kis par tika:** —

#### 1.3 · Bhatke counter cards

- **Kya karega:** Count card sirf jab ginti ki jagah ho aur line ginti bole; ek line mein ek jaisa counter do baar nahi; jagah ke paas.
- **Maksad:** 12.6 mein bina matlab ke counter (PR #536 ke count_cards ka side effect).
- **Hissa:** Film form
- **Kahan judega:** chhaya_film.Writer.count_cards, counting
- **Daayra:** Har film
- **Samay:** Claude ~1.5 ghante.
- **Kaise pata chalega:** 12.6: bhatke counter 0; 12.2 ke 'ginti: counter nahi' unshown na badhe.
- **Saboot:** 12.6 look; PR #536
- **Kis par tika:** —

#### 1.4 · Kahan se aaya (E4) bina gap ke

- **Kya karega:** Joining ka input pehle film mein kahin se na aaya ho to: (a) hisaab/vastu-kosh se 'kahan se' (pichhli line ka product, carrier, jagah); (b) nahi to chhota inset 'pichhle kadam se'. Is tarah 'never shows where it came from' kam ho.
- **Maksad:** 64 baar (12.2 + 12.6). Bachcha dekhe ATP/CoA/NAD⁺ kahan se aaya — Navin ki 'phosphate kahan se aaya' wali chinta ka general hal.
- **Hissa:** Film form
- **Kahan judega:** chhaya_film.Writer.came, studio_film.came_from
- **Daayra:** Har film
- **Samay:** Claude ~3 ghante.
- **Kaise pata chalega:** 12.2/12.6 re-form: E4 64 → <15; golden aur k18/b2 floors same.
- **Saboot:** Fault class E4: 64
- **Kis par tika:** 1.1

#### 1.5 · Bina bole chaal (E8) — meeting ke input alag

- **Kya karega:** Meeting ke input ka site tak aana joining ka hissa (line ne joining kahi) → E8 se chhoot; baaki bina naam ki chaal band.
- **Maksad:** 62 baar E8; inmein se zyada meeting ke inputs.
- **Hissa:** Film checks + form
- **Kahan judega:** studio_film.unspoken_move_problems, chhaya_film.meeting
- **Daayra:** Har film
- **Samay:** Claude ~2 ghante.
- **Kaise pata chalega:** E8 62 → asli bina bole chaal hi bache (andaaza <15).
- **Saboot:** Fault class E8: 62
- **Kis par tika:** —

#### 1.6 · Screen der tak ruki (A5)

- **Kya karega:** Lambi line par Writer.alive zyada kaam kare: line ke har naye naam par roshni, camera halka, word card; 'still' tabhi jab line sach mein kuch naya na laaye.
- **Maksad:** 66 baar 'screen stays still' — sabse bada problem kind.
- **Hissa:** Film form
- **Kahan judega:** chhaya_film.Writer.alive, camera; studio_film.still_line_problems
- **Daayra:** Har film
- **Samay:** Claude ~2 ghante.
- **Kaise pata chalega:** A5 66 → <20.
- **Saboot:** Fault class A5: 66
- **Kis par tika:** —

#### 1.7 · Chalti cheez label ke neeche (30) aur shabd par shabd (40)

- **Kya karega:** jagah ka pass react ke raaston aur naye molecule tags par bhi; keep_words_off_roads meetings ke raaste jaane.
- **Maksad:** Navin: "khichdi na pake".
- **Hissa:** Placement
- **Kahan judega:** jagah.py, chhaya_film.keep_words_off_roads
- **Daayra:** Har film
- **Samay:** Claude ~3 ghante.
- **Kaise pata chalega:** Dono kinds 70 → <15.
- **Saboot:** Fault classes: 30 + 40
- **Kis par tika:** 1.1

#### 1.8 · Kit se bahar ki chaal aur ek saath bahut molecule

- **Kya karega:** Move ka 'what' chhaya ke molecule bhi ho sakein (take_molecules moves par); 5+ kinds ek line mein ho to kadam dar kadam.
- **Maksad:** 16 + 23 baar.
- **Hissa:** Film checks
- **Kahan judega:** studio_film.problems (move what), screen_problems (MAX_KINDS)
- **Daayra:** Har film
- **Samay:** Claude ~2 ghante.
- **Kaise pata chalega:** Dono kinds → 0 ya saaf kaaran.
- **Saboot:** Fault classes
- **Kis par tika:** 1.1

#### 1.9 · Tasveer line ke level ki (picture level)

- **Kya karega:** Planner skill aur check: lines molecule ki baat karein to close-up/structural tasveer maango; analogy ki aside asli cheez ki photo.
- **Maksad:** 16 baar 'picture shows what its lines talk about'.
- **Hissa:** Film plan (Claude) + check
- **Kahan judega:** bie-scene-planner skill; studio_film.picture_problems
- **Daayra:** Har film
- **Samay:** Claude ~1.5 ghante.
- **Kaise pata chalega:** Agli films mein yeh kind <5.
- **Saboot:** Fault class
- **Kis par tika:** —

#### 1.10 · Phone khada aur contrast

- **Kya karega:** Tall page par line ka todna; kam contrast wale shabd par halo/card khud.
- **Maksad:** 17 + 19 baar.
- **Hissa:** Player + look
- **Kahan judega:** studio_tall.html, film_look contrast
- **Daayra:** Har film
- **Samay:** Claude ~2 ghante.
- **Kaise pata chalega:** Dono → 0 rokne wale.
- **Saboot:** Fault classes
- **Kis par tika:** —

#### 1.11 · 12.6 ki saat filmein dobara (code-only) aur Claude ki jaanch

- **Kya karega:** 1.1–1.10 ke baad VM par w12a–g (form_again, MP4 nahi), Claude har frame dekhe, phir sirf Navin wali filmon ka MP4.
- **Maksad:** Production nahi rukta (track 1): 12.6 poora.
- **Hissa:** Film
- **Kahan judega:** VM jobs (stage film, form_again)
- **Daayra:** Ek heading (12.6)
- **Samay:** VM ~2.5 ghante (do workers); Claude ki jaanch ~1.5 ghanta.
- **Kaise pata chalega:** for_navin.ready true ya bachi suchi saath; problems 279 → <80.
- **Saboot:** 12.6 w11 naap
- **Kis par tika:** 1.1–1.10

#### 1.12 · Anjaan heading par naap (12.3 ya 12.4.1)

- **Kya karega:** Ek nayi heading ki chhaya aur films, beech mein koi code badlaav nahi; wahi do number (kitni todna-jodna lines dikhi, kitni unshown) aur problem kinds.
- **Maksad:** Naya vaada (21 Dec): 'har chapter par chalega' tabhi jab unseen heading ka number ho.
- **Hissa:** Chhaya + film
- **Kahan judega:** VM jobs tags + film
- **Daayra:** Har chapter ka saboot (ek heading)
- **Samay:** VM ~4 ghante; Claude ~1 ghanta.
- **Kaise pata chalega:** Unseen par unshown < 10, problems < 100; kinds 1.1–1.10 waale na lautein.
- **Saboot:** 12.2 test ka tareeka
- **Kis par tika:** 1.11, 0.3 (script ho to)

#### 1.13 · Navin ko 12.6 (aur unseen) — blind ya seedha

- **Kya karega:** Navin ko MP4 + for_navin list; jahan golden ho wahan blind A/B (TG-4).
- **Maksad:** Quality verdict sirf Navin ka.
- **Hissa:** Verdict
- **Kahan judega:** Artifact page
- **Daayra:** Ek heading
- **Samay:** Navin ~20–30 minute.
- **Kaise pata chalega:** Navin ka verdict, NIYAM/STATUS mein.
- **Saboot:** TG-4
- **Kis par tika:** 1.11

### 2 Ek raasta: 12.4.2 ke passed namune

#### 2.1 · Script ke saare fields jo aage chahiye

- **Kya karega:** 12.4.2 (ETS aur ATP) ki script ke saath: hisaab (molecule/proton/electron ginti), model ke hisse, conditions (kya ho agar O₂ na ho, poison), prerequisites, galatfahmiyan, exam baatein — ek field-suchi; namuna Claude ka (demo), phir Navin ka verdict, phir BIE ka writer.
- **Maksad:** ROADMAP 21 Dec point 1: har hisse ka passed namuna, taaki pata ho aage kya banana.
- **Hissa:** Script + chhaya
- **Kahan judega:** sawaal_suchi.json (naye fields), skill, studio_script checks
- **Daayra:** Ek heading → sab
- **Samay:** Claude ~3 ghante (field-suchi + namuna); VM writer ~30 min; Navin ~20 min.
- **Kaise pata chalega:** Navin: namuna paas; BIE ka writer wahi fields bhar de, code jaanche.
- **Saboot:** ROADMAP 21 Dec 'One path'
- **Kis par tika:** 0.3

#### 2.2 · 12.4.2 ka model (pehla saancha): membrane, complexes I–IV, UQ, cyt c, H⁺, O₂, ATP synthase

- **Kya karega:** Ek verified scientific model (data + niyam): kaun electron kahan se kahan, kitne H⁺, O₂ par paani, ATP synthase ka ghoomna; niyam kitaab aur science se jaanche (Astra 21 Dec: code tabhi sahi jab uske niyam sahi). PS II demo ke ledger ka tareeka.
- **Maksad:** Track 2: ek model se film, game, notes, tutor; code se film (AI sirf chhaya aur kuch tasveer).
- **Hissa:** Saancha-kit (naya)
- **Kahan judega:** bie/brain/saancha/ (naya), gyaan.py, hisaab.py, molecule_real
- **Daayra:** Chapter 11 aur 12 (membrane, carriers) → sab
- **Samay:** Claude ~2–3 din (model + niyam + tests); Navin ka verdict.
- **Kaise pata chalega:** Model ke niyam par science check (sach/gyaan) 0 contradictions; mutation par pakad.
- **Saboot:** ROADMAP 21 Dec; R1, R3, R5; PS II demo
- **Kis par tika:** 2.1

#### 2.3 · Film model se, Andar jao aur Navin ki awaaz ke saath

- **Kya karega:** Film ka form model ke events se (har chaal ka kaaran, R5); tap par andar jao (R1); awaaz: Navin ki apni (engine ka faisla Navin ka).
- **Maksad:** L3 + L9; film code se banne ka saboot.
- **Hissa:** Film
- **Kahan judega:** chhaya_film + saancha, studio_player (andar jao)
- **Daayra:** Ek heading → sab
- **Samay:** Claude namuna ~1 din; BIE wala ~1 din; Navin verdict.
- **Kaise pata chalega:** Navin: namuna paas; BIE ki film blind A/B mein namune ke paas.
- **Saboot:** ROADMAP 21 Dec
- **Kis par tika:** 2.2, voice faisla

#### 2.4 · Game conditions aur experiment ke saath

- **Kya karega:** Bachcha condition badle (O₂ hata do, poison), pehle andaaza, phir chalaye (R4, R6); kh6 ke mechanisms ke saath.
- **Maksad:** L4 + R6.
- **Hissa:** Game
- **Kahan judega:** khel.py, khel player, saancha
- **Daayra:** Ek heading → sab
- **Samay:** Claude namuna ~1 din; BIE ~1 ghanta VM.
- **Kaise pata chalega:** Navin verdict; play-tester clean.
- **Saboot:** ROADMAP 21 Dec
- **Kis par tika:** 2.2

#### 2.5 · Living Book Campbell level par

- **Kya karega:** Naya Living Book page: sawaal-title + kahani, 'poora lesson suno', close-up photo ke part buttons, 3D/2.5D model, labelled diagram tabs, scene cards (diagram + character + takeaway), 'yaad rakhein' + chhota sawaal, notes jo tasveer ka hissa jalaayein, tulna table, Hindi button — 10 blocks (Navin ka 3 Dec ka Campbell reference).
- **Maksad:** L5: bachcha bina film ke chapter samajh le. Navin, 3 Dec: "aas paas bhi nhi hai".
- **Hissa:** Living Book
- **Kahan judega:** studio_book.py, studio_book_player.html (naya roop)
- **Daayra:** Ek heading → sab
- **Samay:** Claude namuna ~1–2 din; BIE writer ~1 din.
- **Kaise pata chalega:** Navin verdict.
- **Saboot:** baad-ki-baatein #3; 12.6 notes ki kami
- **Kis par tika:** 2.2

#### 2.6 · Tutor levels 1–2 film, game, notes mein

- **Kya karega:** Level 1: tap par cheez ka naam aur id; Level 2: doubt par film ruke, wahi pal, model se kadam dar kadam (doubt demo v2 ka tareeka), doubt register. Level 3 (naya reasoning, paid AI) Navin ke faisle tak nahi.
- **Maksad:** L9.
- **Hissa:** Tutor
- **Kahan judega:** studio_player (tap), saancha model, script ki why-how chain
- **Daayra:** Ek heading → sab
- **Samay:** Claude namuna ~1 din.
- **Kaise pata chalega:** Navin verdict; pehli baar sahi jawab ka hissa.
- **Saboot:** Lakshya L9; doubt demo
- **Kis par tika:** 2.2, 2.3

#### 2.7 · Ek aur bhasha poori (English ya Hindi)

- **Kya karega:** Script, awaaz, subtitles, screen labels doosri bhasha mein; layout aur timing dobara (ankahi baat 9).
- **Maksad:** L7.
- **Hissa:** Bhasha
- **Kahan judega:** studio_dub, studio_voice, studio_film timing
- **Daayra:** Ek heading → sab
- **Samay:** Claude ~4 ghante; VM ~1 ghanta.
- **Kaise pata chalega:** Navin verdict.
- **Saboot:** Lakshya L7; ankahi 9
- **Kis par tika:** 2.3

#### 2.8 · Exam pattern aur question bank

- **Kya karega:** NEET/board pattern ke sawaal heading se (PYQ lab ke models se jaanche), galat options galatfahmi se jude.
- **Maksad:** Course ka assessment hissa.
- **Hissa:** Assessment
- **Kahan judega:** studio_pyq, pyq_*, khel (challenge)
- **Daayra:** Ek heading → sab
- **Samay:** Claude ~1 din.
- **Kaise pata chalega:** Navin verdict.
- **Saboot:** ROADMAP 21 Dec point 1
- **Kis par tika:** 2.1

#### 2.9 · Namune se BIE: har hissa BIE khud banaye

- **Kya karega:** Har passed namune ke baad wahi kaam BIE ke stages se; tab hi capability.
- **Maksad:** Demo kabhi capability nahi (CLAUDE.md).
- **Hissa:** Sab
- **Kahan judega:** VM stages
- **Daayra:** Ek heading → sab
- **Samay:** Har hisse par ~1 din.
- **Kaise pata chalega:** BIE ka output blind mein namune ke barabar.
- **Saboot:** CLAUDE.md learning track
- **Kis par tika:** 2.1–2.8

### 3 Speed aur kharcha

#### 3.1 · Lean writer majboot karke production mein

- **Kya karega:** Lean ki kamiyan (12.4.1 par kabhi pehla nahi) teacher brief aur jaanch se theek; phir 4–6 headings blind (Gemini + ChatGPT + Claude ki science jaanch); Navin ki haan par production.
- **Maksad:** Script ka kharcha −70% aur; lakshya: chapter ki script ~1 ghanta, hafte ka 1–2% (Navin 20 Dec).
- **Hissa:** Script
- **Kahan judega:** tools/vm_claude.py (lean)
- **Daayra:** Har chapter
- **Samay:** Claude ~1 din; VM ~6 headings × 25 min.
- **Kaise pata chalega:** Blind mein lean ≥ new; token −60% se zyada.
- **Saboot:** STATUS 20–21 Dec; S-18
- **Kis par tika:** 0.3

#### 3.2 · Film plan aur place ke token kam (formats pehle se)

- **Kya karega:** Maker ko formats aur maps ka roop message mein (#514 ki khoj: woh BIE code padhta hai); plan ~5 M aur place ~4.4 M par naap.
- **Maksad:** Film part ka AI kharcha (12.6: 98.7 M saat parts).
- **Hissa:** Film
- **Kahan judega:** vm_claude_film.plan_task, command
- **Daayra:** Har film
- **Samay:** Claude ~3 ghante; VM ek heading.
- **Kaise pata chalega:** Plan+place −40%.
- **Saboot:** t1b/t1c naap (19 Dec)
- **Kis par tika:** —

#### 3.3 · Game ka AI review code se kam

- **Kya karega:** Game ki aankh aur play-tester jitna pakadte hain, review utna kam; review sirf naye kind par.
- **Maksad:** Game 25 M mein ~16.5 M review (Navin, 15 Dec: code saabit ho tab).
- **Hissa:** Game
- **Kahan judega:** vm_claude_khel, khel_play, khel_eye_test
- **Daayra:** Har game
- **Samay:** Claude ~1 din.
- **Kaise pata chalega:** Ek game par review 0 aur faults wahi pakde.
- **Saboot:** STATUS 19 Dec
- **Kis par tika:** 0.3

#### 3.4 · MP4 ka samay

- **Kya karega:** MP4 sirf Navin ko dikhane wali filmon par (test jobs mein mp4:false); render aur tez (decode ka intezaar sirf naye shot par).
- **Maksad:** 12.6: 311 mein 61 minute render.
- **Hissa:** Render
- **Kahan judega:** film_render.py, job field mp4
- **Daayra:** Har film
- **Samay:** Claude ~1 ghanta.
- **Kaise pata chalega:** Test job ka samay −20%.
- **Saboot:** 12.6 w11 naap
- **Kis par tika:** —

#### 3.5 · Heading ka poora naap har run mein (token, samay, % hafta)

- **Kya karega:** Har stage ke SUMMARY se ek page: heading ke token, samay, hafte ka %, lakshya se doori.
- **Maksad:** Lakshya: kitaab ≤50% hafta, ≤72 ghante.
- **Hissa:** Naap
- **Kahan judega:** tools/istemal.py ya naya tools/naap.py
- **Daayra:** Har heading
- **Samay:** Claude ~2 ghante.
- **Kaise pata chalega:** 12.6 ka naap page.
- **Saboot:** Lakshya 21 Dec
- **Kis par tika:** —

#### 3.6 · Sutradhar: kitaab se jobs khud

- **Kya karega:** Kitaab se har heading ki jobs ki suchi; ek khatam to agla khud queue; do workers par belt (chapter 2 ki script jab chapter 1 ki film).
- **Maksad:** Navin, 3 Dec: "one button ko kitab dun to kaam lagatar hota hi rahe".
- **Hissa:** VM
- **Kahan judega:** tools/codex_vm.py (naya sutradhar)
- **Daayra:** Har kitaab
- **Samay:** Claude ~1–2 din (security-sensitive: Navin ki haan).
- **Kaise pata chalega:** Ek chapter bina haath ke queue.
- **Saboot:** baad-ki-baatein #1
- **Kis par tika:** Charan 2

### 4 Jaanch (verification)

#### 4.1 · Production ki har galti ek check

- **Kya karega:** Har run ke problems aur Navin/Claude ki dekh ki har nayi galti → film_faults ki jaati + test (pehle galat film par pakde, golden par chup).
- **Maksad:** Track 3 (21 Dec).
- **Hissa:** Jaanch
- **Kahan judega:** tools/film_faults.py, studio_film checks
- **Daayra:** Har film
- **Samay:** Har run ke baad ~1 ghanta.
- **Kaise pata chalega:** Wahi galti dobara nahi.
- **Saboot:** W7
- **Kis par tika:** —

#### 4.2 · Chhaya ke molecule ki science jaanch aage

- **Kya karega:** Carbon ke alawa: sutra vs naam (OPSIN poora formula), charge aur proton/electron ka hisaab, energy (ATP) ka hisaab.
- **Maksad:** Subject-matter verified darja (4).
- **Hissa:** Chhaya
- **Kahan judega:** molecule_hisaab.py, hisaab.py
- **Daayra:** Har chapter
- **Samay:** Claude ~3 ghante.
- **Kaise pata chalega:** 12.2/12.6 chhaya par 0 jhoothe aur jaanbujh galti pakde.
- **Saboot:** 12.2/12.6 chhaya
- **Kis par tika:** —

#### 4.3 · Saancha ke niyam kitaab aur science se

- **Kya karega:** Har model niyam ka source (kitaab ki line, science); sach/gyaan se jaanch; dependency: ek fact sudhre to uspar bane sab outputs dobara jaanchein (R3).
- **Maksad:** Code tabhi sahi jab niyam sahi (Astra, 21 Dec).
- **Hissa:** Saancha-kit
- **Kahan judega:** saancha/, gyaan.py
- **Daayra:** Har saancha
- **Samay:** Har saancha ~3 ghante.
- **Kaise pata chalega:** Niyam par 0 contradiction.
- **Saboot:** ROADMAP 21 Dec track 3
- **Kis par tika:** 2.2

### 5 Bana par nahi chala: wire ya retire

#### 5.1 · Script stage ke registers chalne ka saboot

- **Kya karega:** ank, kitab_jaanch, mel, naam, taaza, tathya, jeev, ganit, reading: script job chale to ISTEMAL mein dikhen; na dikhen to wire.
- **Maksad:** Navin, 21 Dec: "jab wo use hi na kare system".
- **Hissa:** Script
- **Kahan judega:** vm_claude.write_jaanch, script_writer_check
- **Daayra:** Har chapter
- **Samay:** Ek script job ke baad ~30 min jaanch.
- **Kaise pata chalega:** ISTEMAL: in files ke functions chale.
- **Saboot:** Istemal: 82 brain files 0
- **Kis par tika:** 0.3

#### 5.2 · Purana dikhane ka engine (Oct–Nov) ka faisla

- **Kya karega:** canvas, canvas_director, video/* (showplan, world, saanche, box_rules, shown_said, screen_text, text_audit, timing, narration, render), visual_thinking, visual, director, shots, show_director, show_writers, coverage, look: saancha-kit mein reuse (box rule, saanche manifest, econ_graph, models3d) ya 'retired' note (TARAZU jaisa, code saboot ki tarah rahe).
- **Maksad:** Ek BIE, do raaste nahi (CLAUDE.md reuse, do not duplicate).
- **Hissa:** Neev
- **Kahan judega:** docs/roadmap/TARAZU.md, engines.RETIRED_MODULES
- **Daayra:** Poora BIE
- **Samay:** Claude ~3 ghante (har file ka faisla + note).
- **Kaise pata chalega:** Har file ka haal: live / reuse / retired.
- **Saboot:** Istemal
- **Kis par tika:** 2.2

#### 5.3 · Purane game aur notes rasta

- **Kya karega:** game.py, game_build, game_runtime, game_levels, studio_game, notes, notes_render, notes_pages: khel aur naye Living Book mein jo kaam ka ho (teen gehraai, source pages, latest update) le lo, baaki retired note.
- **Maksad:** Do runtimes nahi (TARAZU).
- **Hissa:** Game, notes
- **Kahan judega:** khel.py, studio_book.py
- **Daayra:** Poora BIE
- **Samay:** Claude ~2 ghante.
- **Kaise pata chalega:** Har file ka haal.
- **Saboot:** Istemal; TARAZU
- **Kis par tika:** 2.4, 2.5

#### 5.4 · Samajh stage ka purana loop (understanding, naksha, lesson, soul, explanations, level, prerequisites, runner, cards)

- **Kya karega:** Naya chapter (12 ke baad 13) ka understand + naksha chale to istemal; lesson.py (purani script) retire; explanations library ko naye writer se jodna (misaal dobara, token bache).
- **Maksad:** Naye chapter ka pehla kadam bina gap.
- **Hissa:** Samajh
- **Kahan judega:** understanding.py, studio_naksha.py, explanations.py
- **Daayra:** Har chapter
- **Samay:** Claude ~3 ghante.
- **Kaise pata chalega:** Chapter 13 ka naksha ISTEMAL ke saath.
- **Saboot:** Istemal
- **Kis par tika:** 0.3

#### 5.5 · Chhoti cheezein: graph_data, part_bend, film_review, dikhana, band, cost, PYQ lab

- **Kya karega:** graph_data (pehli graph heading par saboot), part_bend (pehli khulne-band hone wali line), film_review aur dikhana (retire: film_look aur chhaya ne jagah li), band (challenge par), cost (token guard mein badlo), PYQ lab (question bank 2.8).
- **Maksad:** Har file ka saaf haal.
- **Hissa:** Sab
- **Kahan judega:** —
- **Daayra:** Poora BIE
- **Samay:** Claude ~2 ghante.
- **Kaise pata chalega:** Register mein haal badla.
- **Saboot:** Istemal
- **Kis par tika:** —

### 6 Kitabein aur courses (jahan zaroorat)

#### 6.1 · Biology ka hissa SAB 2d (Raasta 1c se pehle)

- **Kya karega:** Biology ke liye: naam aur taxonomy (R6, jeev), sourced facts aur species-verified tasveer (R5, R15), Summary vs body (R8), qualifiers (R10), rang (R14).
- **Maksad:** Biology ki poori kitaab (lakshya).
- **Hissa:** Kitaab ki jaanch
- **Kahan judega:** tathya, jeev, mel, rang_kunji
- **Daayra:** Biology ke 19 chapter
- **Samay:** Claude ~1 din.
- **Kaise pata chalega:** Biology ke 19 khaka ki faults ka code se pakad %.
- **Saboot:** SAB 'When each part is needed'
- **Kis par tika:** —

#### 6.2 · Line kinds per subject (SAB 2d iv: 936) chhaya ke sawaalon mein

- **Kya karega:** Har subject ke pehle chapter se pehle uske kinds (asli niyam, hisaab chakra, andaaza, jagah ki soch …) sawaal-suchi mein aur film code mein, uske golden heading par test.
- **Maksad:** Doosre subjects (L6).
- **Hissa:** Chhaya
- **Kahan judega:** sawaal_suchi.json, chhaya_film
- **Daayra:** Har subject
- **Samay:** Har subject ~1–2 din.
- **Kaise pata chalega:** Golden heading paas.
- **Saboot:** SAB 2d iv
- **Kis par tika:** Charan 7

#### 6.3 · Data aur libraries (SAB 2d iii: 45)

- **Kya karega:** Living-things library, PDB, gazetteer, NOAA winds, PB2002, PREM — har ek uski pehli film ke saath, licence record.
- **Maksad:** Tasveer aur duniya sahi.
- **Hissa:** Almaari
- **Kahan judega:** bie/toolbox/licence_policy.json, almaari
- **Daayra:** Subject ke hisaab se
- **Samay:** Har source ~2–4 ghante.
- **Kaise pata chalega:** Licence record + ek film.
- **Saboot:** SAB 2d iii
- **Kis par tika:** Navin: India boundary source

#### 6.4 · Courses ko (a)–(d) tak

- **Kya karega:** Checklist ke 4 pehle: VCD (saliency → hierarchy check?), DL4CV (behtar model aaye to CLIP dobara), Geometric Algorithms (label/arrow live), Computer Graphics (saancha-kit ka 3D/2.5D); phir Learner-Centric STEM (galatfahmi), Interactive Games, Software Testing, KR&R, IR, Compiler Design (chhaya → form compiler).
- **Maksad:** Research hamesha (17 Dec); har seekh naapi jaaye.
- **Hissa:** Research
- **Kahan judega:** SEEKH_LOG register
- **Daayra:** BIE
- **Samay:** Har course ~1–2 din (kaam ke saath, jahan kadam ko chahiye).
- **Kaise pata chalega:** Har course ke A/I/I + experiments + parked list.
- **Saboot:** SUCHI.md 18 Dec
- **Kis par tika:** —

### 7 Doosre subjects: 2-2 chapter

#### 7.1 · Physics: graph aur asli niyam se chalti cheezein

- **Kya karega:** Physics ke 2 chapter (Navin chunenge): bridge ke graph/wave/orbit blocks film mein, N-sim (gend, gaadi, takkar) ka pehla engine, N-vec (teer aur bal), ank engine.
- **Maksad:** Disha saaf ho (ROADMAP 21 Dec point 3); TAIYAARI: Physics 11% → 37% bridge ke baad.
- **Hissa:** Subject engines
- **Kahan judega:** film_bridge, naya sim engine, ank.py
- **Daayra:** Physics
- **Samay:** ~1 hafta (engine + golden heading).
- **Kaise pata chalega:** Golden heading paas.
- **Saboot:** TAIYAARI
- **Kis par tika:** Charan 2

#### 7.2 · Chemistry: banawat aur reaction

- **Kya karega:** N-chem (Lewis, orbital, VSEPR, curly arrow — pyq_chem ka reuse), molecule_hisaab ka poora use, rasayan naam.
- **Maksad:** TAIYAARI: Chemistry 23% → 60%.
- **Hissa:** Subject engines
- **Kahan judega:** pyq_chem, molecule_real, molecule_hisaab
- **Daayra:** Chemistry
- **Samay:** ~1 hafta.
- **Kaise pata chalega:** Golden heading paas.
- **Saboot:** TAIYAARI
- **Kis par tika:** Charan 2

#### 7.3 · Geography: naksha aur hawa-paani

- **Kya karega:** N-imap (Bharat ka naksha — boundary source Navin ka faisla), N-atmos, N-land.
- **Maksad:** TAIYAARI: Geography 24% → 51%.
- **Hissa:** Subject engines
- **Kahan judega:** toolbox geo blocks
- **Daayra:** Geography
- **Samay:** ~1 hafta.
- **Kaise pata chalega:** Golden heading paas.
- **Saboot:** TAIYAARI
- **Kis par tika:** Navin: Survey of India source

### 8 Production aur imtihaan

#### 8.1 · Biology chapter dar chapter

- **Kya karega:** Script → chhaya → film → game → notes, har chapter; har chapter ke baad seekh → BIE.
- **Maksad:** Lakshya: Class 11 Biology ≤50% hafta, ≤72 ghante.
- **Hissa:** Sab
- **Kahan judega:** VM
- **Daayra:** 19 chapter
- **Samay:** Aaj ke naap se ~5 ghante aur ~5% hafta ek heading; lakshya ke liye 20× kam chahiye.
- **Kaise pata chalega:** Har chapter ka naap.
- **Saboot:** Lakshya
- **Kis par tika:** Charan 1–3

#### 8.2 · Unseen Chapter Challenge (Class 12)

- **Kya karega:** Band saamagri par poori production; pehli koshish ki quality, insaan kitni baar, khud repair, samay, kharcha; naap ke niyam pehle tay.
- **Maksad:** Asli generalisation.
- **Hissa:** Sab
- **Kahan judega:** band.py
- **Daayra:** Class 12
- **Samay:** Rehearsal ke baad.
- **Kaise pata chalega:** Naap hamesha ke liye darj.
- **Saboot:** Lakshya Suchi
- **Kis par tika:** 8.1 rehearsal

### 9 Navin ke baaki faisle

#### 9.1 · Navin ke faisle (ek jagah)

- **Kya karega:** (1) Awaaz ka engine (apni awaaz/IndicF5/Kokoro); (2) India boundary source; (3) vault ka permanent setup; (4) 12.2/12.4 blind scripts ka verdict; (5) PS II/Andar jao ka device verdict; (6) MP4 sirf dikhane wali filmon par (sujhaya, chal raha); (7) Physics/Chemistry ke 2 chapter kaun; (8) training ka scope (vakil).
- **Maksad:** Paisa, security, quality, licence sirf Navin.
- **Hissa:** Faisle
- **Kahan judega:** Decision cards
- **Daayra:** —
- **Samay:** Navin.
- **Kaise pata chalega:** NIYAM/STATUS mein darj.
- **Saboot:** CLAUDE.md
- **Kis par tika:** —

### A Ankahi baatein (4 Dec) ka haal

#### A.1 · Tasveer ka budget (ankahi 1)

- **Kya karega:** Kitaab mein ~20,000 tasveerein; plan ki image limit naapni; almaari se reuse (D8 ke andar).
- **Maksad:** Speed.
- **Hissa:** Tasveer
- **Kahan judega:** vm_image, almaari
- **Daayra:** Kitaab
- **Samay:** Naap ~1 ghanta.
- **Kaise pata chalega:** Image limit ka number.
- **Saboot:** register.md ankahi 1
- **Kis par tika:** —

#### A.2 · Awaaz ka budget aur uchcharan-kosh (ankahi 2)

- **Kya karega:** ~90 ghante narration ek kitaab; uchharan.py hai (ek chapter); kosh ko kitaab bhar mein.
- **Maksad:** L7.
- **Hissa:** Awaaz
- **Kahan judega:** uchharan.py
- **Daayra:** Kitaab
- **Samay:** ~3 ghante.
- **Kaise pata chalega:** Kitaab ka kosh.
- **Saboot:** ankahi 2
- **Kis par tika:** —

#### A.3 · Sirf badla hua dobara bane (ankahi 4)

- **Kya karega:** Content se cache: tasveer, awaaz, layers; form_again aur resume_from hai; awaaz ka cache poora nahi.
- **Maksad:** Speed.
- **Hissa:** Build
- **Kahan judega:** film_build, studio_voice
- **Daayra:** Har film
- **Samay:** ~3 ghante.
- **Kaise pata chalega:** Ek fix par rebuild ka samay.
- **Saboot:** ankahi 4
- **Kis par tika:** —

#### A.4 · Navin ka review load (ankahi 7) aur progress page (ankahi 17)

- **Kya karega:** Review sampling se (naye kinds, flagged lines, subject ka pehla chapter); tablet par ek progress page (har kitaab/heading kahan).
- **Maksad:** Navin ka samay.
- **Hissa:** Review
- **Kahan judega:** naya page
- **Daayra:** Kitaab
- **Samay:** ~1 din.
- **Kaise pata chalega:** Navin ek page par sab dekhein.
- **Saboot:** ankahi 7, 17
- **Kis par tika:** 3.6

#### A.5 · Model badle to entry test (ankahi 13)

- **Kya karega:** Claude/Codex ka version badle to golden heading par entry test dobara.
- **Maksad:** Quality na gire.
- **Hissa:** Brain
- **Kahan judega:** film_brain, tests
- **Daayra:** Har model badlaav
- **Samay:** ~3 ghante.
- **Kaise pata chalega:** Entry test ka number.
- **Saboot:** ankahi 13
- **Kis par tika:** —

#### A.6 · Film page ka size aur storage (ankahi 11, 12)

- **Kya karega:** 20 minute heading ki HTML ka size naapna; storage plan (paisa Navin ka).
- **Maksad:** Delivery.
- **Hissa:** Player
- **Kahan judega:** studio_film.html
- **Daayra:** Har film
- **Samay:** ~1 ghanta naap.
- **Kaise pata chalega:** Size table.
- **Saboot:** ankahi 11, 12
- **Kis par tika:** —

### L Lakshya Suchi ke ideas (16–17 Dec)

#### L.1 · Ulta chhaap ke jaanch: BIE ki padhai se page wapas banakar asli page se milaana (dikhna, matlab, tark)

- **Kya karega:** Haal: Nahi bana. Pehla experiment: 5 chapters par farak ginna, har farak padhkar.
- **Maksad:** Lakshya L1
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~1 din
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP

#### L.2 · Do aankhein: text layer aur OCR dono har page, farak par jhanda

- **Kya karega:** Haal: Aanshik (OCR tables/figures par; poore page ka farak nahi). Pehla experiment: Physics ke 2 chapter (symbol font).
- **Maksad:** Lakshya L1
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP

#### L.3 · Vigyan ka vyakaran: OPSIN naam, units se physics equation, atoms se reaction

- **Kya karega:** Haal: OPSIN bana (278 naam), hisaab bana; units-equation (ank) aanshik. Pehla experiment: Physics equation par units ki jaanch.
- **Maksad:** Lakshya L1
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP

#### L.4 · Bold key terms se har heading ki jaanch

- **Kya karega:** Haal: Ho gaya (PR #447). Pehla experiment: —.
- **Maksad:** Lakshya L2
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** —
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP

#### L.5 · Kitaab ka concept-jaal (bold terms, headings, prerequisites, subjects ke paar)

- **Kya karega:** Haal: Nahi bana. Pehla experiment: Biology 11 aur Chemistry ka oxidation jodna.
- **Maksad:** Lakshya L2, L9
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~1 din
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude, Astra
- **Kis par tika:** Kram: ROADMAP

#### L.6 · Screen ki aankh: har frame ka code se naap (padhne laayak, bheed, nazar kahan)

- **Kya karega:** Haal: Contrast check bana; saliency naapa (56%), check nahi. Pehla experiment: Asli bachchon ki nazar (L11) se milaan.
- **Maksad:** Lakshya L3
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** —
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Course VCD
- **Kis par tika:** Kram: ROADMAP

#### L.7 · Andar ki duniya: code se 3D/2.5D scene, bina render ke

- **Kya karega:** Haal: Demo (PS II, Andar jao). Pehla experiment: 12.4.2 saancha (2.2).
- **Maksad:** Lakshya L3, L9
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** Charan 2
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Course CG
- **Kis par tika:** Kram: ROADMAP

#### L.8 · Apni chhoti aankhein (vision model)

- **Kya karega:** Haal: Aazmaaya: CLIP 62%, nahi apnaya. Pehla experiment: Behtar model aaye to dobara (L10 ke baad).
- **Maksad:** Lakshya L3
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** —
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Course DL4CV
- **Kis par tika:** Kram: ROADMAP

#### L.9 · Ek placement engine (shabd, teer, naam ek doosre par na girein)

- **Kya karega:** Haal: Bana (jagah.py); player mein aage. Pehla experiment: 12.6 overlaps (1.7).
- **Maksad:** Lakshya L3, L4
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** Charan 1
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Course Geometric Algorithms
- **Kis par tika:** Kram: ROADMAP

#### L.10 · Nakli class: alag level ke AI bachche film dekhein, doubt poochhein

- **Kya karega:** Haal: Nahi bana (AI student script par tha). Pehla experiment: Ek heading par 3 level.
- **Maksad:** Lakshya L2, L3
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~1 din
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP

#### L.11 · Navin ki coaching prayogshala: film se pehle-baad chhota test (sahmati ke saath)

- **Kya karega:** Haal: Nahi (Navin ka faisla aur sahmati). Pehla experiment: Ek heading, ek batch.
- **Maksad:** Lakshya L2, L3, L4
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** Navin
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP

#### L.12 · Ungli se poochho: film ki cheez par tap karke sawaal

- **Kya karega:** Haal: Nahi bana. Pehla experiment: Player mein tap par naam aur id (2.6 level 1).
- **Maksad:** Lakshya L9
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~3 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP

#### L.13 · Galat samajh pakadna, zaroorat par ulta sawaal

- **Kya karega:** Haal: Game mein galat option ka kaaran hai; galatfahmi se jodna nahi. Pehla experiment: Check sawaal ke galat options ko galatfahmi se jodna.
- **Maksad:** Lakshya L9
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP

#### L.14 · Bachcha khud experiment kare (pehle andaaza, phir chalao)

- **Kya karega:** Haal: Game mein predict-then-try (kh6). Pehla experiment: Film mein 'andaaza lagao' (2.4).
- **Maksad:** Lakshya L9
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** Charan 2
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP

#### L.15 · Teach-back: bachcha teacher ko samjhaye

- **Kya karega:** Haal: Nahi bana. Pehla experiment: Why-how chain ke points se milaan.
- **Maksad:** Lakshya L9
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~1 din
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP

#### L.16 · Ek concept ke kai tareeke (analogy, bina bhaari shabd, exam wala)

- **Kya karega:** Haal: Nahi bana. Pehla experiment: Sirf wahan jahan register mein bachche atkein.
- **Maksad:** Lakshya L9
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** Baad mein (L11 data)
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP

#### L.17 · Hint se pehle 'tumne kya socha?'; test mein sawaal naye shabdon mein

- **Kya karega:** Haal: Nahi bana. Pehla experiment: Game ke help ladder mein.
- **Maksad:** Lakshya L9
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~3 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Meta digest
- **Kis par tika:** Kram: ROADMAP

#### L.18 · Har cheez ka pakka id film, game aur notes mein

- **Kya karega:** Haal: Aanshik (vastu-kosh, kit ids). Pehla experiment: Thylakoid membrane ka ek naam sab jagah.
- **Maksad:** Lakshya L9, L10
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra, Claude
- **Kis par tika:** Kram: ROADMAP

#### L.19 · Sasta model draft kare, mazboot sirf zaroorat par

- **Kya karega:** Haal: Nahi (lean writer alag raasta). Pehla experiment: Ek stage par maker-checker ka kharcha naapna.
- **Maksad:** Lakshya L8
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Meta digest
- **Kis par tika:** Kram: ROADMAP

#### L.20 · 93 bhashaon ka transcription shabd ke samay ke saath (Gemini Transcribe)

- **Kya karega:** Haal: Nahi (uchharan mein faster-whisper). Pehla experiment: Screen ke shabd awaaz ke saath.
- **Maksad:** Lakshya L7
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** Bhasha kaam ke saath
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Meta digest
- **Kis par tika:** Kram: ROADMAP

#### L.21 · Ek jaisa character kai tasveeron mein (Qwen-Image; licence)

- **Kya karega:** Haal: Nahi. Pehla experiment: Physics ki kahani wali duniya.
- **Maksad:** Lakshya L6
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** Licence + Navin
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Meta digest
- **Kis par tika:** Kram: ROADMAP

#### L.22 · Data bank: har run ka record, training default 'nahi'

- **Kya karega:** Haal: Bana (327 runs, VM copy); verdict ka record, test data alag. Pehla experiment: Navin ke haan/na verdict aur reject ke kaaran.
- **Maksad:** Lakshya L10
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~3 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude, Astra
- **Kis par tika:** Kram: ROADMAP

#### L.23 · Chhote khule model apne GPU par

- **Kya karega:** Haal: Nahi (paisa Navin ka). Pehla experiment: Lines ko tag karna jaisa chhota kaam.
- **Maksad:** Lakshya L10
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** Navin ka faisla
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Meta digest
- **Kis par tika:** Kram: ROADMAP

#### L.24 · Apni samajh ko chunauti: ulte udaharan, seemayein, what-if

- **Kya karega:** Haal: Nahi bana. Pehla experiment: Ek heading ke 5 concept par what-if sawaal se script ki jaanch.
- **Maksad:** Lakshya L2, L11
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP

#### L.25 · Ek concept ke kai dikhane ke tareeke, naap se chunav

- **Kya karega:** Haal: Nahi. Pehla experiment: Ek line ke do tareeke, Navin ka blind A/B.
- **Maksad:** Lakshya L3, L11
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~1 din
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP

#### L.26 · Har movement ka maksad: bina maksad wali movement pakdo

- **Kya karega:** Haal: E8 report hai; maksad ka field nahi. Pehla experiment: Film ke har move ka maksad likha jaaye (chup bhi chalega).
- **Maksad:** Lakshya L3
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP

#### L.27 · Vigyan ka model ek baar, kai jagah (film, game, notes, tutor)

- **Kya karega:** Haal: Demo (PS II). Pehla experiment: 12.4.2 saancha (2.2); osmosis alag experiment.
- **Maksad:** Lakshya L3, L4, L9
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** Charan 2
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra, Claude
- **Kis par tika:** Kram: ROADMAP

#### L.28 · Screen aur vigyan ka mel: electron kahan se kahan, charge aur ginti bachi

- **Kya karega:** Haal: film_faults promises 1–3; sach. Pehla experiment: Physics/Chemistry tak vistaar; apne aap milaan.
- **Maksad:** Lakshya L3
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** Charan 4
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP

#### L.29 · Kitaab se chhooti samajh: jo kitaab nahi kehti par zaroori, level ke hisaab se

- **Kya karega:** Haal: S-11 writer niyam hai; naap nahi. Pehla experiment: Script ki why-how chain mein har level par kitna.
- **Maksad:** Lakshya L1, L11
- **Hissa:** Research
- **Kahan judega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Daayra:** Experiment
- **Samay:** ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP

### 2 Ek raasta: 12.4.2 ke passed namune

#### 2.10 · Har line ki why-how chain, data ki tarah (script/chhaya ka field)

- **Kya karega:** Har teacher line ke saath uski chain: kya hua, kisne kiya, kahan se aaya (har input), kahan gaya, kyun, kaise; book line aur model ka hissa. Line jo nahi bolti woh bhi yahan (jaise 12.2 line 31: phosphate ATP se, ATP → ADP). Writer likhe, code jaanche (hisaab, model, sach).
- **Maksad:** Navin, 22 Dec 08:13: "film gehrayi tak jaane wala idea ... why how chain ... ho nhi sakta agar script mein hi yeh na aaye"; bachcha poochhe 'phosphate kahan se aaya' to jawab wahi pal mein.
- **Hissa:** Script + chhaya (sawaal-suchi naya field)
- **Kahan judega:** sawaal_suchi.json, vm_claude_tags, molecule_hisaab, studio_script checks
- **Daayra:** Har heading
- **Samay:** Claude ~4 ghante (field + checks + namuna 12.4.2); chhaya job ka kharcha naapna.
- **Kaise pata chalega:** 12.4.2 ki har line par chain; code: har input ka 'kahan se' bhara; tutor demo usi se jawab de.
- **Saboot:** Navin 22 Dec; doubt tutor demo v2 (why-how chain diya tab hi chala); Astra Living Book V3 'Aisa kyun?'
- **Kis par tika:** 2.1
- **Kadam:** Field ka roop (bie.sawaal 1.7) → 12.2 ki 10 lines par Claude ka namuna → Writer ka task aur example → Code check: har judna/badlav input ka 'kahan se' → 12.4.2 par BIE ka writer

#### 2.11 · Na boli cheez tap par khule (andar jao ki parat)

- **Kya karega:** F-0a se jo screen par nahi aata (hisaab ka unsaid hissa, chain ke kadam) woh player mein chhupi parat: cheez par tap → 'kahan se aaya' ka chhota drishya (ATP ne phosphate diya), phir wahin lauto.
- **Maksad:** Dikhaya = bola bhi rahe aur gehrayi bhi na khoye (Navin ki chinta, 22 Dec).
- **Hissa:** Player + film form
- **Kahan judega:** chhaya_film.by_hisaab (unsaid ko layer mein), studio_player (tap)
- **Daayra:** Har film
- **Samay:** Claude ~1 din.
- **Kaise pata chalega:** 12.2 line 31 par tap: ATP → ADP aur phosphate glucose par.
- **Saboot:** Navin 22 Dec; PR #536 said-only filter
- **Kis par tika:** 2.10

### 1 12.6 ki kamiyan, sab filmon ke liye hal

#### 1.14 · Writer ka self-check: har input ka source script mein kahin bola?

- **Kya karega:** Har judna/roop badalna line ke input (hisaab ke 'pehle') ke liye: kya yeh script mein pehle ya isi line mein kahin aaya; nahi to writer ko 'yeh kahan se aaya, bolo ya pichhli line se jodo'.
- **Maksad:** Script mein hi why-how na chhoote (Navin, 22 Dec).
- **Hissa:** Script/chhaya check
- **Kahan judega:** molecule_hisaab, studio_script (look_again)
- **Daayra:** Har heading
- **Samay:** Claude ~2 ghante.
- **Kaise pata chalega:** 12.2/12.6 par suchi; jaanbujh hataayi line pakdi jaaye.
- **Saboot:** Navin 22 Dec
- **Kis par tika:** —

## NIYAM → code

| Code | Kahan laagu | Kaise | Production | Baaki |
|---|---|---|---|---|
| S-1 | writer skill; studio_script.padhai_problems | writer skill + code check | script stage |  |
| B1 | studio_script.explain_problems; skill navin-ki-baatein | code check + skill | script stage |  |
| S-2 | studio_script.padhai_problems, unopened_words | code check | script stage |  |
| S-3 | bie/brain/namuna/script_11.6.3.json; tests/test_studio_script.py (KahaniPehle) | test: koi check gold ko wapas na bheje | har PR |  |
| S-4 | skill references benchmark-11.6.2/11.7.2 | writer skill | script stage |  |
| S-5 | process | har level/subject ka gold | — | doosre subject ke gold |
| S-6 | vm_claude stage copy | BADLA (20 Dec): new-session writer production mein; taught chat recoverable | — |  |
| S-7 | vm_claude (no packet) | process | script stage |  |
| A4 | studio_script.teacher_problems; skill | code check + skill | script stage |  |
| B3 | studio_script.ends_open, teacher_problems; skill | code check + skill | script stage |  |
| B4 | skill | writer skill (fixed list hataayi) | script stage |  |
| B7 | skill | writer skill | script stage |  |
| B8 | studio_film.added_words, teacher_problems; vm_claude guard | code check (film ki line = script ki line) | film stage |  |
| C1 | skill; studio_script.teacher_problems | skill + check | script stage |  |
| C2, C3 | studio_script.teacher_problems; studio_film.question_problems | code check | script + film |  |
| H3 | studio_voice.THINK_ASK_PAUSE; studio_player (ghadi) | player | film |  |
| N1 | skill; chhaya_film.Writer.thought/breaking | skill + film form | script + film |  |
| D1-06 | rulebook/visual_verbs.json; khel.problems; box_rules | code check | film, game |  |
| S-8 | skill navin-ki-baatein | writer skill | script stage |  |
| N3 | skill | writer skill | script stage |  |
| N4 | skill (gold se) | writer skill | script stage |  |
| N7 | skill (gold se) | writer skill | script stage |  |
| S-9 | studio_script.film_questions (_cut), studio_film.joined | code | film |  |
| S-10 | studio_script.book_figure_lines (advice), RULES | advice + writer rule | script stage |  |
| S-11 | skill | writer skill | script stage |  |
| S-12 | vm_claude.guard, strays, guarded | code (line guard) | verdict/fix jobs |  |
| S-13 | kitab_jaanch; Claude ki science jaanch | process + registers | script stage |  |
| S-14 | studio_script (S-14 forms), naam, kitab_jaanch | code check + skill | script stage |  |
| S-15 | studio_student (stage reviewer band) | process | band |  |
| S-16 | studio_script.html (NCERT line har line ke saath) | review page | script stage |  |
| S-17 | tathya R18 (osmotic_not_water), skill | register + skill | script stage | har subject ki galatfahmi suchi |
| S-18 | vm_claude (fresh, lean, layout fields) | process + blind tests | script stage | lean production mein (3.1) |
| F-0a | studio_film.problems (dikhaya = bola), chhaya_film.named_in (said-only) | code check + form | film |  |
| F-0b | studio_film.style_for, look_for (mixed) | code | film |  |
| F-0c | rulebook/dikhane_ki_kitaab.json; chhaya_film.journey | form | film |  |
| F-0d | studio_voice (Kokoro); vm_voice (clone) | — | Kokoro chal raha | Navin ki apni awaaz (faisla) |
| F-0e | process | koi paid video model nahi | — |  |
| J1 | studio_film.joined; vm_studio.whole_films | code | film |  |
| X3 | studio_film (no cut) | code | film |  |
| X1 | studio_film (inset), dikhane_ki_kitaab | form | film |  |
| X2 | — | NAHI chuna | — |  |
| B2 | studio_film.coverage_page (beyond-book note sirf review) | review page | film |  |
| B9 | studio_film checks; D1-06 | code check | film |  |
| D9 | studio_player (living world) | player | film |  |
| D8 | studio_film.same_as_problems, library_problems | code check | film |  |
| A7 | studio_film (no count) | code | film |  |
| E2 | molecule_real, picture_parts, part_bend, part_spin, studio_film.naming_act_problems, step_problems, chhaya_film.by_hisaab | code + check | film | part_bend production mein nahi chala |
| N2 | rang_kunji, picture_colours | code | film | Navin ke liye ek rang page |
| A5 | studio_film.still_line_problems; chhaya_film.Writer.alive | code check | film | 66 baar 12.2/12.6 (Hissa 2: 1.6) |
| A6 | studio_player (close-up se wapas naam) | player | film |  |
| E5 | studio_film (one event), chhaya_film.meeting | form + check | film |  |
| E6 | chhaya_film.Writer.counting; molecule_hisaab | form + check | film |  |
| D6 | studio_film.overlay_problems; director instructions | check | film |  |
| G2 | studio_player; chhaya_film.label | player + form | film |  |
| C4 | studio_voice.ASK_PAUSE | voice | film |  |
| F1 | studio_film.CAMERA_RULES_29NOV = False | BADLA: band | — |  |
| F1-T | studio_film.CAMERA_RULES_29NOV = False | BADLA: band | — |  |
| F2 | studio_film.CAMERA_RULES_29NOV = False | BADLA: band | — |  |
| G4 | studio_player | player | film |  |
| E1 | studio_film.path_end_problems; chhaya_film.journey | code check | film |  |
| E3 | studio_film.carry_problems; film_faults carrier | code check + player | film | game mein banana baaki |
| E4 | studio_film.joining_problems, came_from; chhaya_film.Writer.came | code check + form | film | 64 baar 12.2/12.6 (1.4) |
| E8 | studio_film.unspoken_move_problems | code check (sirf report) | film | 62 baar (1.5); silent movement demo pehle (17 Dec) |
| K1 | skill bie-scene-planner; chhaya_film (kriya) | director ki hidayat + form | film |  |
| G3 | studio_film pin card; studio_player word card | player | film |  |
| GF | namuna_film/11.6.3a; job field plan | process | — | har subject ka golden |
| I2 | studio_film.parts_record, earlier_parts | code | film (heading ke paar nahi) | heading ke films ke paar |
| F-1 | studio_player subtitle; tools/studio_rewrap.py --english; studio_dub | player + dub | film | har film ka English dub chalana |
| F-2 | studio_player full screen | player | film |  |
| F-3 | vm_studio.draw, vm_claude_film.draw; studio_film.missing_pictures | code | film |  |
| F-4 | studio_film.word_times, MOVER_WORDS | code | film |  |
| N5 | studio_film figure panel, figure_problems | form + player | film | notes mein banana baaki |
| N6 | studio_film.compare_problems; chhaya_film.halves | form + check | film |  |
| N8 | studio_film.time_mark, timeline | form | film |  |
| W1 | tools/film_tween.py; scene planner skill | tools + skill | kahani wali films |  |
| W2 | studio_film.player_data (voices after line); film_sound | player | film |  |
| W3 | tools/film_tween.jump, face_jump | code | kahani wali films |  |
| W4 | studio_film.problems | code check | film |  |
| W6 | tools/film_brain.py; vm_claude_film.run_film | code | film | entry test har model badlaav par (A.5) |
| W7 | tools/film_faults.py, film_look, film_check | code | film |  |
| W5 | assets licence; process | licence record | — | Navin ya licensed source se photo |
| TG-1 | tools/vm_claude_tags.py (opus xhigh) | process | tags |  |
| TG-2 | vm_claude_tags; chhaya.py; sawaal 'naya' | code | tags |  |
| TG-3 | process; SUMMARY times | naap | tags |  |
| TG-4 | process (blind A/B) | process | — |  |
| TG-5 | imtihaan, sawaal_banao; review off | code | film | almaari se tasveer (book dar book kam) |
| TG-6 | ROADMAP | process | — |  |
| TG-7 | process | process | — |  |
