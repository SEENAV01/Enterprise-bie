# BIE ka kaam register (Hissa 1 aur Hissa 2)

Banaya 2026-12-22 (Navin, 21 December 2026, 22:06: "ek list nikalo ab tak ke kaam mein ... phir ek list aisi hi bnao minute se minute work ki"; 22 December, 07:22 aur card: "Register par kaam karo pooora focus hoke"). Page: artifact "BIE ka kaam register". Poora data (har function, check, PR): `kaam_register/data.json.gz`; likhe hue kaam: `kaam_register/kaam.json`, `kaam_register/aage.json`.

Har naya kaam shuru karne se pehle yahan dekho: bana hai? chala? kahan judega? (Hissa 2, kadam 0.2: register har PR par taaza.)

## Poorapan

- bie/brain ki Python files kisi kaam mein: 117/117; tools: 159/159; purane packages: 1777/1777.
- Functions: 8800 (bie/brain 2489); 21 December se recorded VM runs (23) mein chale: 679. Code check messages: 1018.
- NIYAM ke 97 rows mein 88 ka code-ghar likha (baaki demo aur BIE-output verdict rows).
- Samay-rekha: 528 merged PRs, 273 SEEKH_LOG entries.
- bie/brain files jinka koi function 21 Dec se recorded run mein nahi chala (82): ank.py, assets.py, band.py, canvas.py, canvas_director.py, cards.py, chapter_file.py, coder.py, common.py, content_types.py, cost.py, coverage.py, dikhana.py, director.py, engines.py, explanations.py, fake.py, fake_codex.py, film_review.py, formats.py, game.py, game_build.py, game_levels.py, game_runtime.py, ganit.py, gold/money_v2/__init__.py, gold/money_v2/builder.py, gold/money_v2/script_data.py, graph_data.py, hinglish.py, jeev.py, khel.py, khel_jod.py, khel_world.py, kitab_jaanch.py, lesson.py, level.py, look.py, mel.py, naam.py, naksha.py, notes.py, notes_pages.py, notes_render.py, pages.py, part_bend.py, prerequisites.py, pyq_bio.py, pyq_chem.py, pyq_math.py, pyq_models.py, reading.py, regression.py, rulebook.py, runner.py, saanche.py, shots.py, show_director.py, show_writers.py, soul.py, studio_dub.py, studio_game.py, studio_pyq.py, studio_student.py, taaza.py, tathya.py, understanding.py, video/box_rules.py, video/boxes.py, video/econ_graph.py, video/models3d.py, video/narration.py, video/render.py, video/saanche.py, video/screen_text.py, video/shown_said.py, video/showplan.py, video/text_audit.py, video/timing.py, video/world.py, visual.py, visual_thinking.py. Faisla: Hissa 2, charan 5.
- 12.2 aur 12.6 ki 13 filmon ki galtiyan kind ke hisaab se: molecule naam nahi liya (F-0a) 171; screen der tak ruki (A5) 66; kahan se aaya nahi dikha (E4) 64; bina bole chala (E8) 62; shabd ek doosre par / teer shabd par 40; anya 38; chalti cheez label ke neeche chhupi 30; screen ke shabd: koi table nahi (unshown) 24; bahut molecule ek saath 23; shabd zameen se kam alag (contrast) 19; phone khada: line toot-ti 17; move ki cheez kit se bahar 16; picture line ke level ki nahi 16; baaki unshown 14; MP4 khaali stretch 13; ginti: counter nahi (unshown) 12; bade shabd zyada 8; shots ki ginti / use sentence 6; raasta pin par khatam nahi (E1) 5; line kehti hai part, kuch nahi hila (K1) 3.
- bie/brain + tools ke 3599 functions: janm PR 3599, aakhri badlaav PR 3599, kaun bulata 3541 (dunder chhode; bulane wale naam se, sirf wahi file jo module ka naam leti hai).
- PR bahi: 528/528 merged PR ki Hinglish line; 13 band PR ka kaaran.
- Kitaab ke item alag-alag: Anumaanit galti aur uska check 600, Auzaar aur BIE haal 321, Nayi line kism 685, Chapter ka idea 252, Padhai ki khoj (reading finding) 211, Writer ke liye section item (jaal, galti, shart...) 441, Golden-film idea (TAIYAARI) 1187, 'Kitaab galat hai' daava, dobara jaancha (JAANCH) 307, Course (SUCHI) 30, Research disha aur observation 16 (poori suchi `kaam_register/books.json.gz`).
- Artifacts: 134/134 ki kism aur kaam likha; verdict/card/blind/Astra hisse: 413; Astra ki baatein: 21.
- Purana BIE: 26 packages aur 30 baaki folder, har ek ka faisla aur aage.
- Hissa 2: 92/92 kadam ke chhote kadam (323).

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
- **Samay:** Pehla roop 21-22 Dec raat (~1 ghanta, PR #540, #541; Navin ne pakda ki bareeki kam thi); gehri jaanch 22 Dec 09:23-10:15 (function itihaas, PR bahi, kitaab ke 4,050 item, 134 artifacts, 413 faisle, purana BIE, chhote kadam).
- **Kaise pata chalega:** Poorapan: bie/brain aur tools ki har file kisi kaam mein; har function ka janm PR aur bulane wale; har PR ki line; har kitaab item, artifact, verdict, Astra baat, purana package; har kadam ke chhote kadam.
- **Saboot:** Navin ka 21 Dec ka spec
- **Kis par tika:** —
- **Kadam:** Function ka janm PR, aakhri badlaav PR, kaun bulata (AST + git blame) — 3,599 functions (ho gaya) → PR bahi: 528 merged PR ki Hinglish line, kism, files, ab bachi files; 13 band PR ka kaaran (ho gaya) → Kitaab ke 4,004 item alag-alag, har ek ka haal (ho gaya) → 134 artifacts, 413 verdict/card/blind/Astra units, Astra ki 21 baatein (ho gaya) → Purana BIE: 26 packages + 30 folder, har ek ka faisla aur aage (ho gaya) → Hissa 2 ke har kadam ke chhote kadam (yeh suchi) → Page par naye tab, artifact update, repo copy (docs PR) — ~1 ghanta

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
- **Kadam:** hPanel → VPS → Browser terminal kholo — 2 min (Navin) → Logout command chalao — 1 min (Navin) → bie-claude-setup chalao, link tablet par kholo, login, code wapas — 5 min (Navin) → Claude: ek chhota tags job queue karke dekhe ki chala — 10 min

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
- **Kadam:** Test: 12.6b fixture mein toota fat ka label baad mein na dikhe — 20 min → word_life mein 'consumed' (split/meeting ka input) ka ant — 40 min → studio_film.finish_for_player mein label ka ant usi pal — 20 min → 12.6b/c local re-form, frames dekhna — 10 min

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
- **Kadam:** Test: line ginti nahi bolti to counter card nahi — 20 min → count_cards: ginti ki jagah + line ka ginti shabd dono zaroori — 40 min → Ek line mein ek kind ka ek hi counter; jagah ke paas — 20 min → 12.2 floors aur 12.6 re-form — 10 min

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
- **Kadam:** E4 ke 64 cases ko 3 kism mein baanto (pichhli line ka product, carrier, bahar se) — 30 min → Writer.came: hisaab/vastu-kosh se 'kahan se' — 1 ghanta → Na mile to chhota inset 'pichhle kadam se' — 45 min → Tests (12.2 line 31 ATP→ADP) aur floors (golden, k18, b2) — 45 min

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
- **Kadam:** E8 ke 62 cases padhkar: kitne meeting ke input — 20 min → unspoken_move_problems: line ne joining kahi to input ki chaal chhoot — 40 min → Test aur 12.2/12.6 dobara gin — 40 min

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
- **Kadam:** A5 ke 66 cases: line ki lambai aur naye naam gin — 20 min → Writer.alive: har naye naam par roshni/word card — 1 ghanta → 'still' sirf jab line kuch naya na laaye — 20 min → Test + frames — 20 min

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
- **Kadam:** jagah.py ka pass react raaston aur tags par — 1.5 ghante → keep_words_off_roads meeting raaston par — 1 ghanta → Tests: dono kinds ke 5-5 cases — 30 min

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
- **Kadam:** take_molecules ko moves ke 'what' mein — 1 ghanta → 5+ kinds ek line mein → kadam dar kadam — 45 min → Tests — 15 min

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
- **Kadam:** Planner skill mein niyam (molecule wali line → close-up/structural) — 30 min → picture_problems mein jaanch — 45 min → Test — 15 min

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
- **Kadam:** Tall page par line todna — 1 ghanta → Kam contrast wale shabd par halo/card khud — 45 min → Tests + look — 15 min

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
- **Kadam:** VM par w12a–g queue (form_again, mp4:false) — 5 min → Do workers par ~2.5 ghante (VM) → Claude har frame/for_navin list dekhe — 1.5 ghante → Sirf Navin wali filmon ka MP4 — VM ~40 min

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
- **Kadam:** Heading chuno (12.3 ya 12.4.1) aur script ho to tags job — 10 min → VM tags + film — ~4 ghante (koi code badlaav nahi) → Do number + kinds ki table — 1 ghanta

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
- **Kadam:** MP4 + for_navin list ek page par — 20 min → Golden ho to blind A/B (TG-4) — 10 min → Navin dekhein — 20–30 min (Navin) → Verdict NIYAM/STATUS mein (docs PR) — 15 min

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
- **Kadam:** Hisaab ke 'pehle' molecules ki suchi har line par — 30 min → Script ke pichhle text mein naam/synonym dhoondho — 45 min → Writer ko sandesh 'kahan se aaya, bolo' — 15 min → 12.2/12.6 par suchi + jaanbujh hatayi line test — 30 min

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
- **Kadam:** Field-suchi: hisaab, model ke hisse, conditions, prerequisites, galatfahmi, exam — 1 ghanta → Claude ka namuna 12.4.2 par (demo) — 1.5 ghante → Navin ka verdict — 20 min (Navin) → Skill + sawaal_suchi mein fields, BIE writer job — 30 min + VM 30 min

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
- **Kadam:** 12.4.2 ki kitaab lines aur science source suchi — 2 ghante → Model data: complexes, carriers, H⁺, electron raasta, O₂, ATP synthase — 1 din → Niyam (hisaab: electron, H⁺, ATP) + sach/gyaan jaanch — 4 ghante → Mutation tests (galat niyam pakde) — 2 ghante → Navin ka verdict — 30 min (Navin)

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
- **Kadam:** Model events → film form (har chaal ka kaaran) — 4 ghante → Tap par andar jao (andar engine se) — 3 ghante → Awaaz (Navin ka engine faisla) — 1 ghanta → Claude namuna, phir BIE se, blind A/B — 1 din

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
- **Kadam:** Conditions (O₂ hatao, poison) model par — 2 ghante → Pehle andaaza, phir chalao (kh6 mechanism) — 3 ghante → Play-tester + Navin verdict — 1 ghanta + Navin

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
- **Kadam:** Campbell ke 10 blocks ka form — 3 ghante → Player mein naye blocks — 1 din → 12.4.2 par namuna, Navin verdict — 3 ghante + Navin → BIE writer ko form — 1 din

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
- **Kadam:** Level 1: tap par naam aur id (vastu-kosh) — 3 ghante → Level 2: doubt par film ruke, model se kadam — 4 ghante → Doubt register — 1 ghanta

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
- **Kadam:** Script/labels doosri bhasha (dub) — 1 ghanta → Layout aur timing dobara — 2 ghante → Awaaz + subtitles — VM 1 ghanta → Navin verdict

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
- **Kadam:** Pattern (NEET/board) ke sawaal ka form — 2 ghante → PYQ models se jawab jaanch — 3 ghante → Galat options galatfahmi se — 2 ghante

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
- **Kadam:** Har namune ke baad uska BIE stage chalao — har hisse 2 ghante → Blind A/B namune ke saath — 30 min → Seekh → BIE (PR) — 3 ghante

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
- **Kadam:** Unsaid hisaab ko layer mein (by_hisaab) — 3 ghante → Player mein tap → chhota drishya → wapas — 4 ghante → 12.2 line 31 par test — 1 ghanta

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
- **Kadam:** Lean ki 12.4.1 wali kamiyan likho — 1 ghanta → Teacher brief + jaanch theek — 3 ghante → 4–6 headings blind (VM 25 min each) → Bahar ki science jaanch — 1 ghanta → Navin ki haan → production default — Navin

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
- **Kadam:** Formats/maps ka roop maker ke message mein — 1.5 ghante → Ek heading par plan+place token naap — VM 1 ghanta → Turn log se fark — 30 min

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
- **Kadam:** Game ki aankh + tester kya pakadte, review kya — 3 ghante → Review sirf naye kind par — 3 ghante → Ek game par review 0 ka test — VM 1 ghanta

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
- **Kadam:** Test jobs mein mp4:false default — 20 min → Decode sirf naye shot par — 30 min → Samay naap — 10 min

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
- **Kadam:** SUMMARY se heading ke token/samay/% — 1 ghanta → Page (12.6 ka naap) — 1 ghanta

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
- **Kadam:** Kitaab → heading jobs ki suchi — 3 ghante → Ek khatam → agla queue (do workers) — 4 ghante → Security review (VM runner) — Navin ki haan → Ek chapter bina haath ke — VM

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
- **Kadam:** Run ke problems + dekh ki nayi galti suchi — 20 min → film_faults mein jaati + test (galat par pakde, golden par chup) — 30 min → Floors dobara — 10 min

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
- **Kadam:** OPSIN se poora formula vs sutra — 1 ghanta → Charge aur proton/electron hisaab — 1 ghanta → ATP energy hisaab — 1 ghanta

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
- **Kadam:** Har niyam ka source (kitaab line, science) — 1 ghanta → sach/gyaan jaanch — 1 ghanta → Dependency: fact badle to outputs dobara — 1 ghanta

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
- **Kadam:** Ek script job ke baad ISTEMAL padho — 15 min → Na chale register ko wire (vm_claude/script_writer_check) — 1 ghanta har ek → Register mein haal badlo — 10 min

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
- **Kadam:** Har file ka live/reuse/retired faisla — 2 ghante → TARAZU + engines.RETIRED_MODULES note — 1 ghanta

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
- **Kadam:** Purane game/notes se kaam ki cheez (teen gehraai, source pages) — 1 ghanta → Baaki retired note — 1 ghanta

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
- **Kadam:** Chapter 13 ka understand + naksha job — VM 1 ghanta → lesson.py retire note — 30 min → explanations library naye writer se — 2 ghante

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
- **Kadam:** Har chhoti file ka faisla (graph_data, part_bend, film_review, dikhana, band, cost, PYQ) — 2 ghante

#### 5.6 · 112 functions jinhe koi nahi bulata (na test, na run)

- **Kya karega:** 22 Dec ki callers jaanch (sirf wahi file gini jo function ka module naam leti hai): bie/brain mein 62 (video/showplan.py 17, formats.py 5, game_build 3, econ_graph 3, ank 2, assets 2, canvas_director 2 …) aur tools mein 50 (claim_meaning 8, render_spec 5, vm_voice 5, section18 mutations 10, vm_studio 3 …). Kuch table/getattr/CLI se bulaye ja sakte hain; har ek padhkar: rakho (test likho) ya hatao (retired note)
- **Maksad:** Mara code dhoondhna aur saaf haal (Navin: 'jab wo use hi na kare system').
- **Hissa:** Neev
- **Kahan judega:** register ka callers.json; har file
- **Daayra:** Poora BIE
- **Samay:** Claude ~2 ghante.
- **Kaise pata chalega:** 112 ka haal: rakha (test ke saath) ya retired.
- **Saboot:** callers.json (22 Dec)
- **Kis par tika:** 5.2
- **Kadam:** Suchi file-wise padho — 1 ghanta → CLI/getattr wale ko test do — 30 min → Baaki retired note — 30 min

#### 5.7 · Purane Sections 1–18 ke 26 packages: TARAZU ke faisle aaj ke hisaab se

- **Kya karega:** TARAZU (Oct) ne har section ka faisla diya (use/extend/replace/retire, Tasks 044–052). Aaj kaam naye raaste (VM Claude + bie/brain) se hota hai; purane packages mein se sirf model_gateway (12 functions) runs mein chala; 9 packages ko brain/tools bulate hain (evaluation 15, toolbox 15, model_gateway 12, compiler 5 …). Har package: TARAZU ka faisla abhi bhi sahi? naya faisla likho.
- **Maksad:** Ek BIE, do raaste nahi; 1,777 purani files ka saaf haal.
- **Hissa:** Neev
- **Kahan judega:** docs/roadmap/TARAZU.md, register ka 'Purana BIE' tab
- **Daayra:** Poora BIE
- **Samay:** Claude ~4 ghante (padhkar); Navin ka faisla jahan retire ho.
- **Kaise pata chalega:** 26 packages ka naya faisla TARAZU mein (docs PR).
- **Saboot:** oldbie.json (22 Dec)
- **Kis par tika:** 5.2
- **Kadam:** Har package: aaj kaun bulata, CI kaunsa — ho gaya (register) → TARAZU faisle se tulna — 2 ghante → Naya faisla + Navin ke liye card jahan retire — 1.5 ghante → Docs PR — 30 min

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
- **Kadam:** R6 naam/taxonomy Biology par (jeev) — 2 ghante → R5 sourced facts + species-verified tasveer — 3 ghante → R8 Summary vs body, R10 qualifiers, R14 rang — 3 ghante → 19 khakon ki faults par pakad % — 1 ghanta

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
- **Kadam:** Subject ke kinds sawaal-suchi mein — 4 ghante → Film code mein — 4 ghante → Golden heading test — 4 ghante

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
- **Kadam:** Source ka licence record — 30 min → Almaari mein jodna — 2 ghante → Pehli film — VM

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
- **Kadam:** Har course: A/I/I sawaal — 2 ghante → Ek chhota experiment — 4 ghante → Research register entry (fail bhi) — 30 min

#### 6.5 · Khaka ke 172 auzaar jo ab bhi MISSING

- **Kya karega:** Khaka ke 321 tools mein 172 'MISSING' the aur unke naam ka code baad mein nahi mila; 95 ke milte-julte code bane (poore hain ya nahi, jaanchna baaki). Subject aur TAIYAARI kram se: engine (2a/2b), check (2d ii), data (2d iii).
- **Maksad:** Kitaab ka har auzaar ya to bane ya saaf kaaran se ruke.
- **Hissa:** Kitaab + film engines
- **Kahan judega:** register ka 'Kitaab ke item' tab (T)
- **Daayra:** Har subject
- **Samay:** Padhkar baantna ~3 ghante; banana subject ke saath (Charan 7).
- **Kaise pata chalega:** 172 ki suchi: kab, kis chapter ke saath.
- **Saboot:** books.json (22 Dec)
- **Kis par tika:** Charan 7
- **Kadam:** 95 'milte-julte' ko jaancho: sach mein poora? — 2 ghante → 172 ko subject + TAIYAARI kram mein — 1 ghanta → Har subject ke pehle chapter ki suchi mein — 30 min

#### 6.6 · Writer ke 441 section items aur 84 asli kitaab galtiyan: script ne sach mein sambhala?

- **Kya karega:** Khaka ke jaal/galti/shart/sanvedan items aur JAANCH ki galtiyan writer tak jaati hain (x5b2 ne jaanch.json padha). Par script ne har ek ko sahi padhaya ya nahi, yeh naapa nahi. Code check: heading ke har 'galti' item par script mein sahi roop aur kitaab ka shabd (S-14); har 'jaal' par seedha saamna.
- **Maksad:** Register tak pahunchna kaafi nahi; asar naapna (istemal ka sabak).
- **Hissa:** Script check
- **Kahan judega:** tools/script_writer_check.py, kitab_jaanch.for_heading
- **Daayra:** Har heading
- **Samay:** Claude ~4 ghante.
- **Kaise pata chalega:** Chapter 12 ki scripts par % sambhale; chhoote item ki suchi.
- **Saboot:** books.json; x5b2 turn log
- **Kis par tika:** —
- **Kadam:** Item → script line milaan (naam/shabd) — 2 ghante → Chapter 12 ki 9 scripts par naap — 1 ghanta → Writer ko chhoote item ka sandesh — 1 ghanta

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
- **Kadam:** Navin 2 chapter chunein — Navin → Bridge graph/wave/orbit film mein — 1 din → N-sim pehla engine — 2 din → N-vec + ank — 1 din → Golden heading — 1 din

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
- **Kadam:** N-chem (Lewis, VSEPR, curly arrow) pyq_chem se — 2 din → molecule_hisaab poora — 1 din → Golden heading — 1 din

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
- **Kadam:** India boundary source (Navin) — Navin → N-imap — 2 din → N-atmos, N-land — 2 din → Golden heading — 1 din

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
- **Kadam:** Chapter ki script (lean/new) — VM ~1 ghanta (lakshya) → Chhaya + films — VM → Game + notes — VM → Seekh → BIE — har chapter ~2 ghante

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
- **Kadam:** Naap ke niyam tay (pehli koshish, insaan kitni baar, repair, samay, kharcha) — 2 ghante → Rehearsal (Class 11 ka unseen hissa) — 1 din → Class 12 run — VM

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
- **Kadam:** Faisle ek card par (2–4 options) jab kaam unpar ruke — 10 min har ek → Jawab NIYAM/STATUS mein — 15 min

#### 9.2 · Navin ke verdict machine record mein (haan/na + kaaran)

- **Kya karega:** 413 verdict/card/blind units abhi prose mein (STATUS, SEEKH, ROADMAP, NIYAM); 134 artifacts mein kai par verdict hai, record nahi. Har verdict: tareekh, kya, haan/na, kaaran, kaunsa output → data bank (L.22) mein.
- **Maksad:** Astra (16 Dec): rejected kaam aur kaaran bhi data; training aur tulna ke liye.
- **Hissa:** Data bank
- **Kahan judega:** bie/brain/data_bank (index), register ka 'Faisle' tab
- **Daayra:** Sab outputs
- **Samay:** Claude ~4 ghante (purane verdict nikaalna + roop).
- **Kaise pata chalega:** Har artifact/run ke saath verdict field.
- **Saboot:** verdicts.json, artifacts.json (22 Dec)
- **Kis par tika:** L.22
- **Kadam:** Verdict ka roop (bie.verdict/1) — 30 min → 413 units se asli verdict chhaanto — 2 ghante → Data bank index mein jodna — 1 ghanta → Aage har verdict par khud — 30 min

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
- **Kadam:** Plan ki image limit naapo — 30 min → Almaari reuse % — 30 min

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
- **Kadam:** Uchharan-kosh kitaab bhar mein — 2 ghante → 90 ghante narration ka samay/kharcha — 1 ghanta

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
- **Kadam:** Awaaz ka content cache — 2 ghante → Rebuild samay naap — 1 ghanta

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
- **Kadam:** Review sampling ka niyam — 2 ghante → Progress page (kitaab/heading kahan) — 6 ghante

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
- **Kadam:** Golden heading entry test script — 2 ghante → Model badlav par chalana — 1 ghanta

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
- **Kadam:** 20 minute HTML ka size — 30 min → Storage plan (paisa Navin) — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Ho gaya (PR #447): bold terms har heading ki writer check mein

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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
- **Kadam:** Hypothesis aur baseline likho (SEEKH register) — 20 min → Sabse chhota experiment chalao — kadam ke samay jitna → Naap baseline se, fail bhi darj — 30 min → Faayda saabit ho to PR + test; warna 'rakha' — 30 min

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

## PR bahi (har merged PR, ek line)

- **#2** 2026-09-22 · purana BIE · 13 files — Android app ka pehla dhaancha (Codex daur); engine bie/ mein hi rahe.
- **#3** 2026-09-22 · purana BIE · 7 files — PDF ko asli pypdf se kholna: kitaab padhne ki pehli eent. · kaam: K127
- **#4** 2026-09-22 · purana BIE · 8 files — PDF ka text uski jagah (page, line) ke saath nikalna, pdfplumber se. · kaam: K127
- **#5** 2026-09-22 · purana BIE · 7 files — PDF se font, size, heading, column ke sanket: kitaab ka dhaancha samajhne ke liye. · kaam: K127
- **#6** 2026-09-23 · purana BIE · 5 files — Chapter, section, sub-section ke ummeedwar: kitaab ki seedhi banana. · kaam: K127
- **#7** 2026-09-23 · purana BIE · 6 files — PDF ke bookmark aur suchi (TOC) ko asli headings se milana. · kaam: K127
- **#8** 2026-09-23 · purana BIE · 7 files — Pehli HTTP service (FastAPI): bahar se PDF bhejo, jaanch wapas lo.
- **#9** 2026-09-23 · purana BIE · 8 files — PDF jaanch ko lambe job ki tarah chalana aur yaad rakhna (SQLite).
- **#10** 2026-09-23 · purana BIE · 17 files — Android app ko BIE API se jodna.
- **#11** 2026-09-23 · purana BIE · 13 files — Android se PDF chun kar job bhejna.
- **#12** 2026-09-23 · purana BIE · 13 files — Android par job ka haal aur nateeja surakshit dikhana.
- **#13** 2026-09-24 · purana BIE · 635 files — Section 14 AUDIO (awaaz) poora BIE mein joda. · kaam: K129
- **#14** 2026-09-24 · CI · 1 files — AUDIO ke baad CI ki jaanch theek (sirf workflow).
- **#16** 2026-09-24 · CI · 1 files — CI mein Chromium ka baar-baar girna theek kiya.
- **#17** 2026-09-26 · purana BIE · 1535 files — Section 15 GAME ke saare batch aur re-audit BIE mein. · kaam: K129
- **#18** 2026-09-29 · purana BIE · 880 files — Section 16 QA ka code main mein. · kaam: K127, K129
- **#19** 2026-09-30 · naya BIE · 818 files — Section 17 EVAL (benchmark) aur native QA runtime. · kaam: K129, K130
- **#20** 2026-10-04 · naya BIE · 162 files — Section 18 operator app (chalane wale ka anubhav). · kaam: K128, K129, K130
- **#21** 2026-10-05 · purana BIE · 12 files — Local PDF runtime: worker jo PDF jobs lagataar chalaye.
- **#22** 2026-10-05 · naya BIE · 12 files — Task 029: kitaab se gyaan (KNOWLEDGE) nikalne wala producer. · kaam: K126, K130
- **#23** 2026-10-05 · naya BIE · 12 files — Task 030: pehle kya aana chahiye (prerequisite) aur tark (reasoning). · kaam: K126, K130
- **#24** 2026-10-06 · naya BIE · 20 files — Task 031: ganit ke saboot ka stage (MATH). · kaam: K126, K129, K130
- **#25** 2026-10-06 · naya BIE · 13 files — Task 032: padhane ka plan (PEDAGOGY). · kaam: K126, K130
- **#26** 2026-10-06 · naya BIE · 15 files — Task 033: director stage. · kaam: K126, K130
- **#27** 2026-10-07 · naya BIE · 12 files — Task 034: visual stage. · kaam: K126, K130
- **#28** 2026-10-08 · naya BIE · 16 files — Task 035: animation stage. · kaam: K126, K130
- **#29** 2026-10-16 · naya BIE · 184 files (6 ab nahi) — Task 036: Scene IR producer (11 stage ki kadi ka aakhri hissa). · kaam: K126, K128, K130
- **#30** 2026-10-17 · purana BIE · 19 files (4 ab nahi) — CI ke heavy gates ka samay badhaya (Post-DIR 75 min, S18 120 min).
- **#31** 2026-10-19 · docs · 4 files — Task 037A: repo ki yaad (CLAUDE.md, vision, roadmap, status) taaki har session wahin se shuru ho.
- **#32** 2026-10-19 · naya BIE · 29 files (6 ab nahi) — Task 037B: fast lane (docs PR par heavy CI nahi), Task 036 ka taala hata. · kaam: K126, K130
- **#33** 2026-10-19 · docs · 1 files — 037B ke baad STATUS update.
- **#34** 2026-10-20 · naya BIE · 74 files — Task 037C: working code badal sake, saboot (evidence) byte-byte wahi rahe. · kaam: K130
- **#35** 2026-10-20 · docs · 1 files — 037C ke baad STATUS.
- **#36** 2026-10-20 · docs · 2 files — Launch se pehle security ki suchi roadmap mein (Navin ka faisla).
- **#37** 2026-10-20 · naya BIE · 23 files — Task 038: AI se live jod (gateway) aur blind test ka dhaancha. · kaam: K005, K110, K130
- **#38** 2026-10-20 · purana BIE · 3 files — Pehle live runs ka record, report numbering theek. · kaam: K005
- **#40** 2026-10-21 · docs · 4 files — 21 Oct ka vision: BIE Navin ke vision par bana AI; Phase 1 ka kram.
- **#41** 2026-10-22 · naya BIE · 38 files — Tasks 039-042: vision rulebook, section runner, samajh, lesson, director, asset library. · kaam: K001, K002, K005, K006, K009, K025
- **#42** 2026-10-22 · naya BIE · 32 files (1 ab nahi) — Task 043: kharche ka pahra (cost guard), tarazu audit, task-card. · kaam: K001, K002, K004, K005, K006, K025
- **#43** 2026-10-22 · naya BIE · 25 files — Task 044: ChatGPT Pro (Codex) maker, Gemini checker; VM kit. · kaam: K001, K004, K005, K006, K025, K108
- **#44** 2026-10-22 · docs · 3 files — Sign in with ChatGPT ho sakta hai ya nahi: sirf report.
- **#45** 2026-10-22 · naya BIE · 23 files (1 ab nahi) — Task 045: samajh aur script tarazu par (code + nakli tests). · kaam: K001, K003, K006, K008, K025, K026
- **#46** 2026-10-22 · docs · 2 files — Hostinger KVM 2 Mumbai VM ka record.
- **#47** 2026-10-22 · docs · 2 files — Navin ka build-freedom niyam CLAUDE.md mein.
- **#48** 2026-10-23 · naya BIE · 8 files — Narration mixed script: Hindi Devanagari, angrezi shabd Roman. · kaam: K002, K043, K044
- **#49** 2026-10-23 · docs · 3 files — Codex maker Navin ki machine par live chala: nateeje.
- **#50** 2026-10-23 · docs · 3 files — Seekh -> code ka khada niyam aur run plan.
- **#51** 2026-10-23 · naya BIE · 7 files — Script step ruk kar wahin se chale (resume) aur padhne layak pages. · kaam: K025, K043, K110, K123, K125
- **#52** 2026-10-23 · docs · 4 files — Seekh -> BIE: har run ki seekh se BIE ko behtar banana; SEEKH_LOG shuru.
- **#53** 2026-10-23 · naya BIE · 34 files — Tissue run (job 1-2) ki seekh BIE mein; Navin ke faisle. · kaam: K001, K003, K004, K005, K006, K008
- **#54** 2026-10-23 · docs · 3 files — Tissue run ke faisle aur CI-2 niyam (setup par giri job ek baar dobara).
- **#55** 2026-10-23 · naya BIE · 10 files — F-11: native-render job ke do baar-baar girne wale kaaran theek. · kaam: K128
- **#56** 2026-10-23 · docs · 3 files — PR 53/55 merge, cache jaanch ka nateeja.
- **#57** 2026-10-23 · naya BIE · 8 files — Job 3 ki seekh: script reviewer samay ka niyam maane. · kaam: K001, K043
- **#58** 2026-10-23 · naya BIE · 6 files — Resume job ki seekh: patch har pattern step rakhe. · kaam: K043
- **#59** 2026-10-23 · docs · 3 files — Tissue script step poora (11 mein 11).
- **#60** 2026-10-24 · naya BIE · 28 files — Task 045d: padhane ki aatma: kitaab ki line kholna, padh kar sunana nahi. · kaam: K002, K006, K025, K026, K031, K042
- **#61** 2026-10-24 · naya BIE · 10 files — Kitaab ke shabd angrezi hi rahein samajh aur script mein. · kaam: K025, K042, K043, K044
- **#62** 2026-10-24 · naya BIE · 7 files — Detector har 'kholna' gine, rozmarra ke shabd, 3% samay chhoot; run report. · kaam: K042, K043
- **#63** 2026-10-24 · baaki · 4 files — F-12: S18 browser harness page target ka intezaar kare.
- **#64** 2026-10-24 · naya BIE · 16 files — Gire script ko aakhri jawab se aage chalana; gire call ka paisa bhi gina. · kaam: K001, K005, K042, K043, K044, K115
- **#65** 2026-10-24 · naya BIE · 7 files — Runner mein rounds converge karein, 11 aur rozmarra shabd. · kaam: K001
- **#66** 2026-10-24 · docs · 3 files — 045d final: 11 mein 9 video pass, dohraav 28.7% se 0%, Gemini Rs 161.
- **#67** 2026-10-25 · naya BIE · 12 files — Reviewer free Google key par VM se; Navin ka verdict: naye scripts ke saath aage. · kaam: K005, K108, K110, K130
- **#68** 2026-10-25 · docs · 3 files — Closing runs: reviewer VM par saabit, v5 v9 pass, Rs 0.
- **#69** 2026-10-25 · naya BIE · 55 files — Task 046a batch 1: auzaar-ghar (toolbox) core + science. · kaam: K104, K122, K123, K130
- **#70** 2026-10-25 · naya BIE · 28 files — Auzaar-ghar batch 2: electrical, mechanical, earth, astronomy, aerospace. · kaam: K104
- **#71** 2026-10-25 · naya BIE · 35 files — Auzaar-ghar batch 3: geography, history, polity, economics, law... aur UGC NET/GATE naksha. · kaam: K104, K122
- **#72** 2026-10-25 · naya BIE · 73 files — Licence gate: lesson mein sirf CC0, public domain, CC BY (Navin). · kaam: K101, K104, K122, K128, K130
- **#73** 2026-10-25 · purana BIE · 3 files — F-13: GMT ke relief tiles BIE khud laaye taaki offline chale. · kaam: K104
- **#74** 2026-10-26 · naya BIE · 27 files — Task 046 Part A: visual level ladder, visual grammar, W-01, code director. · kaam: K002, K042, K043, K104, K110, K114
- **#77** 2026-10-26 · naya BIE · 8 files — VM runner: ChatGPT plan se tasveer jobs aur LOOK-01 look jobs. · kaam: K005, K006, K069, K108, K122
- **#78** 2026-10-26 · naya BIE · 6 files — F-13b: relief tiles cache mein. · kaam: K104
- **#79** 2026-10-26 · baaki · 3 files — F-13c + F-11: assets job manual run ke peeche na ruke; apt download ki seema.
- **#80** 2026-10-26 · naya BIE · 8 files — F-14: VM poll naye code se; Codex image call imagegen skill se, girne ka kaaran bataye. · kaam: K005, K006, K069, K108, K130
- **#81** 2026-10-26 · purana BIE · 3 files — F-14b: Codex image call ke liye code-mode host on (Navin ki haan; security). · kaam: K005
- **#82** 2026-10-27 · naya BIE · 25 files — Task 046C PR1: economy kit (canvas, world, icons). · kaam: K104, K121, K122, K123, K130
- **#83** 2026-10-27 · naya BIE · 5 files — F-13d + F-15: asset cache sahi path par; server 5xx par dobara koshish. · kaam: K104, K122
- **#84** 2026-10-27 · naya BIE · 5 files — Codex hi checker bhi (ChatGPT plan par), paid call nahi (Navin). · kaam: K004, K108, K110
- **#85** 2026-10-27 · naya BIE · 33 files — 046C PR2: director ke canvas (B) aur world (C) mode; asli duniya wala niyam. · kaam: K001, K003, K004, K005, K006, K025
- **#86** 2026-10-27 · naya BIE · 12 files — 046C PR4: render tez (compositor capture, cached layers, CI mein tukde). · kaam: K123, K130
- **#87** 2026-10-27 · naya BIE · 6 files — Seekh: chapter map ka reviewer sirf dhaanche par roke. · kaam: K025, K130
- **#88** 2026-10-27 · naya BIE · 7 files — Seekh: page checker udaharan wahin maange jahan S1-16 kahe. · kaam: K001, K025, K130
- **#89** 2026-10-27 · naya BIE · 6 files — Seekh: lesson plan ka reviewer plan ko jaanche, lesson ko nahi. · kaam: K043, K130
- **#90** 2026-10-27 · naya BIE · 10 files — Seekh: paise ke rozmarra shabd; W-01 source packet ki taraf ishara pakde. · kaam: K130
- **#91** 2026-10-27 · naya BIE · 5 files — F-16: skyfield files bhi asset cache mein. · kaam: K104
- **#92** 2026-10-28 · docs · 2 files — 046C: asli run se pehle ka saboot poora; chuna gaya video v1.
- **#93** 2026-10-28 · naya BIE · 11 files — 046C PR3: bank kit, chai ki dukaan aur bazaar dukaan ki tarah. · kaam: K006, K104, K121
- **#94** 2026-10-28 · naya BIE · 16 files — Seekh 22: resume script ke saath notes chalein; W-01 jawab code sankre. · kaam: K043, K110, K130
- **#95** 2026-10-28 · naya BIE · 6 files — Seekh 23: board par teen line, price tag par price, title 30 akshar. · kaam: K121
- **#96** 2026-10-28 · naya BIE · 2 files — Canvas: scene camera box frame ke andar rahe. · kaam: K121
- **#97** 2026-10-28 · naya BIE · 2 files — 046C: render hue video ka review page (code se, AI nahi). · kaam: K125
- **#98** 2026-10-28 · docs · 2 files — 046C: Money chapter ka v1 asli video render hua; STOP Navin ke verdict ke liye.
- **#99** 2026-10-29 · naya BIE · 23 files — 29 Oct ke faisle: v1 ke udaharan locked, Route 2, licence. · kaam: K025, K042, K069, K104
- **#100** 2026-10-29 · naya BIE · 3 files — Canvas preflight sirf maker ka raasta jaanche (review round nahi). · kaam: K110
- **#101** 2026-10-29 · naya BIE · 24 files — Money v1 par Navin ka verdict: screen par poore vaakya, narration teacher jaisi (work A). · kaam: K006, K042, K043, K114, K120, K121
- **#102** 2026-10-29 · naya BIE · 8 files — F-17: timeout ya tooti connection par dobara poochho (5xx jaisa). · kaam: K104, K122
- **#103** 2026-10-29 · naya BIE · 7 files — Work B: video ne kitaab ki kaun si line padhayi, code se ginna (coverage). · kaam: K120, K121, K125
- **#104** 2026-10-29 · naya BIE · 15 files — Work C: paanch Money scripts kis wajah se ruke, BIE code mein pakde. · kaam: K006, K042, K043, K114
- **#105** 2026-10-29 · naya BIE · 17 files — Work D: video raaste ke format lock, har section ki seema par validator. · kaam: K007, K025, K043, K110, K120, K121
- **#106** 2026-10-30 · naya BIE · 13 files — Checker niyam waise padhe jaise niyam likhe hain; har form mein state report (seekh 27). · kaam: K042, K043, K108, K114
- **#107** 2026-10-30 · naya BIE · 4 files — v1 ke 11 locked udaharanon ki narration lock.
- **#108** 2026-10-30 · naya BIE · 3 files — Render batch: har destination ka alag group; har video ka review page. · kaam: K125
- **#109** 2026-10-30 · CI · 1 files — Render workflow: parallel render se push takraye to dobara koshish.
- **#110** 2026-10-30 · docs · 2 files — Poora Money chapter (18 script, 18 render, 18 page) Navin ke verdict ke baad; STOP.
- **#111** 2026-10-31 · naya BIE · 38 files — Part D1: dikhane ki soch, zaroorat ki suchi, cheezein jutana. · kaam: K006, K007, K104, K108, K110, K120
- **#112** 2026-10-31 · naya BIE · 10 files — D1 ke pehle live run (Money v2, v4) ke fixes. · kaam: K104, K121, K122, K123
- **#113** 2026-11-01 · purana BIE · 4 files — F-18: SQLite sidecar ka flaky test, asli kaaran theek.
- **#114** 2026-11-01 · naya BIE · 7 files — Fetch sirf wahi tasveer le jo apni zaroorat bataye; logon ki tasveer kabhi nahi. · kaam: K104, K122
- **#115** 2026-11-01 · naya BIE · 63 files (28 ab nahi) — Part D2: kriya ke saanche, kahani ka saamaan, sakht layout aur arth jaanch. · kaam: K006, K104, K119, K120, K121, K122
- **#117** 2026-11-01 · naya BIE · 11 files — D2 run a ki seekh: inkaar hue rounds kis baare mein the, code tay kare. · kaam: K119, K120, K121, K122
- **#118** 2026-11-01 · naya BIE · 9 files — D2 run b ki seekh: BIE ke apne inkaar theek; canvas resume. · kaam: K110, K121, K122
- **#119** 2026-11-01 · naya BIE · 20 files — Navin ka namak-kapda udaharan: process aam motion parts se; code mein chapter ka naam nahi. · kaam: K002, K006, K119, K120, K121, K122
- **#120** 2026-11-01 · naya BIE · 12 files — Beat mein jo cheez boli, wahi screen par. · kaam: K006, K104, K121, K122, K130
- **#121** 2026-11-02 · naya BIE · 57 files (28 ab nahi) — Haath se chuni suchi hatao: beat ki har cheez ke liye ek aam raasta; BIE ka coder. · kaam: K004, K006, K007, K104, K108, K110
- **#122** 2026-11-02 · naya BIE · 4 files — F-19: naam lookup thodi der fail ho to dobara. · kaam: K104, K122
- **#123** 2026-11-02 · naya BIE · 16 files — Addendum run a: maker baar-baar jo galat karta, code padhe. · kaam: K119, K121, K122, K130
- **#124** 2026-11-02 · naya BIE · 4 files — Addendum run b: badalta daam ek hi maatra. · kaam: K122
- **#125** 2026-11-02 · docs · 2 files — Money v2, v4, v6, v8 render; STOP Navin ke verdict ke liye.
- **#126** 2026-11-03 · naya BIE · 31 files — Part D3: padhne layak text, doosri jagah ki duniya nahi, label alag. · kaam: K006, K120, K121, K122, K123, K130
- **#127** 2026-11-03 · naya BIE · 17 files — Task 048: render text jaanch, respec, canvas director se kadi. · kaam: K004, K007, K108, K110, K120, K123
- **#128** 2026-11-03 · docs · 1 files — Chaar Money render text jaanch ke saath.
- **#129** 2026-11-03 · docs · 2 files — 3 Nov ki sahmati likhit (agreement).
- **#130** 2026-11-03 · docs · 1 files — 3 Nov ki sahmati poori baatcheet ke liye.
- **#131** 2026-11-03 · naya BIE · 23 files — Phase 1 A: Money v2 dikhane ka engine BIE ke andar. · kaam: K007, K120, K123, K124, K130
- **#132** 2026-11-03 · naya BIE · 22 files — Phase 1 B: chaar slot: saanche, scene-plan bhasha, game levels, notes pages. · kaam: K007, K101, K103, K118, K119, K124
- **#133** 2026-11-04 · naya BIE · 12 files — Phase 1 C: BIE ka AI likhe: scene plan, notes, game levels. · kaam: K004, K006, K103, K108, K110, K118
- **#134** 2026-11-04 · naya BIE · 9 files — Phase 1 E: ek kadi aur one-button review page. · kaam: K004, K110, K125, K130
- **#135** 2026-11-04 · purana BIE · 6 files — Codex structured output sirf sakht schema par. · kaam: K005
- **#136** 2026-11-04 · purana BIE · 6 files — Free-form schema prompt mein jab provider na le sake. · kaam: K005
- **#137** 2026-11-04 · docs · 1 files — 4 Nov: video BIE ke har section ko sikhayein; pehla PDF test; India naksha seema.
- **#138** 2026-11-04 · naya BIE · 5 files — Economy saanche engine mein (badge, vault, bheed, central bank...). · kaam: K130
- **#139** 2026-11-04 · naya BIE · 2 files — 37 economy videos se 23 naye niyam (proposed).
- **#140** 2026-11-04 · naya BIE · 9 files — Check samasya ka naam le, maker ke shape par mare nahi. · kaam: K001, K101, K103
- **#141** 2026-11-04 · naya BIE · 2 files — 23 economy niyam lock; Navin ki khadi haan: unke videos/PDF se seekhe niyam.
- **#142** 2026-11-04 · naya BIE · 9 files — Economy batch 4: 10 saanche, act_as aur predict game mechanics, 6 niyam. · kaam: K007, K101, K103
- **#143** 2026-11-04 · naya BIE · 5 files — Notes writer page ka sahi shape dekhe; galat shape ka naam. · kaam: K006, K103
- **#144** 2026-11-04 · baaki · 4 files — Render workflow dono spec gine; one button bane video dobara render na kare.
- **#145** 2026-11-04 · naya BIE · 10 files — Economy duniyaein: 11 badalne layak jagah, flow saancha, 8 saanche. · kaam: K118, K119
- **#146** 2026-11-04 · naya BIE · 14 files — Economy batch 5: duniya mein games, allocate mechanic, timeline/table/graph. · kaam: K007, K101, K103
- **#147** 2026-11-05 · docs · 2 files — P1 F report: decision test end-to-end; Navin ke verdict ke liye ruka.
- **#148** 2026-11-05 · naya BIE · 2 files — EV-S13: Money v2 demo hi benchmark; reference videos chhat nahi.
- **#149** 2026-11-05 · naya BIE · 35 files — Dabba-niyam: drawing se dabbe, takraav par compiler mana kare, text-audit gate. · kaam: K006, K007, K118, K119, K120, K124
- **#151** 2026-11-05 · docs · 2 files — Navin ka niyam: faisle tap karne wale card se.
- **#152** 2026-11-05 · docs · 3 files — Money v5 dabba-niyam se; report; Navin ke verdict ke liye ruka.
- **#153** 2026-11-05 · docs · 2 files — v5 ke baad faisle: shown-said jaanch agla; voice clip sirf VM par.
- **#154** 2026-11-05 · naya BIE · 15 files — Dikhaya-bola: line jo cheez naam le, wahi line mein dikhe, warna plan wapas. · kaam: K006, K118, K120, K124, K130
- **#155** 2026-11-11 · naya BIE · 53 files — Sloman kitaab: saanche parivaar, awaaz ki raftaar par economics graph. · kaam: K101, K103, K107, K118, K119, K123
- **#156** 2026-11-05 · naya BIE · 4 files — Text kam se kam 1.5 s screen par. · kaam: K118, K119
- **#157** 2026-11-10 · naya BIE · 4 files — Har value 1.5 s ruke; aadhe second mein palatta counter mana. · kaam: K118, K119
- **#158** 2026-11-11 · naya BIE · 8 files — Ek baar ka voice upload page (secret link, ek file, phir band). · kaam: K094, K130
- **#159** 2026-11-20 · naya BIE · 15 files — Run seekh: na padhne layak jawab par ek aur round; voice venv setuptools. · kaam: K001, K005, K094, K118, K119
- **#160** 2026-11-20 · naya BIE · 9 files — Clone voice VM CPU par naapi; audio private. · kaam: K094, K108
- **#161** 2026-11-11 · naya BIE · 15 files — S2-11: video ke minute items ki gehrayi se (Navin ka Mix). · kaam: K006, K007, K025, K043, K110
- **#162** 2026-11-12 · naya BIE · 15 files — Scene-plan compiler: ek run mein saari samasya, padhne layak chaudai (Sloman). · kaam: K118, K119, K120
- **#164** 2026-11-12 · naya BIE · 21 files — Sloman workers round 3: graph ke shabd, verb, drawing number fixes. · kaam: K107, K119, K120, K123, K130
- **#165** 2026-11-18 · docs · 2 files — Studio method: Monsoon demo se film-pehle course studio (docs).
- **#166** 2026-11-19 · naya BIE · 20 files — Course studio din 1-3: sawaal, films, games, Living Book (VM studio). · kaam: K028, K071, K076, K083, K087, K088
- **#167** 2026-11-19 · naya BIE · 3 files — F-11: regional apt mirror na mile to Ubuntu primary archive.
- **#168** 2026-11-19 · docs · 2 files — Course studio ka pehla VM run (Money chapter sawaal).
- **#169** 2026-11-19 · naya BIE · 5 files — Studio films: motion layer, Campbell 17 film ki taraf. · kaam: K071, K076, K083, K087, K088, K089
- **#170** 2026-11-19 · naya BIE · 5 files — F-11: apt index update ki seema.
- **#171** 2026-11-19 · naya BIE · 14 files — PYQ lab: sawaal apne concept ki visual jaanch banein. · kaam: K071, K105, K108, K109, K130
- **#172** 2026-11-19 · naya BIE · 4 files — Studio player: diagram ke shabd padhne layak.
- **#173** 2026-11-19 · naya BIE · 8 files — PYQ lab ke pehle VM runs: PDF se bahar ke glyph chhodo; taps, label theek. · kaam: K127
- **#174** 2026-11-20 · naya BIE · 12 files — Living films: chalne wali awaaz, molecule kit, reacts aur cycles, ek duniya. · kaam: K071, K076, K083, K087, K088, K089
- **#175** 2026-11-20 · naya BIE · 5 files — Pehli living film ne jo dikhaya, usse safai. · kaam: K076, K083, K087, K088, K089
- **#176** 2026-11-20 · naya BIE · 7 files — Studio films: har NCERT line padhai jaye, ek film, ek baar ek cheez. · kaam: K028, K071, K076, K083, K087, K088
- **#177** 2026-11-20 · naya BIE · 5 files — Label tasveer par, badhta scale; Q14 remake report. · kaam: K071, K076, K083, K087, K088, K089
- **#178** 2026-11-20 · naya BIE · 4 files — Dhaanche ka rang sirf uski tasveer par; H+ label naam se bole. · kaam: K076, K083, K087, K088, K089
- **#179** 2026-11-20 · naya BIE · 8 files — Teacher ka bolne ka tareeka (Navin ki Q14 script), uski apni lines mode. · kaam: K071, K076, K083, K087, K088, K089
- **#180** 2026-11-20 · ? · 0 files — F-20: confinement test mein beech mein khatam hua child gaya hua maana.
- **#181** 2026-11-21 · naya BIE · 6 files — Tasveeron ki almaari; jagah/size ke shabd dhaancha na laayein. · kaam: K071, K074, K076, K083, K087, K088
- **#182** 2026-11-20 · docs · 3 files — Clone voice CPU par: RTF 9.7, ek video ~2 ghante.
- **#183** 2026-11-21 · naya BIE · 7 files — Film A se seekh: poora mechanism, molecule awaaz ke saath milein. · kaam: K071, K074, K076, K083, K087, K088
- **#184** 2026-11-21 · naya BIE · 10 files — Autodub aur Navin ki awaaz: Tamil, Telugu, Malayalam, Marathi, English. · kaam: K071, K090, K093, K094, K109, K130
- **#185** 2026-11-21 · naya BIE · 11 files — Har full stop par ruko (Q14 pass); Chatterbox conversion; VM dub stage. · kaam: K071, K090, K093, K094, K108, K109
- **#186** 2026-11-21 · naya BIE · 3 files — Semicolon se pehle bhi bulawe ka viraam. · kaam: K090
- **#187** 2026-11-21 · naya BIE · 3 files — Pin label pahiye ke naam se hate.
- **#188** 2026-11-21 · naya BIE · 7 files — Unit ki overview film; follow-up line jisme key word nahi. · kaam: K028, K071, K076, K083, K087, K088
- **#189** 2026-11-21 · naya BIE · 9 files — Chhapa page code se padhna; Section 1 items ko kitaab ke section mein rakhe. · kaam: K006, K009, K025, K028, K130
- **#190** 2026-11-22 · naya BIE · 12 files — Chapter file, do shape ka teaching naksha, formula naam se bole. · kaam: K025, K027, K029, K071, K076, K083
- **#191** 2026-11-22 · naya BIE · 5 files — Naksha: har film ka udaharan, zindagi se upyog, NAKSHA.html. · kaam: K027, K071, K109
- **#192** 2026-11-22 · naya BIE · 7 files — Poore chapter ki ek script, video/notes/game se pehle. · kaam: K038, K040, K071, K108, K109, K130
- **#193** 2026-11-22 · naya BIE · 3 files — P680/P700 teacher ki tarah bole. · kaam: K090
- **#194** 2026-11-22 · naya BIE · 5 files — Cutaway styles aur look test (tasveerein asli jaisi). · kaam: K076, K083, K087, K088, K089, K125
- **#195** 2026-11-22 · naya BIE · 4 files — Chapter script round 2: udaharan, upma, asli duniya; kitaab ka naam nahi. · kaam: K038, K040
- **#196** 2026-11-22 · naya BIE · 5 files — Navin ka look: dhaanche close-up, matte overview, halki chamak. · kaam: K076, K083, K087, K088, K089, K125
- **#197** 2026-11-22 · naya BIE · 4 files — Script final round: exercise gyaan, recap, checkpoint, upma ki seema. · kaam: K038, K040
- **#198** 2026-11-22 · naya BIE · 6 files — Script aur naksha chaar Chapter 11 teachers se seekhein. · kaam: K027, K038, K040
- **#199** 2026-11-23 · naya BIE · 9 files — Awaaz teachers ke viraam aur raftaar seekhe. · kaam: K071, K076, K083, K087, K088, K089
- **#200** 2026-11-23 · naya BIE · 9 files — Script se film: har process ek tasveer, ginti wale moti, upma ki apni tasveer. · kaam: K038, K040, K071, K076, K083, K087
- **#201** 2026-11-23 · naya BIE · 5 files — Heading films: subscript, station naam, asides padhe; player label ek naam ek. · kaam: K076, K083, K087, K088, K089
- **#202** 2026-11-23 · naya BIE · 6 files — Cheez khud chale, tasveer wahi dikhaye jo bola, glossy wapas. · kaam: K076, K083, K087, K088, K089
- **#203** 2026-11-23 · naya BIE · 5 files — Atki maker call ek baar dobara; ek film gire to baaki na rukein. · kaam: K071, K076, K083, K087, K088, K089
- **#204** 2026-11-23 · naya BIE · 11 files — routeS: AI tasveer + SAM 2 se hilne wale parts. · kaam: K071, K076, K083, K087, K088, K089
- **#205** 2026-11-23 · naya BIE · 8 files — Moving-parts runs aur do 11.6.3b films ki seekh. · kaam: K076, K083, K087, K088, K089, K093
- **#206** 2026-11-23 · naya BIE · 10 files — Aatma ki almaari: pass film ke tareeke, vishay ke shabdon ke bina. · kaam: K002, K068, K076, K083, K087, K088
- **#207** 2026-11-24 · naya BIE · 7 files — Job ki apni almaari; rakhi tasveer apne shabd rakhe; parts dikhne layak hilein. · kaam: K071, K076, K083, K087, K088, K089
- **#208** 2026-11-24 · naya BIE · 7 files — Side se ghoomta part sach mein ghoome (r2). · kaam: K071, K109
- **#209** 2026-11-24 · naya BIE · 9 files — Hybrid look, camera shabdon ke saath, raaste dhaancha, press/pull/grip. · kaam: K068, K071, K076, K083, K087, K088
- **#210** 2026-11-24 · naya BIE · 5 files — r3 ki seekh: raasta sirf carrier se, halki dimming. · kaam: K076, K083, K087, K088, K089
- **#211** 2026-11-24 · naya BIE · 8 files — Jeeti duniya, screen par sawaal, pump jo le jaye, andar ghusna (r4). · kaam: K068, K076, K083, K087, K088, K089
- **#212** 2026-11-24 · naya BIE · 7 files — Look asli aur asli_mixed (r4 teen tarah). · kaam: K071, K076, K083, K087, K088, K089
- **#213** 2026-11-24 · naya BIE · 7 files — r4 ki seekh: opener script line se pehle, zabardasti sawaal nahi. · kaam: K076, K083, K087, K088, K089, K090
- **#214** 2026-11-24 · naya BIE · 8 files — Har part wahi rang jo film ne diya (rang jaanch + ek redraw). · kaam: K071, K072, K109
- **#215** 2026-11-25 · naya BIE · 5 files — Niyam B1: teacher ka tareeka, vaad-anuvaad nahi; sawaal ke niyam. · kaam: K038, K040, K071, K109
- **#216** 2026-11-25 · naya BIE · 6 files — 11.6.3 rewrite (s7) se script checks. · kaam: K038, K040, K090
- **#217** 2026-11-25 · naya BIE · 6 files — Padhai pehle: kitaab ki har cheez padhai jaye. · kaam: K038, K040
- **#218** 2026-11-25 · naya BIE · 4 files — Bolchaal aur kholo checks; doosre vishay ke udaharan (s8). · kaam: K038, K040
- **#219** 2026-11-26 · naya BIE · 4 files — Pehle padhana phir dhaancha (s9 par Navin: 'aas paas bhi nahi'). · kaam: K038, K040
- **#220** 2026-11-26 · naya BIE · 7 files — Lesson step Codex par; niyam B4; gold standard. · kaam: K005, K038, K040
- **#221** 2026-11-26 · naya BIE · 4 files — Label ek-ek jaanch, arth shabd ke paas, paheli wala lakshya (s11). · kaam: K038, K040
- **#222** 2026-11-26 · naya BIE · 4 files — JSON mein aaya lesson padhna; poora unread text rakhna (s12). · kaam: K038, K040
- **#223** 2026-11-26 · naya BIE · 6 files — B8: film script ki lines hubahu bole; ek heading ek film. · kaam: K038, K040, K071, K076, K083, K087
- **#224** 2026-11-26 · purana BIE · 4 files — Codex: plain text call plain text maange. · kaam: K005
- **#225** 2026-11-26 · naya BIE · 15 files — Claude BIE ka script writer: skill, self-check, VM raasta (maker claude). · kaam: K032, K033, K034, K035, K039, K108
- **#226** 2026-11-26 · naya BIE · 9 files — Writer wahi sikhaya chat; jobs ko uski zaroorat. · kaam: K032, K033, K034, K035, K108
- **#227** 2026-11-27 · naya BIE · 8 files — Raasta 1: sikhaya chat VM par locked copy; writer sirf repo padhe. · kaam: K032, K033, K034, K035, K108
- **#228** 2026-11-27 · naya BIE · 6 files — Claude writer ke liye packet aur --needs. · kaam: K032, K033, K034, K035, K038, K039
- **#229** 2026-11-27 · naya BIE · 9 files — c3 par verdict: packet hatao, verdict jobs, Navin ke shabd. · kaam: K032, K033, K034, K035, K038, K039
- **#230** 2026-11-27 · baaki · 8 files — 11.7.2 (c3, c6 mein theek) heading ka golden benchmark lock.
- **#232** 2026-11-27 · naya BIE · 5 files — Bridge B3: khuli aakhri line ke baad doosra ant nahi. · kaam: K038, K040
- **#233** 2026-11-27 · naya BIE · 5 files — Chapter job: sikhaya chat heading-heading chapter likhe. · kaam: K032, K033, K034, K035, K108
- **#234** 2026-11-28 · naya BIE · 3 files — Chapter job: purani script ka naam jab tak bachi ho. · kaam: K032, K033, K034, K035
- **#235** 2026-11-28 · naya BIE · 4 files — 'Khaata' khaana hai, account nahi; job k1, niyam N2. · kaam: K038, K040
- **#236** 2026-11-28 · naya BIE · 3 files — Chapter job: har heading ke dono padosi ka naam, kisi ne bhi likhe hon. · kaam: K032, K033, K034, K035
- **#237** 2026-11-28 · naya BIE · 5 files — Films: jo tasveer nahi aayi use dobara maango; kaali shot pehle batao. · kaam: K071, K076, K083, K087, K088, K089
- **#238** 2026-11-28 · docs · 2 files — Film niyam D8, A7, E2 tay (28 Nov).
- **#239** 2026-11-29 · naya BIE · 3 files — VM: resume hua chapter job intezaar wali jobs ko pehle jaane de. · kaam: K108
- **#240** 2026-11-29 · docs · 1 files — Film niyam A5, A6, E5, E6, D6 (29 Nov).
- **#241** 2026-11-29 · docs · 1 files — Film niyam G2, C4, F1, camera table, subtitle, full screen (29 Nov).
- **#242** 2026-11-29 · docs · 3 files — NIYAM.md: script aur film ke saare niyam ek suchi mein.
- **#243** 2026-11-29 · docs · 2 files — Niyam N5 tay.
- **#244** 2026-11-29 · docs · 2 files — Niyam N6 (split screen) aur N8 tay.
- **#245** 2026-11-29 · naya BIE · 10 files — Film build 1: player 29 Nov ke niyamon par. · kaam: K068, K076, K078, K083, K087, K088
- **#246** 2026-11-30 · naya BIE · 4 files — Script check: kitaab ki units poori padho (µlL⁻¹). · kaam: K038, K040
- **#247** 2026-11-30 · naya BIE · 6 files — Hindi awaaz line ek saans mein bole, har shabd apni dhwani mein. · kaam: K090, K091
- **#248** 2026-11-30 · docs · 2 files — PR 247 ka voice naap theek kiya.
- **#249** 2026-11-30 · naya BIE · 5 files — Film build 2a: director ginti ke bina (A5, E8, E5, D6). · kaam: K076, K083, K087, K088, K089
- **#250** 2026-11-30 · naya BIE · 5 files — Film build 2b: raasta wahin khatam jahan line kahe (E1). · kaam: K076, K083, K087, K088, K089
- **#252** 2026-11-30 · naya BIE · 8 files — Film build 2c: asli samay, split screen, kitaab ka figure (N8, N6, N5). · kaam: K076, K083, K087, K088, K089, K093
- **#253** 2026-11-30 · naya BIE · 12 files — Film build 2d+3: E4 inset, asli molecule, mudne wale parts, carrier move. · kaam: K071, K076, K083, K087, K088, K089
- **#254** 2026-11-30 · naya BIE · 5 files — Voice step 2: har chapter ki apni shabd-suchi banana aur sunna; IndicF5 test. · kaam: K071, K092, K109
- **#255** 2026-11-30 · naya BIE · 6 files — Film build 4: job p4 ki seekh (state tasveer, heading ki kitaab lines). · kaam: K071, K076, K083, K087, K088, K089
- **#256** 2026-12-01 · naya BIE · 4 files — Sirf kitaab ke figure ka naam lene wala pin kuch nahi jalata. · kaam: K076, K083, K087, K088, K089
- **#257** 2026-12-01 · docs · 1 files — p4 film par Navin ka verdict aur Claude ki jaanch.
- **#258** 2026-12-01 · docs · 2 files — Job p5 (p4 ke fixes ke saath 11.6.3 dobara).
- **#259** 2026-12-01 · naya BIE · 9 files — 1 Dec ke niyam: 29 Nov light-camera band, K1, andar voice fix. · kaam: K076, K083, K087, K088, K089, K091
- **#260** 2026-12-01 · naya BIE · 8 files — Golden film: Navin ka screen plan director tak; word cards (G3). · kaam: K071, K076, K083, K087, K088, K089
- **#261** 2026-12-01 · naya BIE · 5 files — Codex ka khula namuna: BIE film niyam ke bina free stage. · kaam: K066, K071, K108, K109
- **#262** 2026-12-01 · naya BIE · 7 files — g1 aur p4 jobs se film fixes (turn view, molecule naam, figure panel). · kaam: K071, K076, K083, K087, K088, K089
- **#263** 2026-12-01 · docs · 2 files — 1 Dec ka review: BIE kahan hai aur aage ka plan.
- **#264** 2026-12-01 · naya BIE · 3 files — Free stage: film_list ke sawaal lo (KeyError fix). · kaam: K066
- **#266** 2026-12-01 · naya BIE · 6 files — LaMa: hilta part jo khaali chhode use bharna. · kaam: K071, K109
- **#267** 2026-12-01 · docs · 1 files — NIYAM ki do purani rows theek (F-0b Hybrid, F-0d awaaz).
- **#268** 2026-12-01 · docs · 1 files — F-11 dobara CI-2 ke tahat.
- **#269** 2026-12-01 · naya BIE · 3 files — ड़/ढ़ espeak ki apni dhwani (Navin ne A chuna). · kaam: K091
- **#270** 2026-12-01 · naya BIE · 15 files — Scene planner, tareekon ki kitaab, D8, inset X1. · kaam: K002, K005, K067, K071, K076, K082
- **#271** 2026-12-01 · naya BIE · 8 files — Part check, review page, plan check; gold film ke chaar gap. · kaam: K071, K076, K083, K087, K088, K089
- **#272** 2026-12-01 · naya BIE · 8 files — Gold plan ke tools: atom, judti mulaqatein, diffusion, paani, bulbule. · kaam: K071, K076, K083, K087, K088, K089
- **#273** 2026-12-02 · naya BIE · 8 files — Dream film tools: bade shabd, sketch, board, sound, film_watch. · kaam: K071, K076, K079, K081, K083, K087
- **#274** 2026-12-02 · naya BIE · 8 files — Dream film round 2: haath ke neeche ghoomti ball, 2.5D camera, sound. · kaam: K071, K075, K076, K081, K083, K087
- **#275** 2026-12-02 · naya BIE · 9 files — Dream film round 3: smooth story frames, 3D log (CC0), lens. · kaam: K071, K075, K076, K083, K087, K088
- **#276** 2026-12-02 · naya BIE · 9 files — Dream film round 4: ek kahani chaar tarah. · kaam: K071, K075, K076, K079, K083, K087
- **#277** 2026-12-02 · naya BIE · 9 files — Dream film: log apni tasveer mein jeevit (bheed, bolte bubble). · kaam: K076, K079, K081, K083, K087, K088
- **#278** 2026-12-02 · naya BIE · 21 files (3 ab nahi) — Tareeke 1 aur 4, jump check, poori 11.6.3a film ka build tool, scene planner skill. · kaam: K069, K075, K076, K078, K083, K087
- **#279** 2026-12-02 · naya BIE · 17 files (1 ab nahi) — 11.6.3a golden film; jump check mein chehre; 18 tarah ki line. · kaam: K075, K078
- **#280** 2026-12-02 · naya BIE · 11 files — Claude maker ka film stage: Claude plan, BIE Codex se banaye. · kaam: K032, K033, K034, K035, K053, K054
- **#281** 2026-12-02 · naya BIE · 11 files — cf1 ke baad: girne par kaam bacha rahe, resume_from. · kaam: K032, K033, K034, K035, K053, K054
- **#282** 2026-12-03 · naya BIE · 6 files — Dekhne wale ki ghadi: page ke samay par recording. · kaam: K053, K054, K069, K079
- **#283** 2026-12-03 · naya BIE · 5 files — Naye film stage se heading ke Living Book notes (film_from). · kaam: K071, K102, K108, K109
- **#284** 2026-12-03 · naya BIE · 3 files — Film stage har hissa ka samay naape; HTML film publish. · kaam: K053, K054, K069
- **#285** 2026-12-03 · naya BIE · 10 files — VM film kyon kam padi: molecule look, ghoomte parts, haze. · kaam: K076, K078, K083, K085, K087, K088
- **#286** 2026-12-03 · naya BIE · 28 files — Koi bhi brain ek level par: Codex film stage ka brain. · kaam: K032, K033, K034, K035, K053, K054
- **#287** 2026-12-03 · baaki · 5 files — Niyam S-10: BIE ka apna figure, kitaab ka nahi.
- **#288** 2026-12-03 · naya BIE · 15 files — Film almaari 1: rang, nishaan, formula, haath ki lines. · kaam: K053, K054, K069, K073, K076, K078
- **#289** 2026-12-03 · naya BIE · 6 files — Codex film steps apni files bhejein; resume mein chune steps dobara. · kaam: K032, K033, K034, K035, K053, K054
- **#290** 2026-12-03 · naya BIE · 10 files — 11.6.3c par brain test: A ke gap B se mile, BIE aur skill mein. · kaam: K066, K076, K079, K083, K085, K087
- **#291** 2026-12-03 · naya BIE · 7 files — Codex VM Claude ke level par: jo dekhna-padhna maange BIE de. · kaam: K053, K054, K066, K069
- **#292** 2026-12-03 · naya BIE · 8 files — Film bina chalaye dekho: film_look.py. · kaam: K032, K033, K034, K035, K053, K054
- **#293** 2026-12-03 · naya BIE · 5 files — Film A ka doosra review (cf3r): skill mein seekh, do gap theek. · kaam: K076, K083, K087, K088, K089
- **#294** 2026-12-03 · naya BIE · 3 files — Galat key jo sahi padding chhode wo bhi fail unlock (vault). · kaam: K032, K033, K034, K035
- **#295** 2026-12-03 · naya BIE · 4 files — Codex lambi file tukdon mein padhe; frames line aur second se. · kaam: K066
- **#296** 2026-12-04 · baaki · 3 files — Codex test 2 par Navin ka verdict.
- **#297** 2026-12-04 · naya BIE · 16 files — Padav 1: galti ki jaatiyan aur unke checks. · kaam: K079, K084, K085
- **#298** 2026-12-04 · naya BIE · 12 files — Padav 2a: writer mein S-10; chapter 11 review. · kaam: K032, K033, K034, K035, K038, K039
- **#299** 2026-12-04 · naya BIE · 5 files — fx1 ke baad S-10 check chauda. · kaam: K038, K040
- **#300** 2026-12-04 · baaki · 9 files — Chapter 11 fixes pass; lock headings ka lock bana rahe.
- **#301** 2026-12-04 · naya BIE · 5 files — Padav 2a: AI student aur blind doosra reviewer. · kaam: K041, K071, K108, K109
- **#302** 2026-12-04 · naya BIE · 5 files — AI student ke gap code se chhaantna. · kaam: K041, K071, K109
- **#303** 2026-12-04 · docs · 31 files — Deep read: 29 Class 11 chapters ke khake (docs).
- **#304** 2026-12-04 · docs · 6 files — Deep read: chaar aur khake.
- **#306** 2026-12-04 · docs · 4 files — Deep read: Geography II 3, Biology 9.
- **#307** 2026-12-04 · docs · 6 files — Deep read: Physics 10-11, Geography II-4, Biology 10.
- **#308** 2026-12-04 · docs · 8 files — Deep read: Physics 12-13, Geography II 5-6, Biology 11-12.
- **#309** 2026-12-04 · docs · 5 files — Deep read: Physics 14, Geography II-7, Biology 13.
- **#310** 2026-12-04 · docs · 8 files — Deep read: Geography II 8-10, Biology 14-16.
- **#311** 2026-12-04 · docs · 9 files — Deep read poora: chaaron kitaabein (62 khake).
- **#312** 2026-12-05 · docs · 23 files — Khaka jaanch: 307 'kitaab galat hai' daave dobara jaanche.
- **#313** 2026-12-05 · docs · 6 files — Wapas liye daavon wali fault rows theek.
- **#314** 2026-12-05 · docs · 1 files — Chapter 11 review ki classes ki dobara jaanch.
- **#315** 2026-12-05 · baaki · 10 files — Chapter 11 script pass (fx4-fx10); NIYAM S-13 se S-15; film A pass.
- **#316** 2026-12-05 · naya BIE · 11 files — Padav 2: sawaal-suchi BIE mein; blind tag test ke stage tags. · kaam: K032, K033, K034, K035, K045, K046
- **#317** 2026-12-05 · naya BIE · 7 files — tg1 ki seekh: suchi, check aur naap mein. · kaam: K045, K046
- **#318** 2026-12-05 · naya BIE · 5 files — Golden film ke tags agli blind heading ka udaharan (tg2). · kaam: K046
- **#319** 2026-12-05 · docs · 2 files — Job tg2: doosra blind tag test.
- **#320** 2026-12-05 · naya BIE · 5 files — Tag job writer ka model aur effort chun sake (sasti jaanch). · kaam: K032, K033, K034, K035, K045, K108
- **#321** 2026-12-06 · docs · 2 files — Tag test sonnet aur haiku par.
- **#322** 2026-12-06 · docs · 2 files — Haiku ke number theek; tg1s, tg1o.
- **#323** 2026-12-06 · docs · 3 files — Sonnet aur opus ne 11.6.3a tag kiya.
- **#324** 2026-12-06 · naya BIE · 9 files — Poori heading ki chhaya aur kaccha storyboard. · kaam: K045, K046, K047, K049
- **#325** 2026-12-06 · naya BIE · 4 files — Chhaya board: label alag, har line ka samay aur token; ch1, ch2. · kaam: K049
- **#326** 2026-12-06 · naya BIE · 4 files — Job ch3: 11.6.3 ki chhe film ek saath; kahani ki seekh chhaya writer mein. · kaam: K045
- **#327** 2026-12-06 · docs · 2 files — Job ch4: kahani ki seekh naapi.
- **#328** 2026-12-07 · naya BIE · 8 files — Padav 3: film uski chhaya se (job field chhaya); TG-4. · kaam: K032, K033, K034, K035, K045, K053
- **#329** 2026-12-07 · naya BIE · 4 files — cf4 ki film galtiyan: icon apni jagah, jaata part wahan naam.
- **#330** 2026-12-07 · naya BIE · 10 files — Padav 4: film form code likhe chhaya se (chhaya_film.py). · kaam: K032, K033, K034, K035, K053, K054
- **#331** 2026-12-07 · naya BIE · 6 files — cf5: flip-book frame naam; doosre ki chhaya padhna. · kaam: K053, K054, K055, K056, K057, K058
- **#332** 2026-12-07 · naya BIE · 6 files — cf5r ka review code mein: bubbles, flows, chizon par shabd. · kaam: K046, K053, K054, K055, K056, K057
- **#333** 2026-12-07 · naya BIE · 6 files — Film stage: jami look dobara, beech ke frame dobara use, map se code ki aankh. · kaam: K053, K054, K055, K056, K057, K058
- **#334** 2026-12-07 · naya BIE · 4 files — Screen ki sthirta se jami look padhna (cf5t). · kaam: K053, K054, K069
- **#335** 2026-12-07 · docs · 2 files — Padav 5: har kitaab ki ek line (TG-5), bina review ka plan.
- **#336** 2026-12-07 · naya BIE · 5 files — Imtihaan: cf5t reviewer ke fixes film form par sawaal (kadam 1a). · kaam: K051
- **#337** 2026-12-07 · naya BIE · 10 files — Teen review ke fixes code mein (imtihaan 24 se 107/110). · kaam: K051, K054, K055, K056, K057, K058
- **#338** 2026-12-07 · docs · 1 files — F-11 CI-2 rerun record.
- **#339** 2026-12-08 · naya BIE · 29 files — Kadam 2: BIE ki aankh (aankh.py) aur picture cards. · kaam: K051, K054, K055, K056, K057, K058
- **#340** 2026-12-08 · naya BIE · 11 files — Kadam 3: almaari ke cards se film, review band. · kaam: K032, K033, K034, K035, K053, K054
- **#341** 2026-12-08 · naya BIE · 4 files — Job k3; shabd chalti sadak par na baithein. · kaam: K054, K055, K056, K057, K058, K059
- **#342** 2026-12-08 · docs · 1 files — k3 par Navin ka blind A/B verdict.
- **#343** 2026-12-08 · naya BIE · 15 files — Kadam 7: 11.6.3b ki maangi kriyaein code mein, har heading ke liye. · kaam: K051, K053, K054, K055, K056, K057
- **#344** 2026-12-09 · naya BIE · 15 files — Kadam 8: aankh 2 (areas), flow pause. · kaam: K051, K053, K054, K055, K056, K057
- **#345** 2026-12-09 · naya BIE · 10 files — Kadam 9: shabdon ki kriyaein, k7 review ka baaki. · kaam: K051, K054, K055, K056, K057, K058
- **#346** 2026-12-09 · naya BIE · 8 files — Kadam 10: k8 ne kya dikhaya (eyes v2, ek electron). · kaam: K054, K055, K056, K057, K058, K059
- **#347** 2026-12-09 · naya BIE · 6 files — Chhaya ki apni pariksha: code se sawaal. · kaam: K051, K053, K054, K069
- **#348** 2026-12-09 · naya BIE · 4 files — Still-line check shabd aur drawing gine (A5). · kaam: K076, K083, K087, K088, K089
- **#349** 2026-12-09 · naya BIE · 7 files — Har screen 1: har screen par size naapo, size ki farsh. · kaam: K079, K084
- **#350** 2026-12-09 · naya BIE · 9 files — Har screen 2: khade phone ke liye film (tall). · kaam: K053, K054, K069, K076, K078, K079
- **#351** 2026-12-09 · naya BIE · 5 files — Naam diya gaya cheez pehle paida ho (H se H+). · kaam: K054, K055, K056, K057, K058, K059
- **#352** 2026-12-09 · naya BIE · 4 files — Eyes v3: saaf outline. · kaam: K070
- **#353** 2026-12-09 · naya BIE · 4 files — Ek mulaqat mein paanch utpaad, teen kism tak. · kaam: K076, K083, K087, K088, K089
- **#355** 2026-12-09 · naya BIE · 5 files — 9:16 recording sirf maangne par. · kaam: K032, K033, K034, K035, K053, K054
- **#356** 2026-12-09 · docs · 3 files — Khaka: 1,187 golden-film ideas ki taiyaari.
- **#357** 2026-12-09 · docs · 3 files — Maksad ka raasta (9 Dec).
- **#358** 2026-12-09 · naya BIE · 6 files — Demo v2 ke saat sabak film code mein (Raasta 1a). · kaam: K054, K055, K056, K057, K058, K059
- **#359** 2026-12-09 · naya BIE · 16 files — Film bridge 1: toolbox blocks film ke andar (Raasta 2a). · kaam: K054, K055, K056, K057, K058, K059
- **#360** 2026-12-09 · docs · 2 files — Bridge 1 merge, k11 jaancha.
- **#361** 2026-12-09 · naya BIE · 3 files — Film bridge 2: graph lines code se. · kaam: K054, K055, K056, K057, K058, K059
- **#362** 2026-12-09 · naya BIE · 2 files — Atki look ko 20 minute aur ek look (k12). · kaam: K053, K054, K069
- **#363** 2026-12-09 · naya BIE · 2 files — Jagah ki outline smooth band line.
- **#364** 2026-12-10 · docs · 2 files — k12 aur Navin ka blind A/B.
- **#365** 2026-12-10 · naya BIE · 4 files — k12 A/B: ek jagah ek baar jama, ATP synthase ghoome. · kaam: K054, K055, K056, K057, K058, K059
- **#366** 2026-12-10 · naya BIE · 3 files — Patli jagah ko apni close-up tasveer. · kaam: K053, K054, K055, K056, K057, K058
- **#367** 2026-12-10 · naya BIE · 10 files — k13 ki galtiyan har heading ke liye; imtihaan 42/42. · kaam: K051, K053, K054, K055, K056, K057
- **#368** 2026-12-10 · docs · 5 files — Raasta 2d: 62 khakon ki har baat ki jagah; courses ki suchi.
- **#369** 2026-12-10 · naya BIE · 6 files — Gol jagah gol bane; skin ki line skin par. · kaam: K054, K055, K056, K057, K058, K059
- **#370** 2026-12-10 · naya BIE · 7 files — k14: eyes v5 SAM ke saath, ek kism ek size. · kaam: K054, K055, K056, K057, K058, K059
- **#371** 2026-12-10 · naya BIE · 4 files — Demo v2 vs k14: chain ka naam bracket par, safar ki sadak. · kaam: K054, K055, K056, K057, K058, K059
- **#372** 2026-12-10 · docs · 4 files — k13, k14 notes; courses ka maksad; agle 18 ghante.
- **#373** 2026-12-10 · naya BIE · 4 files — Kitaab half A 1: chapter ki khoj script writer tak. · kaam: K022, K032, K033, K034, K035, K039
- **#374** 2026-12-10 · naya BIE · 4 files — Aankh SAM apne cache se padhe, batayein chala ya nahi (k15). · kaam: K053, K054, K069, K070, K071, K109
- **#375** 2026-12-10 · naya BIE · 8 files — Half A 2: font ne jo chhupaya wo padho; do na padhe chapter padhe. · kaam: K009, K127
- **#376** 2026-12-10 · naya BIE · 7 files — Half A 3: number engine aur ledger engine (R2, R3). · kaam: K014, K015, K039
- **#377** 2026-12-10 · naya BIE · 5 files — Film: aadhe ke title, bheed wali tasveer, dono membrane naam. · kaam: K054, K055, K056, K057, K058, K059
- **#378** 2026-12-10 · naya BIE · 9 files — Half A 4: naam register (R6). · kaam: K015, K016, K019, K039
- **#379** 2026-12-10 · naya BIE · 2 files — Kheenche equilibrium teer ⇌ padhe. · kaam: K009
- **#380** 2026-12-10 · docs · 2 files — Notes: k15-k17, naya blind A/B, half A 2-4.
- **#381** 2026-12-10 · naya BIE · 12 files — Camera jo dikhaye rakhe; MP4 frame-frame render. · kaam: K053, K054, K055, K056, K057, K058
- **#382** 2026-12-10 · docs · 1 files — Roadmap: kitaab aur course ke baad saancha-kit.
- **#383** 2026-12-10 · naya BIE · 6 files — Kitaab ka ek rang-kunji (R14). · kaam: K023, K053, K054, K069, K085
- **#384** 2026-12-10 · naya BIE · 15 files — b1 ka form line-line theek; k18 pass lock. · kaam: K038, K040, K051, K053, K054, K055
- **#385** 2026-12-10 · naya BIE · 3 files — Smooth MP4 do hisson mein ek saath; cut par flash nahi. · kaam: K080
- **#386** 2026-12-10 · naya BIE · 2 files — Half A: numbered glyph wapas padhe (Chemistry 8 poora); akshar jo ank jaise chhape. · kaam: K009
- **#387** 2026-12-10 · naya BIE · 5 files — b3 polish: b2 ka look theek (shabd jagah par, khaali jagah, dono space roshan). · kaam: K054, K055, K056, K057, K058, K059
- **#388** 2026-12-10 · naya BIE · 7 files — b4: b2 par Navin ke do note (NADPH FNR par, turbine, girta level). · kaam: K054, K055, K056, K057, K058, K059
- **#389** 2026-12-10 · naya BIE · 4 files — Degree ka chhota o ya 0 ° padha jaye. · kaam: K009
- **#390** 2026-12-10 · naya BIE · 6 files — Assembly line: VM do jobs ek saath chalaye. · kaam: K053, K054, K069, K108
- **#391** 2026-12-10 · naya BIE · 10 files — b5: b3 ka look theek; har MP4 khaali stage ke liye jaancha. · kaam: K053, K054, K055, K056, K057, K058
- **#392** 2026-12-11 · naya BIE · 15 files — Pass film aage badhaana (form_again); aankh pahiya pehchaane. · kaam: K032, K033, K034, K035, K053, K054
- **#393** 2026-12-11 · naya BIE · 6 files — Teer apni tasveer ke shabdon se door; shabd ke beech line ka naam. · kaam: K054, K055, K056, K057, K058, K059
- **#394** 2026-12-11 · naya BIE · 2 files — Naam form ke teer aur scene ke shabdon se door (b2 L4-L10).
- **#395** 2026-12-11 · naya BIE · 2 files — Nuclide ke number symbol se pehle sahi kram mein. · kaam: K009
- **#396** 2026-12-11 · docs · 3 files — b6 (b2 aage), PR 393-395, pass film aage badhaane ka arth.
- **#397** 2026-12-11 · naya BIE · 5 files — Aage badhi film apne picture cards rakhe; naam ghoomte part se khiskein. · kaam: K053, K054, K069, K070
- **#398** 2026-12-11 · naya BIE · 2 files — MP4 do tukde sirf wahan jahan cut ke baad pehle ka kuch na lautey. · kaam: K080
- **#399** 2026-12-11 · naya BIE · 3 files — Khaali hoti jagah apni cheezein khoye (stroma). · kaam: K054, K055, K056, K057, K058, K059
- **#400** 2026-12-11 · docs · 3 files — Film lane CLAUDE.md mein; kitaab aur course pehle.
- **#401** 2026-12-11 · naya BIE · 5 files — Kitaab 1: page layout (do column kram, rule wali table). · kaam: K009
- **#402** 2026-12-11 · naya BIE · 5 files — Kitaab 2: tasveer ki tarah chhape shabd OCR se. · kaam: K009
- **#403** 2026-12-11 · naya BIE · 5 files — Kitaab 3: kheenche root, fraction, charge; balance jaanch. · kaam: K009
- **#404** 2026-12-11 · CI · 2 files — Live brain runs mein tesseract install.
- **#405** 2026-12-11 · naya BIE · 15 files — Kitaab 4: baaki register, chapter apne se jaancha, writer ki suchiyan. · kaam: K016, K020, K021, K022, K032, K033
- **#406** 2026-12-11 · naya BIE · 5 files — Tedha chhapa text apni line par padha jaye. · kaam: K009
- **#407** 2026-12-11 · naya BIE · 15 files — Kitaab 5: vaigyanik naam (GBIF), data par Navin ke faisle, VM ka tesseract. · kaam: K013, K017, K022, K039, K108, K130
- **#408** 2026-12-11 · naya BIE · 8 files — Part 6 step 1: phone par padhne layak shabd, cheez ke rang mein; character kaun. · kaam: K130
- **#409** 2026-12-12 · naya BIE · 8 files — Part 6 step 2: kriya kosh (line ki kriya cheez ko kaise chalaye). · kaam: K050, K054, K055, K056, K057, K058
- **#410** 2026-12-12 · naya BIE · 3 files — Kriya kosh: deewar ka chehra, beech nahi. · kaam: K054, K055, K056, K057, K058, K059
- **#411** 2026-12-12 · naya BIE · 12 files — Part 6 step 3: kuch modon par bhaav, cheez ki apni awaaz mein. · kaam: K046, K050, K054, K055, K056, K057
- **#412** 2026-12-12 · naya BIE · 13 files — Part 6 step 4: ek placement engine (sahi jagah, kuch chhupa nahi, dher nahi). · kaam: K054, K055, K056, K057, K058, K059
- **#413** 2026-12-12 · naya BIE · 4 files — Placement engine: main ke gate par pakdi farsh wapas. · kaam: K064
- **#414** 2026-12-12 · naya BIE · 20 files — Part 6 step 5.1: khel player, game form aur uske checks. · kaam: K016, K095, K096, K130
- **#415** 2026-12-12 · naya BIE · 19 files — Part 6 step 5.2: game ki duniya code se, play-tester, stage khel. · kaam: K032, K033, K034, K035, K095, K096
- **#416** 2026-12-13 · naya BIE · 8 files — kh1 se khel fixes: tray phone mein, tester report rakhe. · kaam: K095, K099, K100
- **#417** 2026-12-13 · naya BIE · 3 files — Khel player: awaaz page se hi (artifact viewer data fetch mana karta).
- **#418** 2026-12-13 · naya BIE · 8 files — Khel: moti kit ka koi bhi molecule ho sake, sirf H+ nahi. · kaam: K095, K097
- **#419** 2026-12-13 · purana BIE · 5 files — Audio pipeline: lease chalte take save (flaky test). · kaam: K129
- **#420** 2026-12-13 · naya BIE · 7 files — Brain ki banayi film par khel: uske records se map. · kaam: K097, K100
- **#421** 2026-12-13 · naya BIE · 6 files — 11.6 blind A/B ki seekh: kaaran kabhi share nahi, hint dobara nahi. · kaam: K095
- **#422** 2026-12-13 · naya BIE · 7 files — kh2, kh3, doosre AI ka review, har round ek book card. · kaam: K095
- **#423** 2026-12-13 · naya BIE · 19 files — Games: mechanisms, munh se shabd, tez game stage. · kaam: K095, K096, K098, K099, K100
- **#424** 2026-12-13 · naya BIE · 6 files — kh4 naapa; teen galti theek. · kaam: K098
- **#425** 2026-12-14 · naya BIE · 6 files — Games: bina dabbe ki line, bolne wale ke munh se bubble.
- **#426** 2026-12-14 · naya BIE · 12 files — Games: tareekon ki poori table, code chune. · kaam: K095, K098, K099
- **#427** 2026-12-14 · naya BIE · 6 files — kh5 (11.8 game) ki galtiyan har game ke liye theek.
- **#428** 2026-12-14 · naya BIE · 15 files — 11.8 par Navin ka sudhaar: gun v2, formula ke saath reaction, bhaav. · kaam: K095, K098, K099, K106
- **#429** 2026-12-14 · naya BIE · 14 files — Har tareeka padhaye (Navin 14 Dec). · kaam: K095, K097, K098, K099
- **#430** 2026-12-14 · naya BIE · 10 files — Round khelne ke baad Navin ke note (rings, buggy, dheema deal). · kaam: K098, K099
- **#431** 2026-12-14 · naya BIE · 6 files — Dost tareekon ke andar, level apni screen par, Sach/Jhooth par chehre.
- **#432** 2026-12-14 · naya BIE · 6 files — Sach-jhooth dost hathode wala judge.
- **#433** 2026-12-14 · naya BIE · 7 files — kh6 pass aur lock.
- **#434** 2026-12-14 · naya BIE · 16 files — Khaka ki wo galtiyan jo code se chhooti thi (72 se 102/121). · kaam: K012, K014, K016, K019, K020, K021
- **#435** 2026-12-14 · naya BIE · 8 files — Game ke apne tathya 'naya' nishaan ke saath, code se jaanche, NAYA.md. · kaam: K095, K100
- **#436** 2026-12-15 · docs · 3 files — VM ne Table 8.1 OCR se padhi (ocr1).
- **#437** 2026-12-15 · naya BIE · 4 files — Table ke chhote ank teen OCR ke vote se. · kaam: K009
- **#438** 2026-12-15 · naya BIE · 4 files — Bohr ke nᵢ, n_f aur galat jagah subscript. · kaam: K009
- **#439** 2026-12-15 · naya BIE · 8 files — Kheenche gaye equation BIE ke ganit reader se. · kaam: K009, K010, K108
- **#440** 2026-12-15 · docs · 2 files — VM ne kheenche equation padhe (ocr2).
- **#441** 2026-12-15 · docs · 3 files — BIE ka apna model manzil; doubt-tutor; AI digest ke sujhaav.
- **#442** 2026-12-15 · naya BIE · 8 files — Astra review ki seekh: fail parts ok ke saath naam; game ke shabd jawab na chunein. · kaam: K095, K108, K110
- **#443** 2026-12-15 · naya BIE · 6 files — Line ke ant par kata shabd joda jahan kitaab poora chhape. · kaam: K009, K028
- **#444** 2026-12-15 · naya BIE · 4 files — Bina rule ki figures ki grid safed patti se. · kaam: K009
- **#445** 2026-12-15 · naya BIE · 6 files — Symbol ka chhota akshar, underline, bullet font sahi padha. · kaam: K009
- **#446** 2026-12-15 · naya BIE · 17 files — Screen par symbol ke chhote akshar chhote (A_y, v_av) aur alag bole. · kaam: K011, K076, K083, K087, K088, K089
- **#447** 2026-12-16 · naya BIE · 18 files — Kitaab ke bold shabd key terms; khake ke arth faults. · kaam: K009, K012, K016, K020, K022, K025
- **#448** 2026-12-16 · naya BIE · 8 files — OPSIN se chemical naam (khula IUPAC parser). · kaam: K018, K022, K039, K130
- **#449** 2026-12-16 · naya BIE · 7 files — Course VCD: film ka look naape har shabd kitna ubhrta hai. · kaam: K079, K084
- **#450** 2026-12-16 · naya BIE · 3 files — Screen ki aankh game ke shots bhi padhe. · kaam: K099
- **#451** 2026-12-16 · docs · 2 files — DL4CV: chhota vision model BIE ki tasveeron par (research).
- **#452** 2026-12-16 · naya BIE · 5 files — Ginti apne kaale card par; 3:1 se kam shabd film rokta. · kaam: K079, K084
- **#453** 2026-12-16 · naya BIE · 2 files — Game end card poori chaudai; button phone par.
- **#454** 2026-12-16 · naya BIE · 10 files — Kitaab: aakhri register, data bank index, Class 12 roka. · kaam: K019, K024, K111, K130
- **#455** 2026-12-17 · docs · 5 files — 17 Dec ke faisle: maturity levels, research register, player disha.
- **#456** 2026-12-17 · baaki · 3 files — b6c aur film A regression benchmark lock.
- **#457** 2026-12-17 · naya BIE · 6 files — Data bank: VM par private index copy. · kaam: K032, K033, K034, K035, K108, K111
- **#458** 2026-12-17 · docs · 5 files — Faisle 12-16, E8 card, PS II demo v2 research register mein.
- **#459** 2026-12-17 · naya BIE · 8 files — Lock films par educational mutation testing. · kaam: K039, K053, K054, K069, K085, K086
- **#460** 2026-12-17 · docs · 2 files — 17 Dec ke card: training scope, B8 suchi.
- **#461** 2026-12-17 · naya BIE · 3 files — Data bank training ke liye: collections, eligibility, evaluation mein leak nahi. · kaam: K111
- **#462** 2026-12-17 · docs · 2 files — Navin ki chaar independent review baatein research register mein.
- **#463** 2026-12-17 · naya BIE · 15 files — Data bank ke encrypted versioned backup Navin ki jagahon par. · kaam: K032, K033, K034, K035, K108, K112
- **#464** 2026-12-17 · docs · 3 files — 10:04 review: PS II, agla graphics, disaster recovery, research loop.
- **#465** 2026-12-17 · docs · 1 files — VM data bank index refresh.
- **#466** 2026-12-17 · docs · 1 files — Astra ke teesre review ke baad 12:15 faisle.
- **#467** 2026-12-17 · naya BIE · 8 files — Frozen-checker mutation test run 1 (unseen 5/24). · kaam: K116, K130
- **#468** 2026-12-17 · docs · 1 files — Encrypted backup merge; VM setup Navin ka intezaar.
- **#469** 2026-12-17 · naya BIE · 3 files — Astra batch 2 (4/30, false alarm 1/10). · kaam: K116
- **#470** 2026-12-17 · naya BIE · 4 files — Paani ke H+ kabhi ek saath nahi; k18 line 10.4 known issue. · kaam: K086, K114
- **#471** 2026-12-17 · naya BIE · 6 files — Vault verify: saaf states, dono taraf inventory, offline restore. · kaam: K108, K112
- **#472** 2026-12-17 · naya BIE · 5 files — Gyaan: daave data ke gyaan se jaanche, keyword se aage. · kaam: K086, K130
- **#473** 2026-12-17 · naya BIE · 6 files — Vault restore: meta.json poora jaancha. · kaam: K112
- **#474** 2026-12-17 · naya BIE · 3 files — Batch 3 ke baad science checks: polarity, pH, ganit. · kaam: K086
- **#475** 2026-12-17 · docs · 3 files — Batch 3 pehla naap, 17:26 faisle.
- **#476** 2026-12-17 · naya BIE · 8 files — Vault page release poora (CSP, fingerprint) asli offline browser mein jaancha. · kaam: K112, K130
- **#477** 2026-12-17 · naya BIE · 8 files — Daave record: supported/contradicted/unverified; Batch 4 frozen. · kaam: K086, K116, K117
- **#478** 2026-12-17 · docs · 1 files — 474-477 merge, vault CSP, Andar items.
- **#479** 2026-12-18 · naya BIE · 3 files — Vault verify sirf remote ka commit padhe; fail closed. · kaam: K112
- **#480** 2026-12-18 · docs · 2 files — Batch 4 pehla naap; vault read-back.
- **#481** 2026-12-18 · naya BIE · 3 files — Claim recall sample annotator ke liye. · kaam: K117
- **#482** 2026-12-18 · docs · 1 files — 479, 481 merge.
- **#483** 2026-12-18 · naya BIE · 4 files — Claim recall: one-to-one matching; naya held-out sample. · kaam: K117
- **#484** 2026-12-18 · docs · 1 files — SUCHI: har course kahan hai.
- **#485** 2026-12-18 · naya BIE · 6 files — Recall scorer arth padhe, sirf noun nahi. · kaam: K117
- **#486** 2026-12-18 · naya BIE · 8 files — Teen-tareeka experiment run 1: harness aur B. · kaam: K045, K046, K052, K117
- **#487** 2026-12-18 · docs · 2 files — Teen-tareeka run 1 (A, C naape).
- **#488** 2026-12-18 · naya BIE · 4 files — Daave: run 1 ki chaar galti; B ne tooti script line pakdi. · kaam: K052, K117
- **#489** 2026-12-18 · docs · 5 files — 18 Dec faisle (course poora, S-17).
- **#490** 2026-12-18 · naya BIE · 6 files — S-17 code mein: sach line se bachcha galat kya samajh sakta. · kaam: K020, K038, K040
- **#491** 2026-12-18 · naya BIE · 5 files — Held-out se pehle teeno tareeke aur scorer freeze. · kaam: K117
- **#492** 2026-12-18 · naya BIE · 2 files — S-12 guard: line jagah se pehchaani; nayi line sirf naam wali line ki jagah. · kaam: K032, K033, K034, K035
- **#493** 2026-12-18 · docs · 4 files — Writer surakshit (S-18), S-15 ek baar chhoot.
- **#494** 2026-12-18 · docs · 1 files — fx13 pass.
- **#495** 2026-12-18 · docs · 3 files — S-18 Navin ke arth par; Astra kaam se hata.
- **#496** 2026-12-18 · naya BIE · 4 files — Daave production tagging se bahar. · kaam: K045
- **#497** 2026-12-18 · naya BIE · 4 files — Writer ka material heading-heading (cost experiment B). · kaam: K032, K033, K034, K035, K039, K108
- **#498** 2026-12-18 · naya BIE · 2 files — Writer ke turns ka log bina shabdon ke. · kaam: K032, K033, K034, K035
- **#499** 2026-12-18 · docs · 2 files — 18 Dec ka lakshya; writer cost experiment.
- **#500** 2026-12-19 · docs · 2 files — 11.7.1 par blind verdict aur memory test.
- **#501** 2026-12-19 · naya BIE · 3 files — Sikhaye chat ki patli copy blind test ke liye. · kaam: K032, K033, K034, K035, K108
- **#502** 2026-12-19 · naya BIE · 4 files — Game ki aankh apni cheezon par (chhupi, kati, khaali). · kaam: K099
- **#503** 2026-12-19 · docs · 2 files — Patli copy, lakshya naapa, research 3.
- **#504** 2026-12-19 · docs · 2 files — Blind test 2 par abhi verdict nahi.
- **#505** 2026-12-19 · docs · 2 files — Blind test 2: Navin ne aaj ka writer chuna.
- **#506** 2026-12-19 · baaki · 1 files — Writer yaadein: 11.7.1 par Navin ke do blind verdict.
- **#507** 2026-12-19 · naya BIE · 2 files — Fresh script job naye session se. · kaam: K032, K033, K034, K035
- **#508** 2026-12-19 · naya BIE · 2 files — Game stage: pehli play aankh review se alag. · kaam: K100
- **#509** 2026-12-19 · naya BIE · 5 files — Film aur game steps ka turn log. · kaam: K032, K033, K034, K035, K053, K054
- **#510** 2026-12-19 · baaki · 3 files — Blind test 2 record sudhaar.
- **#511** 2026-12-19 · baaki · 3 files — Blind test 3: naye session wala writer chuna.
- **#512** 2026-12-19 · naya BIE · 4 files — Film place step apne session mein chal sake. · kaam: K032, K033, K034, K035, K053, K054
- **#513** 2026-12-19 · baaki · 2 files — Naya writer 11.4, 11.8 par (57 M vs 129 M).
- **#514** 2026-12-19 · naya BIE · 2 files — Turn log: maker ne kya dhoondha, file tukdon mein. · kaam: K032, K033, K034, K035
- **#515** 2026-12-19 · docs · 2 files — Naya writer; fresh place step reject.
- **#516** 2026-12-19 · docs · 2 files — 11.4, 11.8 ke bahari review; Chapter 12 par option 2.
- **#517** 2026-12-19 · baaki · 1 files — Writer yaadein: bahari reviewers ki science galtiyan.
- **#518** 2026-12-19 · naya BIE · 5 files — Writer check: baad ki heading ke shabd kitaab ke text se. · kaam: K032, K033, K034, K035, K038, K039
- **#519** 2026-12-20 · naya BIE · 3 files — Script jobs: fixes (science check, line guard) aur lean. · kaam: K032, K033, K034, K035, K108
- **#520** 2026-12-19 · docs · 3 files — Chapter 12 par saaf writer test; option 3.
- **#521** 2026-12-20 · naya BIE · 5 files — Kitaab science ke khilaaf chhape (FAD+) to S-14 tarah poochho. · kaam: K016, K038, K040
- **#522** 2026-12-20 · docs · 4 files — Chaar heading writer test; naya writer production mein.
- **#523** 2026-12-20 · naya BIE · 10 files — Ch 11-12 ke saare bahari review BIE ke checks aur teacher brief mein. · kaam: K016, K032, K033, K034, K035, K038
- **#524** 2026-12-20 · naya BIE · 3 files — Film pehle Codex se poochhe kya bana sakta hai. · kaam: K053, K054, K069
- **#525** 2026-12-20 · naya BIE · 2 files — Closing sawaal doosre chapter ki duniya na maange. · kaam: K054, K055, K056, K057, K058, K059
- **#526** 2026-12-20 · naya BIE · 2 files — Check figure ke nishaan aur jude naam ko bola maane (false flag). · kaam: K038, K040
- **#527** 2026-12-20 · docs · 2 files — 20 Dec ke order ke kadam 1-3.
- **#528** 2026-12-21 · naya BIE · 5 files — BIE ki salah Navin ke tay form ke khilaaf nahi (A4, C2, B3). · kaam: K038, K040
- **#529** 2026-12-21 · docs · 2 files — 21 Dec ka lakshya, saara kaam teen track mein.
- **#530** 2026-12-21 · docs · 2 files — Ek raasta (pass namune pehle); 12.6 end-to-end naapa.
- **#531** 2026-12-21 · naya BIE · 12 files — 12.6 seekh: Hinglish sahi padhe, kisi bhi tasveer par shabd, istemal record. · kaam: K032, K033, K034, K035, K054, K055
- **#532** 2026-12-21 · naya BIE · 4 files — Apostrophe quote nahi; istemal har run ke steps dikhaye. · kaam: K054, K055, K056, K057, K058, K059
- **#533** 2026-12-21 · docs · 4 files — 12.6 ki saat films se istemal register; pakdo-to-theek-karo naapa.
- **#534** 2026-12-21 · naya BIE · 14 files — Todna-jodna har chapter: chhaya ka hisaab, structure se molecule. · kaam: K045, K046, K048, K053, K054, K055
- **#535** 2026-12-21 · naya BIE · 5 files — VM par Java: OPSIN wahan bhi naam padhe. · kaam: K018, K108
- **#536** 2026-12-21 · naya BIE · 2 files — 12.2 films se aam niyam: counter card, word parts, said-only hisaab. · kaam: K054, K055, K056, K057, K058, K059
- **#537** 2026-12-21 · docs · 2 files — 12.2 unseen-heading test naapa.
- **#538** 2026-12-21 · naya BIE · 2 files — Render: har nayi shot par aur har second tasveer decode. · kaam: K080
- **#539** 2026-12-21 · naya BIE · 2 files — Har film chhaya ke molecule rakhe, form do baar likha jaye tab bhi. · kaam: K054, K055, K056, K057, K058, K059
- **#540** 2026-12-22 · docs · 5 files — Kaam register v2 repo mein (KAAM_REGISTER.md aur uska data).
- **#541** 2026-12-22 · docs · 4 files — Register ka kadam 0.3 sudhara: VM Claude ka sign-in abhi chal raha hai, script/game jobs ruki nahi.

### Band PR (merge nahi hue)

- **#1** R04: capture coverage/cache fixes; 6498-test regression; render still blocked — Codex daur ka R04 (capture/cache fix, render ruka); merge nahi hua.
- **#15** fix(comp): harden Chromium cold-start recovery — Chromium cold-start fix: band, kyunki isne protected canonical COMP source badla tha.
- **#39** Gold sample: Tissues Video 1 (reference lesson, video and game) — Tissues Video 1 gold sample: Claude ka haath se bana reference (demo); merge nahi.
- **#75** Task 046 Part B: the 18 blocks, the composer, the placeholder voice and the benchmark render — Task 046 Part B (18 blocks, composer): Navin ne reject kiya ('dur dur tak benchmark nahi').
- **#76** Task 046 one-shot quality test: Route 1 Blender studio recipe, Route 2 AI still + BIE code, LOOK-01 (draft, do not merge) — Task 046 one-shot quality test: draft, merge ke liye nahi tha.
- **#116** Toolbox lane: pin six for psychopy.data (python-dateutil 4.0.0 no longer brings it) — Toolbox six pin: wahi badlav PR #114 mein aa gaya, isliye band.
- **#150** F-10: the render-process test reads a reaped child's /proc stat without a race — F-10 fix: PR #149 se main par aa chuka tha, isliye band.
- **#163** Claude engine workflow: BIE engineering tasks from @claude issues (Console credit) — Anthropic Console credit wala Claude engine workflow: Navin ne band karwaya ('Band kar do'); Anthropic key kabhi nahi.
- **#231** Bridge follows B3: no second ending after an open last line — Bridge B3: PR #232 ne jagah li.
- **#251** Dub: a label joined by Hinglish words is said in the language — Dub label fix: PR #252 mein N8/N6/N5 ke saath gaya.
- **#265** Scene planner, book of ways, D8 one picture per place, inset X1 (review tasks A2-A4) — Scene planner (A2-A4): PR #270 ne jagah li.
- **#305** Deep read: Geography II 3 and Biology 9 khakas — Geography II 3 + Biology 9 khake: PR #306 ne jagah li (incident STATUS mein).
- **#354** Every screen, kadam 3: the tall page measured, its names made big enough — Har screen kadam 3: Navin ne screen ka kaam rokwaya (9 Dec 15:52), branch bachi hai.

## Kitaab ke item: ginti

| Kism | Biology | Chemistry | Course | Geography | Physics | Research |
|---|---|---|---|---|---|---|
| Padhai ki khoj (reading finding) | 65 | 28 |  | 65 | 53 |  |
| Anumaanit galti aur uska check | 168 | 97 |  | 192 | 143 |  |
| Auzaar aur BIE haal | 88 | 53 |  | 103 | 77 |  |
| Nayi line kism | 173 | 152 |  | 184 | 176 |  |
| Chapter ka idea | 66 | 42 |  | 89 | 55 |  |
| Writer ke liye section item (jaal, galti, shart...) | 118 | 89 |  | 127 | 107 |  |
| Golden-film idea (TAIYAARI) | 270 | 299 |  | 303 | 315 |  |
| 'Kitaab galat hai' daava, dobara jaancha (JAANCH) | 76 | 47 |  | 108 | 76 |  |
| Course (SUCHI) |  |  | 30 |  |  |  |
| Research disha aur observation |  |  |  |  |  | 16 |

Har item ka haal aur jagah: `kaam_register/books.json.gz` (page ka 'Kitaab ke item' tab). Claude ki khaka padhai (4-16 Dec), BIE output nahi. Haal SAB.md (10-16 Dec), TAIYAARI (9 Dec) aur code se; kism code se andaaza (keyword), kuch galat ho sakti hain.

## Astra (GPT-6.3) ki har baat

| Kab | Kahan | Baat | BIE ne kya kiya | Haal |
|---|---|---|---|---|
| 15 Dec | BIE ka read-only review | Fail hisse 'ok' wale ke saath naam se dikhao; game ke shabd jawab na chunein. | PR #442: dono niyam code/skill mein. | Ho gaya (IMPLEMENTED) |
| 16 Dec | Lakshya Suchi review 1 | Lakshya Suchi = kya; ROADMAP = kis kram mein; saath mein Research and Experiment Register (hypothesis, baseline, method, result, fail ke kaaran, seema, naapa sudhaar, agla prayog). | Research register SEEKH_LOG mein (PR #455); har bada prayog wahan. | Ho gaya |
| 16 Dec | Lakshya Suchi review 2 | Success ka naap kamzor; 7 seedhi: Implemented se Production proven tak. | CLAUDE.md mein 7 maturity levels (PR #455, 17 Dec, Navin ki haan). | Ho gaya |
| 16 Dec | Lakshya Suchi review 3 | L3: AI review ko zero karna optimisation hai; padhai ki quality pehle. | Lakshya Suchi mein sujhaav ('quality pehle, AI review ke minute baad mein'). | Doc mein; Navin ne 23 sujhaav maane (PR #357 kaam) |
| 16 Dec | Lakshya Suchi review 4 | L5 Living Book apne aap mein poora product ho (bina film ke samajh aaye). | 12.6 ke notes BIE ne banaye (21 Dec); akele padhkar samajh aane ki jaanch nahi hui. | Baaki: Hissa 2 charan 4 |
| 16 Dec | Lakshya Suchi review 5 | Naye lakshya L11-L15 (gehri samajh, learning science, research, one button, khud sudharna). | Claude: 15 zyada; L11 asli seekh, L12 one button rakhe; L13/L15 'kaam ka tareeka'. Navin: sujhaav doc mein. | Doc mein |
| 16 Dec | Data bank | Rejected output + kaaran + sudhaar bhi rakho; collections; test data training se alag. | PR #457 (VM index), #461 (collections, eligibility, evaluation mein leak nahi), #463 (encrypted backup). | Ho gaya (IMPLEMENTED; VM setup Navin ka) |
| 16 Dec | Unseen Chapter Challenge | Har subject ka ek chapter pehle se band; poori production ka imtihaan. | bie/brain/band.py: Class 12 band (challenge run ke bina mana). Do Class 12 chapter PYQ runs mein dekhe ja chuke, unseen set se bahar. | Shuru nahi (Navin: kitaab aur course pehle); Hissa 2 charan 8 |
| 16 Dec | Speed | 4-5 kitaab roz = 1,200-1,500 page/din, ~1 minute ek page. | Naap: 12.6 ek heading ~5 ghante, ~133 M token (21 Dec). | Sabse door; Hissa 2 charan 3 |
| 16 Dec | Antim salah | Planning kam, saboot zyada; sabse badi uplabdhi: unseen chapter par benchmark jaisi film, game, Living Book, assessment BIE khud banaye. | Navin ka 21 Dec lakshya isi disha mein; 'har chapter par chalega' tabhi jab unseen heading ka number ho (21 Dec ka vaada). | Disha |
| 16 Dec | 8 innovations | Nakli bachche, har movement ka maksad, ek model kai jagah, kitaab se aage ki samajh (why-how chain), screen-science mel, counterexamples, kai visual tareekon ki tulna. | Pehle 5 BIE mein kisi roop mein hain; why-how chain script tak nahi pahunchti (Hissa 2, 2.10); counterexamples aur visual tulna naye. | Aadha |
| 17 Dec | PS II demo review | PS II demo ke 8 issue. | Demo v2 mein theek, science jaanchi (task #360); Navin ki 10:04 review mein PS II manzoor. | Ho gaya (demo) |
| 17 Dec | Teesra review (12:15 faisle) | Mutation testing, claims, vault, research loop. | ROADMAP PR #466 (Navin ke 12:15 faisle). | Record |
| 17 Dec | Mutation test batch 1-2 | Frozen checker ko chhupi galtiyon se jaancho. | PR #467 (unseen 5/24), #469 (batch 2: 4/30, false alarm 1/10). | Naapa; checks kamzor dikhe |
| 17 Dec | Vault coverage | Vault verify ki saaf states, dono taraf inventory, offline restore. | PR #471, #473 (meta.json), #476 (CSP, asli offline browser), #479 (sirf remote commit, fail closed). | Ho gaya |
| 17-18 Dec | Batch 3 aur 4 | Science checks ke naye test. | PR #474 (polarity, pH, ganit), #477 (daave supported/contradicted/unverified), #480 (Batch 4 naap). | Naapa |
| 18 Dec | Claim recall | Line coverage recall nahi hai. | PR #481 (sample), #483 (one-to-one, Astra ki annotations development mein), #485 (arth padhe, noun nahi). | Naapa |
| 18 Dec | S-12 line guard test | Guard ko todne ki koshish. | PR #492: line jagah se pehchaani, nayi line sirf naam wali jagah. | Ho gaya |
| 18 Dec 22:26 | Navin ka faisla | Astra kaam se hata; hard reviewer test park. | PR #495. | Tay |
| 19 Dec | Outside reviews | 11.4 aur 11.8 ki bahari review (science slips). | Writer yaadein PR #517; checks PR #523. | Ho gaya |
| 22 Dec | Living Book V2/V3 (ChatGPT) | Astra/ChatGPT ne apni Living Book banayi (why-how chain ke saath). | Navin ChatGPT se badlaav karwa rahe; Chapter 12 ka material aur poora BIE export diya (22 Dec). Register mein demo entry. | Bahar ka demo (BIE output nahi) |

## Artifacts (134)

O = BIE ka banaya · R = review page · B = blind test · D = Claude ka demo · P = plan/report · T = tool page.

| Tareekh | Kism | Naam | Kya tha, verdict |
|---|---|---|---|
| 2026-12-22 | T | [BIE ka kaam register](https://claude.ai/artifact/733sjuPPY6iWytTFp2WJvD) | Yeh register: har bana kaam aur aage ka har kadam (21-22 Dec, PR #540, #541). |
| 2026-12-21 | O | [Heading 12.6 films](https://claude.ai/artifact/ErSiHhdRGdPy67HvWED5hq) | 12.6 ki saat BIE films (w11a-g, 22 Dec, x5b2 script). Navin ka verdict abhi nahi. |
| 2026-12-21 | O | [BIE Living Book](https://claude.ai/artifact/4LXSuxsgtQL3noFNQYGCHp) | 12.6 ke Living Book notes, BIE ne banaye (21 Dec, 12.6 end to end). Verdict abhi nahi. |
| 2026-12-21 | O | [12.6 Amphibolic Pathway: the two-way railway](https://claude.ai/artifact/6gky1n7huBu4wQNBzWc5pW) | 12.6 ka khel (BIE, 21 Dec, 12.6 end to end). Verdict abhi nahi. |
| 2026-12-20 | B | [Heading 12.2 blind test](https://claude.ai/artifact/V4D4kpeM1AjMZLfoYuCJxj) | Chapter 12 writer test (19-20 Dec): purana vs naya-session writer, andhe naam. Navin ka faisla: naya writer production mein (PR #522). |
| 2026-12-20 | B | [Heading 12.4 blind test](https://claude.ai/artifact/NtW3usJR6pqvT7aRumj4hb) | Chapter 12 writer test (19-20 Dec): purana vs naya-session writer, andhe naam. Navin ka faisla: naya writer production mein (PR #522). |
| 2026-12-20 | B | [Heading 12.4.1 blind test](https://claude.ai/artifact/6DBFkrXqKKUroQ7AGPAXmK) | Chapter 12 writer test (19-20 Dec): purana vs naya-session writer, andhe naam. Navin ka faisla: naya writer production mein (PR #522). |
| 2026-12-20 | B | [Heading 12.7 blind test](https://claude.ai/artifact/S284UCrNmEnMwjaWwu9TRf) | Chapter 12 writer test (19-20 Dec): purana vs naya-session writer, andhe naam. Navin ka faisla: naya writer production mein (PR #522). |
| 2026-12-20 | B | [Heading 12.6 blind test](https://claude.ai/artifact/AeXhcrJNdnkzjfrR2HNE5q) | Chapter 12 writer test (19-20 Dec): purana vs naya-session writer, andhe naam. Navin ka faisla: naya writer production mein (PR #522). |
| 2026-12-20 | B | [Heading 12.3 blind test](https://claude.ai/artifact/QsgtPMSUMEWgLQX2wNkhGz) | Chapter 12 writer test (19-20 Dec): purana vs naya-session writer, andhe naam. Navin ka faisla: naya writer production mein (PR #522). |
| 2026-12-19 | B | [Heading 12.5 blind test](https://claude.ai/artifact/BWrRNMVaRTqRfu3mn93164) | Chapter 12 writer test (19-20 Dec): purana vs naya-session writer, andhe naam. Navin ka faisla: naya writer production mein (PR #522). |
| 2026-12-19 | B | [Heading 12.4.2 blind test](https://claude.ai/artifact/R9JHP9g4pKUQ32xZ4dXrzA) | Chapter 12 writer test (19-20 Dec): purana vs naya-session writer, andhe naam. Navin ka faisla: naya writer production mein (PR #522). |
| 2026-12-19 | B | [Heading 12.1 blind test](https://claude.ai/artifact/ThYquVvkKHv4EmjzuXext9) | Chapter 12 writer test (19-20 Dec): purana vs naya-session writer, andhe naam. Navin ka faisla: naya writer production mein (PR #522). |
| 2026-12-17 | D | [PS II ke andar](https://claude.ai/artifact/HLwtnj9LK3iqsWGxV7Gho9) | Claude ka demo: PS II ke andar jao v2 (17 Dec); Astra ke 8 issue theek. Navin ki 10:04 review mein PS II ki manzoori. |
| 2026-12-17 | D | [Andar jao](https://claude.ai/artifact/7U93oKsUDZaxsCtchtiUxQ) | Claude ka demo: aam 'andar jao' engine (leaf→thylakoid→PS II; discharge tube→H atom), 17 Dec. |
| 2026-12-19 | B | [Heading 11.8 blind test](https://claude.ai/artifact/CCC97qbffypy5uMkDH3zo3) | Naya-session writer 11.4/11.8 par (19 Dec, 57 M vs 129 M token) + bahari review. |
| 2026-12-19 | B | [Heading 11.4 blind test](https://claude.ai/artifact/4bDSza7nP9GMfrqjip2u4K) | Naya-session writer 11.4/11.8 par (19 Dec, 57 M vs 129 M token) + bahari review. |
| 2026-12-19 | B | [Heading 11.7.1 blind test 3](https://claude.ai/artifact/GK3fjUNCCD9pRhzigHVeVe) | Blind test 3: naya-session writer chuna gaya (Y), ek heading par (19 Dec). |
| 2026-12-19 | B | [Heading 11.7.1 blind test 2](https://claude.ai/artifact/4awy7reVhYUQ9Y9nw2fwL5) | Blind test 2: Navin ne aaj ka writer chuna (19 Dec; record PR #505, #510). |
| 2026-12-18 | B | [Heading 11.7.1 blind test](https://claude.ai/artifact/5aYmtHWAriyvMdJFSEmNdd) | Blind test 1: sikhaya chat vs patli copy, 11.7.1 (18-19 Dec, NIYAM S-18). |
| 2026-12-17 | T | [BIE vault ki chaabi](https://claude.ai/artifact/PLFB2eA8JCpV4H5ytuRAtX) | Vault page: Navin ki chaabi se backup kholna/jaanchna, offline (17 Dec, PR #463, #471, #476). |
| 2026-12-16 | P | [BIE Lakshya Suchi](https://claude.ai/artifact/SSVvM6qusq3UUAgi9cTq5A) | Lakshya Suchi: 12 lakshya, naap, 23 sujhaav (16 Dec, Astra review ke baad). |
| 2026-12-15 | D | [Doubt beech film](https://claude.ai/artifact/7uMRZVqrSJBzpotHYyPPU5) | Claude ka demo: film ke beech doubt-tutor (15 Dec, PR #441 ki disha). |
| 2026-12-14 | O | [11.8 The C₄ Pathway: one CO₂, caught twice](https://claude.ai/artifact/SsaBmA4Hud5yvhAsQqfy7o) | 11.8 ka khel kh6 (BIE), Navin ke sudhaar ke baad: PASS aur lock (14 Dec, PR #433). |
| 2026-12-14 | R | [11.8 naya player (jaanch)](https://claude.ai/artifact/EkCzWph9cRxX4uR9RPadz8) | 11.8 khel ka jaanch page (naya player, 14 Dec). |
| 2026-12-14 | O | [The C₄ Pathway: two cells, one CO₂](https://claude.ai/artifact/D23fKqVzHGqruAJCySTviK) | 11.8 ka khel kh5 (BIE, 14 Dec); Navin ka sudhaar aaya (PR #428). |
| 2026-12-14 | O | [Calvin cycle (poora jod)](https://claude.ai/artifact/VW5ZuhjBWD51Z2whF9mc43) | 11.7.2 khel, poora jod (BIE, 14 Dec, kh4 ke baad). |
| 2026-12-13 | O | [Calvin cycle (bolkar)](https://claude.ai/artifact/LkEN5PkBhPZks4NrP4bnwM) | 11.7.2 khel: munh se bolte shabd (13 Dec, PR #423/#425). |
| 2026-12-13 | D | [Calvin: 1+3 dono](https://claude.ai/artifact/6af5ygUARuyQ4AkwfSsm4u) | 11.7.2 khel ke shabd dikhane ke tareeke (naam-patti, rang ka gola, chingaari, 1+3): Navin ke chunne ke liye (13 Dec). |
| 2026-12-13 | D | [Calvin: 3 chingaari](https://claude.ai/artifact/Mxg1fAdne1osNFKXi2DXS1) | 11.7.2 khel ke shabd dikhane ke tareeke (naam-patti, rang ka gola, chingaari, 1+3): Navin ke chunne ke liye (13 Dec). |
| 2026-12-13 | D | [Calvin: 2 rang ka gola](https://claude.ai/artifact/3E4irpjm6bPYCxVouhAjav) | 11.7.2 khel ke shabd dikhane ke tareeke (naam-patti, rang ka gola, chingaari, 1+3): Navin ke chunne ke liye (13 Dec). |
| 2026-12-13 | D | [Calvin: 1 naam-patti](https://claude.ai/artifact/JyoT3JWMZ67hEzEAFtDeQA) | 11.7.2 khel ke shabd dikhane ke tareeke (naam-patti, rang ka gola, chingaari, 1+3): Navin ke chunne ke liye (13 Dec). |
| 2026-12-13 | O | [Calvin cycle (bulbula)](https://claude.ai/artifact/5YdSPJv8R2cvXuN69DbYyc) | 11.7.2 khel do roop mein (bulbula / card): Navin ke chunne ke liye (13 Dec). |
| 2026-12-13 | O | [Calvin cycle (card wala)](https://claude.ai/artifact/PTdWPJvq1xDZBrDBsa2xhZ) | 11.7.2 khel do roop mein (bulbula / card): Navin ke chunne ke liye (13 Dec). |
| 2026-12-13 | O | [11.6 ka naya khel](https://claude.ai/artifact/4PgYqS2H2hPdgsQWWXFUWT) | 11.6 ka khel kh3 (BIE, 13 Dec). |
| 2026-12-13 | O | [Calvin cycle ka khel](https://claude.ai/artifact/BaizKWwRFLayBkpoB9ib6h) | 11.7.2 ka pehla BIE khel kh2 (13 Dec). |
| 2026-12-13 | B | [Khel A](https://claude.ai/artifact/J3mG3hQUHAfsUYqhzo2LM4) | 11.6 khel ka blind A/B: BIE (kh1) vs Claude ka demo (13 Dec); seekh PR #421. |
| 2026-12-13 | B | [Khel B](https://claude.ai/artifact/CPpYSfJZrwtpYVbHLuePZf) | 11.6 khel ka blind A/B: BIE (kh1) vs Claude ka demo (13 Dec); seekh PR #421. |
| 2026-12-12 | D | [Thylakoid ki factory v2](https://claude.ai/artifact/J3Vv7iAsM2n4RDqu7gfVV3) | Claude ka game demo v2 (11.6): Navin ka verdict 'Pehle game, phir kitabein' (12 Dec). |
| 2026-12-12 | D | [Thylakoid ki factory](https://claude.ai/artifact/A33PAtvAn5ztCTmMyaWh92) | Claude ka game demo v1 (11.6), 12 Dec. |
| 2026-12-12 | D | [Revision ke khel](https://claude.ai/artifact/5TdsxkWzDx1RKHxyLbLmpp) | Claude ka demo: chhe vishayon ke revision khel (12 Dec). |
| 2026-12-11 | R | [Panna pehle aur ab](https://claude.ai/artifact/CjfkUotGBqcQDnpqMJkpYE) | Kitaab ka page: BIE padhai pehle aur ab (11 Dec, books part 1-3). |
| 2026-12-09 | R | [Kitaabon ki Taiyaari](https://claude.ai/artifact/Y9xV9k6eErWaNSd1obSr44) | TAIYAARI: 1,187 golden-film ideas mein se film line kya dikha sakti hai (9 Dec). |
| 2026-12-08 | R | [11.6.3b Line Parakh](https://claude.ai/artifact/8edPAmXrp2TppPdAWNfuHK) | 11.6.3b (job k7) ki line-by-line parakh (8 Dec). |
| 2026-12-08 | R | [BIE ki aankh](https://claude.ai/artifact/1jJRi4nL6fZ19Q7mToWfnU) | BIE ki aankh (aankh.py) ka page: tasveer ke naksha (8 Dec, kadam 2). |
| 2026-12-07 | P | [BIE: bina review ki film ka plan](https://claude.ai/artifact/DwHyKe1LswuqgGqJPsvHb1) | Bina AI review ki film ka plan (padav 5, 7 Dec). |
| 2026-12-07 | P | [BIE film ka safar: 5 se 7 December](https://claude.ai/artifact/JBoD3nm5CV6ivthecBZUHa) | Film ka safar 5-7 Dec (padav 3-4). |
| 2026-12-06 | O | [Chhaya 11.7.2](https://claude.ai/artifact/5UkWdM8HMZF1ab47i4HWdb) | 11.7.2 ki chhaya aur kaccha storyboard (BIE, jobs ch1/ch2, 6 Dec). |
| 2026-12-05 | B | [Andhi tag jaanch 11.6.3c](https://claude.ai/artifact/Atjzb55GrnNe13icvWoZnE) | Blind tag test (tg1/tg2): writer ke tags vs golden film (5 Dec). |
| 2026-12-05 | B | [Andhi tag jaanch 11.6.3a](https://claude.ai/artifact/XYGB5LzMnP5tULYwhJUwy4) | Blind tag test (tg1/tg2): writer ke tags vs golden film (5 Dec). |
| 2026-12-05 | R | [Sawaal-suchi draft 1](https://claude.ai/artifact/FbhkD6YF9ktaAhKCu89Mzd) | Sawaal-suchi (chhaya ke sawaal) draft 1 (5 Dec). |
| 2026-12-05 | R | [Chapter 11 dohri jaanch](https://claude.ai/artifact/KAcyCR98SKrmrzALPCspft) | Chapter 11 review ki classes ki dobara jaanch (5 Dec). |
| 2026-12-05 | R | [Kitaab galti jaanch](https://claude.ai/artifact/FK9X2w9iMApswWsAtr1bne) | JAANCH: 307 'kitaab galat' daave dobara jaanche (5 Dec). |
| 2026-12-04 | R | [Naye vishay, nayi lines](https://claude.ai/artifact/8eyW5K5YtZaaVTpcm7YfkJ) | Chaar Class 11 kitaabon ki nayi line kismein (4 Dec). |
| 2026-12-04 | R | [Chapter 11 sudhaar](https://claude.ai/artifact/2JyJYr31xnuP2nsbyLMfoX) | fx1-fx3 pehle/baad: Navin ne pass kiya (4-5 Dec, PR #300). |
| 2026-12-04 | R | [Chapter 11 script jaanch](https://claude.ai/artifact/5WmjSQyFFTwyuAJmq4heKH) | Chapter 11 script ka 10th pass review (4 Dec). |
| 2026-12-04 | R | [Galti ki jaatiyan](https://claude.ai/artifact/Hh5rWmGhHc1Vk2BPRE548s) | Padav 1: galti ki jaatiyan aur checks (4 Dec). |
| 2026-12-04 | P | [BIE factory ka design v2](https://claude.ai/artifact/2oh2hiti3kgZaHXiz8uADd) | Design v2 (4 Dec); Navin ki haan 13:28. |
| 2026-12-03 | P | [BIE: galti ho hi na — sirf faisle + saanche ka design](https://claude.ai/artifact/8hQb1xPCe8nWhiZ6sNad9z) | Sirf faisle + saanche ka design (3 Dec). |
| 2026-12-02 | R | [11.6.3a Film Ki Raaye](https://claude.ai/artifact/RYZayoNbGdRwirEM7FWWHw) | Golden 11.6.3a film par raaye (2 Dec); golden bana (PR #279). |
| 2026-12-01 | P | [BIE: poora review aur aage ka plan](https://claude.ai/artifact/XQHBqNn68yn5qA2R4UiN9v) | 1 Dec ka poora review aur plan (PR #263). |
| 2026-12-01 | P | [11.6.3 film: itihaas, 66 niyam aur tools](https://claude.ai/artifact/TFcXAXW9jfnx6Xshrm11kZ) | 11.6.3 film ka itihaas, 66 niyam, tools (1 Dec). |
| 2026-12-01 | R | [11.6.3 Film Jaanch](https://claude.ai/artifact/MhwPJJHBMUUuJUNoWwj7Fz) | 11.6.3 film ki line-by-line jaanch (p4 / poori film), 26 Nov-1 Dec. |
| 2026-11-23 | P | [BIE film: final niyam aur kaam ki suchi](https://claude.ai/artifact/VHUcz11pxZUuayrFF9iEEx) | Film ke final niyam aur kaam ki suchi (23 Nov). |
| 2026-11-24 | R | [BIE Film Niyam](https://claude.ai/artifact/6dHbinrYa16s4CH8Gs1s8G) | Film niyamon ka checkbox form (24 Nov); Navin ne niyam tay kiye (28-29 Nov). |
| 2026-11-28 | R | [Film Niyam Baaki](https://claude.ai/artifact/HYJgZDeRuAG6vTFfnqXwJQ) | Baaki film niyam ka form (28 Nov). |
| 2026-11-28 | R | [Opening aur 11.1 Script](https://claude.ai/artifact/TNNUSASRmovjwffLpCjPBt) | Chapter job k1: opening aur 11.1 ki script (28 Nov). |
| 2026-11-27 | R | [11.7.2 Calvin Script](https://claude.ai/artifact/P7ALbgumnaiAicFf2gdnJH) | 11.7.2 ki c3 script (27 Nov). |
| 2026-11-27 | R | [11.7.2 Benchmark Sudhaar](https://claude.ai/artifact/N7HNiVCT9VBL7UE6kn3Ctt) | c3 ka sudhaar c6: golden benchmark lock (27 Nov, PR #230). |
| 2026-11-27 | R | [11.6.2 Namuna Sudhaar](https://claude.ai/artifact/53qwU7XZkC8gUwYRxyyoUu) | 11.6.2 namuna sudhaar (27 Nov). |
| 2026-11-27 | R | [11.6.2 Film Jaanch](https://claude.ai/artifact/A7SW8LipQkkDKwgLPpdsoi) | 11.6.2 film (f3) ki jaanch (27 Nov). |
| 2026-11-27 | B | [11.7.2 c3 vs c5](https://claude.ai/artifact/MPDdNqf5eGATxDNx5LRqrA) | c3 vs c5: Navin ne packet hatwaya (27 Nov, PR #229). |
| 2026-11-27 | R | [11.7.2 Packet Test](https://claude.ai/artifact/DumvfNdP4ukDA1CV7TrPjV) | Packet ke saath 11.7.2 rewrite test (27 Nov). |
| 2026-11-26 | R | [11.6.3 Film Jaanch](https://claude.ai/artifact/Sm3HF2ffpDSjNmeK92uETx) | 11.6.3 film ki line-by-line jaanch (p4 / poori film), 26 Nov-1 Dec. |
| 2026-11-26 | B | [Khaali Claude 11.6.3](https://claude.ai/artifact/Q8HyW5hPYb7qJhS3yesm1j) | Naya Claude BIE ke script stage se 11.6.3 (26 Nov blind test). |
| 2026-11-26 | R | [11.6.2 Claude Script](https://claude.ai/artifact/4PEnjyWbrb1LT7WMkJC5JY) | Claude script 11.6.2 (26 Nov). |
| 2026-11-26 | R | [BIE s12 Scripts](https://claude.ai/artifact/DoYtdgkCv3u3AUuCouCLBb) | Job s12 ki scripts (26 Nov). |
| 2026-11-26 | R | [11.6.3 BIE aur Namuna](https://claude.ai/artifact/NRnLEvGBvimFm67ZmR9Yyz) | BIE s8 vs Claude ki pass c2-c3, 22 baatein (26 Nov). |
| 2026-11-25 | R | [11.6.3 Teen Scripts](https://claude.ai/artifact/YFPErnUUz8yRTRhXFd9ivQ) | 11.6.3 ki teen scripts (s7, 25 Nov). |
| 2026-11-20 | P | [Q14 film: teacher ki narration script](https://claude.ai/artifact/KEr66G5okSU85hxNDYPoTQ) | Q14 film ki teacher narration script (20 Nov). |
| 2026-11-20 | P | [Photo se 3D: product plan](https://claude.ai/artifact/STWm9wcE2nSDsXbrRhjigQ) | Photo se 3D: product plan (20 Nov). |
| 2026-11-18 | P | [Kaam ki Kitaab: Film-pehle Course Studio](https://claude.ai/artifact/HJa9XbXggyokbeTnvfjj4e) | Film-pehle course studio ki kaam ki kitaab (18 Nov). |
| 2026-11-18 | D | [Monsoon Living Book](https://claude.ai/artifact/CaWNqffQojNVmvb2z6MooP) | Claude ka Monsoon demo (film, Living Book, Lab game), 18 Nov. |
| 2026-11-18 | D | [Monsoon Lab](https://claude.ai/artifact/NgQbesK9etPQUq61hJLW21) | Claude ka Monsoon demo (film, Living Book, Lab game), 18 Nov. |
| 2026-11-18 | D | [Monsoon Living Lesson](https://claude.ai/artifact/U24Fjze3ZwD2SN55fwWuw9) | Claude ka Monsoon demo (film, Living Book, Lab game), 18 Nov. |
| 2026-11-18 | D | [Bharat ka Monsoon](https://claude.ai/artifact/1xKEBF1cpewp9ZcJdgHJSc) | Claude ka Monsoon demo (film, Living Book, Lab game), 18 Nov. |
| 2026-11-05 | R | [P1G Money v5](https://claude.ai/artifact/FLK6Nd7iF856J1UERffcPA) | Money v5 dabba-niyam se (5 Nov); Navin ke faisle PR #153. |
| 2026-11-05 | R | [Economy ka Shabdkosh](https://claude.ai/artifact/7ZmwmZfMJTFLvf1sn9JFUp) | Economy dikhane ka shabdkosh (5 Nov). |
| 2026-11-04 | R | [P1F Decision Money v4](https://claude.ai/artifact/WFQoPjcxZURK6QmYg5pfsr) | Money v4 decision test: Navin ne nahi maana (overlap), dabba-niyam aaya (PR #149). |
| 2026-11-02 | R | [Money v8 addendum review](https://claude.ai/artifact/8w7CzUmtrhCT37Dbmd6Gf2) | Addendum proof review (Money v2/v4/v6/v8, 2 Nov); Navin ka verdict 3 Nov (D3). |
| 2026-11-02 | R | [Money v6 addendum review](https://claude.ai/artifact/W1L5BdpMd8s6mr1Fy6BC3Y) | Addendum proof review (Money v2/v4/v6/v8, 2 Nov); Navin ka verdict 3 Nov (D3). |
| 2026-11-02 | R | [Money v4 addendum review](https://claude.ai/artifact/BnLzPUKorH637Xz89scd5L) | Addendum proof review (Money v2/v4/v6/v8, 2 Nov); Navin ka verdict 3 Nov (D3). |
| 2026-11-02 | R | [Money v2 addendum review](https://claude.ai/artifact/DJ2o8FQ3scc8cvZQUmsyUD) | Addendum proof review (Money v2/v4/v6/v8, 2 Nov); Navin ka verdict 3 Nov (D3). |
| 2026-11-02 | R | [Money addendum proof](https://claude.ai/artifact/RUvtVCBnoT1xopYC9AB4ys) | Addendum proof review (Money v2/v4/v6/v8, 2 Nov); Navin ka verdict 3 Nov (D3). |
| 2026-11-01 | R | [3. Money · review](https://claude.ai/artifact/QvptX3A2sX7yfJAbFfdPd3) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-11-01 | R | [3. Money · review](https://claude.ai/artifact/8poHZvLFJPDH5N8QBLLyZJ) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-11-01 | R | [v4 · dikhane ki list](https://claude.ai/artifact/XNQPrwHivAB8P31anF5h25) | Part D1: video ki dikhane ki suchi (31 Oct-1 Nov). |
| 2026-11-01 | R | [v2 · dikhane ki list](https://claude.ai/artifact/5ReBUgQe9JoqY4fGxD2MJ2) | Part D1: video ki dikhane ki suchi (31 Oct-1 Nov). |
| 2026-10-31 | R | [Money v2 · Part D1 review](https://claude.ai/artifact/8RydQKDAMEiUs9QcWKLyVz) | Part D1 review (31 Oct). |
| 2026-10-31 | R | [Money v4 · dikhane ki list](https://claude.ai/artifact/VaQyWk1p5FCW12KViBFVvh) | Part D1: video ki dikhane ki suchi (31 Oct-1 Nov). |
| 2026-10-31 | R | [Money v2 · dikhane ki list](https://claude.ai/artifact/YC2udE5NWwxdAXCJNu76Ji) | Part D1: video ki dikhane ki suchi (31 Oct-1 Nov). |
| 2026-10-31 | R | [Money v4 · Part D1 review](https://claude.ai/artifact/Wu3Tq1ug433BXLqWq3ibGN) | Part D1 review (31 Oct). |
| 2026-10-30 | P | [v4: kitaab ka text aur narration (Money, pages 4–5)](https://claude.ai/artifact/9HuE8rheoKLTj4pz9VwSLD) | Money v4: kitaab ka text aur narration (30 Oct). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/L2YsEQVFcSdp3gdi64H9AC) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/2qL4HiMavGFrfZUTvhrJKs) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · lines → videos](https://claude.ai/artifact/F7cAuxHY5Ase7RZRxoae2B) | Money chapter: kitaab ki lines kis video mein (coverage, 30 Oct). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/9RrJaF5yD6ijwgN1SQ5pND) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/KCoX2T3mTcnmKe1qqdPb64) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/WY74TpRfL8DAeUZYvLuswN) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/EDqC6PEvr2xbBCQg9YvRaf) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/2Ge9AKk7L1D99aAeg7dM34) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/5MBRMpKDSnXLG81kTZoFQa) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/KSYzUZj6kpBLoW9NzYzjhq) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/MheWV9jqHz6tRgz7SKMtE8) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/Bakv5cb1dgYbpReM1qmsz5) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/1raPudxjxveV26vaoxFT57) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/MxE8yYRicaGsqLbWQLqb5Z) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/Je2Hajf6XMg2VE3KLibn6X) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-29 | R | [3. Money · review](https://claude.ai/artifact/3tskGQDrjmbHrPf3Ui6hSi) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/WcctRSzADgH6ZxYNntuypz) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/G137yV6FHT4a2CpFupY3b9) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-30 | R | [3. Money · review](https://claude.ai/artifact/VQKjL5nLhdXXFeFqENcWCe) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-29 | R | [Money v1: kitaab ka kaunsa text padhaya gaya](https://claude.ai/artifact/XRDVXNFDrpBunWYpya23PM) | Money v1 ne kitaab ka kaunsa text padhaya (29 Oct, work B). |
| 2026-10-28 | P | [BIE: aage ka plan (29 Oct – 31 Dec 2026)](https://claude.ai/artifact/GCRzz8CiwKLDq7jp2Wqds7) | 29 Oct-31 Dec ka plan. |
| 2026-10-28 | R | [3. Money · review](https://claude.ai/artifact/UVqeuVEtVKW3dmMfUKJqKS) | Money chapter ke ek video ka review page (tools/task046c_page.py se, 28 Oct-1 Nov); poora chapter 18 video, Navin ka verdict 30 Oct (PR #110-#111). |
| 2026-10-26 | P | [Reference videos — level cards (Task 046)](https://claude.ai/artifact/NGLnHZCzDPRAZpJZ7wkzW3) | Reference videos ke level cards (Task 046, 26 Oct). |
| 2026-10-26 | R | [One-Shot Look Test](https://claude.ai/artifact/Pb4ZpvK7xEmpSnQvCqc5JY) | One-shot look test (26 Oct, Route 1/2). |
| 2026-10-26 | R | [v3 Benchmark Render](https://claude.ai/artifact/EpuS9Pmx8z8nJ7UDRTMsiK) | Part B benchmark render: Navin ne reject kiya ('dur dur tak benchmark nahi'). |
| 2026-10-25 | R | [BIE Auzaar-ghar](https://claude.ai/artifact/HXVpwnCuACXodWNcLhQstG) | Toolbox (auzaar-ghar) ka page (25 Oct). |
| 2026-10-24 | P | [BIE ka padhane ka system: videos se seekh](https://claude.ai/artifact/3zfGBKRmCXSgdr5hL1FSKK) | Teacher videos se seekh (24 Oct). |
| 2026-10-21 | P | [BIE: abhi kahan hai aur aage ka raasta](https://claude.ai/artifact/F1RQxaTVQ55rGRfrPzaHjR) | 21 Oct: BIE kahan hai aur raasta. |
| 2026-10-20 | D | [Meristem Mission](https://claude.ai/artifact/AcTKB189xhPSJ2kTkNSQ8s) | Claude ka demo: Tissues video 1 ka game (20 Oct). |
| 2026-10-19 | P | [BIE Vision Spec](https://claude.ai/artifact/WHs2q3BaoBpBBwrN8MQa56) | Vision spec (19 Oct). |
| 2026-10-19 | P | [BIE Technical Audit — Oct 2026](https://claude.ai/artifact/RbN5zeikriU3egxYp8f1ra) | Technical audit (19 Oct). |

Verdict, card, blind test aur Astra ke 413 hisse (STATUS, SEEKH_LOG, ROADMAP, NIYAM se): `kaam_register/data.json.gz` (`faisle.ver`).

## Purana BIE: har package aur folder

| Package / folder | Section | Files | Lines | Brain/tools bulate | 21 Dec se chala | Faisla | Aage |
|---|---|---|---|---|---|---|---|
| `bie` | bie package root | 1 | 2 | 0 | 0 |  |  |
| `bie/animation_intelligence` | ANI animation | 67 | 2677 | 0 | 0 | Extend: excessive-motion, competing-motion, sync checks. | Film player studio_player.html apna animation karta hai; ANI checks jude nahi. |
| `bie/audio` | AUDIO Section 14 | 105 | 11767 | 0 | 0 | Extend: voice providers, clone voice, word timestamps. | Film ki awaaz ab studio voice (espeak/Hindi engines, autodub #184) se; Section 14 ki canonical pipeline CI mein. |
| `bie/bie_core` | INFRA core | 1 | 309 | 0 | 0 | INFRA ke saath. | INFRA ke saath. |
| `bie/compiler` | COMP Remotion compiler | 131 | 13330 | 5 | 0 | Extend: brain blocks compile, asli video render. | Film ab HTML player + frame-by-frame MP4 (tools/film_render.py, #381); Remotion raasta Money (Oct) tak chala. |
| `bie/director` | DIR director | 71 | 9630 | 0 | 0 | Template director replace (brain); pacing_qa, repetition_detection, script_coherence_qa checks ke roop mein. | Film director ab VM Claude film stage + chhaya_film code. Purane checks ka jod nahi hua. |
| `bie/document_intelligence` | BI kitaab padhna | 92 | 3073 | 2 | 0 | Use: text runtime pehli aankh; OCR modules jaanch ke liye (045). | Kitaab padhna ab bie/brain/reading.py (10-16 Dec) karta hai; yeh runtime 11-stage pipeline mein. Charan 5. |
| `bie/evaluation` | EVAL Section 17 | 137 | 9778 | 15 | 0 | Extend: locked chapters aur verdicts benchmark bane. | Passed outputs tests/fixtures/passed_outputs mein; EVAL se jod nahi. |
| `bie/game_engine` | GAME Section 15 | 191 | 6165 | 1 | 0 | 049 mein faisla: Section 15 extend, brain game designer director. | Khel ab bie/brain/khel* (#414-#435); Section 15 engine jud nahi. Charan 5. |
| `bie/infrastructure` | INFRA (Section 1-3 ki neev) | 74 | 3136 | 0 | 0 | Use + extend: brain ke records aur namune artifact store mein lineage ke saath (Task 051). | Abhi brain ise nahi bulata; VM jobs files likhti hain. Charan 5: wire ya retire; data bank (#457, #461) apni JSON index par chalta hai. |
| `bie/knowledge_intelligence` | KI gyaan | 81 | 596 | 1 | 0 | 045 mein replace aur retire; checks (ki_coverage_qa, orphans, definition_consistency) chapter map par. | Brain Section 1 samajh hai; candidates.py retired (test rokta hai). |
| `bie/math_intelligence` | MATH | 54 | 795 | 1 | 0 | Extend: unit aur number checks. | Number engine ab bie/brain/ank.py (10 Dec); yeh 11-stage pipeline mein. Charan 5. |
| `bie/misconception_intelligence` | PED misconception | 6 | 86 | 0 | 0 | PED ke saath. | Galatfahmi ab bie/brain/galatfahmi.json + sach.py (S-17). |
| `bie/model_gateway` | MODEL gateway | 47 | 3008 | 12 | 12 | Extend live/ ko ek gateway; purane routers wire ya retire (044, 052). | Live runs ab VM par Claude/Codex CLI se; gateway ka live/ Gemini aur blind test mein chala (Oct). Charan 5 mein faisla. |
| `bie/notation_intelligence` | MATH notation | 5 | 72 | 0 | 0 | MATH ke saath. | MATH ke saath. |
| `bie/pedagogy` | PED padhai | 59 | 1454 | 1 | 0 | Planner retired; QA (objective_coverage, cognitive_load, prerequisite_coverage, duration) Section 2 checks. | Aaj ka writer Claude skill + script_writer_check; in QA ka production mein chalna naapa nahi. |
| `bie/prerequisite_intelligence` | PR prerequisites | 29 | 623 | 1 | 0 | Producer retired; graph checks (find_cycle, teaching_order, transitive_reduction) map par. | Book-level graph baad mein. |
| `bie/productization` | 11-stage pipeline | 26 | 6275 | 0 | 0 | Replace: soch wale stages brain se; persistence rakhna (051). | Brain VM jobs alag raaste se; pipeline CI mein chalti hai. |
| `bie/qa` | QA Section 16 | 279 | 23897 | 3 | 0 | Extend: brain checks Section 16 suites bulayein; naye files mana (sealed). | Film/script checks brain mein apne; Section 16 CI gate chalta hai, brain outputs par nahi. |
| `bie/readiness_intelligence` | PED readiness | 4 | 60 | 0 | 0 | PED ke saath. | Koi use nahi mila. |
| `bie/reasoning` | RE tark | 119 | 3612 | 1 | 0 | 045 mein extend: graph_cycles, chronology_reasoning. | Map checks mein; why-how chain (2.10) ka kaam yahan se jud sakta hai. |
| `bie/scene_ir` | DSL Scene IR | 79 | 2923 | 1 | 0 | 046 ke shuru mein faisla; VideoSpec ek profile, Task 036 producer retire. | Film ab studio_film form (bie.studio-film) par; Scene IR film raaste mein nahi. |
| `bie/section16` | QA Section 16 glue | 3 | 272 | 0 | 0 | QA ke saath. | QA ke saath. |
| `bie/toolbox` | Auzaar-ghar (Task 046a) | 32 | 5043 | 15 | 0 | Toolbox lane (CI). | film_bridge (#359) se blocks film mein aa sakte; 13 khaka gaps isi se. |
| `bie/video_compiler` | COMP shim | 1 | 2 | 0 | 0 | COMP ke saath. | Khaali shim. |
| `bie/visual_intelligence` | VIS visual | 83 | 4294 | 0 | 0 | Extend: collision, label placement, readable size, contrast checks brain layouts par. | Placement ab bie/brain/jagah.py (placement engine, #412) aur aankh.py; purane VIS checks jude nahi. |
| `apps/android` | Android app (Sep, PR #2, #10-#12) | 33 | — | 0 | — | Codex daur ki Android neev: PDF chun kar job, haal, nateeja. | Abhi istemal nahi; Navin tablet par artifact pages dekhte hain. One-button (Task 051) mein faisla. |
| `apps/api` | HTTP API (PR #8, #9) | 5 | — | 0 | — | PDF jaanch service aur jobs. | 11-stage pipeline ke saath; production mein nahi. |
| `apps/operator` | Section 18 operator app (PR #20) | 41 | — | 0 | — | Local service, producers, previews, governance views. | TARAZU: one-button software mein extend (051). |
| `apps/web` | Section 18 web UI | 11 | — | 0 | — | Operator ka web UI. | Operator ke saath. |
| `app` | app/bie compatibility | 2 | — | 0 | — | Sirf purane import ke liye. | Rakho; koi naya kaam nahi. |
| `scripts` | CI aur canonical scripts | 144 | — | 0 | — | integrated_check.py (poora gate), source_evolution.py (037C), audio/comp/game benchmarks, assembly. | CI chalata hai; naye kaam tools/ mein. |
| `deployment/codex-vm` | VM setup (Oct-Dec) | 8 | — | 0 | — | bie-setup, bie-claude-setup, bie-vault-setup, bie-voice-upload, poll service/timer. | Production VM isi se chalta hai (security-sensitive). |
| `.github/workflows` | CI workflows (36) | 36 | — | 0 | — | Har producer/section ki CI; heavy gates (post-dir, qa-section16, section18); toolbox, task046c render, p1-one-button, task038 live AI. | Chalte hain; film lane (#400) ke niyam CLAUDE.md mein. |
| `.claude/skills` | VM writer skills | 19 | — | 0 | — | bie-script-writer, bie-scene-planner, bie-khel-maker: VM Claude inhi se kaam karta hai. | Production mein (script, film, game jobs). |
| `tests` | Tests (1,990 files) | 1990 | — | 0 | — | Brain, tools, purane sections ke tests; tests/fixtures/passed_outputs mein pass hue namune (k18, b6c, film A, kh6, 11.7.2 c6...). | Har PR par; passed outputs dobara jaanche jaate. |
| `docs` | Docs (3,566 files) | 3566 | — | 0 | — | roadmap (STATUS, ROADMAP, NIYAM, SEEKH_LOG, TARAZU, KAAM_REGISTER), vision (VISION_SPEC, AGREEMENT, khaka), bie (MASTER_SPEC, ARCHITECTURE), evidence. | Har kaam ke saath update. |
| `historical` | Saboot: historical (8,862) | 8862 | — | 0 | — | Codex daur ke runs aur sealed records; byte-byte sach (037C). | Kabhi nahi badlega. |
| `validation` | Saboot: validation (4,320) | 4320 | — | 0 | — | Purane sections ke validation outputs. | Kabhi nahi badlega. |
| `batches` | Saboot: batches (2,469) | 2469 | — | 0 | — | Section 15-18 ke batch ZIPs aur records. | Kabhi nahi badlega. |
| `backups` | Saboot: backups (611) | 627 | — | 0 | — | Purane before-images. | Kabhi nahi badlega. |
| `lineage` | Saboot: lineage (495) | 495 | — | 0 | — | Source lineage records. | Kabhi nahi badlega. |
| `metadata` | Saboot: metadata (184) | 184 | — | 0 | — | Adoption ledgers. | Kabhi nahi badlega. |
| `manifests` | Saboot: manifests (39) | 39 | — | 0 | — | Sealed manifests. | Kabhi nahi badlega. |
| `fixtures` | Fixtures (177) | 177 | — | 0 | — | Purane tests ke fixtures. | Tests ke saath. |
| `examples` | Examples (90) | 90 | — | 0 | — | Purane sections ke udaharan. | Rakho. |
| `tasks` | Task records (106) | 106 | — | 0 | — | Codex daur ke task files. | Itihaas. |
| `hardening` | Hardening (34) | 34 | — | 0 | — | Section 16-18 hardening records. | Itihaas. |
| `schemas` | Schemas (27) | 27 | — | 0 | — | Purane JSON schemas. | Use jahan pipeline chale. |
| `evidence` | Evidence (17) | 17 | — | 0 | — | Saboot files. | Kabhi nahi badlega. |
| `.integration` | Integration payloads (12) | 12 | — | 0 | — | apply-post-dir-integration-payload workflow ke liye. | CI. |
| `task_registry` | Task registry (8) | 8 | — | 0 | — | continuation.json (itihaas). | Itihaas; asli haal STATUS. |
| `source_artifacts` | Source artifacts (8) | 8 | — | 0 | — | Purane source ZIP records. | Itihaas. |
| `governance` | Governance (7) | 7 | — | 0 | — | Purane governance records. | Itihaas. |
| `history` | History (3) | 3 | — | 0 | — | Itihaas notes. | Itihaas. |
| `benchmarks` | Benchmarks (2) | 2 | — | 0 | — | Purane benchmark records. | Itihaas. |
