# BIE ka kaam register (Hissa 1 aur Hissa 2)

Banaya 2026-12-27 (Navin, 21 December 2026, 22:06: "ek list nikalo ab tak ke kaam mein ... phir ek list aisi hi bnao minute se minute work ki"; 22 December, 07:22 aur card: "Register par kaam karo pooora focus hoke"). Page: artifact "BIE ka kaam register". Poora data (har function, check, PR): `kaam_register/data.json.gz`; likhe hue kaam: `kaam_register/kaam.json`, `kaam_register/aage.json`.

Har naya kaam shuru karne se pehle yahan dekho: bana hai? chala? kahan judega? (Hissa 2, kadam 0.2: register har PR par taaza.)

## Poorapan

- bie/brain ki Python files kisi kaam mein: 136/136; tools: 168/168; purane packages: 1777/1777.
- Functions: 9263 (bie/brain 2872); 21 December se recorded VM runs (46) mein chale: 951. Code check messages: 1093.
- NIYAM ke 115 rows mein 103 ka code-ghar likha; baaki 12 verdict rows (mana ki gayi cheezein, demo, BIE output) par 'code-ghar nahi' aur unka demo ya seekh ka ghar likha.
- Samay-rekha: 602 PRs (602 merge hue, 0 khule), 305 SEEKH_LOG entries.
- bie/brain files jinka koi function 21 Dec se recorded run mein nahi chala (87): ank.py, assets.py, band.py, bola_dikha.py, canvas.py, canvas_director.py, cards.py, coder.py, common.py, content_types.py, cost.py, coverage.py, dikhana.py, director.py, engines.py, explanations.py, fake.py, fake_codex.py, film_review.py, formats.py, game.py, game_build.py, game_levels.py, game_runtime.py, ganit.py, gold/money_v2/__init__.py, gold/money_v2/builder.py, gold/money_v2/script_data.py, goli.py, graph_data.py, hinglish.py, khel.py, khel_jod.py, khel_world.py, lesson.py, level.py, look.py, manch.py, molecule_badlaav.py, naksha.py, naye_shabd.py, notes.py, notes_pages.py, notes_render.py, pages.py, part_bend.py, prerequisites.py, pyq_bio.py, pyq_chem.py, pyq_math.py, pyq_models.py, reading.py, regression.py, rulebook.py, runner.py, saancha/__init__.py, saancha/amino.py, saancha/kadi.py, saanche.py, samay.py, shabd.py, shots.py, show_director.py, show_writers.py, soul.py, studio_dub.py, studio_game.py, studio_pyq.py, studio_student.py, taiyaari.py, understanding.py, vastu.py, video/box_rules.py, video/boxes.py, video/econ_graph.py, video/models3d.py, video/narration.py, video/render.py, video/saanche.py, video/screen_text.py, video/shown_said.py, video/showplan.py, video/text_audit.py, video/timing.py, video/world.py, visual.py, visual_thinking.py. Faisla: Hissa 2, charan 5.
- 12.2 aur 12.6 ki 13 filmon ki galtiyan kind ke hisaab se: molecule naam nahi liya (F-0a) 171; screen der tak ruki (A5) 66; kahan se aaya nahi dikha (E4) 64; bina bole chala (E8) 62; shabd ek doosre par / teer shabd par 40; anya 38; chalti cheez label ke neeche chhupi 30; screen ke shabd: koi table nahi (unshown) 24; bahut molecule ek saath 23; shabd zameen se kam alag (contrast) 19; phone khada: line toot-ti 17; move ki cheez kit se bahar 16; picture line ke level ki nahi 16; baaki unshown 14; MP4 khaali stretch 13; ginti: counter nahi (unshown) 12; bade shabd zyada 8; shots ki ginti / use sentence 6; raasta pin par khatam nahi (E1) 5; line kehti hai part, kuch nahi hila (K1) 3.
- bie/brain + tools ke 4061 functions: janm PR 4061, aakhri badlaav PR 4061, kaun bulata 4061 (dunder chhode; bulane wale naam se, sirf wahi file jo module ka naam leti hai).
- PR bahi: 602/602 merged PR ki Hinglish line; 13 band PR ka kaaran.
- Kitaab ke item alag-alag: Anumaanit galti aur uska check 600, Auzaar aur BIE haal 321, Nayi line kism 685, Chapter ka idea 252, Padhai ki khoj (reading finding) 211, Writer ke liye section item (jaal, galti, shart...) 441, Golden-film idea (TAIYAARI) 1187, 'Kitaab galat hai' daava, dobara jaancha (JAANCH) 307, Course (SUCHI) 30, Research disha aur observation 16 (poori suchi `kaam_register/books.json.gz`).
- Artifacts: 140/140 ki kism aur kaam likha; verdict/card/blind/Astra hisse: 481; Astra ki baatein: 21.
- Purana BIE: 26 packages aur 30 baaki folder, har ek ka faisla aur aage.
- Hissa 2: 123/123 kadam ke chhote kadam (516); 123/123 kadam ke 'kaise use, kaise call, kab call, kya hoga'.
- Har file ek line mein: 304/304 bie/brain + tools files ki Hinglish line; 161 kisi VM kaam mein pahunchti hain (import se). Functions jinka return code mein likha: 4061/4061.
- Baatein (chat ke likhe record, memory, docs, Astra): 478 (AADHA 178, NAHI 75, BIE 48, KHULA 46, TAY 96, DEMO 16, ROKA 19); demos 41; libraries/models/programs/data 222 (BIE 72, AADHA 92, NAHI 49, KHULA 1, ROKA 8); niyam har jagah se 914.
- Har function ki Hinglish line: 4061/4061 (bie/brain + tools; andar ke 245 chhote sahayak bhi, har ek ka code padh kar). Kaun bulata, import aur object ki class tak pakka (brain, tools, toolbox, model_gateway): code 4211, sirf test 102, Python/framework 97, koi nahi (saabit) 105, kul 4515; object ke method jinka bulana class tak saabit 140, naam se milte par saabit nahi 52, getattr se (data ke naam par) 17.
- Recorded VM runs (46) mein sach mein chali bie/brain + tools files: 68 (file ka 'VM kaam' pahunch import se, 'sach mein chali' runs se).
- Hissa 2 ke chhote kadam jinka apna 'kaise, kab' likha: 516/516; kism ke hisaab se: done 9, pr 18, code 326, vm 43, test 27, regression 2, page 22, navin 27, docs 9, research 28, retire 5.
- Chat: Navin ki 22 December ki chat PDF (1,507 panne, T0–T3114) poori padhi gayi, 71 hisson mein; 23 December ko uske 2,196 notes-items ek-ek register se milaye (1,915 pehle se, 236 sirf jaankari, 45 naye). Usse milti baatein 'Baatein' mein (src "chat cNNN TNNNN"). Chat ke notes private hain, repo mein nahi.
- Ab bhi andaaze par (saaf): 52 methods ka bulana sirf naam se mila (object list ya argument se aaya, class code se tay nahi), isliye 'koi nahi (saabit)' mein gine; getattr wale 17 (showplan op_*) plan ke data par chalte hain; 'VM kaam' pahunch import graph se, aur 'sach mein chali' sirf 46 recorded runs (21 December se) se.

## Poorapan jaanch (code se, har build par)

Har suchi ka har khaana aur har khuli cheez ka aage ka ghar code ginta hai; sab 0 hon tabhi register 'poora' (Navin, 23 December 2026).

- lakshya: hissa jiska zaroori kadam namune (R2) ya production (R5) mein nahi: **0**
- doosri suchiyan: khaali khaana (faisle, purana BIE, libraries, saare niyam, NIYAM, files): **0**
- faisle: tareekh nahi mili: **0**
- files: Hissa 2 mein naam jo repo mein nahi (aur 'naya' nahi likha): **0**
- files: Hissa 1 mein naam jo repo mein nahi: **0**
- kaam: khaali khaana: **0**
- kaam: aage ka kadam (ya 'sirf istemal') nahi: **0**
- aage: khaali khaana: **0**
- aage: chhote kadam bina apne kaise/kab: **0**
- hawale: kadam id jo Hissa 2 mein nahi (har suchi se): **0**
- hawale: mile hue kadam par seedha (naya ghar likha nahi): **0**
- raasta 2: kadam jiski jagah nahi: **0**
- aage: kram mein nahi (na mila): **0**
- lakshya: budget ke kadam jo kram mein nahi: **0**
- aage: raasta (phase) ka naam do baar: **0**
- aage: kadam apni nirbharta se pehle (kram ulta): **0**
- aage: chhote kadam bina samay: **0**
- aage: chhote kadam 2 ghante se bade (Claude ka kaam): **0**
- aage: ek hi chhota kadam 3+ kadamon mein (saancha): **0**
- functions: Hinglish line nahi: **0**
- functions: 'kya deta' nahi: **0**
- functions: 'kaun bulata' nahi dekha: **0**
- baatein (nahi/aadhi/khuli) bina aage ke kadam: **0**
- demos (aadha/sirf demo) bina aage ke kadam: **0**
- demos: khaali khaana: **0**
- libraries (BIE/aadhi) bina licence: **0**
- niyam (baatein mein) niyam-suchi mein nahi: **0**
- heading ka haal: hissa bina haal (heading_haal.py): **0**
- kitaab ke item: khaali haal ya jagah: **0**

## Heading ka haal: Physics Class 11 Ch 2 (keph102), NEET/JEE

Claude har heading ka agla kadam shuru karne se pehle yeh table dekhta hai (Navin, 25 Dec 2026, 19:07). BANA = bana; AADHA = adhoora ya verdict baaki; NAHI = shuru nahi; FAIL = Navin ne pass nahi kiya.

| Hissa | 2.1 | 2.2 | 2.3 | 2.4 |
|---|---|---|---|---|
| Script | BANA: 5 FOUNDER ACCEPTED: ph3f (Navin, 25 Dec 10:23: '2.1 ki sudhari b passed') | BANA: ph4; Navin 25 Dec 22:08: 'script to sabhi paas kar di thi maine'; science lines ph22-b (haan 27 Dec 10:30), naye shabd ph25-a (S-21) | BANA: ph6a Y chuna (Navin 25 Dec 10:23), sudhaar ph6f; Navin 22:08: sab script pass | BANA: ph5; Navin 25 Dec 22:08: sab script pass; science lines ph22-c (haan 27 Dec 10:30), naye shabd ph25-d (ek 'g ka wahi maan lo' baaki) |
| Script ke khaane (hisaab, model ke hisse, agar, pehle ki baat, galatfahmi, exam) | AADHA: Claude ka namuna (demo) 25 Dec, page VewsZthW…; Navin ka verdict baaki; phir BIE ka writer | NAHI: 2.1 ke namune ke verdict ke baad | NAHI | NAHI |
| Heading ka model (Physics: gati) | AADHA: BIE ne khud likha, job ph15 (26 Dec): 15 cheezein, 68 number, 15 drishya, code ki jaanch 0 galti, Claude ke model se 6/6 mel; film line mein PR #588 se (merge); naye niyam (jagah ke naam sthir, chhote shabd) ke saath dobara, job ph19-saancha-21-sthir (26 Dec): 14 mein se 10 drishya mein station, pul, kisaan apni jagah; purane model ke tathya jode (69 mein se 69), PR #596 (merge); Navin ka verdict baaki | AADHA: BIE ne khud likha, job ph14 (26 Dec): 9 cheezein, 83 number, 8 drishya, 0 galti, Claude ke model se 9/9 mel; film mein PR #588 merge ke baad | NAHI: 2.3 ka gati model nahi | AADHA: gati_namune/keph102_2_4.json Claude ka; BIE ka nahi |
| Chhaya (har line par kya dikhe, daave) | BANA: ph7 (215 lines, 6 film hisse, daave saath) | BANA: ph10: 266 lines, 7 film hisse, 0 galti | BANA: ph11: 372 lines, 10 film hisse, 0 galti | BANA: ph12: 460 lines, 12 film hisse, 0 galti |
| Film | AADHA: pehla namuna FAIL (Navin 25 Dec 19:15); photo-look manch (PH-3): k6 demo 26 Dec 00:55; film line mein PR #585, pul aur sadak PR #586; d-e ki jhalak BIE code se (bina aawaz) 26 Dec 02:10; VM film ph13d (2.1d, BIE ki, needs_fix) Navin ko 26 Dec 04:20, uski seekh PR #586 aur #588 (merge); ph16 (d) Navin ko 08:35; BIE ke apne model se chhe hisse a-f (ph18a-f, 26 Dec, sab needs_fix, Navin ko nahi bheje), unki seekh PR #590 aur #591 (merge); tay form ka prayog 2.1d par (k1a, k1b: pehli galtiyan 19 aur 21, kasauti fail); agla: naye model ke saath chhe hisse dobara | AADHA: saat hisse a-g VM par BIE ke apne model se (jobs ph19a-g, 26 Dec, sab needs_fix, sab PR #590 se pehle ke code par); tay form ka prayog 2.2b par (k2a, k2b: 18 aur 25, kasauti fail); cheezon ke card ke saath 2.2b dobara (job ph20-a, 27 Dec): 18 galti se 11, kasauti 9 thodi si chhooti, needs_fix; uski seekh PR #599 mein; 2.2b phir se (job ph21-a, 27 Dec): 4 galti, kasauti 9 pehli baar puri; 2.2e (job ph21-b): 63, kasauti 12 chhooti, wajah PR #602 mein; 2.2e aur 2.2c dobara (jobs ph23-a, ph23-b), kasauti chhooti; 2.2d (ph24-a): 28, kasauti 6; 2.2f (ph24-b): 12, kasauti 8, VM par ruki; 27 Dec 14:00 se poori filmein band (Navin ka lock) | NAHI | NAHI |
| Game (khel) | NAHI: film ke baad | NAHI: ek hisse ka Claude ka namuna (27 Dec), verdict baaki | NAHI | NAHI |
| Living Book notes | NAHI: film ke baad | NAHI: ek hisse ka Claude ka namuna, English aur Hinglish (27 Dec), verdict baaki | NAHI | NAHI |
| Tutor (level 1-2) | NAHI: film, game, notes ke baad | NAHI | NAHI | NAHI |
| Exam pattern aur question bank | AADHA: khaane ke namune mein 'exam ki baatein'; question bank nahi | NAHI | NAHI | NAHI |
| Doosri bhashayein | NAHI: film ke baad | NAHI | NAHI | NAHI |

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
- **Aage ka kadam (Hissa 2):** → 3.6
- **Code (3 files):** `bie/brain/runner.py` (411 lines, chale 0/16, tests 10); `bie/brain/common.py` (50 lines, chale 0/7, tests 2); `bie/brain/__init__.py` (8 lines, chale 0/0, tests 123)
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
- **Aage ka kadam (Hissa 2):** → 4.7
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
- **Aage ka kadam (Hissa 2):** → 3.1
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
- **Aage ka kadam (Hissa 2):** → 3.5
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
- **Aage ka kadam (Hissa 2):** → L.23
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → 3.2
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
- **Aage ka kadam (Hissa 2):** → 5.4, 2.6
- **Code (1 files):** `bie/brain/engines.py` (218 lines, chale 0/6, tests 1)
- **PRs (2):** #45, #53

### 02 Kitaab padhna

#### K009 · Page reader (reading.py)

- **Maksad:** L1 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-10-22 → 2026-12-24
- **Kyon laaya:** AI se pehle kitaab ko code se padhna, taaki PDF ki text-layer ki galtiyan (tooti ⁺, ₂, √, ½, tables) script tak na pahunchen (Navin, 21 Nov: "book ko dekh bhi sake"; card: "Mukabla nahi, BIE banao").
- **Kya karta:** Har page layout ke saath: columns aur bands, ruled tables cell dar cell, tasveer mein chhape shabd (OCR), roots, fractions, charges, chhote akshar, sideways text, underline, bullet font ke chinh, printer ke kate shabd, degree, nuclides, bold shabd.
- **Kahan use hua:** Chapter 11 aur 12 ke chapter map runs (r1, VM ocr1/ocr2); kitabon ki 94 files (62 khaka chapters) par naapa: poppler se mel 85.6% → 90.2%; text-layer mein na mile 4,597 shabd mein 63.8% pakde. 24 Dec: Physics keph102 mein 2.4 (table ke cell jaisa padha) aur SUMMARY (underline ke chinh) chhoot rahe the; ab chhooti heading pakadti hai, 5 → 7 hisse (ph1c), kebo111 aur kebo112 waise hi.
- **Darja (saboot):** 2 INTEGRATED (understand/naksha stage se pehle). Film/tags runs mein nahi (wahan zaroorat nahi).
- **Haal:** Hai, ~2,500 lines. Chhooti heading ka sudhaar PR #561, main par (24 Dec). Tests 1 file (badi).
- **BIE mein kahan, kab, kaise:** bie/brain/reading.py · pages.py aur understanding isse bulate hain; VM par vm_studio naksha banate waqt.
- **Kya deta:** Page blocks: text, table, figure ke shabd, ganit, bold, location (p0003-b0007).
- **Aage:** Har nayi kitaab ka pehla kadam; Physics/Chemistry/Geography (tables, ganit, naksha). Unseen Chapter Challenge ka pehla stage.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (2 files):** `bie/brain/reading.py` (2515 lines, chale 0/96, tests 1); `bie/brain/pages.py` (130 lines, chale 0/6, tests 9)
- **PRs (19):** #41, #189, #386, #389, #375, #379, #395, #401, #402, #403, #406, #445, #437, #438, #439, #443, #444, #447, #561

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
- **Aage ka kadam (Hissa 2):** → 7.1, 7.2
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
- **Aage ka kadam (Hissa 2):** → 7.1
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → 7.1, 2.8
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
- **Aage ka kadam (Hissa 2):** → 7.2
- **Code (1 files):** `bie/brain/hisaab.py` (352 lines, chale 2/13, tests 1)
- **PRs (2):** #376, #378

#### K016 · Naam register (naam.py) — R6

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-10 → 2026-12-21
- **Kyon laaya:** Galat spelling (jo awaaz bhi galat bolegi), badle naam, ek cheez ke do naam (SAB R6, 67 andaaza).
- **Kya karta:** Misprints, badle hue jagah/mantralay ke naam, synonyms, confused terms; 90 text-layer misprints.
- **Kahan use hua:** Script self-check; 12.5 ke 'Fructose1' jaise jhoothe flag PR #526 mein theek.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/naam.py · kitab_jaanch.by_code.
- **Kya deta:** Galat naam aur sahi roop.
- **Aage:** Har subject ki script; voice ke uchharan ke saath jodna.
- **Aage ka kadam (Hissa 2):** → A.2
- **Code (1 files):** `bie/brain/naam.py` (338 lines, chale 7/11, tests 1)
- **PRs (7):** #378, #405, #414, #434, #447, #521, #523

#### K017 · Jeevon ke vaigyanik naam (jeev.py) — R6 taxonomy

- **Maksad:** L1 · **Darja:** 1 IMPLEMENTED · chala (21 Dec se) · **Tareekh:** 2026-12-11 → 2026-12-11
- **Kyon laaya:** Kitaab ke italic binomial GBIF Backbone se: purane naam (Rana tigrina), galat case (11 Dec).
- **Kya karta:** 95 naam GBIF (CC BY 4.0) se milata hai; screen par italic.
- **Kahan use hua:** 94 files ke naam; script self-check.
- **Darja (saboot):** 1 IMPLEMENTED (data ke saath); script stage mein judaa.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/jeev.py, jeev_naam.json.
- **Kya deta:** Sahi binomial.
- **Aage:** Biology ke har chapter (Ch 1–4 khaas).
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (1 files):** `bie/brain/jeev.py` (96 lines, chale 6/7, tests 1)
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
- **Aage ka kadam (Hissa 2):** → 7.2, 4.2
- **Code (1 files):** `bie/brain/rasayan.py` (297 lines, chale 10/19, tests 2)
- **PRs (2):** #448, #535

#### K019 · Purane facts (taaza.py) — R4

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-10 → 2026-12-16
- **Kyon laaya:** Kitaab jo 'aaj' ki tarah kehti hai par badal gaya (38 ATP, Kyoto, coastline 7,517 km) (SAB R4, 24 andaaza).
- **Kya karta:** 15+ dated facts, source aur tareekh ke saath; India coastline: Survey of India 11,098.81 km (2024).
- **Kahan use hua:** Script self-check.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/taaza.py · kitab_jaanch.
- **Kya deta:** Purana fact, naya fact, source.
- **Aage:** Geography aur Economics mein sabse zyada.
- **Aage ka kadam (Hissa 2):** → 7.3, 7.4
- **Code (1 files):** `bie/brain/taaza.py` (122 lines, chale 1/2, tests 1)
- **PRs (3):** #378, #434, #454

#### K020 · Facts, claims, qualifiers, history, misconceptions (tathya.py) — R5 R7 R10 R11 R12 R16 R18

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-11 → 2026-12-18
- **Kyon laaya:** Kitaab ki woh baatein jinpar writer ko dhyaan chahiye, source ke saath (SAB: 600 andaaze mein kai kinds).
- **Kya karta:** 63+ entries: sourced facts, cross-chapter claims, 'hamesha/sab' qualifiers, history, sensitive words, misconceptions (R18: osmotic_not_water, photon ka 'mass').
- **Kahan use hua:** Script self-check; S-17 (osmotic) job fx12.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/tathya.py · kitab_jaanch.
- **Kya deta:** Dhyaan-suchi har heading ke liye.
- **Aage:** Har nayi kitaab mein badhegi; notes ke 'common galti' panne.
- **Aage ka kadam (Hissa 2):** → 2.5 (2.12 ismein mila)
- **NIYAM:** S-17
- **Code (1 files):** `bie/brain/tathya.py` (368 lines, chale 2/3, tests 1)
- **PRs (4):** #405, #434, #447, #490

#### K021 · Chapter apne aap se (mel.py) — R8 R9

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-11 → 2026-12-15
- **Kyon laaya:** 2023 ke NCERT cuts ne hawale tod diye ('From Table 9.1'); Summary aur exercises ke shabd jo body nahi sikhati (SAB R8, R9).
- **Kya karta:** Kate/naye number wale items ke hawale, Summary vs body, exercises ke technical shabd, 'Unit 12'/'Chapter 8' asli suchi se.
- **Kahan use hua:** Script self-check; 94 files.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/mel.py · kitab_jaanch.
- **Kya deta:** Tute hawale, chhoote shabd.
- **Aage:** Har chapter.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (1 files):** `bie/brain/mel.py` (781 lines, chale 26/35, tests 1)
- **PRs (2):** #405, #434

#### K022 · Kitaab ki jaanch writer tak (kitab_jaanch.py)

- **Maksad:** L1, L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-10 → 2026-12-16
- **Kyon laaya:** Claude ki poori kitaab padhai (62 khaka) ki galtiyan aur code ki findings, script likhne se pehle writer ko (Navin, 10 Dec: "kuchh miss mat karna"; S-13, S-14).
- **Kya karta:** Har heading ke liye: JAANCH.md ke book errors, sab registers (ank, hisaab, naam, taaza, tathya, mel, rasayan), bold shabd.
- **Kahan use hua:** Har script job ka jaanch.json; khaka ki 121 galtiyan: code 13 → 112 pakadta hai.
- **Darja (saboot):** 2 INTEGRATED (script stage).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/kitab_jaanch.py · vm_claude script stage, script_writer_check.
- **Kya deta:** jaanch.json (dhyaan-suchi).
- **Aage:** Har chapter. Naya subject: pehle uske registers (SAB 2d).
- **Aage ka kadam (Hissa 2):** → 6.1, 6.6
- **NIYAM:** S-13, S-14
- **Code (1 files):** `bie/brain/kitab_jaanch.py` (365 lines, chale 9/19, tests 2)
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → 8.2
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
- **Aage ka kadam (Hissa 2):** → 5.4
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
- **Aage ka kadam (Hissa 2):** → 5.4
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (1 files):** `bie/brain/studio_naksha.py` (513 lines, chale 14/15, tests 1)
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
- **Aage ka kadam (Hissa 2):** → 2.6
- **NIYAM:** S-9
- **Code (1 files):** `bie/brain/studio.py` (539 lines, chale 6/25, tests 4)
- **PRs (5):** #166, #176, #188, #189, #443

#### K029 · Chapter file (chapter_file.py)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-22 → 2026-11-22
- **Kyon laaya:** Poora chapter ek file mein, jo AI ek baar mein padh sake (Navin, 21 Nov: "codex ko ek output file do").
- **Kya karta:** BIE ki samajh ko ek padhne layak file banata hai.
- **Kahan use hua:** Codex ke Nov ke runs.
- **Darja (saboot):** 2 INTEGRATED (Nov).
- **Haal:** Hai; abhi kam use.
- **BIE mein kahan, kab, kaise:** bie/brain/chapter_file.py.
- **Kya deta:** chapter file.
- **Aage:** Naye writer ko chapter dena ho to.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (1 files):** `bie/brain/chapter_file.py` (246 lines, chale 8/8, tests 1)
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
- **Aage ka kadam (Hissa 2):** → 2.6, L.5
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
- **Aage ka kadam (Hissa 2):** → 8.4
- **NIYAM:** S-5
- **Code (1 files):** `bie/brain/level.py` (169 lines, chale 0/8, tests 1)
- **PRs (1):** #60

### 05 Script

#### K032 · Script stage: VM Claude writer (vm_claude.py, stage script/chapter)

- **Maksad:** L2 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-11-26 → 2026-12-24
- **Kyon laaya:** Script Navin ke sikhaye Claude jaisi ho: "tumhe hi script writing ke kaam mein baitha deta hun vm ke raaste se", "hubahu tumhare jaisi script chahiye" (26 Nov). Navin ke Claude plan se, Anthropic API key ke bina.
- **Kya karta:** Work folder banata hai (chapter map, plan, script so far, jaanch.json, briefs), Claude Code ko sirf zaroori tools ke saath bulata hai, plan limit par rukta aur reset ke baad aage chalta hai (chapter job: ek heading ek call), likhe heading leta hai, BIE ke checks chalata hai, run folder (script.json, SCRIPT.md/.html, record.json, YAADEIN_NEW.md) publish karta hai, turn log likhta hai.
- **Kahan use hua:** Chapter 11: k1, k2 (17 headings, 628 M input tokens, 1,782 turns), fx1–fx13; Chapter 12: r3–r5b, u1–u6, v1b/v1c/v2b/v2c, x-series, 12.6 (w-series ka script). Chapter 11 ki script FOUNDER ACCEPTED (5 Dec, fx10; fx13 ab record ki script).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (Chapter 11 script). 24 Dec se phir chala: Physics keph102 ki paanch script jobs (ph3, ph3c, ph3f, ph4, ph5) ISTEMAL mein.
- **Haal:** Hai, 1,542 lines. Writer abhi: new-session writer (Navin, 20 Dec 18:49). Taught chat recoverable.
- **BIE mein kahan, kab, kaise:** tools/vm_claude.py · VM job {"stage":"script"|"chapter", "maker":"claude"}; codex_vm.argv se; skill .claude/skills/bie-script-writer.
- **Kya deta:** script.json (heading → points → says lines → teaches), SCRIPT.html (har line ke saath NCERT line, S-16), record.json, turn log, YAADEIN_NEW.md.
- **Aage:** Har chapter, har subject. Agla: 12.4.2 namuna (one path) ke saare fields; lean way majboot karke production mein (Navin ka 20 Dec ka raasta).
- **Aage ka kadam (Hissa 2):** → 2.1, 3.1
- **NIYAM:** S-1, S-6, S-7, S-9, S-16, B8
- **Code (1 files):** `tools/vm_claude.py` (1547 lines, chale 33/51, tests 2)
- **PRs (40):** #225, #226, #227, #228, #229, #233, #234, #236, #280, #281, #286, #289, #292, #294, #298, #316, #320, #328, #330, #340, #355, #373, #392, #405, #415, #457, #463, #492, #497, #498, #512, #514, #518, #501, #507, #509, #519, #523, #531, #554

#### K033 · Review fix sirf naam wali lines badle: line guard (vm_claude.guard, verdicts, fixes) — S-12

- **Maksad:** L2 · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-11-26 → 2026-12-24
- **Kyon laaya:** "yaad rahe pdhaane ka andaaj bahut badhiya hai wo na badal jaaye khi" (Navin, 4 Dec 16:06). Fix sirf woh lines badle jinka naam liya.
- **Kya karta:** Verdict/fix job mein har heading ki baaki lines word-for-word wahi rahein; badli lines ka hisaab; jo na naam ki line badli ho woh writer ko wapas (strays). 18 Dec: lines jagah se pehchani jaati hain, nayi line sirf naam wali line ke paas (PR #492). `fixes`: checker ki findings, checker ke shabd ki tarah (PR #519).
- **Kahan use hua:** fx1: 93 lines badli, 2,732 waisi; fx2–fx13; sab 82 purane headings par replay, wahi faisla.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (82 headings par replay).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/vm_claude.py guard(), changes(), strays(), guarded(), read_verdicts(), read_fixes() · job field verdicts/fixes.
- **Kya deta:** Bachaayi gayi script + badlav ki suchi.
- **Aage:** Har review fix job (script, aage chhaya aur notes ke liye bhi).
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **NIYAM:** S-12, S-13
- **Code (1 files):** `tools/vm_claude.py` (1547 lines, chale 33/51, tests 2)
- **PRs (40):** #225, #226, #227, #228, #229, #233, #234, #236, #280, #281, #286, #289, #292, #294, #298, #316, #320, #328, #330, #340, #355, #373, #392, #405, #415, #457, #463, #492, #497, #498, #512, #514, #518, #501, #507, #509, #519, #523, #531, #554

#### K034 · Sikhayi chat ki locked copy (stage copy, unlock, slim)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-26 → 2026-12-24
- **Kyon laaya:** Writer wahi chat ho jise Navin ne sikhaya, VM par locked copy (S-6, "Raasta 1", 27 Nov); chat ke shabd repo mein khule kabhi nahi.
- **Kya karta:** Copy AES-256 se locked; nayi copy tabhi lagti hai jab uska test paas ho; purani copies rakhi jaati hain; fork karke sawaal; slim copy (sirf tool outputs kaate) test ke liye.
- **Kahan use hua:** Copy jobs (27 Nov se); m1 slim copy; m2 slim copy ka heading (Navin: "thik hai y par hi chalte hai" — slim nahi).
- **Darja (saboot):** 2 INTEGRATED. Slim copy NAHI chuni (19 Dec).
- **Haal:** Hai. 20 Dec se production writer new-session writer hai; taught chat recoverable.
- **BIE mein kahan, kab, kaise:** tools/vm_claude.py install_copy, install_slim, unlock, ask, slim_copy · stage copy.
- **Kya deta:** Chat ki copy (VM par, private).
- **Aage:** Sirf recover karne ke liye; naye writer ki yaadein skill PR se.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **NIYAM:** S-6, S-18
- **Code (1 files):** `tools/vm_claude.py` (1547 lines, chale 33/51, tests 2)
- **PRs (40):** #225, #226, #227, #228, #229, #233, #234, #236, #280, #281, #286, #289, #292, #294, #298, #316, #320, #328, #330, #340, #355, #373, #392, #405, #415, #457, #463, #492, #497, #498, #512, #514, #518, #501, #507, #509, #519, #523, #531, #554

#### K035 · Writer ka kharcha kam: per-heading layout, new-session writer, lean way

- **Maksad:** L2, L8 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-26 → 2026-12-24
- **Kyon laaya:** Script sabse mehnga AI kaam tha (Chapter 11: 628 M input tokens). Navin, 18 Dec: "30 percent usage of weekly limit within 3 days"; S-18: quality kabhi kam nahi, token kam ka raasta.
- **Kya karta:** (1) per_heading layout: har heading ki file (−33% token) — Navin ka blind verdict "X behtar" (purana tareeka), isliye band. (2) New-session writer: skill + gold + benchmarks + yaadein, bina sikhayi memory (−57% se −71%). (3) Lean: heading card, JSON form, poore writes, batched fixes (−68% se −77%).
- **Kahan use hua:** w1a2/w1b/w1c/w1d (11.7.1), n2–n4, Chapter 12 ke 7 headings blind (Gemini + ChatGPT), v1b/v1c/v2b/v2c (12.2, 12.4). 24 Dec Physics 2.1: naya (B) 104 kadam, 1.21 crore token; lean (A) 35 kadam, 23 lakh token; do AI, dost aur Navin ('shayad') ne B chuni. 2.3 par teeno raaste andhe review ke liye (ph6a/ph6b/ph6c, Navin 21:52).
- **Darja (saboot):** 2 INTEGRATED. Navin, 20 Dec: new writer production mein; lean baad mein, jab majboot ho.
- **Haal:** Hai. Lean: job field `lean`; fixes: `fixes`.
- **BIE mein kahan, kab, kaise:** tools/vm_claude.py write_briefs, lay_out, take_new, file_name · job fields layout, fresh, lean, fixes.
- **Kya deta:** Wahi script, kam token: new 8.5–13.4 M/heading, lean 2.7–7.4 M.
- **Aage:** Lakshya: chapter ki script ~1 ghanta, hafte ka 1–2%. Lean ko blind test se majboot karke production.
- **Aage ka kadam (Hissa 2):** → 3.1
- **NIYAM:** S-18
- **Code (1 files):** `tools/vm_claude.py` (1547 lines, chale 33/51, tests 2)
- **PRs (40):** #225, #226, #227, #228, #229, #233, #234, #236, #280, #281, #286, #289, #292, #294, #298, #316, #320, #328, #330, #340, #355, #373, #392, #405, #415, #457, #463, #492, #497, #498, #512, #514, #518, #501, #507, #509, #519, #523, #531, #554

#### K036 · Script writer ki skill (.claude/skills/bie-script-writer)

- **Maksad:** L2 · **Darja:** 2 INTEGRATED
- **Kyon laaya:** Writer ka tareeka ek jagah: Navin ke shabd, gold ka tareeka, self-check, yaadein (26 Nov se). Project ki files bhi yahi (SKILL.md, navin-ki-baatein, jode, yaadein).
- **Kya karta:** SKILL.md (kaise likhna), references: navin-ki-baatein.md (har niyam unke shabdon mein), jode.md, yaadein.md (har verdict ki seekh), benchmark 11.6.2 aur 11.7.2.
- **Kahan use hua:** Har script job; chat Claude (Bie Script Writer project). 24 Dec: Physics ke Navin ke shabd (PR #562) aur 2.1 ke do AI review ki seekh (PR #563) jude; 25 Dec: 2.3 ke do andhe review ki seekh (PR #567).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai; YAADEIN_NEW.md har run se aata hai, reviewed PR se judta hai.
- **BIE mein kahan, kab, kaise:** .claude/skills/bie-script-writer/ · VM writer job ke work folder mein.
- **Kya deta:** Writer ka gyaan.
- **Aage:** Har naye subject ke gold namune ke baad nayi yaadein.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → 7.4
- **NIYAM:** S-3, S-4, S-5

#### K038 · Script ka roop aur BIE ke checks (studio_script.py)

- **Maksad:** L2 · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-11-22 → 2026-12-25
- **Kyon laaya:** Poora chapter ek teacher ke shabdon mein pehle, phir film, notes, game (Navin, 22 Nov: "mai apni ek script banaunga poore chapter par").
- **Kya karta:** Headings, terms (★ pehli baar, baad wale), exercises, memory (pehle kya kaha), padhai pehle (S-2) ke checks, teacher ka tareeka (B1), bolchaal/kholo shabd, kitaab dohraana, figure lines (S-10 advice), unsaid names, look_again, teacher_brief; SCRIPT.html (S-16); film mein kaatna. Ikai aur chinh (metre, second, per, plus, minus) term gine jaate hain, aam English nahi (PR #565, 25 Dec: Physics 2.1 aur 2.3 ke 21 galat nishaan hate); heading ke ant mein shuru ka sawaal dobara (B3) dohraana nahi gina jaata (PR #569: 4 galat nishaan hate).
- **Kahan use hua:** Har script job aur self-check (script_writer_check); Chapter 11 aur 12.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (gold ko koi check wapas nahi bhejta: KahaniPehle).
- **Haal:** Hai, 2,058 lines, 67 functions; 7 functions film runs mein chale (film_id, film_questions).
- **BIE mein kahan, kab, kaise:** bie/brain/studio_script.py · vm_claude.bie_checks, script_writer_check, vm_studio (film cut).
- **Kya deta:** Problems ki suchi (writer ke shabdon mein), SCRIPT.md/.html.
- **Aage:** Har script; naye subject ke kinds (SAB 2d iv).
- **Aage ka kadam (Hissa 2):** → 6.2
- **NIYAM:** S-2, B1, S-10, S-14, S-16, B3, C2, C3, N1, A4
- **Code (1 files):** `bie/brain/studio_script.py` (2093 lines, chale 48/67, tests 7)
- **PRs (29):** #192, #195, #197, #198, #200, #215, #216, #217, #218, #219, #220, #221, #222, #223, #228, #229, #232, #235, #246, #298, #299, #384, #490, #518, #521, #523, #526, #528, #569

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
- **Aage ka kadam (Hissa 2):** → 2.10 (1.14 ismein mila), 6.6
- **Code (1 files):** `tools/script_writer_check.py` (232 lines, chale 0/5, tests 1)
- **PRs (15):** #225, #228, #229, #298, #373, #376, #378, #405, #407, #448, #447, #459, #497, #518, #523

#### K040 · Teacher brief aur galatfahmi suchi (teacher_brief, galatfahmi.json, look_again) — 20 Dec

- **Maksad:** L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-22 → 2026-12-25
- **Kyon laaya:** Gemini aur ChatGPT ke har review (Chapter 11, 12) ki seekh BIE mein (Navin ka 20 Dec 22:52 ka order, step 1; PR #523).
- **Kya karta:** Har heading ka brief: reviewers baar-baar kya pakadte the (analogy ki apni physics vs science, S-14 ke dono hisse, jaal); self-check mein 'dobara dekho' lines (SURE, OVERSTATED, dohraav).
- **Kahan use hua:** v1b, v1c, v2b, v2c (12.2, 12.4) — dono writer brief ke saath; ek line v1b2 mein theek.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_script.py teacher_brief, look_again; bie/brain/galatfahmi.json · vm_claude.write_briefs.
- **Kya deta:** brief/<heading>.md.
- **Aage:** Har naye review ki seekh yahan judti rahe.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **NIYAM:** S-14, S-17
- **Code (1 files):** `bie/brain/studio_script.py` (2093 lines, chale 48/67, tests 7)
- **PRs (29):** #192, #195, #197, #198, #200, #215, #216, #217, #218, #219, #220, #221, #222, #223, #228, #229, #232, #235, #246, #298, #299, #384, #490, #518, #521, #523, #526, #528, #569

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
- **Aage ka kadam (Hissa 2):** → L.10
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
- **Aage ka kadam (Hissa 2):** → L.16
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
- **Aage ka kadam (Hissa 2):** → 5.4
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
- **Aage ka kadam (Hissa 2):** → 2.15
- **Code (2 files):** `bie/brain/hinglish.py` (235 lines, chale 0/19, tests 6); `tools/dohraav.py` (97 lines, chale 0/4, tests 1)
- **PRs (6):** #48, #53, #64, #60, #61, #85

### 06 Chhaya

#### K045 · Chhaya writer, stage tags (vm_claude_tags.py)

- **Maksad:** L3, L8 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-05 → 2026-12-24
- **Kyon laaya:** Film banne se pehle har line ka pakka blueprint, taaki film maker ko andaaza na lagana pade: "Chhaya sirf padhne ka note nahi, balki BIE ke engines ka pakka blueprint" (Navin, 6 Dec 09:26; TG-2). Script kabhi nahi badalti.
- **Kya karta:** Ek message mein poori heading ki chhaya: har line ka kaam, shape, duniya, cheezein, kriya, raasta, badlaav, dekhna; vastu-kosh; 21 Dec se molecule ka smiles/sutra aur hisaab. Golden chhaya example deta hai (jab woh heading khud na ho). Opus xhigh (TG-1).
- **Kahan use hua:** tg1/tg2 blind tag tests; ch1–ch4 (11.6.3, 11.7.2); w1 (12.6: 28.5 min, 2.2 M); w10 (12.2); w11 (12.6 dobara).
- **Darja (saboot):** 2 INTEGRATED (ISTEMAL: 11/11 functions chale).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/vm_claude_tags.py · VM job {"stage":"tags"}.
- **Kya deta:** tags-<film>.json, chhaya.json, board.html.
- **Aage:** Har heading: script ke baad, film se pehle. Naye subject ke kinds (SAB 2d iv) yahan judenge.
- **Aage ka kadam (Hissa 2):** → 6.2
- **NIYAM:** TG-1, TG-2, TG-3
- **Code (1 files):** `tools/vm_claude_tags.py` (322 lines, chale 11/11, tests 4)
- **PRs (10):** #320, #316, #317, #324, #326, #328, #486, #496, #534, #554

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
- **Aage ka kadam (Hissa 2):** → 6.2
- **NIYAM:** TG-2
- **Code (1 files):** `bie/brain/sawaal.py` (335 lines, chale 5/11, tests 5)
- **PRs (8):** #316, #317, #318, #324, #332, #411, #486, #534

#### K047 · Chhaya ka dhaancha (chhaya.py)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-06 → 2026-12-24
- **Kyon laaya:** Heading ki chhaya ek file mein, film se pehle (padav 2, route B).
- **Kya karta:** Chhaya padhna, vastu-kosh, duniya, parts record ka raasta.
- **Kahan use hua:** Film runs (ISTEMAL: 11/11 chale).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/chhaya.py · chhaya_film, vm_claude_film.
- **Kya deta:** Chhaya data.
- **Aage:** Har film.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (1 files):** `bie/brain/chhaya.py` (197 lines, chale 11/11, tests 2)
- **PRs (2):** #324, #554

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
- **Aage ka kadam (Hissa 2):** → 4.2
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **NIYAM:** K1, E8
- **Code (1 files):** `bie/brain/kriya_kosh.py` (174 lines, chale 6/9, tests 2)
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **NIYAM:** TG-5
- **Code (2 files):** `bie/brain/imtihaan.py` (888 lines, chale 14/30, tests 4); `bie/brain/sawaal_banao.py` (163 lines, chale 4/6, tests 2)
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
- **Aage ka kadam (Hissa 2):** → 1.5
- **Code (1 files):** `bie/brain/daave.py` (221 lines, chale 1/12, tests 1)
- **PRs (2):** #488, #486

### 07 Film: form aur dimaag

#### K053 · Film stage ka dimaag (vm_claude_film.run_film)

- **Maksad:** L3, L8, L12 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-03 → 2026-12-24
- **Kyon laaya:** "yess for the claude film step" (Navin, 2 Dec 22:47): Claude dimaag, BIE banaye. W6: koi bhi dimaag (Claude ya Codex) usi level par.
- **Kya karta:** Ek film part ka poora raasta: machine ki baari, Codex se pehle poochhna kya woh draw kar sakta hai (PR #524), Claude ka plan (scene plan + needs), Codex ki tasveerein, jodi naapna, Claude ka placing (maps), dobara tasveer/placing, aankh, code form, build, look, MP4, publish; har kadam ka samay SUMMARY mein; form.unshown aur for_navin.ready.
- **Kahan use hua:** cf1–cf5t, k3–k18, b1–b6c, kf1/kf2, w5a–g, w6, w8a–g (code-only), w10a–f (12.2), w11a–g (12.6).
- **Darja (saboot):** 5 FOUNDER ACCEPTED outputs: k18 (11.6.3b), b2 / b6c (11.6.3d), film A of 11.6.3c. ISTEMAL: 32/40 functions chale.
- **Haal:** Hai. Ek part ~23–48 min; plan ~13–20 min aur ~5 M token, place ~3–10 min aur ~4.4 M (t1b/t1c).
- **BIE mein kahan, kab, kaise:** tools/vm_claude_film.py · VM job {"stage":"film", "maker":"claude"|"codex"}; resume_from, form_again, mp4 fields.
- **Kya deta:** Run folder: film.json, film.html, film.mp4, SUMMARY.json (times, problems, form.unshown, for_navin), pictures, maps, look.
- **Aage:** Lakshya: film AI sirf chhaya aur kuch tasveeron ke liye; plan/place ka token kam (saancha-kit). Har heading.
- **Aage ka kadam (Hissa 2):** → 3.2
- **NIYAM:** W6, GF, TG-4
- **Code (1 files):** `tools/vm_claude_film.py` (1752 lines, chale 32/50, tests 10)
- **PRs (41):** #280, #281, #282, #284, #286, #288, #289, #291, #292, #328, #330, #331, #332, #333, #334, #340, #343, #344, #347, #350, #355, #362, #384, #390, #391, #366, #367, #374, #381, #383, #392, #397, #459, #509, #512, #524, #534, #553, #554, #555 …

#### K054 · Film form code se (chhaya_film.write, code_form) — padav 4

- **Maksad:** L3, L8 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-03 → 2026-12-24
- **Kyon laaya:** Job cf4 (7 Dec): AI maker ka plan 28.7 min, 70 turns, 180 k output token sirf form likhne mein. Form chhaya aur maps se code likhe, AI nahi (TG-5).
- **Kya karta:** Chhaya + maps + tasveerein → film.json: shots, worlds, har line ke sentence, pins, moves, reacts, words, sketches, camera; needs (maps ko kya dena hai); planner ke fixes.json; theek (pakdo to theek karo).
- **Kahan use hua:** Har film run padav 4 se (code: form 0.01–0.02 min). w8a–g: bina AI ke 7 filmein dobara.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18, b2 code-form films locked). ISTEMAL: 157/211 chhaya_film functions chale.
- **Haal:** Hai, 5,456 lines.
- **BIE mein kahan, kab, kaise:** bie/brain/chhaya_film.py write(), needs(), apply_fixes(), theek() · vm_claude_film.code_form.
- **Kya deta:** film.json (form), gaps (jo na dikh saka), needs.
- **Aage:** Har heading. Naye subject ke shapes (graph, sim, naksha) yahan judenge.
- **Aage ka kadam (Hissa 2):** → 7.1
- **NIYAM:** TG-5, B8
- **Code (2 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15); `tools/vm_claude_film.py` (1752 lines, chale 32/50, tests 10)
- **PRs (69):** #280, #281, #282, #284, #286, #288, #289, #291, #292, #328, #330, #331, #332, #333, #334, #337, #339, #340, #341, #343, #344, #345, #346, #347, #350, #351, #355, #358, #359, #361, #362, #365, #366, #367, #369, #370, #371, #374, #377, #381 …

#### K055 · Molecule todna-jodna kisi bhi chapter ka (chhaya_molecules, by_hisaab, splitting, meeting)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-24
- **Kyon laaya:** Navin, 21 Dec 19:36: "Yeh kaabililiyat kyu nahi hai ... rd kit jodi thi". Haath ki list nahi; chhaya ka hisaab se.
- **Kya karta:** Chhaya ke molecule smiles se kit mein (structure se kit ke apne molecule pehchane); hisaab se: ek whole tute to split, kai jude to meeting, baaki react; dikhaya=bola (line jo naam le wahi molecule, PR #536); count ke hisaab se kitne dikhen (shown).
- **Kahan use hua:** 12.2 (w10a–f): 45/45 molecule lines dikhi. 12.6 (w11a–g): 64/64. Re-form ke baad unshown 44 → 12 (12.2), problems 156 → 131 (12.6, PR #539).
- **Darja (saboot):** 2 INTEGRATED (molecules, ek unseen heading par naapa).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py chhaya_molecules, named_in, heavy_atoms, shown, Writer.hisaab_sides, by_hisaab, splitting, joining, meeting, recipes, recipe · Writer.sentence se.
- **Kya deta:** Reacts (meeting/split) film.json mein; film['molecules'].
- **Aage:** Biology/Chemistry ke har reaction chapter. Look: molecule ke size se layout, bade helper (CoA, NAD) chhote token (12.6 ki kami).
- **Aage ka kadam (Hissa 2):** → 1.1
- **NIYAM:** E2, E4, E5, E6, F-0a, K1
- **Code (1 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15)
- **PRs (46):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K056 · Ginti, counter aur hisaab card (counting, count_cards, per_unit, two_ways, times_steps, crowd_count)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-24
- **Kyon laaya:** E6: line ginti bole to hota hua dikhe aur pehle-baad ki ginti mile (29 Nov). Navin ka card 16 Dec: "Pehle ginti theek".
- **Kya karta:** Ginti beads, counter (har cheez par −1), do taraf (ek ghate ek badhe), ×10 kadam, bheed; 21 Dec se badlaav ki koi bhi ginti counter card.
- **Kahan use hua:** b1/b2 (11.6.3d); 12.2/12.6 (unshown 'ginti: counter nahi' 12 → kam after #536).
- **Darja (saboot):** 2 INTEGRATED. b2 FOUNDER ACCEPTED.
- **Haal:** Hai. 12.6 mein bhatke counter (kami).
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.counting, count_cards, per_unit, two_ways, scale_at, times_steps, crowd_count.
- **Kya deta:** Counter pins, beads, count cards.
- **Aage:** Physics/Chemistry ke ank (ankon ka engine, TAIYAARI N-calc).
- **Aage ka kadam (Hissa 2):** → 7.1
- **NIYAM:** E6
- **Code (1 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15)
- **PRs (46):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K057 · Jagah, bharna-khaali, level, raasta (containers, filling, emptying, levels, journey, takes)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-24
- **Kyon laaya:** Kriya dikhe (K1): bharna, khaali hona, paani ka level, cheez ka safar, carrier ka le jaana (E3 'pakdo, le jao, chhodo').
- **Kya karta:** Jagah mein cheezein jama, khaali, level upar-neeche, raasta par safar (har stretch), carrier electron/proton leta, deewaar se takraana, aar-paar na jaana.
- **Kahan use hua:** 11.6.3 ke films (k18, b2, b6c), 12.x.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18, b2 mein yeh sab).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.containers, gather, filling, emptying, level_rise, level_fall, levels, journey, takes, taking, to_the_wall, cannot_cross, from_to, route.
- **Kya deta:** Moves aur effects.
- **Aage:** Physics (bahav, dabav), Geography (paani, hawa) — wahan naye engines chahiye (TAIYAARI N-sim, N-atmos).
- **Aage ka kadam (Hissa 2):** → 7.1, 7.3
- **NIYAM:** K1, E1, E3
- **Code (1 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15)
- **PRs (46):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K058 · Shabd, naam aur card screen par (screen_words, label, words_on_things, word_part, meanings, names_by)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-24
- **Kyon laaya:** G2/G3: naam sahi jagah, shabd card; Navin 12 Dec (jagah): "baat khi ki ho rahi ho aur cheej khi ho aisa na ho".
- **Kya karta:** Bade shabd (sirf naye terms), naam pin, word card, shabd ke hisse ('AN' of Anaerobic), har hisse ka matlab, ek cheez ke kai naam, exam ka mark, table, ishaare.
- **Kahan use hua:** Sab film runs; 12.2/12.6: 'screen ke shabd: koi table nahi' 24 unshown → #536 ke baad kam.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai. 12.6 mein shabd ek doosre par (40 baar) aur purana label (kami).
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.screen_words, label, words_on_things, word_part, meanings, place_meanings, names_by, joined_to, exam_mark, exam_swap, table, word_life, clear_words, referent.
- **Kya deta:** Words, pins, cards.
- **Aage:** Har film; placement engine ke saath milkar overlap 0.
- **Aage ka kadam (Hissa 2):** → 1.7
- **NIYAM:** G2, G3, G4
- **Code (1 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15)
- **PRs (46):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K059 · Galatfahmi, daava, sawaal, tulna (thought, breaking, never, sides, halves, open_question)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-24
- **Kyon laaya:** N1 galatfahmi; H3 'pehle khud socho'; N6 tulna; analogy ka matlab (X1).
- **Kya karta:** Galat idea dhundhla bana kar uske shabd par todna; 'kabhi nahi' daava; ek taraf zyada ek taraf kam; do halves; sawaal corner board par; analogy pins; ghost (soch mein).
- **Kahan use hua:** 11.6.3 films (k7, k18, b2).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18, b2).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.thought, breaking, never, cross, sides, side_words, both_crowds, both_membranes, open_question, analogy_map, analogy_pin, ghost, searching, forward, shrink_away; halves().
- **Kya deta:** Sketches, split shots.
- **Aage:** Har subject ki galatfahmiyan (R18); tutor ke liye.
- **Aage ka kadam (Hissa 2):** → 2.4 (L.13 ismein mila), 2.6
- **NIYAM:** N1, H3, N6, X1, C1
- **Code (1 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15)
- **PRs (46):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K060 · Chaal-dhang, bhaav, log, camera (manners, feelings, people_say, camera, alive, spin_wheels)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-24
- **Kyon laaya:** Part 6 (12 Dec): kriya kosh se chaal; bhaav 'masale ki tarah' (Navin 08:52: "good to go"); kahani ke log (W2); camera jo dikhata hai woh kaate nahi.
- **Kya karta:** Line ke verb se chaal; kuch moड़ par chehra aur bulbula apni awaaz mein; log bolte; camera line ki cheezon tak; khaali line par ek nishaan; pahiya bahav se ghoome.
- **Kahan use hua:** k18 (3 bhaav 40 lines mein), b3/b6c turbine, 12.x.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18, b6c).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.manners, feelings, feeling_bubble, people, persons, people_say, bubble_at, camera, alive, spin_wheels, background, hushed, flow_begun, atp_turns, part_act, acted.
- **Kya deta:** Acts, bubbles, camera track.
- **Aage:** Har film; game ke characters.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **NIYAM:** W2, D9, E8
- **Code (1 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15)
- **PRs (46):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K061 · Graph, needle, scale, teer, push (graph, needles, scale_numbers, teer, push, arrow_line)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-24
- **Kyon laaya:** Raasta 2a ka bridge part 2 (graph code se, AI ka andaaza nahi); b1 ka pH patti; do bal ek dhakka.
- **Kya karta:** Graph ke curve aur bindu apne shabd par; scale par needle ek reading se doosri; scale par number; teer jo dekhna maange; do teer ek dhakka.
- **Kahan use hua:** b1/b2 (11.6.3d pH, bal), graph headings (Chapter 11).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (b2).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.graph, needles, reading, needle_tip, scale_numbers, measuring, teer, push, arrow_line, off_words, at_end, put, end_for.
- **Kya deta:** Graph/needle/arrow moves.
- **Aage:** Physics aur Economics graphs (TAIYAARI P-graph 101 ideas).
- **Aage ka kadam (Hissa 2):** → 7.1, 7.4
- **Code (1 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15)
- **PRs (46):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K062 · Badlav jo kriya na dikhaye, todna, phailna, mitna (change, breaking, spreading, vanishing)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-24
- **Kyon laaya:** Line jo bole woh ho (K1): roop badalna, tootna, phailna (dhuaan), mit jaana.
- **Kya karta:** Badlaav ki tables se change; tootna (galat idea ya cheez); dhuaan aur haze; cheez apne shabd par gayab.
- **Kahan use hua:** 11.6.3, 12.6 (pehle 21 tootna gaps, hisaab ke baad kam).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai. Tables (name tables) ki jagah hisaab aaya molecules ke liye; baaki cheezon ke liye tables.
- **BIE mein kahan, kab, kaise:** chhaya_film.py Writer.change, breaking, spreading, vanishing, thing_in, tool_does, place_word.
- **Kya deta:** Effects.
- **Aage:** Unshown 'judna/tootna nothing BIE can split' (non-molecule) ke liye general roop.
- **Aage ka kadam (Hissa 2):** → 1.5
- **NIYAM:** K1
- **Code (1 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15)
- **PRs (46):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K063 · Jagah ki geometry (area_of, in_poly, into, spots_in, close_ups, walled_space)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-24
- **Kyon laaya:** Cheez apni jagah ke andar (jagah engine, 12 Dec); patli jagah ka close-up (demo v2, L10–11).
- **Kya karta:** Aankh ki outline mein point, area, patli jagah, close-up tasveer, SAM se poori jagah, word ke liye khuli jagah.
- **Kahan use hua:** Sab film runs.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** chhaya_film.py area_of, in_poly, _edge, into, spots_in, close_ups, Writer.area_at/area_mark/area_share/skin_at/skin_middle/soft_lit/light_area/walled_space.
- **Kya deta:** Points aur outlines.
- **Aage:** Har film; game ki world bhi isi par.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (1 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15)
- **PRs (46):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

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
- **Aage ka kadam (Hissa 2):** → 1.1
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
- **Aage ka kadam (Hissa 2):** → 7.1, 7.3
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
- **Aage ka kadam (Hissa 2):** → A.5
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
- **Aage ka kadam (Hissa 2):** → 5.2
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
- **Aage ka kadam (Hissa 2):** → 5.2
- **Code (2 files):** `bie/brain/aatma.py` (356 lines, chale 3/19, tests 1); `tools/lock_aatma.py` (70 lines, chale 0/2, tests 1)
- **PRs (4):** #206, #209, #211, #245

### 08 Film: tasveer aur aankh

#### K069 · Tasveer Codex se (vm_image.py, vm_studio.draw, vm_claude_film.draw)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-10-26 → 2026-12-24
- **Kyon laaya:** Paid AI video nahi (F-0e); tasveer Navin ke ChatGPT plan se (26 Oct). F-3: kaali shot nahi, 3 baar maango.
- **Kya karta:** Codex image_gen se har shot ki tasveer; grid (2x2 story frames) kaatna; science tasveer matte; rang ke shabd jo kunji se ladein.
- **Kahan use hua:** Har film run ('codex: pictures' 1.4–7.2 min); 20 Dec: free plan ki wajah se ruka, prolite par chala.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai. Codex plan par nirbhar (Navin ka subscription).
- **BIE mein kahan, kab, kaise:** tools/vm_image.py; vm_claude_film.draw, science_look, colour_key, room · film stage.
- **Kya deta:** pictures/*.jpg.
- **Aage:** Almaari se dobara (TG-5: har book ke baad nayi tasveerein kam).
- **Aage ka kadam (Hissa 2):** → A.1, A.7
- **NIYAM:** F-0e, F-3, D6
- **Code (3 files):** `tools/vm_image.py` (137 lines, chale 2/5, tests 3); `tools/grid_split.py` (73 lines, chale 2/3, tests 1); `tools/vm_claude_film.py` (1752 lines, chale 32/50, tests 10)
- **PRs (45):** #77, #80, #99, #278, #280, #281, #282, #284, #286, #288, #289, #291, #292, #328, #330, #331, #332, #333, #334, #340, #343, #344, #347, #350, #355, #362, #384, #390, #391, #366, #367, #381, #374, #383, #392, #397, #459, #512, #509, #524 …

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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (1 files):** `bie/brain/aankh.py` (820 lines, chale 25/34, tests 3)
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **NIYAM:** E2, F-0c, I2
- **Code (5 files):** `bie/brain/picture_parts.py` (419 lines, chale 3/25, tests 1); `bie/brain/part_bend.py` (145 lines, chale 0/6, tests 1); `bie/brain/part_spin.py` (198 lines, chale 6/9, tests 2); `tools/picture_parts_worker.py` (76 lines, chale 0/1, tests 1); `tools/vm_studio.py` (1727 lines, chale 21/59, tests 15)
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → A.7
- **NIYAM:** D8, TG-5
- **Code (1 files):** `bie/brain/film_almaari.py` (235 lines, chale 14/15, tests 2)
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
- **Aage ka kadam (Hissa 2):** → A.7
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
- **Aage ka kadam (Hissa 2):** → 7.4
- **NIYAM:** W1, W3
- **Code (3 files):** `tools/film_tween.py` (176 lines, chale 0/9, tests 1); `tools/film_3d.py` (95 lines, chale 0/2, tests 1); `tools/film_depth.py` (41 lines, chale 0/1, tests 1)
- **PRs (6):** #274, #275, #276, #278, #279, #280

### 09 Film: player, look aur render

#### K076 · Film form ka roop aur player data (studio_film.py: player_data, finish_for_player, timing)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-25
- **Kyon laaya:** Film-first course studio stage 2 (Navin, 18 Nov). Har sentence par screen par kya (pins, moves, reacts) aur shabd par samay.
- **Kya karta:** Player JSON: shots, visual, pins, moves, reacts, words, sketches, camera track, roshni, figure panel, time mark (N8), timeline, word/act times, held moves, in_time, woken; kit sirf film ke molecule; film['molecules'] (take_molecules).
- **Kahan use hua:** Har film (ISTEMAL 97/157 studio_film functions).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18, b2, film A, golden).
- **Haal:** Hai, 4,365 lines.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_film.py player_data, finish_for_player, html, tall_html · film_build.
- **Kya deta:** Player data, film.html.
- **Aage:** Har film; tutor (L9) isi data par rukega.
- **Aage ka kadam (Hissa 2):** → 2.6
- **NIYAM:** G2, N8, F-4, C4, H3
- **Code (1 files):** `bie/brain/studio_film.py` (4880 lines, chale 114/177, tests 30)
- **PRs (80):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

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
- **Aage ka kadam (Hissa 2):** → 2.6, 2.6 (L.12 ismein mila)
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (3 files):** `tools/film_build.py` (343 lines, chale 7/12, tests 5); `tools/page_again.py` (60 lines, chale 0/0, tests 0); `tools/studio_rewrap.py` (90 lines, chale 0/4, tests 1)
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (2 files):** `tools/film_look.py` (381 lines, chale 2/3, tests 2); `tools/film_watch.py` (380 lines, chale 2/13, tests 3)
- **PRs (14):** #273, #276, #277, #290, #292, #282, #297, #349, #350, #393, #412, #449, #452, #531

#### K080 · MP4 render frame dar frame (film_render.py, film_frame.py)

- **Maksad:** L3 · **Darja:** 5 FOUNDER ACCEPTED · chala (21 Dec se) · **Tareekh:** 2026-12-10 → 2026-12-24
- **Kyon laaya:** Navin, 10 Dec (k17 vs demo): "film b is neat and smooth ... thoda neat and smooth". Camera jo dikhata hai woh kabhi na kaate.
- **Kya karta:** Page apni ghadi par frame dar frame record; do aadhe saath (8.5 → 5.6 min); har shot par tasveerein decode ka intezaar (PR #538, ~17% dheema); khaali stretch dobara render; camera frame ke andar.
- **Kahan use hua:** Har film run (render 4–15.6 min); 12.6 w11: 0 khaali stretch.
- **Darja (saboot):** 5 FOUNDER ACCEPTED (k18 'b behtar').
- **Haal:** Hai. MP4 sirf Navin ko dikhane wali filmon ke liye (22 Dec ki maanyata).
- **BIE mein kahan, kab, kaise:** tools/film_render.py; bie/brain/film_frame.py · VM job field mp4.
- **Kya deta:** film.mp4, tall.mp4 (9:16).
- **Aage:** Render time kam (12.6: 311 mein 61 min render).
- **Aage ka kadam (Hissa 2):** → 3.4
- **Code (2 files):** `tools/film_render.py` (409 lines, chale 15/15, tests 1); `bie/brain/film_frame.py` (304 lines, chale 13/14, tests 1)
- **PRs (7):** #385, #391, #381, #398, #531, #538, #553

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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → 1.13
- **Code (1 files):** `bie/brain/film_review.py` (133 lines, chale 0/6, tests 1)
- **PRs (1):** #270

### 10 Film: jaanch

#### K083 · Film form ke niyam checks (studio_film.problems aur rule checks)

- **Maksad:** L3, V · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-25
- **Kyon laaya:** NIYAM ke film niyam code se: E1, E4, E8, A5, E2, D8, F-3, N5/N6/N8, W4; ek waqt ek cheez (MAX_KINDS).
- **Kya karta:** 189 check messages: kaali shot, almaari, motion, joining/came_from (E4), path end (E1), bina bole chaal (E8), naming act (E2), still line (A5), sawaal, carry, place, parts, picture, teaching, teacher, plan, mechanism, layout, book lines, screen (MAX_KINDS), crowd, overlay, aatma, photo, compare, time, dream, figure.
- **Kahan use hua:** Har film run; 12.2/12.6 ke 647 issues inhi se.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (passed films ke floors: k18 30, imtihaan 42/42).
- **Haal:** Hai. E8 aur E2 sirf report (golden film ko chhoot).
- **BIE mein kahan, kab, kaise:** bie/brain/studio_film.py problems() aur *_problems · film_check, vm_claude_film.
- **Kya deta:** Problems ki suchi (SUMMARY.json).
- **Aage:** 12.2/12.6 ke 4 bade kinds (F-0a 171, A5 66, E4 64, E8 62) ka general hal (Hissa 2).
- **Aage ka kadam (Hissa 2):** → 1.4, 1.5, 1.6
- **NIYAM:** E1, E4, E8, A5, E2, D8, F-3, N5, N6, N8, W4, E5, D6
- **Code (1 files):** `bie/brain/studio_film.py` (4880 lines, chale 114/177, tests 30)
- **PRs (80):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

#### K084 · Galti ki jaatiyan (film_faults.py) — W7

- **Maksad:** L3, V · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-12-04 → 2026-12-24
- **Kyon laaya:** Navin, 4 Dec 14:23: "in galtiyo ko bade level par geralise krke in galtiyo ka type jaanke ... nayi galtiyan kya ho sakti hai". Nau vaade (promises).
- **Kya karta:** Copies chhoot gayi, carrier wapas, likhi equation balance nahi, shabd par shabd, chalti cheez par naam, words ke neeche chalti cheez, chaal na dikhi.
- **Kahan use hua:** Film runs (ISTEMAL 27/28).
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (galat film par pakadta, golden par chup).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/film_faults.py · film_look, film_check.
- **Kya deta:** Faults by promise.
- **Aage:** Har nayi galti ki jaati yahan pehle test ke saath.
- **Aage ka kadam (Hissa 2):** → 4.1
- **NIYAM:** W7
- **Code (1 files):** `tools/film_faults.py` (574 lines, chale 27/28, tests 1)
- **PRs (6):** #297, #349, #393, #449, #452, #554

#### K085 · Film maker ka self-check (film_check.py)

- **Maksad:** L3, V · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-03 → 2026-12-24
- **Kyon laaya:** Navin, 2 Dec 22:47: film step ka maker khud BIE ke checks chalaye.
- **Kya karta:** Form par studio_film.problems + film_faults chhaapta.
- **Kahan use hua:** Har film run (ISTEMAL 6/7).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/film_check.py · maker ka read-only command.
- **Kya deta:** Self-check report.
- **Aage:** Har film.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **Code (1 files):** `tools/film_check.py` (253 lines, chale 7/11, tests 6)
- **PRs (10):** #280, #281, #290, #285, #286, #297, #343, #383, #459, #553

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
- **Aage ka kadam (Hissa 2):** → 4.3
- **Code (2 files):** `bie/brain/sach.py` (405 lines, chale 21/21, tests 2); `bie/brain/gyaan.py` (838 lines, chale 19/30, tests 4)
- **PRs (5):** #470, #472, #474, #459, #477

### 07 Film: form aur dimaag

#### K087 · Director ki hidayat aur tasveer ke prompt (studio_film: messages, look_for, image_prompt)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-25
- **Kyon laaya:** Film maker (AI) ko ek jaisi hidayat: Navin ke film niyam, aatma, naksha, golden, kitaab; tasveer ka look ek (F-0b Hybrid; science matte).
- **Kya karta:** Maker ke messages (niyam, golden, almaari, teacher, kitaab ke hisse); tasveer ka prompt (look, close view, structure words, route clause, E2 step prompt); purane studio path ka write/_ask.
- **Kahan use hua:** Film runs (plan step ka message); Nov studio films.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_film.py messages, look_rule, zoom_rule, _aatma_part, _naksha_part, _overview_part, _library_part, _teacher_part, golden_part, _book_part, look_for, style_for, close_view, image_prompt, step_prompt, route_clause.
- **Kya deta:** Prompt text.
- **Aage:** Formats pehle se dene se token kam (Hissa 2: 3.2).
- **Aage ka kadam (Hissa 2):** → 3.2
- **NIYAM:** F-0b, D6, K1
- **Code (1 files):** `bie/brain/studio_film.py` (4880 lines, chale 114/177, tests 30)
- **PRs (80):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

#### K088 · NCERT line → film: coverage (studio_film.coverage, coverage_page, taught_elsewhere)

- **Maksad:** L3, L2 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-25
- **Kyon laaya:** Navin, 29 Oct: "har video ke saath dikhao ki kitaab ki kaun-si lines usne padhaayi"; F-0a: har NCERT line padhai jaaye.
- **Kya karta:** Har book line kaunse sentence ne padhayi, kya kitaab se aage; heading ke parts milake jaanch; Navin ke liye NCERT-to-film page.
- **Kahan use hua:** Film runs; heading films (vm_studio.heading_book_lines).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_film.py coverage, coverage_page, taught_elsewhere, heading_lines, figure_lines.
- **Kya deta:** Coverage map, review page.
- **Aage:** Har film; notes ke liye bhi.
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
- **NIYAM:** F-0a, B2
- **Code (1 files):** `bie/brain/studio_film.py` (4880 lines, chale 114/177, tests 30)
- **PRs (80):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

### 08 Film: tasveer aur aankh

#### K089 · Points rakhna aur parts maangna (studio_film: place_items, apply_places, part_requests, parts_record)

- **Maksad:** L3 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-25
- **Kyon laaya:** Maker tasveer par points rakhe (place step); I2: har tasveer ke kate parts ka record, dobara kaam aaye.
- **Kya karta:** Shot ke har point ki suchi, checker ke points wapas (sahi hon to), kaun part katna hai, cutter ke liye requests, parts record, pehle ke parts ka guide, acts page.
- **Kahan use hua:** Film runs (place step).
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** Hai; heading ke films ke paar I2 baaki.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_film.py place_items, add, acted_parts, place_messages, _within, apply_places, pointed_parts, _molecule_part, part_requests, place, _part_key, earlier_parts, parts_record, acts_page.
- **Kya deta:** Points, part requests, record.json.
- **Aage:** Almaari: kate parts dobara.
- **Aage ka kadam (Hissa 2):** → A.7
- **NIYAM:** I2
- **Code (1 files):** `bie/brain/studio_film.py` (4880 lines, chale 114/177, tests 30)
- **PRs (80):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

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
- **Aage ka kadam (Hissa 2):** → 2.7, 9.1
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → A.2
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
- **Aage ka kadam (Hissa 2):** → 2.7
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
- **Aage ka kadam (Hissa 2):** → 9.1
- **NIYAM:** F-0d
- **Code (3 files):** `tools/vm_voice.py` (522 lines, chale 0/24, tests 1); `tools/vm_voice_worker.py` (166 lines, chale 0/6, tests 0); `tools/voice_tone.py` (106 lines, chale 0/5, tests 1)
- **PRs (5):** #158, #160, #159, #184, #185

### 12 Game (khel)

#### K095 · Game form aur uske checks (khel.py, bie.khel/1)

- **Maksad:** L4 · **Darja:** 5 FOUNDER ACCEPTED · **Tareekh:** 2026-12-13 → 2026-12-24
- **Kyon laaya:** Navin, 12 Dec (demo v2 par): "excellent work buddy"; card: "Pehle game, phir kitabein". BIE wahi game khud banaye.
- **Kya karta:** Game form: kitaab ki lines shabdshah, har galat choice ka kaaran, har chaal se pehle sawaal, ginti kabhi khaali se nahi; checks: jawab na batana, challenge sikhaya hua hi, bekaar sawaal, NCERT naam nahi, mechanism shape ke hisaab se; naya: line par naam ke registers.
- **Kahan use hua:** kh1–kh6 (11.6, 11.7.2, 11.8); 12.6 ka game (24 M, 55.8 min).
- **Darja (saboot):** 5 FOUNDER ACCEPTED: kh6 (11.8) "yeh game passed hai" (14 Dec), locked.
- **Haal:** Hai, 910 lines.
- **BIE mein kahan, kab, kaise:** bie/brain/khel.py · vm_claude_khel, tools/khel_check.py.
- **Kya deta:** Problems; NAYA.md (game ke naye facts).
- **Aage:** Har heading; doosre subjects ke characters/story mechanisms (Navin, 14 Dec).
- **Aage ka kadam (Hissa 2):** → 7.4
- **Code (2 files):** `bie/brain/khel.py` (912 lines, chale 0/32, tests 4); `tools/khel_check.py` (90 lines, chale 0/3, tests 1)
- **PRs (14):** #414, #415, #416, #418, #421, #422, #423, #426, #428, #429, #435, #446, #442, #554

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
- **Aage ka kadam (Hissa 2):** → 7.4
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → 3.3
- **Code (2 files):** `tools/khel_play.py` (746 lines, chale 0/24, tests 2); `tools/khel_eye_test.py` (103 lines, chale 0/6, tests 1)
- **PRs (9):** #415, #416, #423, #426, #428, #429, #430, #450, #502

#### K100 · Game stage on VM (vm_claude_khel.py) aur maker skill (bie-khel-maker)

- **Maksad:** L4 · **Darja:** 5 FOUNDER ACCEPTED · **Tareekh:** 2026-12-13 → 2026-12-24
- **Kyon laaya:** Navin ka security card (13 Dec): stage khel, ek read-only command (khel_check), Claude ka demo chhupa.
- **Kya karta:** Plan → BIE check → kaat → world → awaazein (language step alag) → page → play → review → publish.
- **Kahan use hua:** kh1 (57 min), kh2 (66), kh3 (76), kh4 (40), kh5 (48), kh6 (57); 12.6 game (55.8 min, 24 M).
- **Darja (saboot):** 5 FOUNDER ACCEPTED (kh6).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/vm_claude_khel.py · VM job {"stage":"khel"}; .claude/skills/bie-khel-maker.
- **Kya deta:** game.html, NAYA.md.
- **Aage:** Har heading; kharcha 25 M → kam (review code se).
- **Aage ka kadam (Hissa 2):** → 3.3
- **Code (1 files):** `tools/vm_claude_khel.py` (636 lines, chale 0/25, tests 2)
- **PRs (8):** #415, #416, #420, #423, #435, #508, #509, #555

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
- **Aage ka kadam (Hissa 2):** → 5.3
- **Code (5 files):** `bie/brain/game.py` (217 lines, chale 0/7, tests 2); `bie/brain/game_build.py` (263 lines, chale 0/8, tests 3); `bie/brain/game_runtime.py` (400 lines, chale 0/2, tests 1); `bie/brain/game_levels.py` (410 lines, chale 0/12, tests 3); `bie/brain/studio_game.py` (294 lines, chale 0/12, tests 2)
- **PRs (10):** #41, #42, #72, #132, #140, #142, #146, #155, #166, #446

### 13 Living Book (notes)

#### K102 · Living Book, studio stage 4 (studio_book.py, studio_book_player.html)

- **Maksad:** L5 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-24
- **Kyon laaya:** Navin, 18 Nov: films pehle, phir game, phir notes jo films ko sahara dein (Monsoon notes jaisa); 3 Dec: nayi film stage ki heading ke notes.
- **Kya karta:** Har sawaal/heading ke notes: film ki tasveerein, sawaal-jawab; book player.
- **Kahan use hua:** Monsoon (demo), Q14, 11.6.3 heading notes (3 Dec), 12.6 notes (Codex, 12.2 min).
- **Darja (saboot):** 2 INTEGRATED. Quality: 12.6 ke notes saade cards, 6 sawaal ek jaise (Claude ki raay): Living Book bar se door.
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** bie/brain/studio_book.py · vm_studio.heading_book, book.
- **Kya deta:** book.html.
- **Aage:** L5: bachcha bina film ke samajh le; namuna 12.4.2 (one path).
- **Aage ka kadam (Hissa 2):** → 2.5, 2.5 (2.12 ismein mila)
- **NIYAM:** N5
- **Code (1 files):** `bie/brain/studio_book.py` (169 lines, chale 2/8, tests 3)
- **PRs (4):** #166, #283, #446, #554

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
- **Aage ka kadam (Hissa 2):** → 5.3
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
- **Aage ka kadam (Hissa 2):** → 7.1, 7.3
- **Code (35 files):** `bie/toolbox/__init__.py` (15 lines, chale 0/0, tests 12); `bie/toolbox/adapters/__init__.py` (4 lines, chale 0/0, tests 3); `bie/toolbox/adapters/aero.py` (78 lines, chale 0/2, tests 1); `bie/toolbox/adapters/astro.py` (169 lines, chale 0/6, tests 3); `bie/toolbox/adapters/base.py` (115 lines, chale 0/5, tests 2); `bie/toolbox/adapters/behaviour.py` (50 lines, chale 0/2, tests 1); `bie/toolbox/adapters/biology.py` (75 lines, chale 0/2, tests 1); `bie/toolbox/adapters/blender.py` (74 lines, chale 0/4, tests 2); `bie/toolbox/adapters/chemistry.py` (110 lines, chale 0/4, tests 1); `bie/toolbox/adapters/earth.py` (244 lines, chale 0/7, tests 2); `bie/toolbox/adapters/economics.py` (62 lines, chale 0/2, tests 1); `bie/toolbox/adapters/electrical.py` (121 lines, chale 0/4, tests 1); +23 aur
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
- **Aage ka kadam (Hissa 2):** → 2.8, 7.2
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
- **Aage ka kadam (Hissa 2):** → 7.2
- **NIYAM:** E2
- **Code (1 files):** `bie/brain/molecule_real.py` (267 lines, chale 10/12, tests 3)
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
- **Aage ka kadam (Hissa 2):** → 7.4
- **Code (3 files):** `bie/brain/video/econ_graph.py` (609 lines, chale 0/51, tests 3); `bie/brain/video/models3d.py` (200 lines, chale 0/15, tests 2); `tools/models3d_stills.py` (120 lines, chale 0/3, tests 1)
- **PRs (2):** #155, #164

### 15 VM aur jobs

#### K108 · VM job runner (codex_vm.py) aur setup (deployment/codex-vm)

- **Maksad:** L12 · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-10-22 → 2026-12-24
- **Kyon laaya:** Navin ki private machine: ChatGPT Pro (Codex) aur Claude plan se kaam, public repo ke workflows kabhi nahi (Task 044, 22 Oct).
- **Kya karta:** codex-jobs branch se job padhna (har 2 min), validate (har field), argv (shell nahi), do workers saath (assembly line), paused chapter jobs, results blindtest-results par, bank aur backup sections, ganit files, Java/OPSIN fetch, tesseract. 24 Dec: job ka 'level' khaana (sirf level_profiles ke profile, sirf samajh, lesson, director, notes, game, visual, chain), Navin ki haan se (PR #559).
- **Kahan use hua:** Har VM job (Oct se ~400+ runs; 327 runs data bank mein). Level khaana: Physics keph102 ki samajh (ph1b, ph1c) NEET/JEE level par.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (27 test files).
- **Haal:** Hai. Security-sensitive: naya stage/command Navin ki haan se.
- **BIE mein kahan, kab, kaise:** tools/codex_vm.py (systemd bie-codex-poll.timer); deployment/codex-vm/setup.sh, bie-setup, bie-claude-setup, bie-vault-setup.
- **Kya deta:** Run folders (runs/vm-<id>-<stage>).
- **Aage:** One button (L12): ek job se poori kitaab; 'kaam par lagana' (TG-6 point 5).
- **Aage ka kadam (Hissa 2):** → 3.6
- **NIYAM:** W6
- **Code (1 files):** `tools/codex_vm.py` (837 lines, chale 0/23, tests 29)
- **PRs (61):** #43, #67, #77, #80, #84, #85, #106, #111, #121, #127, #133, #166, #171, #160, #185, #190, #192, #200, #207, #209, #212, #225, #226, #227, #229, #233, #239, #260, #261, #270, #271, #280, #281, #283, #286, #289, #292, #298, #301, #316 …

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
- **Aage ka kadam (Hissa 2):** → 5.4
- **Code (1 files):** `tools/vm_studio.py` (1727 lines, chale 21/59, tests 15)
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
- **Aage ka kadam (Hissa 2):** → 8.2
- **Code (2 files):** `tools/run_brain.py` (532 lines, chale 0/8, tests 6); `tools/run_blind_test.py` (361 lines, chale 0/11, tests 3)
- **PRs (23):** #37, #41, #42, #43, #45, #51, #53, #60, #67, #74, #84, #85, #94, #100, #105, #111, #118, #121, #127, #133, #134, #161, #442

### 16 Data bank aur vault

#### K111 · Data bank ka index (data_bank.py)

- **Maksad:** L10 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-16 → 2026-12-24
- **Kyon laaya:** Navin, 15 Dec (The long road): har run ka record (input, output, verdict), apne model ki neev; training default 'nahi'.
- **Kya karta:** Har run ek record: kya, kisne, kharcha, status, kahan se aaya, har file content address se, Navin ka verdict; collections (visual 179, teaching 50, …); eligibility, leak check; sirf public repo ke bahar.
- **Kahan use hua:** 327 runs, 11 verdict ke saath, 0 training ke liye; VM par private copy (bank-copy-1, bank-refresh-1).
- **Darja (saboot):** 2 INTEGRATED (VM par private copy).
- **Haal:** Hai.
- **BIE mein kahan, kab, kaise:** tools/data_bank.py · VM job section bank.
- **Kya deta:** Index (private).
- **Aage:** L10 apna model; evaluation set alag; vakil ke scope ke andar.
- **Aage ka kadam (Hissa 2):** → L.22
- **Code (1 files):** `tools/data_bank.py` (603 lines, chale 0/29, tests 2)
- **PRs (4):** #454, #457, #461, #554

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
- **Aage ka kadam (Hissa 2):** → 9.3
- **Code (2 files):** `tools/bank_backup.py` (746 lines, chale 0/40, tests 3); `tools/vault/release.py` (164 lines, chale 0/10, tests 2)
- **PRs (5):** #471, #473, #463, #476, #479

### 17 Speed, kharcha aur istemal

#### K113 · Istemal register (istemal.py, docs/roadmap/ISTEMAL.md)

- **Maksad:** L8 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-21 → 2026-12-24
- **Kyon laaya:** Navin, 21 Dec 12:11: "kya fayda hai kitabon wale kaam se courses se ... jab wo use hi na kare system jab unki jarurat ho".
- **Kya karta:** Har VM job (aur uske eyes/look/render) ne BIE ke kaunse functions chalaye, ISTEMAL.json; usse register: kya chala, kya nahi.
- **Kahan use hua:** 23 runs: bie/brain 50 modules chale (518/2,305 functions), tools 15, purane packages 2.
- **Darja (saboot):** 2 INTEGRATED (film aur tags stage).
- **Haal:** Hai. Script/khel jobs ka record VM Claude login ke baad.
- **BIE mein kahan, kab, kaise:** tools/istemal.py · har VM job ke ant mein.
- **Kya deta:** ISTEMAL.json, ISTEMAL.md.
- **Aage:** Har bani cheez ka 'wire karo ya retire karo' faisla (Hissa 2).
- **Aage ka kadam (Hissa 2):** → 5.1
- **Code (1 files):** `tools/istemal.py` (383 lines, chale 3/18, tests 1)
- **PRs (3):** #531, #532, #554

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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → 4.1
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
- **Aage ka kadam (Hissa 2):** → 4.3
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
- **Aage ka kadam (Hissa 2):** → 2.2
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
- **Aage ka kadam (Hissa 2):** → 2.2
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
- **Aage ka kadam (Hissa 2):** → 5.2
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
- **Aage ka kadam (Hissa 2):** → 7.4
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
- **Aage ka kadam (Hissa 2):** → 7.4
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
- **Aage ka kadam (Hissa 2):** → 5.2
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
- **Aage ka kadam (Hissa 2):** → 7.4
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
- **Aage ka kadam (Hissa 2):** → 1.13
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
- **Aage ka kadam (Hissa 2):** → 5.7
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
- **Aage ka kadam (Hissa 2):** → 5.7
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
- **Aage ka kadam (Hissa 2):** → 5.7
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
- **Aage ka kadam (Hissa 2):** → 5.7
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → 7.4, 6.1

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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** → 6.1, 6.2, 6.3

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
- **Aage ka kadam (Hissa 2):** → 7.1, 2.2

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
- **Aage ka kadam (Hissa 2):** → 6.4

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
- **Aage ka kadam (Hissa 2):** → 2.5 (2.12 ismein mila)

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
- **Aage ka kadam (Hissa 2):** → 7.4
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
- **Aage ka kadam (Hissa 2):** → 7.4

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
- **Aage ka kadam (Hissa 2):** → 2.6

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
- **Aage ka kadam (Hissa 2):** → 2.2, 2.3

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
- **Aage ka kadam (Hissa 2):** → 2.9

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
- **Aage ka kadam (Hissa 2):** → 1.13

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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi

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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi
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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi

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
- **Aage ka kadam (Hissa 2):** → P.1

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
- **Aage ka kadam (Hissa 2):** → 0.6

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
- **Aage ka kadam (Hissa 2):** Sirf istemal: aage ke chapter/heading mein chalta rahega, naya kaam nahi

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
- **Aage ka kadam (Hissa 2):** → 2.5, 2.6, 2.10, 2.11

### 10 Film: jaanch

#### K150 · Naam ke saath cheez: jo bola wahi likha, wahi gina, naam apne dibbe mein (bole_naam, bole_ginti, naqsha)

- **Maksad:** L3, V · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Navin ka niyam: jo cheez screen par ho uska naam ho, aur jo bola na ho woh na dikhe. 12.6 aur 12.2 ki filmon mein sabse badi galti yahi thi.
- **Kya karta:** Script kisi cheez ko kis-kis naam se bulati hai (bole_naam); line kitni cheezein ginti hai (bole_ginti); label apne dibbe se bahar na jaye, dibba chhota ho to do line (naqsha).
- **Kahan use hua:** VM ki w12 filmein (12.6a-d); film_again ki har daud.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (asli VM filmon par chala, pass filmein waisi hi).
- **Haal:** Hai (main par, PR #553).
- **BIE mein kahan, kab, kaise:** bie/brain/bole_naam.py, bole_ginti.py, naqsha.py · chhaya_film aur film_faults inhe bulate hain.
- **Kya deta:** Har cheez ke naam, ginti, label ki jagah.
- **Aage:** Nayi heading par apne aap; Naap abhyas ki 13 filmon par (12.6, 12.2) aur 3 pass filmon par; anjaan heading par nahi, Navin ka verdict baaki.
- **Aage ka kadam (Hissa 2):** → 1.1, 1.3, 4.5
- **Code (3 files):** `bie/brain/bole_naam.py` (166 lines, chale 8/9, tests 1); `bie/brain/bole_ginti.py` (113 lines, chale 3/4, tests 1); `bie/brain/naqsha.py` (304 lines, chale 13/19, tests 1)
- **PRs (1):** #553

#### K151 · Jo bola wahi dikha: disha, rang, padhne ka samay, raftaar (bola_dikha)

- **Maksad:** L3, V · **Darja:** 1 IMPLEMENTED · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Tippani 'BIE ko dimaag banana hai': jo jaanch insaan aankh se karta hai woh code kare.
- **Kya karta:** Cheez usi or jaati hai jo line kehti hai (andar, bahar, upar); line ne rang bataya to wahi rang; likha hua padhne ka samay mila; line bahut tez ya dheemi to nahi.
- **Kahan use hua:** 16 saved filmon par: galat jhanda 0; jaan-boojhkar ulti tasveer par 5 lines pakdi.
- **Darja (saboot):** 1 IMPLEMENTED, saved asli filmon par jaancha.
- **Haal:** PR #554, main par (Navin ki haan, 24 Dec 12:30).
- **BIE mein kahan, kab, kaise:** bie/brain/bola_dikha.py · film_faults ke saath.
- **Kya deta:** Line-wise kami ki list.
- **Aage:** Merge ke baad har film par. Naap abhyas ki 13 filmon par (12.6, 12.2) aur 3 pass filmon par; anjaan heading par nahi, Navin ka verdict baaki.
- **Aage ka kadam (Hissa 2):** → 4.4, 4.5, 4.6
- **Code (1 files):** `bie/brain/bola_dikha.py` (153 lines, chale 0/12, tests 1)
- **PRs (1):** #554

### 17 Speed, kharcha aur istemal

#### K152 · Kharche ka naap: har heading ka token, minute, hafte ka hissa (naap)

- **Maksad:** L9 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Navin (23 Dec): naap shuru se chalu rahe, taaki pata chale kaam sasta ho raha hai ya nahi.
- **Kya karta:** Har VM run ke likhe hue kharche se ek table: script, chhaya, film, game, notes alag; lakshya ke saamne; dobara chale runs alag.
- **Kahan use hua:** 12.6: 12.4 crore token, 349 minute, hafte ka 4.8 %; 12.2: 9.8 crore, 293 minute.
- **Darja (saboot):** 2 INTEGRATED (asli runs ke record padhta hai).
- **Haal:** Hai (main par, PR #553).
- **BIE mein kahan, kab, kaise:** tools/naap.py
- **Kya deta:** Table aur json.
- **Aage:** Har heading ke baad (3.5); B2 ka aadhaar.
- **Aage ka kadam (Hissa 2):** → 3.5
- **Code (1 files):** `tools/naap.py` (238 lines, chale 0/16, tests 1)
- **PRs (2):** #553, #554

#### K153 · Purani filmein aaj ke code se dobara, aur teen alag set (film_again, teen_set)

- **Maksad:** L9 · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Navin (23 Dec): mehenga test har badlav par nahi; abhyas, regression aur anjaan set alag rahein.
- **Kya karta:** Saved VM runs se film ka form 20 second mein dobara banta hai, AI ke bina; galtiyan kism se gin kar pehle aur baad; anjaan set ko chhoone se mana karta hai.
- **Kahan use hua:** 24 Dec ko 40 se zyada daud; isi se 391 → 116 naapa.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (asli runs par).
- **Haal:** Hai (main par, PR #553).
- **BIE mein kahan, kab, kaise:** tools/film_again.py; bie/brain/teen_set.json
- **Kya deta:** Kism-wise ginti, dobara bani film.html.
- **Aage:** Har film-code badlav se pehle aur baad.
- **Aage ka kadam (Hissa 2):** → 3.5, 1.11
- **Code (1 files):** `tools/film_again.py` (260 lines, chale 0/11, tests 2)
- **PRs (2):** #553, #554

### 04 Samajh aur naksha

#### K154 · Har cheez ka ek hi id (pehchaan)

- **Maksad:** L4, L5, L6 · **Darja:** 1 IMPLEMENTED · chala (21 Dec se) · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Navin (23 Dec): film, game, Living Book aur tutor shuru se ek hi model aur ek hi id se judein.
- **Kya karta:** 'Ubiquinol', 'UQH₂' aur 'reduced ubiquinone' ek hi cheez; kosh mein ids, chhaya likhte waqt hi lag jaate hain; film, game aur notes wahi id rakhte hain.
- **Kahan use hua:** 12.2, 12.6 ki saved chhaya par.
- **Darja (saboot):** 1 IMPLEMENTED, tests ke saath.
- **Haal:** PR #554, main par (Navin ki haan, 24 Dec 12:30).
- **BIE mein kahan, kab, kaise:** bie/brain/pehchaan.py, pehchaan.json
- **Kya deta:** Har cheez ka id.
- **Aage:** Merge ke baad agle VM run se; naya vishay aaye to kosh badhega.
- **Aage ka kadam (Hissa 2):** → L.18
- **Code (1 files):** `bie/brain/pehchaan.py` (202 lines, chale 7/15, tests 2)
- **PRs (1):** #554

#### K155 · Saanjha model: prakriya ka chalta saancha (saancha), uska page aur BIE ka use khud likhna

- **Maksad:** L4, L5, L6, V · **Darja:** 1 IMPLEMENTED · chala (21 Dec se) · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Navin (23 Dec): vigyaan ki jaanch Biology se hi reusable bane, aur film, game, notes, tutor ek hi model se chalein.
- **Kya karta:** 12.4.2 (ETS) ke 6 kadam: har kadam kya leta, kya deta, kahan; atom, charge aur electron har kadam par barabar; 'machine band ho to kya hoga'; kitab aur naye number (3 aur 2.5 ATP) ka farak. Dhaancha jaana-pehchaana hai (Petri net), aavishkaar nahi. BIE khud model likhe uska VM stage bhi bana.
- **Kahan use hua:** 'ETS ka chalta model' page Navin ke liye (model Claude ne likha); 24 Dec ko BIE ke VM writer ne 12.4.2 ka model khud likha (job m1-saancha-1242).
- **Darja (saboot):** 1 IMPLEMENTED, ek live run ke saath: asli kitaab ki 12.4.2 lines se BIE ke writer ka model, code jaanch 0 galti (doosre round mein); Claude ke model se 6/6 kadam, ginti 5/6 (fark sirf aadhaar: kitaab ka 2H⁺ aadhe O₂ par). Kisi film ya game ne abhi ise nahi chalaya, isliye INTEGRATED nahi.
- **Haal:** PR #554, main par (Navin ki haan, 24 Dec 12:30).
- **BIE mein kahan, kab, kaise:** bie/brain/saancha/, tools/saancha_page.py, tools/vm_claude_saancha.py (stage saancha)
- **Kya deta:** Model json, hisaab, what-if, page.
- **Aage:** Milaan (mel) mein aadhaar samjhe (aadha O₂ ya poora); har round ki galtiyan run mein rakhi jayein; agle namune ke chapter ka model BIE khud likhe (2.9, 8.1).
- **Aage ka kadam (Hissa 2):** → 2.2, 2.9
- **Code (4 files):** `bie/brain/saancha/__init__.py` (295 lines, chale 0/21, tests 10); `bie/brain/saancha/likho.py` (151 lines, chale 4/7, tests 1); `tools/saancha_page.py` (52 lines, chale 1/2, tests 1); `tools/vm_claude_saancha.py` (368 lines, chale 3/8, tests 1)
- **PRs (2):** #554, #555

### 12 Game (khel)

#### K156 · Model ke apne sawaal: jawab model khud chal kar nikaalta hai (sawaal)

- **Maksad:** L4, L5 · **Darja:** 1 IMPLEMENTED · chala (21 Dec se) · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Game aur practice ke sawaal ka jawab galat na ho; naya sawaal bina AI ke bane.
- **Kya karta:** 'Yeh ruk jaye to kaunsa kadam chalta rahega?', 'yeh kahan se aaya?' jaise sawaal; sahi jawab model chalakar, galat vikalp model ki hi doosri cheezein.
- **Kahan use hua:** 12.4.2 ke 22 sawaal, 'ETS ka chalta model' page par.
- **Darja (saboot):** 1 IMPLEMENTED, tests ke saath.
- **Haal:** PR #555, main par (Navin ki haan, 24 Dec 12:30).
- **BIE mein kahan, kab, kaise:** bie/brain/saancha/sawaal.py
- **Kya deta:** Sawaal, vikalp, jawab, kaaran.
- **Aage:** 12.4.2 ke game mein (2.4).
- **Aage ka kadam (Hissa 2):** → 2.4
- **Code (1 files):** `bie/brain/saancha/sawaal.py` (161 lines, chale 9/11, tests 1)
- **PRs (1):** #555

### 09 Film: player, look aur render

#### K157 · Line par tap: 'Kyun aur kaise?' ki kadi (kadi)

- **Maksad:** L3, L5 · **Darja:** 1 IMPLEMENTED · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Navin (22 Dec): why-how chain script aur chhaya mein; learner ko pata chale cheez kahan se aayi.
- **Kya karta:** Film ruk kar batati hai: is line mein kya hua, kisne kiya, kahan se aaya, kahan gaya, kyun. Jawab model se, AI se nahi.
- **Kahan use hua:** 12.4.2 ki do script ki 479 lines: 67 ko kadi, unmein 2 galat (Claude ki aankh se).
- **Darja (saboot):** 1 IMPLEMENTED; haath se bane page par chala, asli film mein nahi.
- **Haal:** PR #555, main par (Navin ki haan, 24 Dec 12:30).
- **BIE mein kahan, kab, kaise:** bie/brain/saancha/kadi.py; studio_player.html ka button
- **Kya deta:** Line ka chhota card.
- **Aage:** 12.4.2 ki film mein (2.10, 2.11).
- **Aage ka kadam (Hissa 2):** → 2.10, 2.11
- **Code (1 files):** `bie/brain/saancha/kadi.py` (132 lines, chale 0/10, tests 1)
- **PRs (1):** #555

### 23 Navin ke verdict aur faisle

#### K158 · Heading ka ek page: filmein, game, notes, kharcha aur faisle ka box (heading_page)

- **Maksad:** V · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Navin ek link khole aur heading ka sab dekh kar wahin faisla de.
- **Kya karta:** Har hissa jaise run ne chhoda waisa hi; BIE ki apni jaanch ki baaki kami; Paas / Theek karo aur likhne ki jagah; faisla page mein bachta hai aur Claude padhta hai.
- **Kahan use hua:** 12.6 ka page (24 Dec).
- **Darja (saboot):** 2 INTEGRATED (12.6 ke asli runs se bana).
- **Haal:** PR #554, #556, main par (Navin ki haan, 24 Dec 12:30).
- **BIE mein kahan, kab, kaise:** tools/heading_page.py
- **Kya deta:** Ek private page.
- **Aage:** Har heading ke ant mein (2.13, 1.13).
- **Aage ka kadam (Hissa 2):** → 2.13, 1.13
- **Code (1 files):** `tools/heading_page.py` (221 lines, chale 0/7, tests 1)
- **PRs (2):** #554, #556

### 09 Film: player, look aur render

#### K159 · Molecule ka badlav atom dar atom (badle, milao): kya bacha, kya gaya, kya aaya

- **Maksad:** L3, L5 · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Navin (24 Dec 08:05): bachche ko apni aankhon se dikhe kya badla, kya bacha, kaise badla aur alag molecules alag jagah kyun jaate hain.
- **Kya karta:** Ek molecule doosre mein badle to engine ab chamak mein adla-badli nahi karta: dono ke saanjhe atom (RDKit MCS) apni jagah rehte aur gine jaate (carbon 1, 2, 3); jo group jaata (NH₂) apne naam ke saath nikalta; jo aata (O) usi jagah aata jahan purana tha; naam badalta; zaroorat ho to apne station tak jaata. Ek line ke do badlav alag-alag; tulna line par dono agal-bagal. Kitaab jaisa seedha chitra. Aisomer aur ek se doosre ko group dena (ATP ka phosphate glucose ko) abhi purane raaste par.
- **Kahan use hua:** 12.6 film C ka amino acid hissa (24 Dec), purana aur naya page par; 12.2 aur 12.6 ki 6 aur filmon ki kuch lines par bhi chalta hai (screen par nahi dekha).
- **Darja (saboot):** 2 INTEGRATED (12.6c ke asli run se, BIE code ne banaya); Navin ka verdict baaki.
- **Haal:** PR #557, main par (Navin ki haan, 24 Dec 12:30).
- **BIE mein kahan, kab, kaise:** bie/brain/molecule_badlaav.py; chhaya_film.atom_by_atom; studio_player.html (badle, milao, manch)
- **Kya deta:** Film ka form aur player.
- **Aage:** Har film jisme ek molecule doosre mein badle.
- **Aage ka kadam (Hissa 2):** → 2.3, 2.9
- **Code (1 files):** `bie/brain/molecule_badlaav.py` (315 lines, chale 0/16, tests 1)
- **PRs (1):** #557

### 04 Samajh aur naksha

#### K160 · Amino acid raaste mein kaise aate: code se bana model (saancha amino)

- **Maksad:** L4, L5, L6 · **Darja:** 3 TECHNICALLY VERIFIED · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Navin (24 Dec): alag molecules alag jagah kyun; scientific model shuru se.
- **Kya karta:** Amino acid ka NH₂ hate aur C=O aaye to jo bachta hai woh raaste ka kaunsa molecule hai, yeh chemistry tay karti hai (banawat ka milaan); har kadam ke atom aur charge barabar (H₂O, NAD⁺, NH₃, NADH, H⁺ ke saath). Kisi ne haath se model nahi likha.
- **Kahan use hua:** 12.6 ki chhaya ke teen amino acid.
- **Darja (saboot):** 3 TECHNICALLY VERIFIED (jaanch 0 galti).
- **Haal:** PR #557, main par (Navin ki haan, 24 Dec 12:30).
- **BIE mein kahan, kab, kaise:** bie/brain/saancha/amino.py
- **Kya deta:** Model json.
- **Aage:** Game aur tutor ke 'agar' sawaal (2.4, 2.6).
- **Aage ka kadam (Hissa 2):** → 2.2, 2.4
- **Code (1 files):** `bie/brain/saancha/amino.py` (120 lines, chale 0/5, tests 1)
- **PRs (1):** #557

### 09 Film: player, look aur render

#### K161 · Film ruk kar poochhe: 'pehle socho' aur 'ulta socho' (socho)

- **Maksad:** L4, L5 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-07 → 2026-12-24
- **Kyon laaya:** Navin ka pass criterion (24 Dec): film dekh kar concept samjhoon, kaaran bata sakun, naye example par laga sakun.
- **Kya karta:** Agle amino acid ka badlav dikhne se pehle film poochhti hai ki woh kahan jayega; aakhir mein ulta: station par NH₂ lage to kaun sa amino acid. Jawab model se; tap par sahi-galat aur kaaran; tap na ho to 14 s baad khud.
- **Kahan use hua:** 12.6 film C ka naya hissa.
- **Darja (saboot):** 2 INTEGRATED; asli bachchon par nahi.
- **Haal:** PR #557, main par (Navin ki haan, 24 Dec 12:30).
- **BIE mein kahan, kab, kaise:** chhaya_film.socho_lagao; studio_player socho card
- **Kya deta:** Sawaal card.
- **Aage:** Har model wali film (2.4, 2.4 (L.14 ismein mila)).
- **Aage ka kadam (Hissa 2):** → 2.4, 2.4 (L.14 ismein mila)
- **Code (1 files):** `bie/brain/chhaya_film.py` (7042 lines, chale 186/277, tests 15)
- **PRs (46):** #330, #331, #332, #333, #337, #339, #340, #341, #343, #344, #345, #346, #351, #358, #359, #361, #384, #387, #388, #391, #365, #366, #367, #369, #370, #371, #377, #381, #392, #393, #399, #409, #410, #411, #412, #525, #531, #532, #534, #536 …

#### K162 · Film ka ek hissa alag se chalana (film_hissa)

- **Maksad:** V · **Darja:** 2 INTEGRATED · **Tareekh:** 2026-12-24 → 2026-12-24
- **Kyon laaya:** Navin (24 Dec): purana aur naya sequence saath mein dikhao.
- **Kya karta:** Poori film wahi rehti hai, sirf chuni lines chalti hain; do filmon ke wahi lines agal-bagal dekhe ja sakte hain; tutor aur Living Book bhi kisi hisse par seedha bhej sakenge.
- **Kahan use hua:** 12.6c ka amino acid page.
- **Darja (saboot):** 2 INTEGRATED.
- **Haal:** PR #557, main par (Navin ki haan, 24 Dec 12:30).
- **BIE mein kahan, kab, kaise:** tools/film_hissa.py; studio_player F.hissa
- **Kya deta:** Film page.
- **Aage:** Review aur 'kisi bhi kadam tak' (2.3).
- **Aage ka kadam (Hissa 2):** → 2.3
- **Code (1 files):** `tools/film_hissa.py` (60 lines, chale 0/3, tests 1)
- **PRs (1):** #557

### 04 Samajh aur naksha

#### K163 · Ek chaal, har roop: gati model (saancha gati, bie.gati/1)

- **Maksad:** L1, L4, L5 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-12-24 → 2026-12-25
- **Kyon laaya:** Navin (24 Dec 13:57): pehla chapter Physics ka Motion in a Straight Line; PH-1: chaal aur graph saath chalein. Kitabon ke kaam (keph102, 'One function, many views') ki seekh: screen ki cheez, x–t, v–t, a–t graph, kitaab ki table aur bole gaye number ek hi chaal se aayein.
- **Kya karta:** Har chalti cheez ki chaal tukdon mein (polynomial ya x0, v0, a), number poore bhinn (0.08 t³ par t = 4 → 5.12 hi). Code se: x, v, a kisi bhi pal; graph aur film ke namune; Table 2.1 ki ghatti Δt wali secant table; nikalo (ausat velocity aur chaal, doori, visthapan v–t ke neeche ka kshetra, kab pahunchi, sabse upar, ek se doosre ki velocity); jaanch (units, jod, x aur v ke jhatke, kitaab ke facts 1% mein ya chhoot ke saath).
- **Kahan use hua:** Physics keph102: Table 2.1 (3.92, 3.86, 3.845, 3.8402, 3.840002) test mein; 2.1, 2.2 aur 2.4 ke model (do trainein, pul, car, vastu, gend, ruler) main par (PR #572), jaanch 0 galti; 2.1 ka model 3D rail duniya ki trainein chalata hai.
- **Darja (saboot):** 2 INTEGRATED (3D rail duniya ki har train isi se, PR #572); film mein namuna chal raha.
- **Haal:** PR #560 aur #572, main par (24 aur 25 Dec): lambai, pichhla_sira, script ke number (likha) bhi jaanch mein.
- **BIE mein kahan, kab, kaise:** bie/brain/saancha/gati.py (lao, tukde, x, v, a, namune, secant_table, nikalo, jaanch, kitab_rows)
- **Kya deta:** Chaal ka data, graph ke namune, sawaalon ke jawab, jaanch ki suchi.
- **Aage:** Physics film ka graph aur chaal ek data se (7.1), game ke 'agar' sawaal (2.4); BIE khud model likhe (2.9).
- **Aage ka kadam (Hissa 2):** → 7.1, 2.4
- **NIYAM:** PH-1
- **Code (1 files):** `bie/brain/saancha/gati.py` (521 lines, chale 11/36, tests 8)
- **PRs (2):** #560, #572

### 05 Script

#### K164 · Physics Chapter 2 (keph102): samajh, naksha aur scripts, pehla chapter end to end

- **Maksad:** L2, L8 · **Darja:** 2 INTEGRATED
- **Kyon laaya:** Navin (24 Dec 09:57 aur 13:57): chapter dar chapter, har heading end to end; pehla chapter Physics Class 11 Ch 2, NEET/JEE level (S-19, PH-1).
- **Kya karta:** VM jobs: samajh ph1b (47.6 minute, 289 item, 14/14 page) aur ph1c (19.9 minute, sahi 7 hisse); naksha ph2b (4 filmein, 2.1–2.4); scripts: 2.1 naya (ph3) aur lean (ph3c), sudhari B (ph3f, dono AI ke review se), 2.2 (ph4, 0 galti, ~32 minute bolna), 2.4 (ph5, 1 chhoti galti, ~50 minute bolna); 2.3 teen writer se (ph6a, ph6b, ph6c: 40–51 minute job, har ek 84–92 lakh token, bolne mein 37–39 minute).
- **Kahan use hua:** Navin aur dost ne 2.1 padhi (A aur B); ChatGPT aur Gemini ke review (B 8.1 aur 8.2, A 7.5 aur 7.0). Script ke page Navin ke liye.
- **Darja (saboot):** 2.1 ki script 5 FOUNDER ACCEPTED (Navin, 25 Dec 10:23: '2.1 ki sudhari b passed'); 2.2, 2.3, 2.4 abhi 2 INTEGRATED.
- **Haal:** 2.3 ki teeno scripts bani (25 Dec); Astra ke do andhe review dono Y (naya writer jaisa hai, ph6a): 8.5 aur 8.6, X (naya + kitaab ki lines file mein) 8.1 aur 8.1, Z (lean) 7.9 aur 8.2; Navin ka verdict bhi Y, sudhaar aur lean ki khoobi ke saath: fix job ph6f (24.9 minute, 6.8 M token, 30 named lines se 49 nayi, guard theek, ~44 minute bolna); page Navin ko, verdict baaki.
- **BIE mein kahan, kab, kaise:** tools/codex_vm.py (level), tools/vm_claude.py (fresh, lean, layout, fixes), bie/brain/reading.py, bie/brain/studio_script.py
- **Kya deta:** Chapter map, naksha, har heading ki script (script.json, SCRIPT.md).
- **Aage:** 2.1 par verdict ke baad tags, film, game, notes (8.1); sasta writer chunna (3.1); Physics film ki disha (7.1).
- **Aage ka kadam (Hissa 2):** → 8.1, 3.1, 7.1
- **NIYAM:** S-19, PH-1, S-12

### 07 Film

#### K165 · 3D rail duniya (scene3d set rail): gati model se chalti trainein

- **Maksad:** L5, L7 · **Darja:** 2 INTEGRATED · chala (21 Dec se) · **Tareekh:** 2026-11-19 → 2026-12-25
- **Kyon laaya:** Navin (25 Dec 12:34 aur 13:17): ek 3D duniya jo film, game, living book aur tutor saath istemal karein; 3D wahan jahan behtar samjhaye (physics, geography, history, polity); card: 'Pehle chhota namuna, dono tareeke'.
- **Kya karta:** Code se bani duniya: patriyan aur sleeper, khet, ped aur khambe (chaal dikhane ko), nadi par pul, nishaan; trainein ya bindu (point object) jinki jagah har frame par gati model se; camera train mein baithe (pos_on) ya use dekhe (at_on), apna fov; khidki ka frame, kahani ki ghadi, line ke shabd, naam aur train ki asli lambai ki patti screen par (door se padhne layak); jis train mein camera ho woh nahi dikhti.
- **Kahan use hua:** Film jobs ph9d (80.8 minute; 4 shot 3D: r1, r2, r3, st1) aur ph9e (108.3 minute; 3 shot 3D: upar, asli-train, pul; VM ka MP4 khaali, cloud mein dobara bana) beside ph8d aur ph8e (abhi ka tareeka; ph8e mein pul par train hili hi nahi); andha namuna Navin ko (P/Q, R/S).
- **Darja (saboot):** 2 INTEGRATED (film path: scene3d.html → film_3d → vm_studio.scene_clips → film); Navin ka verdict baaki.
- **Haal:** PR #572, main par (25 Dec).
- **BIE mein kahan, kab, kaise:** bie/brain/scene3d.html (set rail), bie/brain/studio_film.py (_rail_problems, rail_paths), tools/film_3d.py
- **Kya deta:** Har line ke 3D frames (webp), film mein clip.
- **Aage:** Andha namuna k6/k8 ka nateeja (7.1); kirdaar-namuna (Blender se, phone par live); player mein live 3D (2.3).
- **Aage ka kadam (Hissa 2):** → 7.1, 2.3
- **NIYAM:** PH-1
- **Code (1 files):** `bie/brain/studio_film.py` (4880 lines, chale 114/177, tests 30)
- **PRs (80):** #166, #169, #174, #175, #176, #177, #178, #179, #181, #183, #188, #190, #194, #196, #199, #200, #201, #202, #203, #204, #205, #206, #207, #209, #210, #211, #212, #213, #223, #237, #245, #249, #250, #252, #253, #255, #256, #259, #260, #262 …

### 10 Film: jaanch

#### K166 · Chaal ki ek jaanch: chhaya ki kriya, line ka English, har kriya ke saare roop code se

- **Maksad:** L5, L7 · **Darja:** 3 TECHNICALLY VERIFIED · chala (21 Dec se) · **Tareekh:** 2026-12-03 → 2026-12-24
- **Kyon laaya:** Navin (25 Dec 16:40): 'itne basic kaam ... failna judna tutna dabna'; 17:10: film dub hui to Hinglish shabd nahi pehchane jaayenge, script ka English version kaam aayega.
- **Kya karta:** Niyam E8 aur E2 (line chaal ki baat kare tabhi cheez chale) ek hi jaanch se: chhaya ki kriya, line ka English (english.json, har film mein), 80 Hinglish kriyaon ke saare roop code se (gir → gira, giri, girte, girega, gir raha, gir chuka), 'tez/dheemi ho-', 'chakkar laga-', gati ke shabd, kosh ke parivaar aur purani suchi; uddharan mein likhe shabd aur 'kaam aayenge' chaal nahi.
- **Kahan use hua:** Physics 2.1 aur Biology 12.2, 12.6 ki chhaya; 2.1 ki chaar filmein (E8/E2 0 → 0).
- **Darja (saboot):** 3 TECHNICALLY VERIFIED: chaal wali lines jo chhoot rahi thi 35 → 0 (Physics 2.1), 34 → 0 aur 34 → 0 (Biology); 22 test files theek.
- **Haal:** PR #575 (25 Dec).
- **BIE mein kahan, kab, kaise:** bie/brain/kriya_kosh.py (speaks_of_moving), studio_film.speaks_of_moving, tools/film_check.py (with_said), tools/film_build.py
- **Kya deta:** Line chalti hai ya nahi, kis wajah se.
- **Aage:** Agli filmein (7.1); kosh ke Hinglish roop bhi code se (7.1).
- **Aage ka kadam (Hissa 2):** → 7.1
- **NIYAM:** E8, E2
- **Code (2 files):** `bie/brain/kriya_kosh.py` (174 lines, chale 6/9, tests 2); `tools/film_check.py` (253 lines, chale 7/11, tests 6)
- **PRs (12):** #281, #280, #290, #285, #286, #297, #343, #383, #409, #411, #459, #553

### 21 Kitabon aur courses ka kaam

#### K167 · Taiyaari ki jaanch, film se pehle: kitabon ke ideas BIE ke kits se

- **Maksad:** L5 · **Darja:** 2 INTEGRATED
- **Kyon laaya:** Navin (25 Dec 16:55): 'to tumne kitabon aur courses wale kaam ke dauran kya kiya tha yaad hai na'; 9 Dec ki TAIYAARI ne 2.1 ki do trainein kami batayi thi.
- **Kya karta:** 18 kits ki ek table (state: hai, aadha, nahi; kahan; bulane wale shabd); chapter ke ideas ek baar kits se jode; code ginta hai kitne dikh sakte, kaunsa kit sabse zyada kholega; chhaya ki har line ke shabd se kami wale kit.
- **Kahan use hua:** Physics keph102: 22 ideas, aaj 5 dikh sakte (9 Dec ko 3), aadhe 3, nahi 14; sabse badi kami gati model se x–t / v–t graph (8 ideas); 2.1 ki chhaya ki 215 lines mein 12 ko kami wala kit, 58 ko aadha.
- **Darja (saboot):** 2 INTEGRATED (asli chapter aur chhaya par report).
- **Haal:** PR #576 (25 Dec).
- **BIE mein kahan, kab, kaise:** bie/brain/taiyaari.py, bie/brain/taiyaari_kits.json, tools/taiyaari_check.py
- **Kya deta:** Chapter ki taiyaari report.
- **Aage:** Har naye chapter se pehle (8.1); Astra ke kits ka kram (2.3).
- **Aage ka kadam (Hissa 2):** → 8.1, 2.3
- **Code (2 files):** `bie/brain/taiyaari.py` (112 lines, chale 0/7, tests 1); `tools/taiyaari_check.py` (65 lines, chale 0/4, tests 1)

### 09 Film: player, look aur render

#### K168 · Cheezon ke card (vastu): ek cheez, code se har avastha; aur photo-look manch

- **Maksad:** L1, L3, L5 · **Darja:** 2 INTEGRATED
- **Kyon laaya:** Navin (26 Dec 21:22): library ka asli kaam states aur properties hain, code se, bina AI (tag id); 23:20: film mein chitra jaisa roop nahi (PH-8). 2.2b ki dono review: 'Δt patti sikud nahi sakti'.
- **Kya karta:** Card = data ki file (properties hadd ke saath, banao, naksha, jagah, avastha, HOLD); cheez doosri ke number par khadi hoti hai (bindu number line par, jeeva graph par), 'jod' se number ek hi sach se; film ke tay form mein duniya (cheezein) aur badlo; banne se pehle jaanch: frame se bahar, shabd par shabd, hadd, heading ke model se bahar ki rekha. Manch: ek photo ki jagah par gati model se chalti cheezein.
- **Kahan use hua:** 20 card (number line, patti, bindu, nishaan, meter, teer, bhaag, ghadi, graph, vakra, jeeva, tukde, area, tikona, leti, dabba, table; aur asli roop wale stoma, carrier protein, beaker). BIE ke apne run mein pehli baar (2.2b, job ph20-a): pehli nazar mein 18 galti se 11; card wale hisse mein 5 se 1. Ginti: Ch 2 ki 1313 lines mein 712 (54%) naap wali duniya mein. 2.2b ki limit wali 9 lines ki Claude ki jhalak: pehli nazar mein 15 galti, code sudharne ke baad 2 (BIE run nahi).
- **Darja (saboot):** 2 INTEGRATED (2.2b, jobs ph20-a aur ph21-a; baaki card abhi sirf bane hain); manch 2 INTEGRATED.
- **Haal:** PR #596, main par (27 Dec): card, engine, tay form mein; asli roop (dial, stoma) PR #597; table, beaker, carrier, chord ka band hona PR #599; board PR #601; teer shabdon se door, number bolte hi badlav PR #602; atom asli ball jaisa PR #605; aawaz ki ghadi (cheez usi shabd par) PR #608; sadak drishya ka form hamesha likha jaaye, chalti car ruki na gini jaaye PR #615.
- **BIE mein kahan, kab, kaise:** bie/brain/vastu.py; bie/brain/vastu_card/; bie/brain/manch.py; studio_player.html (things, stage); tools/vm_claude_film.py (karo_task, lay_things); tools/film_manch.py
- **Kya deta:** Film ki naap wali duniya, bina Codex ki tasveer aur bina jagah wale AI kadam ke.
- **Aage:** Aakhri do test filmein (ph24-a 2.2d: 28 galti, had 6; ph24-b 2.2f: 12, had 8) had par nahi aayin. Pehle capability: shabd ki khaali jagah, ruki line ki jaanch plan par, form ko padhkar cards chalane wala code (Step 3).
- **Aage ka kadam (Hissa 2):** → 7.1, 2.9
- **NIYAM:** PH-3, PH-8
- **Code (6 files):** `bie/brain/vastu.py` (757 lines, chale 0/47, tests 2); `bie/brain/manch.py` (1454 lines, chale 0/43, tests 4); `bie/brain/samay.py` (160 lines, chale 0/9, tests 1); `bie/brain/goli.py` (62 lines, chale 0/3, tests 1); `tools/film_manch.py` (117 lines, chale 0/5, tests 1); `tools/vastu_tasveer.py` (204 lines, chale 0/6, tests 2)

### 05 Script

#### K169 · Navin ki Hinglish (S-21): pehle English, phir wahi baat Hinglish mein; bani film naye shabd leti hai

- **Maksad:** L2, L7 · **Darja:** 2 INTEGRATED
- **Kyon laaya:** Navin (27 Dec 10:30): Hinglish ki shikayat; 11:30: 'mujhe exact wahi chahiye aise hi Hinglish se mera matlb YHI tha'.
- **Kya karta:** Writer har line pehle saadi English mein, phir Hinglish mein wahi science ke shabd rakhkar. Code dekhta hai: do matlab wale shabd (maan, mudna, dar, khadi), English ka science word Hinglish mein chhoota, ek English word ka ek hi ling, facts aur screen par bhi. Bani hui film sirf badli lines ki aawaz banati hai; hisse, chhaya aur line number wahi rehte hain.
- **Kahan use hua:** Physics 2.1, 2.2, 2.3, 2.4 ki 305 lines badli (jobs ph25-a se ph25-e); 2.2d aur 2.2f par 20 badli lines, nayi tasveer 0, ek film par ~1.4 minute.
- **Darja (saboot):** 2 INTEGRATED (chaar asli scripts aur do filmein). Nayi heading par writer ka kaam abhi naapa nahi.
- **Haal:** PR #611 aur #614, main par (27 Dec).
- **BIE mein kahan, kab, kaise:** bie/brain/shabd.py, bie/brain/do_matlab.json, bie/brain/naye_shabd.py; tools/vm_claude_film.py (planned_cuts, reworded)
- **Kya deta:** Galat shabd ki suchi writer ko; film ke liye badli lines.
- **Aage:** Baaki 856 lines ki English, ling ek karna, 2.4 ka ek 'maan' (Step 2); doosra reader jo sirf Hinglish se English likhe (7.1).
- **Aage ka kadam (Hissa 2):** → 7.1, 8.1
- **NIYAM:** S-21
- **Code (2 files):** `bie/brain/shabd.py` (155 lines, chale 0/12, tests 1); `bie/brain/naye_shabd.py` (135 lines, chale 0/7, tests 1)

## Hissa 2: aage ka kaam (minute level)

**Lakshya:** Class 11 Biology jitni kitaab end to end (script, film, game, Living Book notes, tutor, bhashaein, sawaal) Navin ki quality par; hafte ke token ka ≤50% (best 30%), ≤72 ghante (best 48), aaj ke ek setup par (ek VM, VM Claude, Codex). Navin, 21 Dec 10:08. 24 Dec (Navin 09:57): raasta chapter dar chapter, har heading end to end, 50 chapter, vishay baari-baari (Biology, Physics, Chemistry, Economics, Geography, Maths, History, Polity); pehla chapter Physics Class 11 Ch 2 (13:57).

**Raasta (ROADMAP 21 Dec):** R0 abhi → R1 12.6 poori → J film ki jaanch → R2 12.4.2 ke namune → S budget tak tezi → R3 kitab, courses, saancha-kit → Z safai → R4 doosre vishay 2-2 chapter → R5 production. Har kadam ka kram number neeche hai; L (research) aur P (rakhe vichaar) sirf jab unka mauka aaye; M wale kadam doosre kadam mein mil gaye.

Ek heading ka budget (aaj naapa vs lakshya ka hissa; lakshya ka bantwara Claude ka hai, abhi naapa nahi):

| Hissa | Aaj (12.6, 21 Dec) | Lakshya ka hissa | Kaun se kadam ghatayenge |
|---|---|---|---|
| Script | 8.5–14.9 M, 32–51 min (naya writer; Physics 2.1–2.4 sabse upar); lean 2.3–4.4 M (Physics 2.1, 12.4.1) | ≤1.2 M, ≤4 min | 3.1, 3.7, L.19, 2.15 |
| Chhaya | 2.2 M, ~28 min | ≤0.5 M, ≤2 min | 3.7, 2.1, 2.10 |
| Film (saare hisse) | 98.7 M (saaf run ~55–60 M), ~2 ghante 40 min | ≤1.5 M, ≤5 min | 2.2, 2.3, 6.8, 3.2, A.7, A.1, 1.16, 3.4, A.3 |
| Game | 24.0 M, ~56 min | ≤0.5 M, ≤2 min | 2.4, 3.3 |
| Living Book notes | Codex, ~12 min | Claude 0, ≤2 min (code se) | 2.5 |
| Kul ek heading | ~133 M (hafte ka ~5%), ~5 ghante | ~3.7 M (~0.14%), ~15 min | 3.5 har run naapta hai; 3.6 do workers saath |

**Raasta 2: kaam karne ka kram** (Navin, 23 December 2026, 23:09: "Raasta 2 approved hai. Raasta 1 ko detailed master task register ke roop mein preserve rakhna, taaki koi purana kaam chhoote nahi."):

| Hissa | Kadam, isi kram mein | Kab poora |
|---|---|---|
| B0 Neev: naap, teen set, saanjha model aur ids | 0.1 0.3 0.4 0.2 3.5 4.1 L.18 2.2 9.1 | Har run ka token/samay/% ek table mein; teen set likhe; ek model file ke ids chaaron hisse padhein |
| B1a Biology: galtiyan kism se + jaanch | 1.1 1.2 1.3 1.4 1.5 1.6 1.7 1.8 1.9 1.10 1.15 4.4 4.5 4.6 4.7 3.4 1.11 2.13 1.13 | 12.6 ki filmon par galti ki badi kismein ghati; golden par koi naya alarm nahi; filmein ek baar dobara bani aur Navin ne dekhi |
| B1b Biology: 12.4.2 par har capability, BIE khud banaye | 2.1 2.10 2.14 4.3 6.7 4.2 2.3 2.11 2.4 2.5 2.6 2.17 2.18 2.7 2.8 2.16 2.9 | Har hissa BIE ke apne job se bana aur Navin ka verdict pass |
| B1c Pass ka darwaza: ek anjaan heading, ek hi run | 1.12 | Anjaan heading par rokne wali galti 0 aur Navin ka verdict; phir production shuru karne ka card |
| B2 Sasta aur tez, quality ke taale ke saath | 3.1 3.7 3.2 3.3 2.15 A.7 A.1 1.16 A.3 | Heading ka kharcha lakshya ke andar, ya naapa hua sabse kam aur uska kaaran; regression set waisa hi |
| B3 Poora chapter: 11, phir 13 | 3.6 A.4 8.6 6.1 6.6 6.8 6.3 A.2 | Dono chapter poore bane; samay, token, Navin ka review samay naapa |
| B4 Biology production (Navin ka card; B1c ke baad kabhi bhi) | 9.3 A.6 L.22 9.2 8.1 8.5 8.3 | Chapter dar chapter ban raha hai |
| V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar | 6.2 6.5 7.1 7.2 7.3 7.4 6.4 8.2 8.4 A.5 | Us vishay ka anjaan heading pass, phir 2 poore chapter naape |
| S Saath-saath, jab jagah ho | 0.6 5.1 5.2 5.3 5.4 5.5 5.6 5.7 5.8 0.7 | Kaam band ya faisla likha |
| L Jab mauka aaye (research, optional) | 0.5 P.1 L.1 L.2 L.3 L.4 L.5 L.6 L.8 L.10 L.11 L.15 L.16 L.19 L.20 L.21 L.23 L.25 L.26 L.29 L.30 L.31 | Nateeja register mein |

| Raasta | Kadam | Chhote kadam | Claude ka kaam (ghante; VM aur Navin ka samay alag) |
|---|---|---|---|
| R0 Abhi: haath ka chhota kaam | 5 | 29 | 5.7 |
| R1 12.6 poori (production nahi rukta) | 18 | 62 | 41.0 |
| J Film ki jaanch (namune ki film se pehle) | 4 | 13 | 15.0 |
| R2 Namune: 12.4.2 par har hissa (ek raasta) | 19 | 95 | 106.9 |
| S Tezi aur kharcha: lakshya ke budget tak | 9 | 37 | 39.0 |
| R3 Kitab, courses aur saancha-kit (namune jo maangein) | 8 | 34 | 42.8 |
| Z Safai: jo bana par nahi chala, jodo ya hatao | 8 | 21 | 17.4 |
| R4 Doosre vishay: 2-2 chapter (disha ke liye) | 6 | 37 | 56.5 |
| R5 Production: Biology poori kitaab | 12 | 59 | 62.5 |
| N Navin ke faisle aur hamesha chalne wale kaam | 2 | 7 | 7.8 |
| L Research ideas: jab raaste ka koi kadam maange | 20 | 76 | 74.8 |
| P Rakhe hue vichaar | 1 | 2 | 0.5 |
| **Kul: zaroori raasta** | | | **382.8** |
| Jab mauka maange (L aur 'jab:' wale) | | | 80.2 |

### R0 Abhi: haath ka chhota kaam

#### 1. 0.1 · Yeh register poora aur repo mein

- **Kis cheez ke liye (lakshya se):** yeh register: ab tak ka kaam aur aage ka kaam ek jagah
- **Raasta 2 mein kahan:** B0 Neev: naap, teen set, saanjha model aur ids
- **Zaroori ya kab:** ho gaya (21–23 Dec)
- **Kya karna hai:** Hissa 1 (har bana kaam, har function, har check, har niyam), Hissa 2 (yeh suchi), samay-rekha (har PR), poorapan ki jaanch; artifact update; docs/roadmap/KAAM_REGISTER.md aur data repo mein (docs PR).
- **Kyon karna hai:** "Phir yeh na bolo ki yeh wahi tak tha ... yeh chhoot gaya" (Navin, 21 Dec 22:06). Har naye kaam se pehle yahan dekhna: bana hai? chala? kahan judega?
- **Kaise use hoga:** Navin aur Claude har naye kaam se pehle page kholte hain; khoj se kaam, file ya function milta hai.
- **Kahan use hoga:** Sab
- **Kahan lagega:** docs/roadmap/KAAM_REGISTER.md, docs/roadmap/kaam_register/ (data); tools/kaam_register.py naya, kadam 0.2 banayega
- **Kaise call hoga:** Page (artifact) ya docs/roadmap/KAAM_REGISTER.md; data docs/roadmap/kaam_register/*.json.
- **Kab call hoga:** Har naye kaam ya faisle se pehle; har bade kaam ke baad taaza.
- **Usse kya hoga:** Kuch bhi do baar nahi banta; 'yeh chhoot gaya' wali baat pehle pakdi jaati hai.
- **Daayra:** Poora BIE
- **Samay:** Ho gaya. Kab hua: Pehla roop 21-22 Dec raat (~1 ghanta, PR #540, #541; Navin ne pakda ki bareeki kam thi); gehri jaanch 22 Dec 09:23-10:15 (function itihaas, PR bahi, kitaab ke 4,050 item, 134 artifacts, 413 faisle, purana BIE, chhote kadam).
- **Kaise pata chalega:** Poorapan: bie/brain aur tools ki har file kisi kaam mein; har function ka janm PR aur bulane wale; har PR ki line; har kitaab item, artifact, verdict, Astra baat, purana package; har kadam ke chhote kadam.
- **Saboot:** Navin ka 21 Dec ka spec
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Function ka janm PR, aakhri badlaav PR, kaun bulata (AST + git blame) — 3,599 functions (ho gaya) — *kaise:* inv2/birth.py, blame.py, callers2.py ne git log/blame aur AST se nikala; register ke 'Function' tab mein · *kab:* Ho chuka (22 Dec)
  2. PR bahi: 528 merged PR ki Hinglish line, kism, files, ab bachi files; 13 band PR ka kaaran (ho gaya) — *kaise:* inv2/pr_gist_*.py (har PR ki Hinglish line) + pr_closed.py; 'Samay-rekha' tab · *kab:* Ho chuka (22 Dec)
  3. Kitaab ke 4,004 item alag-alag, har ek ka haal (ho gaya) — *kaise:* inv2/books_items.py ne 62 khake + SAB/TAIYAARI padhe; 'Kitaab ke item' tab · *kab:* Ho chuka (22 Dec)
  4. 134 artifacts, 413 verdict/card/blind/Astra units, Astra ki 21 baatein (ho gaya) — *kaise:* inv2/artifacts_map.py + verdicts.py + astra.py; 'Faisle' tab · *kab:* Ho chuka (22 Dec)
  5. Purana BIE: 26 packages + 30 folder, har ek ka faisla aur aage (ho gaya) — *kaise:* inv2/oldbie.py ne purane packages ke import aur CI padhe; 'Purana BIE' tab · *kab:* Ho chuka (22 Dec)
  6. Hissa 2 ke har kadam ke chhote kadam (ho gaya) — *kaise:* inv2/h2_ks.py mein har kadam ke chhote kadam; 'Aage' tab · *kab:* Ho chuka (22 Dec)
  7. 429 baatein jo hui (haal ke saath), 39 demos, 222 libraries, 852 niyam har jagah se (ho gaya, PR #543; 23 Dec chat PDF se badhe) — *kaise:* inv2/baat_*.py, demos.py, libs.py, niyam_all.py; PR #543 se repo copy · *kab:* Ho chuka (22 Dec; 23 Dec ko chat PDF se badha)
  8. Har file aur har function (3,599) ki Hinglish line, VM kaam, kya deta, import se pakka kaun bulata (ho gaya) — *kaise:* inv2/fn_hl_*.py (har function ki line), stages.py (VM kaam, kya deta), callers2.py (kaun bulata) · *kab:* Ho chuka (22–23 Dec)
  9. Hissa 2 ke kadam aur chhote kadam: kaise use, kaise/kab call, kya hoga; har chhote kadam ka apna kaise/kab (ho gaya) — *kaise:* inv2/ks_own.py (yeh file): har chhote kadam ka apna kaise/kab · *kab:* Ho chuka (23 Dec)
  10. Poori chat ki chhaan-been: chat PDF (1,507 panne) ke 2,196 items ek-ek register se milaye (ho gaya, 23 Dec) — *kaise:* Chat ki PDF Navin ne 22 Dec ko di; 2,196 items ek-ek padh kar register se milaye (chatpdf/match_log) · *kab:* Ho chuka (23 Dec); export ki zaroorat nahi rahi
  11. Poorapan jaanch code mein: har suchi ka khaali khaana, bina ghar ki baat/demo, chat ke niyam, functions ka kya deta aur kaun bulata (ho gaya, 23 Dec) — *kaise:* inv2/build.py ki poorapan jaanch (poora.khaali); page ke Poorapan tab mein ginti · *kab:* Har register build par; 'poora' tabhi jab sab 0
  12. Hissa 2 ek raaste par: lakshya aur budget, ek kram (1..N), mile hue kadam, har chhota kadam ≤2 ghante aur samay ka jod; code jaanch 0 (ho gaya, 23 Dec) — *kaise:* h2_kram.py + build.py poorapan · *kab:* Har naye kadam par

#### 2. 0.3 · VM Claude ka sign-in samay par naya (Navin ka kaam)

- **Kis cheez ke liye (lakshya se):** VM Claude script aur tags jobs chala sake
- **Raasta 2 mein kahan:** B0 Neev: naap, teen set, saanjha model aur ids
- **Zaroori ya kab:** ho gaya (23 Dec)
- **Kya karna hai:** VM Claude abhi chal raha hai (22 Dec subah 12.6 ki w11 filmein usi se bani). 26 Nov ka sign-in lagbhag 4 hafte chalta hai (21–24 Dec tak); beech job mein na ruke, isliye pehle hi naya: hPanel → VPS → Browser terminal; logout aur `sudo bash /var/lib/bie/repo/deployment/codex-vm/bie-claude-setup`; link tablet par, code wapas. Script aur game jobs ruki nahi hain; 21 Dec ke baad bas koi script/game job queue nahi hua, isliye unka istemal record khaali hai.
- **Kyon karna hai:** Production beech mein na ruke; script/khel jobs ka istemal record bhi aaye.
- **Kaise use hoga:** Navin VM terminal mein ek command chala kar Claude ka naya sign-in deta hai.
- **Kahan use hoga:** VM
- **Kahan lagega:** deployment/codex-vm/bie-claude-setup
- **Kaise call hoga:** sudo bash /var/lib/bie/repo/deployment/codex-vm/bie-claude-setup
- **Kab call hoga:** Sign-in khatam hone se pehle (lagbhag har 4 hafte), ya jab Claude job 'sign-in' par ruke.
- **Usse kya hoga:** Script, tags, film aur khel ke Claude jobs bina ruke chalte hain.
- **Daayra:** Sab Claude stages
- **Samay:** Ho gaya. Kab hua: 23 Dec: Navin ne 15:39 par sign-in kiya; jaanch job s1 15:43–16:03
- **Kaise pata chalega:** Agla Claude job chale; ek script job ISTEMAL.json likhe.
- **Saboot:** STATUS 26 Nov (sign-in ~4 hafte); w11 jobs (22 Dec) Claude se chale
- **Kis par tika:** Navin
- **Chhote kadam** (kaise · kab):
  1. hPanel → VPS → Browser terminal kholo (Navin, ho gaya 23 Dec) — *kaise:* hPanel → VPS → Manage → Browser terminal (tablet par Chrome) · *kab:* Jab VM Claude job 'sign-in' par ruke, ya ~4 hafte baad
  2. Logout command chalao (Navin, ho gaya 23 Dec) — *kaise:* Terminal mein logout ki ek line (Claude card mein deta hai); purana token hatata hai · *kab:* Usi baithak mein, setup se pehle
  3. bie-claude-setup chalao, link tablet par kholo, login, code wapas (Navin, ho gaya 23 Dec 15:39) — *kaise:* sudo bash /var/lib/bie/repo/deployment/codex-vm/bie-claude-setup → link alag Chrome window mein → login → lamba code copy karke terminal mein paste + Enter · *kab:* Usi baithak mein; code jaldi expire hota hai
  4. Claude: chhota tags job s1 (11.6.3c, sonnet) — VM 20 min, status ok, 45 lines, 0 galti; ISTEMAL.json likha (ho gaya 23 Dec) — *kaise:* Claude ek chhota tags job queue kare (tools/codex_vm.py) aur SUMMARY mein 'claude' kadam ka chalna dekhe · *kab:* Navin ke 'sign-in ho gaya' likhne ke turant baad

#### 3. 0.4 · Task list ki safai

- **Kis cheez ke liye (lakshya se):** khule kaam ek jagah, register ke saath
- **Raasta 2 mein kahan:** B0 Neev: naap, teen set, saanjha model aur ids
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Claude ki task list mein purane, khule kaam: poore, chhode ya register mein.
- **Kyon karna hai:** Chhoote kaam yaad rahein (register E).
- **Kaise use hoga:** Claude har din task list register se milata hai.
- **Kahan use hoga:** Sab
- **Kahan lagega:** Claude ki task list
- **Kaise call hoga:** TaskList.
- **Kab call hoga:** Har din ke shuru mein.
- **Usse kya hoga:** Kuch bhoola nahi jaata.
- **Daayra:** —
- **Samay:** Claude ka kaam ~30 min (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~30 min.
- **Kaise pata chalega:** Koi khula task bina register ke nahi.
- **Saboot:** register E
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Suchi padhna — 10 min — *kaise:* TaskList tool se saare khule task padhna, register ke 'Aage' tab se milana · *kab:* Har din kaam shuru karte waqt
  2. Har task ka faisla — 20 min — *kaise:* Har task: ho gaya → completed; register mein hai → us kadam ka id likhna; bekaar → deleted · *kab:* Usi waqt, suchi padhne ke baad

#### 4. 0.2 · Register har PR par khud taaza (tools/kaam_register.py)

- **Kis cheez ke liye (lakshya se):** register har PR ke saath poora rahe
- **Raasta 2 mein kahan:** B0 Neev: naap, teen set, saanjha model aur ids
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Code facts, istemal aur git ka hissa script se banta rahe; Claude sirf naye kaam ka kyon/aage likhe. CI mein ek chhota test: har naya bie/brain ya tools file register mein kisi kaam se juda ho, warna PR laal.
- **Kyon karna hai:** Bhoolna band: naya kaam bina register ke merge hi na ho.
- **Kaise use hoga:** PR khulte hi test dekhta hai ki har nayi bie/brain ya tools file kisi kaam se judi hai.
- **Kahan use hoga:** Neev
- **Kahan lagega:** tools/kaam_register.py (naya), tests/test_kaam_register.py (naya)
- **Kaise call hoga:** python -B tools/kaam_register.py (naya) → data; tests/test_kaam_register.py (naya) CI mein.
- **Kab call hoga:** Har PR par (CI), aur merge ke baad main par.
- **Usse kya hoga:** Register kabhi purana nahi; nayi file bina likhe merge nahi hoti.
- **Daayra:** Har PR
- **Samay:** Claude ka kaam ~2.3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2 ghante (code + test).
- **Kaise pata chalega:** Naya file register ke bina → test fail.
- **Saboot:** Navin ka 'bhool gaya/chhoot gaya' wala dard
- **Kis par tika:** 0.1
- **Chhote kadam** (kaise · kab):
  1. tools/kaam_register.py: inv2 ke builder ko repo mein (code_facts, istemal, git, callers) — 1.5 ghante — *kaise:* inv2/build.py ko tools/ mein, scratch path hata kar · *kab:* Register ke agle PR mein
  2. tests/test_kaam_register.py: naya bie/brain ya tools file bina kaam ke → laal — 30 min — *kaise:* Har file kisi K mein ho, warna fail · *kab:* Usi PR mein
  3. Data file docs/roadmap/kaam_register/ mein, poorapan jaanch CI mein — 20 min — *kaise:* Fast lane (docs) se jaaye; poorapan 0 na ho to laal · *kab:* Usi PR mein

#### 5. 0.6 · Purane 'jaanchna' wale kaam, chhote vaade aur purane vision docs: ek-ek jaanch kar band

- **Kis cheez ke liye (lakshya se):** purani adhoori baaton ka sach saaf
- **Raasta 2 mein kahan:** S Saath-saath, jab jagah ho
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Register ki jin baaton ka aage 'Jaanchna' likha tha (hara sketch rang, 037B ka M1 margin, kadam 7c ke tasveer niyam, saare placers ek placement engine par, game ke naye tathya script record mein, 24 Oct ke prerequisite niyam aaj kitne lagu) aur PreCompact hook ka vaada: har ek ko code ya record se jaanch kar haal likhna; jo nahi hua uska kadam ya 'nahi karna, kyun'.
- **Kyon karna hai:** Inka haal ab tak andaaze par tha; Navin, 23 Dec: register har tarah poora ho.
- **Kaise use hoga:** Claude har baat ko code (grep, tests) ya record (STATUS, PR) se jaanchta hai.
- **Kahan use hoga:** Register
- **Kahan lagega:** docs/roadmap/KAAM_REGISTER.md + har baat ki file (inv2/baat_*.py)
- **Kaise call hoga:** grep/tests repo par; register ki baat file mein haal badalna.
- **Kab call hoga:** Ek baar, safai ke din; phir register ke saath.
- **Usse kya hoga:** 7 adhoori baaton ka sach saaf.
- **Daayra:** Ek baar
- **Samay:** Claude ka kaam ~2.8 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2 ghante (har baat 10–20 min).
- **Kaise pata chalega:** In 7 baaton ka haal 'jaanchna' se badal kar asli (BIE / AADHA / NAHI + kyun) ho; register ki poorapan ginti mein inka khaana khaali na rahe.
- **Saboot:** Register poorapan jaanch (23 Dec)
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Hara sketch rang: studio_film aur rang_kunji mein 'green' ka asli istemal dekhna — 15 min — *kaise:* grep 'green' studio_film.py, rang_kunji.py; register mein haal · *kab:* Safai ke din, ek baar
  2. 037B M1 margin: fast lane ke records mein dhoondhna — 15 min — *kaise:* STATUS/PR #32 ke records mein 'M1' · *kab:* Usi din
  3. Kadam 7c tasveer niyam: scene-planner skill mein kaun se hain — 20 min — *kaise:* bie-scene-planner skill padh kar suchi · *kab:* Usi din
  4. Saare placers jagah.py par aaye ya nahi: placement wale functions ginna — 30 min — *kaise:* jagah.py ke callers (register 'kaun bulata') + placement wale functions · *kab:* Usi din
  5. Game ke naye tathya script record mein likhe jaate hain ya nahi: khel stage ka code — 20 min — *kaise:* tools/vm_claude_khel.py aur khel.py mein NAYA.md/record likhna dhoondhna · *kab:* Usi din
  6. 24 Oct ke prerequisite niyam: gold namune ke baad kaun se lagu — 20 min — *kaise:* navin-ki-baatein + gold namune se tulna · *kab:* Usi din
  7. PreCompact hook: banana ya 'har job ka YAADEIN_NEW.md kaafi' likhna — 20 min — *kaise:* Faisla likhna (hook ya YAADEIN_NEW.md); hook ho to .claude/settings mein, Navin ki haan se · *kab:* Usi din; settings badlaav Navin ki haan ke baad
  8. Vision docs (VISION_SPEC, AGREEMENT 3 Nov) ke purane hisse naye faislon se milana — 30 min — *kaise:* docs/vision/ mein har purane hisse ke saath 'badla: <naya faisla>' note, docs PR · *kab:* Usi din

### R1 12.6 poori (production nahi rukta)

#### 6. 1.1 · Molecule ke size se layout (chhota token, bada formula)

- **Kis cheez ke liye (lakshya se):** 12.6 film: bade molecule ki jagah (film quality)
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** code ho gaya (main par, PR #553); shabd par shabd 40 → 9 (lakshya 10 se kam, poora); Navin ka verdict baaki
- **Kya karna hai:** Har molecule ka 'shown' size heavy atoms se; 30+ atom wale (CoA, NAD⁺, fat, acetyl CoA) poore atom ke bajaye ek chhota token (rang ka gola + naam + chhota formula) jab line unki banawat nahi kholti; ek shot ki jagah ka budget (kitne bade molecule ek saath).
- **Kyon karna hai:** 12.6 mein CoA ka dher, fat ka bachaa label, overlap — Claude ki apni dekh (21 Dec). Bachcha cheez pehchane, dher na dikhe.
- **Kaise use hoga:** Film form likhte waqt code molecule ka size dekh kar token ya poori banawat chunta hai.
- **Kahan use hoga:** Film form
- **Kahan lagega:** chhaya_film.splitting/meeting/shown, molecule_real.drawing, jagah.py
- **Kaise call hoga:** chhaya_film.Writer (splitting/meeting/shown) → molecule_real.heavy_atoms (naya) → token drawing (naya); jagah.py budget.
- **Kab call hoga:** Har heading ki film stage mein, jab line koi molecule dikhati hai.
- **Usse kya hoga:** Bade molecule ka dher nahi; shabd par shabd kam; bachcha cheez pehchanta hai.
- **Daayra:** Har chapter (Biology + Chemistry)
- **Samay:** Claude ka kaam ~3.2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~4 ghante (code + test); VM 12.6 re-form ~2 ghante (7 parts, code-only, MP4 nahi).
- **Kaise pata chalega:** 12.6 ke frames: koi molecule dher nahi; 'words cover each other' 40 → <10; 12.2 ke floors girein nahi.
- **Saboot:** 12.6 w11 ki look; fault class 'shabd ek doosre par' 40, 'bahut molecule ek saath' 23
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Test: 12.6b fixture mein 'acetyl CoA' ki split line par token banta hai — 20 min — *kaise:* tests/test_chhaya_film.py · *kab:* Code se pehle
  2. chhaya_film.Writer: heavy_atoms(smiles) had se bada to token, warna structure — 45 min — *kaise:* molecule_real.heavy_atoms + ek had · *kab:* Film form mein, har molecule line par
  3. Token chitra (rang, naam, formula) film_almaari ke formula SVG se — 45 min — *kaise:* formula.cjs se SVG · *kab:* Usi PR mein
  4. jagah.py: shot mein token/structure ka budget — 45 min — *kaise:* Ek shot mein kitne samaayein · *kab:* Usi PR mein
  5. 12.6 aur 12.2 ka local form_again (₹0) — 20 min — *kaise:* tools/vm_claude_film.py form_again purane plan par · *kab:* PR merge ke baad
  6. film_look ke frames dekhna: CoA dher gaya? — 15 min — *kaise:* Frames khol kar · *kab:* Re-form ke turant baad

#### 7. 1.2 · Toota whole ka bacha label hatna

- **Kis cheez ke liye (lakshya se):** 12.6 film: toote molecule ka naam na bache
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** code ho gaya (main par, PR #553): kaam khatam to cheez jaaye; frames dekhe, 12.6c mein 'enzyme' jaisa note abhi bhi 7 line tak rehta hai
- **Kya karna hai:** Jo cheez split ya meeting mein khatam ho, uska pin/label usi pal jaaye; word_life mein 'consumed' ka niyam.
- **Kyon karna hai:** 12.6: 'Fat molecule' ka label tootne ke baad bhi.
- **Kaise use hoga:** Jo cheez toot gayi ya jud gayi, uska label usi pal screen se hat-ta hai.
- **Kahan use hoga:** Film form + player
- **Kahan lagega:** chhaya_film.Writer.word_life, label; studio_film.finish_for_player
- **Kaise call hoga:** chhaya_film.Writer.word_life ('consumed' ka ant, naya) → studio_film.finish_for_player.
- **Kab call hoga:** Har film form mein, split/meeting wali line par.
- **Usse kya hoga:** Toote fat jaisi cheez ka bacha label nahi dikhta.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~1.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1.5 ghante.
- **Kaise pata chalega:** 12.6b/c frames: toote fat ka label 0.
- **Saboot:** 12.6 look (Claude, 21–22 Dec)
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Test: 12.6b fixture mein toota fat ka label baad mein na dikhe — 20 min — *kaise:* tests/test_chhaya_film.py: 12.6b mein 'fat toota' ke baad 'Fat molecule' label kisi baad ke frame mein nahi · *kab:* Code se pehle
  2. word_life mein 'consumed' (split/meeting ka input) ka ant — 40 min — *kaise:* chhaya_film.Writer.word_life: split/meeting ka input 'consumed' — uska shabd usi pal khatam · *kab:* Film form mein, har split/meeting line par
  3. studio_film.finish_for_player mein label ka ant usi pal — 20 min — *kaise:* studio_film.finish_for_player: player ke liye label ka 'until' usi pal · *kab:* Usi PR mein
  4. 12.6b/c local re-form, frames dekhna — 10 min — *kaise:* 12.6b/c ka local form_again + frames dekhna · *kab:* PR merge ke baad

#### 8. 1.3 · Bhatke counter cards

- **Kis cheez ke liye (lakshya se):** 12.6 film: bhatke counter cards
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** code ho gaya (main par, PR #553): screen ki ginti wahi jo line ginti hai; Navin ka verdict baaki
- **Kya karna hai:** Count card sirf jab ginti ki jagah ho aur line ginti bole; ek line mein ek jaisa counter do baar nahi; jagah ke paas.
- **Kyon karna hai:** 12.6 mein bina matlab ke counter (PR #536 ke count_cards ka side effect).
- **Kaise use hoga:** Counter card sirf tab bane jab line sach mein ginti bole.
- **Kahan use hoga:** Film form
- **Kahan lagega:** chhaya_film.Writer.count_cards, counting
- **Kaise call hoga:** chhaya_film.Writer.count_cards (sharat naya).
- **Kab call hoga:** Har film form mein, ginti wali line par.
- **Usse kya hoga:** Bhatke counter card khatam.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~1.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1.5 ghante.
- **Kaise pata chalega:** 12.6: bhatke counter 0; 12.2 ke 'ginti: counter nahi' unshown na badhe.
- **Saboot:** 12.6 look; PR #536
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Test: line ginti nahi bolti to counter card nahi — 20 min — *kaise:* tests/test_chhaya_film.py: jo line ginti nahi bolti us par count card nahi banta · *kab:* Code se pehle
  2. count_cards: ginti ki jagah + line ka ginti shabd dono zaroori — 40 min — *kaise:* Writer.count_cards: ginti ki jagah (hisaab) + line mein ginti ka shabd, dono hon tabhi card · *kab:* Film form mein, ginti wali line par
  3. Ek line mein ek kind ka ek hi counter; jagah ke paas — 20 min — *kaise:* Ek line mein ek kism ka ek hi counter, us jagah ke paas · *kab:* Usi PR mein
  4. 12.2 floors aur 12.6 re-form — 10 min — *kaise:* python -B tools/passed_outputs.py (12.2 floors) + 12.6 form_again · *kab:* PR merge se pehle

#### 9. 1.4 · Kahan se aaya (E4) bina gap ke

- **Kis cheez ke liye (lakshya se):** 12.6 film: cheez kahan se aayi dikhe
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** chal raha (24 Dec, PR #553 main par, #556 khula): 64 → 22, lakshya 15 se kam nahi mila; bachi hui 'kahan se' chhaya mein hai hi nahi, model (2.2) se aayegi
- **Kya karna hai:** Joining ka input pehle film mein kahin se na aaya ho to: (a) hisaab/vastu-kosh se 'kahan se' (pichhli line ka product, carrier, jagah); (b) nahi to chhota inset 'pichhle kadam se'. Is tarah 'never shows where it came from' kam ho.
- **Kyon karna hai:** 64 baar (12.2 + 12.6). Bachcha dekhe ATP/CoA/NAD⁺ kahan se aaya — Navin ki 'phosphate kahan se aaya' wali chinta ka general hal.
- **Kaise use hoga:** Nayi cheez screen par aaye to dikhe kahan se aayi (pichhli line, carrier ya bahar se).
- **Kahan use hoga:** Film form
- **Kahan lagega:** chhaya_film.Writer.came, studio_film.came_from
- **Kaise call hoga:** chhaya_film.Writer.came (hisaab/vastu-kosh se, naya) → studio_film.came_from; na mile to inset.
- **Kab call hoga:** Har film form mein, jab koi cheez pehli baar aati hai.
- **Usse kya hoga:** E4 (bina gap ke aana) ke 64 maamle band.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~3 ghante.
- **Kaise pata chalega:** 12.2/12.6 re-form: E4 64 → <15; golden aur k18/b2 floors same.
- **Saboot:** Fault class E4: 64
- **Kis par tika:** 1.1
- **Chhote kadam** (kaise · kab):
  1. E4 ke 64 cases ko 3 kism mein baanto (pichhli line ka product, carrier, bahar se) — 30 min — *kaise:* film_faults ki 12.2 + 12.6 report ke 64 E4 cases ko teen kism mein baantna (pichhli line ka product / carrier / bahar se) · *kab:* Code likhne se pehle, ek baar
  2. Writer.came: hisaab/vastu-kosh se 'kahan se' — 1 ghanta — *kaise:* Writer.came: molecule_hisaab ke 'pehle' aur vastu-kosh se batana ki cheez kahan se aayi · *kab:* Film form mein, jab koi cheez pehli baar aati
  3. Na mile to chhota inset 'pichhle kadam se' — 45 min — *kaise:* Na mile to chhota inset 'pichhle kadam se' (studio_film.came_from) · *kab:* Usi PR mein
  4. Tests (12.2 line 31 ATP→ADP) aur floors (golden, k18, b2) — 45 min — *kaise:* tests: 12.2 line 31 (ATP → ADP) ka 'kahan se'; floors golden, k18, b2 (passed_outputs.py) · *kab:* PR merge se pehle

#### 10. 1.5 · Bina bole chaal (E8) — meeting ke input alag

- **Kis cheez ke liye (lakshya se):** 12.6 film: bina bole chaal na gine
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** code ho gaya (main par, PR #553): 62 → 3 (lakshya poora); Navin ka verdict baaki
- **Kya karna hai:** Meeting ke input ka site tak aana joining ka hissa (line ne joining kahi) → E8 se chhoot; baaki bina naam ki chaal band.
- **Kyon karna hai:** 62 baar E8; inmein se zyada meeting ke inputs.
- **Kaise use hoga:** Meeting ke input alag dikhte hain; bina bole koi cheez nahi hilti.
- **Kahan use hoga:** Film checks + form
- **Kahan lagega:** studio_film.unspoken_move_problems, chhaya_film.meeting
- **Kaise call hoga:** studio_film.unspoken_move_problems (check) + chhaya_film.meeting (form).
- **Kab call hoga:** Film form ke baad check; galti par form dobara.
- **Usse kya hoga:** E8 (bina bole chaal) ke maamle band.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~1.7 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2 ghante.
- **Kaise pata chalega:** E8 62 → asli bina bole chaal hi bache (andaaza <15).
- **Saboot:** Fault class E8: 62
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. E8 ke 62 cases padhkar: kitne meeting ke input — 20 min — *kaise:* 62 E8 cases padh kar ginna: kitne meeting ke input the · *kab:* Code se pehle
  2. unspoken_move_problems: line ne joining kahi to input ki chaal chhoot — 40 min — *kaise:* studio_film.unspoken_move_problems: line 'jud kar' kahe to input ki chaal 'bina bole' nahi ginni · *kab:* Film form ke baad check mein
  3. Test aur 12.2/12.6 dobara gin — 40 min — *kaise:* tests + 12.2/12.6 ki report dobara ginna (film_faults) · *kab:* PR merge se pehle

#### 11. 1.6 · Screen der tak ruki (A5)

- **Kis cheez ke liye (lakshya se):** 12.6 film: screen der tak na ruke
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** chal raha (24 Dec, PR #553): 69 → 49, lakshya 20 se kam NAHI mila. Do baar theek kiya, teesri baar code nahi: tasveer ka subject poora frame bhare to chhaya ko hi kuch dikhana likhna hoga (2.10)
- **Kya karna hai:** Lambi line par Writer.alive zyada kaam kare: line ke har naye naam par roshni, camera halka, word card; 'still' tabhi jab line sach mein kuch naya na laaye.
- **Kyon karna hai:** 66 baar 'screen stays still' — sabse bada problem kind.
- **Kaise use hoga:** Lambi line mein screen zinda rahe (camera ya halka badlaav), der tak jami na rahe.
- **Kahan use hoga:** Film form
- **Kahan lagega:** chhaya_film.Writer.alive, camera; studio_film.still_line_problems
- **Kaise call hoga:** chhaya_film.Writer.alive / camera; studio_film.still_line_problems (check).
- **Kab call hoga:** Har film form mein, lambi line par.
- **Usse kya hoga:** A5 (ruki screen) kam.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2 ghante.
- **Kaise pata chalega:** A5 66 → <20.
- **Saboot:** Fault class A5: 66
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. A5 ke 66 cases: line ki lambai aur naye naam gin — 20 min — *kaise:* 66 A5 cases: line kitni lambi, kitne naye naam (film_faults report se) · *kab:* Code se pehle
  2. Writer.alive: har naye naam par roshni/word card — 1 ghanta — *kaise:* Writer.alive: lambi line mein har naye naam par roshni ya word card · *kab:* Film form mein, lambi line par
  3. 'still' sirf jab line kuch naya na laaye — 20 min — *kaise:* studio_film.still_line_problems: 'still' tabhi theek jab line kuch naya na laaye · *kab:* Usi PR mein
  4. Test + frames — 20 min — *kaise:* tests + film_look frames · *kab:* PR merge se pehle

#### 12. 1.7 · Chalti cheez label ke neeche (30) aur shabd par shabd (40)

- **Kis cheez ke liye (lakshya se):** 12.6 film: shabd aur naam ek doosre par na girein
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** chal raha (24 Dec, PR #553): 62 → 17, lakshya 15 se zara upar
- **Kya karna hai:** jagah ka pass react ke raaston aur naye molecule tags par bhi; keep_words_off_roads meetings ke raaste jaane.
- **Kyon karna hai:** Navin: "khichdi na pake".
- **Kaise use hoga:** Chalti cheez label ke neeche na jaaye, shabd shabd par na gire.
- **Kahan use hoga:** Placement
- **Kahan lagega:** jagah.py, chhaya_film.keep_words_off_roads
- **Kaise call hoga:** jagah.py (placement) + chhaya_film.keep_words_off_roads.
- **Kab call hoga:** Har film form mein, har shot ki jagah tay karte waqt.
- **Usse kya hoga:** 'Shabd ek doosre par' 40 → <10.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~3 ghante.
- **Kaise pata chalega:** Dono kinds 70 → <15.
- **Saboot:** Fault classes: 30 + 40
- **Kis par tika:** 1.1
- **Chhote kadam** (kaise · kab):
  1. jagah.py ka pass react raaston aur tags par — 1.5 ghante — *kaise:* jagah.py: chalti cheez ke raaste aur tags ke dibbe placement mein (react ke raaste bhi) · *kab:* Har shot ki jagah tay karte waqt
  2. keep_words_off_roads meeting raaston par — 1 ghanta — *kaise:* chhaya_film.keep_words_off_roads: meeting ke raaston par bhi shabd na girein · *kab:* Usi PR mein
  3. Tests: dono kinds ke 5-5 cases — 30 min — *kaise:* tests/test_jagah.py: label-ke-neeche aur shabd-par-shabd ke 5-5 cases · *kab:* PR merge se pehle

#### 13. 1.8 · Kit se bahar ki chaal aur ek saath bahut molecule

- **Kis cheez ke liye (lakshya se):** 12.6 film: kit se bahar ki chaal, bheed
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** code ho gaya (main par, PR #553): kit se bahar 8 → 0, bahut molecule 24 → 3
- **Kya karna hai:** Move ka 'what' chhaya ke molecule bhi ho sakein (take_molecules moves par); 5+ kinds ek line mein ho to kadam dar kadam.
- **Kyon karna hai:** 16 + 23 baar.
- **Kaise use hoga:** Kit se bahar ki chaal aur ek shot mein bahut molecule par check laal ho.
- **Kahan use hoga:** Film checks
- **Kahan lagega:** studio_film.problems (move what), screen_problems (MAX_KINDS)
- **Kaise call hoga:** studio_film.problems (move what) + screen_problems (MAX_KINDS).
- **Kab call hoga:** Film form ke baad, film check mein.
- **Usse kya hoga:** Aisi film BIE se bahar nahi jaati; maker ko sudhar milta hai.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2 ghante.
- **Kaise pata chalega:** Dono kinds → 0 ya saaf kaaran.
- **Saboot:** Fault classes
- **Kis par tika:** 1.1
- **Chhote kadam** (kaise · kab):
  1. take_molecules ko moves ke 'what' mein — 1 ghanta — *kaise:* studio_film.problems: take_molecules ki cheez ko moves ke 'what' mein ginna (kit se bahar pakde) · *kab:* Film check mein
  2. 5+ kinds ek line mein → kadam dar kadam — 45 min — *kaise:* screen_problems (MAX_KINDS): ek line mein 5+ kism → kadam-dar-kadam dikhane ka sandesh · *kab:* Film check mein
  3. Tests — 15 min — *kaise:* Tests (dono checks) · *kab:* PR merge se pehle

#### 14. 1.9 · Tasveer line ke level ki (picture level)

- **Kis cheez ke liye (lakshya se):** 12.6 film: tasveer line ke level ki
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** chal raha (24 Dec): khilaune jaisi tasveer ki jaanch theek (main par, PR #553); baaki nayi tasveerein bante waqt
- **Kya karna hai:** Planner skill aur check: lines molecule ki baat karein to close-up/structural tasveer maango; analogy ki aside asli cheez ki photo.
- **Kyon karna hai:** 16 baar 'picture shows what its lines talk about'.
- **Kaise use hoga:** Claude ki film yojana mein tasveer line ke level ki maangi jaati hai.
- **Kahan use hoga:** Film plan (Claude) + check
- **Kahan lagega:** bie-scene-planner skill; studio_film.picture_problems
- **Kaise call hoga:** bie-scene-planner skill (niyam) + studio_film.picture_problems (check).
- **Kab call hoga:** Film yojana likhte waqt; tasveer aane ke baad check.
- **Usse kya hoga:** Tasveer line se zyada ya kam nahi dikhati.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~1.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1.5 ghante.
- **Kaise pata chalega:** Agli films mein yeh kind <5.
- **Saboot:** Fault class
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Planner skill mein niyam (molecule wali line → close-up/structural) — 30 min — *kaise:* bie-scene-planner skill mein niyam: molecule wali line → close-up/structural tasveer maango · *kab:* Skill PR mein; har film yojana usi se
  2. picture_problems mein jaanch — 45 min — *kaise:* studio_film.picture_problems: tasveer line ke level ki nahi to laal · *kab:* Tasveer aane ke baad check mein
  3. Test — 15 min — *kaise:* Test · *kab:* PR merge se pehle

#### 15. 1.10 · Phone khada aur contrast

- **Kis cheez ke liye (lakshya se):** 12.6 film: phone par padhne layak
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** chal raha (24 Dec, PR #554, main par): khade phone par koi shabd chhota nahi (naap galat page padhta tha, theek kiya); halke shabd 15 → 12 baaki
- **Kya karna hai:** Tall page par line ka todna; kam contrast wale shabd par halo/card khud.
- **Kyon karna hai:** 17 + 19 baar.
- **Kaise use hoga:** Phone khada ho to player apna khada roop dikhata hai; contrast code se naapa jaata hai.
- **Kahan use hoga:** Player + look
- **Kahan lagega:** studio_tall.html, film_look contrast
- **Kaise call hoga:** studio_tall.html (naya roop) + film_look contrast naap.
- **Kab call hoga:** Film page khulte waqt (player); film look jaanch mein (naap).
- **Usse kya hoga:** Phone par film padhne layak.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2 ghante.
- **Kaise pata chalega:** Dono → 0 rokne wale.
- **Saboot:** Fault classes
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Tall page par line todna — 1 ghanta — *kaise:* studio_tall.html: khade phone par line todna (lambi line do pankti) · *kab:* Film page khulte waqt (player)
  2. Kam contrast wale shabd par halo/card khud — 45 min — *kaise:* film_look: shabd aur zameen ka contrast naap; kam ho to halo/card khud · *kab:* Film look jaanch mein
  3. Tests + look — 15 min — *kaise:* tests/test_film_look.py + ek film ka look · *kab:* PR merge se pehle

#### 16. 1.15 · Figure crop: kitaab ki chitra se sahi hissa kaatna

- **Kis cheez ke liye (lakshya se):** 12.6 figure film: kitaab ka chitra sahi hissa
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** ho gaya (24 Dec, main par, PR #553), raasta badla: niyam N5 (BIE khud saaf chitra banata hai) ke baad kitab ka tukda kaatna nahi; naam apne dibbe mein (naqsha.py)
- **Kya karna hai:** Kitaab ke chitra ka sirf woh hissa jo line bolti hai, code se kaat kar film/notes mein.
- **Kyon karna hai:** Baat hui thi (register A), BIE mein code nahi.
- **Kaise use hoga:** Film/notes kitaab ki asli chitra ka sahi hissa dikhate hain.
- **Kahan use hoga:** Kitaab padhai + film
- **Kahan lagega:** bie/brain/reading.py (figures), naya crop
- **Kaise call hoga:** reading.figures → crop (naya).
- **Kab call hoga:** Film yojana mein jab line kitaab ki chitra maange.
- **Usse kya hoga:** Kitaab se juda, sahi chitra.
- **Daayra:** Har chapter
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~4 ghante.
- **Kaise pata chalega:** 12.x ke 5 chitra: sahi hissa kata.
- **Saboot:** register A
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Figure ke box reading se — 1 ghanta — *kaise:* reading.py figures ke box (page par chitra ki jagah) · *kab:* Kitaab padhne ke stage mein
  2. Line ke shabd se hissa — 2 ghante — *kaise:* Line ke shabd (label) se chitra ka sahi hissa kaatna (naya crop) · *kab:* Film yojana mein jab line kitaab ki chitra maange
  3. Test + dekhna — 1 ghanta — *kaise:* Test + 12.6 Figure par dekhna · *kab:* PR merge se pehle

#### 17. 4.1 · Production ki har galti ek check

- **Kis cheez ke liye (lakshya se):** har run ki nayi galti ek check bane (pehli baar yahan, phir har run)
- **Raasta 2 mein kahan:** B0 Neev: naap, teen set, saanjha model aur ids
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Har run ke problems aur Navin/Claude ki dekh ki har nayi galti → film_faults ki jaati + test (pehle galat film par pakde, golden par chup).
- **Kyon karna hai:** Track 3 (21 Dec).
- **Kaise use hoga:** Production mein dikhi har galti ek code check banti hai.
- **Kahan use hoga:** Jaanch
- **Kahan lagega:** tools/film_faults.py, studio_film checks
- **Kaise call hoga:** tools/film_faults.py + studio_film checks.
- **Kab call hoga:** Har galti dikhne ke baad (seekh → BIE).
- **Usse kya hoga:** Wahi galti dobara nahi aati.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~1 ghanta (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Har run ke baad ~1 ghanta.
- **Kaise pata chalega:** Wahi galti dobara nahi.
- **Saboot:** W7
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Run ke problems + dekh ki nayi galti suchi — 20 min — *kaise:* Run ka problems.json + Claude ki aankh se nayi galti ki suchi · *kab:* Har run ke baad
  2. film_faults mein jaati + test (galat par pakde, golden par chup) — 30 min — *kaise:* tools/film_faults.py mein nayi kism + test (galat par pakde, golden par chup) · *kab:* Usi din
  3. Floors dobara — 10 min — *kaise:* tools/passed_outputs.py floors dobara · *kab:* PR merge se pehle

#### 18. 3.4 · MP4 ka samay

- **Kis cheez ke liye (lakshya se):** MP4 sirf Navin ke liye, samay bache
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** MP4 sirf Navin ko dikhane wali filmon par (test jobs mein mp4:false); render aur tez (decode ka intezaar sirf naye shot par).
- **Kyon karna hai:** 12.6: 311 mein 61 minute render.
- **Kaise use hoga:** MP4 banane ka samay naapna aur kam karna.
- **Kahan use hoga:** Render
- **Kahan lagega:** film_render.py, job field mp4
- **Kaise call hoga:** film_render.py (job field mp4).
- **Kab call hoga:** Film ke ant mein, jab MP4 maanga.
- **Usse kya hoga:** MP4 jaldi.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~1 ghanta (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 ghanta.
- **Kaise pata chalega:** Test job ka samay −20%.
- **Saboot:** 12.6 w11 naap
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Test jobs mein mp4:false default — 20 min — *kaise:* Test jobs mein mp4:false default (tests/test_film_render.py) · *kab:* Ho chuka niyam (22 Dec); code mein pakka
  2. Decode sirf naye shot par — 30 min — *kaise:* tools/film_render.py: decode sirf naye shot par · *kab:* Agle render PR mein
  3. Samay naap — 10 min — *kaise:* Ek film ka render samay pehle-baad · *kab:* PR ke baad

#### 19. 1.11 · 12.6 ki saat filmein dobara (code-only) aur Claude ki jaanch

- **Kis cheez ke liye (lakshya se):** 12.6 ki saat filmein naye code se
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** chal raha (24 Dec; 12.6 FAILED, film C ka amino acid hissa PR #557 mein atom dar atom): VM par saaton filmein code se dobara bani (w12a-g), BIE ki ginti 279 → 103 kami, 0 token, 311 → 28 minute; 232 lines ke frame Claude ne aankh se dekhe, mile hue galat drishya niyam se theek (PR #556, main par)
- **Kya karna hai:** 1.1–1.10 ke baad VM par w12a–g (form_again, MP4 nahi), Claude har frame dekhe, phir sirf Navin wali filmon ka MP4.
- **Kyon karna hai:** Production nahi rukta (track 1): 12.6 poora.
- **Kaise use hoga:** 12.6 ki saaton filmein naye code se dobara banti hain, MP4 ke bina; Claude frames dekhta hai.
- **Kahan use hoga:** Film
- **Kahan lagega:** VM jobs (stage film, form_again)
- **Kaise call hoga:** VM job: stage film, form_again (codex_vm → vm_claude_film).
- **Kab call hoga:** Charan 1 ke code PR merge hone ke baad.
- **Usse kya hoga:** 12.6 ka naya roop Navin ko dikhane layak.
- **Daayra:** Ek heading (12.6)
- **Samay:** Claude ka kaam ~1.8 ghante (chhote kadam ka jod) + VM ~3.2 ghante. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): VM ~2.5 ghante (do workers); Claude ki jaanch ~1.5 ghanta.
- **Kaise pata chalega:** for_navin.ready true ya bachi suchi saath; problems 279 → <80.
- **Saboot:** 12.6 w11 naap
- **Kis par tika:** 1.1–1.10
- **Chhote kadam** (kaise · kab):
  1. VM par w12a–g queue (form_again, mp4:false) — 5 min — *kaise:* tools/codex_vm.py se job · *kab:* Charan 1 ke PR merge ke baad
  2. Do workers par chalna — VM ~2.5 ghante (Claude ka kaam nahi) — *kaise:* vm_claude_film khud · *kab:* Queue ke baad
  3. Claude har film ka for_navin list + frames — 1.5 ghante (saat filmein, ~13 min har ek) — *kaise:* Frames + for_navin · *kab:* Jobs khatam hote hi
  4. Sirf Navin ki filmon ka MP4 — VM ~40 min — *kaise:* Job field mp4:true · *kab:* Jaanch paas hone ke baad

#### 20. 2.13 · Heading ka review page: saare output ek jagah

- **Kis cheez ke liye (lakshya se):** 12.6 ke saare output ek review page par
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** bana aur jaancha (24 Dec, PR #554 aur #556, main par): tools/heading_page.py; 12.6 ka page Navin ke liye ban gaya, har hisse par faisle ka box
- **Kya karna hai:** Script, chhaya, film, khel, notes, naap — ek heading ka sab ek page par Navin ke liye.
- **Kyon karna hai:** Baat hui (register A), page nahi bana; Navin har cheez alag dhoondhte.
- **Kaise use hoga:** Navin ek link kholta hai aur heading ka sab dekhta hai.
- **Kahan use hoga:** Review
- **Kahan lagega:** naya tools/heading_page.py (purane p1_review_page se seekh)
- **Kaise call hoga:** python -B tools/heading_page.py <run> (naya).
- **Kab call hoga:** Har heading ke ant mein.
- **Usse kya hoga:** Verdict tez aur saaf.
- **Daayra:** Har heading
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~4 ghante.
- **Kaise pata chalega:** 12.6 ka page; Navin ek link se sab dekhe.
- **Saboot:** register A
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Data ikattha — 1.5 ghante — *kaise:* tools/heading_page.py (naya): run folder se script, film, khel, notes, naap ikattha · *kab:* Har heading ke ant mein
  2. Page — 2 ghante — *kaise:* Ek HTML page (artifact) · *kab:* Data ke baad
  3. 12.6 par — 30 min — *kaise:* 12.6 par pehla page · *kab:* Page ke baad

#### 21. 3.5 · Heading ka poora naap har run mein (token, samay, % hafta)

- **Kis cheez ke liye (lakshya se):** 12.6 ka asli samay aur token naap (budget ka aadhaar)
- **Raasta 2 mein kahan:** B0 Neev: naap, teen set, saanjha model aur ids
- **Zaroori ya kab:** ho gaya (24 Dec, main par, PR #553): tools/naap.py; 12.6 = hafte ka 4.8 % aur 349 minute, lakshya se 27 aur 23 guna
- **Kya karna hai:** Har stage ke SUMMARY se ek page: heading ke token, samay, hafte ka %, lakshya se doori.
- **Kyon karna hai:** Lakshya: kitaab ≤50% hafta, ≤72 ghante.
- **Kaise use hoga:** Har run ka token, samay aur hafte ka % ek jagah.
- **Kahan use hoga:** Naap
- **Kahan lagega:** tools/istemal.py ya naya tools/naap.py
- **Kaise call hoga:** tools/istemal.py ya tools/naap.py (naya).
- **Kab call hoga:** Har VM run ke ant mein.
- **Usse kya hoga:** Kharche ka saaf hisaab har heading ka.
- **Daayra:** Har heading
- **Samay:** Claude ka kaam ~2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2 ghante.
- **Kaise pata chalega:** 12.6 ka naap page.
- **Saboot:** Lakshya 21 Dec
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. SUMMARY se heading ke token/samay/% — 1 ghanta — *kaise:* tools/istemal.py SUMMARY se heading ke token, samay aur hafte ka % · *kab:* Har VM run ke ant mein
  2. Page (12.6 ka naap) — 1 ghanta — *kaise:* Naap page (12.6 pehla) · *kab:* Script ke baad

#### 22. 1.12 · Anjaan heading par naap (12.3 ya 12.4.1)

- **Kis cheez ke liye (lakshya se):** anjaan heading par naap: fix sirf 12.6 ke liye to nahi
- **Raasta 2 mein kahan:** B1c Pass ka darwaza: ek anjaan heading, ek hi run
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Ek nayi heading ki chhaya aur films, beech mein koi code badlaav nahi; wahi do number (kitni todna-jodna lines dikhi, kitni unshown) aur problem kinds.
- **Kyon karna hai:** Naya vaada (21 Dec): 'har chapter par chalega' tabhi jab unseen heading ka number ho.
- **Kaise use hoga:** Anjaan heading par chhaya aur film banti hai, naap hota hai.
- **Kahan use hoga:** Chhaya + film
- **Kahan lagega:** VM jobs tags + film
- **Kaise call hoga:** VM jobs: tags phir film (12.3 ya 12.4.1).
- **Kab call hoga:** 12.6 ke baad.
- **Usse kya hoga:** 'Har chapter par chalega' ka pehla number saboot.
- **Daayra:** Har chapter ka saboot (ek heading)
- **Samay:** Claude ka kaam ~5.2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): VM ~4 ghante; Claude ~1 ghanta.
- **Kaise pata chalega:** Unseen par unshown < 10, problems < 100; kinds 1.1–1.10 waale na lautein.
- **Saboot:** 12.2 test ka tareeka
- **Kis par tika:** 1.11, 0.3 (script ho to)
- **Chhote kadam** (kaise · kab):
  1. Heading chuno (12.3 ya 12.4.1) aur script ho to tags job — 10 min — *kaise:* 12.3 ya 12.4.1 chunna; script na ho to pehle script job, phir tags job (codex_vm) · *kab:* 12.6 ki jaanch ke baad
  2. VM tags + film — ~4 ghante (koi code badlaav nahi) — *kaise:* VM tags + film jobs bina code badle (anjaan heading ka saaf naap) · *kab:* Usi din
  3. Do number + kinds ki table — 1 ghanta — *kaise:* film_faults se do number (galti/line, kism) + 12.6 se tulna ki table · *kab:* Jobs ke baad

#### 23. 1.13 · Navin ko 12.6 (aur unseen) — blind ya seedha

- **Kis cheez ke liye (lakshya se):** Navin ka verdict 12.6 par
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** ho gaya (24 Dec): Navin ka verdict: 12.6 ki saaton filmein FAILED (07:38, 08:05). Uske ek kaam ka nateeja (film C ka amino acid hissa BIE se dobara, PR #557, main par) 'Amino acid ka hissa' page par, verdict baaki
- **Kya karna hai:** Navin ko MP4 + for_navin list; jahan golden ho wahan blind A/B (TG-4).
- **Kyon karna hai:** Quality verdict sirf Navin ka.
- **Kaise use hoga:** Navin blind ya seedha dekh kar verdict deta hai.
- **Kahan use hoga:** Verdict
- **Kahan lagega:** Artifact page
- **Kaise call hoga:** Artifact page (review) + decision card.
- **Kab call hoga:** 1.11 aur 1.12 ke baad.
- **Usse kya hoga:** Quality ka faisla; agla charan khulta hai.
- **Daayra:** Ek heading
- **Samay:** Claude ka kaam ~45 min (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Navin ~20–30 minute.
- **Kaise pata chalega:** Navin ka verdict, NIYAM/STATUS mein.
- **Saboot:** TG-4
- **Kis par tika:** 1.11
- **Chhote kadam** (kaise · kab):
  1. MP4 + for_navin list ek page par — 20 min — *kaise:* Artifact page: MP4 + for_navin list ek jagah · *kab:* 1.11 aur 1.12 ke baad
  2. Golden ho to blind A/B (TG-4) — 10 min — *kaise:* Golden ho to blind A/B page (naam chhupa, TG-4) · *kab:* Usi page ke saath
  3. Navin dekhein — 20–30 min (Navin) — *kaise:* Navin tablet par dekhte hain; card par verdict · *kab:* Page bhejne ke baad, Navin ke samay par
  4. Verdict NIYAM/STATUS mein (docs PR) — 15 min — *kaise:* Verdict NIYAM.md/STATUS.md mein docs PR · *kab:* Verdict aate hi

### J Film ki jaanch (namune ki film se pehle)

#### 24. 4.4 · Bola hua disha/rang vs screen (spoken vs screen check)

- **Kis cheez ke liye (lakshya se):** bola hua disha/rang screen se mile
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** bana aur jaancha (24 Dec, PR #554, main par): bola_dikha.disha aur rang; 16 filmon par galat jhanda 0, ulti tasveer par 5 lines pakdi
- **Kya karna hai:** Line 'baayen', 'laal', 'upar' bole to screen par wahi ho; code se jaanch.
- **Kyon karna hai:** Galti-suchi mein planned, film_faults mein nahi (register A).
- **Kaise use hoga:** Film check bole hue disha/rang ko screen se milata hai.
- **Kahan use hoga:** Film checks
- **Kahan lagega:** tools/film_faults.py, studio_film
- **Kaise call hoga:** film_faults.spoken_vs_screen (naya).
- **Kab call hoga:** Har film check mein.
- **Usse kya hoga:** Bola kuch, dikha kuch — band.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~3 ghante.
- **Kaise pata chalega:** Ulta disha wala test laal.
- **Saboot:** register A (film_faults ke 28 functions)
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Bole hue disha/rang shabdon ki suchi (bayein, upar, laal…) — 1 ghanta — *kaise:* Data file · *kab:* Check likhne se pehle
  2. film_faults.spoken_vs_screen: shabd vs screen ki asli jagah/rang — 1.5 ghante — *kaise:* film_faults · *kab:* Har film check mein
  3. Test: 'bayein' bola par cheez daayein ho to laal, golden par chup — 30 min — *kaise:* tests/test_film_faults.py · *kab:* PR merge se pehle

#### 25. 4.5 · Padhne ka samay aur hisson ki ginti ki table

- **Kis cheez ke liye (lakshya se):** padhne ka samay aur hisson ki ginti
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** bana aur jaancha (24 Dec, PR #554, main par): bola_dikha.padhna; hisson ki ginti bole_ginti se (PR #553, main par)
- **Kya karna hai:** Screen ke text ko padhne ka samay line ke samay se kam na ho; hisson ki ginti table se mile.
- **Kyon karna hai:** Planned checks (bahi-khata, reading time, part-count) film_faults mein nahi.
- **Kaise use hoga:** Check batata hai kaun sa text padhne ka samay nahi deta.
- **Kahan use hoga:** Film checks
- **Kahan lagega:** tools/film_faults.py
- **Kaise call hoga:** film_faults.reading_time / part_count (naya).
- **Kab call hoga:** Har film check mein.
- **Usse kya hoga:** Bachcha text padh paata hai.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~3 ghante.
- **Kaise pata chalega:** Tez text wala test laal.
- **Saboot:** register A
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. film_faults.reading_time: screen text padhne ka samay vs line ka samay — 1.5 ghante — *kaise:* film_faults · *kab:* Har film check mein
  2. Part-count table: ek shot mein kitne hisse — 1 ghanta — *kaise:* film_faults · *kab:* Usi PR mein
  3. Test: lamba text chhoti line par laal, golden par chup — 30 min — *kaise:* tests/test_film_faults.py · *kab:* PR merge se pehle

#### 26. 4.6 · Film ka level aur raftaar naap (L3+ ka hissa, drishya badalne ki raftaar), har film par awaaz-script milaan

- **Kis cheez ke liye (lakshya se):** film ka level, raftaar, awaaz-script milaan
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** chal raha (24 Dec): raftaar ka number report mein (PR #554, main par); awaaz sunkar script se milaan 9.1 ke awaaz faisle ke baad
- **Kya karna hai:** Har film ki report mein: kitne shot kis level ke (L1–L5, visual_levels.json), drishya kitni der mein badalta (vishay ke hisaab: micro-bio 3–5 s, physics 10–20 s), aur awaaz sunkar (uchharan.py, faster-whisper) script se milaan.
- **Kyon karna hai:** Oct ke niyam (90–99% L3+, raftaar, ASR milaan) studio film mein naape hi nahi jaate.
- **Kaise use hoga:** Film check ke ant mein teen naye number report mein aate hain.
- **Kahan use hoga:** Film (jaanch)
- **Kahan lagega:** tools/film_faults.py + uchharan.py + bie/brain/rulebook/visual_levels.json
- **Kaise call hoga:** film_faults.level_pace(film) (naya) + uchharan.hear(mp3) milaan.
- **Kab call hoga:** Har film check mein, film banne ke baad.
- **Usse kya hoga:** Film kitni 'dikhati' hai aur awaaz sahi boli ya nahi, number se pata.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~4 ghante.
- **Kaise pata chalega:** 12.2 aur 12.6 ki filmon par teeno ginti report mein; golden par koi galat jhanda nahi.
- **Saboot:** Oct VISUAL_LEVELS, 18 Nov STUDIO_METHOD, 26 Oct memory (register Baatein)
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. visual_levels.json se shot level ka niyam code mein — 1.5 ghante — *kaise:* tools/film_faults.py mein level ka niyam (visual_levels.json padh kar) · *kab:* Agle film-jaanch PR mein
  2. Drishya badalne ki raftaar (vishay ke hisaab) — 1 ghanta — *kaise:* film_faults: shot ke beech ka samay, vishay ke paimane se · *kab:* Usi PR mein
  3. Awaaz sunkar script se milaan (faster-whisper VM par) — 1 ghanta — *kaise:* VM par uchharan.hear (faster-whisper) se boli vs script · *kab:* Usi PR mein; VM job mein chalta
  4. Tests + golden par chup — 30 min — *kaise:* tests/test_film_faults.py; golden 11.6.3a par 0 jhanda · *kab:* PR merge se pehle

#### 27. 4.7 · Niyam takraav aur galatfahmi: koi niyam golden ko wapas na bheje; film ki chaal galatfahmi na banaye

- **Kis cheez ke liye (lakshya se):** naye niyam golden ko na todein; chaal galatfahmi na banaye
- **Raasta 2 mein kahan:** B1a Biology: galtiyan kism se + jaanch
- **Zaroori ya kab:** chal raha (24 Dec): pass filmon par naya niyam zyada galti na nikaale, test bana (PR #554, main par); chaal par galatfahmi ki jaanch baaki
- **Kya karna hai:** Do jaanch: (1) har film niyam golden film (11.6.3a) aur passed filmon par chala kar dekhna ki koi niyam unhe galat na kahe (script ke liye KahaniPehle jaisa); (2) galatfahmi.json ki suchi film ki chaal aur teer par bhi (abhi sirf script par sach.py). Saath mein 1 Dec ki seekh: jo niyam ginti ya form thopte hain unki chhantaai.
- **Kyon karna hai:** 4 Dec ke vaade 7 aur 9; 1 Dec: 'niyam do tarah ke'.
- **Kaise use hoga:** Naya film niyam aane par test turant batata hai golden toota ya nahi.
- **Kahan use hoga:** Film (jaanch)
- **Kahan lagega:** tests/ (naya test: golden par har niyam) + studio_film checks + bie/brain/sach.py
- **Kaise call hoga:** python -m unittest tests/test_film_niyam_golden.py (naya); sach.py film moves par.
- **Kab call hoga:** Har PR par jo film niyam chhoota hai.
- **Usse kya hoga:** Niyam badhne se pass hui filmein 'fail' nahi hongi; chaal se galat samajh nahi banegi.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~5 ghante.
- **Kaise pata chalega:** Golden aur passed filmon par niyam-takraav test hara; galatfahmi wali chaal par check laal.
- **Saboot:** register.md vaada 7, 9 (4 Dec); chat c040 T1859–T1860
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Golden + passed filmon par har film check chalane wala test — 2 ghante — *kaise:* tests/test_film_niyam_golden.py (naya): golden + k18, b2, b6c par saare checks · *kab:* Agle film PR ke saath; phir har PR par
  2. galatfahmi.json ko film ki chaal/teer se milana — 2 ghante — *kaise:* sach.py ki galatfahmi suchi studio_film moves aur teer par · *kab:* Usi PR mein
  3. Ginti/form thopne wale film niyamon ki suchi Navin ke liye — 1 ghanta — *kaise:* Niyam suchi (register 'Niyam' tab) se ginti wale niyam chhaant kar page · *kab:* Test ke baad; Navin ko card

### R2 Namune: 12.4.2 par har hissa (ek raasta)

#### 28. 9.1 · Navin ke faisle (ek jagah)

- **Kis cheez ke liye (lakshya se):** awaaz ka engine aur baaki faisle namune se pehle
- **Raasta 2 mein kahan:** B0 Neev: naap, teen set, saanjha model aur ids
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** (1) Awaaz ka engine (apni awaaz/IndicF5/Kokoro); (2) India boundary source; (3) vault ka permanent setup; (4) 12.2/12.4 blind scripts ka verdict; (5) PS II/Andar jao ka device verdict; (6) MP4 sirf dikhane wali filmon par (sujhaya, chal raha); (7) Physics/Chemistry ke 2 chapter kaun; (8) training ka scope (vakil).
- **Kyon karna hai:** Paisa, security, quality, licence sirf Navin.
- **Kaise use hoga:** Navin ke saare khule faisle ek jagah.
- **Kahan use hoga:** Faisle
- **Kahan lagega:** Decision cards
- **Kaise call hoga:** Decision cards.
- **Kab call hoga:** Har report ke saath.
- **Usse kya hoga:** Kaam faisle par nahi atakta.
- **Daayra:** —
- **Samay:** Claude ka kaam ~25 min (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Navin.
- **Kaise pata chalega:** NIYAM/STATUS mein darj.
- **Saboot:** CLAUDE.md
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Faisle ek card par (2–4 options) jab kaam unpar ruke — 10 min har ek — *kaise:* AskUserQuestion card (2–4 options, sujhaya pehle) · *kab:* Jab kaam us faisle par ruke
  2. Jawab NIYAM/STATUS mein — 15 min — *kaise:* Jawab NIYAM.md/STATUS.md mein docs PR · *kab:* Jawab aate hi

#### 29. 2.1 · Script ke saare fields jo aage chahiye

- **Kis cheez ke liye (lakshya se):** script mein woh sab jo film, game, notes, tutor ko chahiye
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** 12.4.2 (ETS aur ATP) ki script ke saath: hisaab (molecule/proton/electron ginti), model ke hisse, conditions (kya ho agar O₂ na ho, poison), prerequisites, galatfahmiyan, exam baatein — ek field-suchi; namuna Claude ka (demo), phir Navin ka verdict, phir BIE ka writer.
- **Kyon karna hai:** ROADMAP 21 Dec point 1: har hisse ka passed namuna, taaki pata ho aage kya banana.
- **Kaise use hoga:** Script mein woh saare khaane jo film, game, notes ko chahiye (why-how, model, sawaal).
- **Kahan use hoga:** Script + chhaya
- **Kahan lagega:** sawaal_suchi.json (naye fields), skill, studio_script checks
- **Kaise call hoga:** sawaal_suchi.json (naye fields) + skill + studio_script checks.
- **Kab call hoga:** Har heading ki script/tags stage mein.
- **Usse kya hoga:** Aage ke hisse script se seedha data lete hain, andaaza nahi.
- **Daayra:** Ek heading → sab
- **Samay:** Claude ka kaam ~2.5 ghante (chhote kadam ka jod) + VM ~30 min + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~3 ghante (field-suchi + namuna); VM writer ~30 min; Navin ~20 min.
- **Kaise pata chalega:** Navin: namuna paas; BIE ka writer wahi fields bhar de, code jaanche.
- **Saboot:** ROADMAP 21 Dec 'One path'
- **Kis par tika:** 0.3
- **Chhote kadam** (kaise · kab):
  1. Field-suchi: hisaab, model ke hisse, conditions, prerequisites, galatfahmi, exam — 1 ghanta — *kaise:* sawaal_suchi.json ke naye khaane ki suchi (hisaab, model ke hisse, conditions, prerequisites, galatfahmi, exam) · *kab:* Charan 2 shuru hote hi
  2. Claude ka namuna 12.4.2 par (demo) — 1.5 ghante — *kaise:* Claude ka 12.4.2 namuna (labelled demo) un khaanon ke saath · *kab:* Field-suchi ke baad
  3. Navin ka verdict — 20 min (Navin) — *kaise:* Navin ka verdict card par · *kab:* Namuna bhejne ke baad
  4. Skill + sawaal_suchi mein fields, BIE writer job — 30 min + VM 30 min — *kaise:* bie-script-writer skill + sawaal_suchi.json mein khaane; VM script job 12.4.2 par · *kab:* Verdict 'haan' ke baad

#### 30. 2.10 · Har line ki why-how chain, data ki tarah (script/chhaya ka field)

- **Kis cheez ke liye (lakshya se):** har line ka kyun-kaise data (film tap aur tutor ka aadhaar)
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Har teacher line ke saath uski chain: kya hua, kisne kiya, kahan se aaya (har input), kahan gaya, kyun, kaise; book line aur model ka hissa. Line jo nahi bolti woh bhi yahan (jaise 12.2 line 31: phosphate ATP se, ATP → ADP). Writer likhe, code jaanche (hisaab, model, sach).
- **Kyon karna hai:** Navin, 22 Dec 08:13: "film gehrayi tak jaane wala idea ... why how chain ... ho nhi sakta agar script mein hi yeh na aaye"; bachcha poochhe 'phosphate kahan se aaya' to jawab wahi pal mein.
- **Kaise use hoga:** Har line ki why-how chain data ki tarah likhi jaati hai, film usse 'kyon' dikhati hai.
- **Kahan use hoga:** Script + chhaya (sawaal-suchi naya field)
- **Kahan lagega:** sawaal_suchi.json, vm_claude_tags, molecule_hisaab, studio_script checks
- **Kaise call hoga:** sawaal_suchi.json (field naya) → vm_claude_tags → molecule_hisaab → studio_script checks.
- **Kab call hoga:** Tags stage mein har heading par.
- **Usse kya hoga:** 'Kyon aur kaise' script aur chhaya dono mein; Navin ki 22 Dec ki baat poori.
- **Daayra:** Har heading
- **Samay:** Claude ka kaam ~4.2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~4 ghante (field + checks + namuna 12.4.2); chhaya job ka kharcha naapna.
- **Kaise pata chalega:** 12.4.2 ki har line par chain; code: har input ka 'kahan se' bhara; tutor demo usi se jawab de.
- **Saboot:** Navin 22 Dec; doubt tutor demo v2 (why-how chain diya tab hi chala); Astra Living Book V3 'Aisa kyun?'
- **Kis par tika:** 2.1
- **Chhote kadam** (kaise · kab):
  1. sawaal_suchi.json mein 'kyun-kaise' field (bie.sawaal 1.7) — 1 ghanta — *kaise:* Schema + test · *kab:* Charan 2 shuru
  2. Claude ka 12.2 ki 10 lines par namuna (demo) — 1 ghanta — *kaise:* Haath se, labelled · *kab:* Field ke baad
  3. tools/vm_claude_tags.py ka task + example — 45 min — *kaise:* Task text · *kab:* Namune ke baad
  4. molecule_hisaab check: har judna/badlaav ke input ka 'kahan se' (1.14 yahin) — 1.5 ghante — *kaise:* Code check · *kab:* Tags stage ke baad
  5. 12.4.2 par BIE ka tags job + naap — 30 min + VM — *kaise:* codex_vm · *kab:* Check ke baad

#### 31. 2.14 · 'Kyon nahi' ke tulna (contrast) line mein

- **Kis cheez ke liye (lakshya se):** 'kyon nahi' ki tulna script mein
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Jahan zaroori ho, script 'yeh kyon nahi hota' wala tulna bhi rakhe; chhaya use dikhaye.
- **Kyon karna hai:** Baat hui, BIE mein field nahi.
- **Kaise use hoga:** Writer tulna likhta hai, film use dikhati hai.
- **Kahan use hoga:** Script + chhaya
- **Kahan lagega:** sawaal_suchi.json, skill
- **Kaise call hoga:** sawaal_suchi (contrast field, naya) → chhaya_film.
- **Kab call hoga:** Tags stage mein.
- **Usse kya hoga:** Galat-fehmi pehle hi tootti hai.
- **Daayra:** Har heading
- **Samay:** Claude ka kaam ~2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2 ghante.
- **Kaise pata chalega:** Namune ki heading mein contrast line.
- **Saboot:** register A
- **Kis par tika:** 2.10
- **Chhote kadam** (kaise · kab):
  1. sawaal_suchi.json mein 'contrast' (kyon nahi) field — 1 ghanta — *kaise:* Schema + test · *kab:* Tags stage ke liye
  2. bie-script-writer skill mein niyam (kab tulna likhni) — 30 min — *kaise:* Skill PR · *kab:* Field ke saath
  3. Test: gold namuna 11.6.3 phir bhi paas (KahaniPehle) — 30 min — *kaise:* tests/test_studio_script.py · *kab:* PR merge se pehle

#### 32. 2.2 · 12.4.2 ka model (pehla saancha): membrane, complexes I–IV, UQ, cyt c, H⁺, O₂, ATP synthase

- **Kis cheez ke liye (lakshya se):** pehla saancha: ek jaancha hua model 12.4.2 ka
- **Raasta 2 mein kahan:** B0 Neev: naap, teen set, saanjha model aur ids
- **Zaroori ya kab:** bana aur jaancha (24 Dec, PR #554, main par): bie/brain/saancha/shwasan_ets.json, Claude ka likha pehla model; Navin ka page bana ('ETS ka chalta model'), verdict baaki; BIE khud likhe woh 2.9 mein (24 Dec: BIE ne likha, 6/6 kadam mile)
- **Kya karna hai:** Ek verified scientific model (data + niyam): kaun electron kahan se kahan, kitne H⁺, O₂ par paani, ATP synthase ka ghoomna; niyam kitaab aur science se jaanche (Astra 21 Dec: code tabhi sahi jab uske niyam sahi). PS II demo ke ledger ka tareeka. Saanjha haal bhi (Navin, 24 Dec 08:05, vision 3: 'ek hi scientific model, common identity aur shared state'): film, game, Living Book aur tutor ek hi model ki ek hi chalti haalat padhein, taaki bachcha film mein jis kadam par ruka, game aur tutor wahi kadam kholein. 24 Dec: amino acid ka model (saancha/amino.py) code se bana, ids pehchaan se.
- **Kyon karna hai:** Track 2: ek model se film, game, notes, tutor; code se film (AI sirf chhaya aur kuch tasveer).
- **Kaise use hoga:** 12.4.2 ka vigyan model (membrane, complexes, carriers) ek baar code mein, kai jagah istemal.
- **Kahan use hoga:** Saancha-kit (naya)
- **Kahan lagega:** bie/brain/saancha/ (naya), gyaan.py, hisaab.py, molecule_real
- **Kaise call hoga:** bie/brain/saancha/ (naya) + gyaan.py + hisaab.py + molecule_real.
- **Kab call hoga:** Film/game/notes jab 12.4.2 (ya membrane wali heading) banaye.
- **Usse kya hoga:** Pehla saancha: film, game aur notes ek hi sahi model se.
- **Daayra:** Chapter 11 aur 12 (membrane, carriers) → sab
- **Samay:** Claude ka kaam ~12.5 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2–3 din (model + niyam + tests); Navin ka verdict.
- **Kaise pata chalega:** Model ke niyam par science check (sach/gyaan) 0 contradictions; mutation par pakad.
- **Saboot:** ROADMAP 21 Dec; R1, R3, R5; PS II demo
- **Kis par tika:** 2.1
- **Chhote kadam** (kaise · kab):
  1. 12.4.2 ki kitaab lines aur science srot suchi (Campbell, NCERT) — 1.5 ghante — *kaise:* reading + chapter file · *kab:* Charan 2 ka pehla kaam
  2. bie/brain/saancha/ ka dhaancha (hisse, jagah, chaal, niyam) + test — 1.5 ghante — *kaise:* Naya module, ek schema · *kab:* Srot ke baad
  3. Hisse: membrane, complexes I–IV, UQ, cyt c — 1.5 ghante — *kaise:* saancha data file · *kab:* Dhaancha ke baad
  4. Hisse: H⁺, O₂, ATP synthase, NADH/FADH₂ — 1.5 ghante — *kaise:* saancha data file · *kab:* Usi din
  5. Electron ka raasta aur H⁺ pump ki chaal — 2 ghante — *kaise:* saancha events · *kab:* Hisson ke baad
  6. Niyam: electron, H⁺, ATP ginti (hisaab.py se) — 2 ghante — *kaise:* hisaab.solve · *kab:* Chaal ke baad
  7. Sach jaanch gyaan.py + sach.py — 1 ghanta — *kaise:* Har niyam par · *kab:* Niyam ke baad
  8. Mutation tests: galat niyam daalo, test laal — 1.5 ghante — *kaise:* tools/film_mutation jaisa · *kab:* PR merge se pehle
  9. Navin ko model page — 30 min (Navin) — *kaise:* Artifact page + card · *kab:* Tests ke baad

#### 33. 4.3 · Saancha ke niyam kitaab aur science se

- **Kis cheez ke liye (lakshya se):** saancha ke niyam kitaab aur science se jaanche
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Har model niyam ka source (kitaab ki line, science); sach/gyaan se jaanch; dependency: ek fact sudhre to uspar bane sab outputs dobara jaanchein (R3).
- **Kyon karna hai:** Code tabhi sahi jab niyam sahi (Astra, 21 Dec).
- **Kaise use hoga:** Saancha ke niyam kitaab aur vigyan se jaanche.
- **Kahan use hoga:** Saancha-kit
- **Kahan lagega:** saancha/, gyaan.py
- **Kaise call hoga:** saancha/ (naya) + gyaan.py.
- **Kab call hoga:** Har naya saancha banne par.
- **Usse kya hoga:** Saancha galat nahi dikhata.
- **Daayra:** Har saancha
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Har saancha ~3 ghante.
- **Kaise pata chalega:** Niyam par 0 contradiction.
- **Saboot:** ROADMAP 21 Dec track 3
- **Kis par tika:** 2.2
- **Chhote kadam** (kaise · kab):
  1. Har niyam ka source (kitaab line, science) — 1 ghanta — *kaise:* Har saancha niyam ke saath srot (kitaab line, science) · *kab:* Saancha bante waqt
  2. sach/gyaan jaanch — 1 ghanta — *kaise:* gyaan.py se sach jaanch · *kab:* Srot ke baad
  3. Dependency: fact badle to outputs dobara — 1 ghanta — *kaise:* Fact badle to us par bane outputs ki suchi (dobara banane ke liye) · *kab:* Gyaan jaanch ke baad

#### 34. 4.2 · Chhaya ke molecule ki science jaanch aage

- **Kis cheez ke liye (lakshya se):** molecule, charge, electron, ATP ka hisaab sahi
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Carbon ke alawa: sutra vs naam (OPSIN poora formula), charge aur proton/electron ka hisaab, energy (ATP) ka hisaab.
- **Kyon karna hai:** Subject-matter verified darja (4).
- **Kaise use hoga:** Chhaya ke molecule ki science aage tak jaanch.
- **Kahan use hoga:** Chhaya
- **Kahan lagega:** molecule_hisaab.py, hisaab.py
- **Kaise call hoga:** molecule_hisaab.py + hisaab.py.
- **Kab call hoga:** Tags stage ke baad.
- **Usse kya hoga:** Galat vigyan film tak nahi pahunchta.
- **Daayra:** Har chapter
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~3 ghante.
- **Kaise pata chalega:** 12.2/12.6 chhaya par 0 jhoothe aur jaanbujh galti pakde.
- **Saboot:** 12.2/12.6 chhaya
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. OPSIN se poora formula vs sutra — 1 ghanta — *kaise:* molecule_hisaab: OPSIN (rasayan.py) se poora formula vs chhaya ka sutra · *kab:* Tags stage ke baad
  2. Charge aur proton/electron hisaab — 1 ghanta — *kaise:* Charge aur proton/electron ka hisaab barabar · *kab:* Usi check mein
  3. ATP energy hisaab — 1 ghanta — *kaise:* ATP energy hisaab (kitna ATP bana) · *kab:* Usi check mein

#### 35. L.18 · Har cheez ka pakka id film, game aur notes mein

- **Kis cheez ke liye (lakshya se):** har cheez ka ek pakka id film, game, notes mein
- **Raasta 2 mein kahan:** B0 Neev: naap, teen set, saanjha model aur ids
- **Zaroori ya kab:** bana aur jaancha (24 Dec, PR #554, main par): bie/brain/pehchaan.py; chhaya, film, game, notes sab mein; asli VM run mein abhi istemal nahi
- **Kya karna hai:** Haal: Aanshik (vastu-kosh, kit ids). Pehla experiment: Thylakoid membrane ka ek naam sab jagah.
- **Kyon karna hai:** Lakshya L9, L10
- **Kaise use hoga:** Har cheez ka pakka id film, game aur notes mein.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** Naya (concept id).
- **Kab call hoga:** Har heading.
- **Usse kya hoga:** Ek cheez har jagah judi.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~4.8 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra, Claude
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Chhaya ke vastu-kosh (bie/brain/chhaya.py) ke id ko film, game, notes ka pakka id banana — 1 ghanta — *kaise:* Ek id schema · *kab:* R2 mein, 2.2 ke baad
  2. chhaya aur film form mein har cheez par id — 1.5 ghante — *kaise:* chhaya_film + studio_film · *kab:* Schema ke baad
  3. khel aur Living Book mein wahi id — 1.5 ghante — *kaise:* khel.py + studio_book · *kab:* Usi PR mein
  4. Test: ek heading ki film, game, notes mein id mile — 45 min — *kaise:* tests · *kab:* PR merge se pehle

#### 36. 2.3 · Film model se, Andar jao aur Navin ki awaaz ke saath

- **Kis cheez ke liye (lakshya se):** film model se, Andar jao, Navin ki awaaz
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Film ka form model ke events se (har chaal ka kaaran, R5); tap par andar jao (R1); awaaz: Navin ki apni (engine ka faisla Navin ka). Navin, 24 Dec 08:05 (vision 4): chhoo kar ghumana, zoom, kisi hisse ko alag (isolate) karke dekhna, aur process ke kisi bhi kadam par seedha pahunchna. Kadam tak pahunchne ka pehla hissa bana: film ka koi bhi hissa alag chalta hai (tools/film_hissa.py, player F.hissa).
- **Kyon karna hai:** L3 + L9; film code se banne ka saboot.
- **Kaise use hoga:** Film saancha se chalti hai; 'andar jao' aur Navin ki awaaz ke saath.
- **Kahan use hoga:** Film
- **Kahan lagega:** chhaya_film + saancha, studio_player (andar jao)
- **Kaise call hoga:** chhaya_film + saancha + studio_player (andar jao, naya).
- **Kab call hoga:** Film stage mein, saancha wali heading par.
- **Usse kya hoga:** Namune jaisi film BIE khud banata hai.
- **Daayra:** Ek heading → sab
- **Samay:** Claude ka kaam ~10.5 ghante (chhote kadam ka jod) + VM ~40 min + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude namuna ~1 din; BIE wala ~1 din; Navin verdict.
- **Kaise pata chalega:** Navin: namuna paas; BIE ki film blind A/B mein namune ke paas.
- **Saboot:** ROADMAP 21 Dec
- **Kis par tika:** 2.2, voice faisla
- **Chhote kadam** (kaise · kab):
  1. chhaya_film: saancha ke events se film form — 2 ghante — *kaise:* Writer saancha events padhe · *kab:* Saancha bante hi
  2. Har chaal ke saath kaaran (why-how field se) — 1.5 ghante — *kaise:* 2.10 ka field film mein · *kab:* Usi PR mein
  3. studio_player.html: tap par Andar jao (saancha se andar ka drishya) — 2 ghante — *kaise:* Player + saancha data · *kab:* Film form ke baad
  4. Andar ki 2.5D/3D duniya scene3d se (L.7 yahin) — 2 ghante — *kaise:* film_3d / scene3d.html · *kab:* Andar jao ke saath
  5. Awaaz Navin ke chune engine se — 1 ghanta — *kaise:* studio_voice · *kab:* 9.1 faisle ke baad
  6. Claude ka namuna (labelled demo) — 2 ghante — *kaise:* Upar ke code se ek film · *kab:* Code ke baad
  7. BIE ka VM job — VM ~40 min — *kaise:* codex_vm film job · *kab:* Namune ke baad
  8. Blind A/B page + Navin — 30 min + Navin — *kaise:* TG-4 page · *kab:* Dono ke baad

#### 37. 2.11 · Na boli cheez tap par khule (andar jao ki parat)

- **Kis cheez ke liye (lakshya se):** na boli cheez tap par khule
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** chal raha (24 Dec, PR #555, main par): player mein 'Kyun aur kaise?' ka button bana; 12.4.2 ki 479 lines mein 67 ko kadi mili; asli film mein dikhna baaki
- **Kya karna hai:** F-0a se jo screen par nahi aata (hisaab ka unsaid hissa, chain ke kadam) woh player mein chhupi parat: cheez par tap → 'kahan se aaya' ka chhota drishya (ATP ne phosphate diya), phir wahin lauto.
- **Kyon karna hai:** Dikhaya = bola bhi rahe aur gehrayi bhi na khoye (Navin ki chinta, 22 Dec).
- **Kaise use hoga:** Jo line nahi bolti par zaroori hai, woh tap par khulne wali parat mein.
- **Kahan use hoga:** Player + film form
- **Kahan lagega:** chhaya_film.by_hisaab (unsaid ko layer mein), studio_player (tap)
- **Kaise call hoga:** chhaya_film.by_hisaab (unsaid ko layer mein, naya) + studio_player (tap).
- **Kab call hoga:** Film form mein; bachcha tap kare tab dikhe.
- **Usse kya hoga:** Screen bhari nahi, gehrai bhi bachi.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~6.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 din.
- **Kaise pata chalega:** 12.2 line 31 par tap: ATP → ADP aur phosphate glucose par.
- **Saboot:** Navin 22 Dec; PR #536 said-only filter
- **Kis par tika:** 2.10
- **Chhote kadam** (kaise · kab):
  1. chhaya_film.by_hisaab: na bola hisaab tap-layer mein — 2 ghante — *kaise:* Writer · *kab:* Film form mein
  2. Player: tap → chhota drishya — 2 ghante — *kaise:* studio_player.html · *kab:* Layer ke baad
  3. Player: drishya se wapas usi pal — 1.5 ghante — *kaise:* Player · *kab:* Usi PR mein
  4. 12.2 line 31 (ATP → ADP) par test — 1 ghanta — *kaise:* tests · *kab:* PR merge se pehle

#### 38. 2.4 · Game conditions aur experiment ke saath

- **Kis cheez ke liye (lakshya se):** game: conditions, prayog, galatfahmi
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** chal raha (24 Dec, PR #555 aur #557, main par): model se 22 sawaal, jawab model khud nikaalta hai (saancha/sawaal.py); film mein pehla 'pehle socho' aur 'ulta socho' (12.6c, saancha/amino.py); game mein asli run baaki
- **Kya karna hai:** Bachcha condition badle (O₂ hata do, poison), pehle andaaza, phir chalaye (R4, R6); kh6 ke mechanisms ke saath. Navin, 24 Dec 08:05 (vision 6, 9): badli shart ka nateeja normal nateeje ke saath agal-bagal; passed games ke level ke kai mechanism, active recall aur scientific gameplay (khel ke niyam model se). Film mein pehla 'pehle socho' bana (saancha/amino.py socho, player socho card).
- **Kyon karna hai:** L4 + R6.
- **Kaise use hoga:** Game mein conditions aur experiment (pehle andaaza, phir chalao).
- **Kahan use hoga:** Game
- **Kahan lagega:** khel.py, khel player, saancha
- **Kaise call hoga:** khel.py + khel player + saancha.
- **Kab call hoga:** Khel stage mein.
- **Usse kya hoga:** Game sirf yaad nahi, samajh jaanchta hai.
- **Daayra:** Ek heading → sab
- **Samay:** Claude ka kaam ~7 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude namuna ~1 din; BIE ~1 ghanta VM.
- **Kaise pata chalega:** Navin verdict; play-tester clean.
- **Saboot:** ROADMAP 21 Dec
- **Kis par tika:** 2.2
- **Chhote kadam** (kaise · kab):
  1. khel.py: saancha ki conditions (O₂ hatao, poison) round mein — 2 ghante — *kaise:* Saancha se round data · *kab:* Saancha ke baad
  2. 'Pehle andaaza, phir chalao' round (kh6 mechanism) — 2 ghante — *kaise:* khel player JS · *kab:* Conditions ke baad
  3. Galat jawab se galatfahmi pehchaan, ulta sawaal (L.13) — 1.5 ghante — *kaise:* galatfahmi.json + khel · *kab:* Usi PR mein
  4. Hint se pehle 'tumne kya socha?' (L.17) — 1 ghanta — *kaise:* khel player · *kab:* Usi PR mein
  5. tools/khel_play.py play-test — 30 min — *kaise:* Bot playtest · *kab:* PR ke baad
  6. Navin ka verdict game par (12.4.2) — Navin — *kaise:* Card · *kab:* Play-test ke baad

#### 39. 2.5 · Living Book Campbell level par

- **Kis cheez ke liye (lakshya se):** Living Book notes Campbell level par
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Naya Living Book page: sawaal-title + kahani, 'poora lesson suno', close-up photo ke part buttons, 3D/2.5D model, labelled diagram tabs, scene cards (diagram + character + takeaway), 'yaad rakhein' + chhota sawaal, notes jo tasveer ka hissa jalaayein, tulna table, Hindi button — 10 blocks (Navin ka 3 Dec ka Campbell reference). Navin, 24 Dec 08:05 (vision 8): detailed notes, interactive diagrams (chhoo kar hissa khule), 3D models aur supplementary knowledge (L.29).
- **Kyon karna hai:** L5: bachcha bina film ke chapter samajh le. Navin, 3 Dec: "aas paas bhi nhi hai".
- **Kaise use hoga:** Living Book Campbell ke level par: padhne layak, chitra aur sawaal ke saath.
- **Kahan use hoga:** Living Book
- **Kahan lagega:** studio_book.py, studio_book_player.html (naya roop)
- **Kaise call hoga:** studio_book.py + studio_book_player.html (naya roop).
- **Kab call hoga:** Chapter ki filmon ke baad, studio book job mein.
- **Usse kya hoga:** Notes jo kitaab se behtar padhaate.
- **Daayra:** Ek heading → sab
- **Samay:** Claude ka kaam ~9.5 ghante (chhote kadam ka jod) + VM ~15 min + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude namuna ~1–2 din; BIE writer ~1 din.
- **Kaise pata chalega:** Navin verdict.
- **Saboot:** baad-ki-baatein #3; 12.6 notes ki kami
- **Kis par tika:** 2.2
- **Chhote kadam** (kaise · kab):
  1. Navin se page ka dhaancha (card, 2–3 roop) — 30 min + Navin — *kaise:* AskUserQuestion · *kab:* Charan 2 mein, film ke baad
  2. studio_book.py: Campbell ke 10 blocks ka form — 2 ghante — *kaise:* Naya form + test · *kab:* Dhaancha tay hone par
  3. Blocks ke liye saancha/script se data — 2 ghante — *kaise:* 2.1 ke fields se · *kab:* Form ke baad
  4. studio_book_player.html: naye blocks — 2 ghante — *kaise:* Player · *kab:* Data ke baad
  5. Player: chitra, sawaal, gehraai (teen parat) — 2 ghante — *kaise:* Player · *kab:* Usi PR mein
  6. 12.4.2 par Claude ka namuna + Navin — 1 ghanta + Navin — *kaise:* Ek page · *kab:* Player ke baad
  7. BIE writer ko form (VM job) — 1.5 ghante + VM — *kaise:* studio book job · *kab:* Verdict ke baad
  8. 12.6 par bhi chalana (pehle se bani script) — VM ~15 min — *kaise:* Wahi job · *kab:* Usi din
  9. Concept map block: heading ke concepts ka jaal, tap par us hisse par jaana — 1.5 ghante — *kaise:* studio_book.py ka naya block; jaal naksha (R2) se · *kab:* Baaki blocks ke saath

#### 40. 2.6 · Tutor levels 1–2 film, game, notes mein

- **Kis cheez ke liye (lakshya se):** tutor level 1–2 film, game, notes mein
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Level 1: tap par cheez ka naam aur id; Level 2: doubt par film ruke, wahi pal, model se kadam dar kadam (doubt demo v2 ka tareeka), doubt register. Level 3 (naya reasoning, paid AI) Navin ke faisle tak nahi. Navin, 24 Dec 08:05 (vision 5, 10): 'Mujhe dikhao' (bachcha jo dekhna maange, model ka woh kadam film mein khule), why-how chain (2.10) aur why-not (2.14) isi tutor mein; aage ka intelligent tutor Level 3 ke saath.
- **Kyon karna hai:** L9.
- **Kaise use hoga:** Bachcha film/game/notes mein tap karke level 1–2 ki madad paata hai.
- **Kahan use hoga:** Tutor
- **Kahan lagega:** studio_player (tap), saancha model, script ki why-how chain
- **Kaise call hoga:** studio_player (tap) + saancha model + script ki why-how chain.
- **Kab call hoga:** Jab bachcha kisi cheez par tap kare.
- **Usse kya hoga:** Har bachche ko apne level ka samjhaav.
- **Daayra:** Ek heading → sab
- **Samay:** Claude ka kaam ~12 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude namuna ~1 din.
- **Kaise pata chalega:** Navin verdict; pehli baar sahi jawab ka hissa.
- **Saboot:** Lakshya L9; doubt demo
- **Kis par tika:** 2.2, 2.3
- **Chhote kadam** (kaise · kab):
  1. Level 1: tap par cheez ka naam aur pakka id (L.18 se) — 2 ghante — *kaise:* studio_player.html · *kab:* L.18 ke baad
  2. Tap par sawaal (L.12): cheez ka chhota packet tutor ko — 1.5 ghante — *kaise:* Player + packet · *kab:* Usi PR mein
  3. Level 2: doubt par film ruke — 1.5 ghante — *kaise:* Player · *kab:* Level 1 ke baad
  4. Level 2: saancha se agla kadam dikhe — 2 ghante — *kaise:* saancha events · *kab:* Usi PR mein
  5. Doubt register (sahmati ke saath, data bank) — 1 ghanta — *kaise:* tools/data_bank.py · *kab:* Usi PR mein
  6. Game aur notes mein wahi tap — 1.5 ghante — *kaise:* khel + book player · *kab:* Usi hafte
  7. Sawaal ka ped: har jawab ke saath 2-3 agle sawaal ke button — 1.5 ghante — *kaise:* Doubt bank ke card mein 'agla' field; why-how chain se · *kab:* Doubt bank ke saath
  8. BIE ka raaz: tutor BIE ya film kaise bani kabhi na bataye; code pehle hi roke — 1 ghanta — *kaise:* Player mein rok + test (10 chaalak sawaal) · *kab:* Tutor kisi bachche ko dikhane se pehle

#### 41. 2.17 · Doosre vishay se jodna: jis cheez ki neev doosre vishay mein hai, uska chhota hissa khule

- **Kis cheez ke liye (lakshya se):** neev ki kami doosre vishay se wahin bhare
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Line ya concept jiske liye doosra vishay chahiye (redox → Chemistry, pH → Chemistry/Maths, taaqat/pressure → Physics): tap par us vishay ka chhota hissa khule, phir usi pal wapas. Pehle likha hua chhota jawab; jab us vishay ki film ban jaaye to wahi film ka hissa (naya kharcha nahi).
- **Kyon karna hai:** Navin: tutor 'cross subject link, gehrai tak' (21 Dec); 22 Dec ki 8 features ki suchi mein Cross-subject.
- **Kaise use hoga:** Bachcha tap kare ya tutor khud sujhaye.
- **Kahan use hoga:** Film + game + notes + tutor
- **Kahan lagega:** bie/brain/saancha/ (naya, kadam 2.2 banata hai): concept par 'prereq' id; bie/brain/studio_player.html
- **Kaise call hoga:** Player ka wahi tap raasta jo Andar jao ka hai.
- **Kab call hoga:** 2.6 ke saath.
- **Usse kya hoga:** Neev ki kami wahin bhar jaati hai.
- **Daayra:** Har vishay
- **Samay:** Claude ka kaam ~4.5 ghante (chhote kadam ka jod)
- **Kaise pata chalega:** 12.4.2 mein redox par tap → chhota Chemistry hissa → usi pal wapas; Navin ka verdict.
- **Saboot:** Chat T3050, T3102; Navin 23 Dec 22:52
- **Kis par tika:** L.18, 2.11, 2.6
- **Chhote kadam** (kaise · kab):
  1. Line par 'neev kis vishay ki' field, writer ke prerequisites se — 1 ghanta — *kaise:* Script ke prerequisites field se · *kab:* 2.6 shuru hote hi
  2. Tap → chhota hissa → wapas (Andar jao ka raasta) — 1.5 ghante — *kaise:* studio_player.html tap raasta · *kab:* Field ke baad
  3. 12.4.2: redox ka chhota hissa, jaancha hua — 1.5 ghante — *kaise:* Claude likhe, sach.py jaanche · *kab:* Player ke baad
  4. Test: hissa khulne ke baad film usi pal se chale — 30 min — *kaise:* tests/test_studio_films.py · *kab:* PR merge se pehle

#### 42. 2.7 · Ek aur bhasha poori (English ya Hindi)

- **Kis cheez ke liye (lakshya se):** ek aur bhasha poori
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Script, awaaz, subtitles, screen labels doosri bhasha mein; layout aur timing dobara (ankahi baat 9).
- **Kyon karna hai:** L7.
- **Kaise use hoga:** Ek aur bhasha mein poori heading (film, awaaz, timing).
- **Kahan use hoga:** Bhasha
- **Kahan lagega:** studio_dub, studio_voice, studio_film timing
- **Kaise call hoga:** studio_dub + studio_voice + studio_film timing.
- **Kab call hoga:** Heading ke pass hone ke baad, dub job mein.
- **Usse kya hoga:** Doosri bhasha ke bachche ke liye wahi film.
- **Daayra:** Ek heading → sab
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod) + VM ~1 ghanta + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~4 ghante; VM ~1 ghanta.
- **Kaise pata chalega:** Navin verdict.
- **Saboot:** Lakshya L7; ankahi 9
- **Kis par tika:** 2.3
- **Chhote kadam** (kaise · kab):
  1. studio_dub: script aur labels doosri bhasha — 1 ghanta — *kaise:* studio_dub · *kab:* Heading paas hone ke baad
  2. Timing dobara (bhasha ki lambai) — 2 ghante — *kaise:* studio_film timing · *kab:* Dub ke baad
  3. Awaaz + subtitles — VM ~1 ghanta — *kaise:* studio_voice job · *kab:* Timing ke baad
  4. Navin verdict — 20 min (Navin) — *kaise:* Card · *kab:* Awaaz ke baad

#### 43. 2.8 · Exam pattern aur question bank

- **Kis cheez ke liye (lakshya se):** exam pattern aur question bank
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** NEET/board pattern ke sawaal heading se (PYQ lab ke models se jaanche), galat options galatfahmi se jude.
- **Kyon karna hai:** Course ka assessment hissa.
- **Kaise use hoga:** Exam ke dhang ke sawaal aur question bank, heading se jude.
- **Kahan use hoga:** Assessment
- **Kahan lagega:** studio_pyq, pyq_*, khel (challenge)
- **Kaise call hoga:** studio_pyq + pyq_* + khel (challenge).
- **Kab call hoga:** Heading ke baad pyq job mein; khel challenge mein.
- **Usse kya hoga:** Padhai ke baad exam ki taiyaari ek jagah.
- **Daayra:** Ek heading → sab
- **Samay:** Claude ka kaam ~7 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 din.
- **Kaise pata chalega:** Navin verdict.
- **Saboot:** ROADMAP 21 Dec point 1
- **Kis par tika:** 2.1
- **Chhote kadam** (kaise · kab):
  1. studio_pyq: NEET/board pattern ka form — 2 ghante — *kaise:* Form + test · *kab:* Heading ke baad
  2. pyq_models se jawab code se jaanchna — 1.5 ghante — *kaise:* pyq_models · *kab:* Form ke baad
  3. pyq_math se numerical jawab — 1.5 ghante — *kaise:* pyq_math · *kab:* Usi PR mein
  4. Galat options galatfahmi bank se — 2 ghante — *kaise:* galatfahmi.json · *kab:* Jaanch ke baad

#### 44. 2.18 · Sahi samay par dohrana: jo bachcha bhool raha hai wahi wapas aaye

- **Kis cheez ke liye (lakshya se):** padha hua yaad rahe
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Game, Living Book aur test ke jawab har concept ID par jodo; jo kamzor ya purana ho uska chhota sawaal ya game round kuch din baad wapas. Prerequisite kamzor ho to pehle woh.
- **Kyon karna hai:** Navin ka vision: course mein revision aur active recall (17 Dec); 8 features ki suchi mein Revision.
- **Kaise use hoga:** App mein bachche ke khaate ke saath; BIE sirf niyam aur sawaal deta hai.
- **Kahan use hoga:** Game + notes + test
- **Kahan lagega:** bie/brain/khel.py, bie/brain/studio_book.py; concept ID L.18 se
- **Kaise call hoga:** Code ka niyam (AI nahi).
- **Kab call hoga:** Game aur question bank ke baad.
- **Usse kya hoga:** Padha hua yaad rehta hai.
- **Daayra:** Har heading
- **Samay:** Claude ka kaam ~4.5 ghante (chhote kadam ka jod)
- **Kaise pata chalega:** Ek bachche ke jawabon se agle din ke 3 sawaal sahi chune gaye (test data par).
- **Saboot:** Baatein: mastery aur spaced revision; Navin 23 Dec 22:52
- **Kis par tika:** L.18, 2.4, 2.8
- **Chhote kadam** (kaise · kab):
  1. Jawab → concept ID ka record ka roop (bachche ka naam nahi) — 1 ghanta — *kaise:* khel.py aur studio_book.py ka jawab roop · *kab:* L.18 ke ids ban jaane par
  2. Kab wapas aaye ka niyam, code mein — 1.5 ghante — *kaise:* bie/brain mein chhota code niyam · *kab:* Record ke baad
  3. Game aur Living Book mein 'aaj dohrao' hissa — 1.5 ghante — *kaise:* Player page · *kab:* Niyam ke baad
  4. Test: kamzor concept pehle aaye — 30 min — *kaise:* tests · *kab:* PR merge se pehle

#### 45. 2.16 · Chapter ki shuruaat, Summary aur Exercises: namuna Chapter 12 par

- **Kis cheez ke liye (lakshya se):** chapter ki shuruaat, Summary, Exercises
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Kitaab sirf headings nahi: har chapter ki shuruaat (opening), ant ka Summary aur Exercises bhi bachche tak jaane hain. Chapter 12 ke material mein opening ki script kisi ne nahi likhi. Teeno ka roop tay karna: opening = chapter ka sawaal aur kahani; Summary = bani filmon aur notes se revision (naya nahi); Exercises = NCERT ke abhyaas prashn sawaal bank mein aur unke hal.
- **Kyon karna hai:** Lakshya 'kitaab end to end' mein opening, Summary, Exercises bhi aate hain; aaj kisi ka kadam nahi tha.
- **Kaise use hoga:** Har chapter ke job mein 'opening', 'summary', 'exercises' hisse.
- **Kahan use hoga:** Script + film + sawaal + notes
- **Kahan lagega:** bie/brain/sawaal_banao.py, bie/brain/studio_book.py, .claude/skills/bie-script-writer/SKILL.md
- **Kaise call hoga:** tools/vm_claude.py job (hissa: opening/summary/exercises).
- **Kab call hoga:** 12.4.2 ke namunon ke baad, production se pehle.
- **Usse kya hoga:** Poora chapter, sirf headings nahi.
- **Daayra:** Har chapter
- **Samay:** Claude ka kaam ~6.5 ghante (chhote kadam ka jod) + VM ~1 ghanta + Navin ka samay
- **Kaise pata chalega:** Chapter 12 ki opening script aur film, Summary ka revision page aur Exercises ke sawaal-hal bane; Navin ka verdict.
- **Saboot:** Chapter12_material (opening ki script kisi ne nahi likhi, 22 Dec); lakshya 21 Dec
- **Kis par tika:** 2.1, 2.8
- **Chhote kadam** (kaise · kab):
  1. Writer skill mein opening/Summary/Exercises ka roop (niyam, gold se) — 1.5 ghante — *kaise:* bie-script-writer skill ki SKILL.md mein naya hissa · *kab:* 2.8 ke baad
  2. Job mein 'hissa' field + test — 1 ghanta — *kaise:* tools/vm_claude.py job field + tests · *kab:* Skill ke saath
  3. Chapter 12 opening script — VM ~20 min — *kaise:* VM Claude writer job · *kab:* Field ke baad
  4. Opening ki film (kahani wala saancha) — VM ~40 min — *kaise:* Film job (kahani saancha) · *kab:* Script ke baad
  5. Summary: bani filmon aur notes se revision page — 2 ghante — *kaise:* studio_book.py revision page · *kab:* Filmon ke baad
  6. Exercises: NCERT prashn sawaal_suchi mein + hal — 2 ghante — *kaise:* sawaal_banao.py + sawaal_suchi.json · *kab:* Summary ke saath
  7. Navin ka verdict (opening, Summary, Exercises) — Navin — *kaise:* Card · *kab:* Sab ban jaane par

#### 46. 2.9 · Namune se BIE: har hissa BIE khud banaye

- **Kis cheez ke liye (lakshya se):** har namuna BIE khud banaye (capability tabhi)
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** chal raha (24 Dec): model likhne ka VM stage (tools/vm_claude_saancha.py, PR #554, main par, Navin ki haan 12:30); pehla run ho gaya (VM job m1-saancha-1242, Navin ki haan 13:01): BIE ke writer ne 12.4.2 ka model khud likha, code jaanch 0 galti doosre round mein, Claude ke model se 6/6 kadam aur ginti 5/6 (fark sirf aadhaar), 21 minute, ₹0, ~4.4 lakh token padhe aur ~64 hazaar likhe; baaki: har namune ke baad uska stage
- **Kya karna hai:** Har passed namune ke baad wahi kaam BIE ke stages se; tab hi capability.
- **Kyon karna hai:** Demo kabhi capability nahi (CLAUDE.md).
- **Kaise use hoga:** Namune ka har hissa BIE ke stage se bane, haath se nahi.
- **Kahan use hoga:** Sab
- **Kahan lagega:** VM stages
- **Kaise call hoga:** VM stages (script, tags, film, khel, studio).
- **Kab call hoga:** Charan 2 ke ant mein, ek heading par poori raah.
- **Usse kya hoga:** Ek button wali raah ka pehla poora saboot.
- **Daayra:** Ek heading → sab
- **Samay:** Claude ka kaam ~3.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Har hisse par ~1 din.
- **Kaise pata chalega:** BIE ka output blind mein namune ke barabar.
- **Saboot:** CLAUDE.md learning track
- **Kis par tika:** 2.1–2.8
- **Chhote kadam** (kaise · kab):
  1. Har namune ke baad uska VM stage — 1 ghanta Claude + VM (har hissa) — *kaise:* codex_vm job · *kab:* Har namune ke verdict ke baad
  2. Blind A/B: BIE vs Claude ka namuna — 30 min (har hissa) — *kaise:* TG-4 page · *kab:* Stage ke baad
  3. Farak ki suchi — 1 ghanta — *kaise:* A/B se · *kab:* A/B ke baad
  4. Seekh → BIE PR — 2 ghante — *kaise:* Skill/code · *kab:* Suchi ke baad

### S Tezi aur kharcha: lakshya ke budget tak

#### 47. 3.1 · Lean writer majboot karke production mein

- **Kis cheez ke liye (lakshya se):** script ka budget: lean writer production mein
- **Raasta 2 mein kahan:** B2 Sasta aur tez, quality ke taale ke saath
- **Zaroori ya kab:** chal raha (24 Dec): Physics 2.1 par lean (35 kadam, 23 lakh token) aur naya writer (104 kadam, 1.21 crore); AI review B 8.1 aur 8.2, A 7.5 aur 7.0; dost aur Navin ('shayad') ne B chuni. Navin 21:52 'jo haan aajmao': 2.3 par naya, naya + kitaab ki lines file mein, aur lean: teeno bane (25 Dec), har ek 84–92 lakh token, yaani 2.3 par lean sasta nahi nikla; Astra ke do andhe review dono naye writer (Y) ke haq mein (8.5, 8.6), lean 7.9 aur 8.2 (exam ki gehrai sabse zyada, par k11 ki science galti), kitaab ki lines file mein 8.1 aur 8.1. Naya writer production mein rehta hai; lean ko naye writer ki khoobiyan (ek chalti misaal, sawaal ke baad rukna, disha pehle) chahiye, tabhi agla prayog
- **Kya karna hai:** Lean ki kamiyan (12.4.1 par kabhi pehla nahi) teacher brief aur jaanch se theek; phir 4–6 headings blind (Gemini + ChatGPT + Claude ki science jaanch); Navin ki haan par production.
- **Kyon karna hai:** Script ka kharcha −70% aur; lakshya: chapter ki script ~1 ghanta, hafte ka 1–2% (Navin 20 Dec).
- **Kaise use hoga:** Lean writer (kam token) production ka raasta bane.
- **Kahan use hoga:** Script
- **Kahan lagega:** tools/vm_claude.py (lean)
- **Kaise call hoga:** tools/vm_claude.py (lean mode).
- **Kab call hoga:** Har script job par.
- **Usse kya hoga:** Script sasti aur tez, quality wahi.
- **Daayra:** Har chapter
- **Samay:** Claude ka kaam ~4.5 ghante (chhote kadam ka jod) + VM ~25 min + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 din; VM ~6 headings × 25 min.
- **Kaise pata chalega:** Blind mein lean ≥ new; token −60% se zyada.
- **Saboot:** STATUS 20–21 Dec; S-18
- **Kis par tika:** 0.3
- **Chhote kadam** (kaise · kab):
  1. 12.4.1 lean ki kamiyan suchi — 1 ghanta — *kaise:* Run + reviews se · *kab:* Charan S shuru
  2. Teacher brief theek — 1.5 ghante — *kaise:* tools/vm_claude.py lean · *kab:* Suchi ke baad
  3. Lean ki jaanch theek — 1.5 ghante — *kaise:* Usi file mein · *kab:* Usi PR mein
  4. 4–6 nayi headings par blind — VM ~25 min har ek — *kaise:* Jobs · *kab:* Code ke baad
  5. Bahari science review (Navin bhejein) — Navin — *kaise:* Gemini/ChatGPT · *kab:* Blind ke saath
  6. Naap ka saar — 30 min — *kaise:* Tokens + scores · *kab:* Review ke baad
  7. Navin ki haan → lean default — Navin — *kaise:* Card · *kab:* Saar ke baad

#### 48. 3.7 · Kai headings ek call mein: script aur chhaya ke har call ka bojh ghatana

- **Kis cheez ke liye (lakshya se):** script aur chhaya ka budget: kai headings ek call mein
- **Raasta 2 mein kahan:** B2 Sasta aur tez, quality ke taale ke saath
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Aaj har call skill, gold aur yaadein dobara padhta hai (lean 12.4.1: 25 calls). Ek chapter ki 3–5 headings ek writer baithak mein, aur chhaya script ke saath usi baithak mein: call kam, bojh ek baar.
- **Kyon karna hai:** Script aur chhaya ka budget (≤1.7 M ek heading); aaj lean 4.4 M + chhaya 2.2 M.
- **Kaise use hoga:** Job field 'headings' mein kai headings; writer ek baithak mein likhta.
- **Kahan use hoga:** Script + chhaya
- **Kahan lagega:** tools/vm_claude.py + tools/vm_claude_tags.py
- **Kaise call hoga:** tools/codex_vm.py job (headings: [...]).
- **Kab call hoga:** Lean ke baad, production se pehle.
- **Usse kya hoga:** Script aur chhaya ka kharcha aadha.
- **Daayra:** Har chapter
- **Samay:** Claude ka kaam ~5.5 ghante (chhote kadam ka jod) + VM ~1 ghanta. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~5 ghante; VM ek chapter.
- **Kaise pata chalega:** Ek chapter par heading ka token (script + chhaya) aaj se aadha ya kam, blind mein quality barabar.
- **Saboot:** 20–21 Dec lean ki seekh (har call skill + gold + yaadein dobara)
- **Kis par tika:** 3.1
- **Chhote kadam** (kaise · kab):
  1. Job mein kai headings ka roop + test — 1.5 ghante — *kaise:* tools/codex_vm.py mein 'headings' field + tests · *kab:* 3.1 ke baad
  2. Writer baithak: ek ke baad ek heading, ek copy — 2 ghante — *kaise:* tools/vm_claude.py: ek session mein headings ek ke baad ek · *kab:* Field ke baad
  3. Chhaya usi baithak mein (tags task jodna) — 1.5 ghante — *kaise:* tools/vm_claude_tags.py ka task writer ki baithak mein · *kab:* Usi PR mein
  4. 3 headings par blind — VM ~1 ghanta — *kaise:* Ek chapter ki 3 headings ka job · *kab:* Code ke baad
  5. Naap: token, samay, quality — 30 min — *kaise:* SUMMARY turn_log + blind page · *kab:* Job ke baad

#### 49. 3.2 · Film plan aur place ke token kam (formats pehle se)

- **Kis cheez ke liye (lakshya se):** film ka budget: plan aur jagah ke token
- **Raasta 2 mein kahan:** B2 Sasta aur tez, quality ke taale ke saath
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Maker ko formats aur maps ka roop message mein (#514 ki khoj: woh BIE code padhta hai); plan ~5 M aur place ~4.4 M par naap.
- **Kyon karna hai:** Film part ka AI kharcha (12.6: 98.7 M saat parts).
- **Kaise use hoga:** Film yojana ke prompt mein format pehle se, kam token.
- **Kahan use hoga:** Film
- **Kahan lagega:** vm_claude_film.plan_task, command
- **Kaise call hoga:** vm_claude_film.plan_task / command.
- **Kab call hoga:** Har film job par.
- **Usse kya hoga:** Film ka kharcha kam.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~2 ghante (chhote kadam ka jod) + VM ~1 ghanta. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~3 ghante; VM ek heading.
- **Kaise pata chalega:** Plan+place −40%.
- **Saboot:** t1b/t1c naap (19 Dec)
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Formats/maps ka roop maker ke message mein — 1.5 ghante — *kaise:* vm_claude_film.plan_task: formats aur maps maker ke message mein pehle se · *kab:* Agle film PR mein
  2. Ek heading par plan+place token naap — VM 1 ghanta — *kaise:* Ek heading par plan + place ke token naapna (SUMMARY turn_log) · *kab:* PR merge ke baad
  3. Turn log se fark — 30 min — *kaise:* Turn log se pehle-baad ka farak · *kab:* Naap ke baad

#### 50. 3.3 · Game ka AI review code se kam

- **Kis cheez ke liye (lakshya se):** game ka budget: AI review code se
- **Raasta 2 mein kahan:** B2 Sasta aur tez, quality ke taale ke saath
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Game ki aankh aur play-tester jitna pakadte hain, review utna kam; review sirf naye kind par.
- **Kyon karna hai:** Game 25 M mein ~16.5 M review (Navin, 15 Dec: code saabit ho tab).
- **Kaise use hoga:** Game ki galti code pakde, AI review kam.
- **Kahan use hoga:** Game
- **Kahan lagega:** vm_claude_khel, khel_play, khel_eye_test
- **Kaise call hoga:** vm_claude_khel + khel_play + khel_eye_test.
- **Kab call hoga:** Har khel job par.
- **Usse kya hoga:** Game sasta aur pakka.
- **Daayra:** Har game
- **Samay:** Claude ka kaam ~5 ghante (chhote kadam ka jod) + VM ~1 ghanta. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 din.
- **Kaise pata chalega:** Ek game par review 0 aur faults wahi pakde.
- **Saboot:** STATUS 19 Dec
- **Kis par tika:** 0.3
- **Chhote kadam** (kaise · kab):
  1. Pichhle game runs: khel_play/aankh ne kya pakda, AI review ne kya — 1.5 ghante — *kaise:* SUMMARY + reports · *kab:* Khel ke agle kaam se pehle
  2. Code se naya pakad (jo sirf AI pakadta tha) — 2 ghante — *kaise:* khel_eye_test / khel.py · *kab:* Ginti ke baad
  3. AI review sirf nayi kism par — 1.5 ghante — *kaise:* vm_claude_khel · *kab:* Usi PR mein
  4. Ek game par review 0 ka job — VM ~1 ghanta — *kaise:* Job · *kab:* Code ke baad

#### 51. 2.15 · 10th-pass review ki code parat

- **Kis cheez ke liye (lakshya se):** review ka budget: 10th-pass review pehle code
- **Raasta 2 mein kahan:** B2 Sasta aur tez, quality ke taale ke saath
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** AI student aur doosre reviewer se pehle code ki jaanch ki parat (design v2 padav 2a) poori.
- **Kyon karna hai:** studio_student hai par code parat adhoori.
- **Kaise use hoga:** AI review se pehle code saari aasaan galtiyan pakad leta hai.
- **Kahan use hoga:** Review
- **Kahan lagega:** bie/brain/studio_student.py
- **Kaise call hoga:** studio_student (code layer, naya).
- **Kab call hoga:** Review job se pehle.
- **Usse kya hoga:** AI review sasta aur kam.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~4 ghante.
- **Kaise pata chalega:** Code parat ki ginti report mein.
- **Saboot:** register A
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Code checks ek jagah — 2 ghante — *kaise:* studio_student mein code ki parat: aasaan galtiyan pehle code pakde · *kab:* Review job se pehle
  2. Report — 1 ghanta — *kaise:* Report: code ne kya pakda, AI ko kya bheja · *kab:* Usi job mein
  3. Test — 1 ghanta — *kaise:* tests/test_studio_student.py · *kab:* PR merge se pehle

#### 52. A.7 · Almaari ek card format: line, verdict, kyun; ek index; librarian

- **Kis cheez ke liye (lakshya se):** film ka budget: almaari se dobara istemal
- **Raasta 2 mein kahan:** B2 Sasta aur tez, quality ke taale ke saath
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Har almaari cheez (tasveer, saancha, icon, 3D, awaaz, misaal) ek card format mein: kis line ke liye bani, Navin ka verdict aur kyun, version; ek tez index (Hindi/English/Hinglish naam); librarian batata hai kitni cheezein hain, kitni milti-julti, kitni nayi chahiye. Asset srot (SVG pehle, khule licence) aur credits bhi card par.
- **Kyon karna hai:** NIYAM D8 (har entry line, verdict, kyun rakhe) aur 8 Dec 'almaari = library + librarian'; aaj picture_library mein yeh khaane nahi.
- **Kaise use hoga:** Film stage tasveer maangne se pehle librarian se poochhta hai.
- **Kahan use hoga:** Almaari
- **Kahan lagega:** tools/picture_library.py + bie/brain/almaari/ + film_almaari.py
- **Kaise call hoga:** picture_library.card(...) (line, verdict, why naye khaane) + almaari.index (naya).
- **Kab call hoga:** Har film stage mein tasveer maangne se pehle; har verdict ke baad card par.
- **Usse kya hoga:** Pass hui cheez dobara kaam aaye, kharcha ghate.
- **Daayra:** Har heading
- **Samay:** Claude ka kaam ~8 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 din.
- **Kaise pata chalega:** 11.6.3a ki shelf ke har card mein line, verdict, kyun; index se naam par cheez milti hai; librarian ki report ek heading par.
- **Saboot:** NIYAM D8; chat c037 T1643–T1647, c051 T2358 (register Baatein)
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. picture_library card: line, verdict, why + tests — 2 ghante — *kaise:* tools/picture_library.py · *kab:* Agle almaari PR mein
  2. Index: Hindi/English/Hinglish naam — 2 ghante — *kaise:* almaari index (naya) · *kab:* Card ke baad
  3. Index se khoj + test — 1 ghanta — *kaise:* tests · *kab:* Usi PR mein
  4. Librarian report: chahiye / hai / milta-julta — 2 ghante — *kaise:* Naya function · *kab:* Index ke baad
  5. 11.6.3a shelf ko naye card par — 1 ghanta — *kaise:* Data · *kab:* Report ke baad

#### 53. A.1 · Tasveer ka budget (ankahi 1)

- **Kis cheez ke liye (lakshya se):** tasveer ka budget naap
- **Raasta 2 mein kahan:** B2 Sasta aur tez, quality ke taale ke saath
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Kitaab mein ~20,000 tasveerein; plan ki image limit naapni; almaari se reuse (D8 ke andar).
- **Kyon karna hai:** Speed.
- **Kaise use hoga:** Ek kitaab mein kitni tasveerein, kitna kharcha, pehle se tay.
- **Kahan use hoga:** Tasveer
- **Kahan lagega:** vm_image, almaari
- **Kaise call hoga:** vm_image + almaari (budget, naya).
- **Kab call hoga:** Har tasveer maangne se pehle.
- **Usse kya hoga:** Kharcha kaabu mein.
- **Daayra:** Kitaab
- **Samay:** Claude ka kaam ~1 ghanta (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Naap ~1 ghanta.
- **Kaise pata chalega:** Image limit ka number.
- **Saboot:** register.md ankahi 1
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Plan ki image limit naapo — 30 min — *kaise:* Codex plan ki image limit (SUMMARY usage) naapna · *kab:* Agli kitaab se pehle
  2. Almaari reuse % — 30 min — *kaise:* Almaari se dobara istemal % (picture_library) · *kab:* Naap ke saath

#### 54. 1.16 · Chitra kaarkhana: pehle sketch, phir tasveer

- **Kis cheez ke liye (lakshya se):** tasveer pehli baar sahi: pehle sketch
- **Raasta 2 mein kahan:** B2 Sasta aur tez, quality ke taale ke saath
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Tasveer maangne se pehle code ek kaccha sketch (jagah, hisse, rang) banaye; tasveer usi par.
- **Kyon karna hai:** Baat hui, BIE mein nahi: tasveer line se mel nahi khaati, dobara maangni padti.
- **Kaise use hoga:** Har nayi tasveer ek sketch se shuru hoti hai.
- **Kahan use hoga:** Tasveer
- **Kahan lagega:** vm_image, chhaya_board, aankh
- **Kaise call hoga:** chhaya_board sketch → vm_image (sketch ke saath, naya).
- **Kab call hoga:** Film stage mein, tasveer maangne se pehle.
- **Usse kya hoga:** Tasveer pehli baar mein sahi.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~6 ghante (chhote kadam ka jod) + VM ~30 min. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 din.
- **Kaise pata chalega:** Tasveer dobara maangne ki ginti kam.
- **Saboot:** register A
- **Kis par tika:** 1.9
- **Chhote kadam** (kaise · kab):
  1. chhaya_board par sketch form (dibbe, teer, naam) — 1.5 ghante — *kaise:* Naya sketch roop + test · *kab:* Film stage mein tasveer maangne se pehle
  2. Planner se sketch bharwana, ek heading par — 1.5 ghante — *kaise:* Scene-planner skill mein sketch ka kadam · *kab:* Usi PR ke baad
  3. tools/vm_image.py ko sketch saath dena — 1 ghanta — *kaise:* Prompt ke saath sketch tasveer · *kab:* Usi PR mein
  4. vm_image job ek heading par — VM ~30 min — *kaise:* Ek heading ki tasveerein · *kab:* Code ke baad
  5. aankh se milan: bani tasveer sketch ke hisson se mili? — 1.5 ghante — *kaise:* aankh.parts vs sketch dibbe · *kab:* Tasveer aane ke baad
  6. Pehle-baad naap: dobara banaayi gayi tasveerein kitni ghati — 30 min — *kaise:* Job SUMMARY se · *kab:* Usi din

#### 55. A.3 · Sirf badla hua dobara bane (ankahi 4)

- **Kis cheez ke liye (lakshya se):** samay: sirf badla hua dobara bane
- **Raasta 2 mein kahan:** B2 Sasta aur tez, quality ke taale ke saath
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Content se cache: tasveer, awaaz, layers; form_again aur resume_from hai; awaaz ka cache poora nahi.
- **Kyon karna hai:** Speed.
- **Kaise use hoga:** Sirf jo badla wahi dobara bane.
- **Kahan use hoga:** Build
- **Kahan lagega:** film_build, studio_voice
- **Kaise call hoga:** film_build + studio_voice (cache, naya).
- **Kab call hoga:** Har re-build par.
- **Usse kya hoga:** Samay aur kharcha bachta hai.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~3 ghante.
- **Kaise pata chalega:** Ek fix par rebuild ka samay.
- **Saboot:** ankahi 4
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Awaaz ka content cache — 2 ghante — *kaise:* studio_voice: line ke text ka hash → awaaz cache · *kab:* Agle awaaz PR mein
  2. Rebuild samay naap — 1 ghanta — *kaise:* film_build rebuild samay pehle-baad · *kab:* Cache ke baad

### R3 Kitab, courses aur saancha-kit (namune jo maangein)

#### 56. 6.1 · Biology ka hissa SAB 2d (Raasta 1c se pehle)

- **Kis cheez ke liye (lakshya se):** Biology kitaab ke registers poore
- **Raasta 2 mein kahan:** B3 Poora chapter: 11, phir 13
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Biology ke liye: naam aur taxonomy (R6, jeev), sourced facts aur species-verified tasveer (R5, R15), Summary vs body (R8), qualifiers (R10), rang (R14).
- **Kyon karna hai:** Biology ki poori kitaab (lakshya).
- **Kaise use hoga:** Biology ka SAB 2d hissa (tathya, jeev, mel, rang) chale.
- **Kahan use hoga:** Kitaab ki jaanch
- **Kahan lagega:** tathya, jeev, mel, rang_kunji
- **Kaise call hoga:** tathya, jeev, mel, rang_kunji (kitaab-jaanch).
- **Kab call hoga:** Script stage se pehle har Biology chapter par.
- **Usse kya hoga:** Writer ko kitaab ki kamiyan pehle se pata.
- **Daayra:** Biology ke 19 chapter
- **Samay:** Claude ka kaam ~8 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 din.
- **Kaise pata chalega:** Biology ke 19 khaka ki faults ka code se pakad %.
- **Saboot:** SAB 'When each part is needed'
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. R6: jeev.py se Biology naam/taxonomy — 1.5 ghante — *kaise:* jeev.py · *kab:* Biology chapter ki script se pehle
  2. R5: tathya.py srot wale facts — 1.5 ghante — *kaise:* tathya.py · *kab:* Usi stage mein
  3. R5: species-verified tasveer (jeev ki pakki tasveer) — 1.5 ghante — *kaise:* jeev + almaari · *kab:* Usi stage mein
  4. R8: mel.py Summary vs body — 1 ghanta — *kaise:* mel.py · *kab:* Usi stage mein
  5. R10 qualifiers, R14 rang_kunji — 1.5 ghante — *kaise:* Registers · *kab:* Usi stage mein
  6. 19 khakon ki galtiyon par pakad % — 1 ghanta — *kaise:* Naap · *kab:* Code ke baad

#### 57. 6.6 · Writer ke 441 section items aur 84 asli kitaab galtiyan: script ne sach mein sambhala?

- **Kis cheez ke liye (lakshya se):** kitaab ki galtiyan script ne sach mein sambhali
- **Raasta 2 mein kahan:** B3 Poora chapter: 11, phir 13
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Khaka ke jaal/galti/shart/sanvedan items aur JAANCH ki galtiyan writer tak jaati hain (x5b2 ne jaanch.json padha). Par script ne har ek ko sahi padhaya ya nahi, yeh naapa nahi. Code check: heading ke har 'galti' item par script mein sahi roop aur kitaab ka shabd (S-14); har 'jaal' par seedha saamna.
- **Kyon karna hai:** Register tak pahunchna kaafi nahi; asar naapna (istemal ka sabak).
- **Kaise use hoga:** Writer ke 441 items aur 84 kitaab galtiyan script mein sach mein sambhali gayin ya nahi, naap.
- **Kahan use hoga:** Script check
- **Kahan lagega:** tools/script_writer_check.py, kitab_jaanch.for_heading
- **Kaise call hoga:** tools/script_writer_check.py + kitab_jaanch.for_heading.
- **Kab call hoga:** Har script ke baad.
- **Usse kya hoga:** Kitaab ki galti bachche tak nahi.
- **Daayra:** Har heading
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~4 ghante.
- **Kaise pata chalega:** Chapter 12 ki scripts par % sambhale; chhoote item ki suchi.
- **Saboot:** books.json; x5b2 turn log
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Item → script line milaan (naam/shabd) — 2 ghante — *kaise:* tools/script_writer_check.py: kitab_jaanch item → script line milaan (naam/shabd) · *kab:* Har script ke baad
  2. Chapter 12 ki 9 scripts par naap — 1 ghanta — *kaise:* Chapter 12 ki 9 scripts par naap · *kab:* Code ke baad
  3. Writer ko chhoote item ka sandesh — 1 ghanta — *kaise:* Writer ko chhoote item ka sandesh (vm_claude self-check) · *kab:* Naap ke baad

#### 58. 6.8 · Biology ke saanche: kaunse saanche, kitne chapter ka kaam, kis kram mein

- **Kis cheez ke liye (lakshya se):** Biology ke saanche: suchi aur kram (production films code se)
- **Raasta 2 mein kahan:** B3 Poora chapter: 11, phir 13
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Pehle saanche (12.4.2) ke baad: Biology ki 19 chapter ki headings se suchi ki kaunse vigyan-model (membrane aur carriers, cell, enzyme, DNA, phool, dil, saans …) kitni headings ka kaam karte; sabse zyada kaam aane wale pehle banana.
- **Kyon karna hai:** Production ki filmein code se tabhi jab saancha ho; ek saancha kai chapter (ROADMAP 21 Dec, track 2).
- **Kaise use hoga:** Har nayi heading ki film pehle suchi dekh kar saancha uthati hai.
- **Kahan use hoga:** Saancha-kit
- **Kahan lagega:** bie/brain/saancha/ (naya, kadam 2.2 banata hai) + docs (suchi)
- **Kaise call hoga:** saancha.find(heading) (naya).
- **Kab call hoga:** R3 mein, production se pehle.
- **Usse kya hoga:** Film AI ka kharcha ghate, ek model kai jagah.
- **Daayra:** Poori kitaab
- **Samay:** Claude ka kaam ~10 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Suchi ~3 ghante; har saancha ~1–2 din.
- **Kaise pata chalega:** Suchi mein har heading ka saancha (ya 'saancha nahi, kyun'); pehle 3 saanche bane aur jaanche.
- **Saboot:** ROADMAP 21 Dec track 2; 2.2 ka pehla saancha
- **Kis par tika:** 2.2, 4.3
- **Chhote kadam** (kaise · kab):
  1. Biology ki headings ki suchi naksha se — 1 ghanta — *kaise:* naksha.json ki headings padh kar · *kab:* 2.2 ke baad
  2. Har heading ka saancha naam (ya nahi, kyun) — 2 ghante — *kaise:* Saancha naam ki suchi (docs) · *kab:* Suchi ke baad
  3. Kram: kitni headings ka kaam (ginti) — 30 min — *kaise:* Ginti · *kab:* Usi din
  4. Doosra saancha (sabse zyada kaam wala): hisse — 2 ghante — *kaise:* bie/brain/saancha/ naya saancha · *kab:* Kram ke baad
  5. Doosra saancha: chaal aur niyam — 2 ghante — *kaise:* saancha events + hisaab · *kab:* Usi PR mein
  6. Doosra saancha: sach jaanch + mutation test — 1.5 ghante — *kaise:* gyaan/sach + mutation · *kab:* PR se pehle
  7. saancha.find(heading) + test — 1 ghanta — *kaise:* saancha.find + tests · *kab:* Usi PR mein

#### 59. 6.7 · Jaanch library: SymPy, Pint, Z3 aur data sources

- **Kis cheez ke liye (lakshya se):** jaanch library: units aur samikaran
- **Raasta 2 mein kahan:** B1b Biology: 12.4.2 par har capability, BIE khud banaye
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** SymPy toolbox mein pinned par jaanch mein istemal nahi; Pint, Z3 nahi. Ganit, unit aur tark ki jaanch inse. Navin, 24 Dec 08:05 (vision 1): sabhi vishayon ki evidence-based jaanch: scientific, mathematical, logical, factual, conceptual, historical (taareekh, log, ghatna source se), statistical (aankde, graph, data) aur educational (bachchon se saboot, L.11). 24 Dec: chemistry ki pehli parat bani (molecule_badlaav: atom ginti aur banawat se kaun kahan jaata).
- **Kyon karna hai:** Baat hui (register A, C), BIE mein nahi.
- **Kaise use hoga:** Kitaab-jaanch ganit/unit ko library se pakki jaanchti hai.
- **Kahan use hoga:** Kitaab-jaanch
- **Kahan lagega:** ank.py, hisaab.py, gyaan.py
- **Kaise call hoga:** ank.check_units (Pint), hisaab.solve (SymPy) (naya).
- **Kab call hoga:** Script stage se pehle.
- **Usse kya hoga:** Ganit ki galti code se pakdi.
- **Daayra:** Har chapter
- **Samay:** Claude ka kaam ~6.8 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 din (licence + test).
- **Kaise pata chalega:** Unit galti Pint se pakdi; samikaran SymPy se.
- **Saboot:** register A, C
- **Kis par tika:** Licence (Navin)
- **Chhote kadam** (kaise · kab):
  1. Pint, SymPy ka licence record — 30 min — *kaise:* LICENCES · *kab:* Library lagane se pehle
  2. ank.check_units Pint se — 2 ghante — *kaise:* ank.py · *kab:* Licence ke baad
  3. Tests (units) — 1 ghanta — *kaise:* tests · *kab:* Usi PR mein
  4. hisaab.solve SymPy se samikaran — 2 ghante — *kaise:* hisaab.py · *kab:* Units ke baad
  5. Tests (samikaran) — 1 ghanta — *kaise:* tests · *kab:* Usi PR mein
  6. Z3 ka faisla: shartein takraayein tabhi — 15 min (note) — *kaise:* Register mein · *kab:* Zaroorat dikhe tab

#### 60. 6.3 · Data aur libraries (SAB 2d iii: 45)

- **Kis cheez ke liye (lakshya se):** Biology ke data aur libraries licence ke saath
- **Raasta 2 mein kahan:** B3 Poora chapter: 11, phir 13
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Living-things library, PDB, gazetteer, NOAA winds, PB2002, PREM — har ek uski pehli film ke saath, licence record.
- **Kyon karna hai:** Tasveer aur duniya sahi.
- **Kaise use hoga:** Data aur libraries (45) licence ke saath almaari mein.
- **Kahan use hoga:** Almaari
- **Kahan lagega:** bie/toolbox/licence_policy.json, almaari
- **Kaise call hoga:** bie/toolbox/licence_policy.json + almaari.
- **Kab call hoga:** Jab subject ko us data ki zaroorat ho.
- **Usse kya hoga:** Sahi data se sahi graph/naksha.
- **Daayra:** Subject ke hisaab se
- **Samay:** Claude ka kaam ~2.5 ghante (chhote kadam ka jod) + VM ~40 min. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Har source ~2–4 ghante.
- **Kaise pata chalega:** Licence record + ek film.
- **Saboot:** SAB 2d iii
- **Kis par tika:** Navin: India boundary source
- **Chhote kadam** (kaise · kab):
  1. Srot ka licence record (licence_policy.json) — 30 min — *kaise:* bie/toolbox · *kab:* Data lene se pehle
  2. Almaari mein jodna + LICENCES.json — 1.5 ghante — *kaise:* bie/brain/almaari · *kab:* Licence ke baad
  3. Test: licence ke bina almaari entry na jude — 30 min — *kaise:* tests · *kab:* Usi PR mein
  4. Us data wali pehli film — VM ~40 min — *kaise:* Film job · *kab:* PR ke baad

#### 61. 6.4 · Courses ko (a)–(d) tak

- **Kis cheez ke liye (lakshya se):** courses se wahi jo namune maangein
- **Raasta 2 mein kahan:** V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Checklist ke 4 pehle: VCD (saliency → hierarchy check?), DL4CV (behtar model aaye to CLIP dobara), Geometric Algorithms (label/arrow live), Computer Graphics (saancha-kit ka 3D/2.5D); phir Learner-Centric STEM (galatfahmi), Interactive Games, Software Testing, KR&R, IR, Compiler Design (chhaya → form compiler).
- **Kyon karna hai:** Research hamesha (17 Dec); har seekh naapi jaaye.
- **Kaise use hoga:** Courses ke (a)–(d) sawaal (Application, Innovation, Invention) poore.
- **Kahan use hoga:** Research
- **Kahan lagega:** SEEKH_LOG register
- **Kaise call hoga:** SEEKH_LOG register.
- **Kab call hoga:** Research ke waqt.
- **Usse kya hoga:** Nayi seekh BIE mein.
- **Daayra:** BIE
- **Samay:** Claude ka kaam ~5.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Har course ~1–2 din (kaam ke saath, jahan kadam ko chahiye).
- **Kaise pata chalega:** Har course ke A/I/I + experiments + parked list.
- **Saboot:** SUCHI.md 18 Dec
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Course ke teen sawaal (Application, Innovation, Invention) — 1 ghanta — *kaise:* SEEKH register · *kab:* Jab namuna us course ka kaam maange
  2. Course ke 2–3 kaam ke lecture padhna — 2 ghante — *kaise:* Lecture list · *kab:* Sawaalon ke baad
  3. Sabse chhota experiment — 2 ghante — *kaise:* Script/demo · *kab:* Padhne ke baad
  4. Naap + register entry (fail bhi) — 30 min — *kaise:* SEEKH_LOG · *kab:* Experiment ke baad

#### 62. A.2 · Awaaz ka budget aur uchcharan-kosh (ankahi 2)

- **Kis cheez ke liye (lakshya se):** awaaz: uchcharan-kosh aur samay
- **Raasta 2 mein kahan:** B3 Poora chapter: 11, phir 13
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** ~90 ghante narration ek kitaab; uchharan.py hai (ek chapter); kosh ko kitaab bhar mein.
- **Kyon karna hai:** L7.
- **Kaise use hoga:** Awaaz ka budget aur uchcharan-kosh.
- **Kahan use hoga:** Awaaz
- **Kahan lagega:** uchharan.py
- **Kaise call hoga:** uchharan.py.
- **Kab call hoga:** Awaaz banane se pehle.
- **Usse kya hoga:** Sahi uchcharan, kaabu mein kharcha.
- **Daayra:** Kitaab
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~3 ghante.
- **Kaise pata chalega:** Kitaab ka kosh.
- **Saboot:** ankahi 2
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Uchharan-kosh kitaab bhar mein — 2 ghante — *kaise:* uchharan.py: kitaab bhar ka uchcharan-kosh · *kab:* Awaaz banane se pehle
  2. 90 ghante narration ka samay/kharcha — 1 ghanta — *kaise:* 90 ghante narration ka samay/kharcha andaaza (VM voice) · *kab:* Kosh ke baad

#### 63. A.5 · Model badle to entry test (ankahi 13)

- **Kis cheez ke liye (lakshya se):** model ya plan badle to entry test
- **Raasta 2 mein kahan:** V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Claude/Codex ka version badle to golden heading par entry test dobara.
- **Kyon karna hai:** Quality na gire.
- **Kaise use hoga:** Model badle to ek entry test pehle.
- **Kahan use hoga:** Brain
- **Kahan lagega:** film_brain, tests
- **Kaise call hoga:** film_brain + tests.
- **Kab call hoga:** Model badalne se pehle.
- **Usse kya hoga:** Naye model se quality nahi girti.
- **Daayra:** Har model badlaav
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~3 ghante.
- **Kaise pata chalega:** Entry test ka number.
- **Saboot:** ankahi 13
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Golden heading entry test script — 2 ghante — *kaise:* Golden heading entry test script (film_brain par) · *kab:* Model badalne se pehle
  2. Model badlav par chalana — 1 ghanta — *kaise:* Naye model/plan par wahi test chalana · *kab:* Har model badlaav par

### Z Safai: jo bana par nahi chala, jodo ya hatao

#### 64. 5.1 · Script stage ke registers chalne ka saboot

- **Kis cheez ke liye (lakshya se):** script ke registers sach mein chalte hain
- **Raasta 2 mein kahan:** S Saath-saath, jab jagah ho
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** ank, kitab_jaanch, mel, naam, taaza, tathya, jeev, ganit, reading: script job chale to ISTEMAL mein dikhen; na dikhen to wire.
- **Kyon karna hai:** Navin, 21 Dec: "jab wo use hi na kare system".
- **Kaise use hoga:** Script stage ke register (kitaab-jaanch) sach mein chale, uska saboot.
- **Kahan use hoga:** Script
- **Kahan lagega:** vm_claude.write_jaanch, script_writer_check
- **Kaise call hoga:** vm_claude.write_jaanch + script_writer_check.
- **Kab call hoga:** Har script job par.
- **Usse kya hoga:** Jaanch likhi par chali nahi wali baat khatam.
- **Daayra:** Har chapter
- **Samay:** Claude ka kaam ~1.4 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Ek script job ke baad ~30 min jaanch.
- **Kaise pata chalega:** ISTEMAL: in files ke functions chale.
- **Saboot:** Istemal: 82 brain files 0
- **Kis par tika:** 0.3
- **Chhote kadam** (kaise · kab):
  1. Ek script job ke baad ISTEMAL padho — 15 min — *kaise:* Ek script job ke baad ISTEMAL (tools/istemal.py) padhna: kitab_jaanch chala? · *kab:* Agli script job ke baad
  2. Na chale register ko wire (vm_claude/script_writer_check) — 1 ghanta har ek — *kaise:* Na chala register vm_claude.write_jaanch / script_writer_check mein jodna · *kab:* ISTEMAL padhne ke baad
  3. Register mein haal badlo — 10 min — *kaise:* Register mein haal badalna (docs PR) · *kab:* Wire hone ke baad

#### 65. 5.4 · Samajh stage ka purana loop (understanding, naksha, lesson, soul, explanations, level, prerequisites, runner, cards)

- **Kis cheez ke liye (lakshya se):** samajh stage ka purana loop: chalao ya hatao
- **Raasta 2 mein kahan:** S Saath-saath, jab jagah ho
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Naya chapter (12 ke baad 13) ka understand + naksha chale to istemal; lesson.py (purani script) retire; explanations library ko naye writer se jodna (misaal dobara, token bache).
- **Kyon karna hai:** Naye chapter ka pehla kadam bina gap.
- **Kaise use hoga:** Samajh stage ka purana loop (understanding, naksha, lesson...) ka faisla.
- **Kahan use hoga:** Samajh
- **Kahan lagega:** understanding.py, studio_naksha.py, explanations.py
- **Kaise call hoga:** understanding.py + studio_naksha.py + explanations.py.
- **Kab call hoga:** Ek baar.
- **Usse kya hoga:** Purana kaam ya to nayi raah mein, ya retire.
- **Daayra:** Har chapter
- **Samay:** Claude ka kaam ~2.5 ghante (chhote kadam ka jod) + VM ~1 ghanta. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~3 ghante.
- **Kaise pata chalega:** Chapter 13 ka naksha ISTEMAL ke saath.
- **Saboot:** Istemal
- **Kis par tika:** 0.3
- **Chhote kadam** (kaise · kab):
  1. Chapter 13 ka understand + naksha job — VM 1 ghanta — *kaise:* Chapter 13 par understand + naksha VM job (purana loop sach mein chalta?) · *kab:* Naye chapter ke shuru mein
  2. lesson.py retire note — 30 min — *kaise:* lesson.py par retired note · *kab:* Navin ke faisle ke baad
  3. explanations library naye writer se — 2 ghante — *kaise:* explanations library naye writer ko dena (skill ke raaste) · *kab:* Job ke baad

#### 66. 5.2 · Purana dikhane ka engine (Oct–Nov) ka faisla

- **Kis cheez ke liye (lakshya se):** purana dikhane ka engine: ek raasta
- **Raasta 2 mein kahan:** S Saath-saath, jab jagah ho
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** canvas, canvas_director, video/* (showplan, world, saanche, box_rules, shown_said, screen_text, text_audit, timing, narration, render), visual_thinking, visual, director, shots, show_director, show_writers, coverage, look: saancha-kit mein reuse (box rule, saanche manifest, econ_graph, models3d) ya 'retired' note (TARAZU jaisa, code saboot ki tarah rahe).
- **Kyon karna hai:** Ek BIE, do raaste nahi (CLAUDE.md reuse, do not duplicate).
- **Kaise use hoga:** Purane dikhane ke engine (Oct–Nov) ka faisla: rakho, jodo ya retire.
- **Kahan use hoga:** Neev
- **Kahan lagega:** docs/roadmap/TARAZU.md, engines.RETIRED_MODULES
- **Kaise call hoga:** docs/roadmap/TARAZU.md + engines.RETIRED_MODULES.
- **Kab call hoga:** Ek baar, Navin ke faisle ke baad.
- **Usse kya hoga:** Code saaf; do raaste nahi.
- **Daayra:** Poora BIE
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~3 ghante (har file ka faisla + note).
- **Kaise pata chalega:** Har file ka haal: live / reuse / retired.
- **Saboot:** Istemal
- **Kis par tika:** 2.2
- **Chhote kadam** (kaise · kab):
  1. Har file ka live/reuse/retired faisla — 2 ghante — *kaise:* Har purani dikhane wali file: live / reuse / retired (TARAZU ke hisaab se) · *kab:* Navin ke faisle ke baad, ek baar
  2. TARAZU + engines.RETIRED_MODULES note — 1 ghanta — *kaise:* TARAZU.md + engines.RETIRED_MODULES mein note · *kab:* Faisle ke turant baad

#### 67. 5.3 · Purane game aur notes rasta

- **Kis cheez ke liye (lakshya se):** purane game aur notes: ek raasta
- **Raasta 2 mein kahan:** S Saath-saath, jab jagah ho
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** game.py, game_build, game_runtime, game_levels, studio_game, notes, notes_render, notes_pages: khel aur naye Living Book mein jo kaam ka ho (teen gehraai, source pages, latest update) le lo, baaki retired note.
- **Kyon karna hai:** Do runtimes nahi (TARAZU).
- **Kaise use hoga:** Purane game aur notes raaste ka faisla.
- **Kahan use hoga:** Game, notes
- **Kahan lagega:** khel.py, studio_book.py
- **Kaise call hoga:** khel.py + studio_book.py.
- **Kab call hoga:** Ek baar.
- **Usse kya hoga:** Ek hi game aur notes raasta.
- **Daayra:** Poora BIE
- **Samay:** Claude ka kaam ~2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2 ghante.
- **Kaise pata chalega:** Har file ka haal.
- **Saboot:** Istemal; TARAZU
- **Kis par tika:** 2.4, 2.5
- **Chhote kadam** (kaise · kab):
  1. Purane game/notes se kaam ki cheez (teen gehraai, source pages) — 1 ghanta — *kaise:* Purane game/notes se kaam ki cheez (teen gehraai, source pages) nikal kar naye mein · *kab:* Ek baar, safai ke din
  2. Baaki retired note — 1 ghanta — *kaise:* Baaki files par retired note + TARAZU · *kab:* Navin ke faisle ke baad

#### 68. 5.5 · Chhoti cheezein: graph_data, part_bend, film_review, dikhana, band, cost, PYQ lab

- **Kis cheez ke liye (lakshya se):** chhoti purani files ka faisla
- **Raasta 2 mein kahan:** S Saath-saath, jab jagah ho
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** graph_data (pehli graph heading par saboot), part_bend (pehli khulne-band hone wali line), film_review aur dikhana (retire: film_look aur chhaya ne jagah li), band (challenge par), cost (token guard mein badlo), PYQ lab (question bank 2.8).
- **Kyon karna hai:** Har file ka saaf haal.
- **Kaise use hoga:** Chhoti cheezein (graph_data bug, part_bend, film_review...) theek ya retire.
- **Kahan use hoga:** Sab
- **Kahan lagega:** —
- **Kaise call hoga:** Har file ka apna PR.
- **Kab call hoga:** Jab us hisse ki zaroorat ho, ya safai ke din.
- **Usse kya hoga:** Chhupe bug band.
- **Daayra:** Poora BIE
- **Samay:** Claude ka kaam ~2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~2 ghante.
- **Kaise pata chalega:** Register mein haal badla.
- **Saboot:** Istemal
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Har chhoti file ka faisla (graph_data, part_bend, film_review, dikhana, band, cost, PYQ) — 2 ghante — *kaise:* Har chhoti file (graph_data, part_bend, film_review, dikhana, band, cost, PYQ) ka faisla, har ek ka chhota PR · *kab:* Jab us hisse ki zaroorat ho, ya safai ke din

#### 69. 5.6 · 22 functions jinhe koi nahi bulata, 61 jinhe sirf tests bulate

- **Kis cheez ke liye (lakshya se):** bina bulaye functions ka faisla
- **Raasta 2 mein kahan:** S Saath-saath, jab jagah ho
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** 22 Dec ki import se pakki callers jaanch (callers2.json: import, object ka method, getattr, program ki tarah chalana; naam ka andaaza nahi): 22 functions ko koi code ya test nahi bulata (showplan Recorder.face, econ_graph 4, rasayan _smiles_one aur repairs, gyaan.film, vm_studio.story_tweens, game_build.run_game_build …); 61 ko sirf tests bulate (econ_graph ke 21 graph auzaar, rulebook ke 3, fake ke 3, assets licence ke 3 …). Har ek padhkar: rakho (test ya kaam se jodo) ya hatao (retired note).
- **Kyon karna hai:** Mara code dhoondhna aur saaf haal (Navin: 'jab wo use hi na kare system').
- **Kaise use hoga:** Jinhe koi nahi bulata woh 22 functions, aur sirf tests wale 61: jodo, rakho ya hatao.
- **Kahan use hoga:** Neev
- **Kahan lagega:** register ka callers2.json aur nobody.json; har file
- **Kaise call hoga:** register ka callers2.json / nobody.json se suchi; har file ka PR.
- **Kab call hoga:** Safai ke din; naya kaam usi file mein ho tab.
- **Usse kya hoga:** Murda code kam.
- **Daayra:** Poora BIE
- **Samay:** Claude ka kaam ~1.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1.5 ghante.
- **Kaise pata chalega:** 22 + 61 ka haal: juda, test ke saath rakha, ya retired.
- **Saboot:** callers2.json (22 Dec, import se)
- **Kis par tika:** 5.2
- **Chhote kadam** (kaise · kab):
  1. 22 bina bulaye functions file-wise padho — 40 min — *kaise:* Register ke 'Function' tab mein 'koi nahi bulata' filter: 22 functions file-wise padhna · *kab:* Safai ke din
  2. 61 sirf-test wale: production mein kahan lagne the, dekho — 30 min — *kaise:* 61 sirf-test wale: production mein kahan lagne the (PR ka maksad dekh kar) · *kab:* Usi din
  3. Har ek ka faisla: jodo / rakho / retired note — 20 min — *kaise:* Har ek: jodo / rakho / retired note (Navin ko card jahan hatana) · *kab:* Padhne ke baad

#### 70. 5.7 · Purane Sections 1–18 ke 26 packages: TARAZU ke faisle aaj ke hisaab se

- **Kis cheez ke liye (lakshya se):** purane Sections 1–18 ka faisla
- **Raasta 2 mein kahan:** S Saath-saath, jab jagah ho
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** TARAZU (Oct) ne har section ka faisla diya (use/extend/replace/retire, Tasks 044–052). Aaj kaam naye raaste (VM Claude + bie/brain) se hota hai; purane packages mein se sirf model_gateway (12 functions) runs mein chala; 9 packages ko brain/tools bulate hain (evaluation 15, toolbox 15, model_gateway 12, compiler 5 …). Har package: TARAZU ka faisla abhi bhi sahi? naya faisla likho.
- **Kyon karna hai:** Ek BIE, do raaste nahi; 1,777 purani files ka saaf haal.
- **Kaise use hoga:** Purane 26 packages ka aaj ke hisaab se faisla.
- **Kahan use hoga:** Neev
- **Kahan lagega:** docs/roadmap/TARAZU.md, register ka 'Purana BIE' tab
- **Kaise call hoga:** TARAZU.md + register ka 'Purana BIE' tab.
- **Kab call hoga:** Ek baar, Navin ke faisle ke baad.
- **Usse kya hoga:** Purana BIE ka saaf haal.
- **Daayra:** Poora BIE
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~4 ghante (padhkar); Navin ka faisla jahan retire ho.
- **Kaise pata chalega:** 26 packages ka naya faisla TARAZU mein (docs PR).
- **Saboot:** oldbie.json (22 Dec)
- **Kis par tika:** 5.2
- **Chhote kadam** (kaise · kab):
  1. Har package: aaj kaun bulata, CI kaunsa — ho gaya (register) — *kaise:* inv2/oldbie.py ne har package ka aaj ka caller aur CI nikala · *kab:* Ho chuka (22 Dec)
  2. TARAZU faisle se tulna — 2 ghante — *kaise:* TARAZU ke purane faisle se tulna · *kab:* Ek baar
  3. Naya faisla + Navin ke liye card jahan retire — 1.5 ghante — *kaise:* Naya faisla; retire wale par Navin ko card · *kab:* Tulna ke baad
  4. Docs PR — 30 min — *kaise:* Docs PR (TARAZU + register) · *kab:* Faisle ke baad

#### 71. 5.8 · graph_data ka galat curve (temperature → Biology curve)

- **Kis cheez ke liye (lakshya se):** graph ki galat curve (doosre vishay se pehle)
- **Raasta 2 mein kahan:** S Saath-saath, jab jagah ho
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** graph_data.find 'temperature' shabd dekh kar Biology ka temperature curve chun leta hai; Astra ka point4.patch laga nahi. Shabd ke saath subject aur line ka arth bhi dekhe.
- **Kyon karna hai:** Galat graph bachche ko galat sikhata hai; Astra ne 17 Dec ko pakda, abhi bhi BIE mein.
- **Kaise use hoga:** Film mein jab line ko graph chahiye, sahi curve chuna jaata hai.
- **Kahan use hoga:** Film (graph)
- **Kahan lagega:** bie/brain/graph_data.py (find)
- **Kaise call hoga:** graph_data.find(line, subject) (subject naya).
- **Kab call hoga:** Film form mein, graph wali line par.
- **Usse kya hoga:** Galat curve band.
- **Daayra:** Har film jismein graph
- **Samay:** Claude ka kaam ~1 ghanta (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 ghanta (test + sudhaar).
- **Kaise pata chalega:** Test: Physics line 'temperature' par Biology curve nahi.
- **Saboot:** Astra point 4; register A (22 Dec code jaanch)
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Test likho (galat curve wala case) — 20 min — *kaise:* Test: 'temperature' line par Biology curve na chune · *kab:* Code se pehle
  2. find mein subject + line ka arth — 30 min — *kaise:* graph_data.find(line, subject): vishay aur line ka arth dono · *kab:* Film form mein, graph wali line par
  3. Pass outputs dobara — 10 min — *kaise:* tools/passed_outputs.py · *kab:* PR merge se pehle

### R4 Doosre vishay: 2-2 chapter (disha ke liye)

#### 72. 6.2 · Line kinds per subject (SAB 2d iv: 936) chhaya ke sawaalon mein

- **Kis cheez ke liye (lakshya se):** har vishay ki line kismein
- **Raasta 2 mein kahan:** V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Har subject ke pehle chapter se pehle uske kinds (asli niyam, hisaab chakra, andaaza, jagah ki soch …) sawaal-suchi mein aur film code mein, uske golden heading par test.
- **Kyon karna hai:** Doosre subjects (L6).
- **Kaise use hoga:** Har subject ke line kinds chhaya ke sawaalon mein.
- **Kahan use hoga:** Chhaya
- **Kahan lagega:** sawaal_suchi.json, chhaya_film
- **Kaise call hoga:** sawaal_suchi.json + chhaya_film.
- **Kab call hoga:** Tags stage mein, naye subject par.
- **Usse kya hoga:** Physics/Chemistry ki lines bhi sahi dikhti hain.
- **Daayra:** Har subject
- **Samay:** Claude ka kaam ~9.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Har subject ~1–2 din.
- **Kaise pata chalega:** Golden heading paas.
- **Saboot:** SAB 2d iv
- **Kis par tika:** Charan 7
- **Chhote kadam** (kaise · kab):
  1. Subject ke line kinds (SAB 2d iv) sawaal_suchi.json mein — 2 ghante — *kaise:* Schema · *kab:* Naye subject ki pehli heading se pehle
  2. Kinds ke saanche suchi (kaunsa kind kaise dikhe) — 2 ghante — *kaise:* visual_verbs + saanche · *kab:* Kinds ke baad
  3. chhaya_film mein pehle 3 kinds — 2 ghante — *kaise:* Writer · *kab:* Suchi ke baad
  4. Baaki kinds — 2 ghante (har 3 kinds) — *kaise:* Writer · *kab:* Usi hafte
  5. Us subject ki golden heading par test — 1.5 ghante — *kaise:* tests · *kab:* Code ke baad

#### 73. 6.5 · Khaka ke 172 auzaar jo ab bhi MISSING

- **Kis cheez ke liye (lakshya se):** khake ke MISSING auzaar vishay ke kram mein
- **Raasta 2 mein kahan:** V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Khaka ke 321 tools mein 172 'MISSING' the aur unke naam ka code baad mein nahi mila; 95 ke milte-julte code bane (poore hain ya nahi, jaanchna baaki). Subject aur TAIYAARI kram se: engine (2a/2b), check (2d ii), data (2d iii).
- **Kyon karna hai:** Kitaab ka har auzaar ya to bane ya saaf kaaran se ruke.
- **Kaise use hoga:** 172 MISSING auzaar mein se zaroori wale banana.
- **Kahan use hoga:** Kitaab + film engines
- **Kahan lagega:** register ka 'Kitaab ke item' tab (T)
- **Kaise call hoga:** register 'Kitaab ke item' (T) se suchi; har auzaar ka PR.
- **Kab call hoga:** Jab chapter ko us auzaar ki zaroorat ho.
- **Usse kya hoga:** Kitaab ki har cheez dikhane ka auzaar.
- **Daayra:** Har subject
- **Samay:** Claude ka kaam ~3.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Padhkar baantna ~3 ghante; banana subject ke saath (Charan 7).
- **Kaise pata chalega:** 172 ki suchi: kab, kis chapter ke saath.
- **Saboot:** books.json (22 Dec)
- **Kis par tika:** Charan 7
- **Chhote kadam** (kaise · kab):
  1. 95 'milte-julte' ko jaancho: sach mein poora? — 2 ghante — *kaise:* Register ke 'Kitaab ke item' (T) tab mein 95 'milte-julte' auzaar ko code se jaanchna · *kab:* Safai ke din
  2. 172 ko subject + TAIYAARI kram mein — 1 ghanta — *kaise:* 172 MISSING ko subject + TAIYAARI kram mein lagana · *kab:* Jaanch ke baad
  3. Har subject ke pehle chapter ki suchi mein — 30 min — *kaise:* Har subject ke pehle chapter ki zaroorat suchi mein daalna · *kab:* Kram ke baad

#### 74. 7.1 · Physics: graph aur asli niyam se chalti cheezein

- **Kis cheez ke liye (lakshya se):** Physics ki disha
- **Raasta 2 mein kahan:** V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar
- **Zaroori ya kab:** chal raha (24 Dec): Navin ne pehla chapter chuna, Physics Class 11 Ch 2, NEET/JEE level (S-19); film ka vision PH-1 (PR #559); gati model bie.gati/1 (PR #560, main par); 2.1, 2.2, 2.4 ki scripts bani; film engine (graph ke saath chaal) script ke verdict ke baad
- **Kya karna hai:** Physics ke 2 chapter (Navin chunenge): bridge ke graph/wave/orbit blocks film mein, N-sim (gend, gaadi, takkar) ka pehla engine, N-vec (teer aur bal), ank engine.
- **Kyon karna hai:** Disha saaf ho (ROADMAP 21 Dec point 3); TAIYAARI: Physics 11% → 37% bridge ke baad.
- **Kaise use hoga:** Physics: graph aur asli niyam se chalti cheezein.
- **Kahan use hoga:** Subject engines
- **Kahan lagega:** film_bridge, naya sim engine, ank.py
- **Kaise call hoga:** film_bridge + sim engine (naya) + ank.py.
- **Kab call hoga:** Physics chapter ki film mein.
- **Usse kya hoga:** Physics bhi sahi chalti hai.
- **Daayra:** Physics
- **Samay:** Claude ka kaam ~12 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 hafta (engine + golden heading).
- **Kaise pata chalega:** Golden heading paas.
- **Saboot:** TAIYAARI
- **Kis par tika:** Charan 2
- **Chhote kadam** (kaise · kab):
  1. Navin 2 Physics chapter chunein — Navin — *kaise:* Card · *kab:* R4 shuru
  2. film_bridge: graph block film mein — 2 ghante — *kaise:* film_bridge · *kab:* Chunav ke baad
  3. film_bridge: wave/orbit blocks — 2 ghante — *kaise:* film_bridge · *kab:* Usi PR mein
  4. N-sim: asli niyam se chaal ka dhaancha — 2 ghante — *kaise:* Naya engine · *kab:* Bridge ke baad
  5. N-sim: pehla niyam (gati) + test — 2 ghante — *kaise:* Engine · *kab:* Usi PR mein
  6. N-vec + ank (vector, unit) — 2 ghante — *kaise:* ank.py · *kab:* Engine ke saath
  7. Claude ka namuna: Physics ki ek heading — 2 ghante — *kaise:* Labelled demo · *kab:* Engine ke baad
  8. Navin ka verdict (Physics namuna) — Navin — *kaise:* Card · *kab:* Namune ke baad

#### 75. 7.2 · Chemistry: banawat aur reaction

- **Kis cheez ke liye (lakshya se):** Chemistry ki disha
- **Raasta 2 mein kahan:** V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** N-chem (Lewis, orbital, VSEPR, curly arrow — pyq_chem ka reuse), molecule_hisaab ka poora use, rasayan naam.
- **Kyon karna hai:** TAIYAARI: Chemistry 23% → 60%.
- **Kaise use hoga:** Chemistry: banawat aur reaction sahi.
- **Kahan use hoga:** Subject engines
- **Kahan lagega:** pyq_chem, molecule_real, molecule_hisaab
- **Kaise call hoga:** pyq_chem + molecule_real + molecule_hisaab.
- **Kab call hoga:** Chemistry chapter ki film mein.
- **Usse kya hoga:** Reaction screen par sach.
- **Daayra:** Chemistry
- **Samay:** Claude ka kaam ~10 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 hafta.
- **Kaise pata chalega:** Golden heading paas.
- **Saboot:** TAIYAARI
- **Kis par tika:** Charan 2
- **Chhote kadam** (kaise · kab):
  1. pyq_chem se Lewis structure ka block — 2 ghante — *kaise:* pyq_chem · *kab:* Chemistry chapter se pehle
  2. VSEPR aakaar — 2 ghante — *kaise:* molecule_real · *kab:* Usi PR mein
  3. Curly arrow chaal — 2 ghante — *kaise:* chhaya_film · *kab:* Usi PR mein
  4. molecule_hisaab: reaction balance poora — 2 ghante — *kaise:* molecule_hisaab · *kab:* Usi hafte
  5. Claude ka namuna: Chemistry ki ek heading — 2 ghante — *kaise:* Labelled demo · *kab:* Code ke baad
  6. Navin ka verdict (Chemistry namuna) — Navin — *kaise:* Card · *kab:* Namune ke baad

#### 76. 7.3 · Geography: naksha aur hawa-paani

- **Kis cheez ke liye (lakshya se):** Geography ki disha
- **Raasta 2 mein kahan:** V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** N-imap (Bharat ka naksha — boundary source Navin ka faisla), N-atmos, N-land.
- **Kyon karna hai:** TAIYAARI: Geography 24% → 51%.
- **Kaise use hoga:** Geography: naksha aur hawa-paani.
- **Kahan use hoga:** Subject engines
- **Kahan lagega:** toolbox geo blocks
- **Kaise call hoga:** toolbox geo blocks (+ data).
- **Kab call hoga:** Geography chapter ki film mein.
- **Usse kya hoga:** Naksha sahi data se.
- **Daayra:** Geography
- **Samay:** Claude ka kaam ~10 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 hafta.
- **Kaise pata chalega:** Golden heading paas.
- **Saboot:** TAIYAARI
- **Kis par tika:** Navin: Survey of India source
- **Chhote kadam** (kaise · kab):
  1. India boundary srot Navin tay karein — Navin — *kaise:* Card (licence) · *kab:* Geography chapter se pehle
  2. N-imap: naksha ka dhaancha — 2 ghante — *kaise:* Naya engine · *kab:* Srot ke baad
  3. N-imap: jagah aur naam — 2 ghante — *kaise:* Engine · *kab:* Usi PR mein
  4. N-atmos: hawa ki chaal — 2 ghante — *kaise:* Engine · *kab:* Naksha ke baad
  5. N-land: zameen ki parat — 2 ghante — *kaise:* Engine · *kab:* Usi hafte
  6. Claude ka namuna: Geography ki ek heading — 2 ghante — *kaise:* Labelled demo · *kab:* Engine ke baad
  7. Navin ka verdict (Geography namuna) — Navin — *kaise:* Card · *kab:* Namune ke baad

#### 77. 7.4 · Baaki vishay (economics, itihaas, polity, maths) aur har vishay ki 'padhane ki kitaab'

- **Kis cheez ke liye (lakshya se):** baaki vishay ki disha
- **Raasta 2 mein kahan:** V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Physics, Chemistry, Geography (7.1–7.3) ke baad: har vishay ka golden, apni game duniya aur mechanisms, kahani duniya (kirdaar, kankaal haddi-jod, asli logon ke chehre ka niyam), aur 3 Nov ki 'padhane ki kitaab' (book map, 1–2 chapter scene plan, saanche, game plan, notes saancha, process file).
- **Kyon karna hai:** Vision class 1 se PG tak, har vishay; abhi sirf Biology.
- **Kaise use hoga:** Naye vishay ki pehli heading par Claude namuna, phir BIE ke stage.
- **Kahan use hoga:** Sab hisse (naya vishay)
- **Kahan lagega:** skills (script, planner, khel) + chhaya_film + khel.py + naya kankaal tool
- **Kaise call hoga:** VM jobs (script, tags, film, khel) us vishay ke skill ke saath.
- **Kab call hoga:** Charan 7 mein, Biology ke namune pass hone ke baad.
- **Usse kya hoga:** BIE ek vishay ka nahi, sab vishayon ka.
- **Daayra:** Har naya vishay
- **Samay:** Claude ka kaam ~11.5 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Har vishay 1–2 hafte (Navin ke chune 2 chapter).
- **Kaise pata chalega:** Har vishay ka ek golden heading Navin pass kare; us vishay ki padhane ki kitaab repo mein.
- **Saboot:** 3 Nov AGREEMENT 2.7, Oct vision, 14 Dec ROADMAP, 29 Nov director niyam (register Baatein)
- **Kis par tika:** 7.1–7.3; Navin ka vishay chunav
- **Chhote kadam** (kaise · kab):
  1. Navin vishay aur 2 chapter chunein — Navin — *kaise:* Card · *kab:* R4 mein, 7.1–7.3 ke baad
  2. Us vishay ki line kismein (6.2 se) — 2 ghante — *kaise:* sawaal_suchi · *kab:* Chunav ke baad
  3. Kahani duniya: kankaal tool, jod par pixel ghumana — 2 ghante — *kaise:* Naya tool · *kab:* Kahani wali pehli line se pehle
  4. Kankaal tool test + ek kirdaar — 1.5 ghante — *kaise:* tests · *kab:* Usi PR mein
  5. Game duniya aur mechanisms — 2 ghante — *kaise:* khel_world · *kab:* Golden se pehle
  6. Claude ka namuna: us vishay ki ek heading — 2 ghante — *kaise:* Labelled demo · *kab:* Code ke baad
  7. Navin ka verdict (us vishay namuna) — Navin — *kaise:* Card · *kab:* Namune ke baad
  8. Padhane ki kitaab likhna — 2 ghante — *kaise:* docs/vision · *kab:* Golden pass hone par

### R5 Production: Biology poori kitaab

#### 78. 9.3 · Suraksha aur backup production se pehle: Phase 4 suchi, nateejon ka alag repo, disaster recovery

- **Kis cheez ke liye (lakshya se):** production se pehle suraksha aur backup
- **Raasta 2 mein kahan:** B4 Biology production (Navin ka card; B1c ke baad kabhi bhi)
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Production se pehle ek baar: Phase 4 suraksha suchi (repo public/private dobara sochna, branch protection, signed release, engine sirf server par, secrets jaanch), VM nateejon ke liye alag likhne ki jagah, poora disaster-recovery plan (code, outputs, verdicts, assets, awaaz, config), bana content kahan rakhna (Drive ya doosra provider), app ki suraksha ki disha. Har faisla Navin ka.
- **Kyon karna hai:** 20 Oct Phase 4 vaada; 17 Dec vault aur DR; 15 Dec digest.
- **Kaise use hoga:** Claude taiyaari aur card; Navin chunte hain.
- **Kahan use hoga:** Suraksha
- **Kahan lagega:** deployment/, tools/vault/, GitHub settings
- **Kaise call hoga:** Decision cards; vault restore ka abhyaas.
- **Kab call hoga:** Production shuru hone se pehle.
- **Usse kya hoga:** Production surakshit aur wapas laane layak.
- **Daayra:** Ek baar (production se pehle)
- **Samay:** Claude ka kaam ~6.5 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 din taiyaari; faisle Navin ke.
- **Kaise pata chalega:** Har bindu par Navin ka faisla likha; DR ka ek abhyaas (restore) safal.
- **Saboot:** 20 Oct chat c003 T127–T128, 17 Dec ROADMAP, register Baatein
- **Kis par tika:** Navin ki haan (security)
- **Chhote kadam** (kaise · kab):
  1. Phase 4 suchi aaj ke hisaab se — 2 ghante — *kaise:* Docs PR #36 se milana · *kab:* Production se pehle
  2. Nateejon ki likhne ki jagah ka sujhaav — 1 ghanta — *kaise:* Card (security) · *kab:* Usi waqt
  3. DR suchi (code, outputs, verdicts, assets, awaaz, config) — 1.5 ghante — *kaise:* tools/vault · *kab:* Suchi ke baad
  4. Restore ka ek abhyaas — 2 ghante — *kaise:* vault restore · *kab:* DR suchi ke baad
  5. Navin ke faisle (cards) — Navin — *kaise:* Cards · *kab:* Har bindu taiyaar hone par

#### 79. 3.6 · Sutradhar: kitaab se jobs khud

- **Kis cheez ke liye (lakshya se):** samay ka budget: kitaab se jobs khud, do workers
- **Raasta 2 mein kahan:** B3 Poora chapter: 11, phir 13
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Kitaab se har heading ki jobs ki suchi; ek khatam to agla khud queue; do workers par belt (chapter 2 ki script jab chapter 1 ki film).
- **Kyon karna hai:** Navin, 3 Dec: "one button ko kitab dun to kaam lagatar hota hi rahe".
- **Kaise use hoga:** Kitaab do, sutradhar khud jobs line se lagaye (script → tags → film → khel).
- **Kahan use hoga:** VM
- **Kahan lagega:** tools/codex_vm.py (naya sutradhar)
- **Kaise call hoga:** tools/codex_vm.py (sutradhar, naya).
- **Kab call hoga:** Jab Navin ek kitaab/chapter chalaane ko kahe.
- **Usse kya hoga:** Ek button ki raah.
- **Daayra:** Har kitaab
- **Samay:** Claude ka kaam ~7 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1–2 din (security-sensitive: Navin ki haan).
- **Kaise pata chalega:** Ek chapter bina haath ke queue.
- **Saboot:** baad-ki-baatein #1
- **Kis par tika:** Charan 2
- **Chhote kadam** (kaise · kab):
  1. codex_vm sutradhar: kitaab → heading jobs ki suchi — 2 ghante — *kaise:* Naya function + test · *kab:* Charan R5 se pehle
  2. Kram aur dependency (script → chhaya → film → game → notes) — 1.5 ghante — *kaise:* Usi file mein · *kab:* Suchi ke baad
  3. Ek khatam → agla queue, do workers — 2 ghante — *kaise:* Runner ke saath · *kab:* Kram ke baad
  4. Fail par ruk kar report, dobara wahi se — 1.5 ghante — *kaise:* Runner · *kab:* Usi PR mein
  5. Security review (VM runner) — 30 min + Navin ki haan — *kaise:* Card · *kab:* Code ke baad
  6. Ek chapter bina haath ke — VM — *kaise:* Job · *kab:* Haan ke baad

#### 80. A.4 · Navin ka review load (ankahi 7) aur progress page (ankahi 17)

- **Kis cheez ke liye (lakshya se):** Navin ka review load aur progress page
- **Raasta 2 mein kahan:** B3 Poora chapter: 11, phir 13
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Review sampling se (naye kinds, flagged lines, subject ka pehla chapter); tablet par ek progress page (har kitaab/heading kahan).
- **Kyon karna hai:** Navin ka samay.
- **Kaise use hoga:** Navin ka review load naapna aur progress page.
- **Kahan use hoga:** Review
- **Kahan lagega:** naya page
- **Kaise call hoga:** Naya page.
- **Kab call hoga:** Har hafte.
- **Usse kya hoga:** Navin ka samay bachta hai.
- **Daayra:** Kitaab
- **Samay:** Claude ka kaam ~6 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 din.
- **Kaise pata chalega:** Navin ek page par sab dekhein.
- **Saboot:** ankahi 7, 17
- **Kis par tika:** 3.6
- **Chhote kadam** (kaise · kab):
  1. Review sampling ka niyam (kya har film, kya kuch) — 1.5 ghante — *kaise:* Doc + card · *kab:* R5 se pehle
  2. Progress page: data (kitaab/heading/stage) — 2 ghante — *kaise:* tools/ (naya) · *kab:* Niyam ke baad
  3. Progress page: HTML — 2 ghante — *kaise:* Artifact · *kab:* Data ke baad
  4. 12.x par chalana — 30 min — *kaise:* Run · *kab:* Page ke baad

#### 81. A.6 · Film page ka size aur storage (ankahi 11, 12)

- **Kis cheez ke liye (lakshya se):** film page ka size aur storage
- **Raasta 2 mein kahan:** B4 Biology production (Navin ka card; B1c ke baad kabhi bhi)
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** 20 minute heading ki HTML ka size naapna; storage plan (paisa Navin ka).
- **Kyon karna hai:** Delivery.
- **Kaise use hoga:** Film page ka size aur storage naapna, ghataana.
- **Kahan use hoga:** Player
- **Kahan lagega:** studio_film.html
- **Kaise call hoga:** studio_film.html.
- **Kab call hoga:** Har film page banne par.
- **Usse kya hoga:** Phone par tez khulta.
- **Daayra:** Har film
- **Samay:** Claude ka kaam ~1 ghanta (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 ghanta naap.
- **Kaise pata chalega:** Size table.
- **Saboot:** ankahi 11, 12
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. 20 minute HTML ka size — 30 min — *kaise:* 20 minute film ke HTML ka size naapna · *kab:* Agli lambi film par
  2. Storage plan (paisa Navin) — 30 min — *kaise:* Storage plan (paisa Navin ka faisla, card) · *kab:* Naap ke baad

#### 82. L.22 · Data bank: har run ka record, training default 'nahi'

- **Kis cheez ke liye (lakshya se):** har run ka record data bank mein
- **Raasta 2 mein kahan:** B4 Biology production (Navin ka card; B1c ke baad kabhi bhi)
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Haal: Bana (327 runs, VM copy); verdict ka record, test data alag. Pehla experiment: Navin ke haan/na verdict aur reject ke kaaran.
- **Kyon karna hai:** Lakshya L10
- **Kaise use hoga:** Har run ka record, training default 'nahi'.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** data_bank.
- **Kab call hoga:** Har run.
- **Usse kya hoga:** Apna data, apne niyam.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~3.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~3 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude, Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. data_bank.py: har run khud record (job ke ant mein) — 1.5 ghante — *kaise:* tools/data_bank.py + vm_claude · *kab:* R5 se pehle
  2. Training default 'nahi' ka khaana + test — 1 ghanta — *kaise:* Schema · *kab:* Usi PR mein
  3. Kuch bahar to nahi gaya: jaanch — 30 min — *kaise:* Test · *kab:* Usi PR mein
  4. Pichhle runs ka index taaza — 30 min — *kaise:* data_bank · *kab:* PR ke baad

#### 83. 9.2 · Navin ke verdict machine record mein (haan/na + kaaran)

- **Kis cheez ke liye (lakshya se):** har verdict machine record mein
- **Raasta 2 mein kahan:** B4 Biology production (Navin ka card; B1c ke baad kabhi bhi)
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** 413 verdict/card/blind units abhi prose mein (STATUS, SEEKH, ROADMAP, NIYAM); 134 artifacts mein kai par verdict hai, record nahi. Har verdict: tareekh, kya, haan/na, kaaran, kaunsa output → data bank (L.22) mein.
- **Kyon karna hai:** Astra (16 Dec): rejected kaam aur kaaran bhi data; training aur tulna ke liye.
- **Kaise use hoga:** Navin ka har verdict (haan/na + kaaran) machine record mein.
- **Kahan use hoga:** Data bank
- **Kahan lagega:** tools/data_bank.py (index), register ka 'Faisle' tab
- **Kaise call hoga:** data_bank index (verdict field, naya).
- **Kab call hoga:** Har verdict ke turant baad.
- **Usse kya hoga:** BIE apne verdict se seekh sakta hai.
- **Daayra:** Sab outputs
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~4 ghante (purane verdict nikaalna + roop).
- **Kaise pata chalega:** Har artifact/run ke saath verdict field.
- **Saboot:** verdicts.json, artifacts.json (22 Dec)
- **Kis par tika:** L.22
- **Chhote kadam** (kaise · kab):
  1. Verdict ka roop (bie.verdict/1) — 30 min — *kaise:* bie.verdict/1 roop (haan/na, kaaran, Navin ke shabd, tareekh) · *kab:* Agle verdict se pehle
  2. 413 units se asli verdict chhaanto — 2 ghante — *kaise:* 413 units mein se asli verdict chhaantna · *kab:* Roop ke baad
  3. Data bank index mein jodna — 1 ghanta — *kaise:* tools/data_bank.py index mein jodna (private) · *kab:* Chhaantne ke baad
  4. Aage har verdict par khud — 30 min — *kaise:* Aage har verdict par khud likhna · *kab:* Har verdict ke turant baad

#### 84. 8.1 · Biology chapter dar chapter

- **Kis cheez ke liye (lakshya se):** chapter dar chapter (pehla: Physics Ch 2)
- **Raasta 2 mein kahan:** B4 Biology production (Navin ka card; B1c ke baad kabhi bhi)
- **Zaroori ya kab:** chal raha (24 Dec; raasta badla, Navin 09:57: chapter dar chapter, 50 chapter, vishay baari-baari; pehla Physics Ch 2): samajh (ph1c) aur naksha (ph2b, 4 filmein) bane; scripts 2.1 (do writer; B pass, 25 Dec), 2.2, 2.3 (teen writer, andha review; Y chuni, fix job ph6f), 2.4; tags, film, game, notes baaki
- **Kya karna hai:** Script → chhaya → film → game → notes, har chapter; har chapter ke baad seekh → BIE. Navin, 24 Dec 09:57: chapter dar chapter, har heading end to end abhi tak ki har kshamta ke saath (model, film, game, notes, tutor, jaanch, uska verdict); us chapter ki research, kitaab aur courses ka kaam aur saancha kit usi ke andar; har sudhaar general; vishay baari-baari: Biology, Physics, Chemistry, Economics, Geography, Maths, History, Polity; 50 chapter se poora production system. Pehla chapter Navin chunega (Claude ka sujhaav Biology Chapter 12).
- **Kyon karna hai:** Lakshya: Class 11 Biology ≤50% hafta, ≤72 ghante.
- **Kaise use hoga:** Biology chapter dar chapter poori raah.
- **Kahan use hoga:** Sab
- **Kahan lagega:** VM
- **Kaise call hoga:** VM jobs (sutradhar ke baad ek button).
- **Kab call hoga:** Charan 1–3 ke baad.
- **Usse kya hoga:** Biology ka poora course.
- **Daayra:** 19 chapter
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod) + VM ~2 ghante + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Aaj ke naap se ~5 ghante aur ~5% hafta ek heading; lakshya ke liye 20× kam chahiye.
- **Kaise pata chalega:** Har chapter ka naap.
- **Saboot:** Lakshya
- **Kis par tika:** Charan 1–3
- **Chhote kadam** (kaise · kab):
  1. Chapter ki script — VM ~1 ghanta (lakshya: lean + 3.7) — *kaise:* Script job · *kab:* R2–R3 ke baad, har chapter
  2. Chhaya + films — VM — *kaise:* Tags + film jobs · *kab:* Script ke baad
  3. Game + notes — VM — *kaise:* Khel + book jobs · *kab:* Filmon ke baad
  4. Claude ki jaanch (har heading ~10 min) — 1–2 ghante — *kaise:* for_navin + frames · *kab:* Jobs ke baad
  5. Chapter ki shuruaat, Summary, Exercises (2.16 ka raasta) — VM ~1 ghanta — *kaise:* Opening/summary/exercises jobs · *kab:* Headings ke baad
  6. Tutor ka data (tap, doubt) aur sawaal bank (2.6, 2.8) — VM — *kaise:* Tutor + sawaal jobs · *kab:* Game aur notes ke saath
  7. Navin ki quality jaanch: chapter ki 1–2 heading (8.6) — Navin — *kaise:* Card · *kab:* Claude ki jaanch ke baad
  8. Seekh → BIE PR — 2 ghante — *kaise:* Code/skill · *kab:* Har chapter ke ant mein

#### 85. 8.5 · Bhashaein production mein: Navin ki chuni bhashaon mein poora chapter

- **Kis cheez ke liye (lakshya se):** chuni bhashaon mein poora chapter
- **Raasta 2 mein kahan:** B4 Biology production (Navin ka card; B1c ke baad kabhi bhi)
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** 2.7 ek bhasha ka raasta banata hai. Production mein har chuni bhasha: script aur labels, awaaz, subtitles, timing, lipi aur font; har bhasha ki quality jaanch aur awaaz ka kharcha.
- **Kyon karna hai:** Lakshya mein 'bhashaein'; BIE chhe bhashaon ke liye (CLAUDE.md).
- **Kaise use hoga:** Chapter job ke baad har bhasha ka dub job.
- **Kahan use hoga:** Script + awaaz + film + notes
- **Kahan lagega:** bie/brain/studio_dub.py
- **Kaise call hoga:** bie/brain/studio_dub.py (2.7 ka raasta) har bhasha.
- **Kab call hoga:** Pehla Biology chapter bante hi.
- **Usse kya hoga:** Ek kitaab kai bhashaon mein.
- **Daayra:** Poori kitaab
- **Samay:** Claude ka kaam ~6.5 ghante (chhote kadam ka jod) + VM ~1 ghanta + Navin ka samay
- **Kaise pata chalega:** Ek chapter har chuni bhasha mein bana; har bhasha ka ek namuna Navin ne dekha; kharcha naapa.
- **Saboot:** CLAUDE.md (six languages); lakshya 21 Dec
- **Kis par tika:** 2.7, 8.1
- **Chhote kadam** (kaise · kab):
  1. Bhashaein aur unka kram Navin se (card) — Navin — *kaise:* Card · *kab:* Pehle Biology chapter ke baad
  2. Har lipi ka font aur screen jagah jaanch — 2 ghante — *kaise:* Lipi namuna frames + film_look · *kab:* Bhasha chunte hi
  3. Doosri bhasha: script, labels, timing (2.7 ka raasta) — 1.5 ghante — *kaise:* studio_dub.py · *kab:* Font ke baad
  4. Teesri bhasha se aage: wahi job, Claude jaanch — 1 ghanta har bhasha — *kaise:* studio_dub.py job · *kab:* Har nayi bhasha
  5. Awaaz aur subtitles har bhasha — VM ~1 ghanta har bhasha — *kaise:* VM awaaz job · *kab:* Script ke baad
  6. Quality jaanch: ulta anuvaad (back-translation) + Navin ka namuna — 1.5 ghante — *kaise:* Ulta anuvaad script + Navin namuna · *kab:* Har bhasha ke baad
  7. Awaaz ka kharcha naap (paisa Navin ka) — 30 min — *kaise:* istemal naap · *kab:* Pehli bhasha ke baad

#### 86. 8.6 · Poori kitaab ka naap lakshya se, aur Navin ki quality jaanch ka tareeka

- **Kis cheez ke liye (lakshya se):** poori kitaab ka naap aur Navin ki jaanch
- **Raasta 2 mein kahan:** B3 Poora chapter: 11, phir 13
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Har chapter ke baad 3.5 ka naap jodkar poori kitaab ka kul: hafte ke token ka %, ghante; lakshya (≤50%, ≤72 ghante) se doori aur kya ghatana. Navin har heading nahi dekh sakte: har chapter se 1–2 heading ka namuna unke verdict ke liye, baaki Claude ki jaanch. Navin, 24 Dec 10:02: shuru ki headings ke final output woh khud jaanchega; output ChatGPT aur Gemini ko woh khud dega (BIE ki key nahi) 8 sawaalon par (samajh 5, feel 3); pehle AI ke jawab uske verdict se milaye jayein; Claude har heading ka packet (film MP4, script, 8 sawaal) banaye.
- **Kyon karna hai:** Lakshya tabhi poora jab poori kitaab naapi jaaye; Navin ki quality ka verdict poori kitaab par chahiye.
- **Kaise use hoga:** Har chapter ke ant mein naap jodna; namuna Navin ko.
- **Kahan use hoga:** Sab
- **Kahan lagega:** tools/istemal.py (naap) + register ka naap page
- **Kaise call hoga:** tools/istemal.py (kitaab ka kul).
- **Kab call hoga:** Har chapter ke baad, aur kitaab ke ant mein.
- **Usse kya hoga:** Pata chale lakshya mila ya nahi, aur kahan ghatana.
- **Daayra:** Poori kitaab
- **Samay:** Claude ka kaam ~2.5 ghante (chhote kadam ka jod) + Navin ka samay
- **Kaise pata chalega:** Kitaab ka kul token % aur ghante ek page par, lakshya ke saamne; har chapter ka Navin namuna aur verdict.
- **Saboot:** Lakshya 21 Dec 10:08; 3.5 ka heading naap
- **Kis par tika:** 3.5, 8.1
- **Chhote kadam** (kaise · kab):
  1. Chapter ka naap kitaab ke kul mein jodna — 30 min — *kaise:* tools/istemal.py · *kab:* Har chapter ke ant
  2. Kitaab ka page: token %, ghante, lakshya se doori — 1 ghanta — *kaise:* Register naap page · *kab:* Pehle chapter ke baad
  3. Navin ke namune ka tareeka: har chapter ki 1–2 heading (card) — 30 min + Navin — *kaise:* Card · *kab:* Pehle chapter se
  4. Lakshya se upar ho to kya ghatana (kadam chunna) — 1 ghanta — *kaise:* Register kram · *kab:* Jab lakshya se upar

#### 87. 8.2 · Unseen Chapter Challenge (Class 12)

- **Kis cheez ke liye (lakshya se):** Unseen Chapter Challenge
- **Raasta 2 mein kahan:** V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Band saamagri par poori production; pehli koshish ki quality, insaan kitni baar, khud repair, samay, kharcha; naap ke niyam pehle tay.
- **Kyon karna hai:** Asli generalisation.
- **Kaise use hoga:** Class 12 ka chhupa material ek baar, bina tayyari ke.
- **Kahan use hoga:** Sab
- **Kahan lagega:** band.py
- **Kaise call hoga:** band.py (taala khulna Navin ke kehne par).
- **Kab call hoga:** Jab Navin kahe.
- **Usse kya hoga:** 'Har chapter par chalega' ka asli number.
- **Daayra:** Class 12
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod) + VM ~2 ghante. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Rehearsal ke baad.
- **Kaise pata chalega:** Naap hamesha ke liye darj.
- **Saboot:** Lakshya Suchi
- **Kis par tika:** 8.1 rehearsal
- **Chhote kadam** (kaise · kab):
  1. Naap ke niyam likhna — 2 ghante — *kaise:* Doc · *kab:* Challenge se pehle
  2. Rehearsal: Class 11 ka unseen hissa — VM + Claude 2 ghante — *kaise:* Jobs · *kab:* Niyam ke baad
  3. Rehearsal ki seekh PR — 2 ghante — *kaise:* Code · *kab:* Rehearsal ke baad
  4. band.py ka taala Navin ke kehne par; Class 12 run — VM — *kaise:* Job · *kab:* Navin kahein tab

#### 88. 8.3 · App aur Koncepto ke liye output: phone, tablet, TV packing; Shorts/Reels; 3D/2.5D/2D fallback

- **Kis cheez ke liye (lakshya se):** app ke liye packing
- **Raasta 2 mein kahan:** B4 Biology production (Navin ka card; B1c ke baad kabhi bhi)
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** BIE ke film, khel aur notes ko app mein jaane layak banana: ek package format, device ke hisaab se rendering (high 3D, light 3D, 2.5D, 2D fallback), TV/classroom roop, upload se pehle aakhri jaanch, aur chapter se Shorts/Reels (code se). Koncepto app (bechna, suraksha, 10 lakh users) BIE ka hissa nahi, Navin ka alag product; BIE sirf saaf output de.
- **Kyon karna hai:** Navin ka workflow (21 Dec): aakhri jaanch aur app packing; Oct se Koncepto ka sapna.
- **Kaise use hoga:** Chapter pass hone par package banta hai jo app utha le.
- **Kahan use hoga:** Production
- **Kahan lagega:** naya tools/package.py + studio_player.html (fallback) + film_render.py
- **Kaise call hoga:** python -B tools/package.py <chapter> (naya).
- **Kab call hoga:** Chapter ke Navin pass ke baad.
- **Usse kya hoga:** Bana content bachche tak pahunch sake.
- **Daayra:** Har chapter
- **Samay:** Claude ka kaam ~10 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 hafta (production se pehle).
- **Kaise pata chalega:** Ek chapter ka package phone, tablet aur TV par chale; WebGL na ho to 2D; ek Short code se bane.
- **Saboot:** 17 Dec ROADMAP #6, Oct vision, 25 Nov Koncepto, 15 Dec Astra (register Baatein)
- **Kis par tika:** 8.1
- **Chhote kadam** (kaise · kab):
  1. Package format (film, khel, notes, awaaz, meta) — 2 ghante — *kaise:* tools/package.py + test · *kab:* 8.1 ke pehle chapter ke baad
  2. Player: WebGL na ho to 2D — 2 ghante — *kaise:* studio_player.html · *kab:* Format ke baad
  3. Player: 2.5D beech ka roop — 2 ghante — *kaise:* Player · *kab:* Usi PR mein
  4. TV/classroom roop — 2 ghante — *kaise:* Player · *kab:* Fallback ke baad
  5. Shorts/Reels code se ek chapter — 2 ghante — *kaise:* film_render · *kab:* Package ke baad
  6. Koncepto ke liye kya chahiye (card) — Navin — *kaise:* Card · *kab:* Package ke saath

#### 89. 8.4 · Aage ke star aur kitaabein: Class 6–12, UGC NET, competitive; Hindi kitaab

- **Kis cheez ke liye (lakshya se):** aage ke star aur kitaabein
- **Raasta 2 mein kahan:** V Har naya vishay: Physics, Chemistry, Geography, Economics, Maths — wahi chakkar
- **Zaroori ya kab:** zaroori
- **Kya karna hai:** Class 11 Biology ke baad: doosre star (Class 6, 10, 12, UGC NET, GATE, UPSC) par level kitaab ke text se tay ho, PYQ ka srot star ke hisaab se (board papers, Exemplar, olympiad), aur Hindi kitaab ka PDF (purane Kruti Dev jaise font) padhna.
- **Kyon karna hai:** Oct vision: Class 1 se PG aur competitive; 21 Dec PYQ har star.
- **Kaise use hoga:** Naye star ki kitaab aane par wahi raasta, level badal kar.
- **Kahan use hoga:** Kitaab padhna + script + PYQ
- **Kahan lagega:** reading.py (Hindi font) + naksha level + studio_pyq srot
- **Kaise call hoga:** Naksha job mein course level; PYQ job mein srot.
- **Kab call hoga:** Biology production ke baad, Navin ke chune star par.
- **Usse kya hoga:** BIE kai star par.
- **Daayra:** Har naya star
- **Samay:** Claude ka kaam ~7.5 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Har star ~3–5 din pehla chapter.
- **Kaise pata chalega:** Ek doosre star ki ek heading Navin pass kare; ek Hindi PDF sahi padha jaaye.
- **Saboot:** Oct memory, 21 Dec chat c068 T3055, 20 Oct chat c003 T130 (register Baatein)
- **Kis par tika:** 8.1
- **Chhote kadam** (kaise · kab):
  1. Navin star chunein — Navin — *kaise:* Card · *kab:* Biology production chalne ke baad
  2. Level ka niyam kitaab ke text se — 2 ghante — *kaise:* naksha job · *kab:* Chunav ke baad
  3. PYQ srot us star ke — 2 ghante — *kaise:* studio_pyq · *kab:* Level ke baad
  4. Hindi PDF: purane font ka map — 2 ghante — *kaise:* reading.py · *kab:* Hindi kitaab aane par
  5. Hindi PDF: test ek chapter par — 1.5 ghante — *kaise:* tests · *kab:* Map ke baad

### N Navin ke faisle aur hamesha chalne wale kaam

#### 90. 0.5 · F-08 (Section 18 browser gate) band

- **Kis cheez ke liye (lakshya se):** CI saaf
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: Section 18 gate laal ho
- **Kya karna hai:** FR-1 tab tak hai jab tak F-08 khula; uski asli wajah dhoondh kar band.
- **Kyon karna hai:** CI ka rerun niyam hat jaaye.
- **Kaise use hoga:** CI bina rerun ke hara.
- **Kahan use hoga:** CI
- **Kahan lagega:** .github/workflows, tools/diagnose_section18_*
- **Kaise call hoga:** Section 18 browser gate.
- **Kab call hoga:** Har PR.
- **Usse kya hoga:** FR-1 hatta hai.
- **Daayra:** CI
- **Samay:** Claude ka kaam ~5.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Claude ~1 din (jaanch).
- **Kaise pata chalega:** 10 run mein CDP_TIMEOUT 0.
- **Saboot:** CLAUDE.md FR-1
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. gh api se pichhle 30 Section 18 runs ke CDP failure ginna — 1 ghanta — *kaise:* Annotations 'Section 18 browser failure' · *kab:* Jab gate laal ho
  2. Chromium launch aur Page.navigate timeout ka local repro — 2 ghante — *kaise:* Usi job ke steps ek chhote script mein · *kab:* Ginti ke baad
  3. Kaaran par pehla sudhaar likhna — 2 ghante — *kaise:* Timeout ya launch flag, jo repro dikhaye · *kab:* Repro ke baad
  4. Sudhaar PR + 3 lagatar hare runs — 30 min (+ CI) — *kaise:* PR; FR-1 rerun niyam hatane ka note · *kab:* Sudhaar ke baad

#### 91. 0.7 · Har raasta shuru hone se pehle uske kadam naye seekh se dobara bareek

- **Kis cheez ke liye (lakshya se):** door ke kadam naye seekh se bareek
- **Raasta 2 mein kahan:** S Saath-saath, jab jagah ho
- **Zaroori ya kab:** hamesha: har raasta ke shuru mein
- **Kya karna hai:** Door ke kadam (R3, R4, R5) aaj ki jaankari par likhe hain; pichhle raaste ki seekh unhe badlegi. Har raasta (R1…R5) shuru hone se pehle: uske kadam aur chhote kadam dobara padhna, naye seekh se badalna, samay sudharna, register ki jaanch 0 karna.
- **Kyon karna hai:** Navin: 'har chhote se chhote kaam ka kram pata ho'; door ke kadam aaj pakke nahi ho sakte, isliye unhe samay par bareek karna.
- **Kaise use hoga:** Raasta shuru hone se pehle register khol kar.
- **Kahan use hoga:** Register
- **Kahan lagega:** docs/roadmap/KAAM_REGISTER.md
- **Kaise call hoga:** Register page + build ki poorapan jaanch.
- **Kab call hoga:** R1, R2, R3, R4, R5 ke shuru mein.
- **Usse kya hoga:** Door ke kadam purani jaankari par na chalein.
- **Daayra:** Har raasta
- **Samay:** Claude ka kaam ~2.2 ghante (chhote kadam ka jod)
- **Kaise pata chalega:** Har raasta shuru hone se pehle uske kadamon ka naya roop register mein, jaanch 0.
- **Saboot:** Navin 23 Dec 13:24
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Raaste ke kadam pichhle raaste ki seekh se padhna — 1 ghanta — *kaise:* Register page padh kar · *kab:* Har raasta ke shuru
  2. Badle kadam aur samay register mein — 1 ghanta — *kaise:* h2_kram.py aur build · *kab:* Padhne ke baad
  3. Poorapan jaanch 0 — 15 min — *kaise:* build.py poorapan · *kab:* Badlaav ke baad

### L Research ideas: jab raaste ka koi kadam maange

#### 92. L.1 · Ulta chhaap ke jaanch: BIE ki padhai se page wapas banakar asli page se milaana (dikhna, matlab, tark)

- **Kis cheez ke liye (lakshya se):** kitaab padhne ki jaanch
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 6.1 mein padhai ki chhoot mile
- **Kya karna hai:** Haal: Nahi bana. Pehla experiment: 5 chapters par farak ginna, har farak padhkar.
- **Kyon karna hai:** Lakshya L1
- **Kaise use hoga:** BIE ki padhai se page wapas bana kar asli page se milao; farak = jo BIE ne nahi padha.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** reading.py ke baad ek naya check (naya).
- **Kab call hoga:** Har nayi kitaab padhne ke baad.
- **Usse kya hoga:** Padhai ki chhooti cheez pakdi jaati hai.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~4.8 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 din
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Baseline: 11.6.3 ke 3 page par BIE ki padhai ki chhoot jo Navin/Claude ne pakdi, ginna — 30 min — *kaise:* Purane run + verdict · *kab:* 6.1 mein chhoot mile tab
  2. reading.py ki padhai se page wapas banana (text + box, PIL) — 2 ghante — *kaise:* Chhota script · *kab:* Baseline ke baad
  3. Asli page ki tasveer se farak ke hisse — 1.5 ghante — *kaise:* Pixel/shabd tulna · *kab:* Usi din
  4. Naap: kitne farak asli chhoot nikle + register entry — 45 min — *kaise:* SEEKH_LOG · *kab:* Usi din

#### 93. L.2 · Do aankhein: text layer aur OCR dono har page, farak par jhanda

- **Kis cheez ke liye (lakshya se):** kitaab padhne ki jaanch
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 6.1 ya naya vishay (scan/table)
- **Kya karna hai:** Haal: Aanshik (OCR tables/figures par; poore page ka farak nahi). Pehla experiment: Physics ke 2 chapter (symbol font).
- **Kyon karna hai:** Lakshya L1
- **Kaise use hoga:** Text layer aur OCR dono, farak par jhanda.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** reading.py + vm_tesseract.
- **Kab call hoga:** Har page padhte waqt.
- **Usse kya hoga:** Galat padha shabd pakda jaata hai.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~4.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Baseline: sirf text layer ki galtiyan (5 page) — 30 min — *kaise:* reading · *kab:* Scan/table wali kitaab par
  2. Text layer + vm_tesseract dono, farak par jhanda — 2 ghante — *kaise:* reading + vm_tesseract · *kab:* Baseline ke baad
  3. Asli farak vs jhoothe jhande ginna — 1 ghanta — *kaise:* Haath se 5 page · *kab:* Usi din
  4. Faayda ho to reading.py mein PR, warna 'rakha' — 1 ghanta — *kaise:* PR/register · *kab:* Naap ke baad

#### 94. L.3 · Vigyan ka vyakaran: OPSIN naam, units se physics equation, atoms se reaction

- **Kis cheez ke liye (lakshya se):** vigyan ka vyakaran
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 7.1/7.2 (Physics, Chemistry)
- **Kya karna hai:** Haal: OPSIN bana (278 naam), hisaab bana; units-equation (ank) aanshik. Pehla experiment: Physics equation par units ki jaanch.
- **Kyon karna hai:** Lakshya L1
- **Kaise use hoga:** OPSIN naam, units se physics samikaran, atom se reaction ka balance.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** rasayan.py, ank.py, hisaab.py.
- **Kab call hoga:** Kitaab-jaanch mein.
- **Usse kya hoga:** Vigyan ki galti code pakadta hai.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Baseline: ek Physics/Chemistry chapter ki aaj ki pakad — 45 min — *kaise:* kitab_jaanch · *kab:* 7.1/7.2 shuru
  2. rasayan.py (OPSIN naam) us chapter par — 1 ghanta — *kaise:* rasayan · *kab:* Baseline ke baad
  3. ank.py units se equation ki jaanch — 1.5 ghante — *kaise:* ank · *kab:* Usi din
  4. hisaab.py atom balance — 1 ghanta — *kaise:* hisaab · *kab:* Usi din
  5. Naap: asli/jhoothi pakad + register — 45 min — *kaise:* SEEKH_LOG · *kab:* Usi din

#### 95. L.4 · Bold key terms se har heading ki jaanch

- **Kis cheez ke liye (lakshya se):** bold terms
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** ho gaya (PR #447)
- **Kya karna hai:** Haal: Ho gaya (PR #447). Pehla experiment: —.
- **Kyon karna hai:** Lakshya L2
- **Kaise use hoga:** Bold shabd se har heading ki jaanch: script ne sab liye?
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** script_writer_check (kitab_bold.json).
- **Kab call hoga:** Har script ke baad.
- **Usse kya hoga:** Zaroori shabd chhoot-ta nahi.
- **Daayra:** Experiment
- **Samay:** Ho gaya. Kab hua: —
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. PR #447: bold terms har heading ki writer check mein — ho gaya — *kaise:* kitab_bold + script_writer_check · *kab:* Ho chuka (17 Dec)

#### 96. L.5 · Kitaab ka concept-jaal (bold terms, headings, prerequisites, subjects ke paar)

- **Kis cheez ke liye (lakshya se):** concept-jaal
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 2.6 tutor ya 6.8 saanche ki suchi
- **Kya karna hai:** Haal: Nahi bana. Pehla experiment: Biology 11 aur Chemistry ka oxidation jodna.
- **Kyon karna hai:** Lakshya L2, L9
- **Kaise use hoga:** Bold shabd, heading, prerequisite se kitaab ka concept-jaal.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** Naya module (concept graph).
- **Kab call hoga:** Kitaab padhne ke baad.
- **Usse kya hoga:** Kya pehle padhana hai, code jaanta hai.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 din
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude, Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Baseline: writer ke haath ke prerequisites (ek chapter) — 30 min — *kaise:* Script + naksha · *kab:* 2.6 ya 6.8 maange tab
  2. Bold terms + headings se concept-jaal — 2 ghante — *kaise:* kitab_bold + naksha · *kab:* Baseline ke baad
  3. Jaal ke prerequisites vs writer ke — 1 ghanta — *kaise:* Tulna · *kab:* Usi din
  4. Naap + faayda ho to module PR — 1.5 ghante — *kaise:* PR/register · *kab:* Usi din

#### 97. L.6 · Screen ki aankh: har frame ka code se naap (padhne laayak, bheed, nazar kahan)

- **Kis cheez ke liye (lakshya se):** screen ki aankh
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 4.5 ke baad bhi Navin ko padhne/bheed ki galti dikhe
- **Kya karna hai:** Haal: Contrast check bana; saliency naapa (56%), check nahi. Pehla experiment: Asli bachchon ki nazar (L11) se milaan.
- **Kyon karna hai:** Lakshya L3
- **Kaise use hoga:** Har frame ka code se naap (padhne layak, bheed, nazar).
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** film_look + aankh.
- **Kab call hoga:** Har film ke baad.
- **Usse kya hoga:** Film ki look ka number.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~4.2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): —
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Course VCD
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Baseline: Navin ki pakdi padhne/bheed ki galtiyan (pichhli 3 filmein) — 30 min — *kaise:* film-verdicts · *kab:* 4.5 ke baad bhi galti dikhe tab
  2. Har frame par saliency (nazar kahan) code se — 2 ghante — *kaise:* film_look + OpenCV · *kab:* Baseline ke baad
  3. Bheed (ek frame mein kitni cheezein) ka naap — 1 ghanta — *kaise:* film_look · *kab:* Usi din
  4. Navin ki galtiyon mein se kitni pakdi + register — 45 min — *kaise:* SEEKH_LOG · *kab:* Usi din

#### 98. L.8 · Apni chhoti aankhein (vision model)

- **Kis cheez ke liye (lakshya se):** apni aankh
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: aankh (SAM) ki galti 3 run lagatar
- **Kya karna hai:** Haal: Aazmaaya: CLIP 62%, nahi apnaya. Pehla experiment: Behtar model aaye to dobara (L10 ke baad).
- **Kyon karna hai:** Lakshya L3
- **Kaise use hoga:** Apni chhoti vision model aankh.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** Naya (local model).
- **Kab call hoga:** Har frame jaanch mein.
- **Usse kya hoga:** AI review sasta.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~4.2 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): —
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Course DL4CV
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Baseline: aankh (SAM) ki galtiyan 3 run mein — 30 min — *kaise:* Run reports · *kab:* SAM ki galti 3 run lagatar ho tab
  2. Khula vision model chunna + licence record — 1 ghanta — *kaise:* Licence check · *kab:* Baseline ke baad
  3. CPU par ek heading ke frame — 2 ghante — *kaise:* Chhota script · *kab:* Licence ke baad
  4. Pakad % aur CPU samay + register — 45 min — *kaise:* SEEKH_LOG · *kab:* Usi din

#### 99. L.10 · Nakli class: alag level ke AI bachche film dekhein, doubt poochhein

- **Kis cheez ke liye (lakshya se):** nakli class
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 2.9 ka review
- **Kya karna hai:** Haal: Nahi bana (AI student script par tha). Pehla experiment: Ek heading par 3 level.
- **Kyon karna hai:** Lakshya L2, L3
- **Kaise use hoga:** Alag level ke AI bachche film dekhein, doubt poochhein.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** studio_student.
- **Kab call hoga:** Film ke baad review mein.
- **Usse kya hoga:** Kahan bachcha atakta hai, pehle pata.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~3.5 ghante (chhote kadam ka jod) + VM ~30 min. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 din
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Teen level ke AI bachche ka prompt (kamzor, beech, tez) — 1 ghanta — *kaise:* studio_student · *kab:* 2.9 ka review
  2. Ek film dekh kar doubt poochhna — VM ~30 min — *kaise:* Job · *kab:* Prompt ke baad
  3. Kitne asli doubt mile jo script mein nahi — 1 ghanta — *kaise:* Tulna · *kab:* Usi din
  4. Faayda ho to studio_student PR — 1.5 ghante — *kaise:* PR/register · *kab:* Usi din

#### 100. L.11 · Navin ki coaching prayogshala: film se pehle-baad chhota test (sahmati ke saath)

- **Kis cheez ke liye (lakshya se):** asli bachche
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: Navin apni class mein kahein
- **Kya karna hai:** Haal: Nahi (Navin ka faisla aur sahmati). Pehla experiment: Ek heading, ek batch.
- **Kyon karna hai:** Lakshya L2, L3, L4
- **Kaise use hoga:** Navin ki coaching mein film se pehle-baad chhota test (sahmati se).
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** Naya page + data bank.
- **Kab call hoga:** Navin ki class mein.
- **Usse kya hoga:** Asli seekhne ka saboot (level 6).
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Navin
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Navin ke saath 5 sawaal ka chhota test (sahmati) — 1 ghanta + Navin — *kaise:* Page · *kab:* Navin apni class mein kahein tab
  2. Film se pehle-baad test page — 2 ghante — *kaise:* Artifact · *kab:* Sawaalon ke baad
  3. Navin ki class (unke samay par) — Navin — *kaise:* Class · *kab:* Page ke baad
  4. Pehle-baad farak + data bank (private) — 1 ghanta — *kaise:* data_bank · *kab:* Class ke baad

#### 101. L.15 · Teach-back: bachcha teacher ko samjhaye

- **Kis cheez ke liye (lakshya se):** teach-back
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 2.5/2.6 ke baad
- **Kya karna hai:** Haal: Nahi bana. Pehla experiment: Why-how chain ke points se milaan.
- **Kyon karna hai:** Lakshya L9
- **Kaise use hoga:** Bachcha teacher ko samjhaye (teach-back).
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** Naya (game/notes mein).
- **Kab call hoga:** Heading ke ant mein.
- **Usse kya hoga:** Samajh pakki.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~3.8 ghante (chhote kadam ka jod) + VM ~30 min. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 din
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Heading ke ant mein teach-back ka form — 1 ghanta — *kaise:* khel/notes · *kab:* 2.5/2.6 ke baad
  2. AI se bachche ki samjhaai jaanchna — 2 ghante — *kaise:* studio_student · *kab:* Form ke baad
  3. Ek heading par AI bachchon se — VM ~30 min — *kaise:* Job · *kab:* Code ke baad
  4. Naap + register — 45 min — *kaise:* SEEKH_LOG · *kab:* Usi din

#### 102. L.16 · Ek concept ke kai tareeke (analogy, bina bhaari shabd, exam wala)

- **Kis cheez ke liye (lakshya se):** kai tareeke
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: L.11 ka data mile
- **Kya karna hai:** Haal: Nahi bana. Pehla experiment: Sirf wahan jahan register mein bachche atkein.
- **Kyon karna hai:** Lakshya L9
- **Kaise use hoga:** Ek concept ke kai tareeke (analogy, saral, exam).
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** explanations.py.
- **Kab call hoga:** Script aur tutor mein.
- **Usse kya hoga:** Har bachche ka tareeka.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Baad mein (L11 data)
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. explanations.py se ek concept ke 3 tareeke — 1.5 ghante — *kaise:* explanations · *kab:* L.11 ka data mile tab
  2. AI student ki samajh har tareeke par — 1 ghanta + VM — *kaise:* studio_student · *kab:* Usi din
  3. Asli bachchon ka data (L.11) se tulna — 1 ghanta — *kaise:* data_bank · *kab:* Data ke baad
  4. Faayda ho to writer/tutor mein PR — 1.5 ghante — *kaise:* PR/register · *kab:* Usi din

#### 103. L.19 · Sasta model draft kare, mazboot sirf zaroorat par

- **Kis cheez ke liye (lakshya se):** sasta draft
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 3.1/3.7 ke baad bhi script budget se upar
- **Kya karna hai:** Haal: Nahi (lean writer alag raasta). Pehla experiment: Ek stage par maker-checker ka kharcha naapna.
- **Kyon karna hai:** Lakshya L8
- **Kaise use hoga:** Sasta model draft kare, mazboot sirf zaroorat par.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** film_brain / gateway.
- **Kab call hoga:** Har AI kaam.
- **Usse kya hoga:** Kharcha kam.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~3.2 ghante (chhote kadam ka jod) + VM ~1 ghanta. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Meta digest
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Baseline: 3.1/3.7 ke baad script ka token — 15 min — *kaise:* 3.5 ka naap · *kab:* Script budget se upar rahe tab
  2. Sasta model (Sonnet/Haiku) se draft, mazboot sirf fail jaanch par — 2 ghante — *kaise:* film_brain / gateway job field · *kab:* Baseline ke baad
  3. 2 headings par blind + token — VM ~1 ghanta — *kaise:* Jobs · *kab:* Code ke baad
  4. Naap + Navin ko (quality verdict unka) — 1 ghanta — *kaise:* Card · *kab:* Blind ke baad

#### 104. L.20 · 93 bhashaon ka transcription shabd ke samay ke saath (Gemini Transcribe)

- **Kis cheez ke liye (lakshya se):** transcription
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 2.7 bhasha
- **Kya karna hai:** Haal: Nahi (uchharan mein faster-whisper). Pehla experiment: Screen ke shabd awaaz ke saath.
- **Kyon karna hai:** Lakshya L7
- **Kaise use hoga:** 93 bhashaon mein shabd ke samay ke saath transcription.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** Naya (Gemini).
- **Kab call hoga:** Awaaz ke baad.
- **Usse kya hoga:** Har bhasha mein subtitle aur sync.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~3.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Bhasha kaam ke saath
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Meta digest
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Baseline: faster-whisper ka shabd-samay galti — 30 min — *kaise:* uchharan.py · *kab:* 2.7 bhasha ke waqt
  2. Gemini Transcribe free key par, cost guard ke saath — 1.5 ghante — *kaise:* model_gateway · *kab:* Baseline ke baad
  3. Ek film ki awaaz par tulna — 1 ghanta — *kaise:* Tulna · *kab:* Usi din
  4. Kharcha + register (paisa Navin ka) — 30 min — *kaise:* SEEKH_LOG · *kab:* Usi din

#### 105. L.21 · Ek jaisa character kai tasveeron mein (Qwen-Image; licence)

- **Kis cheez ke liye (lakshya se):** ek jaisa character
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 7.4 kahani wali film (licence pehle)
- **Kya karna hai:** Haal: Nahi. Pehla experiment: Physics ki kahani wali duniya.
- **Kyon karna hai:** Lakshya L6
- **Kaise use hoga:** Ek jaisa character kai tasveeron mein.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** Naya (licence pehle).
- **Kab call hoga:** Kahani wali film mein.
- **Usse kya hoga:** Character badalta nahi.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~4.5 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Licence + Navin
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Meta digest
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Qwen-Image licence jaanch (Navin ko card) — 1 ghanta — *kaise:* Licence · *kab:* 7.4 kahani wali film
  2. Ek character 5 tasveeron mein — 2 ghante + GPU — *kaise:* Script · *kab:* Licence haan ke baad
  3. Kitna ek jaisa (aankh se naap) — 1 ghanta — *kaise:* aankh · *kab:* Usi din
  4. Nateeja research register mein (L.21) — 30 min — *kaise:* SEEKH_LOG · *kab:* Usi din

#### 106. L.23 · Chhote khule model apne GPU par

- **Kis cheez ke liye (lakshya se):** apne model
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: Navin GPU ka paisa tay karein
- **Kya karna hai:** Haal: Nahi (paisa Navin ka). Pehla experiment: Lines ko tag karna jaisa chhota kaam.
- **Kyon karna hai:** Lakshya L10
- **Kaise use hoga:** Chhote khule model apne GPU par.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** Naya (budget Navin ka).
- **Kab call hoga:** Jab sasta lage.
- **Usse kya hoga:** Bahar par nirbharta kam.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~4.5 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): Navin ka faisla
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Meta digest
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Navin ka GPU budget tay (card) — Navin — *kaise:* Card · *kab:* Navin paisa tay karein tab
  2. Ek kaam chunna (jaise tag jaanch) aur chhota khula model — 1.5 ghante — *kaise:* Licence + plan · *kab:* Budget ke baad
  3. GPU par chala kar naap — 2 ghante + GPU — *kaise:* Script · *kab:* Chunav ke baad
  4. Kharcha aur quality + register — 1 ghanta — *kaise:* SEEKH_LOG · *kab:* Usi din

#### 107. L.25 · Ek concept ke kai dikhane ke tareeke, naap se chunav

- **Kis cheez ke liye (lakshya se):** kai dikhane ke tareeke
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 2.3 ki film ek tareeke se kamzor lage
- **Kya karna hai:** Haal: Nahi. Pehla experiment: Ek line ke do tareeke, Navin ka blind A/B.
- **Kyon karna hai:** Lakshya L3, L11
- **Kaise use hoga:** Ek concept ke kai dikhane ke tareeke, naap se chunav.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** dikhana.py.
- **Kab call hoga:** Film yojana mein.
- **Usse kya hoga:** Sabse achha tarika naap se.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod) + Navin ka samay. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~1 din
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. dikhana.py se ek concept ke 2–3 dikhane ke tareeke — 2 ghante — *kaise:* dikhana · *kab:* 2.3 ki film ek tareeke se kamzor lage tab
  2. Code ka chunav (naap se) — 1.5 ghante — *kaise:* film_look naap · *kab:* Tareekon ke baad
  3. Navin ki pasand (blind) — 30 min + Navin — *kaise:* TG-4 · *kab:* Usi din
  4. Nateeja research register mein (L.25) — 30 min — *kaise:* SEEKH_LOG · *kab:* Usi din

#### 108. L.26 · Har movement ka maksad: bina maksad wali movement pakdo

- **Kis cheez ke liye (lakshya se):** har chaal ka maksad
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 1.13 ke baad bhi bekaar chaal dikhe
- **Kya karna hai:** Haal: E8 report hai; maksad ka field nahi. Pehla experiment: Film ke har move ka maksad likha jaaye (chup bhi chalega).
- **Kyon karna hai:** Lakshya L3
- **Kaise use hoga:** Bina maksad wali movement pakdo.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** film_faults / studio_film checks.
- **Kab call hoga:** Film check mein.
- **Usse kya hoga:** Faaltu chaal band.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~4 ghante (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Baseline: 12.6 c ki bina maksad wali chaal ginna — 30 min — *kaise:* Frames · *kab:* 1.13 ke baad bhi bekaar chaal dikhe tab
  2. film_faults: har chaal ka kaaran (why-how field) hai ya nahi — 2 ghante — *kaise:* film_faults · *kab:* Baseline ke baad
  3. Test: golden par chup, bekaar chaal par laal — 1 ghanta — *kaise:* tests · *kab:* Usi PR mein
  4. Nateeja research register mein (L.26) — 30 min — *kaise:* SEEKH_LOG · *kab:* Usi din

#### 109. L.29 · Kitaab se chhooti samajh: jo kitaab nahi kehti par zaroori, level ke hisaab se

- **Kis cheez ke liye (lakshya se):** kitaab se chhooti samajh
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 6.6 mein chhooti samajh mile
- **Kya karna hai:** Haal: S-11 writer niyam hai; naap nahi. Pehla experiment: Script ki why-how chain mein har level par kitna.
- **Kyon karna hai:** Lakshya L1, L11
- **Kaise use hoga:** Jo kitaab nahi kehti par zaroori, level ke hisaab se.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** kitab_jaanch + writer.
- **Kab call hoga:** Script se pehle.
- **Usse kya hoga:** Kitaab se behtar padhai.
- **Daayra:** Experiment
- **Samay:** Claude ka kaam ~3.5 ghante (chhote kadam ka jod) + VM ~30 min. Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Baseline: 6.6 ki chhooti samajh (ek chapter) — 30 min — *kaise:* 6.6 naap · *kab:* 6.6 mein chhooti samajh mile tab
  2. kitab_jaanch: level ke hisaab se zaroori par na kahi baat — 2 ghante — *kaise:* kitab_jaanch · *kab:* Baseline ke baad
  3. Writer ko de kar ek heading — VM ~30 min — *kaise:* Job · *kab:* Code ke baad
  4. AI student ki samajh pehle-baad + register — 1 ghanta — *kaise:* studio_student · *kab:* Usi din

#### 110. L.30 · Bol kar doubt poochhna

- **Kis cheez ke liye (lakshya se):** bol kar poochhna
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 2.6 tutor level 1-2 pass ho
- **Kya karna hai:** Bachcha mic par bole; phone ka apna speech-to-text ya chhota model; awaaz ka record na rakha jaaye. Pehle tap aur likh kar poochhna (2.6) chale.
- **Kyon karna hai:** Navin, 15 Dec: film rok kar awaaz se doubt.
- **Kaise use hoga:** Tutor ka mic button.
- **Kahan use hoga:** Tutor
- **Kahan lagega:** bie/brain/studio_player.html
- **Kaise call hoga:** Browser ya app ka speech-to-text; paid hone par Navin ka faisla.
- **Kab call hoga:** Tutor level 1-2 pass hone ke baad.
- **Usse kya hoga:** Jo likh nahi paata woh bhi poochh sake.
- **Daayra:** Har heading
- **Samay:** Claude ka kaam ~3 ghante (chhote kadam ka jod)
- **Kaise pata chalega:** 10 Hinglish doubt mein se 8 sahi samjhe gaye.
- **Saboot:** Navin 15 Dec, 23 Dec 22:52
- **Kis par tika:** 2.6
- **Chhote kadam** (kaise · kab):
  1. Baseline: phone ka speech-to-text 20 Hinglish doubt par — 1 ghanta — *kaise:* Phone browser par haath se · *kab:* 2.6 pass hone par
  2. Prayog: suna hua sawaal doubt bank se milana — 1.5 ghante — *kaise:* Doubt bank matcher · *kab:* Baseline ke baad
  3. Nateeja research register mein (L.30) — 30 min — *kaise:* SEEKH_LOG research register · *kab:* Prayog ke baad

#### 111. L.31 · Bina internet wala tutor (sasta phone)

- **Kis cheez ke liye (lakshya se):** bina internet tutor
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** jab: 8.3 app packing
- **Kya karna hai:** Doubt bank aur agle sawaalon ka ped heading ke saath phone par; milane wala code chhota. Naya sawaal internet aane par.
- **Kyon karna hai:** Navin, 15 Dec: 5 rupaye wala phone bhi; sasta.
- **Kaise use hoga:** Heading ke package mein doubt bank ki file.
- **Kahan use hoga:** Tutor + app
- **Kahan lagega:** bie/brain/studio_player.html
- **Kaise call hoga:** Package banate waqt (8.3).
- **Kab call hoga:** App packing ke saath.
- **Usse kya hoga:** Gaon ka bachcha bhi poochh sake.
- **Daayra:** Har heading
- **Samay:** Claude ka kaam ~2.5 ghante (chhote kadam ka jod)
- **Kaise pata chalega:** Internet band karke 12.4.2 ke 10 mein se 8 doubt ka jawab mile.
- **Saboot:** Baatein: offline tutor 15 Dec; Navin 23 Dec 22:52
- **Kis par tika:** 2.6, 8.3
- **Chhote kadam** (kaise · kab):
  1. Baseline: ek heading ke doubt bank ka size — 30 min — *kaise:* Ek heading ki file naap kar · *kab:* 8.3 ke saath
  2. Prayog: bina internet player mein jawab — 1.5 ghante — *kaise:* Player ko internet band karke · *kab:* Baseline ke baad
  3. Nateeja research register mein (L.31) — 30 min — *kaise:* SEEKH_LOG research register · *kab:* Prayog ke baad

### P Rakhe hue vichaar

#### 112. P.1 · Rakhe hue vichaar: mahine mein ek baar padhna, kya ab chahiye

- **Kis cheez ke liye (lakshya se):** rakhe vichaar
- **Raasta 2 mein kahan:** L Jab mauka aaye (research, optional)
- **Zaroori ya kab:** har mahine
- **Kya karna hai:** Jo vichaar abhi kisi charan mein nahi (YouTube video watcher, reference video se 'shot ka dhaancha', public tool ka alag version, photo se 3D aur apna photoreal software, BIE film Navin ki live class mein, 1000 YouTube links) unhe register ke 'Baatein' tab mein P.1 ke saath rakhna aur har mahine ek baar padh kar faisla: ab kadam banao, rakho, ya Navin ko card.
- **Kyon karna hai:** Vichaar kho na jaayein (Navin, 22–23 Dec: kuch chhoote nahi), par abhi ke raaste se bhatkaayein bhi nahi.
- **Kaise use hoga:** Claude mahine ke shuru mein suchi padhta hai.
- **Kahan use hoga:** Register
- **Kahan lagega:** Register ka 'Baatein' tab (filter P.1)
- **Kaise call hoga:** Register page, Baatein tab, khoj 'P.1'.
- **Kab call hoga:** Har mahine ke pehle hafte.
- **Usse kya hoga:** Rakhe vichaar yaad rahein, kaam bikhre nahi.
- **Daayra:** Har mahine
- **Samay:** Claude ka kaam ~30 min (chhote kadam ka jod). Pehle ka andaaza (calendar, intezaar aur dobara kaam samet): ~30 min har mahine.
- **Kaise pata chalega:** Har mahine ki tareekh par P.1 suchi padhi gayi, har vichaar ka faisla likha.
- **Saboot:** Register poorapan jaanch (23 Dec)
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Suchi padhna (Baatein tab, P.1) — 15 min — *kaise:* Register page → Baatein → khoj 'P.1' · *kab:* Har mahine ke pehle hafte
  2. Har vichaar: kadam banao / rakho / Navin ko card — 15 min — *kaise:* Har vichaar par faisla, register mein likhna; Navin ka ho to card · *kab:* Usi baithak mein

### M Mila: doosre kadam ke andar (padhne ke liye rakha)

#### 1.14 · Writer ka self-check: har input ka source script mein kahin bola?

- **Kahan mila:** 2.10 mein mila: kahan-se-aaya ki jaanch why-how field ke code check mein
- **Kya karna hai:** Har judna/roop badalna line ke input (hisaab ke 'pehle') ke liye: kya yeh script mein pehle ya isi line mein kahin aaya; nahi to writer ko 'yeh kahan se aaya, bolo ya pichhli line se jodo'.
- **Kyon karna hai:** Script mein hi why-how na chhoote (Navin, 22 Dec).
- **Kaise use hoga:** Writer khud jaanche ki har input ka source script mein kahin bola gaya.
- **Kahan use hoga:** Script/chhaya check
- **Kahan lagega:** molecule_hisaab, studio_script (look_again)
- **Kaise call hoga:** molecule_hisaab + studio_script (look_again) check.
- **Kab call hoga:** Script/tags likhne ke turant baad, self-check mein.
- **Usse kya hoga:** Phosphate jaise 'kahan se aaya' sawaal script mein hi band.
- **Daayra:** Har heading
- **Samay:** Claude ~2 ghante.
- **Kaise pata chalega:** 12.2/12.6 par suchi; jaanbujh hataayi line pakdi jaaye.
- **Saboot:** Navin 22 Dec
- **Kis par tika:** —
- **Chhote kadam** (kaise · kab):
  1. Hisaab ke 'pehle' molecules ki suchi har line par — 30 min — *kaise:* molecule_hisaab: har line ke hisaab ke 'pehle' molecules ki suchi · *kab:* Tags likhne ke turant baad (self-check)
  2. Script ke pichhle text mein naam/synonym dhoondho — 45 min — *kaise:* studio_script.look_again: script ke pichhle text mein naam ya synonym dhoondhna · *kab:* Usi self-check mein
  3. Writer ko sandesh 'kahan se aaya, bolo' — 15 min — *kaise:* Writer ko sandesh 'X kahan se aaya, bolo' (vm_claude self-check ka hissa) · *kab:* Self-check mein chhoota mile to
  4. 12.2/12.6 par suchi + jaanbujh hatayi line test — 30 min — *kaise:* 12.2/12.6 par suchi + ek line jaan-boojh kar hata kar test ki pakde · *kab:* PR merge se pehle

#### 2.12 · Living Book page (Campbell level) poora

- **Kahan mila:** 2.5 mein mila: Living Book ka page aur form ek hi kaam
- **Kya karna hai:** studio_book.py abhi sirf Asha/Dev/Teacher scene banata hai. Living Book: heading ke notes, chitra, sawaal aur film ke pal ek padhne layak page.
- **Kyon karna hai:** Navin ne Chapter 12 ka material ChatGPT Living Book ke liye maanga (22 Dec); BIE khud nahi bana sakta.
- **Kaise use hoga:** Bachcha heading ke baad notes padhta hai, chitra aur sawaal ke saath.
- **Kahan use hoga:** Living Book
- **Kahan lagega:** bie/brain/studio_book.py, naya player
- **Kaise call hoga:** studio_book (naya form) → studio_book_player.html.
- **Kab call hoga:** Heading ki film ke baad, studio book job.
- **Usse kya hoga:** Notes BIE khud banata hai.
- **Daayra:** Har heading
- **Samay:** Claude ~1 din (code), VM ~1 ghanta per chapter.
- **Kaise pata chalega:** 12.6 ka Living Book page bane; Navin ka verdict.
- **Saboot:** register A; Navin 22 Dec 08:50
- **Kis par tika:** 2.5
- **Chhote kadam** (kaise · kab):
  1. Page ka dhaancha (Navin se poochh kar) — 1 ghanta — *kaise:* Navin se poochh kar page ka dhaancha (card) · *kab:* Filmon ke baad
  2. studio_book mein naya form — 3 ghante — *kaise:* studio_book.py mein naya form · *kab:* Dhaancha tay hone par
  3. Player — 3 ghante — *kaise:* studio_book_player.html · *kab:* Form ke baad
  4. 12.6 par chalana — 1 ghanta — *kaise:* 12.6 par studio book job (VM) · *kab:* Player ke baad

#### L.12 · Ungli se poochho: film ki cheez par tap karke sawaal

- **Kahan mila:** 2.6 mein mila: tap par sawaal = tutor level 1
- **Kya karna hai:** Haal: Nahi bana. Pehla experiment: Player mein tap par naam aur id (2.6 level 1).
- **Kyon karna hai:** Lakshya L9
- **Kaise use hoga:** Film ki cheez par tap karke sawaal.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** studio_player (tap).
- **Kab call hoga:** Bachcha tap kare tab.
- **Usse kya hoga:** Bachche ka apna sawaal.
- **Daayra:** Experiment
- **Samay:** ~3 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Claude
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Hypothesis aur baseline likho (SEEKH register) — 20 min — *kaise:* SEEKH_LOG.md ke research register mein ek entry (problem, baseline, ummeed): baseline = aaj ka player (tap se sirf rukna) · *kab:* Interactive player ke kaam ke saath, prayog se pehle
  2. Sabse chhota experiment chalao — kadam ke samay jitna — *kaise:* studio_player.html mein cheez par tap → us cheez ka sawaal · *kab:* Interactive player ke kaam ke saath; ek hi heading/page par, production rokke nahi
  3. Naap baseline se, fail bhi darj — 30 min — *kaise:* Wahi naap dono taraf: bachchon ke kitne tap sawaal tak pahunche; fail hua to bhi register mein · *kab:* Prayog ke turant baad
  4. Faayda saabit ho to PR + test; warna 'rakha' — 30 min — *kaise:* Faayda dikhe to studio_player.html mein PR + test; warna register mein 'rakha, abhi nahi' · *kab:* Naap ke baad, Navin ko report ke saath

#### L.13 · Galat samajh pakadna, zaroorat par ulta sawaal

- **Kahan mila:** 2.4 mein mila: galat jawab se galatfahmi pehchaan game ke round mein
- **Kya karna hai:** Haal: Game mein galat option ka kaaran hai; galatfahmi se jodna nahi. Pehla experiment: Check sawaal ke galat options ko galatfahmi se jodna.
- **Kyon karna hai:** Lakshya L9
- **Kaise use hoga:** Galat samajh pakad kar ulta sawaal.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** khel + studio_student.
- **Kab call hoga:** Game aur review mein.
- **Usse kya hoga:** Galat-fehmi tootti hai.
- **Daayra:** Experiment
- **Samay:** ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Hypothesis aur baseline likho (SEEKH register) — 20 min — *kaise:* SEEKH_LOG.md ke research register mein ek entry (problem, baseline, ummeed): baseline = khel ki aaj ki galat-jawab pratikriya · *kab:* Khel ke agle round par, prayog se pehle
  2. Sabse chhota experiment chalao — kadam ke samay jitna — *kaise:* Galat jawab se galatfahmi pehchaan kar ulta sawaal (khel + studio_student) · *kab:* Khel ke agle round par; ek hi heading/page par, production rokke nahi
  3. Naap baseline se, fail bhi darj — 30 min — *kaise:* Wahi naap dono taraf: galatfahmi kitni baar sahi pakdi; fail hua to bhi register mein · *kab:* Prayog ke turant baad
  4. Faayda saabit ho to PR + test; warna 'rakha' — 30 min — *kaise:* Faayda dikhe to khel.py + studio_student.py mein PR + test; warna register mein 'rakha, abhi nahi' · *kab:* Naap ke baad, Navin ko report ke saath

#### L.14 · Bachcha khud experiment kare (pehle andaaza, phir chalao); Meri Prayogshala: bachche ke apne prayog ek jagah, dobara chalane ke liye (Navin, 24 Dec, vision 7)

- **Kahan mila:** 2.4 mein mila: pehle andaaza phir chalao = game ki conditions
- **Kya karna hai:** Haal: Game mein predict-then-try (kh6); film mein 'pehle socho' (24 Dec, 12.6c). Pehla experiment: Film mein 'andaaza lagao' (2.4).
- **Kyon karna hai:** Lakshya L9
- **Kaise use hoga:** Pehle andaaza, phir chalao.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** khel + saancha.
- **Kab call hoga:** Game mein.
- **Usse kya hoga:** Bachcha khud khojta hai.
- **Daayra:** Experiment
- **Samay:** Charan 2
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Hypothesis aur baseline likho (SEEKH register) — 20 min — *kaise:* SEEKH_LOG.md ke research register mein ek entry (problem, baseline, ummeed): baseline = kh6 ka 'pehle andaaza' round · *kab:* Saancha bante hi, prayog se pehle
  2. Sabse chhota experiment chalao — kadam ke samay jitna — *kaise:* Saancha ki ek condition par bachcha pehle andaaza, phir chalaye · *kab:* Saancha bante hi; ek hi heading/page par, production rokke nahi
  3. Naap baseline se, fail bhi darj — 30 min — *kaise:* Wahi naap dono taraf: andaaze ke baad sahi jawab %; fail hua to bhi register mein · *kab:* Prayog ke turant baad
  4. Faayda saabit ho to PR + test; warna 'rakha' — 30 min — *kaise:* Faayda dikhe to khel.py + saancha mein PR + test; warna register mein 'rakha, abhi nahi' · *kab:* Naap ke baad, Navin ko report ke saath

#### L.17 · Hint se pehle 'tumne kya socha?'; test mein sawaal naye shabdon mein

- **Kahan mila:** 2.4 mein mila: 'tumne kya socha?' aur naye shabdon mein sawaal game aur test mein
- **Kya karna hai:** Haal: Nahi bana. Pehla experiment: Game ke help ladder mein.
- **Kyon karna hai:** Lakshya L9
- **Kaise use hoga:** Hint se pehle 'tumne kya socha?'; test mein naye shabd.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** khel.
- **Kab call hoga:** Game mein.
- **Usse kya hoga:** Ratna nahi, samajhna.
- **Daayra:** Experiment
- **Samay:** ~3 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Meta digest
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Hypothesis aur baseline likho (SEEKH register) — 20 min — *kaise:* SEEKH_LOG.md ke research register mein ek entry (problem, baseline, ummeed): baseline = khel ka seedha hint · *kab:* Khel ke agle round par, prayog se pehle
  2. Sabse chhota experiment chalao — kadam ke samay jitna — *kaise:* Hint se pehle 'tumne kya socha?' aur test mein sawaal naye shabdon mein · *kab:* Khel ke agle round par; ek hi heading/page par, production rokke nahi
  3. Naap baseline se, fail bhi darj — 30 min — *kaise:* Wahi naap dono taraf: doosri koshish mein sahi %; fail hua to bhi register mein · *kab:* Prayog ke turant baad
  4. Faayda saabit ho to PR + test; warna 'rakha' — 30 min — *kaise:* Faayda dikhe to khel.py mein PR + test; warna register mein 'rakha, abhi nahi' · *kab:* Naap ke baad, Navin ko report ke saath

#### L.24 · Apni samajh ko chunauti: ulte udaharan, seemayein, what-if

- **Kahan mila:** 2.1 mein mila: ulte udaharan, seemayein, what-if script ke field mein
- **Kya karna hai:** Haal: Nahi bana. Pehla experiment: Ek heading ke 5 concept par what-if sawaal se script ki jaanch.
- **Kyon karna hai:** Lakshya L2, L11
- **Kaise use hoga:** Ulte udaharan, seemayein, what-if.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** script/tutor field.
- **Kab call hoga:** Script mein.
- **Usse kya hoga:** Samajh ki seema bhi.
- **Daayra:** Experiment
- **Samay:** ~4 ghante
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Hypothesis aur baseline likho (SEEKH register) — 20 min — *kaise:* SEEKH_LOG.md ke research register mein ek entry (problem, baseline, ummeed): baseline = script mein what-if/seemayein abhi kitni · *kab:* Script ke agle kaam par, prayog se pehle
  2. Sabse chhota experiment chalao — kadam ke samay jitna — *kaise:* Script/tutor field mein ulte udaharan, seemayein, what-if (ek heading) · *kab:* Script ke agle kaam par; ek hi heading/page par, production rokke nahi
  3. Naap baseline se, fail bhi darj — 30 min — *kaise:* Wahi naap dono taraf: AI student ke galat jawab kam hue?; fail hua to bhi register mein · *kab:* Prayog ke turant baad
  4. Faayda saabit ho to PR + test; warna 'rakha' — 30 min — *kaise:* Faayda dikhe to sawaal_suchi.json + skill mein PR + test; warna register mein 'rakha, abhi nahi' · *kab:* Naap ke baad, Navin ko report ke saath

#### L.27 · Vigyan ka model ek baar, kai jagah (film, game, notes, tutor)

- **Kahan mila:** 2.2 mein mila: ek model sab jagah = pehla saancha aur uske film, game, notes, tutor
- **Kya karna hai:** Haal: Demo (PS II). Pehla experiment: 12.4.2 saancha (2.2); osmosis alag experiment.
- **Kyon karna hai:** Lakshya L3, L4, L9
- **Kaise use hoga:** Vigyan model ek baar, kai jagah.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** saancha (2.2 jaisa).
- **Kab call hoga:** Har saancha wali heading.
- **Usse kya hoga:** Film, game, notes mein ek sach.
- **Daayra:** Experiment
- **Samay:** Charan 2
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra, Claude
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Hypothesis aur baseline likho (SEEKH register) — 20 min — *kaise:* SEEKH_LOG.md ke research register mein ek entry (problem, baseline, ummeed): baseline = har output alag likha · *kab:* Saancha wali heading par, prayog se pehle
  2. Sabse chhota experiment chalao — kadam ke samay jitna — *kaise:* Ek saancha (2.2) se film, khel, notes, tutor teeno · *kab:* Saancha wali heading par; ek hi heading/page par, production rokke nahi
  3. Naap baseline se, fail bhi darj — 30 min — *kaise:* Wahi naap dono taraf: kitna dobara likhna bacha; fail hua to bhi register mein · *kab:* Prayog ke turant baad
  4. Faayda saabit ho to PR + test; warna 'rakha' — 30 min — *kaise:* Faayda dikhe to bie/brain/saancha/ mein PR + test; warna register mein 'rakha, abhi nahi' · *kab:* Naap ke baad, Navin ko report ke saath

#### L.28 · Screen aur vigyan ka mel: electron kahan se kahan, charge aur ginti bachi

- **Kahan mila:** 4.2 mein mila: electron, charge aur ginti ka hisaab molecule science jaanch mein
- **Kya karna hai:** Haal: film_faults promises 1–3; sach. Pehla experiment: Physics/Chemistry tak vistaar; apne aap milaan.
- **Kyon karna hai:** Lakshya L3
- **Kaise use hoga:** Screen aur vigyan ka mel: electron, charge, ginti.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** hisaab + studio_film check.
- **Kab call hoga:** Film check mein.
- **Usse kya hoga:** Screen par galat vigyan nahi.
- **Daayra:** Experiment
- **Samay:** Charan 4
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Astra
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Hypothesis aur baseline likho (SEEKH register) — 20 min — *kaise:* SEEKH_LOG.md ke research register mein ek entry (problem, baseline, ummeed): baseline = screen par electron/charge ki ginti ki galtiyan · *kab:* Film check mein, prayog se pehle
  2. Sabse chhota experiment chalao — kadam ke samay jitna — *kaise:* hisaab + studio_film check: electron kahan se kahan, charge aur ginti bachi · *kab:* Film check mein; ek hi heading/page par, production rokke nahi
  3. Naap baseline se, fail bhi darj — 30 min — *kaise:* Wahi naap dono taraf: kitni asli galti pakdi; fail hua to bhi register mein · *kab:* Prayog ke turant baad
  4. Faayda saabit ho to PR + test; warna 'rakha' — 30 min — *kaise:* Faayda dikhe to hisaab.py + studio_film mein PR + test; warna register mein 'rakha, abhi nahi' · *kab:* Naap ke baad, Navin ko report ke saath

#### L.7 · Andar ki duniya: code se 3D/2.5D scene, bina render ke

- **Kahan mila:** 2.3 mein mila: andar ki 2.5D/3D duniya Andar jao ka hissa
- **Kya karna hai:** Haal: Demo (PS II, Andar jao). Pehla experiment: 12.4.2 saancha (2.2).
- **Kyon karna hai:** Lakshya L3, L9
- **Kaise use hoga:** Code se 3D/2.5D scene, render ke bina.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** film_3d / models3d.
- **Kab call hoga:** Andar ki duniya wali line par.
- **Usse kya hoga:** Andar jao bina mehenge render ke.
- **Daayra:** Experiment
- **Samay:** Charan 2
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Course CG
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Hypothesis aur baseline likho (SEEKH register) — 20 min — *kaise:* SEEKH_LOG.md ke research register mein ek entry (problem, baseline, ummeed): baseline = aaj ki 2D tasveer wali andar ki line · *kab:* Andar ki duniya wali agli line par, prayog se pehle
  2. Sabse chhota experiment chalao — kadam ke samay jitna — *kaise:* film_3d / scene3d.html se ek andar ki duniya ka 2.5D scene (bina render) · *kab:* Andar ki duniya wali agli line par; ek hi heading/page par, production rokke nahi
  3. Naap baseline se, fail bhi darj — 30 min — *kaise:* Wahi naap dono taraf: Navin ki pasand + banane ka samay; fail hua to bhi register mein · *kab:* Prayog ke turant baad
  4. Faayda saabit ho to PR + test; warna 'rakha' — 30 min — *kaise:* Faayda dikhe to film_3d.py mein PR + test; warna register mein 'rakha, abhi nahi' · *kab:* Naap ke baad, Navin ko report ke saath

#### L.9 · Ek placement engine (shabd, teer, naam ek doosre par na girein)

- **Kahan mila:** 1.7 mein mila: ek placement engine = jagah.py ka pass
- **Kya karna hai:** Haal: Bana (jagah.py); player mein aage. Pehla experiment: 12.6 overlaps (1.7).
- **Kyon karna hai:** Lakshya L3, L4
- **Kaise use hoga:** Ek placement engine sab ke liye.
- **Kahan use hoga:** Research
- **Kahan lagega:** Lakshya Suchi (artifact SSVvM6qusq3UUAgi9cTq5A)
- **Kaise call hoga:** jagah.py.
- **Kab call hoga:** Har shot.
- **Usse kya hoga:** Shabd/teer/naam takraate nahi.
- **Daayra:** Experiment
- **Samay:** Charan 1
- **Kaise pata chalega:** Experiment ka naap SEEKH_LOG research register mein (18 khaane, fail bhi saboot).
- **Saboot:** Kahan se: Course Geometric Algorithms
- **Kis par tika:** Kram: ROADMAP
- **Chhote kadam** (kaise · kab):
  1. Hypothesis aur baseline likho (SEEKH register) — 20 min — *kaise:* SEEKH_LOG.md ke research register mein ek entry (problem, baseline, ummeed): baseline = jagah.py ki aaj ki shabd-par-shabd ginti (40) · *kab:* Charan 1 ke baad, prayog se pehle
  2. Sabse chhota experiment chalao — kadam ke samay jitna — *kaise:* Shabd, teer aur naam ek hi placement engine se (12.6 ki ek film) · *kab:* Charan 1 ke baad; ek hi heading/page par, production rokke nahi
  3. Naap baseline se, fail bhi darj — 30 min — *kaise:* Wahi naap dono taraf: takraav ki ginti pehle-baad; fail hua to bhi register mein · *kab:* Prayog ke turant baad
  4. Faayda saabit ho to PR + test; warna 'rakha' — 30 min — *kaise:* Faayda dikhe to jagah.py mein PR + test; warna register mein 'rakha, abhi nahi' · *kab:* Naap ke baad, Navin ko report ke saath

## Har file ek line mein (bie/brain + tools)

VM kaam: S script, T tags/chhaya, F film, K khel, C Codex studio, B purane brain sections, V awaaz, D data bank, P VM poller; — = kisi VM kaam se nahi.

| File | Kya karti, kab | VM kaam | Chale |
|---|---|---|---|
| `bie/brain/__init__.py` | Brain package ka darwaza; kuch nahi karta, sirf naam batata hai. | PBDFKSCTV | 0/0 |
| `bie/brain/aankh.py` | BIE ki aankh: film ki tasveer mein kya hai (hisse, rang, jagah) code se padh kar tasveer ke card par likhti hai. Film banate waqt, tasveer aane ke baad. | K | 25/34 |
| `bie/brain/aatma.py` | Aatma ki almaari: pass hui film ka padhane ka tarika (vishay ke shabd hata kar) sambhaal kar rakhti hai, taaki agli film use le sake. Film ke pass hone ke baad lock karte waqt. | FKSCT | 3/19 |
| `bie/brain/ank.py` | Sankhya engine: kitaab ke number, unit aur constant code se jaanchta hai (galat unit, galat ginti). Script likhne se pehle kitaab-jaanch mein. | KS | 0/46 |
| `bie/brain/assets.py` | Khuli tasveeron ki khoj aur BIE ki asset library, har file ka licence saath. Purane visual section mein; abhi ki film raah mein kam. | B | 0/30 |
| `bie/brain/band.py` | Class 12 ka jo material BIE se chhupa rakha hai (Unseen Chapter Challenge) uski suchi. Koi bhi kaam use padhne se pehle yahan jaanchta hai. | D | 0/2 |
| `bie/brain/bola_dikha.py` | Bola aur dikhaya milte hain? Disha, rang, padhne ka samay, raftaar (Raasta 2, 24 Dec). Film stage jaanch mein. | F | 0/12 |
| `bie/brain/bole_ginti.py` | Line kya aur kitna ginti hai; screen ka number isi se. Film form bante waqt. | FS | 3/4 |
| `bie/brain/bole_naam.py` | Cheez ke saare bole jaane wale naam, kisi bhi chapter ke. Film form aur jaanch mein. | FKSCT | 8/9 |
| `bie/brain/bolna.py` | Roman Hinglish line ko BIE ki Hindi awaaz kaise bole: ek saans mein, har shabd sahi awaaz mein. Awaaz banate waqt. | FKSCT | 10/13 |
| `bie/brain/canvas.py` | Purana build-up canvas: director ki canvas yojana ko render hone layak scene mein badalta. Purani video raah (Task 046); abhi film raah mein nahi. | B | 0/44 |
| `bie/brain/canvas_director.py` | Purana canvas director: har script hisse ki ek yojana AI se likhwa kar code se jaanchta. Purani video raah. | B | 0/28 |
| `bie/brain/cards.py` | Task card: AI ko kya banana hai yeh ek tay shakal mein batana (system, kaam, niyam, format). Har maker/reviewer bulaane se pehle. | B | 0/16 |
| `bie/brain/chapter_file.py` | Kitaab ki file: poora chapter jaisa BIE ne samjha, ek file mein, taaki AI ek baar mein padh le. Script stage shuru hote waqt. | BFKSCT | 8/8 |
| `bie/brain/chhaya.py` | Chhaya: har teacher line kya dikhayegi, uska khaka, script ke baad likha jaata hai. Tags stage ke baad film se pehle. | T | 11/11 |
| `bie/brain/chhaya_film.py` | Chhaya se film ka form code se likhna (sabse bada hissa): kaun sa shot, kaun si tasveer, kaun si chaal. Film stage mein har heading par. | FS | 186/277 |
| `bie/brain/coder.py` | Jo tasveer kisi source mein nahi, use chhote spec se SVG code bana kar kheenchna. Purani visual raah mein. | B | 0/16 |
| `bie/brain/common.py` | Brain sections ke chhote saajhe helper (schema, prompt, reviewer findings). | B | 0/7 |
| `bie/brain/content_types.py` | Kitaab ke block ka type (paribhasha, udaharan, chitra...) code se pehle tay karna. Samajh (Section 1) mein. | B | 0/22 |
| `bie/brain/cost.py` | Brain run se pehle rupaye ka andaza, aur baad mein har section/page ka kharcha. Live run ke cost guard mein. | B | 0/5 |
| `bie/brain/coverage.py` | Video ne kitaab ki kaun si line padhayi, code se ginna. Purani review page raah mein. | — | 0/12 |
| `bie/brain/daave.py` | Daave: teacher line ke jaanchne layak vaigyanik daave, chhaya ke saath likhe, kitaab se jude. Tags stage mein; gyaan jaanch inhe padhti hai. | FT | 1/12 |
| `bie/brain/dikhana.py` | Scene planner ka code hissa: har line kya aur kis tarah dikhegi, director se pehle. Film yojana mein. | C | 0/16 |
| `bie/brain/director.py` | Purana Section 3 director: script ko scenes mein todna. Purani raah; run_brain se. | B | 0/8 |
| `bie/brain/engines.py` | Purane BIE engine (KI, PR, RE, PED) ko brain ke andar chalana (TARAZU). run_brain ke purane raste mein. | B | 0/6 |
| `bie/brain/explanations.py` | Explanation library: Navin ke verdict se lock hue arth, roz ki misaal, analogy aur kyon-chain. Script likhte waqt padhi ja sakti hai. | B | 0/21 |
| `bie/brain/fake.py` | Nakli maker/reviewer AI: bina network ke test chalane ke liye. Sirf tests mein. | B | 0/32 |
| `bie/brain/fake_codex.py` | Nakli codex program: Codex raah ke offline test ke liye. Sirf tests mein. | — | 0/10 |
| `bie/brain/film_almaari.py` | Film almaari: rang, nishaan, formula aur haath ki rekhaayein jo koi bhi film le sakti hai. Film banate waqt. | FKSCT | 14/15 |
| `bie/brain/film_bridge.py` | Pul: BIE ke purane toolbox blocks ko nayi film ke andar chalana (Raasta 2a). Film banate waqt, jab line ko toolbox block chahiye. | FKSCT | 2/6 |
| `bie/brain/film_frame.py` | Camera jo dikhata hai use kabhi nahi kaatta (frame ke andar poori cheez). Film render se pehle. | FKSCT | 13/14 |
| `bie/brain/film_review.py` | Film ka line-dar-line review page: har line ke teen frame. Review ke waqt (haath se chalaya). | C | 0/6 |
| `bie/brain/film_sound.py` | Film ki awaaz ke alawa aawazein (paani, turbine) aur halka music. Film page banate waqt. | FC | 13/14 |
| `bie/brain/formats.py` | Video raah ke format (har section se agle ko kya jaata hai) lock. Purani raah; kuch nayi jagah bhi. | BV | 0/17 |
| `bie/brain/game.py` | Purana Section 6: chapter ka game design. Purani raah (run_brain). | B | 0/7 |
| `bie/brain/game_build.py` | Purana game builder: design se khelne layak data. Purani raah. | — | 0/8 |
| `bie/brain/game_levels.py` | Purana game-level slot (video ki kahani ek level). Purani raah. | B | 0/12 |
| `bie/brain/game_runtime.py` | Purana phone-first game player (ek HTML file). Purani raah. | B | 0/2 |
| `bie/brain/ganit.py` | Ganit reader: kitaab mein chitra ki tarah chhapa samikaran formula ki tarah padhna. Kitaab padhte waqt. | PBFKSCT | 0/18 |
| `bie/brain/gold/money_v2/__init__.py` | Money v2 gold namuna (Claude ka demo, BIE output nahi). Sirf tulna ke liye. | B | 0/2 |
| `bie/brain/gold/money_v2/builder.py` | Money v2 ki scene yojana (Claude ka demo). Sirf tulna ke liye. | — | 0/6 |
| `bie/brain/gold/money_v2/script_data.py` | Money v2 ka narration (Claude ka demo). Sirf tulna ke liye. | — | 0/3 |
| `bie/brain/gold/money_v2/timeline.py` | Money v2 ki timeline ab BIE ki narration.py mein hai; yeh file sirf naam rakhti hai. | — | 0/0 |
| `bie/brain/goli.py` | Atom asli ball jaisa: ek slate ball ki tasveer, code har element ka rang deta hai. | FKSCT | 0/3 |
| `bie/brain/graph_data.py` | Code se graph: line ke shabd se curve chunna aur bindu lagana. Film mein jab line ko graph chahiye. (Jaana-pehchana bug: 'temperature' par galat curve.) | FS | 0/8 |
| `bie/brain/gyaan.py` | Vaigyanik daave ko dhaanche mein padh kar pakke gyaan se jaanchna (keyword se aage). Script/chhaya jaanch mein. | FST | 19/30 |
| `bie/brain/hinglish.py` | Navin ki mili-juli lipi: Hindi shabd Devanagari mein, English Roman mein (S2-04). Script aur awaaz mein. | BV | 0/19 |
| `bie/brain/hisaab.py` | Bahi-khata engine: samikaran jo balance hone chahiye (atom, charge, urja). Kitaab-jaanch mein. | BFKSCT | 2/13 |
| `bie/brain/imtihaan.py` | Imtihaan: AI reviewer ke sudhaar sawaal ban kar BIE ke film form ko pass karne padte hain. Film stage ke andar, offline. | FS | 14/30 |
| `bie/brain/jagah.py` | Jagah engine: screen par cheez kahan jaaye, kya kise na dhake. Film banate waqt. | FS | 16/31 |
| `bie/brain/jeev.py` | Jeevon ke vaigyanik naam GBIF se jaanchna. Kitaab-jaanch mein. | S | 6/7 |
| `bie/brain/khel.py` | Heading ka revision khel, film ki tasveer par. Khel stage mein. | K | 0/32 |
| `bie/brain/khel_jod.py` | Khel kaise khela jaaye, code se chunna (kai tarah ke khel kam effect se). Khel stage mein. | K | 0/13 |
| `bie/brain/khel_world.py` | Film ki tasveer, naksha aur brain ke points se khel ki duniya code se banana. Khel stage mein. | K | 0/18 |
| `bie/brain/kitab_jaanch.py` | Poori kitaab padh kar har chapter mein kya galat/dheela/purana mila, script writer ko pehle dena. Script stage se pehle (jaanch.json). | S | 9/19 |
| `bie/brain/kriya_kosh.py` | Kriya kosh: line ki kriya (ghoomna, behna) cheez ko kaise hilaaye. Film banate waqt. | FKSCT | 6/9 |
| `bie/brain/lesson.py` | Purana Section 2: lesson plan aur teacher script. Purani raah (run_brain); nayi script raah vm_claude hai. | B | 0/55 |
| `bie/brain/level.py` | Level: teacher layer kitni gehrai tak kitaab kholta hai. Purani raah. | B | 0/8 |
| `bie/brain/look.py` | LOOK-01 look check (frame dekh kar). Purani raah; VM look job se. | P | 0/14 |
| `bie/brain/manch.py` | Photo-look manch: Codex ki jagah ki photo aur chalti cheezon ki alag tasveerein kaat kar asli lambai tak, gati model se har pal ki jagah, film ke shot ka stage, aur chhaya ki lines ko gati model ke drishya par bithana; film banate waqt (film_build, vm_claude_film) bulaya jaata hai. | F | 0/43 |
| `bie/brain/mel.py` | Chapter ka khud se mel: reference, summary aur exercise aapas mein mile ya nahi. Kitaab-jaanch mein. | FKSCT | 26/35 |
| `bie/brain/molecule_badlaav.py` | Ek molecule doosra bane to kya bacha, kya gaya, kya aaya, atom dar atom; amino acid ka bacha dhaancha. Film banate waqt. | FS | 0/16 |
| `bie/brain/molecule_hisaab.py` | Chhaya ka hisaab: line kya todti/jodti hai, aur molecule ki asli banawat. Tags stage aur film mein. | FKSCT | 14/14 |
| `bie/brain/molecule_real.py` | Film ke molecule asli banawat se kheenchna (E2). Film banate waqt. | FS | 10/12 |
| `bie/brain/naam.py` | Naam register: naam, shabd aur unke sahi roop. Kitaab-jaanch mein. | FKSCT | 7/11 |
| `bie/brain/naksha.py` | Purana chhota chapter naksha jo agle sections baant-te. Purani raah. | B | 0/12 |
| `bie/brain/naqsha.py` | Flowchart ke naam unke apne dibbon mein likhna. Film form bante waqt, chitra wale shot par. | F | 13/19 |
| `bie/brain/naye_shabd.py` | Bani hui film script ke naye shabd leti hai: hisse, chhaya aur line number wahi. | F | 0/7 |
| `bie/brain/notes.py` | Purana Section 7: sawaal-aadharit notes slides. Purani raah. | B | 0/6 |
| `bie/brain/notes_pages.py` | Purana notes-page slot. Purani raah. | B | 0/5 |
| `bie/brain/notes_render.py` | Purane notes ko ek interactive HTML deck banana. Purani raah. | B | 0/1 |
| `bie/brain/pages.py` | Kitaab ke page: text block aur page ki tasveer, brain ke liye. Samajh section mein. | BC | 0/6 |
| `bie/brain/part_bend.py` | Kata hua hissa apne pixel mod kar khulta-band hota hai (E2). Film mein, jab hisse ko mudna ho. | C | 0/6 |
| `bie/brain/part_spin.py` | Kata hua hissa sach mein ghoomta hai. Film mein, jab hisse ko ghoomna ho. | C | 6/9 |
| `bie/brain/pehchaan.py` | Har cheez ki ek pakki id: chhaya, film, game, notes mein ek hi. Har stage mein. | FKSCT | 7/15 |
| `bie/brain/picture_colours.py` | Tasveer ne har hissa film ke diye rang mein rangaa ya nahi. Film jaanch mein. | FC | 8/19 |
| `bie/brain/picture_parts.py` | Photo jaisi tasveer ke hilne wale hisse alag parton mein kaatna. Film banate waqt. | KC | 3/25 |
| `bie/brain/prerequisites.py` | Chapter ki zaroori purani jaankari ko chhota karna. Purani raah. | B | 0/7 |
| `bie/brain/pyq_bio.py` | PYQ lab: kaun kis se judta hai, chromosome set (biology model). Studio PYQ job mein. | C | 0/4 |
| `bie/brain/pyq_chem.py` | PYQ lab: reaction mechanism, electron ke teer asli molecule par. Studio PYQ job mein. | C | 0/29 |
| `bie/brain/pyq_math.py` | PYQ lab: ganit ke sahi maan, unit aur hal ke kadam. Studio PYQ job mein. | C | 0/27 |
| `bie/brain/pyq_models.py` | PYQ lab ke vigyan model ek darwaze ke peeche. Studio PYQ job mein. | C | 0/7 |
| `bie/brain/rang_kunji.py` | Ek kitaab ki rang kunji: ek cheez har film mein ek hi rang. Film banate waqt. | F | 13/15 |
| `bie/brain/rasayan.py` | Rasayan naam OPSIN se padhna (IUPAC naam se banawat). Kitaab-jaanch mein. | FKSCT | 10/19 |
| `bie/brain/reading.py` | Chhapa page code se padhna, AI se pehle (sabse bada reader). Kitaab padhte waqt, har stage ki neev. | BFKSCT | 0/96 |
| `bie/brain/regression.py` | Pehle pass hue output aaj ke code check par bhi pass rahein. CI aur PR se pehle. | — | 0/9 |
| `bie/brain/rulebook.py` | Navin ki vision ke niyam versioned files mein; har section aur reviewer padhta hai. Purani brain raah. | B | 0/7 |
| `bie/brain/runner.py` | Section runner: har section ek hi tarah chalta hai (step, maker, reviewer). Purani brain raah. | B | 0/16 |
| `bie/brain/saancha/__init__.py` | Saanjha model ka engine: prakriya ko data ki tarah rakhna, jaanchna, chalana, 'agar' poochhna. | FKSCT | 0/21 |
| `bie/brain/saancha/amino.py` | Amino acid raaste mein kaise aate, iska model code se; uske sawaal. Film aur game ke liye. | FS | 0/5 |
| `bie/brain/saancha/gati.py` | Ek chaal, har roop: cheez kahan, kitni tez, kaise badli; graph, film aur kitaab ki table ek hi data se. Physics film aur sawaal ke liye. | FKSCT | 11/36 |
| `bie/brain/saancha/kadi.py` | Har line ki kyun-kaise kadi, model se. Film mein tap par khulti hai. | F | 0/10 |
| `bie/brain/saancha/likho.py` | BIE ke writer ke likhe naam wale model ko id wala model banana aur jaanchna. VM ke saancha stage mein. | S | 4/7 |
| `bie/brain/saancha/sawaal.py` | Model se sawaal, jinka jawab model khud nikaalta hai. Game ke maker ko aur model ke page par. | FKS | 9/11 |
| `bie/brain/saanche.py` | Saancha library: ek manifest, parametric drawings. Purani raah. | B | 0/6 |
| `bie/brain/sach.py` | Sach: film ko uski prakriya ki pakki baaton se chunauti (mutation testing). Film stage jaanch mein. | FS | 21/21 |
| `bie/brain/samay.py` | Aawaz ki ghadi: line ka har shabd, number aur nishaan aawaz mein kab aata hai, taaki film mein cheez usi pal dikhe. | FKSCT | 0/9 |
| `bie/brain/sawaal.py` | Sawaal-suchi: har teacher line kya dikhaye, band suchi; tags isse jaanche jaate. Tags stage mein. | FT | 5/11 |
| `bie/brain/sawaal_banao.py` | Chhaya se imtihaan ke sawaal code se banana, har heading ke liye. Film stage mein. | FS | 4/6 |
| `bie/brain/shabd.py` | Hinglish ki jaanch: do matlab wale ya kitaabi shabd, aur English ka science word jo Hinglish mein chhoot gaya. | FKSCT | 0/12 |
| `bie/brain/shots.py` | Purana shot-list director: ek bola vakya = ek shot. Purani raah. | B | 0/35 |
| `bie/brain/show_director.py` | Purana Phase 1 director: plan language mein scene plan. Purani raah. | B | 0/12 |
| `bie/brain/show_writers.py` | Purane notes pages aur game level likhne wale AI steps. Purani raah. | B | 0/11 |
| `bie/brain/soul.py` | Padhane ki aatma (Task 045d): kitaab dohrana nahi, samjhana. Purani raah. | B | 0/42 |
| `bie/brain/studio.py` | Studio stage 1: chapter ke student sawaal. Codex studio job mein. | FKSCT | 6/25 |
| `bie/brain/studio_book.py` | Studio stage 4: Living Book (chapter ke notes). Codex studio job mein; abhi chhota. | FKSCT | 2/8 |
| `bie/brain/studio_dub.py` | Autodub: bani film ko doosri bhasha mein dobara bolna. Codex studio dub job mein. | C | 0/13 |
| `bie/brain/studio_film.py` | Studio stage 2: har sawaal ki film, shot dar shot; film player aur page. Film aur studio job mein. | FKSCT | 114/177 |
| `bie/brain/studio_game.py` | Studio stage 3: chapter ka revision game. Codex studio job mein. | C | 0/12 |
| `bie/brain/studio_marks.py` | Symbol ke chhote akshar screen aur awaaz mein. Film page banate waqt. | FKSCT | 2/11 |
| `bie/brain/studio_naksha.py` | Chapter ka padhane ka naksha, film dar film, film likhne se pehle. Codex studio naksha job mein. | FKSCT | 14/15 |
| `bie/brain/studio_pyq.py` | Studio PYQ lab: ek sawaal uske concept ki visual jaanch banta hai. Codex studio pyq job mein. | C | 0/12 |
| `bie/brain/studio_script.py` | Chapter ki script: poora chapter ek teacher ki zubaan mein, video se pehle; format aur jaanch. Script stage mein. | FKSCT | 48/67 |
| `bie/brain/studio_student.py` | AI student aur andha doosra reviewer (10th-pass review). Codex studio student/reviewer job mein. | C | 0/32 |
| `bie/brain/studio_voice.py` | Studio ki narrator awaaz, har bhasha ke liye, teacher ke thehrav ke saath. Film aur khel page banate waqt. | FKSCT | 21/37 |
| `bie/brain/taaza.py` | Taaza: kitaab jo 'abhi' kehti hai aur ab badal gaya. Kitaab-jaanch mein. | KS | 1/2 |
| `bie/brain/taiyaari.py` | Film se pehle taiyaari ki jaanch: chapter ke kitabon wale ideas aaj ke kits se, aur chhaya ki har line ko kaunsa kit chahiye. | — | 0/7 |
| `bie/brain/tathya.py` | Tathya, daave, itihaas, naazuk shabd aur galat-fehmi jin par writer dhyaan de. Kitaab-jaanch mein. | KS | 2/3 |
| `bie/brain/uchharan.py` | Chapter ke shabdon ka sahi uchharan, BIE banata aur jaanchta. Awaaz banate waqt. | FC | 1/12 |
| `bie/brain/understanding.py` | Purana Section 1: kitaab do aankhon se padh kar chapter map. run_brain se. | B | 0/39 |
| `bie/brain/vastu.py` | Cheezon ke card: har cheez data ki ek file, aur code use kisi bhi avastha mein banata hai (number line, patti, graph, meter ...), bina nayi tasveer aur bina jagah dhoondhe; film ke tay form (karo) se bulaya jaata hai. | FKSCT | 0/47 |
| `bie/brain/video/box_rules.py` | Dabba-niyam: har kheenchi cheez apna dabba jaane, takraav na ho. Purani saancha raah. | B | 0/41 |
| `bie/brain/video/boxes.py` | Dabba-niyam ka Python hissa. Purani saancha raah. | B | 0/7 |
| `bie/brain/video/econ_graph.py` | Arthshastra ke graph uske arthshastra se (Sloman). Purani raah. | — | 0/51 |
| `bie/brain/video/models3d.py` | 3D layer ka Python hissa. Purani raah. | B | 0/15 |
| `bie/brain/video/narration.py` | Narration timeline (Money v2 se aayi): line aur samay. Awaaz aur purani raah. | BV | 0/10 |
| `bie/brain/video/render.py` | Purana preview renderer ka Python hissa. Purani raah. | B | 0/13 |
| `bie/brain/video/saanche.py` | Kriya ke saanche: prakriya general motion parts se. Purani raah. | B | 0/32 |
| `bie/brain/video/screen_text.py` | Screen par padhne layak text jo narration samjhaye. Purani raah. | B | 0/10 |
| `bie/brain/video/shown_said.py` | Dikhaya-bola: jo bola woh screen par dikhe. Purani raah; nayi film mein alag jaanch. | B | 0/23 |
| `bie/brain/video/showplan.py` | Scene-plan language (bie.scene-plan/1). Purani raah. | B | 0/87 |
| `bie/brain/video/text_audit.py` | Render hui video ke text: bahut chhote ya ek doosre ko dhakte. Purani raah. | — | 0/10 |
| `bie/brain/video/timing.py` | Beat se frame, shabd se frame ka samay. Purani raah. | B | 0/8 |
| `bie/brain/video/world.py` | World plan se L3 world scene. Purani raah. | B | 0/31 |
| `bie/brain/visual.py` | Purana Section 4: asset aur frame layout. Purani raah. | B | 0/31 |
| `bie/brain/visual_thinking.py` | Dikhane ki soch: layout se pehle visual idea (Task 046 D1). Purani raah. | B | 0/73 |
| `tools/abc_experiment.py` | Teen-tarike prayog (A code, B structured, C ...) public material par. Research, haath se. | — | 0/18 |
| `tools/bank_backup.py` | Data bank ke index ka encrypted backup, Navin ki jagah par. Backup job se. | D | 0/40 |
| `tools/build_preview_test_fixtures.py` | Synthetic local fixture compiler (production nahi). Purana CI. | — | 0/3 |
| `tools/build_section17_archive.py` | Operator folder ka ZIP aur manifest. Purana Section 17. | — | 0/2 |
| `tools/chhaya_board.py` | Chhaya ka kaccha storyboard: har line ka chhota frame code se. Tags stage ke baad. | T | 12/14 |
| `tools/ci_failure_annotation.py` | Fail CI job ka saar annotation mein. Har heavy CI job ke ant mein. | — | 0/7 |
| `tools/claim_eval.py` | Daava padhna aur daava parakhna alag naapna. Research, haath se. | — | 0/4 |
| `tools/claim_meaning.py` | Daave ka arth slot dar slot, recall sahi ginne ke liye. Research. | — | 0/25 |
| `tools/claim_sample.py` | Bandh outputs se chhota namuna, alag annotator ke liye. Research. | — | 0/9 |
| `tools/codex_vm.py` | VM ka poller: GitHub se job uthata, sahi stage ko deta, nateeja wapas bhejta. Har kuch minute. | P | 0/23 |
| `tools/data_bank.py` | Data bank ka index: BIE ke har run ka ek saaf record. Har run ke baad. | D | 0/29 |
| `tools/diagnose_section18_browser_compatibility.py` | Section 18 browser ki purani diagnostic (F-08). Haath se / CI. | — | 0/3 |
| `tools/diagnose_section18_browser_memory.py` | Section 18 browser ki purani diagnostic (F-08). Haath se / CI. | — | 0/2 |
| `tools/diagnose_section18_chromium_resource_policy.py` | Section 18 browser ki purani diagnostic (F-08). Haath se / CI. | — | 0/15 |
| `tools/diagnose_section18_native_browser.py` | Section 18 browser ki purani diagnostic (F-08). Haath se / CI. | — | 0/1 |
| `tools/dohraav.py` | Script kitni sirf kitaab dohrati hai, naap. Purani raah. | — | 0/4 |
| `tools/film_3d.py` | Film ke 3D kahani scene frames mein render. Jab film 3D maange. | C | 0/2 |
| `tools/film_again.py` | Purani filmon ka form aaj ke code se dobara, galti ki kism ka pehle-baad. Haath se, 20 second, bina AI. | — | 0/11 |
| `tools/film_brain.py` | Koi bhi dimaag (Claude/ChatGPT) film stage mein ek barabar: ek hi raasta. Film stage mein. | F | 2/24 |
| `tools/film_build.py` | Director ke film form aur build spec se film page banana. Film stage mein. | F | 7/12 |
| `tools/film_check.py` | Film form par BIE ki jaanch (maker ki self-check). Film stage mein. | F | 7/11 |
| `tools/film_depth.py` | Film ki photo ke depth map (2.5D camera ke liye). Film banate waqt. | C | 0/1 |
| `tools/film_faults.py` | Galti-suchi ke detector: film mein dikhi galtiyan jo kisi jaanch ne nahi pakdi. Film jaanch mein. | FK | 27/28 |
| `tools/film_hissa.py` | Film ka ek hissa alag se chalana (purana-naya agal-bagal). Review ke waqt. | — | 0/3 |
| `tools/film_jagah.py` | Jagah jaanch: film ki jagah aur chhupna uski screen par. Haath se. | — | 0/2 |
| `tools/film_look.py` | Film ko chalaye bina dekhna (kis frame par kya). Film stage jaanch mein. | F | 2/3 |
| `tools/film_manch.py` | Manch ka ek scene alag se bana kar frames aur MP4 banana (namune ke liye); haath se chalaya jaata hai. | — | 0/5 |
| `tools/film_mutation.py` | Film ki shaikshik mutation testing (R2). Research run, haath se. | — | 0/14 |
| `tools/film_render.py` | Film ko page ki apni ghadi par frame dar frame MP4. Film stage ke ant mein. | F | 15/15 |
| `tools/film_tween.py` | Photo frames ki kahani mein beech ke frame. Film banate waqt. | FC | 0/9 |
| `tools/film_watch.py` | Film ko learner ki tarah dekhna, phir MP4. Film stage mein. | F | 2/13 |
| `tools/gold_money_v2.py` | Money v2 gold namuna files mein (Claude ka demo). Tulna ke liye. | — | 0/2 |
| `tools/grid_split.py` | 2x2 grid tasveer ko chaar panel mein kaatna. Film tasveer aane par. | F | 2/3 |
| `tools/heading_page.py` | Heading ke saare output ek page par, Navin ke faisle ki jagah ke saath. Haath se. | — | 0/7 |
| `tools/istemal.py` | Istemal register: BIE ne jo banaya, production use karta hai ya nahi. Film/tags run mein likhta hai. | FKSC | 3/18 |
| `tools/khel_build.py` | Khel form se khel page (awaaz, tasveer, player ek file). Khel stage mein. | K | 0/1 |
| `tools/khel_check.py` | Khel form ki jaanch, build se pehle. Khel stage mein. | K | 0/3 |
| `tools/khel_eye_test.py` | Khel ki aankh ka test: ek-ek galti daal kar. Haath se / test. | — | 0/6 |
| `tools/khel_play.py` | Khel page ko asli browser mein har round khel kar jaanchna. Khel stage mein. | K | 0/24 |
| `tools/kitab_bold.py` | Kitaab ke bold shabd ki file banana (writer ki jaanch ke liye). Ek baar, haath se. | — | 0/2 |
| `tools/kitab_suchi.py` | Kitaabon ki suchi (Unit/Chapter reference jaanch ke liye). Ek baar, haath se. | — | 0/3 |
| `tools/lock_aatma.py` | Pass film ki aatma almaari mein, Navin ki haan ke baad. Haath se. | — | 0/2 |
| `tools/lock_explanations.py` | Explanation lock, Navin ke verdict ke baad. Haath se. | — | 0/1 |
| `tools/look_test.py` | Bani film ke shot doosre cutaway style mein, Navin tulna kare. Haath se. | — | 0/2 |
| `tools/models3d_stills.py` | Har 3D model ki still sheet. Haath se. | — | 0/3 |
| `tools/mutation_heldout.py` | Jami hui film jaanch ko nayi galtiyon se milana (held-out mutation). Research, haath se. | — | 0/13 |
| `tools/naap.py` | Heading ka kharcha: token, minute, hafte ka %. Haath se. | — | 0/16 |
| `tools/p1_review_page.py` | Chapter review page (Phase 1 E): dekhna, padhna, khelna ek jagah. Purani raah. | — | 0/7 |
| `tools/page_again.py` | Aaj ke form se film page dobara, purani tasveer/awaaz ke saath. Haath se. | — | 0/0 |
| `tools/passed_outputs.py` | Live run ka pass kaam regression set banana / jaanchna. PR se pehle. | — | 0/4 |
| `tools/picture_library.py` | Tasveer almaari: BIE ki achhi tasveerein dobara istemal ke liye. Haath se / film se. | — | 0/3 |
| `tools/picture_parts_worker.py` | Tasveer ke hilne wale hisse kaatne ka worker, awaaz wale mahaul mein. Studio/khel se. | KC | 0/1 |
| `tools/prepare_section18_native_render.py` | Native CI ke liye synthetic Scene IR project. Purana CI. | — | 0/2 |
| `tools/rebuild_batch002_fixture_data.py` | Purane batch fixture data likhna. Ek baar, purana. | — | 0/19 |
| `tools/rebuild_batch003_fixture_data.py` | Purane batch fixture data likhna. Ek baar, purana. | — | 0/12 |
| `tools/remotion_tree_report.py` | Remotion npm lock ki report (canary). CI. | — | 0/3 |
| `tools/render_run.py` | Bane brain run ke page aaj ke code se dobara. Purani raah. | — | 0/3 |
| `tools/render_spec.py` | Video spec ko preview renderer se render. Purani raah. | — | 0/19 |
| `tools/respec_video.py` | Canvas run ki yojana aaj ke code se dobara compile, bina AI. Purani raah. | — | 0/4 |
| `tools/run_blind_test.py` | Task 038 live AI runner: key jaanch, smoke, blind test. GitHub Actions. | — | 0/11 |
| `tools/run_brain.py` | Purane brain sections chalana (samajh, lesson, director...). GitHub Actions ya VM brain job se. | B | 0/8 |
| `tools/run_section16_native_campaign_regression.py` | Section 16 ka purana regression runner. Sirf purane CI gate mein. | — | 0/1 |
| `tools/run_section17_batch003_fault_controls.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/7 |
| `tools/run_section17_batch003_metric_diagnostics.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/1 |
| `tools/run_section17_batch004_collectors.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/2 |
| `tools/run_section17_batch004_diagnostics.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/1 |
| `tools/run_section17_batch004_fault_controls.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/6 |
| `tools/run_section17_batch005_diagnostics.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/3 |
| `tools/run_section17_batch005_fault_controls.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/1 |
| `tools/run_section17_batch005_tests.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/10 |
| `tools/run_section17_fault_controls.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/2 |
| `tools/run_section17_h1_diagnostics.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/5 |
| `tools/run_section17_h1_fault_controls.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/3 |
| `tools/run_section17_h1_tests.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/10 |
| `tools/run_section17_h2_av_diagnostics.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/8 |
| `tools/run_section17_h2_mutations.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/3 |
| `tools/run_section17_h2_tests.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/10 |
| `tools/run_section17_h3_diagnostics.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/5 |
| `tools/run_section17_h3_tests.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/10 |
| `tools/run_section17_h4_diagnostics.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/1 |
| `tools/run_section17_h4_fault_controls.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/1 |
| `tools/run_section17_h4_tests.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/10 |
| `tools/run_section17_h5_tests.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/10 |
| `tools/run_section17_native_api_tests.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/15 |
| `tools/run_section17_native_campaign_diagnostics.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/2 |
| `tools/run_section17_native_campaign_fault_controls.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/2 |
| `tools/run_section17_native_campaign_tests.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/10 |
| `tools/run_section17_native_qa_diagnostics.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/2 |
| `tools/run_section17_native_qa_fault_controls.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/2 |
| `tools/run_section17_native_qa_tests.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/10 |
| `tools/run_section17_tests.py` | Section 17 ka purana test / fault-control / diagnostic runner (synthetic). Sirf purane CI gate mein; VM job mein nahi. | — | 0/10 |
| `tools/run_section18_campaign_regression.py` | Section 18 ka purana test / flow runner. Sirf purane CI gate mein. | — | 0/1 |
| `tools/run_section18_chromium_controls.py` | Section 18 ka purana test / flow runner. Sirf purane CI gate mein. | — | 0/1 |
| `tools/run_section18_posix_validation.py` | Section 18 ka purana test / flow runner. Sirf purane CI gate mein. | — | 0/2 |
| `tools/run_section18_supported_flow.py` | Section 18 ka purana test / flow runner. Sirf purane CI gate mein. | — | 0/6 |
| `tools/run_section18_tests.py` | Section 18 ka purana test / flow runner. Sirf purane CI gate mein. | — | 0/4 |
| `tools/run_task029_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/2 |
| `tools/run_task030_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/0 |
| `tools/run_task031_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/0 |
| `tools/run_task032_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/0 |
| `tools/run_task033_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/0 |
| `tools/run_task034_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/0 |
| `tools/run_task035_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/0 |
| `tools/run_task036_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/1 |
| `tools/run_task038_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/2 |
| `tools/run_task039_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/1 |
| `tools/run_task043_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/1 |
| `tools/run_task044_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/1 |
| `tools/run_task045_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/1 |
| `tools/run_task046a_tests.py` | Ek purane Task ki offline test lane (receipts). CI mein. | — | 0/1 |
| `tools/saancha_min_w.py` | Padhne layak chaudai ki table (Sloman pilot). Haath se. | — | 0/4 |
| `tools/saancha_page.py` | Saanjhe model ka chalne wala page. Haath se, aur VM ke saancha stage mein. | S | 1/2 |
| `tools/saanche_stills.py` | Har saancha ki still sheet. Haath se. | — | 0/2 |
| `tools/script_writer_check.py` | Ek heading ki script par BIE ki jaanch, writer ki self-check. Script stage mein. | S | 0/5 |
| `tools/section18_admission_mutations.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/2 |
| `tools/section18_batch002_mutations.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/2 |
| `tools/section18_batch003_mutations.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/2 |
| `tools/section18_batch003b_mutations.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/2 |
| `tools/section18_batch003c_mutations.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/1 |
| `tools/section18_batch003d_mutations.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/4 |
| `tools/section18_batch004_mutations.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/3 |
| `tools/section18_catalog_mutations.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/4 |
| `tools/section18_mutation_controls.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/2 |
| `tools/section18_process_controls.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/4 |
| `tools/section18_quality_platform_probe.py` | Section 18 ka purana mutation / control check (synthetic). Sirf purane CI gate mein. | — | 0/0 |
| `tools/seekh_measure.py` | Live run ko har baar ek tarah naapna (seekh log). Run ke baad haath se. | — | 0/7 |
| `tools/shot_list.py` | Pass script ki shot list code se. Purani raah. | — | 0/1 |
| `tools/smoke_section18_admin_worker.py` | Section 18 ka purana smoke test. CI. | — | 0/1 |
| `tools/studio_course.py` | Studio ke runs se ek course folder (films, game, Living Book). Haath se. | — | 0/3 |
| `tools/studio_revoice.py` | Bani studio film doosri awaaz se. Haath se. | — | 0/9 |
| `tools/studio_rewrap.py` | Bani studio film aaj ke player mein. Haath se. | — | 0/4 |
| `tools/taiyaari_check.py` | Taiyaari ki jaanch chalane ka tool: chapter aur uski chhaya ki report Hinglish mein. | — | 0/4 |
| `tools/task046c_chapter_page.py` | Chapter page: har line aur use padhane wali video. Purani raah. | — | 0/4 |
| `tools/task046c_page.py` | Task 046 C video ka review page. Purani raah. | — | 0/19 |
| `tools/task046d2_pick_videos.py` | Generality proof ki video code se chunna. Purani raah. | — | 0/4 |
| `tools/task046d_fetch_needs.py` | Zaroorat suchi ka fetch kadam. Purani raah. | — | 0/11 |
| `tools/task046d_ideas_page.py` | Render se pehle dikhane ki suchi. Purani raah. | — | 0/3 |
| `tools/task046d_look_request.py` | Ek render video ki LOOK-D1 maang. Purani raah. | — | 0/3 |
| `tools/text_audit.py` | Video ke text naapna (chhote/dhakte). Purani raah. | — | 0/1 |
| `tools/toolbox_demos.py` | Toolbox proof clips render aur jaanch (Task 046a). Haath se / CI. | — | 0/13 |
| `tools/toolbox_page.py` | Toolbox ka padhne layak page. Haath se. | — | 0/2 |
| `tools/toolbox_setup.py` | Toolbox ke web packages pinned install. CI / VM setup. | — | 0/8 |
| `tools/trim_chapter_map.py` | Pass chapter map ko sirf padhaye gaye items tak chhota. Purani raah. | — | 0/3 |
| `tools/validate_section18_batch002_money.py` | Section 18 ki purani Money jaanch / browser gate. Sirf purane CI gate mein. | — | 0/1 |
| `tools/validate_section18_batch003_money.py` | Section 18 ki purani Money jaanch / browser gate. Sirf purane CI gate mein. | — | 0/1 |
| `tools/validate_section18_batch003b_money.py` | Section 18 ki purani Money jaanch / browser gate. Sirf purane CI gate mein. | — | 0/1 |
| `tools/validate_section18_batch003c_money.py` | Section 18 ki purani Money jaanch / browser gate. Sirf purane CI gate mein. | — | 0/0 |
| `tools/validate_section18_batch003d_money.py` | Section 18 ki purani Money jaanch / browser gate. Sirf purane CI gate mein. | — | 0/1 |
| `tools/validate_section18_chromium_production.py` | Section 18 ki purani Money jaanch / browser gate. Sirf purane CI gate mein. | — | 0/2 |
| `tools/validate_section18_money.py` | Section 18 ki purani Money jaanch / browser gate. Sirf purane CI gate mein. | — | 0/2 |
| `tools/vastu_tasveer.py` | Card ki tasveer taiyaar karna: BIE ki apni tasveer kaatna, khulne wali cheez (stoma, carrier) ki deewarein dhoondhna, aur kahan se aayi uska record likhna. | — | 0/6 |
| `tools/vault/release.py` | Vault page ki release ek kadam mein (fingerprint purana na pade). | — | 0/10 |
| `tools/verify_section17_h3_package.py` | Purane Section 17/18 package ki jaanch (hash, ZIP). Sirf purane CI mein. | — | 0/4 |
| `tools/verify_section17_package.py` | Purane Section 17/18 package ki jaanch (hash, ZIP). Sirf purane CI mein. | — | 0/8 |
| `tools/verify_section18_zip.py` | Purane Section 17/18 package ki jaanch (hash, ZIP). Sirf purane CI mein. | — | 0/1 |
| `tools/vm_claude.py` | VM par script stage ka darwaza: Claude writer ko heading deta, jaanch chalata, YAADEIN wapas laata. Jab VM par 'script'/'chapter'/'copy' job aati hai. | S | 33/51 |
| `tools/vm_claude_film.py` | VM par film stage ka darwaza: Claude film yojana aur form likhta, BIE banata aur jaanchta. Jab 'film' job aati hai. | F | 32/50 |
| `tools/vm_claude_khel.py` | VM par khel stage: heading ka revision khel BIE se banwana. Jab 'khel' job aati hai. | K | 0/25 |
| `tools/vm_claude_saancha.py` | VM ka stage: BIE ka writer kitab se heading ka model likhta hai, code jaanchta hai. | S | 3/8 |
| `tools/vm_claude_tags.py` | VM par tags stage: chhaya (har line kya dikhaye) Claude se likhwana. Jab 'tags' job aati hai. | T | 11/11 |
| `tools/vm_free_film.py` | Codex ka khula namuna: BIE ke niyam bina Codex se film (tulna ke liye). Studio free job. | C | 0/12 |
| `tools/vm_image.py` | ChatGPT plan se tasveer banwana, Navin ki Codex machine par. Film ko nayi tasveer chahiye tab. | PF | 2/5 |
| `tools/vm_look.py` | LOOK-01 check VM par muft Google reviewer se. Purani raah. | P | 0/12 |
| `tools/vm_studio.py` | VM par Codex studio ka darwaza (sawaal, naksha, films, game, book, pyq, dub, student, reviewer). Jab 'studio' job aati hai. | C | 21/59 |
| `tools/vm_tesseract.py` | VM par Tesseract (root ke bina): page ke chhape shabd padhna. Kitaab padhte waqt. | P | 0/4 |
| `tools/vm_voice.py` | Navin ki awaaz ka clip aur clone awaaz, private machine par. Awaaz job se. | V | 0/24 |
| `tools/vm_voice_worker.py` | Clone awaaz ka worker (vm_voice bulata hai, haath se kabhi nahi). | V | 0/6 |
| `tools/voice_tone.py` | Navin ki recording se tone colour. Haath se. | — | 0/5 |

## Jinhe koi nahi bulata (bie/brain + tools, import se; kadam 5.6)

`bie/brain/pyq_chem.py::Mech.name@156`, `bie/brain/ank.py::Number.as_json@258`, `bie/brain/game_build.py::run_game_build@237`, `bie/brain/canvas.py::_date@447`, `bie/brain/pyq_math.py::is_exact@192`, `bie/brain/studio_pyq.py::_jsonable@329`, `bie/brain/mel.py::rows_of_pages@727`, `bie/brain/kriya_kosh.py::manner_of@124`, `bie/brain/canvas_director.py::icon_menu@335`, `bie/brain/rasayan.py::_smiles_one@124`, `bie/brain/rasayan.py::repairs@197`, `bie/brain/gyaan.py::film@585`, `bie/brain/saancha/gati.py::_int@78`, `bie/brain/video/narration.py::Timeline.has@79`, `bie/brain/video/saanche.py::action_beats@739`, `bie/brain/video/econ_graph.py::EconGraph._flat@153`, `bie/brain/video/econ_graph.py::EconGraph.vline@285`, `bie/brain/video/econ_graph.py::EconGraph.arrow@294`, `bie/brain/video/econ_graph.py::EconGraph.triangle_between@345`, `bie/brain/video/shown_said.py::_places@378`, `bie/brain/video/showplan.py::Recorder.face@247`, `tools/claim_sample.py::_matches@62`, `tools/vm_studio.py::story_tweens@211`

## Baat hui, BIE mein?

Haal: BIE (bana aur juda) · AADHA · DEMO · NAHI (baat hui, BIE mein nahi) · ROKA · TAY (niyam/faisla) · KHULA (khula sawaal).

- **AADHA** · 3 Dec · baad-ki-baatein 1 · Idea: Dimaag koi bhi ho (VM Claude, Codex, doosra AI), kaam usi level par ho; usage khatam ho to doosra dimaag wahi kaam kare. — *BIE mein:* Skill + golden + yaadein + start pack (VM Claude); Codex film brain VM Claude ke setup par (#286, #291); naya-session writer (#507, #522). Dimaag badalne ka switch nahi bana. — *Aage:* Hissa 2: 3.6 (sutradhar), 9 (dimaag ka faisla)
- **NAHI** · 3 Dec · baad-ki-baatein 1 · Kabiliyat: Sutradhar: kitaab se har heading ki jobs ki suchi, ek job khatam to agli khud lage (one button par kaam lagatar). — *BIE mein:* Code mein 'sutradhar' nahi; abhi Claude haath se job lagata hai. — *Aage:* Hissa 2: 3.6
- **AADHA** · 3 Dec · baad-ki-baatein 1 · Kabiliyat: Alag lanes (dimaag ka kaam / haath ka kaam), VM par kai slot, belt: ch 2 ki script jab ch 1 ki film bane. — *BIE mein:* VM do job ek saath (#390); belt aur lanes ka niyam nahi. — *Aage:* Hissa 2: 3.6
- **NAHI** · 3 Dec · baad-ki-baatein 1 · Kabiliyat: Har dimaag ka kaam usi dimaag ko jiska usage bacha hai; fail check wapas bheje. — *BIE mein:* — — *Aage:* Hissa 2: 3.6, 9.1
- **AADHA** · 4 Dec · baad-ki-baatein 1 · Kabiliyat: Naye dimaag ka entry test: golden heading ka faisla-patra likhe, code golden se milaye. — *BIE mein:* Writer ke blind test (#500-#511, #520-#522) hue; film dimaag ka entry test nahi bana. — *Aage:* → A.5 · Hissa 2: 9 / naya kadam
- **BIE** · 3 Dec · baad-ki-baatein 1 · Faisla: Film HTML page (studio_player) kyun: render nahi, bina GPU photoreal, sasta sudhaar, offline phone par; MP4 sirf copy. — *BIE mein:* studio_player.html (18 Nov), film_render.py MP4 (#381, #385).
- **KHULA** · 3 Dec · baad-ki-baatein 1 · Lakshya: Poori Class 11 Bio kitaab one button par: aaj ki raftaar se ~2,500 ghante (90% film); film ~50 guna tez chahiye. — *BIE mein:* 12.6 naap (21 Dec): ek heading ~5 ghante, ~133 M token. — *Aage:* → 3.5, 3.6, 8.1 (21 Dec ka lakshya (≤50% hafta, ≤72 ghante) ne jagah li; naap 3.5) · Hissa 2: 3.x, 8
- **AADHA** · 3 Dec · baad-ki-baatein 2 · Sawaal: Graph jo khud bane: economics aur physics ka intezaar zaroori hai kya? — *BIE mein:* Film bridge graph lines code se (#361); graph chunna sirf Biology ke 3-4 curve (graph_data.find). — *Aage:* → 5.8, 7.1 · Naya kadam: graph chunne ki galti (Astra)
- **AADHA** · 3 Dec · baad-ki-baatein 3 · Kabiliyat: Living Book Campbell level par: sawaal title + kahani, poora lesson suno, photoreal close-up ke part buttons, 3D model, labelled diagram tabs, 5-6 scene cards (Asha, Dev, Teacher), yaad rakhein + sawaal, note chuno to tasveer ka hissa jale, tulna table, Hindi button. — *BIE mein:* studio_book.py (18 Nov) notes page; 3 Dec naap: Campbell ke 10 blocks mein se 2. 12.6 ke notes (21 Dec) usi page par. Naya Campbell-jaisa page nahi bana. — *Aage:* → 2.5, 2.5 (2.12 ismein mila) · Naya kadam: Living Book page
- **KHULA** · 3 Dec · baad-ki-baatein 3 · Sawaal: Campbell Living Book jis chapter par bani uska PDF chahiye (Navin bhejenge). — *BIE mein:* PDF nahi aaya (record mein nahi). — *Aage:* → 9.1 (Navin PDF bhejein), 2.5 · Navin se
- **TAY** · 3 Dec · baad-ki-baatein 4 · Niyam: Kisi bhi dimaag ke test se pehle golden ki har line skill aur khuli files mein dhoondho; jo nahi, pehle jodo; test golden ke bina wali heading par. — *BIE mein:* PR #285 (skill ke looks, golden ke 15 prompts, haze, askew-spin checks).
- **BIE** · 3 Dec · baad-ki-baatein 5 · Prayog: Teen dimaag (VM Claude, Codex, chat) ek nayi heading (11.6.3c) par, andhe A/B/C. — *BIE mein:* cf3/cx3/my3; A best (VM Claude); gaps PR #290; Codex test 1-2 (cx4, cx5).
- **AADHA** · 3 Dec · baad-ki-baatein 6 · Kabiliyat: Kitaab ka apna figure film mein: kitaab padhte waqt figure ki tasveer (page ka crop) rakho; line figure ka naam le to kone/panel mein. — *BIE mein:* Film form ka figure panel (N5, #252); kitaab padhai figure ko sirf shabdon mein rakhti hai (crop nahi). — *Aage:* → 1.15 · Hissa 2: naya kadam (figure crop)
- **AADHA** · 3 Dec · baad-ki-baatein 6 · Kabiliyat: Hara sketch rang ('hare teer'). — *BIE mein:* studio_film mein 'green' shabd hai; kitaab ke rang-kunji (#383) se; alag se jaancha nahi. — *Aage:* → 0.6 · Jaanchna
- **KHULA** · 3 Dec · baad-ki-baatein 7 · Lakshya: Chapter 11 jaisa chapter 60-100 minute mein end to end, quality ghataye bina. — *BIE mein:* Abhi ek heading ~5 ghante (12.6). — *Aage:* → 3.5, 3.6 · Hissa 2: Charan 3
- **AADHA** · 3 Dec · baad-ki-baatein 7 · Idea: Teen lever: kaam code mein (saanche, chapter picture library, har galti se check, bina chalaye frames); sab ek saath (sutradhar); tez haath (kai machine: GitHub runners ya GPU). — *BIE mein:* film_look (#292), imtihaan, film_faults; MP4 do hisson mein (#385). Sutradhar aur kai machine nahi. — *Aage:* → 3.6, 4.1 · Hissa 2: 3.x
- **AADHA** · 4 Dec · baad-ki-baatein 7 · Idea: Gemini ke 3 sujhaav: review 90% code mein; AI review sirf apvaad par; poori heading ek JSON ~18 saanchon se ('51 minute se 2-3 minute'). — *BIE mein:* Review ke fixes code mein (imtihaan 107/110, #337); review band jobs (k6, k3); 18 saanche wala raasta nahi (film ek jaise hote). — *Aage:* → 3.3, 4.1, 2.2
- **BIE** · 4 Dec · baad-ki-baatein 7 · Faisla: Har heading ki ek lagatar film, ~77 tukde nahi. — *BIE mein:* B8 (#223), one film per heading.
- **AADHA** · 4 Dec · design-baatcheet 1 · Idea: Gemini: future-proof effect saanche physics (force, graph, circuit), chemistry (reaction, molecule), scientist stories. — *BIE mein:* Toolbox ke 12 block film mein (#359); force/circuit/rays ke film saanche nahi. — *Aage:* → 7.1, 7.2 · Charan 7
- **AADHA** · 4 Dec · design-baatcheet 1 · Idea: Almaari: pass hui cutaway, membrane, mechanism tags ke saath poori library mein reuse, bina naye AI kharche. — *BIE mein:* film_almaari.py (#288), job ki almaari (#207); D8 seema; kitaabon ke paar reuse nahi. — *Aage:* Hissa 2: A.1
- **NAHI** · 4 Dec · design-baatcheet 1 · Idea: Gemini: sutradhar aur token budget abhi se plan karo. — *BIE mein:* — — *Aage:* Hissa 2: 3.6
- **AADHA** · 4 Dec · design-baatcheet 1 · Idea: Chupchap SFT + DPO data logger: har approved script → faisla-patra, har rejected vs chosen fix .jsonl mein, apna model baad mein. — *BIE mein:* Data bank index aur collections (#457, #461); rejected vs chosen ka logger nahi; verdict record (9.2) baaki. — *Aage:* Hissa 2: 9.2, L.22
- **AADHA** · 4 Dec · design-baatcheet 1 · Idea: Saanche 18 nahi, lakhon: Lego jaise blocks + jodne wala engine; har approved scene ek saancha. — *BIE mein:* 133 parametric saanche (Nov); saancha-kit (Track 2) baaki. — *Aage:* → 2.2, 2.2 (L.27 ismein mila) · Hissa 2: 2.x
- **TAY** · 4 Dec · design-baatcheet 2 · Lakshya: 10-15 kitab mahina; ch 11 jaise 6-7 chapter roz; Class 11 Bio max 2 din / 70 ghante. — *BIE mein:* 13 Dec: sakht deadline nahi; paimana '2-3 kitab ek hafte ke Claude plan mein'.
- **TAY** · 4 Dec · design-baatcheet 2 · Faisla: Innovation Claude lead kare (Gemini nahi). — *BIE mein:* —
- **NAHI** · 4 Dec · design-baatcheet 3 · Kabiliyat: Khaka pehle, chitra baad mein: BIE sketch banaye (kahan kya, rang), image model us par paint kare, points pehle se pata. — *BIE mein:* Code mein sketch-first nahi; picture cards (#282) tasveer ke baad naksha banate hain. — *Aage:* → 1.16 · Naya kadam (chitra kaarkhana)
- **NAHI** · 4 Dec · design-baatcheet 3 · Kabiliyat: Open image model GPU par sketch ki lakeeron par (ControlNet tarah). — *BIE mein:* Paisa, licence: Navin ka faisla. — *Aage:* → 1.16, 9.1 (GPU paisa) · Navin
- **AADHA** · 4 Dec · design-baatcheet 3 · Prayog: 7-8 chapter script tak abhi chalao (data ke liye); physics/chemistry 1-2 chapter script tak. — *BIE mein:* Chapter 11 aur 12 ki scripts; physics/chemistry ki script nahi. — *Aage:* → 8.1, 7.1 · Charan 7
- **NAHI** · 4 Dec · design-baatcheet 3 · Kabiliyat: Kai machine: GitHub Actions runners voice/look/build ke liye; kiraye ka GPU SAM2/LaMa/voice/image ke liye; zyada VM ya plan dimaag ke liye. — *BIE mein:* Paisa: Navin. — *Aage:* Hissa 2: 3.6
- **AADHA** · 4 Dec · design-baatcheet 4 · Kabiliyat: 10th-pass review: code (kitaab ki har cheez script mein, har shabd class 9-10 ya samjhaya hua), AI student, asli bachche. — *BIE mein:* AI student aur blind reviewer (#301, #302); code layer (coverage + word list) baaki; asli bachche nahi (Navin ke paas nahi). — *Aage:* → 2.15, L.10, L.11 · Hissa 2: naya kadam
- **AADHA** · 4 Dec · design-baatcheet 5 · Kabiliyat: Chitra kaarkhana: vastu-kosh, code se sketch, layers mein paint, code checks, repair seedhi (rang code se → layer khisko → hissa dobara → poora dobara), almaari. — *BIE mein:* Vastu-kosh chhaya mein, aankh/eyes (#339-#374), almaari; sketch, layers, repair seedhi nahi. — *Aage:* → 1.16 · Naya kadam
- **BIE** · 4 Dec · design-baatcheet 5 · Kabiliyat: Chhaya: har line ke saath kism, duniya, cheezein, kriya aur uska shabd, kya badla, bachche ko kya dikhe; chapter ka vastu-kosh. — *BIE mein:* Stage tags, sawaal_suchi (#316-#328).
- **BIE** · 4 Dec · design-baatcheet 6 · Faisla: Vyakaran = dikhane ki vyakaran (18 kism ki line, golden 11.6.3a se). — *BIE mein:* scene-planner/vyakaran.md; sawaal-suchi mein aam roop.
- **TAY** · 4 Dec · design-baatcheet 6 · Idea: Jab tezi aa jaaye: bani kitaabein yahan review (verdict, 10th-pass, AI student); har khoj test/saancha/niyam. — *BIE mein:* Navin 20-21 Dec ne yahi dohraaya (pehle banao, phir saath review). — *Aage:* Hissa 2: 4.x
- **BIE** · 4 Dec · design-baatcheet 7 · Kabiliyat: Line ki kism teen sawaal: padhane ka kaam, idea ka aakaar, duniya ka scale. — *BIE mein:* sawaal_suchi.json (Padav 2).
- **AADHA** · 4 Dec · design-baatcheet 8 · Yojana: Design v2 ke 10 padav (0-9): galti-tests, script naap, 7-8 chapter data, bhasha aur saanche, chitra kaarkhana, engines aur compiler, dimaag aur sutradhar, test ki seedhi, tezi par quality. — *BIE mein:* Padav 0-3 aur 6 ka hissa hua (galti jaatiyan, review, chhaya, chhaya_film compiler); 4, 5, 7 ka bada hissa nahi; padav 8 ki seedhi aadhi. — *Aage:* → 1.16, 3.6, 7.1, 8.2 (21 Dec ke ek raaste mein) · Hissa 2
- **TAY** · 4 Dec · design-baatcheet 9 · Faisla: Asli bachchon ka test nahi (Navin ke paas nahi): Claude ka 10th-pass review, blind reviewer, AI student. — *BIE mein:* —
- **BIE** · 4 Dec · design-baatcheet 14 · Niyam: Galti = film ka toota vaada; 9 vaade (ek cheez ek pehchaan, ginti, sahi disha, sahi naam, bola wahi dikha, sach jaisa look, galatfahmi nahi, saaf banawat, poora padha). — *BIE mein:* film_faults.py promise checks; galti ki jaatiyan (#297).
- **AADHA** · 4 Dec · design-baatcheet 15 · Kabiliyat: Aage ki line kismein abhi likho saanche aur check ke saath: graph khud bane, force arrows, circuit mein current, lens/mirror mein ray, wave, bond toote-jude, nakshe par hawa/nadi, plates. — *BIE mein:* Toolbox mein wave, orbit, graph, timeline, map (#359); force, ray, circuit, bond film saanche nahi. — *Aage:* → 6.2, 7.1, 7.3 · Charan 7
- **AADHA** · 4 Dec · design-baatcheet 15 · Kabiliyat: Logon ki hilne-dulne ko mazboot: joint jo turbine ki tarah ghoome, frame-jump aur chehra naap, layers. — *BIE mein:* part_spin, film_tween jump + face check; joints/layers nahi. — *Aage:* → 7.4 (kankaal)
- **AADHA** · 4 Dec · design-baatcheet 15 · Kabiliyat: Tasveer alag bane hisson se jodna; scene code se bichhakar AI sirf rang de; SAM se edges. — *BIE mein:* SAM (eyes v5, routeS #204); baaki do nahi. — *Aage:* → 1.16 · Naya kadam
- **DEMO** · 1-2 Dec · kya-try-kiya · Demo: 11.6.3a ke 16 tareeke (Codex ka plan, 2D, pehli gold, dream film, 2.5D, kate sir, FILM frames, 3D log, poori 3D, Tareeka 1 aur 4, blend, golden). — *BIE mein:* Golden film bie/brain/namuna_film/11.6.3a/; jump check, film_build, crowd acts, film_watch BIE mein aaye.
- **TAY** · 2 Dec · kya-try-kiya · Faisla: Kahani ke liye Tareeka 1 (photo + FILM) aur Tareeka 4 (museum-model cutaway) hi sahi; 3D log aur poori 3D nahi. — *BIE mein:* scene-planner skill.
- **BIE** · 2 Dec · tools · Tool: Depth Anything V2 Small (2.5D camera), three.js scenes (film_3d), FILM in-between frames, YuNet chehra, SAM + LaMa parts, Kokoro voice, code ke sounds. — *BIE mein:* tools/film_depth.py, film_3d.py, film_tween.py, picture_parts.py, film_sound.py, studio_voice.py. 2.5D camera 2 Dec ko reject.
- **DEMO** · 12 Dec · khel-v2 · Demo: Thylakoid ki factory v2: har protein ek kirdaar, book ki exact NCERT line card par, pehle faisla phir duniya, madad ki seedhi, kyon sawaal, what-if (chhed), mirror round, aakhri challenge. — *BIE mein:* Navin: 'excellent'; BIE ka khel stage (#414-#435) isi par bana; kh6 PASS (11.8).
- **TAY** · 12 Dec · khel-v2 · Faisla: Pehle game, phir kitabein (BIE yahi game khud banaye). — *BIE mein:* Part 6 kadam 5 (#414, #415).
- **ROKA** · 20 Dec · Astra chat 1 · Prayog: Teen-tareeka daave jaanch: A code khud, B writer daave likhe, C alag AI reviewer. — *BIE mein:* B production se hata (#496); C ka mushkil test ruka; A kamzor (3/30).
- **AADHA** · 20 Dec · Astra chat 1 · Research: R1-R8 research dishayein (andar jao, mutation, ek model kai jagah, parallel worlds, movement ka kaaran, student scientist, self-challenge, tulnatmak padhai). — *BIE mein:* SEEKH research register; R1 demo, R2 prayog, R3 PS II prototype; baaki aadhe ya baaki. — *Aage:* → 2.11, 4.1, 2.2 (L.27 ismein mila), L.25, L.26, 2.4 (L.14 ismein mila), 2.1 (L.24 ismein mila), L.16 (R1–R8) · Hissa 2: L.x
- **BIE** · 20 Dec · Astra chat 2 · Galti: Vault review ki 8 kamiyan (CHECK null par pass, adhoori MANIFEST jaanch, versions mila dena, CSP hash, local ko remote maanna, rollback, adhoora setup). — *BIE mein:* #471, #473, #476, #479.
- **DEMO** · 20 Dec · Astra chat 2 · Galti: PS II demo ki galtiyan (NADPH mein 2 electron kam, counters jaldi, tutor ke purane jawab, pause par state alag, O₂ ginti). — *BIE mein:* Demo v2 mein theek.
- **DEMO** · 20 Dec · Astra chat 3 · Demo: Astra ka PSII_Tutor_Redox: PS II + tutor + Chemistry redox (P680⁺ kaise, paani ka oxidation). — *BIE mein:* Astra ka demo (BIE nahi); scratchpad gptchat/zip/01-Demos.
- **AADHA** · 20 Dec · Astra chat 3 · Khoj: fx10 script mein tutor ki neev pehle se: 243 teaching points, 267 recall references (sab apne point se mile), 61 prepares, 45 watch_out, 222 outside_book. — *BIE mein:* Script fields BIE mein; tutor nahi bana. — *Aage:* Hissa 2: 2.6
- **TAY** · 21 Dec · Astra chat 4 · Khoj: Placement alag session: 4.4M se 7M token (reject); heading ki alag file 33% kam par quality purana jeeta; memory slim copy mehngi (reject); game ki aankh 5/5. — *BIE mein:* SEEKH/STATUS mein (#501, #502, #508, #512, #515).
- **AADHA** · 21 Dec · Astra chat 4 · Idea: Placement BIE khud kare: Claude sirf bataye kahan se kahan; arrow, naam, zoom code tay kare. — *BIE mein:* jagah.py placement engine (#412); tasveer ke naksha abhi AI ki madad se. — *Aage:* Hissa 2: 3.2
- **TAY** · 21 Dec · Astra chat 4 · Idea (Navin): Har content par alag jaanch karne se achha: pehle banne do, phir saara content (script, form, film, game, notes) ek saath review; galtiyan jaani-pehchani hone par code mein. — *BIE mein:* Navin ki disha (21 Dec); system (ek heading ke saare outputs saath) nahi bana. — *Aage:* Naya kadam: heading review page
- **NAHI** · 21 Dec · Astra chat 5 · Kabiliyat: Tutor ke teen level: L1 bani hui baat/scene dobara (0 token), L2 gyaan + ganit se (0 token jahan code kaafi), L3 naya sawaal AI se. — *BIE mein:* — — *Aage:* Hissa 2: 2.6
- **NAHI** · 21 Dec · Astra chat 5 · Khoj: k18 + b2 ki 74 film lines teaching point ID se 74/74 judi (0 token, 75 ms); kh6 game ki 195 lines mein 0 seedhi judi: game ko concept ID chahiye. — *BIE mein:* Astra ka prayog; BIE mein film/game line → teaching point ID ka jod nahi. — *Aage:* → L.18 · Naya kadam: concept ID
- **DEMO** · 21 Dec · Astra chat 5 · Demo: Astra ka BIE_pH_Tutor: b2 S7 line 25-27 (pH 5 vs 8 = 1000 guna) Biology + Chemistry + Maths, bachcha pH badle. — *BIE mein:* Astra ka demo.
- **KHULA** · 21 Dec · Astra chat 5 · Idea (Navin): R1-R8 'mera bhi favourite' par BIE ka kaam, samay aur AI kharcha badhaye bina, maujooda workflow se. — *BIE mein:* Astra ki reuse table (har R ke liye kya reuse); BIE mein kaam nahi. — *Aage:* → 2.11, 2.2 (L.27 ismein mila), L.26, 2.4 (L.14 ismein mila), 2.1 (L.24 ismein mila), 3.5 · Hissa 2: L.x
- **DEMO** · 21 Dec · Astra chat 6 · Kabiliyat: Anokha doubt kaise sambhale: sawaal samjha? → bani baat → ganit/simulation → AI + bharosemand gyaan → jaancha → baad mein reuse. — *BIE mein:* Astra ka bie-doubt-path demo. — *Aage:* Hissa 2: 2.6
- **TAY** · 21 Dec · Astra chat 6 · Idea (Navin): Kai vishay ka context: Biology hi nahi, physics, chemistry, maths, economics, history; har subject ke liye wahi seedhi. — *BIE mein:* Charan 7.
- **BIE** · 21 Dec · Astra chat 7 · Khoj: Subject family ka kaam BIE mein pehle se: 15 subject group, 42 visual capability, 87 tool register; 12 tool film mein. — *BIE mein:* bie/toolbox, film_bridge (#359).
- **NAHI** · 21 Dec · Astra chat 7 · Galti: Graph chunne ki galti: 'metal wire ka resistance aur temperature' par photosynthesis ka temperature graph; demand-price aur velocity-time par koi graph nahi. — *BIE mein:* graph_data.find 'temperature' shabd par Biology curve deta hai (22 Dec code mein dekha). Astra ka sudhaar (point4.patch) BIE mein nahi laga. — *Aage:* → 5.8 · Naya kadam: graph chunna
- **AADHA** · 21 Dec · Astra chat 7 · Khoj: Explanation Library (24 Oct, Task 045d): matlab, rozmarra udaharan, misaal, why chain, approved explanation, doosri kitaab mein reuse. — *BIE mein:* bie/brain/explanations.py, rulebook/explanations.json (Money ke 11); naye VM writer aur tutor se jod nahi. — *Aage:* Hissa 2: 5.4
- **NAHI** · 21 Dec · Astra chat 7 · Idea: 38 kai-chapter ideas (jaise Redox: photosynthesis, respiration, oxidation, electrochemistry ek electron-transfer model se). — *BIE mein:* SAB.md mein likha; model nahi bana. — *Aage:* → 2.2 (L.27 ismein mila), 2.2 · Hissa 2: 2.x (saancha-kit)
- **AADHA** · 21 Dec · Astra chat 8 · Idea (Navin): Scientific jaanch ki library (NumPy/SciPy jaisi) jo scientifically, logically, mathematically jaanche; geography, economics, history par bhi. — *BIE mein:* BIE mein ank, hisaab, rasayan (OPSIN), molecule_hisaab (RDKit), gyaan, sach, taaza, naam, jeev. SymPy toolbox-core mein pinned par jaanch mein istemal nahi; Pint, Z3, GeoPandas nahi. — *Aage:* → 6.7, 4.2 · Naya kadam: jaanch library
- **DEMO** · 21 Dec · Astra chat 8 · Demo: Astra ka BIE-Prayog: gaadi ki gati (SciPy vs formula, 1,936 milaan), slope paanch vishayon mein, 15 daave (7 sahi, 6 galat pakde, 2 baaki), graph chunne ka sudhaar. — *BIE mein:* Astra ka research package (point4.patch, lab/verify.py); BIE mein nahi laga. — *Aage:* Naya kadam: graph chunna
- **TAY** · 21 Dec · Astra chat 8 · Lakshya (Navin): Best content, sabse tez aur sasta; baad mein kai VM aur kai AI plan; kamaai Koncepto se kharcha nikaalegi. — *BIE mein:* Vision.
- **TAY** · 21 Dec · Astra chat 8 · Faisla: Explanation library (Oct) writer ke padhane ke liye bani thi, live tutor se iska seedha jod nahi (Navin ki sudhaar). — *BIE mein:* —
- **AADHA** · 21 Dec · Astra chat 9 · Kabiliyat: Saat tarah ki jaanch: ganit, vigyan, tathya, concept, itihaas, aankde (data, base year), shiksha (S-17). — *BIE mein:* Ganit, vigyan ka hissa, S-17 sach.py; tathya/itihaas/aankde nahi. — *Aage:* → 6.7, 4.3 · Naya kadam: jaanch library
- **NAHI** · 21 Dec · Astra chat 9 · Research: SciFact, SciFact-Open, FActScore (daave sources se jaanchna). — *BIE mein:* Sirf naam aaya. — *Aage:* Hissa 2: 6.4
- **AADHA** · 21 Dec · Astra chat 9 · Kabiliyat: Ek jaancha hua gyaan-bhandaar: har fact ka kya/kahan/kyon/kaise/shartein/saboot/galatfahmi/rishte; fact badle to jude outputs dobara jaancho. — *BIE mein:* gyaan.py daave; dependency (kaunse outputs) nahi. — *Aage:* Hissa 2: 4.3
- **DEMO** · 22 Dec · Navin (is chat) · Demo: Astra/ChatGPT ki Living Book V2/V3 (why-how chain ke saath); Navin ChatGPT se badlaav karwa rahe. — *BIE mein:* Bahar ka demo; Chapter 12 ka material aur BIE export diya (22 Dec).
- **NAHI** · 4 Dec · register.md ankahi 1 · Zaroorat: Tasveer ka budget: ek kitaab ~66,000 line, ~20,000 tasveer, ek lane par ~330 ghante; plan ki image seema pata nahi. — *BIE mein:* Image seema naapi nahi. — *Aage:* Hissa 2: A.1
- **AADHA** · 4 Dec · register.md ankahi 2 · Zaroorat: Awaaz ka budget aur uchharan-kosh: ~90 ghante narration ek kitaab; H⁺, NADPH ek hi tarah; Navin ki awaaz. — *BIE mein:* bie/brain/uchharan.py, bolna.py (uchharan); kitaab bhar ka kosh aur samay naap nahi. — *Aage:* Hissa 2: A.2
- **NAHI** · 4 Dec · register.md ankahi 3 · Zaroorat: Har stage ka samay budget har line par (~17 s machine time ek line, 8 lane). — *BIE mein:* Stage samay naapa jaata hai (#284), budget nahi. — *Aage:* Hissa 2: 3.5
- **AADHA** · 4 Dec · register.md ankahi 4 · Zaroorat: Sirf badla hua dobara bane (tasveer, awaaz, layers, tukde ka content cache). — *BIE mein:* form_again (#392), tasveer reuse; awaaz ka content cache nahi. — *Aage:* Hissa 2: A.3
- **AADHA** · 4 Dec · register.md ankahi 5 · Zaroorat: Har badlaav par golden regression tez aur khud (golden aur film A ke frames pehle/baad). — *BIE mein:* tests/fixtures/passed_outputs + floors (k18, b2, golden) PR par; frame tulna khud nahi. — *Aage:* Hissa 2: A.5
- **AADHA** · 4 Dec · register.md ankahi 6 · Zaroorat: Har chapter ki science niyam-pustika (dishayein, jagah, ginti) code se jaanch. — *BIE mein:* sach.py niyam, molecule_hisaab, hisaab; har chapter ki pustika nahi. — *Aage:* Hissa 2: 4.3
- **NAHI** · 4 Dec · register.md ankahi 7 · Zaroorat: 10-15 kitab mahina par Navin ka review bojh (~1,000 ghante film): sampling se review. — *BIE mein:* — — *Aage:* Hissa 2: A.4
- **NAHI** · 4 Dec · register.md ankahi 8 · Zaroorat: Har vishay ka golden pehle (niyam GF): physics, chemistry, maths ki golden film nahi. — *BIE mein:* Sirf Biology golden. — *Aage:* → 7.1, 7.2, 7.3, 7.4 · Charan 7
- **AADHA** · 4 Dec · register.md ankahi 9 · Zaroorat: Bhasha badle to film dobara samay aur jagah (text aur awaaz ki lambai). — *BIE mein:* Autodub (#184) awaaz badalta hai; layout har bhasha ke liye nahi. — *Aage:* Hissa 2: 2.7
- **BIE** · 4 Dec · register.md ankahi 10 · Zaroorat: Phone par padhna: chhote se chhota text, contrast. — *BIE mein:* Har screen size naap aur farsh (#349), tall phone film (#350), contrast check (#452).
- **NAHI** · 4 Dec · register.md ankahi 11 · Zaroorat: 20 minute heading ki offline HTML ka size. — *BIE mein:* Naapa nahi. — *Aage:* Hissa 2: A.6
- **NAHI** · 4 Dec · register.md ankahi 12 · Zaroorat: Library ka storage (tasveer, layers, awaaz, films kai kitaabon ke). — *BIE mein:* Paisa: Navin. — *Aage:* Hissa 2: A.6
- **NAHI** · 4 Dec · register.md ankahi 13 · Zaroorat: Model badle (Codex/Claude version) to entry test dobara. — *BIE mein:* — — *Aage:* Hissa 2: A.5
- **AADHA** · 4 Dec · register.md ankahi 14 · Zaroorat: Har nayi library aur model ka licence record. — *BIE mein:* licence_policy (toolbox), CLAUDE.md niyam; sabka ek record nahi (Hissa C mein ban raha). — *Aage:* → 6.3 (register ka Libraries tab) · Hissa C
- **AADHA** · 4 Dec · register.md ankahi 15 · Zaroorat: Script writer ka token kharcha (628 M ek chapter). — *BIE mein:* Naya-session writer 56-57% kam (#513, #520, #522); lean writer test (#519). — *Aage:* Hissa 2: 3.1
- **AADHA** · 4 Dec · register.md ankahi 16 · Zaroorat: Notes aur game ka ek hi aadhaar (vastu-kosh, chhaya, faisla-patra). — *BIE mein:* Khel film ke naksha/records se (#420); notes film se (#283); chhaya se seedha nahi. — *Aage:* → 2.2 (L.27 ismein mila), 2.4, 2.5 · Hissa 2: 2.x
- **NAHI** · 4 Dec · register.md ankahi 17 · Zaroorat: Navin ke liye ek progress page tablet par (har kitaab/heading kahan). — *BIE mein:* — — *Aage:* Hissa 2: A.4
- **NAHI** · 4 Dec · register.md vaada 1 · Check: Har cheez ki jagah, rang aur size ka line-wise bahi-khata (ek cheez ek pehchaan). — *BIE mein:* film_faults mein copies_left, carrier_snaps hain; bahi-khata nahi. — *Aage:* Hissa 2: 4.1
- **AADHA** · 4 Dec · register.md vaada 2 · Check: Boli gayi ginti vs dikhayi ginti; ginti board. — *BIE mein:* Ginti card (#452, #536); boli vs dikhi ka check aadha. — *Aage:* Hissa 2: 1.3
- **AADHA** · 4 Dec · register.md vaada 3 · Check: Deewar aur darwaze (gates) vishay ki kit mein; spin bahav se; kaaran pehle, asar baad. — *BIE mein:* askew_spins; sach.py ke niyam (raasta, PQ, FNR); kit mein deewar-darwaze ka table nahi. — *Aage:* Hissa 2: 4.2
- **AADHA** · 4 Dec · register.md vaada 4 · Check: Padhne ka samay; jagah ke shabd chalti cheez par kabhi nahi. — *BIE mein:* place_on_movers, hidden_long; padhne ka samay check nahi. — *Aage:* → 4.5
- **NAHI** · 4 Dec · register.md vaada 5 · Check: Bola gaya baayen/daayen/upar/rang screen se mile. — *BIE mein:* 22 Dec code mein aisa check nahi mila. — *Aage:* → 4.4 · Naya kadam
- **AADHA** · 4 Dec · register.md vaada 6 · Check: Kit ki hisson ki ginti table (asli part counts); India naksha sirf manzoor aadhaar se. — *BIE mein:* India map toolbox mein; part-count table nahi. — *Aage:* → 4.5, 7.3 · Charan 7
- **AADHA** · 4 Dec · register.md vaada 7 · Check: Har vishay ki galatfahmi suchi jise koi teer ya chaal na banaye. — *BIE mein:* galatfahmi.json + sach.py (S-17) script par; film ki chaal par nahi. — *Aage:* → 4.7
- **AADHA** · 4 Dec · register.md vaada 8 · Check: Number aur symbol padhne ki table; uchharan suchi. — *BIE mein:* uchharan.py; reading guards (#386-#446). — *Aage:* → A.2, L.2
- **AADHA** · 4 Dec · register.md vaada 9 · Check: Niyam-takraav test golden par (koi niyam golden ko wapas na bheje). — *BIE mein:* Script ke liye KahaniPehle test (namuna); film ke liye floors; aam takraav test nahi. — *Aage:* → 4.7
- **TAY** · 4 Dec · register.md CONFLICT · Faisla: S-6 (writer = sikhaya chat ki locked copy) vs naye chhote session. — *BIE mein:* 19-21 Dec blind tests ke baad naya-session writer production mein (#511, #522).
- **KHULA** · 4 Dec · register.md CONFLICT · Faisla: D8 (har tasveer apni script ke liye) vs headings/kitaabon ke paar reuse. — *BIE mein:* Ek film ke andar reuse allowed; paar reuse par card nahi hua. — *Aage:* → 9.1 · Navin ka faisla
- **TAY** · 4 Dec · register.md CONFLICT · Niyam: E3: carrier chhodkar dikhti yatra se wapas jaaye, kabhi jhatke se ghar nahi. — *BIE mein:* carrier_snaps check.
- **KHULA** · 4 Dec · register.md OPEN · Faisla: F-0d: filmein Navin ki apni awaaz mein (achhi lagti hui); word times kisi bhi voice engine se. — *BIE mein:* Clone voice CPU par naapa (#182), IndicF5 test (#254); film abhi Kokoro female. — *Aage:* → 9.1, 2.3 · Navin
- **KHULA** · 4 Dec · register.md OPEN · Faisla: W5: itihaas ke asli logon ke asli chehre; tab tak bana hua chehra + naam card. — *BIE mein:* — — *Aage:* → 9.1, 7.4 · Navin
- **TAY** · 4 Dec · register.md NAHI list · Niyam: Kabhi nahi: flat puppets, cartoon models, 3D figurines, photo mein 3D log, poori 3D kahani, photo par ghoomte sir. — *BIE mein:* Scene planner skill.
- **AADHA** · 3 Nov · AGREEMENT 2.2 · Vaada: Parametric saanche (rang, label, size, content, state, pose); pehle badlo aur reuse; nayi cheez naya saancha, test, licence saaf. — *BIE mein:* 133 saanche (Nov, Money); studio film mein saancha-kit (Track 2) baaki. — *Aage:* → 2.2, 2.2 (L.27 ismein mila) · Hissa 2: 2.x
- **AADHA** · 3 Nov · AGREEMENT 2.3 · Vaada: Teen parat: sab vishayon ka engine, subject kits, har video ka scene-plan bhasha mein, code jaanche. — *BIE mein:* Film form + chhaya_film compiler + toolbox kits; plan bhasha (faisla-patra) nahi bani. — *Aage:* → 2.2, 6.2, 7.4
- **AADHA** · 3 Nov · AGREEMENT 2.5 · Vaada: Awaaz: Navin ka clone (Chatterbox Multilingual) beech mein; poori kitaab ke liye GPU zaroorat par; budget Navin. — *BIE mein:* Chatterbox conversion (#185), VM dub stage; film Kokoro par. — *Aage:* → 9.1, 2.3 · Navin
- **AADHA** · 3 Nov · AGREEMENT 2.6 · Vaada: Video, game, notes ek aadhaar; video ki kahani game ka level, sawaal notes ke page. — *BIE mein:* Khel film se (#420), notes film se (#283). — *Aage:* → 2.2 (L.27 ismein mila), 2.4, 2.5
- **AADHA** · 3 Nov · AGREEMENT 2.7 · Vaada: Har vishay ki ek 'padhane ki kitaab' (book map, 1-2 chapter scene plan, saanche frequency se, game plan, notes saancha, process file); anjaan kitaab par naap. — *BIE mein:* Biology ke liye skills + golden; doosre vishay nahi. — *Aage:* → 7.4 · Charan 7
- **KHULA** · 4 Nov · AGREEMENT 8 · Vaada: India naksha sirf Survey of India seema par, licence jaancha; tab tak 'भारत' label. — *BIE mein:* India map toolbox mein; seema source Navin se. — *Aage:* Hissa 2: 7.3
- **AADHA** · Oct · VISION · Vaada: Asset layer: khule source (Wikimedia) source, author, licence ke saath, khud credits; text tasveer mein kabhi nahi. — *BIE mein:* Need-based fetch (#114), licence gate (#72); credits ka aam page nahi. — *Aage:* → 6.3, A.7
- **AADHA** · Oct · VISION · Vaada: Chhe bhashayein (English, Hindi, Hinglish, Tamil, Marathi, Spanish), anuvaad nahi, dhaalna. — *BIE mein:* Autodub: Tamil, Telugu, Malayalam, Marathi, English (#184); Spanish nahi. — *Aage:* Hissa 2: 2.7
- **AADHA** · Oct · VISION · Vaada: Poora package har chapter: notes, concept maps, MCQ aur subjective sawaal, revision games, AI tutor. — *BIE mein:* Notes, khel bane; concept map notes code mein; subjective sawaal aur tutor nahi. — *Aage:* Hissa 2: 2.6, 2.8
- **AADHA** · Oct · VISION · Vaada: Checkpoint aur resume; har page ka kharcha dashboard par. — *BIE mein:* Resume (#51, #281); kharcha dashboard nahi. — *Aage:* Hissa 2: 3.5
- **AADHA** · Oct · VISUAL_LEVELS · Niyam: Har shot ka level; kitaab ka lakshya 90-99% L3+; raftaar: micro-bio 3-5 s par drishya badle, physics 10-20 s. — *BIE mein:* level_profiles.json; studio film mein raftaar check nahi. — *Aage:* → 4.6
- **AADHA** · 18 Nov · STUDIO_METHOD · Niyam: ASR se awaaz script se milao; number aur tareekh source se; licence CC0/PD/CC BY/MIT/Apache/OFL; asli log, logo, emblem nahi. — *BIE mein:* Whisper intelligibility (uchharan.py, studio_voice); licence gate; har film par ASR milaan nahi. — *Aage:* → 4.6, 6.3
- **ROKA** · Sep-Oct · memory (Oct) · Vision: BIE kitaab PDF se Remotion video code banaye (multi-stage orchestration). — *BIE mein:* 18 Nov se film HTML page (studio_player); Remotion raasta Money (Oct) tak; compiler purana.
- **KHULA** · Oct · memory (Oct) · Vision: Class 1-12, UGC, GATE, UPSC, SSC, PCS, engineering, medical, skill, PG tak course library. — *BIE mein:* Abhi Class 11 Biology (aur Chemistry Ch 12 PYQ). — *Aage:* → 8.4 · Charan 7-8
- **AADHA** · Oct · memory (Oct) · Vision: BIE apni asset library khud banaye (narrative, visuals, game elements) jo har kitaab se behtar ho. — *BIE mein:* Almaari, toolbox, explanations, aatma; library ka badhna naapa nahi. — *Aage:* → A.7, 6.3
- **AADHA** · Oct · memory (Oct) · Vision: Asset library Wikimedia aur khule sources se pehle bhari (characters, objects, diagrams, graphs), zaroorat par laao aur morph karo. — *BIE mein:* Need-based fetch (#114); 18 Nov: photoreal sirf AI se, Wikimedia nahi. — *Aage:* → 6.3
- **NAHI** · Oct · memory (Oct) · Vision: Do version: public tool sabke liye, aur Navin ka powerful version (4-5 kitab roz). — *BIE mein:* Sirf Navin ka raasta. — *Aage:* → 8.3 · Baad mein
- **NAHI** · Oct · memory (Oct) · Vision: Family subscription app (umr 5-40), device ke hisaab se daam. — *BIE mein:* Koncepto ka kaam. — *Aage:* → 8.3 · Koncepto
- **TAY** · Oct · memory (Oct) · Vision: BIE ek orchestration layer: LLM ko 'best teacher' banata hai bina user prompt ke. — *BIE mein:* CLAUDE.md 'teaching operating system'.
- **AADHA** · Oct · memory (Oct) · Vision: Kahani jaisi padhai (Physics Wallah ki Class 10 anime series jaisi). — *BIE mein:* Mitchell ki kahani (golden), Tareeka 1/4; anime nahi. — *Aage:* → 7.4 (kahani duniya)
- **ROKA** · Oct · memory (Oct) · Lakshya: Dhanteras (Nov) tak ~10,000 page content. — *BIE mein:* Nahi hua; lakshya badla.
- **BIE** · Oct · memory (Oct) · Faisla: Model ka blind test teeno providers (Claude, GPT, Gemini) par; keys GitHub secrets mein. — *BIE mein:* Task 038 blind test harness (#37); 21 Oct se Anthropic key band.
- **AADHA** · Oct · memory (Oct) · Faisla: Reviewer free Gemini key se (24-25 Oct). — *BIE mein:* Baad mein Codex checker (#84), phir VM Claude; Gemini sirf cost guard se. — *Aage:* Badla: reviewer pehle Codex (#84), phir VM Claude; Gemini sirf cost guard se
- **BIE** · Oct · memory (Oct) · Niyam: Quality ki seedhi: source line by line (tasveer, table, chart, equation, symbol), prerequisite pehle, teacher jaisa bahav, length content se. — *BIE mein:* S-1, S-2, B1, padhai pehle (#217).
- **TAY** · Oct · memory (Oct) · Niyam: Benchmark: NotebookLM jaise video se kai guna behtar. — *BIE mein:* —
- **KHULA** · Oct · memory (Oct) · Yojana: 1 Jan 2027 tak lagatar BIE par; phir 10 UGC NET vishayon ki poori kitaabein cloud machine par. — *BIE mein:* Abhi Class 11 Bio par. — *Aage:* → 8.1, 8.4 · Charan 8
- **AADHA** · Oct · memory (Oct) · Niyam: Visual bar: anatomy-level, high-res cinematic motion graphics jo andar tak zoom kare aur process dikhaye; har vishay ka apna tareeka. — *BIE mein:* Golden film (structural cutaway); andar jao demo; har vishay ka tareeka nahi. — *Aage:* → 2.3, 7.1, 7.4 · Charan 7
- **TAY** · Oct · memory (Oct) · Niyam: Claude ka kaam BIE banana; content sirf BIE se; haath ka namuna 'BIE output nahi' label ke saath. — *BIE mein:* CLAUDE.md.
- **AADHA** · Oct · memory (Oct) · Niyam: Pass output store ho, banane ka niyam/process lock ho (precise workflow AI). — *BIE mein:* passed_outputs fixtures, NIYAM, skills; poora process record nahi. — *Aage:* Hissa 2: 9.2
- **AADHA** · Oct · memory (Oct) · Vision: Har kitaab ke output: interactive cinematic videos, khelne wale games, sawaal-adharit infographic notes slides mein. — *BIE mein:* Film, khel, notes bane; infographic slides wale notes nahi. — *Aage:* → 2.3, 2.4, 2.5 (2.12 ismein mila)
- **AADHA** · Oct · memory (Oct) · Niyam: Games: 'padhai hi game' (tectonic plates jod kar convergent boundary dekho; itihaas ki timeline par galat chunav timeline toode); card/quiz wale nahi. — *BIE mein:* Biology khel mechanisms (#414-#435); geography/itihaas ke khel nahi. — *Aage:* → 7.4, 2.4 · Charan 7
- **AADHA** · Oct · memory (Oct) · Niyam: Teacher ki tarah sawaal kar kar samjhna (kya, kahan, kaise, kab, kyon); ganit har vishay mein visual se jodna. — *BIE mein:* Samajh stage, why_chain (understanding.py); ganit ka aam visual jod nahi. — *Aage:* Hissa 2: 2.10
- **KHULA** · Oct · memory (Oct) · Lakshya: Kharcha ₹50-300 ek kitaab (~₹1 page); scale ~500 kitaab (~2.5 lakh page). — *BIE mein:* Naapa nahi (abhi plan ke tokens mein naap). — *Aage:* Hissa 2: 3.5
- **TAY** · Oct · memory (Oct) · Faisla: Sasta model nahi: sabse efficient jo poori quality rakhe. — *BIE mein:* —
- **TAY** · Oct · memory (Oct) · Faisla: BIE ko poore system ki tarah parkho (kitaab andar, video + game + notes bahar ek run mein). — *BIE mein:* Tarazu; 12.6 end to end (21 Dec).
- **AADHA** · Oct · memory (Oct) · Faisla: Pehle bhaari tareeka (pehle chapters par samajh lock), phir halka 'universal prompter'. — *BIE mein:* Lean writer test (#519); production abhi naya-session writer. — *Aage:* Hissa 2: 3.1
- **AADHA** · Oct · memory (Oct) · Faisla: Har section ke code ko 5-point star par dobara banao (teaching, narration, video, game, notes), one-button package, ChatGPT Pro jaldi. — *BIE mein:* Brain sections; one button nahi. — *Aage:* Hissa 2: 3.6
- **BIE** · Oct · memory (Oct) · Faisla: Sign in with ChatGPT; Hostinger KVM 2 VPS. — *BIE mein:* VM (#46).
- **TAY** · Oct · memory (Oct) · Niyam: Seekh → BIE (khadi manzoori). — *BIE mein:* CLAUDE.md; SEEKH_LOG.
- **BIE** · 24 Oct · memory (Oct) · Niyam: BIE kitaab aur bachche ke beech teacher; har line kholo; star kitaab ke text se. — *BIE mein:* Task 045d (#60), soul.py.
- **ROKA** · 24 Oct · memory (Oct) · Benchmark: Epithelial Tissue 3D video (dr.animationbiology) dikhane ka benchmark; teacher videos sirf samjhane ke liye. — *BIE mein:* Baad mein Money v2 demo, phir Campbell Ch 17, phir golden 11.6.3a.
- **ROKA** · 24 Oct · memory (Oct) · Faisla: Video route A (code 3D, three.js) + route C (3D model ek baar, code se animate). — *BIE mein:* HTML film + AI tasveer + code se hilna (Route 2, 29 Oct).
- **TAY** · 25 Oct · memory (Oct) · Faisla: Kitaab ke content mein copyright dikkat nahi (teacher ki tarah padhana); narration 'book says' kabhi nahi. — *BIE mein:* B2/B9 niyam; 13 Dec: kitaab ka naam kabhi nahi.
- **NAHI** · 25 Oct · memory (Oct) · Lakshya: ~1 lakh SVG asset library (biology, chemistry, geography, history, physics, maths, economics, polity, medical, engineering). — *BIE mein:* Toolbox 74 icons, saanche; SVG library nahi. — *Aage:* → 6.3, A.7 · Saancha-kit
- **AADHA** · 26 Oct · memory (Oct) · Niyam: 90-99% video L3+ (L1-L5 seedhi); BIE L5a tak sakshat. — *BIE mein:* visual_levels.json; studio film mein level naap nahi. — *Aage:* → 4.6
- **AADHA** · 26 Oct · memory (Oct) · Faisla: Teeno raaste ek shot par: pure code, AI tasveer + code, khula AI video model BIE chalaye. — *BIE mein:* Route 2 chuna; AI video 29 Nov se band (F-0e). — *Aage:* Badla: Route 2 chuna (26 Oct); AI video 29 Nov se band (F-0e)
- **AADHA** · 26 Oct · memory (Oct) · Yojana: ~1000 YouTube education video links se BIE ko code, assets, niyam. — *BIE mein:* Economy ke ~69 video card (E1-E69); batch 5 baaki; Biology teacher videos (4). — *Aage:* → P.1 · Task #74-76
- **BIE** · 27 Oct · memory (Oct) · Niyam: Economy: default 2D build-up canvas + L3; kahani wale hisse L3 duniya; har concept pehle rozmarra ki sthiti mein. — *BIE mein:* Economy saanche, niyam (#138-#146).
- **AADHA** · 28 Oct · memory (Oct) · Vision: BIE khud video code aur naye saanche bana le, Claude Code ke bina. — *BIE mein:* BIE ka AI saanche/blocks likhta tha (P1 C); studio film mein naye saanche khud nahi. — *Aage:* → 2.9, 2.2 · Saancha-kit
- **BIE** · 29 Oct · memory (Oct) · Faisla: Money v1 ke saare udaharan lock; Route 2; licence haan (India Code, SRTM15+, BodyParts3D, Hipparcos, India seema). — *BIE mein:* #99, #107.
- **TAY** · 30 Oct · memory (Oct) · Faisla: Learning track (reference video se demo) aur fast track (section dar section one button). — *BIE mein:* CLAUDE.md.
- **AADHA** · 30 Oct · memory (Oct) · Faisla: Narration: Navin ki awaaz ka clone + pasand ke narrator ka andaaz; sabse neeche pitch. — *BIE mein:* Clone tests (#160, #182); film Kokoro female (23 Nov faisla). — *Aage:* → 9.1, 2.3 · Navin (awaaz)
- **BIE** · 1 Nov · memory (Nov) · Niyam: Duniya kahani ke apne saamaan se; process visually (UPI = phone QR scan). — *BIE mein:* D2 saanche (#115-#121).
- **AADHA** · 3 Nov · memory (Nov) · Faisla: Saanche: badle aur dobara use hone wale (rang, label), library ki cheez bina badle chipkana nahi. — *BIE mein:* 133 parametric saanche (Money); studio film mein saancha-kit baaki. — *Aage:* → 2.2 · Saancha-kit
- **ROKA** · 3 Nov · memory (Nov) · Yojana: 22 Nov tak BIE taiyaar (phase 1-4), '100% zero error'. — *BIE mein:* Nahi hua; 21 Nov se naya kram.
- **AADHA** · 3 Nov · memory (Nov) · Vision: Ek 'teaching book' har vishay: book map, scene plans, saanche ranked, game plan, notes, process file + 1-2 gold video. — *BIE mein:* Biology ke liye skills, golden, NIYAM; doosre vishay nahi. — *Aage:* → 7.4 · Charan 7
- **KHULA** · 4 Nov · memory (Nov) · Faisla: India naksha Survey of India seema par. — *BIE mein:* Source abhi nahi. — *Aage:* Hissa 2: 7.3
- **AADHA** · 4 Nov · memory (Nov) · Vision: Reference videos se har section mazboot (padhana, dikhana, jodna); har vishay ka master. — *BIE mein:* Economy aur Biology se; baaki vishay nahi. — *Aage:* → 7.4, P.1 · Charan 7
- **NAHI** · 4 Nov · memory (Nov) · Vision: One-button software (Windows aur Android app) Claude subscription ke saath. — *BIE mein:* VM jobs Claude haath se lagata hai. — *Aage:* Hissa 2: 3.6
- **KHULA** · 4 Nov · memory (Nov) · Lakshya: ~10,000 sahi, engaging video ₹1-2 lakh mein. — *BIE mein:* — — *Aage:* → 3.5, 8.1 (21 Dec ka lakshya (≤50% hafta, ≤72 ghante) ne jagah li; naap 3.5)
- **TAY** · 5 Nov · memory (Nov) · Niyam: Scene plan v2 demo ki soch se; duniya aur process zaroorat jitne (80% tak). — *BIE mein:* —
- **AADHA** · 5 Nov · memory (Nov) · Yojana: Har vishay ki kitaab poori (har chapter ki samajh, scene plan, saanche, game code, notes) taaki BIE us vishay ke liye taiyaar. — *BIE mein:* Sloman economics (pilot 3 chapter, ruka 18 Nov); Biology chal raha. — *Aage:* → 7.4 · Charan 7
- **NAHI** · 5 Nov · memory (Nov) · Yojana: ChatGPT ke ~1987 chemistry models (1200 page kitaab) polish karke BIE mein. — *BIE mein:* Kabhi nahi liya gaya. — *Aage:* → 7.2 · Chemistry ke saath
- **AADHA** · 5 Nov · memory (Nov) · Vision: Compiler/engine top-notch latest tech se, samay aur kharcha bahut ghate. — *BIE mein:* chhaya_film compiler (#330), frame MP4 (#381). — *Aage:* → 3.4, 3.6
- **TAY** · 11 Nov · memory (Nov) · Niyam: Biology: photorealistic, organic, documentary jaisa; low-poly 3D plastic nahi; bahar ke 3D (Sketchfab, NIH 3D, PDB) theek. — *BIE mein:* Structural cutaway (golden); PDB beads 28 Nov reject.
- **TAY** · 18 Nov · memory (Nov) · Benchmark: Campbell Ch 17 package (video, game, Living Book) golden benchmark. — *BIE mein:* Notes ka paimana bhi yahi (3 Dec).
- **ROKA** · 18 Nov · memory (Nov) · Faisla: Sloman economics ka kaam ruka, Navin ki haan tak. — *BIE mein:* —
- **TAY** · 18 Nov · memory (Nov) · Niyam: Video, game, notes apne-apne medium ke liye; video pehle; notes video ke elements se, notes ki narration video mein nahi. — *BIE mein:* STUDIO_METHOD.
- **AADHA** · 18 Nov · memory (Nov) · Niyam: Living Book: 'bolti kitaab' — tasveerein narration ke saath bolein, 'Poora lesson suniye' khud chale, photoreal, 3D, chehre (Teacher, Asha, Dev). — *BIE mein:* Monsoon demo (Claude); BIE ke notes page mein nahi (3 Dec naap). — *Aage:* → 2.5 (2.12 ismein mila) · Naya kadam: Living Book page
- **AADHA** · 18 Nov · memory (Nov) · Niyam: Chapter ko sawaalon mein baanto (Ch 17 jaisa); BIE sawaal-suchi likhe, Navin manzoor kare videos se pehle. — *BIE mein:* Course studio din 1 (#166, #168); ab heading-wise. — *Aage:* Badla: ab heading-wise samajh + naksha (21 Nov se)
- **AADHA** · 18 Nov · memory (Nov) · Niyam: Har vishay ke apne game mechanics; har chapter sawaal ka khel; har vishay mein ek frame, rang vishay ke. — *BIE mein:* Biology khel; baaki nahi. — *Aage:* → 7.4, 2.4 · Charan 7
- **BIE** · 18 Nov · memory (Nov) · Faisla: Sab VM par Codex se; Codex ko band folder mein files aur commands (manzoori). — *BIE mein:* VM studio stage (#166).
- **AADHA** · 19 Nov · memory (Nov) · Kabiliyat: PYQ Visual-Solving Lab: PYQ, question books, exercise sawaal; har vishay, har sawaal kism; hal karne se poora concept dikhe. — *BIE mein:* pyq_chem, pyq_math, studio_pyq_player (#171, #173); VM par 3+3 sawaal ka run (task #116) baaki. — *Aage:* Hissa 2: 2.8
- **BIE** · 20 Nov · memory (Nov) · Niyam: Kitaab se aage (prerequisite, udaharan, kahani, asli duniya, NEET gehraai); par source ka har point. — *BIE mein:* Writer skill, S-1/S-2.
- **DEMO** · 20 Nov · memory (Nov) · Vision: Skill/job courses (jet engine, plant mein manufacturing): photoreal chalti cheezein, 3D realistic models. — *BIE mein:* 3D jet engine demo (task #127); BIE mein nahi. — *Aage:* Saancha-kit
- **AADHA** · 20 Nov · memory (Nov) · Vision: Multilingual: awaaz, script, screen labels apni bhasha mein + English terms. — *BIE mein:* Autodub awaaz (#184); labels nahi. — *Aage:* Hissa 2: 2.7
- **TAY** · 21 Nov · memory (Nov) · Niyam: Asset niyam: content tay kare: library ki cheez tabhi jab poori samjhaye, aadhi ho to badlo, warna naya. — *BIE mein:* D8.
- **AADHA** · 21 Nov · memory (Nov) · Niyam: Narration ka tone har vakya ki bhaavna se (teacher videos se seekho). — *BIE mein:* Teacher ke viraam/raftaar (#199); bhaavna per vakya nahi. — *Aage:* → 9.1, A.2 · Navin (awaaz)
- **BIE** · 22 Nov · memory (Nov) · Vision: Chapter file khud ek system: poora chapter AI ko bina context chhoote; pehle poore chapter ki ek script, phir tukde. — *BIE mein:* chapter_file.py, chapter job (#233).
- **BIE** · 23 Nov · memory (Nov) · Niyam: Cheez khud chale (raasta chamakti line nahi); photoreal tasveer ke hisse hilein. — *BIE mein:* F-0c, routeS (#202, #204).
- **AADHA** · 23 Nov · memory (Nov) · Faisla: Film ki female awaaz abhi; niyam pehle pakke, phir ek hi video Codex se do baar (precision test). — *BIE mein:* Female (Kokoro); do baar wala test nahi hua. — *Aage:* → A.5 (ek heading do baar: precision test)
- **AADHA** · 23 Nov · memory (Nov) · Kabiliyat: Aatma memory unit: pass output ke aam (vishay-rahit) gun, doosre vishay mein form ki tarah bhare; Money chapter film se jaanch. — *BIE mein:* bie/brain/aatma.py, rulebook/aatma.json (#206); Money film test nahi hua. — *Aage:* → 5.2
- **NAHI** · 25 Nov · memory (Nov) · Vision: Koncepto: BIE content bechne ka platform (web, Windows, TV); content sirf app mein, export nahi, reverse engineering se surakshit, 10 lakh users. — *BIE mein:* Alag product. — *Aage:* → 8.3 · Koncepto
- **KHULA** · 26 Nov · memory (Nov) · Lakshya: Ek kitaab roz ya do din mein ek (4-5 roz ki jagah). — *BIE mein:* — — *Aage:* → 3.5, 8.1 (21 Dec ka lakshya (≤50% hafta, ≤72 ghante) ne jagah li; naap 3.5)
- **TAY** · 26 Nov · memory (Nov) · Niyam: Har star ke liye fixed niyam nahi; ek gold namuna har star + verdict se niyam. — *BIE mein:* Gold namuna niyam (CLAUDE.md).
- **NAHI** · 26 Nov · memory (Nov) · Yojana: Kai VM ek saath (ek chapter ya kitaab har VM). — *BIE mein:* Ek VM. — *Aage:* → 3.6, 9.1 · Navin (paisa)
- **NAHI** · 26 Nov · memory (Nov) · Kabiliyat: BIE admin interface (Navin ka version): yahan se kaam shuru, GitHub se badlaav, yaad + seekhna + tez search almaari mein. — *BIE mein:* — — *Aage:* → 3.6 · Baad mein
- **NAHI** · 26 Nov · memory (Nov) · Kabiliyat: Bana content Google Drive (1 TB) par metadata ke saath sajaa hua. — *BIE mein:* Data bank VM par + vault backup. — *Aage:* → 9.3
- **BIE** · 26 Nov · memory (Nov) · Faisla: Script writer Claude (VM raasta, Navin ka plan), API key nahi. — *BIE mein:* vm_claude.py, skill (#225-#227).
- **BIE** · 26 Nov · memory (Nov) · Faisla: Planning chat ko project mein, PDF of chat, memory. — *BIE mein:* Project 'Bie Script Writer'.
- **AADHA** · 26 Nov · project memory · Yojana: Class 11-12 vishay dar vishay (abhi biology), phir doosre star (Class 6, UGC NET biology); kuch chapter har vishay se niyam ke liye. — *BIE mein:* Class 11 Bio ch 11, 12; baaki nahi. — *Aage:* → 7.4, 8.4 · Charan 7
- **TAY** · 27 Nov · project memory · Faisla: Script section pehle pakka, phir film, awaaz, notes, games. — *BIE mein:* —
- **AADHA** · 27 Nov · project memory · Yojana: Script section ke baad poori kitaab ki scripts pehle, phir video (tokens bachat). — *BIE mein:* Chapter 11 aur 12 ki scripts; poori kitaab nahi. — *Aage:* → 8.1 · Charan 8
- **TAY** · 29 Nov · project memory · Faisla: Paid AI video model nahi, test ke liye bhi; kahani vishayon mein ₹0 tareeke se kirdaar hilao. — *BIE mein:* F-0e.
- **NAHI** · 29 Nov · project memory · Vision: Apna software jo 3D models ko photoreal look de (hilana aasaan aur sasta). — *BIE mein:* 'Photo se 3D' doc (20 Nov); code nahi. — *Aage:* → P.1 · Baad mein
- **AADHA** · 29 Nov · project memory · Kabiliyat: Upload se pehle jaanch (video, game, notes) + AI 10th-pass student; phone, TV aur AR/VR ke liye output. — *BIE mein:* AI student scripts par; phone layout; TV, AR/VR nahi. — *Aage:* → 2.15, 8.3 · Hissa 2: 4.x
- **TAY** · 29 Nov · project memory · Faisla: Claude ka ₹0 3D tarazu (three.js) pass; Arcot test 'kabhi hua hi nahi' maano. — *BIE mein:* —
- **KHULA** · 30 Nov · project memory · Vision: Narration Navin ki awaaz mein, studio quality, teacher jaisi delivery; CPU par bina GPU kharche; apna TTS ('Bulbul') banane par vichaar. — *BIE mein:* Kokoro female abhi; IndicF5/Chatterbox tests; apna TTS nahi. — *Aage:* → 9.1, A.2 · Navin (17 Dec: voice engine faisla aage)
- **AADHA** · 30 Nov · project memory · Yojana: Film build ke baad biology book-to-film poora; phir dub, translation, notes, games, PYQ blending, apne mock tests. — *BIE mein:* Film, khel, notes bane; PYQ blending, mock tests nahi. — *Aage:* Hissa 2: 2.8
- **KHULA** · 1 Dec · project memory · Faisla: Navin ki apni awaaz, behtar karke (IndicF5 clone aur original dono achhe nahi lage). — *BIE mein:* — — *Aage:* → 9.1 · Navin
- **BIE** · 1 Dec · project memory · Niyam: Jo script kahe wo hota dikhe (pakadna, dabana, chalna; andar ka mechanism; CF0/CF1). — *BIE mein:* K1, F-0a.
- **TAY** · 1 Dec · project memory · Seekh: Script ke baad pehle golden film banni chahiye thi, phir film niyam. — *BIE mein:* Golden 11.6.3a (2 Dec).
- **AADHA** · 1 Dec · project memory · Yojana: 4-5 golden films (4-5 poori headings); 11.6.3 poora Claude ke tareeke se, phir Codex, phir VM Claude. — *BIE mein:* 11.6.3a golden; b, c, d BIE ki filmein (k18, b6c); poori 4-5 headings ka golden nahi. — *Aage:* → 2.9
- **KHULA** · 2 Dec · project memory · Yojana: 10 kitab mahina; ₹24,000 Claude plan ya do plan do accounts se, dono same level par. — *BIE mein:* Navin (paisa). — *Aage:* → 9.1
- **AADHA** · 3 Dec · project memory · Faisla: MP4 zaroori nahi (HTML theek); play-record hat sakta hai agar doosra jaanch tareeka mile. — *BIE mein:* film_look bina chalaye frames (#292); MP4 abhi bhi copy ke liye. — *Aage:* → 3.4
- **KHULA** · 3 Dec · project memory · Yojana: VM 4-CPU par le jaana (bhaari film kaam). — *BIE mein:* Navin (paisa). — *Aage:* → 9.1
- **AADHA** · 3 Dec · project memory · Lakshya: Sochna aur jaanchna 90% kam, quality ghataye bina; har review wali galti tez check bane. — *BIE mein:* Imtihaan, film_faults, khel ki aankh; review abhi bhi lagta hai (12.6: 66% token game review mein). — *Aage:* Hissa 2: 3.3
- **BIE** · 5 Dec · project memory · Niyam: Badli line kitaab ke sandarbh mein aur science mein sahi; kitaab ka shabd science se takraye to kitaab ka shabd + sahi science. — *BIE mein:* S-14 (#315, #521).
- **TAY** · 5 Dec · project memory · Faisla: Blind script reviewer hata; sirf kisi khaas chapter par wapas. — *BIE mein:* S-15.
- **AADHA** · 5 Dec · project memory · Niyam: Film kya dikhaye usmein AI ka andaaza kam se kam; 'kya dikhana hai' poora. — *BIE mein:* Chhaya, sawaal-suchi, code form (chhaya_film). — *Aage:* → 2.1, 2.10
- **TAY** · 7 Dec · project memory · Niyam: Khadi line (koi bhi kitaab): abhi samay aur AI kharcha lagao (3-4 chapter) taaki baad mein film chutki mein, dobara kaam nahi. — *BIE mein:* NIYAM TG-5 (#335).
- **AADHA** · 9 Dec · project memory · Yojana: NPTEL courses se innovation; Claude padhe aur aasaan samjhaye. — *BIE mein:* 4 course padhe aur use hue (VCD, DL4CV, GeoAlgo, CG); baaki nahi. — *Aage:* Hissa 2: 6.4
- **TAY** · 10 Dec · project memory · Faisla: 11.6.3b: BIE ki k17 demo v2 se behtar anubhav, demo saaf aur smooth; k17 lock nahi. — *BIE mein:* —
- **NAHI** · 10 Dec · project memory · Vision: Anatomy-skill jaisa saancha-kit: cheezein khuli, andar ke hisse kaam karte; ganit asli cheez chalaye; kahani duniya itihaas/polity/economics; ek model kai sandarbh (dil biology bhar mein). — *BIE mein:* Kitaab aur course ke baad (Navin 10 Dec); Track 2. — *Aage:* → 2.2, 2.2 (L.27 ismein mila) · Hissa 2: 2.x
- **KHULA** · 10 Dec · project memory · Lakshya: Raftaar: 20 minute film 20 minute mein; ch 11 (~5 ghante film) 8-10 ghante mein games/notes samet; kathin: 2-3 ghante; chapter ~1% (20x plan). — *BIE mein:* 12.6 heading ~5 ghante. — *Aage:* → 3.5, 3.6 (21 Dec ka lakshya (≤50% hafta, ≤72 ghante) ne jagah li; naap 3.5) · Hissa 2: Charan 3
- **BIE** · 11 Dec · project memory · Niyam: Pass film ke notes par agla version wahi look rakhe, sirf notes ki baat badle; Claude ke pehle ke fixes bhi. — *BIE mein:* form_again (#392).
- **KHULA** · 11 Dec · project memory · Lakshya: Kam se kam 2 kitaab hafte (best 4), Claude ₹24,900 + Codex ₹10,699 ki seema mein. — *BIE mein:* — — *Aage:* → 3.5, 8.1 (21 Dec ka lakshya (≤50% hafta, ≤72 ghante) ne jagah li; naap 3.5)
- **TAY** · 12 Dec · project memory · Niyam: Film ka design script tay kare; bolti membrane ya jaagta electron jaise touch sirf masaale ki tarah. — *BIE mein:* Khel skill.
- **AADHA** · 12 Dec · project memory · Idea: Line ki kriya aur bhaav se visual touch design; kai interactive tareeke aur effects BIE code mein. — *BIE mein:* Kriya kosh (#409), bhaav (#411); bahut se effects baaki. — *Aage:* → 2.3
- **KHULA** · 13 Dec · project memory · Lakshya: Ek kitaab max 3 din, sab samet. — *BIE mein:* — — *Aage:* → 3.5, 8.1 (21 Dec ka lakshya (≤50% hafta, ≤72 ghante) ne jagah li; naap 3.5)
- **BIE** · 13 Dec · project memory · Niyam: Kitaab ka naam kabhi nahi; saade card boring, rangeen shabdon wala interactive text. — *BIE mein:* #335, #425.
- **BIE** · 13 Dec · project memory · Niyam: Game text: English poora vakya ek saath, bina dabbe ke, bolne wali cheez ke munh se bubble. — *BIE mein:* #423, #425.
- **BIE** · 13 Dec · project memory · Niyam: Game mein pahunchana ho to mechanism (gulel, gun); 500 topic ke baad bhi ek jaisa na lage. — *BIE mein:* #336, #343, #426.
- **AADHA** · 14 Dec · project memory · Faisla: Kram: game ka baaki → kitaab kaam → course kaam → saancha-kit → film line. — *BIE mein:* 21 Dec: option 2 (pehle har hissa ek baar) ne kram badla. — *Aage:* Badla: 21 Dec ka ek raasta (pehle har hissa ka namuna)
- **NAHI** · 14 Dec · project memory · Vision: Medha AI engine: one-button product; data se sasta model; BIE ka apna trained model jo kitaab se poora course aur live tutoring de. — *BIE mein:* Data bank neev (#457, #461); training nahi (faisla aage). — *Aage:* → L.22, L.23 · Baad mein
- **TAY** · 14 Dec · project memory · Niyam: Game ki lambai: heading ki script, video, notes, kitaab ko achhe se dohraye, bas. — *BIE mein:* Khel skill.
- **BIE** · 14 Dec · project memory · Niyam: Game: har molecule ka formula ek baar, reaction formula ke saath; zyada sawaal mechanism se; gun aasaan, dashed aim, shoot sound; hit par reaction + hurray; chehron par bhaav. — *BIE mein:* #428, #344, #345.
- **NAHI** · 14 Dec · project memory · Vision: Har vishay ke books kaam mein games bhi; doosre vishayon ke liye alag game duniya aur mechanisms (physics/economics/history mein duniya jaisa, 3D ya bahut interactive 2D). — *BIE mein:* — — *Aage:* → 7.4 · Charan 7
- **AADHA** · 14 Dec · project memory · Vision: Script sabse zaroori: base, prerequisite, reasoning, logic, extra gyan, application, kaaran, shabd ke matlab; extra gyan Living Book mein, games ke bubbles mein bhi. — *BIE mein:* Script skill; Living Book mein extra gyan ka page nahi. — *Aage:* → 2.1, 2.5 (2.12 ismein mila)
- **TAY** · 14 Dec · project memory · Faisla: Game maker hints aur bubbles mein apna concept reasoning jode (script se wapas nahi). — *BIE mein:* —
- **TAY** · 15 Dec · project memory · Faisla: Game stage ka AI review tab tak jab tak code poora na jaanch sake. — *BIE mein:* —
- **NAHI** · 15 Dec · project memory · Yojana: Production grade raftaar: ek kaam ek maker (scripts Claude), us model ke kai session; Codex ke kai session alag VM par; har vishay ka ek session/VM. — *BIE mein:* Ek VM, Claude, Codex. — *Aage:* → 3.6, 9.1 · Navin (paisa)
- **KHULA** · 15 Dec · project memory · Idea: Astra (GPT-6.3) cloud mein BIE ka final content jaanche (motion aur sound samajhta). — *BIE mein:* Astra ab Living Book research par (22 Dec). — *Aage:* Badla: Astra kaam se hata (19 Dec); ab sirf Living Book research
- **DEMO** · 15 Dec · project memory · Kabiliyat: Live tutor: video/game/notes rok kar awaaz se doubt; AI us frame ko alag screen par le jaakar awaaz mein samjhaye; sasta. — *BIE mein:* Doubt beech film demo (15 Dec); BIE mein nahi. — *Aage:* Hissa 2: 2.6
- **NAHI** · 15 Dec · project memory · Niyam: Embedded tutor: film ke code mein, film ka koi bhi hissa chalaye; har doubt register; BIE ya film ki jaankari kabhi na de (chori se bachav). — *BIE mein:* — — *Aage:* Hissa 2: 2.6
- **TAY** · 15 Dec · project memory · Faisla: Repo public rahega (Astra ne IP risk bataya). — *BIE mein:* —
- **BIE** · 16 Dec · project memory · Faisla: Lakshya Suchi (chhoti) abhi; poori baad mein (kitaab aur course ke baad). — *BIE mein:* Lakshya Suchi doc.
- **AADHA** · 16 Dec · project memory · Faisla: Unseen Chapter Challenge: Class 12 band; poori production ka naap; kitaab/course ke baad. — *BIE mein:* bie/brain/band.py. — *Aage:* Hissa 2: 8.2
- **TAY** · 17 Dec · project memory · Faisla: E8 rahe; chupchaap chaal pehle demo mein aazmao, phir niyam ('Pehle aazmao, phir niyam badlo'). — *BIE mein:* NIYAM E8.
- **TAY** · 17 Dec · project memory · Faisla: Training ka daayra (vakil ki raay): apna material, BIE output, AI ke likhe hisse, NCERT hisse; training aur evaluation alag; bina jaanch ke kuch train nahi. — *BIE mein:* #461.
- **TAY** · 17 Dec · project memory · Faisla: Naya sensitive material (evaluation, training data, student data, recordings) sirf private storage mein. — *BIE mein:* Data bank VM par, vault.
- **AADHA** · 17 Dec · project memory · Faisla: Vault: alag private repo bie-vault (sirf encrypted index, manifest, verification); master key sirf Navin ke paas; GitHub permanent nahi, provider-mukt backups; poora disaster-recovery plan aage. — *BIE mein:* #463, #471-#479; VM setup Navin ka; DR plan nahi. — *Aage:* → 9.3 · Navin
- **TAY** · 17 Dec · project memory · Faisla: PS II demo v2: concept aur architecture ki manzoori; ek model film, andar jao, game, Living Book, tutor ke liye lambi kabiliyat. — *BIE mein:* Saancha-kit / 2.x. — *Aage:* Hissa 2: 2.2
- **TAY** · 17 Dec · project memory · Faisla: Astra ke private batches kabhi kisi AI ko nahi; independent AI verifier sirf public lines par. — *BIE mein:* —
- **AADHA** · 17 Dec · project memory · Faisla: Execution kram (17 Dec): course vaade, PS II problems, CG capabilities, mutation + self-challenge, saanche/engines, known material par end-to-end, Unseen challenge, bottlenecks. — *BIE mein:* Kai hue; 21 Dec se ek raasta (option 2). — *Aage:* Badla: 21 Dec ka ek raasta
- **TAY** · 17 Dec · project memory · Faisla: Aage tak taale: founder wording, infra/subscriptions, voice engine, asli bachche, Unseen start, AI kaam bantwara, Living Book redesign, live tutor budget, business/marketing, doosra image model. — *BIE mein:* — — *Aage:* Hissa 2: 9
- **KHULA** · 18 Dec · project memory · Lakshya: Poori Biology kitaab Navin ki quality par 3 din mein, ~30% weekly limit, ek VM (VM Claude + Codex); 19 Dec: 2-3 din, 25-50%. — *BIE mein:* 21 Dec ka lakshya (50%/72 ghante, best 30%/48). — *Aage:* → 3.5, 8.1 (21 Dec ka lakshya (≤50% hafta, ≤72 ghante) ne jagah li; naap 3.5) · Hissa 2
- **TAY** · 20 Dec · project memory · Faisla: Production nahi rukega live tutor, andar jao, R1-R8, jaanch library ke liye; Astra alag research; BIE mein lagana Claude ka kaam, Navin ki manzoori se. — *BIE mein:* —
- **BIE** · 20 Dec · project memory · Faisla: Production writer = naya-session writer; lean tab jab mazboot; Gemini/ChatGPT reviews se dono mazboot. — *BIE mein:* #522, #523. — *Aage:* Hissa 2: 3.1
- **DEMO** · 21 Dec · project memory · Vision: Bachcha scientist: model chhue, ghumaye, shartein badle, andar jaaye, prayog kare (film, game, notes sab mein). — *BIE mein:* PS II, andar jao demos; BIE mein nahi. — *Aage:* Hissa 2: 2.2-2.6
- **KHULA** · 21 Dec · project memory · Lakshya: Class 11 Bio jitni kitaab end to end, feature-rich, max 50% (best 30%) weekly limit, max 72 ghante (best 48), aaj ke setup par. — *BIE mein:* ROADMAP 21 Dec. — *Aage:* → 3.5, 8.1 · Hissa 2
- **TAY** · 21 Dec · project memory · Faisla: Option 2: pehle har hissa (script, film, game, notes, awaaz, tutor, Astra ke points) 1-2 pass namune tak, taaki baaki kaam ka lakshya pata ho. — *BIE mein:* ROADMAP (#530). — *Aage:* Hissa 2: Charan 2
- **KHULA** · 21 Dec · project memory · Sawaal: Kya kaam aise chalega: kitaab → samajh/naksha → script (+ saath ki cheezein) → film (features, awaaz) → game → Living Book → tutor (film, game, notes mein) + cross-subject + andar → kai bhasha → PYQ se sawaal-bank → kitaab/course kaam → saancha-kit → doosre vishay → production? — *BIE mein:* Ek raasta (11:19): kitaab/course aur saancha-kit apni jagah; namune disha dikhayein. — *Aage:* → 2.9, 8.1 · Hissa 2
- **TAY** · 21 Dec · project memory · Faisla: Tap karke rukna aur andar jaana (interactive) demo ko phone par chala kar haan. — *BIE mein:* Demo; BIE mein 2.11. — *Aage:* Hissa 2: 2.11
- **TAY** · 22 Dec · project memory · Faisla: Astra ab BIE ki Living Book (aur film, game) alag se research kare BIE export se; Navin Astra ki Living Book mein badlaav karwa rahe. — *BIE mein:* Export ZIPs (22 Dec).
- **NAHI** · Oct · task #17 · Adhoora: F-08: Section 18 browser gate ka baar-baar girna, asli kaaran dhoondhna. — *BIE mein:* CLAUDE.md niyam FR-1 abhi bhi 'F-08 band hone tak'. — *Aage:* → 0.5 · Hissa 2: naya kadam (CI)
- **AADHA** · Oct · task #18 · Adhoora: 037B fast lane bana (#32); 'M1 margin' wala hissa. — *BIE mein:* Fast lane chal raha; M1 margin ka record nahi mila. — *Aage:* → 0.6 · Jaanchna
- **ROKA** · 5-18 Nov · task #78-#82 · Ruka: Sloman economics: 3 chapter pilot, phir har chapter, har saancha, BIE ko sikhana. — *BIE mein:* Pilot workers (#155-#164); 18 Nov Navin ne roka. — *Aage:* Navin ki haan par
- **AADHA** · 19 Nov · task #112 · Adhoora: PYQ lab ke science models: projectile, mechanism (RDKit), fusion. — *BIE mein:* pyq_chem, pyq_math; fusion/projectile ka record nahi. — *Aage:* Hissa 2: 2.8
- **AADHA** · 19 Nov · task #116 · Adhoora: PYQ lab: VM par 3 reference + 3 naye sawaal, jaanch, Navin ko. — *BIE mein:* Pehle VM runs (#173); 3+3 poora nahi. — *Aage:* Hissa 2: 2.8
- **AADHA** · 20 Nov · task #140, #141 · Adhoora: Navin ki awaaz (saaf reference, teacher ke viraam) aur dub ki hui Q14 filmein private bhejna. — *BIE mein:* Dub stage (#185); awaaz ka faisla khula (F-0d). — *Aage:* → 9.1, 2.7 · Navin
- **ROKA** · 20 Nov · task #142, #147 · Badla: Photosynthesis ki baaki 22 Q-filmein (+ Q03, Q19), batches 4-6. — *BIE mein:* 21 Nov se NCERT heading wala raasta; Q-filmein band.
- **NAHI** · 21 Nov · task #151 · Adhoora: Naksha (NCERT headings par padhane ka plan) par Navin ka verdict. — *BIE mein:* 3 Dec: 'naksha has never had his own verdict'. — *Aage:* → 9.1, 9.2 · Navin
- **AADHA** · 21 Nov · task #161 · Adhoora: Awaaz ke niyam: A1 viraam, A3 raftaar 1.00, A5 units/symbol gate, A6 Devanagari suchi. — *BIE mein:* Viraam (#185, #186), uchharan; units/symbol gate ka record nahi. — *Aage:* Hissa 2: A.2
- **NAHI** · 4 Dec · task #244 · Adhoora: Padav 2b: kitaab padhne mein figure ki tasveer (crop); naksha par verdict. — *BIE mein:* Figure sirf shabdon mein. — *Aage:* → 1.15, 9.1 · Naya kadam (figure crop)
- **AADHA** · 4 Dec · task #246 · Adhoora: Padav 2d: data logger (approved vs rejected). — *BIE mein:* S-6 aur chhaya ke blind test hue; logger nahi. — *Aage:* Hissa 2: 9.2
- **NAHI** · 4 Dec · task #252 · Adhoora: Padav 2a: 10th-pass review ki code parat (kitaab ki har cheez script mein + class 9-10 shabd suchi). — *BIE mein:* — — *Aage:* → 2.15 · Naya kadam
- **AADHA** · 8 Dec · task #292 · Adhoora: Kadam 7c: tasveeron ke niyam (matte, asli jaisi, vishay bada). — *BIE mein:* Picture rules kuch skill mein; poora kadam ka record nahi. — *Aage:* → 0.6 · Jaanchna
- **NAHI** · 9 Dec · task #306 · Ruka: Saancha-kit (kitaab aur course ke baad). — *BIE mein:* Track 2; 21 Dec: 12.4.2 pehla. — *Aage:* → 2.2 · Hissa 2: 2.x
- **AADHA** · 12 Dec · task #317 · Adhoora: Ek placement engine aur saare placers usi se. — *BIE mein:* jagah.py (#412); sab placers us par aaye ya nahi, alag se jaancha nahi. — *Aage:* → 0.6, 1.7 (L.9 ismein mila) · Jaanchna
- **NAHI** · 13 Dec · task #340 · Adhoora: Script se code-made sawaal ka dhaancha (khel ke liye). — *BIE mein:* — — *Aage:* Hissa 2: 2.4
- **AADHA** · 15 Dec · task #351 · Adhoora: Kitaab registers jo baaki: belongs-to, answer keys, IUPAC, energy. — *BIE mein:* IUPAC (OPSIN, #448) bana; belongs-to, answer keys, energy nahi. — *Aage:* Hissa 2: 6.1
- **AADHA** · 15 Dec · task #352 · Adhoora: Kitaab 4: libraries aur data (2d iii), licence ke saath. — *BIE mein:* GBIF (#407); baaki data sources nahi. — *Aage:* Hissa 2: 6.3
- **AADHA** · 17 Dec · task #367 · Adhoora: Andar jao: diagram ke bahar toast, bina selector ke science niyam, PS II ant ki shart, hydrogen daave transition record se. — *BIE mein:* Demo kaam; poora record nahi. — *Aage:* → 2.3, 2.11 · Hissa 2: 2.x
- **NAHI** · 21 Dec · task #379 · Adhoora: 12.4.2 ki script har field ke saath jo baad ke hisse maangte hain. — *BIE mein:* — — *Aage:* Hissa 2: 2.1
- **AADHA** · Oct-Dec · task list · Safai: Claude ki kaam-suchi mein ~70 kaam 'in progress/pending' dikhte hain jo PR se poore ho chuke (jaise #121, #126, #133, #165, #205, #219-#233, #290-#293, #305, #314-#318, #332-#347, #353-#361). — *BIE mein:* 22 Dec ko PR bahi se milaya; suchi saaf karni hai. — *Aage:* → 0.4 · 0.x
- **BIE** · 9 Dec · ROADMAP 9 Dec, Raasta 1a · Yojana: 11.6.3 ki teen headings; demo v2 ke sabak code mein (patli jagah ka close-up, shabd ka matlab, naam judna, cannot-cross, misaal mapping, exam swap teer, kinare par shabd na kate); k11, blind A/B. — *BIE mein:* #358, k11-k18; k18 PASS, b6c lock.
- **NAHI** · 9 Dec · ROADMAP 9 Dec, Raasta 1b · Yojana: Poora Chapter 11, har heading ki ek film, TG-5 ke number se naapa. — *BIE mein:* Sirf 11.6.3 ki filmein (a-d); 11.6 khel, 11.7.2, 11.8 khel. — *Aage:* Hissa 2: 8.1
- **AADHA** · 9 Dec · ROADMAP 9 Dec, Raasta 1c · Yojana: 3-4 aur biology chapter (sabse taiyaar pehle), biology ke 2d ke baad. — *BIE mein:* Chapter 12 (scripts sab, filmein 12.2 aur 12.6). — *Aage:* Hissa 2: 8.1
- **BIE** · 9 Dec · ROADMAP 9 Dec, Raasta 2a · Yojana: Bridge: purane toolbox blocks film player mein (graph, tree, flow, timeline, 3D model, molecule, wave, orbit, earth section, world points, gauge, bar). — *BIE mein:* #359, #361.
- **AADHA** · 9 Dec · ROADMAP 9 Dec, Raasta 2b · Yojana: Engines us kram mein jo sabse zyada chapter khole: physics motion, chemistry structures, mausam aur hawa, vector aur force, India map, landforms, garmi aur kan, number engine; har ek ek golden heading par. — *BIE mein:* Number engine (ank.py) bana; baaki engines nahi. — *Aage:* → 7.1, 7.2, 7.3 · Charan 7
- **AADHA** · 9 Dec · ROADMAP 9 Dec, Raasta 2c · Yojana: Navin ke saare courses gehrai se (checklist ke 4 pehle); har insight code (niyam/check/tool), pehle-baad naap. — *BIE mein:* 4 course padhe aur use; baaki nahi. — *Aage:* Hissa 2: 6.4
- **NAHI** · 10 Dec · ROADMAP 10 Dec · Yojana: 2d half B: har vishay ki line kismein aur saanche, us vishay ki filmon ke saath. — *BIE mein:* — — *Aage:* → 6.2 · Charan 7
- **AADHA** · 11 Dec · ROADMAP 11 Dec, kitaab kram 1-6 · Yojana: Page layout (do column, table), image equation, khaali page, figure labels (OCR), chemistry notation, baaki registers, libraries aur data, placement engine + visual hierarchy check. — *BIE mein:* 1-3 aur 6 bane (#401-#447, #412, #449); 4-5 aadhe. — *Aage:* Hissa 2: 6.1, 6.3
- **AADHA** · 11 Dec · ROADMAP 11 Dec, Part 6 · Yojana: BIE ki screen bhasha ek kit (film, game, notes sab): padhne layak rangeen shabd, kriya se motion, kirdaaron ke bhaav aur bubbles, ek placement engine, wahi kit games mein. — *BIE mein:* #408-#415 (film aur game); notes mein yeh kit nahi. — *Aage:* → 2.5 (2.12 ismein mila) · Living Book page
- **TAY** · 12 Dec · ROADMAP 12 Dec · Faisla: Bade game inventions (3D, asli tasveer par games, saancha-kit) kitaab aur course ke baad. — *BIE mein:* —
- **NAHI** · 14 Dec · ROADMAP 14 Dec · Yojana: Har vishay ki apni game duniya (kirdaar, kahani, 3D halka ya interactive 2D); shared tareeke (sach-jhooth, bahas, tarazu) aage jaayein. — *BIE mein:* Biology ke mechanisms. — *Aage:* → 7.4 · Charan 7
- **AADHA** · 14 Dec · ROADMAP 14 Dec · Kabiliyat: Game ke naye tathya heading ke script record mein likhe jaayein (agle version ke liye); kram script → film → game → notes. — *BIE mein:* NAYA.md aur 'naya' nishaan (#435), code se jaanch; script record mein likhna jaancha nahi. — *Aage:* → 0.6 · Jaanchna
- **NAHI** · 14 Dec · ROADMAP 14 Dec · Kabiliyat: Script mein sambhavit galat jawabon ke 'kyon nahi' (jaise gehun thandi fasal), lambai naap ke. — *BIE mein:* — — *Aage:* → 2.14 · Naya kadam
- **AADHA** · 15 Dec · ROADMAP 15 Dec, lambi sadak · Vision: BIE ka apna model: kai course + data bank → chhote kaam chhote modelon ko → BIE model; training data par, GPU Navin ka. — *BIE mein:* Data bank neev; training nahi. — *Aage:* → L.22, L.23 · Baad mein
- **NAHI** · 15 Dec · ROADMAP 15 Dec, doubt-tutor · Kabiliyat: Tutor pehle BIE ke likhe, jaanche, bole jawabon ke bank se (₹0); kami ho to chhota model us pal ka packet (line, concept, kitaab ke shabd, galatfahmi) ke saath, frames nahi. — *BIE mein:* — — *Aage:* Hissa 2: 2.6
- **NAHI** · 15 Dec · ROADMAP 15 Dec, doubt-tutor · Kabiliyat: Jawab us scene ko dheere dobara chalaye cheez par nishaan ke saath; 'kya try kiya?' pehle, hint seedhi, phir naya sawaal; har concept ka mastery number (Bayesian knowledge tracing). — *BIE mein:* — — *Aage:* Hissa 2: 2.6
- **DEMO** · 15 Dec · ROADMAP 15 Dec, doubt-tutor · Kabiliyat: Player ki chhoti action bhasha (chalao, roko, zoom, nishaan, teer, label, bolo) jisse tutor film chalaye; code ya data tak kabhi nahi. — *BIE mein:* Doubt beech film demo. — *Aage:* Hissa 2: 2.6
- **NAHI** · 15 Dec · ROADMAP 15 Dec, doubt-tutor · Kabiliyat: Doubt register (kahan, kya, kisne jawab diya, sahi tha?) aur leak guard (BIE kaise banta hai poochhe to code pehle hi roke). — *BIE mein:* — — *Aage:* Hissa 2: 2.6
- **NAHI** · 15 Dec · ROADMAP 15 Dec, doubt-tutor · Kabiliyat: Sasta phone par offline tutor (chhota model + course ka doubt bank). — *BIE mein:* Lambi sadak. — *Aage:* → 2.6, L.23 · Baad mein
- **KHULA** · 15 Dec · ROADMAP 15 Dec, Astra · Idea: BIE apne aap mein product (publishers aur sansthaon ke liye) Koncepto ke saath; Astra Koncepto ki marketing/business par. — *BIE mein:* — — *Aage:* → 8.3, 9.1 · Navin
- **AADHA** · 15 Dec · ROADMAP 15 Dec, Astra · Kabiliyat: Data bank ke khaane: source + permission, concepts, prerequisites, jaanche hal, lesson plans, narration, scene specs, sudhaar se pehle/baad code, filmein, rejected output, Navin ki raay, teacher evaluation, learners ke nateeje (bina personal data); har ek ka provenance, licence, versions, scores. — *BIE mein:* #461 collections aur eligibility; sab khaane nahi. — *Aage:* Hissa 2: 9.2
- **NAHI** · 15 Dec · ROADMAP 15 Dec, digest · Lead: Padhai: hint se pehle 'tumne kya socha' (metacognitive); worked examples kadam mein; test mein transfer aur reworded sawaal; syllabus se bandha tutor. — *BIE mein:* Leads. — *Aage:* Hissa 2: 2.6, 2.8
- **AADHA** · 15 Dec · ROADMAP 15 Dec, digest · Lead: Kharcha: sasta model draft kare, strong model sirf zaroorat par sudhaare; har kaam ka effort alag. — *BIE mein:* Tag job mein model/effort chunna (#320-#323); production mein nahi. — *Aage:* → L.19 · Hissa 2: 3.x
- **NAHI** · 15 Dec · ROADMAP 15 Dec, digest · Lead: Qwen-Image-2.1 (dus reference tak kirdaar ek jaisa, transparent cut-outs) physics/history/economics ki kahani duniya ke liye; licence jaanchna. — *BIE mein:* Lead; doosra image model B14 (aage). — *Aage:* → L.21 · Navin
- **NAHI** · 15 Dec · ROADMAP 15 Dec, digest · Lead: Gemini Transcribe 1 (93 bhasha, shabd timestamp) screen shabdon ko awaaz se milane ke liye. — *BIE mein:* Lead. — *Aage:* Hissa 2: 2.7
- **NAHI** · 15 Dec · ROADMAP 15 Dec, digest · Lead: Khule model (Qwen4-35B-A3B Apache, DeepSeek-V4.1-Flash MIT) BIE ke apne GPU par, gateway se, blind test ke baad; IKS-Instruct. — *BIE mein:* Lead. — *Aage:* → L.23 · Baad mein
- **NAHI** · 15 Dec · ROADMAP 15 Dec, digest · Lead: App ki suraksha: post-quantum cryptography (2027 tak labs). — *BIE mein:* Lead; Koncepto. — *Aage:* → 9.3 · Baad mein
- **TAY** · 15 Dec · ROADMAP 15 Dec, raftaar · Niyam: Raftaar baad mein: ek kaam ek maker; vishay ka gyaan BIE ki files mein, session sirf suvidha; ek main, ek galti register; sirf wahi scale jo baar-baar pass ho. — *BIE mein:* —
- **AADHA** · 17 Dec · ROADMAP 17 Dec #1 · Vision: BIE ek swatantra shikshak production system: samajh, gyaan/prerequisite graph, ganit/vigyan reasoning, lesson plan, script, film, game, Living Book, assessment, active recall, simulation, context-aware tutor, reusable gyaan, one button. — *BIE mein:* Kai hisse bane; assessment, simulation, tutor, one button nahi. — *Aage:* → 2.4, 2.6, 2.8, 2.9, 3.6 · Hissa 2
- **DEMO** · 17 Dec · ROADMAP 17 Dec #6 · Vision: Koncepto ka bhavishya ka player: ek jaancha model film, exploration, game, Living Book, tutor, assessment, revision, classroom screen sabke liye; neev: pakki object pehchaan, source/concept link, properties, scientific state, action permissions, state wapas, camera controls, cross-subject, tap-to-ask, awaaz se exploration, question graph, adaptive gehraai, galatfahmi pehchaan, teach-back, concept ke andar concept, wapas original pal. — *BIE mein:* PS II/andar jao demo mein kuch; BIE mein nahi. — *Aage:* Hissa 2: 2.2-2.6
- **AADHA** · 17 Dec · ROADMAP 17 Dec #6 · Kabiliyat: Rendering kshamta ke hisaab se: high 3D, light 3D, interactive 2.5D, 2D fallback; phone pehle, tablet, laptop, TV, classroom. — *BIE mein:* PS II demo mein WebGL na ho to 2D fallback; BIE player mein nahi. — *Aage:* → 8.3
- **AADHA** · 17 Dec · ROADMAP 17 Dec #11 · Kabiliyat: Data bank badhe: sources, interpretations, graphs, reasoning, hal, pedagogy, plans, scripts, scene plans, animations, models, games, Living Books, assessments, code, approved/rejected kaaran ke saath, sudhaar, versions, checks, samay, kharcha, prayog aur fail. — *BIE mein:* Index (327 runs) + collections; sab nahi. — *Aage:* Hissa 2: 9.2
- **NAHI** · 17 Dec · ROADMAP 17 Dec #12 · Kabiliyat: Training set se pehle leakage jaanch: source, chapter, related run, near-duplicate. — *BIE mein:* Exact-file jaanch hai (#461). — *Aage:* → L.22 · Baad mein
- **NAHI** · 17 Dec · ROADMAP 17 Dec #12 · Vision: Khaas BIE intelligence (book samajh, gyaan nikaalna, reasoning, ganit, pedagogy, visual direction, scientific representation, code banana, quality jaanch, Koncepto tutoring) jo jahan theek ho (retrieval, model, fine-tune, engine). — *BIE mein:* Disha. — *Aage:* → L.22, L.23 · Baad mein
- **BIE** · 17 Dec · ROADMAP 17 Dec #13 · Kaam: Public repo ki read-only suchi (kya khula hai, khatre, private options). — *BIE mein:* Inventory 17 Dec (main 25,648 files, blindtest-results 4.99 GB...).
- **DEMO** · 17 Dec · ROADMAP 17 Dec 10:04 · Kabiliyat: Agli graphics kabiliyat: scene mein cheez pehchano, andar jao, hisse dekho, process samjhao, usi pal wapas, doosri cheez par wahi mechanism. — *BIE mein:* Andar jao demo (PS II, hydrogen atom, prism); BIE mein nahi. — *Aage:* Hissa 2: 2.11
- **NAHI** · 17 Dec · ROADMAP 17 Dec 10:04 · Kabiliyat: Disaster recovery: code, research, approved/rejected outputs, datasets, weights, verdicts, assets, awaaz, config, recovery docs. — *BIE mein:* Sirf index backup (vault). — *Aage:* → 9.3 · Baad mein
- **DEMO** · 17 Dec · ROADMAP 17 Dec 12:15 · Yojana: Andar jao ki doosri cheez hydrogen atom; electric motor baad mein alag udaharan. — *BIE mein:* Hydrogen atom demo.
- **TAY** · 18 Dec · ROADMAP 18 Dec · Niyam: Course 'poora' kab: (a) suchi jaanchi, (b) A/I/I jawab, (c) har aaj-test-yogya mauke ka naapa prayog, (d) baaki parked kaaran ke saath. — *BIE mein:* Koi course poora declare nahi. — *Aage:* Hissa 2: 6.4
- **AADHA** · 21 Dec · ROADMAP 21 Dec · Lakshya: Teen track: (1) production kabhi na ruke, (2) saancha-kit (ek jaancha model film, game, notes, tutor L1-2; pehla 12.4.2 ETS/ATP), (3) verification production ki galtiyon se. — *BIE mein:* Track 1 chal raha (12.6); 2 aur 3 shuru nahi. — *Aage:* → 1.11, 2.2, 4.1 · Hissa 2: Charan 2, 4
- **AADHA** · Oct · VISION games · Vaada: Assessment: MCQ aur subjective sawaal, source se jaancha feedback. — *BIE mein:* Khel ke sawaal; tathya/MCQ code; subjective aur assessment stage nahi. — *Aage:* Hissa 2: 2.8
- **NAHI** · Oct · VISION games · Vaada: Mastery aur spaced revision: nateeje se mastery, prerequisite kabhi na chhoote. — *BIE mein:* Purane Section 15 mein mastery/adaptation; naye khel mein nahi. — *Aage:* Hissa 2: 2.6
- **AADHA** · Oct · VISION games · Khoj: Section 15 game engine: runtime, state, mastery, adaptation, 17 mechanic types (purana). — *BIE mein:* bie/game_engine; naya khel (bie/brain/khel) isse juda nahi (TARAZU 049). — *Aage:* Hissa 2: 5.7
- **AADHA** · Oct · VISION reuse · Vaada: Sab pass kaam dobara use (concepts, scripts, plans, scene plans, animation, galatfahmi, sudhaar); laao phir dhaalo; sirf prabhavit hissa dobara. — *BIE mein:* Almaari, form_again; aam 'retrieve then adapt' aur selective repair nahi. — *Aage:* Hissa 2: A.3
- **AADHA** · Oct · VISION languages · Niyam: Bhasha ek setting; text tasveer mein nahi; har bhasha ke apne shabd aur misaal; Devanagari/Tamil font, overflow check; har awaaz alag jaanchi. — *BIE mein:* Text tasveer mein nahi (niyam); fonts/overflow check bhasha-wise nahi. — *Aage:* Hissa 2: 2.7
- **KHULA** · Oct · VISION open · Sawaal: Narration ki awaaz kaunsi (ElevenLabs code mein tha)? — *BIE mein:* Abhi Kokoro female; B5 aage. — *Aage:* → 9.1 · Navin
- **TAY** · Oct · VISION open · Sawaal: Courses pehle kahan publish: coaching app ya naya learner app? — *BIE mein:* Koncepto (25 Nov).
- **KHULA** · Oct · VISION open · Sawaal: 'Real video lectures' ka matlab: asli teacher/avatar animation ke saath, ya poori animated? — *BIE mein:* Abhi poori animated; avatar ka faisla nahi. — *Aage:* → 9.1 · Navin
- **ROKA** · Oct · VISION open · Sawaal: Parked Director Step 4-6: poora karo, badlo ya chhodo? — *BIE mein:* Naya film raasta (studio film) ne jagah li.
- **KHULA** · Oct · VISION open · Sawaal: Mahine ka budget AI, awaaz, render ke liye. — *BIE mein:* Plans (Claude, ChatGPT) par; budget card nahi. — *Aage:* → 9.1 · Navin
- **BIE** · 19-20 Dec · reviews3/reviews4 (scratchpad) · Review: ChatGPT aur Gemini ki bahari review: 11.4, 11.8, 12.1, 12.3, 12.4.1, 12.4.2, 12.5, 12.6, 12.7 ki scripts. — *BIE mein:* Writer yaadein (#517), checks aur teacher brief (#523).
- **TAY** · 10 Dec · courses_msg (scratchpad) · Sawaal: Takraav: ROADMAP 'saancha-kit kitaab aur course ke baad' vs SUCHI mein kuch course 'apne stage par' (factory, checker, economics, drawn pictures). — *BIE mein:* 18 Dec: course 'poora' ki chaar shartein; 21 Dec: ek raasta.
- **BIE** · 17 Dec · Vault_setup_for_Astra_review (scratchpad) · Review: Vault setup ke kadam Astra ki review ke liye. — *BIE mein:* Vault PRs (#463-#479). — *Aage:* Navin: VM setup
- **DEMO** · 20 Dec · Astra ZIPs (scratchpad gptchat/zip) · Demo: Astra ke 6 demo: BIE-Prayog, BIE_pH_Tutor, PSII_Tutor_Redox, bie-doubt-path, bie-eight-labs (R1-R8), bie-ph-lesson; zips BIE-Research-01, BIE_Tutor_Research, PSII_Tutor_Redox. — *BIE mein:* Astra ke; BIE mein kuch nahi (graph sudhaar patch bhi nahi). — *Aage:* Hissa B
- **ROKA** · 15-16 Oct · chat c000 T3–T25 · Niyam: Codex ke daur ke merge niyam: Codex galti par ruke aur report kare (retry, skip ya kamzor test se chhupana nahi); hara MERGE button tab tak nahi jab tak packet aur naye chat ka independent review na ho; reviewer ko sirf packet ZIP, is chat ki files nahi. — *BIE mein:* 19 Oct se Claude khud green CI par merge karta hai (CLAUDE.md); independent review ab Astra/Gemini/ChatGPT se, Navin ke kehne par.
- **KHULA** · 17 Oct · chat c002 T56–T58, T80 · Vision: Product 100% achievable ho (marketing, copyright baad mein); is engine se 500 crore ki educational app; ek mahine mein edtech shuru, 6 mahine mein quantity, cost aur quality mein sabse aage. — *BIE mein:* Lakshya; BIE abhi production tak nahi pahuncha (22 Dec: ek heading ~20x dheemi, 20-30x mehngi). — *Aage:* → 8.3, 9.1 · Navin
- **AADHA** · 17 Oct · chat c002 T70; c004 T145 · Vision: Do cheezein duniya mein sabse behtar: padhana kaise aur dikhana kaise (saath mein revise karwana: video + game); sau logon ki edtech team ka kaam AI + BIE se, hazaar guna tez. — *BIE mein:* Padhana: gold script + naya writer (blind tests). Dikhana: 2 film (k18, b2) aur 1 game (kh6) pass; naye chapter par film abhi kamzor (12.6, 12.2). — *Aage:* → 2.9, 8.2 · Hissa 2
- **AADHA** · 17 Oct · chat c002 T81 · Niyam: Asset srot aur roop: SVG pehli pasand (hisse alag, rang aur label badlo); sab ek style; har asset ke hisse AI se tag ho ('left ventricle'); aur srot: Kenney, Poly Haven, Open Peeps, OpenMoji. — *BIE mein:* Tasveer ke hisse picture_parts/aankh se pehchaane jaate hain; SVG library aur ye srot BIE mein nahi lage. — *Aage:* → 6.3, A.7 · Hissa 2
- **NAHI** · 20 Oct · chat c003 T127–T128 · Vaada: Phase 4 suraksha (sab ready hone par): repo public/private dobara sochna, branch protection, signed release fingerprint, bachi seals chhaantna, engine sirf server par, account access, secrets jaanch (docs PR #36). — *BIE mein:* Abhi development pehle; repo public (15 Dec ka faisla); vault (encrypted backup) bana, baaki nahi. — *Aage:* → 9.3 · Production se pehle
- **NAHI** · 20 Oct · chat c003 T130 · Niyam: Hindi kitaab ke PDF mein asli text ho (copy-paste test); Kruti Dev jaise purane Hindi font ka dhyan. — *BIE mein:* Abhi sirf English NCERT padhi; purane Hindi font ka reader nahi. — *Aage:* → 8.4 · Hindi kitaab aane par
- **AADHA** · 21 Oct · chat c004 T148 · Vichar: BIE = poori content team: subject expert → padhne wala stage + coverage saboot; teacher → script writer; director → scene plan; animator → asset/block library + code; narrator → awaaz; game designer → simulation; checker → reviewer AI + QA. — *BIE mein:* Script writer, scene planner, film code, khel stage, aankh aur checks bane; awaaz Navin ki nahi; notes kamzor. — *Aage:* → 3.6, 2.9
- **NAHI** · 21 Oct · chat c004 T150 · Vision: Input sirf kitaab ka PDF + kiske liye + bhasha; koi prompt, lesson plan, script ya scene plan nahi; assets BIE khud laaye; output poora course dhaancha (kitaab → units → chapters → lessons, kuch na chhoote). — *BIE mein:* Har stage alag job hai; kitaab se poora course apne aap nahi banta (one button nahi). — *Aage:* → 3.6 · Hissa 2
- **TAY** · 21 Oct · chat c004 T151–T152 · Faisla: Sahi kram: pehle BIE poora banao → ek chapter → ek kitaab → Navin + reviewer dekhein → tab 10 kitaabein. — *BIE mein:* Aaj bhi yahi: Option 2 namune → kitaab/courses + saancha-kit → doosre vishay → production.
- **AADHA** · 21 Oct · chat c004 T164–T165 · Vision: BIE ka apna dimaag do hisse: (1) sochne ki taakat = AI models, kiraye ke, badle ja sakein; (2) Navin ke vision ki samajh = BIE ki asli poonji (end product kaisa, har vishay kaise, visuals ka level, game, awaaz) + libraries + pass kaam ki yaad. Code se pehle end product saaf ho. — *BIE mein:* Model gateway; vision NIYAM, skills, yaadein mein; almaari aur data bank index; end product ke namune abhi kuch hi headings par. — *Aage:* → A.5, 9.2
- **AADHA** · 21-22 Oct · chat c005 T180–T182 · Niyam: Game ki jaanch: agar sirf chaar option chun kar jeeta ja sake to woh quiz hai, game nahi (fail); kitaab ke har item ka ek mission (ek bhi item bina mission = fail); chapter ke bahar ki baat par nishaan; chapter khatam to uska game, kitaab poori to saare chapter games levels ki tarah jude. — *BIE mein:* Khel mein mechanism hain (gun, gulel, railway, behas); har item ka mission aur chapter games ka levels mein judna nahi bana. — *Aage:* → 2.4 · Hissa 2
- **KHULA** · 21-22 Oct · chat c005 T185 · Vision: Notes ka apna alag app bhi; BIE potential tak pahunche tab tak usse kamaai. — *BIE mein:* Notes (Living Book) abhi paas hi nahi hue. — *Aage:* → 8.3, 9.1 · Navin
- **AADHA** · 21-22 Oct · chat c005 T189–T192 · Vichar: Har section ka jawab = soch ka record (kya samjha, kaunse sawaal, kaunse vikalp, kyun chuna, kahan shak) + output; isi se galat section pakda jaaye, aur yahi training data bane. — *BIE mein:* Data bank index runs, galtiyan aur verdict rakhta hai; har stage ki soch ka record nahi. — *Aage:* → L.22, 9.2 · Hissa 2
- **AADHA** · 22 Oct · chat c006 T206 · Niyam: Banane wala AI aur jaanchne wala AI alag company ke hon. — *BIE mein:* Script Claude, A/B/C test mein reviewer C Codex (alag company) sabse achha raha; par S-15 se rozana reviewer band. — *Aage:* → 2.15
- **ROKA** · 22 Oct · chat c006 T214 · Faisla: Kaam ka tareeka (22 Oct): is chat mein sirf aam bhasha mein baat aur faisle; har kaam ka prompt Claude likhe, Navin Claude Code mein chalaye, nateeja yahan paste. — *BIE mein:* Baad mein Claude khud cloud workspace mein kaam aur merge karta hai.
- **AADHA** · 23 Oct · chat c007 T246–T248 · Vision: BIE ke paanch kaam: (1) kitaab samajh kar naksha, (2) AI ko sateek batana (task card + format = 'machine bhasha'), (3) AI ka kaam jaanchna aur galat dobara karwana, (4) apne engines se banana (AI sirf data de), (5) seekhna (pass kaam lock + record). — *BIE mein:* 1-4 kai stage par chalte hain (naksha, skills, checks, film/khel code); 5: passed outputs lock, seekh log; 'kaunsa tool sach mein chala' ka record 22 Dec se. — *Aage:* → 4.1, 5.1
- **TAY** · 23 Oct · chat c007 T262 · Niyam: Checker ke liye sasta model nahi: kamzor checker mehenga padta hai (galti chhode ya sahi ko fail kare); pehle code ki jaanch badhao, naap kar hi badlo. — *BIE mein:* Game ka Hindi kaam chhote helper ko gaya (checker nahi); AI review code-aankh se dheere ghatna hai.
- **BIE** · 22-26 Oct · chat c007 T273; c008 T281–T312 · Faisla: Machine ka raasta: laptop WSL2 (24x7) → JioPC (nahi chala) → AWS (card ki dikkat) → Hostinger KVM VPS (Ubuntu 24.04, auto-renew band); Antigravity/Gemini CLI ko consumer plan par chalana Google ki shart ke khilaaf, isliye nahi liya. — *BIE mein:* Hostinger VM par Codex aur VM Claude ke jobs.
- **KHULA** · 24 Oct · chat c010 T371–T374 · Niyam: Prerequisite sirf seedha zaroori, chain nahi; ek alag 'pehle yeh jaan lo' video (5-8 min), topic video mein sirf 1-2 yaad-dilane wale beat; narration lagbhag 6-8 min ek page. — *BIE mein:* 26 Nov se script ke niyam gold namune se tay hote hain; yeh purane niyam aaj kitne lagu hain, jaanchna baaki. — *Aage:* → 0.6
- **BIE** · 24 Oct · chat c011 T379–T380 · Niyam: Padhane ki aatma, 7 kadam: kitaab kya kehti → shabd kholo ('yaani') → kyun → udaharan → nateeja → screen par kya hota dikhe → chhota sawaal. Kitaab ke shabd hi bol dena padhana nahi. — *BIE mein:* Gold namuna (11.6.3) aur script writer skill isi tarah likhte hain; doc 'videos se seekh' (24 Oct).
- **AADHA** · 24 Oct · chat c011 T384, T388 · Vision: Level kitaab ke text se tay ho: MBBS aur Class 9 ka ek hi topic ek gehrai par nahi; dikhana dono ko kushal director jaisa, sirf gehrai alag. — *BIE mein:* Course ka level (jaise neet_11_12) naksha mein ek baar; doosre star (Class 6, PG) par abhi koi test nahi. — *Aage:* → 8.4 · Hissa 2
- **AADHA** · 24 Oct · chat c012 T404 · Vision: Auzaar hona kaafi nahi, unhe sahi tareeke se use karne wale haath bhi chahiye (libraries jod kar BIE unse wahi output banaye). — *BIE mein:* 22 Dec ka istemal register: naye brain ki 114 files mein se sirf 26 asli filmon mein chali; 'jo galti pakdi woh theek' ab code karta hai. — *Aage:* → 5.1, 5.6 · Hissa 2
- **TAY** · 25 Oct · chat c013 T450 · Niyam: Free AI key par sirf namuna (NCERT ya apna text); asli course content ya bachchon ka data kabhi nahi. — *BIE mein:* Aaj bhi: private batches aur data bank kisi AI ko nahi.
- **AADHA** · 25 Oct · chat c013 T454 · Niyam: Reviewer ek pakki quality parat: code checks + doosri company ka reviewer + Navin ka verdict; reviewer lagataar mel khaaye tab Navin sirf namune dekhein. — *BIE mein:* 5 Dec ko script ka blind reviewer hataya; AI review game mein abhi hai; Navin ke verdict namunon par. — *Aage:* → 2.15, 9.2
- **TAY** · 25 Oct · chat c013 T488 · Niyam: Ek section ko poora perfect karne ki zid nahi: BIE poora jodo aur kaam par lagao; asli kitaab ke output mein kami dikhe to us section ka sudhaar tab. — *BIE mein:* Option 2 (21 Dec) bhi yahi: pehle har hisse ka 1-2 paas namuna.
- **ROKA** · 27 Oct · chat c016 T570–T572 · Faisla: Asset aur video seekhne ke kaam mein PR, tests aur licence ki jaanch nahi, jaldi karo (Codex ne likhi cheezein). — *BIE mein:* Baad ka niyam: har nayi library ka licence record aur pin (Build freedom, CLAUDE.md).
- **TAY** · 27 Oct · chat c016 T578 · Niyam: Seekhne ke liye sirf woh YouTube videos jinme AI ka use na hua ho; Gemini app mein (API key nahi). — *BIE mein:* Reference videos ke batch isi tarah.
- **TAY** · 31 Oct · chat c018 T660–T663 · Niyam: Kisi aur (YouTube narrator) ki awaaz clone nahi: bina ijaazat pehchaan ka istemal, adaalaton ke faisle, business khatra; sirf bolne ka andaaz naapo (raftaar, viraam, sawaal par awaaz uthna); clone sirf Navin ki apni awaaz. — *BIE mein:* F-0d: filmein Navin ki apni awaaz mein; abhi film mein Kokoro female.
- **ROKA** · 31 Oct – 1 Nov · chat c018 T667–T668; c019 T673–T674 · Demo: Chatterbox clone demo: Navin ki 12 second recording se clone, pitch 'aur neeche' (paini awaaz); Money v2 demo isi interim awaaz mein. — *BIE mein:* Awaaz ka kaam one-button ke baad tay hua; 30 Nov IndicF5 clone bhi pasand nahi aaya; engine ka faisla Navin ka (B5). — *Aage:* Navin
- **ROKA** · 4-5 Nov · chat c020 T712–T714 · Faisla: Har vishay ka kram: pehle us vishay ki YouTube videos, phir usi ki kitaab, phir agla vishay; economy se shuru; har vishay ki minimum kitaabon ka set aur achhe channels. — *BIE mein:* 18 Nov Sloman economics ruka; 26 Nov se Biology Class 11 par focus.
- **ROKA** · 10-11 Nov · chat c021 T786 · Demo: Blender capillary pilot (ch 20): muscle fibres + capillary + RBC, Cycles render; editable .blend, animated GLB, 2K PBR textures; photoreal biology ka pehla prayog. — *BIE mein:* Biology ke liye baad mein HTML film + AI tasveer + code raasta chuna; Blender render BIE ka raasta nahi bana.
- **NAHI** · 12 Nov · chat c022 T825 · Vichar: Biology look kit: 10 material (wet_tissue, cell_membrane translucent, cytoplasm_gel, plant_leaf_tissue, petal_tissue, muscle_fibre…), make_material(params); sirf CC0/CC BY (BY-SA kahin nahi, 185 manzoor). — *BIE mein:* Repo mein yeh look kit nahi mili; biology ka look ab AI tasveer + code se. — *Aage:* → 2.3 (L.7 ismein mila)
- **ROKA** · 12 Nov · chat c022 T857–T861 · Faisla: Claude Console ke $100 credit BIE engine aur compiler par; GitHub App + ANTHROPIC_API_KEY wala raasta (PR #163) merge nahi kiya, kyunki Navin ki Anthropic key use na karne ka niyam. — *BIE mein:* Anthropic key kabhi nahi (CLAUDE.md); Claude ka kaam Navin ke plan se VM par.
- **AADHA** · 21 Nov · chat c026 T1012–T1021; c028 T1162 · Demo: Awaaz ke prayog: Navin ki recording se Chatterbox clone, Kokoro bole + Chatterbox Navin ki awaaz mein badle, OpenVoice; Q14 ki 5 bhashaon mein dub; studio_revoice --narrator navin bana. — *BIE mein:* Code bana par filmon mein laga nahi; filmein Kokoro female mein; Navin ko clone pasand nahi aaya (1 Dec); engine ka faisla baaki. — *Aage:* → 9.1, 2.3 · Navin: B5
- **AADHA** · 22 Nov · chat c027 T1096 · Niyam: Notes mein script copy-paste nahi: script woh poora gyan hai jo bachche ko dena hai; notes us gyan ko behtar dhang se sajakar dikhane ka tareeka (Campbell Living Book jaisa). — *BIE mein:* 12.6 ke notes (21 Dec) saade card the, tasveer nahi, 7 mein 6 sawaal ek jaise; Living Book star nahi aaya. — *Aage:* → 2.5 (2.12 ismein mila) · Hissa 2
- **AADHA** · 23 Nov · chat c029 T1193, T1205, T1212–T1216 · Vision: BIE isliye banaya ki AI se niyantrit, sateek output nikle, warna prompting hi kaafi thi: niyam sirf is video ke liye nahi, har agli video par lagein; pass output ki khoobi (kyun samajh aaya: kadam-dar-kadam, hilte hisse) doosre vishay mein bhi kaam aaye. — *BIE mein:* 22 Dec ko saabit hua ki kai sudhaar sirf ek video ke liye likhe gaye ('jugaad'); ab niyam: 'anjaan heading par naap ke bina har chapter par chalega mat kaho'; todna-jodna 12.2 anjaan heading par chala. — *Aage:* → 1.12, 8.2 · Hissa 2
- **TAY** · 27 Nov · chat c034 T1491 · Niyam: Kaam pehle se soch kar karo, plan mein khatre aur unke ilaaj pehle likho, taaki baad mein 'yeh meri tab ki galti thi' na kehna pade. — *BIE mein:* 27 Nov ko 9 khatre pehle likhe gaye; par 22 Dec ko 'sirf ek video ka jugaad' wali galti phir hui, isliye ab report mein 'kya sirf us video par chala, kya anjaan heading par naapa' likhna zaroori.
- **AADHA** · 28 Nov · chat c037 T1648–T1649 · Niyam: Verdict teen tarah ka: Pass (namuna bane, notes/games mein jaaye), Pass + sudhaar (sirf naam wala hissa badle; sudhaar tak woh hissa notes/games mein nahi), Dobara (Fail + wajah). Review page par har video ke teen button; sabse kaam ki seekh aapattiyon se. — *BIE mein:* Sudhaar ka raasta bana: verdict job ka line guard (S-12). NIYAM mein verdict ki tables. Review page par Pass/Sudhaar/Dobara button nahi bane. — *Aage:* Heading ka review page (aage 2.13)
- **AADHA** · 29 Nov · chat c038 T1700–T1701 · Niyam: Director ke 9 niyam: haath kuch kare par shakal na badle → kankaal; shakal badle → 5 kadam tasveerein; behe/gire/chamke → pixel; samay beete → kadam + saal label; tulna → dono saath; sawaal → camera us cheez par; galat soch ya andar → cutaway; kirdaar screen par → kuch hile; ek drishya ek tasveer (chehra na badle). — *BIE mein:* Hisse code mein: E2 (pixel + 5 kadam tasveerein), N6 (tulna), F1-T (director table), dikhane_ki_kitaab ka 'kahani' tareeka (ek drishya ek tasveer). Kankaal nahi bana. — *Aage:* → 7.4 · Kankaal tool
- **NAHI** · 29 Nov · chat c038 T1693 · Kabiliyat: Kankaal (haddi-jod): kahani ki tasveer ke aadmi mein kandha, kohni, kalai ke jod; jod ghumane par sirf uske pixel mudein. ₹0, CPU par, video model nahi. — *BIE mein:* Sirf Claude ka demo (dukaandaar; van Helmont v1–v3). REVIEW 1 Dec ke A5 mein yojana; code mein kankaal nahi. — *Aage:* → 7.4 · History/economics ki kahani se pehle
- **AADHA** · 1 Dec · chat c040 T1859–T1860 · Seekh: Niyam do tarah ke hote hain. Jo batate hain Navin kya chahte hain (script jaisi boli, ek duniya ke rang, jo dikhe wahi bola), woh rakho. Jo ginti ya form thopte hain (har line kuch naya, label kitna door, inset mana), unhe kam karo. p4 film mein BIE ki jaanch ne AI se 274 sudhaar karwaye, zyaadatar sirf form bharne ke liye. — *BIE mein:* Baad mein A5 ne ginti hatayi; 'dimaag koi bhi ho' aur Codex ka khula namuna (vm_free_film.py, W6) bane. Saare film niyamon ki is nazar se chhantaai nahi hui. — *Aage:* → 4.7 · Film niyamon ki chhantaai
- **TAY** · 1 Dec · chat c041 T1894 · Niyam: Kaam ka tareeka: Navin 'shanti se socho' kahein to pehle soch-samajh lo, ek kaam theek se poora karo, phir agla. Ek minute mein doc ya file bana dena jaldbaazi hai. — *BIE mein:* Claude ke kaam karne ka niyam; repo ya NIYAM mein likha nahi.
- **KHULA** · 9 Dec · chat c052 T2386–T2387 · Lakshya: Antim pariksha: anjaan chapter, ek button, film + notes + game, Claude ka haath nahi. Paanch shartein: (1) koi 5 filmon ka ausat 8/10 ya upar, koi 6 se neeche nahi (Navin); (2) science mein ek bhi galti nahi; (3) na AI reviewer, na Claude ka sudhaar; (4) heading 30 minute mein, ₹10–20 ek video; (5) notes aur game 3 headings par 8/10. Seedhi: 11.6.3b → Bio ke 3–4 chapter → doosra subject → teesra → antim. — *BIE mein:* 17 Dec se iski jagah Unseen Chapter Challenge (shartein pehle tay, pehli koshish ka nateeja hamesha rakha jaaye). 9 Dec ki yeh paanch shartein repo mein likhi nahi. — *Aage:* → 8.2 · Unseen Chapter Challenge ki shartein tay karte waqt
- **TAY** · 11 Dec · chat c056 T2564–T2565 · Niyam: Quality ki shapath (3 line): (1) padhai ki aatma (pass script ka andaaz, golden film ka dikhana, Living Book) kabhi neeche nahi, behtar ho sakti hai; (2) tez ya sasta badlaav tabhi jab pass filmon aur scripts par naap barabar ya behtar ho; (3) raftaar aur bachat teen tareeke se: kaam dobara na karna, AI ka kaam code ko, kaam saath-saath. Quality ki keemat par kabhi nahi. — *BIE mein:* Yahi baat baad mein S-18 (18 Dec: 'Quality may improve. It must never decline') aur CLAUDE.md mein pakki hui. Teen line wali shapath alag se repo mein nahi.
- **NAHI** · 14 Dec · chat c059 T2730 · Idea: 'Asli khazana model nahi, data aur jaanch hain': model_gateway mein champion-challenger (naya model pehle pass kaam ke jaanch-set par, behtar ho tabhi lage); har run pehle → baad (draft, galti, sudhaar, final) seekh-bhandar mein khud likhe. — *BIE mein:* Champion-challenger code mein nahi. Data bank ki neev bani (#457, #461), par har run ka pehle → baad record nahi. — *Aage:* Data bank (aage L.22)
- **KHULA** · 15 Dec · chat c061 T2820 · Idea (Astra): BIE ki film code hai, isliye ek chapter se Shorts/Reels lagbhag muft ban sakte hain (andaaza: ek chapter → 8 video, 30 Shorts, 15 Reels). Yeh Koncepto ki marketing ka kaam; BIE banana Claude ka. — *BIE mein:* Sirf baat; Shorts banane ka code nahi. — *Aage:* → 8.3 · Production ke baad
- **KHULA** · 15 Dec · chat c061 T2837 · Khoj: Live doubt tutor ka kharcha (Claude ka andaaza): sabse saste model par ~₹0.16 ek doubt, yaani ~₹48 ek student ka mahina; mehnge model par ~₹257. Kam karne ke raaste: doubt bank, 'wahi doubt alag shabd' pehchaanne wala matcher apne server par, chhota jawab, aage apna model. Bachchon ke data par DPDP aur maa-baap ki manzoori zaroori. — *BIE mein:* Sirf andaaza (daam badalte hain); tutor abhi demo. — *Aage:* → 2.6 · Tutor production se pehle naap
- **TAY** · 15 Dec · chat c061 T2818 · Niyam: Claude 'kar raha hoon' kahe to usi baari mein kaam shuru ho aur progress dikhe. (Galti: 16:15 par 'ab shuru kar raha hoon' likha, baari khatam ho gayi, kaam nahi chala.) — *BIE mein:* Claude ke kaam ka niyam; repo mein likha nahi.
- **TAY** · 18 Dec · chat c064 T2904–T2905 · Seekh: Chat mein attach ki gayi file Anthropic ke server par upload hoti hai; AI use tabhi dekhta hai jab khole ya padhe. Isliye private batch ke liye: code sirf hash milaye aur frozen checker chalaye, Claude ko sirf ginti mile; examples, answer key aur raw nateeje seedhe Navin ke paas private file mein. — *BIE mein:* Batch 4 isi tarah chala (FROZEN_B4.json, sirf ginti; nateeje ki private zip Navin ko). Private nateejon ka encrypted archive Navin ki haan ke bina nahi.
- **KHULA** · 18 Dec · chat c065 T2928 · Lakshya: Naye saal (1 January 2027) par production har haalat mein shuru karna hai; kitaab, courses, tools aur library ka kaam uske pehle, par 12 mahine nahi. — *BIE mein:* 22 Dec tak Chapter 11–12 par namune aur test; production shuru nahi hua. — *Aage:* → 8.1 · Namune pass hone ke baad
- **TAY** · 19 Dec · chat c066 T2978–T2981 · Niyam: Blind review ka tareeka: ek chat mein ek heading; teeno file ek saath nahi; har file mein X aur Y alag chune jaayein. Wajah: AI lambi file upar-upar padhta hai. Isi wajah se BIE AI ko poori kitaab ek saath kabhi nahi deta: naksha → har heading/line ka pakka id → chhote jobs. — *BIE mein:* Chapter 12 ke blind reviews (19–21 Dec) isi tarah bheje gaye. NIYAM mein likha nahi.
- **TAY** · 21–22 Dec · chat c069 T3079, T3083 · Niyam: Video se BIE mein badlaav do tarah ka: niyam ya engine jo har chapter par chale (sahi), aur ek video ki list ya jugaad (galat). Har report saaf kahe 'kya sirf us video par chala, aur kya anjaan heading par naap kar dekha gaya'; anjaan heading ke number ke bina 'har chapter par chalega' nahi kehna. — *BIE mein:* 12.6 ke liye SMILES + hisaab ka raasta (#534) niyam ki tarah bana; anjaan heading par naap (aage 1.12) abhi baaki. — *Aage:* Anjaan heading par naap (aage 1.12)
- **KHULA** · 9 Oct · chat c002 T55 · Sawaal: Shuru ke jokhim: kitaabon ka haq (NCERT jaisi kitaab se bechne wala course; vakil se pakka; khule licence, apne notes ya publisher se saajhedari), har chapter ki sahi-galat jaanch ka kharcha, aur bazaar (BYJU'S, PW, Khan). — *BIE mein:* Model training ka daayra vakil se poocha gaya; kitaab se course bechne ka haq alag se tay nahi hua. — *Aage:* → 9.1 · Production aur bechne se pehle (licence Navin ka faisla)
- **AADHA** · 9-17 Oct · chat c002 T57, c004 T146 · Vichar: Claude ke pehle hafte ke sujhaav jo poore nahi bane: coverage benchmark (50–100 asli chapter, har release par kitne % pass aur kyon ruke), Batch API se 50% sasta kaam, teacher ki clone awaaz apne GPU par, chhota learner player (video + quiz + progress). — *BIE mein:* Pass outputs ki jaanch (tests/fixtures/passed_outputs) aur Unseen Chapter Challenge coverage ka chhota roop; Living Book player bana; Batch API aur apne GPU ki awaaz nahi. — *Aage:* → 8.2, L.19 · Unseen Chapter Challenge
- **BIE** · 20-21 Oct · chat c006 T210, T220, T224; c007 T246 · Seekh: Shuru ke kharche ki seekh: BIE ek page samajhne mein ~1.9 lakh token likhwata tha, seedha test ~7 hazaar (25 guna); kharche ka 87% likhwaye gaye output ka; har sudhaar mein poora page dobara (~₹160). Ilaaj: kam aur pakka likhwana (task card), sirf badla hissa dobara ($0.31 → $0.16), photo sirf chitra wale page, har run se pehle balance aur kharche ki seema. — *BIE mein:* Task 043 ka kharche ka pahra (max_inr, preflight, andaaza), TASK_CARD.md, sirf badle hisse ka dobara banna.
- **KHULA** · 24 Oct · chat c012 T397 · Seekh: Banaye kaam ka haq: Bharat ke Copyright Act 2(d)(vi) mein computer se bane kaam ka lekhak woh jo use banwata hai; AI lekhak nahi maana jaata. Isliye insaani yogdaan ka saboot (process record, verdict, niyam) rakhna zaroori. CC BY-SA cheez jodne se poora video us shart mein aa sakta hai; NC/ND kabhi nahi. Kanooni salah nahi, vakil se pakka. — *BIE mein:* Licence gate (Task 046a-L) sirf CC0/CC BY leta hai; process record aur verdict rakhe jaate hain. Lekhak-haq par vakil ki raay nahi li gayi. — *Aage:* → 9.1 · Bechne se pehle vakil (licence Navin ka faisla)
- **TAY** · 25 Oct · chat c013 T477, T493 · Niyam: Ek samay par ek hi Claude session BIE ka code likhe; doosra (planning) session code nahi likhega. Wajah: do session ek saath chale to rebase par force-push ki naubat aayi. — *BIE mein:* Tab se ek hi session code likhta hai; VM ka writer sirf script likhta hai, code nahi. Repo mein likha nahi.
- **BIE** · 26 Oct · chat c015 T553–T555 · Seekh: Render ka asli kharcha: 3 minute ka saada scene ek machine par ~80 minute (27 guna); ek kitaab (300 page × 6–8 min) ~900 machine-ghante, sirf saade blocks par bhi ~₹35,000 ek kitaab, jabki lakshya ₹50–300. Render sabse bada kharcha nikla. — *BIE mein:* Isi se 3 Dec ko film HTML page bani (phone par chalti, render nahi); MP4 sirf copy ke liye.
- **NAHI** · 26-27 Oct · chat c016 T565–T593 · Kabiliyat: Video watcher: YouTube ke links se AI har shot ka card banaye (kya padhaya, level, cheezein, camera, roshni, likha text), code card jaanche, subject ki report bane. Seekh: Gemini app kabhi sirf bole shabd padh kar jhootha card de deta hai, isliye har card mein 'seen_visuals' (frames dekhe ya nahi) zaroori; link par Gemini API frames dekh sakti hai. Channels ki suchi bhi bani (Branch Education, Kurzgesagt, 3Blue1Brown, Nucleus Medical Media, ...). — *BIE mein:* Watcher ka code nahi bana. Claude ne Navin ki di 12 videos (~96 min) se 118 shot cards aur 4 Blender recipes haath se banaye (demo, asset-intake branch). — *Aage:* → P.1 · Reference videos se saanche (aage)
- **ROKA** · 12-18 Nov · chat c022 T793–T863, c023 T864–T887 · Hua: Sloman ka asli nateeja: poori kitaab ke 26 chapter ki narration (314 video, ~55 ghante, sab BIE lesson jaanch pass), 26/26 chapter ke notes aur game, ~217 scene plan (Claude ke workers + ChatGPT ko BIE_HANDOFF.zip), baad mein 3D jagahein. Phir 5 din kaam band raha, cloud workspace saaf hua, 12 Nov ke baad ke ~70 scene plan aur notes/game files kho gayi; narration aur us subah tak ke plan BIE_HANDOFF.zip mein bache. Seekh: har bani cheez turant pakki jagah par. — *BIE mein:* 18 Nov Navin ne Sloman roka. Bacha hissa BIE_HANDOFF.zip mein (repo mein nahi). Pakki jagah ka kaam baad mein vault aur data bank bana. — *Aage:* Navin ki haan par
- **AADHA** · 17-18 Nov · chat c023 T887–T892 · Seekh: Campbell Ch 17 ki jaanch: ChatGPT ne ek hi chat mein ~15 review ke baad haath se banaya; naye session mein wahi prompt fail hua. VPS par ChatGPT ki BIE copy (Attempt 006): samajh pass, script 21/25, director 25/25, scene plan 0/21, notes mein tasveer 0, game 0, video 0; Gemini ka '21/25 video pass' galat tha. Isse chaar niyam: ek hi BIE (GitHub); Navin ki review ko code jaanch banao; har badlaav ke baad Ch 17 dobara chalao; har daava file ke saath. — *BIE mein:* Ek hi BIE aur 'daava saboot ke saath' (7 maturity levels) chalte hain. Ch 17 har badlaav ke baad dobara nahi chalta (pass outputs ki jaanch alag namunon par). — *Aage:* → 8.2
- **AADHA** · 18-19 Nov · chat c024 T921–T928 · Vichar (Navin): Navin ka 'master prompt' (ChatGPT ke saath, 69 tasveeron wala doc): har chapter teen cheezein — Living Book (har sawaal ke 8 hisse), 11 scene ki film, Field Lab game; chapter 15–21 student-sawaalon mein; flywheel (pehle chapters ke 3D, cutaway, game hisse library mein, agli kitaab jaldi); Navin ke 13 niyam. Claude ki jaanch: BIE files lagbhag sab maujood; savdhaani — Anthropic key kabhi nahi, kitaab ki figures learner ko dikhana copyright khatra, screen par kitaab ka naam nahi, 'har subject wahi look' = dhaancha wahi, rang subject se. — *BIE mein:* BIE ka course studio isi par bana (QUESTIONS.md sawaal-suchi, film, khel, Living Book; PR #166–#181). Master prompt khud BIE ka hissa nahi; GPU worker aur library bharne wala tool nahi bane. — *Aage:* Living Book page (aage 2.5 (2.12 ismein mila))
- **BIE** · 22-23 Nov · chat c028 T1132, c029 T1185 · Niyam: Script ka bola vaakya 40 shabd se chhota (upar ki seema; Navin: '40 hi rehne do'); 3 ya kam shabd ka tukda nahi ('tooti tooti lagegi'); naram lakshya: zyadatar vaakya 15 shabd tak, har point mein ek 3–6 shabd ka (teachers ka beech ka vaakya 8–9 shabd). — *BIE mein:* studio_script.py: MAX_WORDS = 40, FRAGMENT = 3 (code jaanch). NIYAM.md mein alag code nahi.
- **AADHA** · 24 Nov · chat c029 T1186–T1187 · Vichar: BIE khud seekhe (self-learning) iska chakra: (1) Navin ka har faisla yaad rahe, (2) baar-baar ki galti se naye niyam ka sujhaav BIE khud de, (3) har badlaav ke baad purani pass jaanch, (4) do tareeke aazma kar behtar rakhna, (5) achhi tasveerein/hisse/scripts almaari mein. AI model BIE se nahi seekhte (training GPU + paisa); BIE niyam, almaari aur naap se seekhta hai. BIE apna code khud badle (VM par AI code) = security faisla. — *BIE mein:* (1) aadha (pass film, SEEKH_LOG, NIYAM), (3) bana (passed outputs), (5) thoda (almaari); (2) abhi Claude haath se karta, (4) nahi. — *Aage:* → 9.2, 4.1, L.25 · Data bank aur verdict record (aage)
- **KHULA** · 25 Nov · chat c031 T1328–T1329 · Sawaal (suraksha): Public repo kisne dekha? GitHub sirf ginti deta hai (kitni baar, pichhle 14 din), naam kabhi nahi. 11–24 Nov: website par 2 view (ek insaan), fork 0, star 0, clone 4,090 (556 jagah se — lagbhag sab apne CI, VM aur cloud session). Navin ko shak tha ki ek 'cinemagic long video' Claude skill BIE se chori hui; skill dekhe bina kehna mumkin nahi. — *BIE mein:* Us skill ka naam/link aane par BIE se milaan baaki. Repo public rakhne ka faisla (Navin) wahi. — *Aage:* → 9.1 · Navin se skill ka link
- **TAY** · 27 Nov · chat c034 T1503–T1504 · Niyam (suraksha): Hostinger ka 'coding AI ko account chalane do' plugin (VPS, DNS, backup, deploy par haath) abhi install nahi: hamare kaam se rishta nahi aur poore account par haath deta hai. Aage chahiye to suraksha faisla Navin ka. — *BIE mein:* Install nahi kiya. Repo mein likha nahi.
- **BIE** · 27 Nov · chat c034 T1494–T1496 · Niyam: VM par har job sikhayi chat ki asli copy se chale (photocopy, asli saaf rahe); job ki copiyan sirf aakhri 5 rakhi jaayein (100 job ~1.5 GB); script, number aur seekh GitHub par (seekh → yaadein file) taaki job ki baatein na mitein. — *BIE mein:* tools/vm_claude.py: KEEP_FORKS = 5; seekh YAADEIN_NEW.md se skill mein PR ke raaste.
- **AADHA** · 28 Nov · chat c037 T1643–T1647 · Niyam (film): Tasveer almaari ab sirf bhandaar nahi, BIE ki yaad: har entry mein kis line ke liye bani, Navin ka verdict aur kyun (pass ya kamzor). Har heading ki almaari notes aur game ke kaam aaye. Copy kabhi nahi. — *BIE mein:* Niyam NIYAM D8 mein TAY. tools/picture_library.py ki entry mein abhi shows, places, file, from, set, note hain; line, verdict, kyun ke khaane nahi. — *Aage:* → A.7 · Entry mein line, verdict, kyun jodna
- **AADHA** · 29 Nov · chat c038 T1716 · Vichar (film): 3D look library three.js par: material settings (SSS, roshni, lens blur, filmic rang, grain) aur satah photos, ek baar bana kar har film mein. Blender sirf ek baar ke kaam. Texture baking, 3DGS, neural relighting baad mein (GPU paisa). — *BIE mein:* bie/brain/scene3d.html (three.js) mein ACES filmic tone mapping hai; poori look library nahi bani. — *Aage:* → 2.3 (L.7 ismein mila) · Look library ka pehla hissa
- **KHULA** · 2 Dec · chat c044 T2021 · Seekh (shartein): Do Claude account sirf limit se bachne ke liye: Anthropic ki shartein account share aur 'systems ya protective measures bypass' mana karti hain, isliye aisa chalana shartein todna maana ja sakta hai. Pehle Anthropic se poochhna (Claude lawyer nahi). Chat copy doosre account nahi jaati, skill jaati. — *BIE mein:* Navin ka faisla (paisa, shartein) baaki; register mein Anthropic ka jawab nahi. — *Aage:* → 9.1 · Anthropic se poochhna
- **NAHI** · 2 Dec · chat c043 T1966–T1970 · Vichar: Film dimaag ke liye apna chhota model baad mein: data pass headings se (kitaab line + script, scene plan, bhara form, tasveerein + jagah; rad film aur sudhra roop ki jodi sabse keemti; heading ~50 udaharan). Pehle vyakaran, blocks aur Codex imtihaan; model 100+ pass headings ke baad. — *BIE mein:* Disha (ROADMAP 17 Dec #12 fine-tune bhi). Koi model nahi sikhaya. — *Aage:* → L.23 · 100+ pass headings ke baad
- **AADHA** · 8 Dec · chat c051 T2358 · Kabiliyat: Almaari = library + librarian: har cheez (tasveer, saancha, icon, 3D, aawaaz, misaal) ek card format mein; tez index Hindi/English/Hinglish naam se; har badlaav naya version; verdict aur sudhaar card par; librarian bataye '14 chahiye, 11 hain, 2 milti-julti, 1 nayi'. — *BIE mein:* Tasveer card (bie.picture-card/1) aur pehli shelf bie/brain/almaari/chitra/11.6.3a bani (PR #339 #340). Baaki kism ek format mein nahi; index aur librarian nahi. — *Aage:* → A.7 · Ek card format + index
- **KHULA** · 9 Dec · chat c052 T2414; c053 T2428 · Vichar (awaaz): Awaaz ka lehja line ke kaam se: sawaal par aakhir upar aur thehrav, naya shabd dheere aur zor se, exam line pakki, misaal baatcheet jaisi. Awaaz ki almaari: har lehje ke 2-3 namune; Navin se 13 namune (5-10 s, shaant kamra, har line do baar) maange. — *BIE mein:* Abhi Kokoro; lehja nahi. Navin ki 6 min recording (11.6.3a) aayi thi; 13 namune aane ka record register mein nahi. — *Aage:* → A.2, 9.1 · Namune aayein to lehja
- **TAY** · 9 Dec · chat c053 T2462 · Seekh (kaam ka tareeka): Kai PR saath chal rahe hon aur har ek STATUS badle to har merge ke baad takraav aur 40 min CI. Isliye code PR mein STATUS/SEEKH_LOG nahi; status merge ke baad alag docs PR. — *BIE mein:* Chat mein tay (9 Dec). CLAUDE.md ka aam niyam 'STATUS usi PR mein' hai; yeh apvaad repo mein likha nahi.
- **TAY** · 10 Dec · chat c054 T2496–T2498 · Vaada: Signal-to-noise (Navin: 'signal to noise ratio bahut ho gaya'): beech ke status messages, lambi reports, transcript dhoondhna aur docs ke chhote PR band; message sirf tab jab film dekhne layak ho ya Navin ka faisla chahiye; docs aakhir mein ek PR. — *BIE mein:* Chat mein vaada (10 Dec). 17 Dec ka report niyam (CLAUDE.md) isi disha mein.
- **NAHI** · 13 Dec · chat c059 T2728 · Vichar: Tezi ke bade raaste (quality gire bina): (1) likhwao nahi, chunwao: code 20 kachche roop banaye, AI padh kar chune aur sudhaare; (2) ek naksha, teen roop: heading ki samajh ek pakka naksha (tathya, kaaran-chain, sankhyaein, galatfehmiyan, exam points, kya dikhana) se film, khel, notes code banaye; (3) kaarigar aur ustad: chhota tez model kachcha, code jaanche, bada model sirf galti wala hissa; (4) almaari har kitaab ke saath badhe. — *BIE mein:* Chat mein disha (13 Dec): 'abhi se' wale kaam (code faisla likhe, kaam baanto, assembly line) chale; yeh chaar bade raaste kitabon ke kaam ke baad. — *Aage:* → 3.2, 2.2 (L.27 ismein mila), L.19, A.7 · Kitabon ke kaam ke baad
- **NAHI** · 13 Dec · chat c059 T2738–T2740 · Kabiliyat (khel): Khel ki haazri register: script ke har point ke saath kitaab vaakya pehle se (11.8-k9 → p016-i2); maker har sawaal par point tag kare; code ginta — chhoota point maker ko wapas, ek point ek tarah do baar band, zaroori point kam se kam do alag round mein, challenge mein ansikhaya nahi. — *BIE mein:* Chat mein sirf baat (Navin ki haan ke baad banana). bie/brain/khel.py mein point-coverage jaanch nahi. — *Aage:* → 2.4, 9.1 · Navin ki haan
- **NAHI** · 15 Dec · chat c061 T2802 · Niyam (vichar): Naya VM, naya plan ya model ka naya version: pehle 'demo class' imtihaan — golden heading (11.6.3) ki script, film, game banaye; passed namunon, code jaanch aur blind A/B se mile tabhi kaam. Level teen cheez se: model naam+version pakka, BIE files (skills, niyam, yaadein, gold), baad ki jaanch. — *BIE mein:* Chat mein sujhav (15 Dec). Naye dimaag ki pravesh jaanch (baat) isi disha mein; VM/model version par apne aap imtihaan nahi chalta. — *Aage:* → A.5 · Doosra VM aane par
- **NAHI** · 15 Dec · chat c062 T2852 · Vichar: BIE ki film Navin ki apni live online class mein: rokna, zoom, highlight — sabse jaldi kaam aane wala 'device'. — *BIE mein:* Chat mein sujhav (Astra review ke jawab mein, 15 Dec). Player mein aisa class mode nahi bana. — *Aage:* → P.1
- **NAHI** · 19 Dec · chat c066 T2957–T2958, T2968 · Vichar: Makers (writer, planner) BIE ka code padh kar format samajhne mein samay lagate hain (t1c: chhaya_film.py 10 baar padha). Ilaaj: har kaam ka chhota 'format card'; turn log se pehle dekhna ki maker kya dhoondhta hai, card wahi par. — *BIE mein:* Turn log mein khoj ke shabd aur jagah (PR #514); format card abhi bana nahi. — *Aage:* → 3.2 · Format card ki pehli copy
- **NAHI** · 20 Dec · chat c067 T3024 · Vichar (Navin): Navin ka idea: pehle sab banne do (script, phir film, game, notes saath), phir poori heading ki EK jaanch; sirf galat hissa theek ho; har pakki galti code-jaanch bane; script ki sasti code-jaanch likhte waqt hi (warna galti teeno mein jaati). — *BIE mein:* ROADMAP 21 Dec raaste ka kadam 9 (poori heading ek saath jaanch); abhi har kaam ke baad alag review rounds. — *Aage:* → 2.9 · 12.4.2 raaste mein kadam 9
- **NAHI** · 21 Dec · chat c068 T3055 · Vichar: PYQ har star ke hisaab se: NEET/JEE/UPSC par PYQ; Class 10/12 par board papers aur CBSE sample paper; Class 6-8 par kitaab ke abhyaas, NCERT Exemplar, learning outcomes, olympiad (NSO) — 'us bachche ki pariksha kya maangti hai'. — *BIE mein:* Chat mein jawab (21 Dec). BIE mein PYQ lab NEET ke liye; chhoti classes ke srot jude nahi. — *Aage:* → 8.4, 2.8 · Doosre star ke course par
- **ROKA** · 8-17 Oct · chat c000 T3, T11–T25; c001 T29–T47 · Niyam (purana): Task 036 ka Codex tareeka (Oct shuru): Codex ke liye runbook (phases 0-9); merge sirf 'MERGE APPROVED FOR PR 29 HEAD <sha>' par; har Codex report chat mein paste, Codex ko sirf Claude ka likha; galti par Codex ruke, retry/skip/kamzor test se chhupaye nahi; debug logs public repo mein sirf zaroorat par; do baar fail = asli problem; D1-D8 likhit faisle. — *BIE mein:* 19 Oct se Claude khud PR merge karta hai (CLAUDE.md). Jo bacha: laal check ki jaanch, kabhi chhupana nahi; CI-2 aur FR-1 rerun niyam; sealed-review ki nayi rasmein nahi.
- **TAY** · 24-25 Oct · chat c013 T450, T466 · Niyam (suraksha): Free Gemini key par sirf namuna content (NCERT ya apna text) — kabhi asli course content ya student data nahi; wajah: data wapas nahi aata, aadat ka khatra, copyright sawaal. — *BIE mein:* Baad mein reviewer Codex/VM Claude par gaya (#84). 17 Dec ka niyam (naya sensitive data, student data sirf private) isi disha mein.
- **TAY** · 24 Oct · chat c011 T380–T381 · Faisla (suraksha): Speech model ke liye Claude.ai Settings → Capabilities mein network domains (huggingface.co, *.hf.co, pypi.org, files.pythonhosted.org) maange; Navin ne 'all domains' khol diya. — *BIE mein:* Navin ki account setting (24 Oct). Workspace ka shell phir bhi allowlist proxy se chalta hai.
- **AADHA** · 26 Oct · chat c017 T607 · Niyam (vichar): Reference video se frame hu-ba-hu copy nahi (sirf ek shot sikhata, kaam unka); 'shot ka dhaancha' seekho — concept, shot type, camera chaal, timing/raftaar, hisse, gehraai/roshni ka level; rang, aakaar, design BIE ke apne. Code dono ko naape (shot lambai, motion, objects, camera, frame bharav, rang) → kami suchi; har video ke 2-3 shot. — *BIE mein:* Claude ka tareeka (26 Oct); reference video shot cards (demo) isi se bane; BIE ka apna niyam ya code nahi bana. — *Aage:* → P.1
- **TAY** · 11 Nov · chat c021 T768–T769 · Seekh: Gemini/ChatGPT ka seedha raasta BIE ki jagah nahi: ChatGPT ka Campbell Biology ch 1 output (17 min, 45 scene) — 2-3 English kitabi vaakya, dhundhli line, gole + dabbe, gpu_render_verified false; Gemini ke daave bina naap ('Netflix level', 70% kam, error 0%). Kachcha maal kaam ka: naye subject ki suchi, 3D starter code, interactive_parameters → game slider. Niyam: 'naya subject = nayi library, nayi machine nahi'; BIE format nahi badlega. — *BIE mein:* Chat mein tay (11 Nov). K118 purana dikhane ka engine; har vishay ki library BIE mein jud rahi hai.
- **TAY** · 10-11 Nov · chat c021 T769–T779 · Vaada: Plan ki limit lage to reset ke waqt khud wapas aane ka scheduled task lagana (galti: 5 Nov raat limit ke baad workers dobara chalu nahi hue, kaam 5 din ruka). — *BIE mein:* 10 Nov raat 12:35 ka wake task laga. VM ke chapter job limit par ruk kar khud aage chalte hain.
- **AADHA** · 26 Nov · chat c033 T1396 · Vaada: Script writer ki yaad bachane ke liye PreCompact hook: chat simatne se pehle 'jo seekha yaadon mein likh do'; har script aur verdict ke baad yaadein.md. — *BIE mein:* yaadein.md aur har job ka YAADEIN_NEW.md (reviewed PR se skill mein) bane; PreCompact hook repo mein nahi bana (.claude mein sirf skills). — *Aage:* → 0.6
- **TAY** · 22 Dec · Navin, 22 Dec 18:23 · Niyam: Lambi cheez (jaise is session ki chat PDF) tukdon mein, dhyaan se poori padho — upar-upar se nahi; baad mein 'achhe se nahi padhi' kehne ki naubat na aaye. PDF sambhal ke rakho: sara record isi mein hai. — *BIE mein:* 23 Dec tak PDF ke saare 71 hisse (T0–T3114, pdfinfo se 1,507 panne) ke 2,196 items ek-ek padh kar register se milaye: 1,915 pehle se the, 236 sirf jaankari, 45 naye (H10 mein). PDF Navin ke paas rehti hai, repo mein nahi. — *Aage:* Har lambe material par (kitab, course, chat)
- **TAY** · 23 Dec · Navin, 23 Dec 08:54 · Niyam: Jab bhi kaam rukoge, register aur uski har suchi har tarah poori ho; aadhi chhod kar 'ho gaya' nahi kehna. — *BIE mein:* 23 Dec: chat ki ek-ek jaanch, naye items, aur register ki andaaze wali jagah (andar ke helper, chhote kadam, kaun bulata) poori karke hi report. — *Aage:* Har register update
- **TAY** · 22-23 Dec · Claude, 23 Dec · Seekh (galti): 22 Dec ko Claude ne kaha 'hisse 1–35 ke items ek-ek register se mile' — poora sach nahi tha: khaas kism ke 915 items (vision, faisle, niyam, vaade, demo, galti, maang) sirf computer ki shabd-milaan se jude the. 23 Dec ko saare 2,196 ek-ek padhe aur har ek ka faisla likha. — *BIE mein:* Har item ka faisla (pehle se / naya / jaankari) ek log mein, naam ke saath; 0 chhoote, 0 dohraaye. — *Aage:* Report mein 'kaise naapa' saaf likhna
- **TAY** · 24 Dec · Navin, 09:51 · Vichar: Mote taur par do hi kaam: (1) har vishay ki padhai ka tareeka best karna, naye features aur experience ke saath (gehrai tak jaana, khud chhoona, shart badalna, tutor): film pehle final, phir game aur Living Book notes; (2) inhe tez aur kam kharche mein karna. — *BIE mein:* Claude ne haan kaha, ek baat jodi: dono ke neeche neev hai, sahi hona (har vishay ki jaanch) aur BIE ka khud banana (12.6 isi par fail hui).
- **KHULA** · 24 Dec · Navin, 09:57 · Vision: Kaam narrow karke final output, aur usi se poore BIE ka bada lakshya: chapter dar chapter, har chapter ki har heading end to end, abhi tak ki har kshamta ke saath; us chapter ka kitaab aur courses ka kaam, research aur saancha kit usi chapter ke andar, taaki kaam chhota rahe; har chapter ka fayda poore system ko. 50 chapter (research aur prayog samet) se BIE ka poora production system aur vision ki har kshamta; vishay baari-baari: Biology, Physics, Chemistry, Economics, Geography, Maths, History, Polity. Token kharch manzoor, haath mein end product. — *BIE mein:* Claude: tareeka sahi. Aaj ke rate par ek chapter ~35% hafta, 50 chapter ~20 hafte ka plan, isliye har chapter pichhle se sasta hona chahiye; kuch anjaan chapter imtihaan ke liye alag; har naye vishay ka pehla chapter mehenga. Claude ka sujhaav Biology Chapter 12 tha; Navin ne 13:57 par chuna: Physics Class 11 Chapter 2, Motion in a Straight Line (NEET/JEE level). — *Aage:* → 8.1, 9.1 (pehla chapter), 3.5, 8.2 · Pehle chapter ka naap
- **AADHA** · 24 Dec · Navin, 10:02 aur 10:05 · Faisla: Final output ka review do AI se, ChatGPT aur Gemini: padhane ka tareeka achha hai ya nahi, jiske liye bana use samajh aayega ya nahi; aur jo bana woh wahi feel aur experience deta hai ya nahi. Content Navin khud dega, BIE ki key se nahi ('yeh tumhara kaam nhi hai'). Shuru ki kuch headings ke final output Navin khud jaanchega, usse paimana aur saaf hoga. — *BIE mein:* Claude ke 8 sawaal: samajh 5 (bola wahi dikha; kya badla, bacha, kaise, kyun; zero se samjhe; kaaran aur naya example; galat samajh nahi), feel 3 (golden jaisa jeevant; saaf; khilona ya slide jaisa nahi). Shuru ki headings par AI ke jawab Navin ke verdict se milane hain; har heading ka packet (film MP4, script, 8 sawaal) Claude banaye. Packet aur milaan abhi nahi bane. — *Aage:* → 8.6, 9.2 · Pehle chapter ki pehli heading se
- **KHULA** · 24 Dec · Claude, 10:12 · Niyam (vichar): Ek heading ke lens se kaam ke 3 niyam (Claude ka sujhaav): register sirf naksha, har heading par sirf wahi uthe jo us heading ke final output ke liye zaroori ho; har sudhaar general, sab vishayon ke liye; har galti ka pata likha jaye (script, model, tasveer ya film engine), taaki nayi kitaab par galti dhundhna aasaan ho. Har heading ke ant mein chhoti report: kya bana, kya fail, kahan sudhara. — *BIE mein:* Navin ka sawaal tha 'theek rahega hai na'; Claude ne haan kaha. Astra ko ek round ke review ke liye message diya (10:32). Navin ki pakki haan baaki. — *Aage:* → 9.1, 0.7 · Astra ke review ke baad
- **KHULA** · 24 Dec · Navin, 10:22 aur 10:29 · Lakshya: 8 January (15 din) tak maksad paana: 'ek din mein 3 chapter bhi kar lenge to ho jaaega'. Aage ke kaam ke liye Astra se review lena ya nahi. — *BIE mein:* Claude: guarantee nahi. Aaj ke rate par 3 chapter roz matlab roz poore hafte ka plan aur Navin ke 8–10 ghante filmein dekhna; isliye pehla chapter final karke asli naap, phir naap se agla andaza. Astra se ek round ka review (naya plan nahi), message Navin ko diya. — *Aage:* → 3.5, 8.6, 9.1 · Pehle chapter ke naap ke baad
- **TAY** · 24 Dec · Navin, 12:30 · Faisla: Safety check ka kaaran (naya VM stage saancha VM ke writer ke niyam badalta hai, security ka badlaav, jiski alag haan Claude ne nahi li thi) aur PRs ke badlaav samajh kar: 'ok then merge them' (PR #554 se #557). — *BIE mein:* #554, #555, #556 12:30 ke baad merge; #557 apne checks hare hone par. VM job m1-saancha-1242 nahi chala: Navin ne sirf PR ka naam liya.
- **TAY** · 24 Dec · Navin, 13:01 · Faisla: VM job saancha chalane ki haan ('m job saancha bhi kar do'), aur saancha ek baar dikhane ki maang. — *BIE mein:* VM job m1-saancha-1242 chala: BIE ke writer ne 12.4.2 (ETS) ka model khud likha; Claude ke model se 6 mein 6 kadam aur 6 mein 5 ginti mile (fark sirf aadhaar: 2H⁺ prati ½O₂); 20.8 minute. Page 'BIE ka pehla model' Navin ko bheja.
- **TAY** · 24 Dec · Navin, 13:57 · Faisla: Register ke page mein sirf 'Amino acid ka hissa' mila, m1 jaisa saancha nahi. Pehla chapter Physics ka 'Motion in a Straight Line' hoga. — *BIE mein:* Saancha ka page alag se bheja. Pehla chapter: Physics Class 11 Chapter 2 (keph102); level card par Class 11 NEET/JEE.
- **AADHA** · 24 Dec · Navin, 14:01 aur 14:20 · Sawaal: Kitabon ki PDF pehle de chuka hun, is chapter se juda kitaab ka kaam kuch kiya hoga; phir zip (keph1dd_1.zip) dobara bheja. — *BIE mein:* Pichhle session ki files ab nahi thi. Zip mein keph102 (14 page) sahi; keph105 se aage (105, 106, 107, A1) toote. Samajh: ph1 level check par ruka → PR #559 → ph1b mein 2.4 aur Summary chhoote → PR #561 → ph1c sahi (7 hisse, 19.9 minute). — *Aage:* → 8.1 (agle chapter ki PDF) · Toote chapter Navin dobara bhejein jab unki baari aaye
- **BIE** · 24 Dec · Navin, 14:35 · Vision: Physics ki film bhi aisi ho: misaal, kahani, analogy; jisne kuchh bhi nahi padha woh bhi content se samajh jaaye, aur pro level tak pahunche. — *BIE mein:* NIYAM S-19 (PR #559) aur writer ki skill mein 'Physics: shunya se pro level' (PR #562); 2.1, 2.2, 2.4 ki scripts isi par likhi gayi.
- **TAY** · 24 Dec · Navin, card (14:3x) · Faisla: Level: Class 11, NEET/JEE. VM job mein 'level' khaana jodne ki haan (security ka badlaav). — *BIE mein:* PR #559 merge: tools/codex_vm.py mein 'level' (sirf jaane-pehchaane profile, sirf kuch sections), 3 test.
- **AADHA** · 24 Dec · Navin, 14:40 · Vision (film): Physics film ka poora vision (Astra ka likha, Navin ki taraf se), pass tab jab bachcha agla hissa dekhna chahe; 'Is message ko lekar koi naya roadmap, research cycle ya alag bada project shuru mat karna. Ise existing vision aur acceptance criteria mein shaamil karo… Hamari chapter dar chapter wali strategy jaari rahegi.' — *BIE mein:* NIYAM PH-1 (PR #559); script wala hissa skill mein (PR #562). Film engine (graph ke saath chalti chaal, strobe, axis, data se teer) abhi nahi bana: sirf utna jo heading maange, script ke verdict ke baad. — *Aage:* → 7.1, 2.3 · Pehli Physics film
- **AADHA** · 24 Dec · Navin, 14:43 aur 14:45 · Vichar (film): Pehle se bani kshamtayein ginayi (Mitchell ki duniya, mitti ka prayog, cutaway, ATP synthase, dam turbine, paani ka bahaav, todna-jodna, icons, bulbule, motion graphics, SAM se kaatna, jet engine jaisa andar): 'tumhare paas sara data hai, ab decide kar sakte ho'. — *BIE mein:* Claude ne tay kiya: Physics film inhi kshamtaon par bane (graph aur bridge pehle se), naya engine sirf us heading ki zaroorat par. — *Aage:* → 7.1, A.7 · Pehli Physics film
- **AADHA** · 24 Dec · Navin, 14:56 · Vision (film): Agarbatti ke dhuen (golden film) jaisa vision apne paas rakhna hoga; 'ab lag jaao kaam pe hoping the best'. — *BIE mein:* Naksha ph2b: 4 filmein (2.1–2.4), 28.6 minute. Gati model (PR #560) chaal ke sahi number deta hai. Film abhi nahi: pehle script par verdict. — *Aage:* → 7.1, 2.3 · Pehli Physics film
- **TAY** · 24 Dec · Navin, 19:07 aur 19:09 · Sawaal: Script kis writer ne likhi (naya ya lean); dono se likhwao; doosri AI se review ke liye kya message; script ke saath ki cheezen bani ya nahi. — *BIE mein:* 2.1 dono writer se: B naya (ph3, 104 kadam, 1.21 crore token, 32 minute), A lean (ph3c, 35 kadam, 23 lakh token, 25 minute); naam chhupa kar bheje. Review ka message diya. Saath ki cheezen (tags, film, khel, notes) abhi nahi, pehle script par verdict.
- **BIE** · 24 Dec · Navin, 20:03 · Faisla: ChatGPT (Astra) ka review: 'Script B selected as the teaching and storytelling reference. Scientific approval pending corrections in 2.1-k6, 2.1-k7 and the visual instructions of 2.1-k8… No complete rewrite required.' B 8.1, A 7.5. — *BIE mein:* Saari sudhaar baatein fix job ph3f mein (24 mein 22 likhi lines badli, line guard theek): bridge 0/20/30/50 s, −20 aur −180 km/h, 4.5 m, ÷3.6, 4 minute, takkar naram, speed aur velocity alag. Seekh writer ki yaadon mein (PR #563).
- **BIE** · 24 Dec · Navin, 20:07 aur 20:23 · Seekh: Gemini ka review bhi (B 8.2, A 7.0). 'Technical sudhaar alag cheej hai, mera review doosre najariye se jyada hoga; technical review ke liye Gemini aur Astra ka review hi bata sakta hai.' — *BIE mein:* Gemini ki baatein bhi ph3f aur yaadon (PR #563) mein. Bantwara: vigyan ki jaanch do AI, padhane aur feel ki jaanch Navin.
- **TAY** · 24 Dec · Navin, 20:49 · Sawaal: Science na padhe dost ke liye do PDF, Script A aur Script B: sirf heading aur bolne wala hissa, lagaatar. — *BIE mein:* Dono PDF bheje.
- **AADHA** · 24 Dec · Navin, 21:42 · Faisla: Pichhli A aur B dost ko padhwayi: dono samajh aayi, dost ka verdict B, 'shayad mera bhi verdict B hi hai'. Lean ko bhi B ke paimane par laana, agar kharcha ghatana zaroori ho. — *BIE mein:* Navin ka pakka verdict baaki (sudhari hui B page par). Aazmaish 2.3 par: naya writer, naya + kitaab ki lines file mein, aur lean; andha review Navin, dost aur do AI. — *Aage:* → 3.1, 8.6 · Pakka verdict aur aazmaish ka nateeja
- **AADHA** · 24 Dec · Navin, 21:52 · Faisla: 'jo haan aajmao': 2.3 par do aazmaish, aur 2.4 naye writer se. — *BIE mein:* 2.4 bani (ph5): 51 minute, 141 kadam, 1.45 crore token, bolne mein ~50 minute; BIE ki 1 chhoti galti (aakhri hisse ki line shuru ka sawaal hubahu dohraati), fix review ke saath. 2.3 ki teeno scripts bani (25 Dec, har ek 84–92 lakh token: lean ki bachat 2.3 par nahi dikhi); X, Y, Z naam se PDF aur md Navin ko, AI ke liye review ka message bhi; kaun kiska, verdict ke baad. BIE ki jaanch ki ek galti theek (PR #565: ikai aur chinh English nahi). — *Aage:* → 3.1 · Teeno 2.3 scripts ka andha review
- **TAY** · 24 Dec · Navin, 23:02 · Haal: 'hello'. — *BIE mein:* Jawab: 2.3 ki teeno scripts taiyaar aur bheji, kharcha teeno ka lagbhag barabar, PR #565 ki baat; Navin se do verdict chahiye (2.1 ki sudhari B, 2.3 ke X/Y/Z).
- **BIE** · 25 Dec · Navin, 08:49 · Seekh: Astra ke do review (ek saathi session, ek bilkul naya session) aur unke do page: dono ne Y chuni (8.5 aur 8.6; X 8.1 aur 8.1; Z 7.9 aur 8.2); Z mein exam ki gehrai sabse zyada par k11 ki galti ('us pal acceleration zero hota toh gend wahin tiki reh jaati'). — *BIE mein:* Claude ne Y k6, k7, k12 aur Z k11 script mein khol kar jaanche: reviewer sahi. Har heading wali seekh writer ki yaadon mein (PR #567, project ki yaadein.md bhi): disha pehle, m/s aur m/s², average aur ek pal, khadi tangent nahi, ek pal ek samay nahi, sawaal ke baad ruko.
- **AADHA** · 25 Dec · Navin, card (09:xx) · Faisla: Kaun kiska: 'Abhi batao'. Y ke sudhaar: 'Aapke verdict ke baad'. — *BIE mein:* Key khola: Y = naya writer jaisa hai (ph6a, production), X = naya + kitaab ki lines file mein (ph6b), Z = lean (ph6c). Production mein badlaav nahi. Y ki fix job (dono review ke 7 sudhaar, S-12 line guard) Navin ke 2.3 verdict ke baad. — *Aage:* → 8.1, 3.1 · Navin ka 2.3 verdict, phir Y ki fix job
- **AADHA** · 25 Dec · Navin, 10:23 · Faisla: '2.3 par mera verdict bhi Y hai with sudhaar and lean writer ki khoobi'. — *BIE mein:* Fix job ph6f (Y ki 30 lines, S-12 line guard): dono review ke sudhaar aur lean ki teen khoobiyan (do ramp: barabar badlav alag samay; chaaron sign ke jode, minus velocity aur plus acceleration ke saath dheema hona; plus-minus area ka hisaab, 2.4 ka tikona sawaal khula). Recap pehle (B3) aur figure 2.4 (S-10) rakhe. — *Aage:* → 8.1 · Navin ka verdict sudhari Y par (page)
- **TAY** · 25 Dec · Navin, 10:23 · Faisla: '2.1 ki sudhari b passed'. — *BIE mein:* 2.1 ki script (ph3f) FOUNDER ACCEPTED: Physics ki pehli pass script. Chhaya aur film Navin ki Astra wali baat ke baad.
- **AADHA** · 25 Dec · Navin, 10:23 · Faisla: 'Lean naye writer jitna achha lage yeh prayog kar sakte ho but lean writer naye writer ki quality par bhi aaye aur cost 2.1 ki tarah dramatically bahut kam kare to fayda hai'. — *BIE mein:* NIYAM S-18 mein shart likhi: lean tabhi jab quality naye writer jitni aur kharcha bahut kam (2.1 par −81 %). Agla lean prayog abhi bana nahi. — *Aage:* → 3.1 · Lean ka agla prayog
- **AADHA** · 25 Dec · Navin, 10:23 · Vichar (awaaz): Apni awaaz ki recording bheji (Script X padhte hue), taaki film ke tutor aur living book ke teacher ki awaaz par kaam ho sake. — *BIE mein:* 24.8 minute, 48 kHz mono, clipping lagbhag nahi; sirf Claude ke private folder mein (repo, kisi AI ya CI mein nahi). VM par clip ka raasta pehle se: ek-baar ka upload page (10–30 s clip, Navin khud chalata hai). — *Aage:* → 2.3, 9.1 · Awaaz ka plan film ki baat ke baad
- **KHULA** · 25 Dec · Navin, 10:23 · Vichar (film): Astra se ek baat chal rahi hai; film banane se pehle woh bhi dikhayenge. — *BIE mein:* Film ka kaam (2.1 ki chhaya aur film) us baat tak ruka. — *Aage:* → 7.1, 8.1 · Navin Astra wali baat dikhayenge
- **KHULA** · 25 Dec · Navin, 12:34 · Vichar (film): Do YouTube shorts (kursi + pankha = helicopter; escalator ki seedhiyan) aur Astra se baat: ek baar bani 3D duniya jiske har hisse ko chhoo kar ghuma sakein, conditions badal sakein; film, game, living book aur tutor usi ko chalayein; code duniya jode; 2D, 2.5D ya 3D zaroorat ke hisaab se; alag bada project nahi. Aur: player mein AI tutor, aur 50 chapter par apna model kin kaamon ke liye. — *BIE mein:* Claude ki raay Navin ko: duniya ka dil model hai (gati jaisa: har cheez ka id, haalat, niyam), 3D sirf dikhane ka ek tareeka; BIE ke paas three.js (film_3d.py, scene3d.html) aur kadam 2.3 pehle se. 2.1 ke liye sujhaav: ek chhoti 3D duniya code se, gati model chalaye, camera = dekhne wale ki jagah (frame of reference). Navin ka jawab baaki; tutor aur apne model ki baat agla point. — *Aage:* → 2.3, 7.1 · Navin ka jawab 3D duniya par
- **AADHA** · 25 Dec · Navin, 13:17 aur card · Faisla (film): Kya duniya BIE ka code banayega; photo kaatna-hilana band hoga kya; 3D kitna samay lega; dono tareeke ya blend (baandh jaisa), ya 3D sirf game, notes aur tutor mein. Card: 'Pehle chhota namuna, dono tareeke (Recommended)'. — *BIE mein:* Jawab: BIE ka code banata hai (three.js), photo tareeka rehta hai, blend line ke hisaab se (photo, 3D, 2D). Rail duniya PR #572 (gati model se har frame par train). 2.1 ki chhaya ph7 (6 hisse); hissa d (k6) aur e (k7, k8) abhi ke tareeke se (ph8d, ph8e) aur 3D ke saath (ph9d, ph9e); andha. — *Aage:* → 7.1, 2.3 · Andha namuna k6 aur k8
- **AADHA** · 25 Dec · Navin, 13:29 · Vichar (film): Film ke tutor ke liye bhi 3D sahi; 3D biology samjhane mein kharab laga; physics, geography, history, polity mein bolte kirdaar badhiya, emotions ke saath; nahi to motion graphics, effects aur icons hain hi; 'mai to just baat kar rha hun order nhi de rha'. — *BIE mein:* Claude ki haan: 3D wahan jahan behtar samjhaye; 2 Dec ke 3D kirdaar Navin ko nahi jache the, isliye bolta kirdaar alag namune se pehle. — *Aage:* → 2.3, 7.1 · Kirdaar-namuna
- **AADHA** · 25 Dec · Navin, 14:04 aur 14:08 · Vichar (film): YouTube short: 'is video mein aadmi dekho kaisa achha lag rha hai'; video file bheji (kursi aur pankhe se helicopter). — *BIE mein:* Claude ne frame dar frame dekha: Bharatiya chehra, sahi anupaat, narm roshni, chehre ke bhaav, kahani mein shaamil, ek hi kirdaar; BIE ke CC0 low-poly log isse peeche. — *Aage:* → 2.3, 7.1 · Kirdaar-namuna
- **AADHA** · 25 Dec · Navin, 14:13 · Faisla (film): Kirdaar-namuna: 'ok haan hai but render na krne pade vm par bhi ban jaaye aur blender jitni capability rakhta ho; blender ko use krke aisa krna jo hum vm par bhi kar sakein, jaldi bhi kar sakein aur rendering bhi na krni pade'. — *BIE mein:* Raasta: Blender (bpy, bina screen) se kirdaar (MakeHuman/MPFB, core assets CC0), haddiyaan, bhaav, chaal; roshni ek baar bake; .glb phone par three.js mein live. Seema: Cycles jitna nahi, Eevee ke kareeb; player mein live 3D jodna; VM par Blender job ke liye Navin ki security haan. k6/k8 namune ke baad, pehle cloud workspace mein. — *Aage:* → 2.3, 7.1 · Kirdaar-namuna
- **AADHA** · 25 Dec · Navin, 16:40 · Seekh: 'itne basic kaam ... tumne ab jode hain kya'; films, games, living book banane hain phir bhi bhaagna, jaana, aana, failna, judna, tootna, dabna jaisi basic kriyaon aur physics prakriyaon ke baare mein kabhi nahi socha. — *BIE mein:* Claude ne chook maani aur naapa: PR #573 ke baad bhi 2.1 ki 62 'aana-jaana' lines mein se 15 E8 nahi pehchanta (gayi, behta, chakkar lagati, badal rahi, dheemi hoti); 'dabna' bhi nahi. Asli kami: E8 chhaya ki kriya nahi padhta; do alag kriya kosh. Raasta: chhaya ki kriya, ek kosh, roop code se, chapter se pehle taiyaari ki jaanch. — *Aage:* → 4.1, 7.1 · Kriya ek kosh aur taiyaari ki jaanch
- **AADHA** · 25 Dec · Navin, 16:55 · Seekh: Kitabon aur courses wale kaam mein kya kiya tha yaad hai; saancha-kit isiliye roki thi ki kitabon aur courses ke baad behtar bane. — *BIE mein:* Claude: khaka (62 chapter, 1,187 vichar, TAIYAARI: physics 11 % dikhane layak; banane ka kram bridge, phir asli niyam se chalti cheezein); keph102 mein 'do patriyan, camera ek par' N-sim likha tha; kriya kosh (12 Dec) angrezi kitabon se, Hinglish roop haath se. Naksha tha, istemal nahi kiya. Ab TAIYAARI ko checklist bana kar Ch 2 dobara ginna. — *Aage:* → 3.1, 7.1 · Kriya ek kosh aur taiyaari ki jaanch
- **AADHA** · 25 Dec · Navin, 17:10 · Vichar: Doosri bhasha mein dub par Hinglish shabd-suchi kaam nahi karegi; script ka angrezi roop lekar film ki kriyaen pehchano, narration Hinglish hi. 'mai just casually baat kar rha hun'; do-do line mein: kaun si kit, kaun sa tool, science jaanch, asli duniya jaisa. — *BIE mein:* Claude ne haan kaha (angrezi roop aur chhaya ki kriya se, dub-proof) aur 10 cheezen di: chalta graph, teer aur bal, 3D library, physics engine, player mein live 3D, kirdaar, ankon ka engine, BIE khud model likhe, andhi science review, chapter se pehle taiyaari. — *Aage:* → 2.7, 7.1 · Kriya ek kosh aur taiyaari ki jaanch
- **AADHA** · 25 Dec · Navin, 17:34 · Sawaal: Yeh suchi sirf current chapter ke liye ya broad level par; isiliye maangi thi ki sab banane ka kaam Astra se karwa sakun. — *BIE mein:* Claude: zyadatar broad; Astra ke liye 12 cheezon ka message (har ek ki jagah BIE mein aur kab poora); 1 aur 2 (kriya, taiyaari) Claude ke paas, baaki Astra le sakta hai. — *Aage:* → 7.1 · Astra ki suchi par Navin
- **TAY** · 25 Dec · Navin, 18:36 · Sawaal: P, Q, R, S kisliye banayi; kya demo ka kaam shuru ho gaya. — *BIE mein:* Claude: demo nahi; chaaron BIE ne VM par banayi (chhaya → film); 12:34 ke card 'Pehle chhota namuna, dono tareeke' ka namuna: k6 aur k7-k8, abhi ka tareeka aur 3D duniya, andha. — *Aage:* → 7.1 · Andha namuna 2.1
- **TAY** · 25 Dec · Navin, 18:41 · Sawaal: Filmon wala kaam to shuru nahi kiya tha; script ke saath baaki kaam par the. — *BIE mein:* Claude: haan; 2.1 ka kram: script pass, chhaya bani, film sirf namuna (3D ka faisla pehle), game aur notes baaki. — *Aage:* → 8.1 · Heading ka haal
- **AADHA** · 25 Dec · Navin, 18:48 · Sawaal: Chhaya ke saath kuch aur bhi banana tha kya; purani chat aur register mein dekho, kisi problem ke hal mein script ke saath kuch aur banane ki baat hui thi. — *BIE mein:* Claude ne register mein dhoondha: ROADMAP 21 Dec 'One path': script ke saare khaane (kadam 2.1, bana nahi) aur heading ka model (Physics mein gati: Claude ne haath se likha, BIE ka nahi). Dono shuru: khaane ka namuna (page VewsZthW…), BIE se gati model (PR #577). — *Aage:* → 2.1, 2.9 · Script ke khaane aur gati model
- **TAY** · 25 Dec · Navin, 19:07 · Shikayat: 'had krdi yaar tumne sab mai hi yaad rakhun tum technical ceo ho ... register bna liya chat ki pdf bhej di bie ki repository hai aur kab kya kiya tha wo yaad mai rakhun' — *BIE mein:* Claude ne galti maani: yaad rakhna Claude ka kaam. Ab har heading ka agla kadam shuru karne se pehle register ka 'heading ka haal' (heading_haal.py, page ke upar) aur 'aage' ki suchi dekhta hai; poorapan jaanch khaali hissa pakadti hai. — *Aage:* → 8.1 · Heading ka haal
- **AADHA** · 25 Dec · Navin, 19:15 · Verdict: 'P Q R S mujhe koyi bhi achhi nhi lagi; bie ki poori shamta ka prayog current tarike se bnne wali film mein bhi nhi kiya gaya; 3d world ... nhi aaya pasand mujhe' — *BIE mein:* FAIL: chaaron (P, R = 3D ph9d, ph9e; Q, S = abhi ka tareeka ph8d, ph8e). Claude ki jaanch: chaal maangi 14-15 lines, dikhi 8-11; screen khadi 1-24 baar; shabd/naam galti 3-7; chalti cheez photo se kaat kar (kata nahi to khadi); graph kit nahi; 3D kachchi. Sujhaav: chalti cheez code aur gati model se, graph, do rokne wali jaanch, placement ki aankh, Tag ID VM mein; 3D filmon mein band. — *Aage:* → 7.1, 1.7, 1.7 (L.9 ismein mila), L.18 · Physics film ka sudhaar
- **AADHA** · 25 Dec · Navin, 19:17 · Sawaal: Tag ID jaisi bhi koi baat hui thi; aur placement engine theek kaam kar raha hai na. — *BIE mein:* Claude: Tag ID (pehchaan.py, 24 Dec) bana par asli VM run mein nahi chala; placement in filmon mein theek nahi (taraazu ke palde ke naam khaali jagah mein, shabd palde par); 24 Dec ko shabd-par-shabd 62 se 17, kaam baaki. — *Aage:* → 1.7, 1.7 (L.9 ismein mila), L.18 · Physics film ka sudhaar
- **TAY** · 25 Dec · Navin, 19:31 · Sawaal: Astra ke liye pichhla message hi bhejna hai ya kuch aur, ya wahi update karke. — *BIE mein:* Claude: pichhla purana; naya message diya (aaj ka verdict aur wajahein, jo bana aur banega, Astra se sirf research aur design, saboot aur licence ke saath). — *Aage:* → 2.3 · Astra ki suchi par Navin
- **AADHA** · 25 Dec · Navin, 20:32 · Faisla: 'Photo jaisa look cahhiye jisme cheejen code se chale'; script ke khaane kya honge aur unhe banane ka tareeka 'mai tum par chhod dun to behtar hoga'. — *BIE mein:* NIYAM PH-3 aur S-20. Manch (branch manch-photo): Codex ki khaali jagah ki photo, har chalti cheez alag tasveer se kaat kar asli lambai tak, har frame gati model se; Codex ki tasveerein VM par (manch-k6-a, -b). — *Aage:* → 7.1, 2.1 · Physics film ka sudhaar
- **AADHA** · 25 Dec · Navin, 21:15 · Vichar: Astra se baatcheet (photo): Astra ki report ke 6 nateeje; Navin ka sandesh 'keval chaal nahi ... sabhi hone wali physical processes'; Astra ka Claude ke liye spashtikaran. — *BIE mein:* NIYAM PH-2. Claude: BIE mein tukde hain (kriya kosh, saancha, gati, pehchaan, taiyaari, screen jaanch); kami: process parivaar, cheez ki properties, frame par process ki jaanch; har process ke chaar hisse (pehchaan, model, tareeka, jaanch), chapter dar chapter. — *Aage:* → 7.1, 2.2 (L.27 ismein mila) · Physics film ka sudhaar
- **AADHA** · 25 Dec · Navin, 21:33 · Saboot: Astra ki report bheji (BIE-Physics-Ch2-Research.pdf, 13 page). — *BIE mein:* Claude ne poori padhi aur har number dobara jaancha (sab sahi); liya: ek pal ka niyam, graph ke niyam, pehle socho, naam ka mask par anchor, khadi screen ka niyam, phone layout; nahi liya: doosron ki clips, PhET code; 3D aur kirdaar research mein. — *Aage:* → 7.1, 1.7 · Physics film ka sudhaar
- **TAY** · 25 Dec · Navin, 21:45 · Sawaal: Shuru kiya kya; Chapter 2 mein production level tak kya hua; end to end kab tak; awaaz ka kya. — *BIE mein:* Claude: haal ki table (sirf 2.1 script pass tab); andaaza 5–7 din agar filmein 1–2 round mein pass; awaaz: Chapter 2 mein Kokoro, Navin ki awaaz ka test saath mein, faisla Navin ka. — *Aage:* → 8.1, 9.1 · Heading ka haal
- **TAY** · 25 Dec · Navin, 22:08 · Verdict: 'Kitni baar verdict doon script to sabhi paas kar di thi maine'. — *BIE mein:* Chapter 2 ki chaaron scripts pass (register aur NIYAM mein). Usi waqt 2.2, 2.3, 2.4 ki chhaya ki VM jobs (ph10 0 galti 266 lines, ph11 0 galti 372 lines, ph12). — *Aage:* Heading ka haal
- **AADHA** · 25 Dec · Navin, 22:48 · Vichar: Kitabon, courses aur saancha-kit se Chapter 2 ke liye kya; unke upar research aur apni soch se capability, tool, bottleneck; 2–2 chapter ke baad poochhunga ki filmein, game, notes vishay ke hisaab se kaise honge aur kya karna hoga taaki aage ke chapter turant banein; 10 chapter tak capability system mein ho. — *BIE mein:* Claude ki suchi: khaka ke ideas aur 13 line-kinds, galtiyon ki jaanch, exercises se game, kitaab ke chhed ki jaanch; courses se ek pal, placement, STEM aur games padhna; Chapter 2 ke saanche (gati, graph, number line, do nazar, upar-neeche, sadak); model se screen ki jaanch, formula ka Hinglish uchcharan; naap: har chapter ki taiyaari ginti. — *Aage:* → 7.1, 2.9, 2.2 (L.27 ismein mila) · Kriya ek kosh aur taiyaari ki jaanch
- **TAY** · 25 Dec · Navin, 23:22 · Niyam: 'are you working status dete raho jo kar rahe ho beech beech mein'. — *BIE mein:* Claude ne beech-beech mein haal bheja (11:2x, 11:35) aur aage bhi ek-do ghante par. — *Aage:* Heading ka haal

## Demos (Claude aur Astra)

| Kab | Kiska | Naam | Verdict | Haal | BIE mein kahan | Aage |
|---|---|---|---|---|---|---|
| 20 Oct | Claude | Meristem Mission (Tissues video 1 ka khel) | Record mein verdict nahi | ROKA | Baad mein naya khel stage (Dec) bana; yeh nahi juda | — |
| 20 Oct | Claude | Tissues Video 1 gold sample (PR #39, band) | Merge nahi; reference tha | ROKA | — | — |
| 22-24 Oct | Claude | Reference video shot cards + Blender recipes (task #45-#49) | Benchmark epithelium video | AADHA | rulebook/benchmarks/epithelium_animation.json; Blender raasta chhoda (HTML film) | → P.1 |
| 26 Oct | Claude | One-Shot Look Test | Route 2 chuna (29 Oct) | AADHA | Route 2 (AI tasveer + code se hilna) aaj ki film ka aadhaar | Badla: Route 2 (AI tasveer + code) aaj ki film ka aadhaar |
| 25-29 Oct | Claude | Economy level demos (L2/L3 canvas, market street duniya, structure-copy shots; task #55-#58) | Disha mili | BIE | Economy saanche (#138-#146), canvas_director | — |
| 29 Oct-3 Nov | Claude | Money v2 demo (haath se, BIE ke workflow par) | Pasand; benchmark (EV-S13, 4 Nov) | BIE | P1 A: v2 dikhane ka engine BIE ke andar (#131-#134) | — |
| 18 Nov | Claude | Monsoon demo: film v1/v2, Living Lesson, Living Book, Monsoon Lab game | Film v2 poori manzoor; Living Book 8/10; Ch 17 ke ~70% pehle | AADHA | Studio method (#165-#166), notes page mein Asha/Dev/Teacher scene (studio_book.py); WebGL terrain engine BIE mein nahi | → 7.3 · Charan 7 (geography) |
| 20 Nov | Claude | 3D jet engine demo (task #127) | Disha (skill courses) | DEMO | BIE mein nahi | → 2.2 (L.27 ismein mila) · Saancha-kit |
| 20 Nov | Claude | Photo se 3D product plan (doc) | — | DEMO | Doc hi | → P.1 · Baad mein |
| 23 Nov | Claude | Cutaway styles aur look test (#194, #196) | Glossy close-up, matte overview | BIE | Picture looks (#196, #212) | — |
| 28 Nov | Claude | E2 clips: tasveer ke apne pixel hilana (f3, b6, c2, m2 mutthi, chhed, p1 dandi, x2 PDB) | '5 tasveer se kuchh to fark pada', pixel dandi 'sahi laga'; X2 (PDB) pasand nahi | BIE | E2 niyam; picture_parts, part_bend, part_spin | — |
| 28-29 Nov | Claude | E3 'pakdo, le jao, chhodo' clips (H carrier, pump, bank, khoon) | Niyam: le jaane wala kuch karta dikhe; cheez apne-aap na ude | BIE | E3 niyam | — |
| 29 Nov | Claude | Van Helmont film v1-v3 (kankaal: haddi-jod se haath) | v3: 'haan yeh sahi bani hai'; 'kahan kankaal kahan pixel ... yahi director ka kaam' | AADHA | dikhane_ki_kitaab 'kahani' namuna; kankaal tool BIE mein nahi | → 7.4 · Kankaal tool |
| 30 Nov-2 Dec | Claude | Awaaz tests 1-5 aur ड़/ढ़ ke chaar tareeke | 'Meri aawaj ke kareeb to E hi hai'; clone aur asli dono achhe nahi lage; ड़/ढ़ ka A tareeka | AADHA | ड़/ढ़ code mein (#269); awaaz ka engine Navin ka faisla (F-0d) | → 9.1, A.2 · Awaaz ka faisla |
| 29 Nov | Claude | 3D tarazu (three.js, ₹0) | Pass | DEMO | BIE mein nahi | → 2.3 (L.7 ismein mila), 2.2 (L.27 ismein mila) · Saancha-kit |
| 29 Nov | Claude | Arcot 90-second film (VM image job, local narration) | 'Kabhi hua hi nahi maano' | ROKA | — | — |
| 29 Nov | Claude | Film niyam ke demos (full screen, subtitles, camera, A5 'ek tasveer par kitna bolna') | Niyam A5, A6, E5, E6, D6, G2, C4, F1, F-1, F-2 tay | BIE | Player (#245) aur director (#249-#253) | — |
| 30 Nov-1 Dec | Claude | 11.6.3 film Claude ki script par (hisse a-f) | Sikh: script ke baad pehle golden film | AADHA | Seekh p5 aur golden mein | Badla: seekh p5 aur golden film mein gayi |
| 1-2 Dec | Claude | Golden 11.6.3a film (16 tareeke, dream film rounds) | 'Yeh golden namuna hai' | BIE | bie/brain/namuna_film/11.6.3a; tools film_tween, film_build, film_watch, film_sound (#272-#279) | — |
| 3 Dec | Claude | Film B (my3): chat ki film 11.6.3c (teen dimaag test) | B dikhane mein achhi (H atom PQ par) | AADHA | A ki kamiyan B se mili, BIE mein (#290) | Badla: A ki kamiyan B se mili, BIE mein (#290) |
| 4 Dec | Claude | Galti ki jaatiyan page (13 galti, frames) | Navin: type socho | BIE | film_faults.py | — |
| 9-10 Dec | Claude | 11.6.3b demo v1/v2 (BIE ke k12/k17 ke saath blind) | k17 anubhav mein behtar, demo saaf aur smooth | BIE | Demo v2 ke 7 sabak code mein (#358) | — |
| 11 Dec | Claude | Membrane aur electron demos (Part 6) | Gag kaam na chheene; pehchaan saaf | BIE | Part 6 kit (#408-#411) | — |
| 12 Dec | Claude | Revision ke khel (6 vishay) | Record mein verdict nahi | DEMO | BIE ka khel sirf biology par; yeh 6 juda nahi | → 7.4 · Charan 7 |
| 12 Dec | Claude | Thylakoid ki factory v1 (teen look: film duniya, cartoon factory, 3D duniya) aur v2 | v2 'excellent'; 'Pehle game, phir kitabein' | BIE | Khel stage (#414-#435); kh6 PASS | — |
| 13 Dec | Claude | Calvin khel ke text tareeke (naam-patti, rang ka gola, chingaari, 1+3, bulbula, card) | Munh se poora vakya bubble (13 Dec) | BIE | #335, #423, #425 | — |
| 15 Dec | Claude | Doubt beech film | Embedded tutor ki disha, register | DEMO | BIE mein nahi | Hissa 2: 2.6 |
| 16-17 Dec | Claude | PS II ke andar (v1, v2, v2.1, v2.2) | Concept aur architecture manzoor (10:04); final baaki | DEMO | BIE mein nahi (Track 2 saancha-kit, 2.2) | Hissa 2: 2.2 |
| 17 Dec | Claude | Andar jao engine (leaf→thylakoid→PS II; discharge tube→H atom; prism) | PS II manzoori ke saath | DEMO | BIE mein nahi | Hissa 2: 2.11 |
| 21 Dec | Claude | Tap karke ruko aur andar jao (interactive) demo | Phone par chala kar 'haan' | DEMO | BIE mein nahi | Hissa 2: 2.11 |
| 20-21 Dec | Astra | BIE-Prayog (Research 01) | Navin: sirf SciPy/NumPy se kaam nahi chalega (vigyan, itihaas, aankde sab) | DEMO | BIE mein nahi; graph galti BIE mein abhi bhi | → 5.8, 6.7 · Naya kadam: graph chunna |
| 20-21 Dec | Astra | BIE_pH_Tutor / bie-ph-lesson | — | DEMO | BIE mein nahi | Hissa 2: 2.6 |
| 20 Dec | Astra | PSII_Tutor_Redox | — | DEMO | BIE mein nahi | Hissa 2: 2.6 |
| 21 Dec | Astra | bie-doubt-path | Navin ne poochha anokha doubt kaise | DEMO | BIE mein nahi | Hissa 2: 2.6 |
| 21 Dec | Astra | bie-eight-labs | — | DEMO | BIE mein nahi | → 2.11, 2.6 (L.12 ismein mila), 2.4 (L.14 ismein mila), 2.2 (L.27 ismein mila) · Hissa 2: L.x |
| 22 Dec | Astra | Living Book V2/V3 (ChatGPT) | Navin badlaav karwa rahe | DEMO | BIE mein nahi | → 2.5, 2.5 (2.12 ismein mila) · Living Book page |
| 9-10 Nov | ChatGPT (Navin ke kehne par) | Biology 3D models ki chapter-wise zip (~741 three.js low-poly models) | Claude: low-poly se photoreal nahi aayega; geela tissue ke liye Blender | DEMO | Zip Navin ke paas; BIE mein nahi; baad mein Blender capillary pilot | → 2.3 (L.7 ismein mila) · Chapter → model ki list, game slider idea |
| 21-22 Nov | Claude | BIE ki Kitaab (PDF, 60 panne, Hinglish) | Navin ko bheji; agla kadam Photosynthesis poora course | AADHA | Navin ke paas (PDF); kuch idea baad mein bane (teen BIE ek karna TARAZU mein) | → 5.7 |
| 20 Oct | Claude | BIE_SESSION_HANDOFF.md (nayi chat ke liye) | — | DEMO | Chat mein di file; repo mein nahi (repo mein purana BIE_CONTEXT_HANDOFF.md hai) | Badla: CLAUDE.md aur STATUS.md ne jagah li |
| 27 Dec | Claude | Chord se tangent (Physics 2.2 ka ek hissa, 18 lines): kachcha film, game aur notes ek model se | Navin ka verdict baaki | DEMO | BIE mein nahi; BIE ki 2.2d film ka galat tikona (3.2 se 7.04 m, sahi 3.43 se 7.29 m) isi se mila | Hissa 2: 7.1 |
| 27 Dec | Claude | Astra ke prompts v2 (14 prompts, capability ke hisaab se) aur Kaam 1 ki file | Navin Astra ko ek-ek kaam denge | DEMO | Project doc claude/astra-prompts-27-dec.md | Hissa 2: 7.1 |

## Libraries, models, programs, data

| Naam | Version | Licence | Kis kaam ka | Kism | Haal |
|---|---|---|---|---|---|
| pypdf | 6.19.0 | BSD-3-Clause | PDF padhna (purana pipeline + reading) | Python package (pyproject: document-intelligence) | BIE |
| pdfplumber | 0.11.10 | MIT | PDF layout | Python package (pyproject: document-intelligence-layout) | BIE |
| fastapi | 0.141.1 | MIT | purani HTTP API | Python package (pyproject: api) | BIE |
| uvicorn | 0.53.0 | BSD-3-Clause | purani HTTP API | Python package (pyproject: api) | BIE |
| httpx | 0.28.1 | BSD-3-Clause | API tests | Python package (pyproject: api-test) | BIE |
| kokoro-onnx | 0.6.1 | MIT (Kokoro-82M weights Apache-2.0) | VM studio (awaaz, tasveer, RDKit molecule, vault backup, OPSIN ke liye Java) | Python package (pyproject: studio) | BIE |
| soundfile | 0.14.0 | BSD-3-Clause | VM studio (awaaz, tasveer, RDKit molecule, vault backup, OPSIN ke liye Java) | Python package (pyproject: studio) | BIE |
| pillow | 13.0.0 | MIT-CMU | VM studio (awaaz, tasveer, RDKit molecule, vault backup, OPSIN ke liye Java) | Python package (pyproject: studio) | BIE |
| rdkit | 2026.9.1 | BSD-3-Clause | VM studio (awaaz, tasveer, RDKit molecule, vault backup, OPSIN ke liye Java) | Python package (pyproject: studio) | BIE |
| pyrage | 1.4.0 | MIT | VM studio (awaaz, tasveer, RDKit molecule, vault backup, OPSIN ke liye Java) | Python package (pyproject: studio) | BIE |
| jdk4py | 21.0.8.2 | GPL-2.0 + Classpath Exception (alag program) | VM studio (awaaz, tasveer, RDKit molecule, vault backup, OPSIN ke liye Java) | Python package (pyproject: studio) | BIE |
| numpy | 2.5.4 | BSD-3-Clause | toolbox lane (toolbox-core) | Python package (pyproject: toolbox-core) | BIE |
| scipy | 1.18.1 | BSD-3-Clause | toolbox lane (toolbox-core) | Python package (pyproject: toolbox-core) | BIE |
| sympy | 1.14.0 | BSD-3-Clause | toolbox lane (toolbox-core) | Python package (pyproject: toolbox-core) | BIE |
| networkx | 3.7 | BSD-3-Clause | toolbox lane (toolbox-core) | Python package (pyproject: toolbox-core) | BIE |
| pillow | 13.0.0 | MIT-CMU | toolbox lane (toolbox-core) | Python package (pyproject: toolbox-core) | BIE |
| statsmodels | 0.15.0 | BSD-3-Clause | toolbox lane (toolbox-stats) | Python package (pyproject: toolbox-stats) | BIE |
| biopython | 1.88 | toolbox registry/licence policy mein | toolbox lane (toolbox-bio) | Python package (pyproject: toolbox-bio) | BIE |
| neurokit2 | 0.2.13 | toolbox registry/licence policy mein | toolbox lane (toolbox-bio) | Python package (pyproject: toolbox-bio) | BIE |
| rdkit | 2026.9.1 | BSD-3-Clause | toolbox lane (toolbox-chem) | Python package (pyproject: toolbox-chem) | BIE |
| cantera | 3.2.0 | toolbox registry/licence policy mein | toolbox lane (toolbox-chem) | Python package (pyproject: toolbox-chem) | BIE |
| trimesh | 5.1.1 | toolbox registry/licence policy mein | toolbox lane (toolbox-mesh) | Python package (pyproject: toolbox-mesh) | BIE |
| manim | 0.22.0 | toolbox registry/licence policy mein | toolbox lane (toolbox-manim) | Python package (pyproject: toolbox-manim) | BIE |
| bpy | 5.2.2 | toolbox registry/licence policy mein | toolbox lane (toolbox-blender) | Python package (pyproject: toolbox-blender) | BIE |
| schemdraw | 0.23 | toolbox registry/licence policy mein | toolbox lane (toolbox-electrical) | Python package (pyproject: toolbox-electrical) | BIE |
| lcapy | 1.26 | toolbox registry/licence policy mein | toolbox lane (toolbox-electrical) | Python package (pyproject: toolbox-electrical) | BIE |
| control | 0.10.2 | toolbox registry/licence policy mein | toolbox lane (toolbox-electrical) | Python package (pyproject: toolbox-electrical) | BIE |
| PyNiteFEA | 3.2.0 | toolbox registry/licence policy mein | toolbox lane (toolbox-mech) | Python package (pyproject: toolbox-mech) | BIE |
| CoolProp | 8.0.0 | toolbox registry/licence policy mein | toolbox lane (toolbox-mech) | Python package (pyproject: toolbox-mech) | BIE |
| cadquery | 2.8.0 | toolbox registry/licence policy mein | toolbox lane (toolbox-mech) | Python package (pyproject: toolbox-mech) | BIE |
| cadquery-ocp | 7.9.3.1.1 | toolbox registry/licence policy mein | toolbox lane (toolbox-mech) | Python package (pyproject: toolbox-mech) | BIE |
| scikit-fem | 12.0.2 | toolbox registry/licence policy mein | toolbox lane (toolbox-mech) | Python package (pyproject: toolbox-mech) | BIE |
| obspy | 1.5.1 | toolbox registry/licence policy mein | toolbox lane (toolbox-earth) | Python package (pyproject: toolbox-earth) | BIE |
| pygmt | 0.19.0 | toolbox registry/licence policy mein | toolbox lane (toolbox-earth) | Python package (pyproject: toolbox-earth) | BIE |
| pygplates | 1.0.0 | toolbox registry/licence policy mein | toolbox lane (toolbox-earth) | Python package (pyproject: toolbox-earth) | BIE |
| astropy | 8.0.2 | toolbox registry/licence policy mein | toolbox lane (toolbox-astro) | Python package (pyproject: toolbox-astro) | BIE |
| skyfield | 1.55 | toolbox registry/licence policy mein | toolbox lane (toolbox-astro) | Python package (pyproject: toolbox-astro) | BIE |
| aerosandbox | 4.2.10 | toolbox registry/licence policy mein | toolbox lane (toolbox-aero) | Python package (pyproject: toolbox-aero) | BIE |
| jsbsim | 1.3.3 | toolbox registry/licence policy mein | toolbox lane (toolbox-aero) | Python package (pyproject: toolbox-aero) | BIE |
| shapely | 2.2.0 | toolbox registry/licence policy mein | toolbox lane (toolbox-maps) | Python package (pyproject: toolbox-maps) | BIE |
| pyarrow | 26.0.0 | toolbox registry/licence policy mein | toolbox lane (toolbox-law) | Python package (pyproject: toolbox-law) | BIE |
| json-tricks | 3.17.3 | toolbox registry/licence policy mein | toolbox lane (toolbox-behaviour) | Python package (pyproject: toolbox-behaviour) | BIE |
| i18next | 0.0.3 | toolbox registry/licence policy mein | toolbox lane (toolbox-behaviour) | Python package (pyproject: toolbox-behaviour) | BIE |
| six | 1.17.0 | toolbox registry/licence policy mein | toolbox lane (toolbox-behaviour) | Python package (pyproject: toolbox-behaviour) | BIE |
| indic-nlp-library | 0.92 | toolbox registry/licence policy mein | toolbox lane (toolbox-language) | Python package (pyproject: toolbox-language) | BIE |
| indic-transliteration | 2.3.82 | toolbox registry/licence policy mein | toolbox lane (toolbox-language) | Python package (pyproject: toolbox-language) | BIE |
| roughjs | 4.6.6 | MIT | inside a film page, only when the film draws a hand-drawn sketch (sketch hand: true) | Film almaari (sha256 se band) | BIE |
| lucide-static | 1.58.0 | ISC | inside a film page, only the icons the film uses (sketch kind icon) | Film almaari (sha256 se band) | BIE |
| mathjax-full | 3.2.2 | Apache-2.0 | only while the film is built: each formula becomes an SVG drawing in the page; no MathJax code goes into the film | Film almaari (sha256 se band) | BIE |
| yunet (OpenCV Zoo face detector) | 2023mar | MIT | bie/brain/aankh.py: the code's eyes find every face in a film picture, run by OpenCV's FaceDetectorYN on the building machine; nothing of it goes into a film page | Film almaari (sha256 se band) | BIE |
| bie-bridge | 1 | MIT | inside a film page, only when a sentence draws a toolbox block (sentence block) | Film almaari (sha256 se band) | BIE |
| BIE block library (bie/brain/video/blocks) | bie-2026-10-25 | BIE's own code | toolbox: all_subjects | Toolbox js_lib | AADHA |
| Remotion | 4.0.536 | Remotion License: free for individuals and companies of up to 3 people; a paid company licence above that | toolbox: all_subjects | Toolbox js_lib | AADHA |
| @remotion/three | 4.0.536 | MIT | toolbox: all_subjects | Toolbox js_lib | AADHA |
| three.js | 0.186.1 | MIT | toolbox: all_subjects | Toolbox js_lib | AADHA |
| React Three Fiber | 9.8.2 | MIT | toolbox: all_subjects | Toolbox js_lib | AADHA |
| @react-three/drei | 10.7.9 | MIT | toolbox: all_subjects | Toolbox js_lib | AADHA |
| KaTeX | 0.19.0 | MIT | toolbox: all_subjects, maths_statistics, physics, chemistry | Toolbox js_lib | AADHA |
| D3 | 7.9.0 | ISC | toolbox: all_subjects | Toolbox js_lib | AADHA |
| 3Dmol.js | 2.5.5 | BSD-3-Clause | toolbox: chemistry, biology_medical | Toolbox js_lib | AADHA |
| Mol* | 5.13.1 | MIT | toolbox: biology_medical, chemistry | Toolbox js_lib | AADHA |
| Matter.js | 0.20.0 | MIT | toolbox: physics, mechanical_civil | Toolbox js_lib | AADHA |
| cannon-es | 0.20.0 | MIT | toolbox: physics, mechanical_civil | Toolbox js_lib | AADHA |
| Blender (bpy, headless) | 5.2.2 | GPL-3.0-or-later (the program); models BIE makes with it are BIE's own | toolbox: all_subjects, biology_medical, mechanical_civil | Toolbox app | AADHA |
| NumPy | 2.5.4 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 | toolbox: all_subjects, physics, maths_statistics | Toolbox python_lib | AADHA |
| SciPy | 1.18.1 | BSD-3-Clause | toolbox: physics, maths_statistics, electrical_electronics | Toolbox python_lib | AADHA |
| SymPy | 1.14.0 | BSD-3-Clause | toolbox: maths_statistics, physics, chemistry | Toolbox python_lib | AADHA |
| Manim (Community Edition) | 0.22.0 | MIT | toolbox: maths_statistics, physics | Toolbox python_lib | AADHA |
| statsmodels | 0.15.0 | BSD-3-Clause | toolbox: maths_statistics, economics_commerce_management, psychology_education_sociology | Toolbox python_lib | AADHA |
| NetworkX | 3.7 | BSD-3-Clause | toolbox: computer_science, maths_statistics, all_subjects | Toolbox python_lib | AADHA |
| Biopython | 1.88 | Biopython License Agreement (BSD-style) | toolbox: biology_medical | Toolbox python_lib | AADHA |
| NeuroKit2 | 0.2.13 | MIT | toolbox: biology_medical, psychology_education_sociology | Toolbox python_lib | AADHA |
| RDKit | 2026.9.1 | BSD-3-Clause | toolbox: chemistry, biology_medical | Toolbox python_lib | AADHA |
| Cantera | 3.2.0 | BSD-3-Clause | toolbox: chemistry, mechanical_civil | Toolbox python_lib | AADHA |
| trimesh | 5.1.1 | MIT | toolbox: biology_medical, mechanical_civil | Toolbox python_lib | AADHA |
| Servier Medical Art | SMART 2026-10 (site) | CC BY 4.0 | toolbox: biology_medical | Toolbox asset_source | AADHA |
| Z-Anatomy | PC-Version branch (FBX systems) | CC BY-SA 4.0 | toolbox: biology_medical, psychology_education_sociology | Toolbox asset_source | AADHA |
| BodyParts3D | 4.0 (PART-OF tree, 99% reduced OBJ) | CC BY 4.0 (licence page read 25 October 2026; releases up to 3.0 were CC BY-SA 2.1 Japan; the page also asks users to contact DBCLS) | toolbox: biology_medical | Toolbox asset_source | AADHA |
| NIH 3D | 3d.nih.gov API (entries, download) | per model (Public Domain / CC0, CC BY and others) | toolbox: biology_medical, chemistry | Toolbox asset_source | AADHA |
| RCSB Protein Data Bank | files.rcsb.org (live archive) | CC0 1.0 (PDB data) | toolbox: biology_medical, chemistry | Toolbox dataset | AADHA |
| PubChem | PUG REST (live) | Public domain (NCBI); a few depositor records carry their own terms | toolbox: chemistry, biology_medical | Toolbox dataset | AADHA |
| Schemdraw | 0.23 | MIT | toolbox: electrical_electronics, physics | Toolbox python_lib | AADHA |
| Lcapy | 1.26 | LGPL-2.1-or-later | toolbox: electrical_electronics, physics | Toolbox python_lib | AADHA |
| ngspice | 42 | BSD-3-Clause (modified BSD; some parts under other free licences) | toolbox: electrical_electronics, physics | Toolbox app | AADHA |
| Python Control Systems Library | 0.10.2 | BSD-3-Clause | toolbox: electrical_electronics, mechanical_civil, aerospace | Toolbox python_lib | AADHA |
| SciPy signal (scipy.signal) | 1.18.1 | BSD-3-Clause | toolbox: electrical_electronics, physics, biology_medical | Toolbox python_lib | AADHA |
| PyNite (PyNiteFEA) | 3.2.0 | MIT | toolbox: mechanical_civil | Toolbox python_lib | AADHA |
| SymPy physics (sympy.physics) | 1.14.0 | BSD-3-Clause | toolbox: mechanical_civil, physics | Toolbox python_lib | AADHA |
| CoolProp | 8.0.0 | MIT | toolbox: mechanical_civil, physics, chemistry | Toolbox python_lib | AADHA |
| CadQuery (with OCP, OpenCascade) | 2.8.0 | Apache-2.0 (CadQuery and the OCP bindings; OpenCascade itself LGPL-2.1 with an exception) | toolbox: mechanical_civil | Toolbox python_lib | AADHA |
| scikit-fem | 12.0.2 | BSD-3-Clause | toolbox: mechanical_civil, physics, electrical_electronics | Toolbox python_lib | AADHA |
| FEniCSx (DOLFINx) | 0.10 (not installed) | LGPL-3.0-or-later | toolbox: mechanical_civil, physics | Toolbox python_lib | NAHI |
| GMT (Generic Mapping Tools) | 6.5.0 | LGPL-3.0-or-later | toolbox: earth_science, geography_history_polity | Toolbox app | AADHA |
| PyGMT | 0.19.0 | BSD-3-Clause | toolbox: earth_science, geography_history_polity | Toolbox python_lib | AADHA |
| GMT Earth relief (SRTM15+ V2.7) | SRTM15+ V2.7 (GMT remote data, 2 arc-min tiles) | Free to use with citation (Tozer et al., 2019, Scripps); GMT remote data | toolbox: earth_science, geography_history_polity | Toolbox dataset | AADHA |
| ObsPy | 1.5.1 | LGPL-3.0 | toolbox: earth_science, physics | Toolbox python_lib | AADHA |
| pyGPlates | 1.0.0 | GPL-2.0 (pyGPlates; GPlates is GPL-2.0-or-later) | toolbox: earth_science, geography_history_polity | Toolbox python_lib | AADHA |
| Müller et al. (2019) plate model | v2.0 (doi:10.5281/zenodo.11601026) | CC BY 4.0 | toolbox: earth_science, geography_history_polity | Toolbox dataset | AADHA |
| USGS earthquake catalogue | FDSN event API (live) | Public domain (USGS) | toolbox: earth_science, geography_history_polity | Toolbox dataset | AADHA |
| Natural Earth (world-atlas TopoJSON) | 2.0.2 | Public domain (Natural Earth data); ISC (the world-atlas package) | toolbox: geography_history_polity, earth_science, economics_commerce_management | Toolbox dataset | AADHA |
| topojson-client | 3.1.0 | ISC | toolbox: geography_history_polity, earth_science | Toolbox js_lib | AADHA |
| Astropy | 8.0.2 | BSD-3-Clause | toolbox: astronomy_space, physics | Toolbox python_lib | AADHA |
| Skyfield | 1.55 | MIT | toolbox: astronomy_space, geography_history_polity | Toolbox python_lib | AADHA |
| JPL ephemeris DE421 | DE421 (1900–2050) | Public domain (NASA JPL) | toolbox: astronomy_space | Toolbox dataset | AADHA |
| Hipparcos star catalogue | ESA 1997 (CDS I/239) | Free for scientific use with citation (CDS); commercial use under ESA's rules for the Hipparcos data | toolbox: astronomy_space | Toolbox dataset | AADHA |
| Yale Bright Star Catalogue (5th revised edition) | BSC5, Hoffleit & Warren 1991 (CDS V/50) | Public domain | toolbox: astronomy_space | Toolbox dataset | AADHA |
| NASA Image and Video Library | images-api.nasa.gov (live) | per item (NASA media are generally not copyrighted; some carry third-party rights) | toolbox: astronomy_space, aerospace, earth_science | Toolbox asset_source | AADHA |
| AeroSandbox | 4.2.10 | MIT | toolbox: aerospace, physics | Toolbox python_lib | AADHA |
| OpenVSP | 3.x (not installed) | NOSA 1.3 (NASA Open Source Agreement) | toolbox: aerospace | Toolbox app | NAHI |
| JSBSim | 1.3.3 | LGPL-2.1-or-later | toolbox: aerospace, physics | Toolbox python_lib | AADHA |
| BIE science blocks (bie/brain/video/blocks/toolbox) | bie-2026-10-25 | BIE's own code | toolbox: electrical_electronics, mechanical_civil, earth_science, astronomy_space | Toolbox js_lib | AADHA |
| Natural Earth 1:10m vector data (GeoJSON) | 5.1.2 | Public domain (Natural Earth) | toolbox: geography_history_polity, earth_science, economics_commerce_management | Toolbox dataset | AADHA |
| Shapely | 2.2.0 | BSD-3-Clause | toolbox: geography_history_polity, earth_science, economics_commerce_management | Toolbox python_lib | AADHA |
| Wikimedia Commons | MediaWiki API (live) | per item (public domain, CC BY, CC BY-SA ...; non-commercial and no-derivatives refused) | toolbox: all_subjects | Toolbox asset_source | AADHA |
| Openverse | Openverse API v1 (live) | per item (CC BY, CC BY-SA, CC0, public domain mark; non-commercial and no-derivatives refused) | toolbox: all_subjects | Toolbox asset_source | AADHA |
| World Bank Indicators API (World Development Indicators) | API v2 (live) | CC BY 4.0 | toolbox: economics_commerce_management, geography_history_polity, psychology_education_sociology | Toolbox dataset | AADHA |
| Chart.js | 4.5.1 | MIT | toolbox: economics_commerce_management, all_subjects | Toolbox js_lib | AADHA |
| Vega-Lite | 6.4.3 | BSD-3-Clause | toolbox: economics_commerce_management, maths_statistics, all_subjects | Toolbox js_lib | AADHA |
| Vega | 6.4.0 | BSD-3-Clause | toolbox: economics_commerce_management, maths_statistics, all_subjects | Toolbox js_lib | AADHA |
| Plotly.js (plotly.js-dist-min) | 4.1.1 | MIT | toolbox: economics_commerce_management, maths_statistics, physics, all_subjects | Toolbox js_lib | AADHA |
| Mermaid | 12.1.0 | MIT | toolbox: all_subjects, law, computer_science, geography_history_polity | Toolbox js_lib | AADHA |
| @mermaid-js/layout-elk | 1.0.1 | MIT | toolbox: all_subjects | Toolbox js_lib | AADHA |
| elkjs (Eclipse Layout Kernel) | 0.9.3 | EPL-2.0 (one of elkjs's two licences; BIE takes EPL-2.0 and does not modify it) | toolbox: all_subjects | Toolbox js_lib | AADHA |
| dagre (@dagrejs/dagre) | 3.1.1 | MIT | toolbox: all_subjects, law, computer_science | Toolbox js_lib | AADHA |
| India Code (official repository of Indian law) | DSpace 9 REST API (live) | Government of India content; Acts may be reproduced (Copyright Act 1957, s. 52(1)(q)) with the source acknowledged | toolbox: law, geography_history_polity | Toolbox dataset | AADHA |
| Indian Supreme Court Judgments (open dataset) | metadata parquet by year (AWS Open Data, updated every two months) | CC BY 4.0 (dataset by Dattam Labs); judgments from the Supreme Court of India | toolbox: law | Toolbox dataset | AADHA |
| Apache Arrow (pyarrow) | 26.0.0 | Apache-2.0 | toolbox: law, economics_commerce_management, all_subjects | Toolbox python_lib | AADHA |
| PsychoPy (psychopy.data) | 2026.2.4 | GPL-3.0-or-later | toolbox: psychology_education_sociology | Toolbox python_lib | AADHA |
| Indic NLP Library | 0.92 | MIT (library and indic_nlp_resources) | toolbox: languages_literature | Toolbox python_lib | AADHA |
| indic_transliteration (sanscript) | 2.3.82 | MIT | toolbox: languages_literature | Toolbox python_lib | AADHA |
| Noto Sans Devanagari (font) | google/fonts e7db6ca6 (variable font) | SIL Open Font License 1.1 | toolbox: languages_literature, all_subjects | Toolbox asset_source | AADHA |
| BIE social-science blocks (bie/brain/video/blocks/toolbox) | bie-2026-10-25 | BIE's own code | toolbox: geography_history_polity, economics_commerce_management, law, psychology_education_sociology | Toolbox js_lib | AADHA |
| Twemoji graphics (jdecked/twemoji) | v16.0.1 | CC BY 4.0 | toolbox: all_subjects | Toolbox asset_source | AADHA |
| Font Awesome Free icons | 7.3.1 | CC BY 4.0 | toolbox: all_subjects | Toolbox asset_source | AADHA |
| Fluent Emoji 3D icons (microsoft/fluentui-emoji) | 1ffb34c752ecf5d402f04cfb4b392c77f57c54bc | MIT | toolbox: all_subjects | Toolbox asset_source | BIE |
| BIE's own money drawings (retired) | 2026-11-01 | CC0 1.0 (BIE's own drawings) | toolbox: economics_commerce_management, all_subjects | Toolbox asset_source | NAHI |
| BIE's coder: SVG drawings of the things no source has (bie/brain/coder.py) | 2026-11-02 | CC0 1.0 (drawn by BIE's coder through the ChatGPT plan; the licence policy's generated_images, with provenance) | toolbox: all_subjects | Toolbox asset_source | BIE |
| BIE build-up canvas and world blocks (bie/brain/video/blocks/toolbox/canvas.tsx, world.tsx) | bie-2026-10-27 | BIE's own code | toolbox: economics_commerce_management, all_subjects | Toolbox js_lib | AADHA |
| SAM 2.1 (Meta) | 2.1 | Apache-2.0 | picture_parts.py: tasveer ke hisse kaatna; aankh eyes v5 | Model | BIE |
| transformers + torch (CPU) | torch 2.6.0+cpu | Apache-2.0 / BSD-3-Clause | SAM, Chatterbox chalane ke liye (VM parts env) | Library | BIE |
| LaMa big-lama (ONNX) |  | Apache-2.0 | picture_parts.py LamaFiller: hata hissa bharna | Model | BIE |
| FILM (google-research frame-interpolation) | TorchScript | Apache-2.0 | tools/film_tween.py: kahani frames ke beech | Model | BIE |
| Depth Anything V2 Small |  | Apache-2.0 | tools/film_depth.py: 2.5D camera (2 Dec reject, tool bacha) | Model | AADHA |
| YuNet face detector | 2023mar | MIT | film_tween face jump check | Model | BIE |
| Kokoro-82M |  | Apache-2.0 | studio_voice.py: film ki awaaz (female hf_alpha), side voices | Model | BIE |
| Chatterbox TTS | 0.1.7 | MIT | studio_revoice / vm_voice_worker: Navin ki clone awaaz, dub | Model | AADHA |
| OpenVoice V2 (MyShell) |  | MIT | studio_voice.py: Navin ki awaaz ka rang (tone-colour converter), 'Kokoro + OpenVoice' (21 Nov) | Model | AADHA |
| AI4Bharat Indic-TTS (FastPitch + HiFi-GAN) |  | MIT (IIT Madras Indic TTS data, royalty-free) | studio_voice.py: Tamil, Telugu, Malayalam, Marathi awaaz (autodub, 21 Nov) | Model | AADHA |
| coqui-tts |  | MPL-2.0 | AI4Bharat checkpoints chalane ke liye (bina badle library) | Library | AADHA |
| OPSIN (Java) |  | MIT | rasayan.py: chemical naam se structure (VM par jdk4py se) | Program | BIE |
| Tesseract OCR |  | Apache-2.0 | reading guards: tasveer jaise chhape shabd, tables (VM par #407) | Program | BIE |
| faster-whisper |  | MIT | uchharan.py: awaaz ko sunkar jaanch (jab machine par ho) | Model | AADHA |
| OpenCV (headless) | 4.10.0.84 | Apache-2.0 | aankh, film_tween | Library | BIE |
| onnxruntime | 1.20.1 | MIT | LaMa, Kokoro | Library | BIE |
| Playwright + Chromium | 1.49.1 | Apache-2.0 | film_render / film_watch / khel play-test | Program | BIE |
| PyAV | 18.0.0 | BSD-3-Clause | MP4 render | Library | BIE |
| ffmpeg |  | LGPL/GPL (alag program) | MP4, frames | Program | BIE |
| three.js |  | MIT | film_3d.py, scene3d.html (sirf objects) | Library | BIE |
| mhchem (MathJax 3.2.2 ka hissa) | 3.2.2 | Apache-2.0 | almaari/formula.cjs: chemistry formula \ce{2H2O -> O2 + 4H+ + 4e-} film banate waqt SVG (PR #288) | Library | BIE |
| Noto fonts |  | OFL | VM setup (fonts-noto-core) | Font | BIE |
| GBIF API |  | CC0/CC BY data | jeev.py: vaigyanik naam (#407) | Data source | BIE |
| Survey of India boundary |  | ? | India map (toolbox) | Data source | KHULA |
| Codex image_gen (ChatGPT plan) |  | Plan ki shartein | VM image jobs (₹0) | AI service | BIE |
| Claude Code (Navin ka plan) |  | Plan ki shartein | VM writer, film, tags, khel stages | AI service | BIE |
| Gemini (AICredits, free key) |  | Plan/API | model_gateway, cost guard ke saath | AI service | AADHA |
| Pint |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Units aur dimension jaanch (Astra, 21 Dec) | Baatcheet mein aaya | NAHI |
| Z3 |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Shartein aur logical takraav (Astra, 21 Dec) | Baatcheet mein aaya | NAHI |
| GeoPandas |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Geography data (Astra, 21 Dec) | Baatcheet mein aaya | NAHI |
| SymPy (jaanch ke liye) |  | BSD-3-Clause | Equations, logic (Astra) | Baatcheet mein aaya | AADHA |
| Qwen-Image-2.1 |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Kirdaar ek jaisa 10 reference tak, transparent cut-outs (digest, 15 Dec) | Baatcheet mein aaya | NAHI |
| Open image model + ControlNet (GPU) |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Sketch ki lakeeron par paint (4 Dec) | Baatcheet mein aaya | NAHI |
| Gemini Transcribe 1 |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | 93 bhasha, shabd timestamps (digest) | Baatcheet mein aaya | NAHI |
| Qwen4-35B-A3B, DeepSeek-V4.1-Flash, IKS-Instruct |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | BIE ke apne GPU ke khule model (digest) | Baatcheet mein aaya | NAHI |
| IndicF5 |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Navin ki awaaz ka clone (30 Nov test) | Baatcheet mein aaya | ROKA |
| ElevenLabs |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Purane code mein awaaz | Baatcheet mein aaya | ROKA |
| Kling / paid AI video |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | AI video | Baatcheet mein aaya | ROKA |
| TripoSR |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Photo se 3D mesh | Baatcheet mein aaya | ROKA |
| PDB bead models |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Molecule beads | Baatcheet mein aaya | ROKA |
| Quaternius 3D people (CC0) |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Photo mein 3D log (2 Dec) | Baatcheet mein aaya | ROKA |
| CLIP |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Tasveer pehchaan (DL4CV prayog, 62%) | Baatcheet mein aaya | ROKA |
| Remotion |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Purana video code render | Baatcheet mein aaya | ROKA |
| Blender |  | GPL-3.0-or-later (alag program; bane model BIE ke) | Photoreal render (Oct) | Baatcheet mein aaya | AADHA |
| Manim |  | MIT | Ganit animation | Baatcheet mein aaya | AADHA |
| SciFact / SciFact-Open / FActScore |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Daave sources se jaanchne ki research (Astra) | Baatcheet mein aaya | NAHI |
| Bayesian knowledge tracing |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Tutor ka mastery number (15 Dec) | Baatcheet mein aaya | NAHI |
| Anatomy (MIT) skill |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Saancha-kit ka idea (10 Dec) | Baatcheet mein aaya | NAHI |
| Kaggle free GPU |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | GPU test (4 Dec) | Baatcheet mein aaya | NAHI |
| PixiJS + pixi-filters |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Film mein effects (almaari yojana, 3 Dec; chat c046) | Baatcheet mein aaya | NAHI |
| tsParticles |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Film mein particles (almaari yojana, 3 Dec; chat c046) | Baatcheet mein aaya | NAHI |
| Piper TTS |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Tez CPU awaaz, raftaar ki tulna (30 Nov; chat c039) | Baatcheet mein aaya | NAHI |
| Sarvam Bulbul |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Text se awaaz, 11 Indian bhashayein (30 Nov; chat c039) | Baatcheet mein aaya | NAHI |
| Cleanvoice |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Navin ki recording ki safai ek baar (30 Nov; chat c039) | Baatcheet mein aaya | NAHI |
| Google Cloud credit (AI Pro ke saath $10/mahina) |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Gemini API ke liye muft credit (13 Oct; chat c003) | Baatcheet mein aaya | NAHI |
| PhET simulations |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Interactive simulations ka srot (20-21 Oct; chat c006) | Baatcheet mein aaya | NAHI |
| JSXGraph |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Ganit ke interactive graph (22 Oct subject toolkit; chat c007) | Baatcheet mein aaya | NAHI |
| Graphviz |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Polity/rishton ke chitra (22 Oct subject toolkit; chat c007) | Baatcheet mein aaya | NAHI |
| flubber |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Ek shakal se doosri mein badalna (22 Oct subject toolkit; chat c007) | Baatcheet mein aaya | NAHI |
| Gemma 4 (open model) |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Apne GPU par muft model (20 Oct; chat c006) | Baatcheet mein aaya | NAHI |
| Unsloth |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Apne model ko sasta fine-tune karna (24 Oct; chat c011) | Baatcheet mein aaya | NAHI |
| vLLM |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Apna model tez chalana (24 Oct; chat c011) | Baatcheet mein aaya | NAHI |
| Bioicons, Reactome icons, PhyloPic, Openclipart, Iconify |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | SVG srot (25 Oct cinematic library; chat c013) | Baatcheet mein aaya | NAHI |
| Smithsonian 3D, Sketchfab |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | 3D model srot (25 Oct; chat c013) | Baatcheet mein aaya | NAHI |
| postprocessing (pmndrs) |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | three.js mein glow, depth-of-field (25 Oct; chat c013) | Baatcheet mein aaya | NAHI |
| Wan 2.2, LTX-2.3, HunyuanVideo 1.5 (open video model) |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Apne GPU par AI video (26 Oct; chat c015) | Baatcheet mein aaya | NAHI |
| Mixamo, Meshy, OpenGameArt |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Rig kiye kirdaar, AI 3D, game assets (25-26 Oct; chat c014-c015) | Baatcheet mein aaya | NAHI |
| Objaverse |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | ~7 lakh khule 3D model (CC BY/CC0, 27 Oct; chat c016) | Baatcheet mein aaya | NAHI |
| ambientCG |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | CC0 materials (27 Oct; chat c016) | Baatcheet mein aaya | NAHI |
| Tabler, Phosphor, Material icons |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Khule icon (27 Oct; chat c016) | Baatcheet mein aaya | NAHI |
| Freesound (CC0), Kenney audio |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Khuli awaazein (27 Oct; chat c016) | Baatcheet mein aaya | NAHI |
| yt-dlp |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | YouTube video ki jaankari (title, chapters, subtitles) (27 Oct; chat c016) | Baatcheet mein aaya | NAHI |
| Veo (Google AI video) |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | AI video model (10 Nov; chat c021) | Baatcheet mein aaya | NAHI |
| Polycam, Luma, Niantic Spatial |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Photo se 3D (bazaar ki khoj, 20 Nov; chat c025) | Baatcheet mein aaya | NAHI |
| COLMAP (BSD), gsplat (Apache) |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | Photo se 3D ke khule auzaar (20 Nov; chat c025) | Baatcheet mein aaya | NAHI |
| OpenAI Sora API |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | AI video (20 Nov; chat c025) | Baatcheet mein aaya | NAHI |
| MediaPipe |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | tasveer mein haath, chehra, sharir khud dhundhna (director ke liye) | Baatcheet mein aaya | NAHI |
| function-plot |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | apne aap banne wala graph (y = f(x)) | Baatcheet mein aaya | NAHI |
| simplex-noise |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | kan aur halchal ke liye noise | Baatcheet mein aaya | NAHI |
| OWLv2 |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | tasveer mein naam wali cheez dhoondhna (open detector) | Baatcheet mein aaya | NAHI |
| Grounding DINO |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | tasveer mein naam wali cheez dhoondhna (open detector) | Baatcheet mein aaya | NAHI |
| MakeHuman |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | code se insaan ka 3D dhaancha (output free) | Baatcheet mein aaya | NAHI |
| IUCN Red List API |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | jeevon ki sankat suchi | Baatcheet mein aaya | NAHI |
| Biodiversity Hotspots 2016 (Conservation International) |  | Jaancha nahi: BIE mein nahi; jodne se pehle licence jaanch (Build freedom niyam) | hotspot naksha data | Baatcheet mein aaya | NAHI |

## Saare niyam: 914 (poori suchi `kaam_register/data.json.gz` mein, key `nall`)

- Rulebook niyam (locked): 130
- Seekh/yaad (writer): 121
- NIYAM (TAY): 94
- Baatein se niyam: 79
- Scene planner skill: 55
- Seekh/yaad (planner): 52
- CLAUDE.md (kaam ke niyam): 52
- Film ki raaye: 50
- Navin ke shabd (writer): 48
- Navin ke film verdict: 43
- Khel maker skill: 32
- Navin ki tippani se niyam: 32
- Jode (writer): 31
- Script writer skill: 25
- Khel form: 25
- Golden kaise bana: 22
- Planner ka sawaal: 12
- NIYAM (BADLA): 5
- NIYAM (OPEN): 4
- NIYAM (NAHI): 2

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
| S-19 | writer skill (navin-ki-baatein: Physics); level check bie/brain/level.py (neet_11_12) | writer skill + level check | script stage (Physics keph102) |  |
| S-20 | Claude ka namuna (artifact VewsZthW…); BIE ke writer mein abhi nahi | process (Claude khaane design kare) | — | BIE ka writer har heading ke khaane bhare |
| S-21 | writer skill (kadam 7); bie/brain/shabd.py, do_matlab.json; studio_script.RULES (PR #611) | writer skill + code ki jaanch (maan: galti; baaki: writer tole) | script stage | nayi heading par naap; doosra padhne wala jo sirf Hinglish padhe |
| F-0a | studio_film.problems (dikhaya = bola), chhaya_film.named_in (said-only) | code check + form | film |  |
| F-0b | studio_film.style_for, look_for (mixed) | code | film |  |
| F-0c | rulebook/dikhane_ki_kitaab.json; chhaya_film.journey | form | film |  |
| F-0d | studio_voice (Kokoro); vm_voice (clone) | — | Kokoro chal raha | Navin ki apni awaaz (faisla) |
| F-0e | process | koi paid video model nahi | — |  |
| J1 | studio_film.joined; vm_studio.whole_films | code | film |  |
| X3 | studio_film (no cut) | code | film |  |
| X1 | studio_film (inset), dikhane_ki_kitaab | form | film |  |
| X2 | — | NAHI chuna | — |  |
| — | Koi code nahi: Navin ne mana kiya (28 Nov) | Aisa na banana: scene planner skill ki film-verdicts mein mana wali baat |  |  |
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
| — | Koi code nahi: Navin ne mana kiya (2 Dec) | Aisa na banana: scene planner skill ki film-verdicts mein mana wali baat |  |  |
| W5 | assets licence; process | licence record | — | Navin ya licensed source se photo |
| TG-1 | tools/vm_claude_tags.py (opus xhigh) | process | tags |  |
| TG-2 | vm_claude_tags; chhaya.py; sawaal 'naya' | code | tags |  |
| TG-3 | process; SUMMARY times | naap | tags |  |
| TG-4 | process (blind A/B) | process | — |  |
| TG-5 | imtihaan, sawaal_banao; review off | code | film | almaari se tasveer (book dar book kam) |
| TG-6 | ROADMAP | process | — |  |
| TG-7 | process | process | — |  |
| TG-8 | Navin ki jaanch; heading ka page (tools/heading_page.py) | process (Navin ka verdict) | har film ke baad | AI review ke 8 sawaal ka packet (9.2) |
| TG-9 | process (film banate waqt purani tasveer aur plan ka chunav) | process | film stage |  |
| E9 | bie/brain/molecule_badlaav.py; chhaya_film.Writer.atom_by_atom; studio_player.html | film form (code) + player | film stage (12.6c) | Navin ka verdict |
| PH-1 | writer skill (script ka hissa); bie/brain/saancha/gati.py (chaal ka data) | writer skill + model | script stage; film abhi nahi | Physics film engine: graph ke saath chaal (7.1) |
| PH-2 | bie/brain/kriya_kosh.py (parivaar); bie/brain/saancha (gati, process); bie/brain/manch.py (chaal) | kosh + model + manch | film stage (Physics) | process parivaar, cheez ki properties, frame par process ki jaanch |
| PH-3 | bie/brain/manch.py; studio_film (visual manch); studio_player.html (stageStep); tools/vm_claude_film.py (plan, apply) | film form (code) + player | film stage (code form, Physics) | VM film 2.1d (job ph13d); pul, sadak, graph kit PR #586 |
| PH-4 | bie/brain/manch.py (apply: anchors, moments); studio_player.html (stageBuild: MS.at) | film form (code) + player | film stage (code form, Physics) | Navin ka verdict |
| PH-5 | bie/brain/saancha/gati.py (drishya_problems); manch.py (anumaan); studio_player.html (label bina number) | model check + player | saancha + film stage | Navin ka verdict |
| PH-6 | bie/brain/manch.py (marks: secant, tangent, point, span); studio_player.html (msGraph) | film form (code) + player | film stage (code form, Physics) | Navin ka verdict |
| PH-7 | bie/brain/manch.py (apply: numbers_from, _card); studio_player.html (label bina number) | film form (code) + player | film stage (code form, Physics) | Navin ka verdict |
| PH-8 | bie/brain/vastu.py, vastu_card/ (naap wali cheezein code se; tasveer/ mein BIE ki apni tasveerein, PR #597) | card ka niyam + Navin ka verdict | film stage (tay form, karo) | BIE ki asli film mein; Living Book ka roop khula |
| PH-9 | 2.2b ki film (job ph21-a): tay form (karo) + cheezon ke card | Navin ka verdict: disha sahi | film stage (tay form, karo) | film ka pass; baaki hisse |
| — | Code-ghar nahi (demo, BIE output nahi); Demos suchi: 'Van Helmont film v1-v3' | Seekh dikhane_ki_kitaab ke 'kahani' namune mein; kankaal tool kadam 7.4 mein |  |  |
| — | Code-ghar nahi (demo, BIE output nahi); Demos suchi: '3D tarazu (three.js, ₹0)' | BIE mein nahi; 3D duniya ka kaam kadam 2.3 mein |  |  |
| — | Code-ghar nahi (demo); seekh code mein: bie/brain/picture_parts.py, part_spin.py | E2 niyam; Demos suchi: 'E2 clips' |  |  |
| — | Code-ghar nahi (demo); seekh golden mein: bie/brain/namuna_film/11.6.3a | Demos suchi: 'Golden 11.6.3a film'; tools film_tween, film_build |  |  |
| — | Code-ghar nahi (demo); seekh golden mein: bie/brain/namuna_film/11.6.3a (Tareeka 1 + 4) | Demos suchi: '11.6.3 film Claude ki script par' |  |  |
| — | Code-ghar nahi (demo, golden namuna): bie/brain/namuna_film/11.6.3a | Film checks golden par chup rahein (kadam 4.7 ka test) |  |  |
| — | Code-ghar nahi (BIE output ka verdict: FAILED, 25 Dec): film jobs ph8d, ph8e, ph9d, ph9e, tools/vm_claude_film.py | Seekh BIE mein: NIYAM PH-3 (bie/brain/manch.py, PR #585), asked_motion_problems (PR #579), kriya_kosh (PR #575) |  |  |
| — | Code-ghar nahi (BIE output ka verdict: PASSED, 25 Dec): script jobs ph3f, ph4, ph6f, ph5, tools/vm_claude.py | FOUNDER ACCEPTED BIE output; chhaya jobs ph7, ph10, ph11, ph12 |  |  |
| — | Code-ghar nahi (BIE output ka verdict: FAILED, 24 Dec): film jobs w11a-g, w12a-g, tools/vm_claude_film.py | Seekh BIE mein: niyam E9 (bie/brain/molecule_badlaav.py), TG-8, TG-9; kadam 1.13 |  |  |
| — | Code-ghar nahi (BIE output ka verdict): VM Claude film job, tools/vm_claude.py + .claude/skills/bie-scene-planner | FOUNDER ACCEPTED BIE output (job cf3, cf3r) |  |  |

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
- **#175** 2026-11-20 · naya BIE · 5 files — Pehli living film ne jo dikhaya, usse safai. · kaam: K076, K083, K087, K088, K089, K165
- **#176** 2026-11-20 · naya BIE · 7 files — Studio films: har NCERT line padhai jaye, ek film, ek baar ek cheez. · kaam: K028, K071, K076, K083, K087, K088
- **#177** 2026-11-20 · naya BIE · 5 files — Label tasveer par, badhta scale; Q14 remake report. · kaam: K071, K076, K083, K087, K088, K089
- **#178** 2026-11-20 · naya BIE · 4 files — Dhaanche ka rang sirf uski tasveer par; H+ label naam se bole. · kaam: K076, K083, K087, K088, K089, K165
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
- **#201** 2026-11-23 · naya BIE · 5 files — Heading films: subscript, station naam, asides padhe; player label ek naam ek. · kaam: K076, K083, K087, K088, K089, K165
- **#202** 2026-11-23 · naya BIE · 6 files — Cheez khud chale, tasveer wahi dikhaye jo bola, glossy wapas. · kaam: K076, K083, K087, K088, K089, K165
- **#203** 2026-11-23 · naya BIE · 5 files — Atki maker call ek baar dobara; ek film gire to baaki na rukein. · kaam: K071, K076, K083, K087, K088, K089
- **#204** 2026-11-23 · naya BIE · 11 files — routeS: AI tasveer + SAM 2 se hilne wale parts. · kaam: K071, K076, K083, K087, K088, K089
- **#205** 2026-11-23 · naya BIE · 8 files — Moving-parts runs aur do 11.6.3b films ki seekh. · kaam: K076, K083, K087, K088, K089, K093
- **#206** 2026-11-23 · naya BIE · 10 files — Aatma ki almaari: pass film ke tareeke, vishay ke shabdon ke bina. · kaam: K002, K068, K076, K083, K087, K088
- **#207** 2026-11-24 · naya BIE · 7 files — Job ki apni almaari; rakhi tasveer apne shabd rakhe; parts dikhne layak hilein. · kaam: K071, K076, K083, K087, K088, K089
- **#208** 2026-11-24 · naya BIE · 7 files — Side se ghoomta part sach mein ghoome (r2). · kaam: K071, K109
- **#209** 2026-11-24 · naya BIE · 9 files — Hybrid look, camera shabdon ke saath, raaste dhaancha, press/pull/grip. · kaam: K068, K071, K076, K083, K087, K088
- **#210** 2026-11-24 · naya BIE · 5 files — r3 ki seekh: raasta sirf carrier se, halki dimming. · kaam: K076, K083, K087, K088, K089, K165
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
- **#249** 2026-11-30 · naya BIE · 5 files — Film build 2a: director ginti ke bina (A5, E8, E5, D6). · kaam: K076, K083, K087, K088, K089, K165
- **#250** 2026-11-30 · naya BIE · 5 files — Film build 2b: raasta wahin khatam jahan line kahe (E1). · kaam: K076, K083, K087, K088, K089, K165
- **#252** 2026-11-30 · naya BIE · 8 files — Film build 2c: asli samay, split screen, kitaab ka figure (N8, N6, N5). · kaam: K076, K083, K087, K088, K089, K093
- **#253** 2026-11-30 · naya BIE · 12 files — Film build 2d+3: E4 inset, asli molecule, mudne wale parts, carrier move. · kaam: K071, K076, K083, K087, K088, K089
- **#254** 2026-11-30 · naya BIE · 5 files — Voice step 2: har chapter ki apni shabd-suchi banana aur sunna; IndicF5 test. · kaam: K071, K092, K109
- **#255** 2026-11-30 · naya BIE · 6 files — Film build 4: job p4 ki seekh (state tasveer, heading ki kitaab lines). · kaam: K071, K076, K083, K087, K088, K089
- **#256** 2026-12-01 · naya BIE · 4 files — Sirf kitaab ke figure ka naam lene wala pin kuch nahi jalata. · kaam: K076, K083, K087, K088, K089, K165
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
- **#293** 2026-12-03 · naya BIE · 5 files — Film A ka doosra review (cf3r): skill mein seekh, do gap theek. · kaam: K076, K083, K087, K088, K089, K165
- **#294** 2026-12-03 · naya BIE · 3 files — Galat key jo sahi padding chhode wo bhi fail unlock (vault). · kaam: K032, K033, K034, K035
- **#295** 2026-12-03 · naya BIE · 4 files — Codex lambi file tukdon mein padhe; frames line aur second se. · kaam: K066
- **#296** 2026-12-04 · baaki · 3 files — Codex test 2 par Navin ka verdict.
- **#297** 2026-12-04 · naya BIE · 16 files — Padav 1: galti ki jaatiyan aur unke checks. · kaam: K079, K084, K085, K166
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
- **#348** 2026-12-09 · naya BIE · 4 files — Still-line check shabd aur drawing gine (A5). · kaam: K076, K083, K087, K088, K089, K165
- **#349** 2026-12-09 · naya BIE · 7 files — Har screen 1: har screen par size naapo, size ki farsh. · kaam: K079, K084
- **#350** 2026-12-09 · naya BIE · 9 files — Har screen 2: khade phone ke liye film (tall). · kaam: K053, K054, K069, K076, K078, K079
- **#351** 2026-12-09 · naya BIE · 5 files — Naam diya gaya cheez pehle paida ho (H se H+). · kaam: K054, K055, K056, K057, K058, K059
- **#352** 2026-12-09 · naya BIE · 4 files — Eyes v3: saaf outline. · kaam: K070
- **#353** 2026-12-09 · naya BIE · 4 files — Ek mulaqat mein paanch utpaad, teen kism tak. · kaam: K076, K083, K087, K088, K089, K165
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
- **#383** 2026-12-10 · naya BIE · 6 files — Kitaab ka ek rang-kunji (R14). · kaam: K023, K053, K054, K069, K085, K166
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
- **#542** 2026-12-22 · docs · 5 files — Register ka gehra daur: har function, har PR, kitab ki cheezein, verdict, purana BIE, chhote kadam.
- **#543** 2026-12-22 · docs · 5 files — Register: baatcheet, demo, library, har niyam, har file ki line, har kadam ka kaam aur bulawa.
- **#544** 2026-12-22 · docs · 5 files — Register: har function Hinglish mein, kaun use bulata hai, har chhote kadam ka kaise aur kab.
- **#545** 2026-12-22 · docs · 3 files — Register: 22 Dec ki chat PDF padh kar milayi.
- **#546** 2026-12-23 · docs · 5 files — Register: chat ki har baat ek ek karke padhi, andaaze band.
- **#547** 2026-12-23 · docs · 6 files — Register: dono hisse ek doosre se jaanche, har khuli cheez ko kadam mila.
- **#548** 2026-12-23 · docs · 5 files — Register ka doosra hissa: lakshya, ek raasta, ek kram, minute tak ke chhote kadam.
- **#549** 2026-12-23 · docs · 6 files — Register: har ishara aur har list ka khaana jaancha.
- **#550** 2026-12-23 · docs · 5 files — Register: lakshya ke har hisse ke kadam hain.
- **#551** 2026-12-23 · docs · 5 files — Register: kadam 0.3 poora, VM Claude ka sign-in naya hua aur jaancha.
- **#552** 2026-12-23 · docs · 7 files — Raasta 2 kaam ka kram bana; register master list raha.
- **#553** 2026-12-23 · naya BIE · 20 files — Film ki galtiyan kism se theek (kisi bhi chapter ke liye); kharche ka naap; teen set (abhyas, regression, anjaan). · kaam: K053, K054, K055, K056, K057, K058
- **#554** 2026-12-24 · naya BIE · 35 files — har cheez ka ek id, pehla saanjha model (NCERT 12.4.2), BIE khud model likhe uska stage. · kaam: K032, K033, K034, K035, K045, K047
- **#555** 2026-12-24 · naya BIE · 16 files — model ke apne sawaal, har line ki kyun-kaise kadi aur film mein uska button. · kaam: K053, K054, K055, K056, K057, K058
- **#556** 2026-12-24 · naya BIE · 6 files — har raaste par apni cheez; 12.6 ke frame dekhkar mile galat drishya niyam se theek. · kaam: K053, K054, K055, K056, K057, K058
- **#557** 2026-12-24 · naya BIE · 14 files — molecule ka badlav atom dar atom; amino acid ka model code se; film mein 'pehle socho'; 12.6c ka amino acid hissa. · kaam: K054, K055, K056, K057, K058, K059
- **#558** 2026-12-24 · docs · 8 files — Register: 24 Dec subah ki baatein, #554–#557 main par, BIE ka pehla apna model (12.4.2).
- **#559** 2026-12-24 · naya BIE · 4 files — VM job mein 'level' khaana (Navin ki haan): Physics Ch 2 Class 11 NEET/JEE par; NIYAM mein S-19 aur Physics film ka vision PH-1. · kaam: K108
- **#560** 2026-12-24 · naya BIE · 2 files — Gati model: ek chaal, har roop (x, v, a, graph, kitaab ki Table 2.1) ek data se; Physics keph102. · kaam: K163
- **#561** 2026-12-24 · naya BIE · 2 files — Kitaab padhna: table jaisi ya underline wali heading bhi heading (keph102 mein 2.4 aur Summary). · kaam: K009
- **#562** 2026-12-24 · baaki · 1 files — Writer ki skill mein Physics ke liye Navin ke shabd aur PH-1 ka script wala hissa.
- **#563** 2026-12-24 · baaki · 1 files — Writer ki yaadein: Physics 2.1 ke do AI review aur Navin ki pasand ki seekh.
- **#564** 2026-12-24 · docs · 8 files — Register aur STATUS: Physics Chapter 2 shuru; 2.1 do writer se, andha review; 2.3 ki aazmaish.
- **#565** 2026-12-24 · ? · 0 files — Script ki jaanch: ikai aur chinh (metre per second, plus, minus) term hain, aam English nahi.
- **#566** 2026-12-24 · docs · 7 files — Register aur STATUS: 2.3 teen writer se, andha review; PR #565.
- **#567** 2026-12-25 · baaki · 1 files — Writer ki yaadein: Physics 2.3 ke do andhe review ki seekh (disha pehle, m/s aur m/s², average aur ek pal, ek pal ek samay nahi).
- **#568** 2026-12-25 · docs · 3 files — STATUS, NIYAM S-18, SEEKH_LOG: 2.1 pass; 2.3 ke writer khule, Navin ka verdict Y sudhaar ke saath; lean ki shart; Navin ki awaaz.
- **#569** 2026-12-25 · naya BIE · 3 files — Script ki jaanch: heading ke ant mein shuru ka sawaal dobara poochhna (B3) dohraana nahi. · kaam: K038, K040
- **#570** 2026-12-25 · docs · 7 files — Register aur STATUS: 2.3 ki Y sudhari (ph6f), PR #569.
- **#571** 2026-12-25 · docs · 3 files — Register: 3D duniya ki baat (25 Dec 12:34).
- **#572** 2026-12-25 · naya BIE · 10 files — 3D rail duniya: gati model se trainein, camera train mein ya kisaan ki jagah, ghadi, khidki, door se padhne layak naam. · kaam: K076, K083, K087, K088, K089, K163
- **#573** 2026-12-25 · naya BIE · 3 files — Chaal ke shabd (niyam E8): bhaagna, ja rahi, aa rahi, sarakna, palatna. · kaam: K076, K083, K087, K088, K089, K165
- **#574** 2026-12-25 · docs · 6 files — Register aur STATUS: 3D rail duniya, 2.1 ka andha namuna, kriya ki kami, Astra ke liye kits ki suchi.
- **#575** 2026-12-25 · ? · 0 files — Chaal ki ek hi jaanch: chhaya ki kriya, line ka English, har kriya ke saare roop code se; chhootne wali lines 35 se 0.
- **#576** 2026-12-25 · ? · 0 files — Taiyaari ki jaanch film se pehle: kitabon ke ideas BIE ke kits se, chapter ki report aur chhaya ki har line.
- **#577** 2026-12-25 · ? · 0 files — BIE heading ka gati model khud likhe (saancha job): Physics ki heading par chaal ka model, code ki jaanch aur Claude ke model se mel.
- **#578** 2026-12-25 · ? · 0 files — Cache wala download GitHub ke busy server par paanch baar koshish kare.
- **#579** 2026-12-25 · ? · 0 files — Chhaya jis line par chalne ko kahe, film us line par chalti dikhaye (chaal ki jaanch).
- **#580** 2026-12-25 · ? · 0 files — Canvas ke tests icons fixture se lein, network se nahi.
- **#581** 2026-12-25 · ? · 0 files — Docs: 25 Dec shaam: 2.1 namuna fail aur kyun, Navin ke jawab, heading ki table, Astra ki baat.
- **#582** 2026-12-25 · ? · 0 files — Codex ki tasveerein ek machine par baari-baari (CODEX_HOME mein taala): do jobs ek hi tasveer na uthayein.
- **#583** 2026-12-25 · ? · 0 files — Canvas director aur coverage ke tests bhi icons fixture se.
- **#585** 2026-12-25 · ? · 0 files — Manch film line mein: gati model ke drishya se code shot likhe, player film page mein zinda chalaye, chhaya ka imtihaan manch ke shabd padhe.
- **#586** 2026-12-26 · ? · 0 files — Manch badha: sadak aur gaadiyan, pul ka drishya (ghadi model ke pal pakde), graph kit, khadi chaal, BIE ka gati writer drishya bhi likhe; job ph13d ki seekh (ulti train ka munh, dono train frame mein, doori aur + − disha).
- **#587** 2026-12-25 · ? · 0 files — Docs: 26 Dec raat ka manch (STATUS, NIYAM PH-3 se PH-6, SEEKH_LOG, register).
- **#588** 2026-12-26 · ? · 0 files — ph13d, ph16, ph17 ki seekh code mein (dono train dikhen, number apni line par, patri dhoondhna, manch kabhi kaala nahi) aur BIE ke apne 2.1, 2.2 gati model film line mein (line vaakya se ginna, kisaan nishaan).
- **#589** 2026-12-26 · ? · 0 files — Docs: 26 Dec subah (BIE ke apne gati model, jobs ph14 se ph17, NIYAM PH-7, register).
- **#590** 2026-12-26 · ? · 0 files — 2.1 ki chhe filmon (ph18a-e) ki seekh: sadak ki lane, do patri do hi rahein, ghadi script ke pal par ruke aur sirf aage chale, card km aur apna pal bataye, note card par nahi, planner ke sudhaar manch tak.
- **#591** 2026-12-26 · ? · 0 files — ph18e-f ki seekh: train ko bindu maano to bindu dikhe, pul par train aate hue dikhe, gaadi apni patri par rahe, board par sirf poochha gaya sawaal, jo hissa chale wahi chale.
- **#592** 2026-12-26 · ? · 0 files — Docs: 26 Dec dopahar, 2.1 ki chhe filmon aur 2.2 shuru hone ka haal (STATUS, SEEKH_LOG, register).
- **#593** 2026-12-26 · ? · 0 files — 2.2a se c ki seekh code mein; film_check code khud chalata hai review ke baad; tay form (karo) prayog ke roop mein.
- **#594** 2026-12-26 · ? · 0 files — Batayi hui gati kabhi roki nahi jaati.
- **#595** 2026-12-26 · ? · 0 files — Docs: tay form ka naap (kasauti fail), 2.2 ke saat hisse, NIYAM PH-8, register.
- **#596** 2026-12-26 · ? · 0 files — Cheezon ke card (vastu): 16 cheezein code se bani aur badalti hain, bina tasveer; 2.2b ki galtiyan; 2.1 ka model stationon ke saath.
- **#597** 2026-12-26 · ? · 0 files — Asli roop wali cheezein: dial par code ki sui, code se khulta stoma, har tasveer ka record; naap wali duniya bina tasveer (abhi band).
- **#598** 2026-12-26 · ? · 0 files — Docs: card ka pehla BIE run (18 se 11), Astra ki Surface Lab, register.
- **#599** 2026-12-26 · ? · 0 files — ph20-a ki seekh: chord apni line par band hoti hai, chhapi patti card ke neeche chhupti hai, naam bolne par hi label; table, beaker, carrier card.
- **#600** 2026-12-26 · ? · 0 files — Docs: 26 Dec raat ka haal, register.
- **#601** 2026-12-27 · ? · 0 files — Cheezon ke card ki agli seekh: 2.2b ki bachi galtiyan.
- **#602** 2026-12-27 · ? · 0 files — Teer shabdon ke upar se nahi jaata, matra apne number par aati hai, likha number apni seema ko paar nahi karta.
- **#603** 2026-12-27 · ? · 0 files — Motion ke record mein unit ki jaanch: sahi number galat unit mein ho to pakda jaata hai.
- **#604** 2026-12-27 · ? · 0 files — Docs: 11 science lines, VM par do filmein, atom aur enzyme, register.
- **#605** 2026-12-27 · ? · 0 files — Atom asli ball jaise (har element ka rang code se), aur enzyme jo kabze par band hota hai.
- **#606** 2026-12-27 · ? · 0 files — Writer ki yaad: 2.1 se 2.4 ki science jaanch ne kya sikhaya.
- **#607** 2026-12-27 · ? · 0 files — Docs: 27 Dec subah ka haal.
- **#608** 2026-12-27 · ? · 0 files — Cheez tab aati hai jab aawaz bolti hai: samay.py; bola gaya shabd screen par chamakta hai; koi kaali screen nahi.
- **#609** 2026-12-27 · ? · 0 files — Docs: 2.2b par Navin ka jawab (disha sahi, PH-9), 2.2e aur 2.2c ka naap.
- **#610** 2026-12-27 · ? · 0 files — Docs: 11 science lines par haan, shabdon ka niyam S-21.
- **#611** 2026-12-27 · ? · 0 files — Pehle seedhi English line, phir Hinglish; do matlab wale shabd ki jaanch; bani hui film naye shabd le leti hai.
- **#612** 2026-12-27 · ? · 0 files — Docs: Navin ki Hinglish, theek waisi (S-21).
- **#613** 2026-12-27 · ? · 0 files — Docs: Navin ka lock (27 Dec 12:32): pehle capability, phir production.
- **#614** 2026-12-27 · ? · 0 files — Ek English word ka ek hi ling (kitna distance, badalne ka rate); shabd ki jaanch facts aur screen par bhi.
- **#615** 2026-12-27 · ? · 0 files — Sadak drishya hamesha likha jaaye (2.2f isi par ruki thi); chalti car ko ruki screen na ginein.
- **#616** 2026-12-27 · ? · 0 files — Docs: Step 1 band, poori filmein band; aakhri do test filmon ki seekh; Astra ke prompts capability se.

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
| 2026-12-24 | O | [Chapter ki script · 2. Motion in a Straight Line](https://claude.ai/artifact/4axJCTtkD3NUJAtpC1u61m) | Physics 2.1 ki script B: naya writer (ph3), dono AI ke review se sudhari (ph3f, v2, 24 Dec). AI: B 8.1 aur 8.2; dost aur Navin ('shayad') B; pakka verdict baaki. |
| 2026-12-24 | O | [Chapter ki script · 2. Motion in a Straight Line](https://claude.ai/artifact/H1okWpB7DSLNZ9NcVWFpUk) | Physics 2.1 ki script A: lean writer (ph3c, 35 kadam, 23 lakh token, 24 Dec). AI: A 7.5 aur 7.0; dost ne B chuni. |
| 2026-12-24 | R | [Amino acid ka hissa](https://claude.ai/artifact/XwfTcQrCJ3wAfiwoR6kuVK) | 12.6 film C ka amino acid hissa: BIE ne code se dobara banaya (atom dar atom), purana aur naya agal-bagal (24 Dec, PR #557). Verdict baaki. |
| 2026-12-24 | O | [Electron transport system aur oxidative phosphorylation: NADH aur FADH₂ se ATP](https://claude.ai/artifact/AqKCRcYp2hVzb6kYQGJpQs) | BIE ka pehla apna model: 12.4.2 (ETS), VM writer ne likha (m1-saancha-1242, 24 Dec); Claude ke model se 6/6 kadam, 5/6 ginti. Verdict baaki. |
| 2026-12-24 | T | [BIE ka kaam register](https://claude.ai/artifact/733sjuPPY6iWytTFp2WJvD) | Yeh register: har bana kaam aur aage ka har kadam (21-22 Dec, PR #540, #541). |
| 2026-12-23 | R | [Heading 12.6](https://claude.ai/artifact/QfU8D8Dm8QD1VvZLBbnxJ1) | 12.6 ka heading page (tools/heading_page.py, 23-24 Dec): saaton filmein, har hisse par faisle ka box. Navin: FAILED (24 Dec 07:38, 08:05). |
| 2026-12-23 | D | [ETS ka chalta model](https://claude.ai/artifact/L9jKZ6mFdgtdk9uqK1sjD1) | Claude ka likha model (bie/brain/saancha/shwasan_ets.json), BIE ke code ka page (tools/saancha_page.py), 23 Dec. Verdict baaki; BIE ka apna model alag page par (24 Dec). |
| 2026-12-21 | O | [Heading 12.6 films](https://claude.ai/artifact/ErSiHhdRGdPy67HvWED5hq) | 12.6 ki saat BIE films (w11a-g, 22 Dec, x5b2 script). Navin ka verdict (24 Dec 07:38, 08:05): FAILED. |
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

Verdict, card, blind test aur Astra ke 481 hisse (STATUS, SEEKH_LOG, ROADMAP, NIYAM se): `kaam_register/data.json.gz` (`faisle.ver`).

## Purana BIE: har package aur folder

| Package / folder | Section | Files | Lines | Brain/tools bulate | 21 Dec se chala | Faisla | Aage |
|---|---|---|---|---|---|---|---|
| `bie` | bie package root | 1 | 2 | 0 | 0 | Rakho: bie package ki jad (sirf __init__); saare packages iske andar, alag faisla nahi | Kuch nahi (jad); har package ka faisla apni row mein |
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
