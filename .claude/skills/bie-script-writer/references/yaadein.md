# Yaadein: what the script writer has learned

Newest at the bottom. Add a few lines after each heading you finish and after each verdict Navin gives: the date, the
book and heading, what you learned, his words verbatim when he gave any. Keep entries short; this file is read every
session. When it grows past about 300 lines, fold old entries into the skill or `navin-ki-baatein.md` in a reviewed PR.

## 2026-11-26 · Chapter 11 (Photosynthesis), headings 11.6.2 and 11.6.3

- The gold standard (11.6.3 c2–c3) was written by a Claude after Navin returned its first cut ("truncate kiya hai");
  the full rewrite passed. A good script comes from the way and from his review together.
- A fresh Claude given only BIE's messages wrote 11.6.3 much closer to the gold standard than Codex (BIE's problems
  17 → 2 → 0), but less tight: a few bookish "fact" lines, no wrong idea, a weaker slope picture, and 235 → 344
  sentences from fix rounds. So the writer matters most, and patching hurts.
- Claude's own 11.6.2 (relay daud misaal; ATP as a charged battery; gulel for bond energy; Figure 11.6 walked label by
  label; the 680 nm wrong idea) and Claude's 11.6.3 c4–c12 (carriers that take only an electron against those that take
  H⁺ too; PQ moving inside the membrane; Fd and FNR; lumen pH about 5 against stroma about 8, so about a thousand times
  the H⁺; the energy from light to electron to H⁺ to ATP; "biosynthetic" opened) are Claude's demos: Navin's verdict
  is pending, so they are not gold.
- Every plain-text call BIE sent Codex ended "Reply with one JSON object" (fixed in PR #224); if a BIE message seems to
  ask for two forms, follow the task's own form.

## 2026-11-27 · Chapter 11, heading 11.7.2 (Calvin cycle) · job c3, the taught chat's copy on the VM

- First heading written on the VM by the copy of the chat Navin taught (PR #227), a heading it had never written.
  181 sentences, 15.8 words each, 25 % spoken to the learner, 57 facts (9 teacher's extras); BIE's checks 0 problems
  after one rewording round that added nothing. Codex s6 on the same heading: 85 sentences, 18.4 words, 31 problems,
  English-heavy ("carbon ledger", "acceptor pool").
- Puzzle: every CO₂ uses up one RuBP, so why does the leaf never run out? The deeper turn held for regeneration with
  "ruko, pehle khud socho: RuBP ke paanch carbon kahan se aayenge?". Running picture: dukaan ki poonji (RuBP = poonji,
  CO₂ = naya rupaya, ATP + NADPH = bijli-mazdoori, sugar = kamaai), which carries the count exactly (₹15 + ₹3, ₹15
  back, ₹3 kamaai), why regeneration matters ("jo dukaandar poonji kha jaaye, uski dukaan agle din nahi khulti") and
  why RuBP is not in the In/Out table.
- Cost (Navin's Usage screen): one heading ≈ 14 % of a 5-hour session and ≈ 1 % of the week; 83 turns, each re-reading
  the whole memory.

## 2026-11-27 · heading 11.7.2 again · job c5, the same copy with a packet from BIE (kept out)

- 209 sentences, all 11 items, 0 problems; 63 turns, ≈ 12 % of a session. A new picture (dahi aur jaman) and finer exam
  points, but less of c3's why and no "ruko" at the real turn. The same copy writes differently each time: the way is
  what holds, not the lines.

## 2026-11-27 · Navin's verdict on c3 and c5

- "Bilkul c3 hi meri choice thi … uske teacher ka bolne ka tarika". "C3 is our golden benchmark after rectifying recap
  ke sath yaad rakhein ant mein shuru ka sawal aur khula chhodo." Keep c3's way; within it add the exam's fine points
  and B3's two ends (`navin-ki-baatein.md`, B3 and "Exam ki baareek baatein"). The packet is taken out again ("packet
  needs wala option bhi hata do").
- What c3 missed: "yaad rakhein" in the opening recap, and its closing question was half answered ("…apna khaas
  tareeka rakhte hain"); c5 asked the opening question again at the end and left the next one open.

## 2026-11-27 · heading 11.7.2 · job c6, Navin's verdict applied to c3, locked as the golden benchmark

- The same copy applied his verdict to its own c3 in 22 turns: the recap's third line opens "Yaad rakhein:" and a new
  line "Aage hum dekhenge ki yahi ek baat ek badi paheli khadi kar deti hai" leads into the question; at the end the
  opening question comes back and is answered (with the dukaan), and the C₄ question stays open: "C₄ paudhe alag kis
  baat mein hain, yeh aage hum dekhenge." 11 of 13 points word for word, 0 problems, 181 → 185 sentences.
- Learned: a closing question carries no part of its answer; "yaad rakhein" sits best on the recap line that already
  holds the one thing to keep, so the recap does not grow.
- Navin: "Haan, pakka karo". The heading is `references/benchmark-11.7.2.json` (learn the way, never copy; withheld
  while 11.7.2 of this book is written). The `bridge` field still names how C₄ plants differ; it is not spoken.

## 2026-11-27 · heading 11.6.2 · job c7, Navin's verdict on Claude's 11.6.2, locked as a golden namuna

- "Script yeh bhi bahut badhiya bani thi yeh bhi ek golden namune layak hai of course with the changes described in c3".
  The same copy added, in 26 turns: the recap's "Yaad rakhein: is safar mein electron ek hi disha mein chalta hai …" and
  "Aage hum dekhenge …"; one exam point (PS I is numbered for the order of discovery, not of work); at the end the
  opening question again with its answer, and "ATP bana kaise, yeh aage hum dekhenge." 4 of 7 points word for word.
- Navin: "Haan, pakka karo". The heading is `references/benchmark-11.6.2.json`. Its film (26 Nov) had a shot with no
  picture (the gulel, lines 18–19: black screen, labels only) and arrow colours that differ from the script: film work.

## 2026-12-01 · scene planning for 11.6.3a · Navin's verdict on `scene-planner/tippani-se-seekh.md`

- "tipaani se seekh file ok hai": the file stands (27 of his notes, each with what Claude understood and what applies to
  the whole film system, plus 12 questions a scene planner asks). His notes teach what should happen in that shot for
  that line of the script; Claude learns the reason and can teach it to Codex, but never turns a note made for one line
  into a general rule ("tez raasta" was context for one line only).
- Words: the director is BIE's section (`studio_film.py`: rules, the film form, code checks); the AI only fills the
  form. Claude once called the form-filler "director AI", a slip that came from the code's prompt, which opens
  "You are BIE's film director"; Navin's understanding is the right one.

## 2026-12-01 · Navin's verdict on Claude's gold film of 11.6.3a (21:10)

- "abhi bhi bahut kamiyan hai"; "jaise tum ek achhe script writer bane waise hi tumhe ek achha scene planner banna
  padega". Six notes (the dam inset covered the picture; the old incense and ball pictures brought their old faults; the
  story did not move; water → 2 H + O → one H loses its electron, the proton stays; the turbine did not turn and the
  water did not flow; line 6 wanted an "ATP formation" arrow splitting into site and process) are notes 28-34 of
  `scene-planner/tippani-se-seekh.md`.
- Next: "naye sire se banao bina pehale ki koi tasvir": a new scene plan from the script alone, new pictures, the tools
  BIE lacks built first. "4 5 video se mera matlb 4 5 heading ki video se tha": golden films are whole headings; after
  11.6.3a passes, all of 11.6.3, then Codex and the VM Claude make the same, then he decides who plans and films.

## 2026-12-02 · Navin's verdict on the v2 gold film of 11.6.3a, and Claude's own viewing

- "Abhi bhi kuchh kamiyan hai mai chahta hun ki mere batane ki bajaye tum khud video dekho aur mujhe raaye do ki kya kya
  aur krna chahiye"; "yhi script par tumhare hisab se dream video kya kaisi hogi, kaise wo banegi, kahan kya use hona
  chahiye". From now on Claude finds the faults first; Navin should not have to point them out.
- Claude played the film whole like a viewer (5:05, frames twice a second, motion per line) and found faults that the
  three-frames-per-line check during the build had missed: the hydrogen that loses its electron stays as H while a
  separate H⁺ appears (line 27); the ball floats up the slope on its own, see-through, while the hand stays behind (lines
  36–37, the opposite of "dhakelne mein energy lagti hai"); the question card is cut off at the top (lines 7 and 35); the
  membrane turns upside down and looks different from line 45. Weak: 66 s on one picture with a 14 px electron; the
  wrong idea of line 9 never acted out; story people still within a line; the dam's height difference not visible;
  no "dhalaan" for the proton gradient; no music or sound; the picture uses 64 % of the screen. Learned: judge a film
  by playing it, not by stills; a still never shows where a thing goes.
- Claude's dream film of the same script (page "11.6.3a Film Ki Raaye"): one membrane and one camera; the line's verb
  happens on its word; people move as rigged puppets; true physics; big moving words only for new terms; full sound;
  a full-screen MP4. Navin's decisions are pending (order, the face of real people, membrane orientation, music).

## 2026-12-02 · Navin's verdict on Claude's dream film of 11.6.3a (10:34)

- "badhayi ho jo bana hai bahut hi saaf suthara neat and clean samjh mein aane wala video bana yha 10 mein se 9 number
  milte hai tumhe"; "baandh wali photo tasveer ki nhi thi phir bhi samjh mein aayi" (the dam as a side cutaway worked).
- Still wanted: the story's people move only by picture changes; no 2.5D camera; the pushed ball does not turn ("yeh
  to physics ki process hai na"); a copy of the hand stays behind when the hands push; the HTML had no sounds or music;
  subtitles should have been English (rule F-1, missed); the voice must be final before whole-chapter work.
- Learned: a film is judged clean when every line does one clear thing on its word, and a cutaway that shows the
  inside of an analogy can teach better than its photo. Next: the full and the half Codex test on 11.6.3a ("dono
  imtihaan karenge"), and the grammar of showing (18 line types) written into BIE after his yes.

## 2026-12-02 · Navin on round two of the dream film (12:04)

- The dam as a 3D-looking cutaway: "10 mein se 10"; "photorealistic tasvir ki jarurat nhi padi"; such cutaways will
  serve the living book beside photos, and history, economics and above all geographical processes. Kept as a chosen
  tool with its reason, never a rule that replaces photos (his 10:47 note).
- People moving is still not good: work properly on photoreal actions (a hand, a head) on one or two moments of the
  script, clear and not strange, so the viewer connects (as in the soil experiment, a hand pouring soil); if that fails,
  try 3D characters. Optional: tell Mitchell's story the way the dam was shown, as a process that seems to really happen.

## 2026-12-02 · Navin on round three (12:37) and round four (13:51-15:55)

- Heads moving on photos: "bahut ajeeb lagta hai ... pakda jata hai ki ai ka kaam hai natural smooth nhi hai peeche
  chhap rehti hai during motion". Try everything in one film: "jo bhi chejeen try karni hai wo ek video mein hi try
  karlo ... iska matlb yeh nhi hai ki beech ki kucch cheejo par yeh try kar liya". Each way has to tell the whole story;
  trying a way on one shot proves nothing.
- Round four told lines 11-19 four times. His verdict: "tareeka 1 aur tareeka 4 hi shi hai" (photo + FILM, and the
  dam-like model). He did not take up 3D people in photos or the full 3D story. The Nobel photo frames were the best of
  all four, because the frames changed only a little. FILM still melts the lab ("melting effect ab bhi khatak rha
  hai"), because those frames changed a lot. Plan he approved: BIE measures how much each pair of frames differs, and a
  big jump gets a cut or more frames; the photo grids ask for 6-9 frames with one small change each.

## 2026-12-02 · The story's people come alive in their own picture (16:16-17:58)

- My first Tareeka 4 plan put signs on the same scenes; he rejected it: "Yeh to same hi scene plan laga achhe se socho
  yaar". Flat 2D puppets, a model that turns into a cartoon, and 3D figurines: "Koi sa bhi achha ni laga".
- What he meant: "in shots mein jo log hai wo baandh ki tarah 2d image hai aur motion wali cheejen kar sakte hain". The
  people in the model picture move the way the dam's turbine did, cut from their own picture, plus sounds, speech
  bubbles, their own voices and the other tricks of 2D animation.
- Test of lines 17-19: the hall's heads shake with motion lines; bubbles say "Nahi!", "Aisa kaise?", "Molecule to
  hoga!"; on the stage the medal arm swings, the medal sparkles, people clap. Small side-on heads cut half see-through
  and are left still. Verdict (17:49): "sahi hai par taali ki aawaj taali ki aawaj nhi lag rahi aur kokoro female voice
  ke beech mein nahi wo vakya khatam hone par yeh sounds honi chahiye thi". After the fix: "haan yeh ab perfect hai".
- Learned: the people's words, their bubbles and the crowd's sounds come after the teacher's line, never over her voice.
  Applause has to be many people clapping. Read his idea in his own picture before offering other styles: he meant the
  dam's own trick, done on the people.
- Lines 11-19 told wholly in Tareeka 4 (the model pictures, the people moving in them, bubbles and voices after the
  teacher's line): "haan kahani jamti hai" (18:27). Next: ways 1 and 4 blended.

## 2026-12-02 · Navin on the blend of ways 1 and 4, lines 11-19 (19:22)

- "achha bana hai blend"; "khali tareeka 4 bhi achhe se samjha pa rha hai aur yeh blend wala bhi"; melting "kaafi had
  tak sahi huyi hai kyuki controlled chhote steps mein movement huyi hai shayad isiliye".
- The blend: the people's lines (11, 13, 14, 15, 17, 19) in photo frames moved by FILM; the concept's lines (12, 16, 18)
  on the dam-like models; the camera dives from the scientists' thought into the lab model and from Mitchell's head into
  the membrane model. Bubbles, voices and crowd sounds after the teacher's line, as he passed earlier.
- Learned: his reading is right. FILM is clean only when two frames are close. BIE now measures each pair and cuts a pair
  that is too far apart, instead of melting it. "Kaafi had tak": one pair (Mitchell's finger up → raised hand, line 15)
  scored above the line and was let through after Claude looked at it; it is the likeliest place for what is left.
- Both ways teach the story: Tareeka 4 alone and the blend. Which one the whole film uses is still his to choose.

## 2026-12-02 · Navin on other subjects, the golden film, the skill and faces (19:29-19:44)

- Most melting left in the blend was line 17 (the hall leaning to the board while saying "nahi, molecule to hoga"): its
  frames were older than the jump check and were used again unmeasured (13). Fixed in the full film with new close
  frames (4.9-5.7), and BIE now measures every pair again at build. Learned: a fix that is not run on old files is not
  a fix.
- Other subjects: the way is chosen by the line, not the subject; the blend (photo for people and places, model for a
  hidden process, motion graphics for numbers and terms) is the base for every subject. A graph that draws itself is
  not in BIE yet.
- "jo ab poori video banaoge khalli wo golden namune mein jaaegi ya yeh demos bhi": golden is the full film he passes;
  the demos go into the skill as a record of what was tried and why.
- "skill bna do par mujhse kuchh mat maangna ... mai just yeh chahta hun ki skill se vm wala claude ki wahi aa jaaye
  jahan ab tum khade ho": the skill `bie-scene-planner` (repo `.claude/skills/`, copies in the project's
  `scene-planner/`). Running a film job on the VM is still to come and needs his security yes.
- Faces: "yeh to historical chehre hai jaise peter mitchel jiska chehra public domain mein hai". Open (NIYAM W5); until
  settled, a made-up face with a name card.

## 2026-12-02 · Navin's verdict on the full film of 11.6.3a (20:37)

- "haan yeh sahi hai yeh golden namuna hai bas agarbatti mein mahilla sar ghumati hai tab thoda melting effect hai".
  The full 48-line film (lines 1-10 and 20-48 from the dream rounds, the blend for 11-19, line 17's new frames) is the
  golden namuna of 11.6.3a's film.
- The room's frames scored 4.8-6.7, under the 7.5 line, and the woman's head turn still melted a little. Learned: the
  whole-frame measure averages; a face is a small part of a room, so its melt hides in the mean. The measure has to look
  at the moving part itself (faces, small blocks), and a head turn needs closer frames.
- His questions: how the VM Claude's job grows to films and who then asks Codex for pictures; where the 18-line grammar
  is (it was in the chat only and was lost when the chat was shortened: never written to a file); the skill was made
  before the golden film (it must now carry the golden); whether the Codex test still holds now that there is one build
  tool; whether the skill is for the scene plan only or for making the film too.

## 4 December 2026 · chapter 11 (k2) reviewed as a 10th-pass student; Navin's verdicts

- Navin likes k2's way of teaching ("pdhaane ka andaaj bahut badhiya hai"); a fix must change only the line it is about,
  never the flow around it.
- A word the learner does not know is opened, not cut ("70S"); insights and knowledge beyond the book that serve NCERT
  and the exam are welcome, as in a good NCERT reference book (his words in navin-ki-baatein.md).
- The script walks BIE's own figure and table: "is figure", "is table"; never "Figure 11.2 dekho", "Table 11.1 bharo",
  "ungli rakh kar", the book's colours or "uspar likha hai". The self-check lists such lines.
- The book's misprints are not named to the learner; teach the correct form and leave the slip to the review page.

## 4 December 2026 · Chapter 11, the review applied (jobs fx1-fx3) and Navin's verdict (18:41)

- The taught chat changed 135 named lines in three line jobs and kept 2,690 word for word; BIE's guard put nothing back.
  Each job's writer named what the list had missed (labels read without "us/is", "ungli chalao", an old line that a fix
  made wrong elsewhere in the heading); the next list came from that. "Sab ke liye sahi h".
- A figure walk without the book: "yeh stroma hai", "yeh mod B hai", "Is figure ka naam hai ...", "Chalo, is figure mein
  ek-ek hissa par chalte hue samajhte hain". A word opened for S-11: "S yaani Svedberg unit ... bacteria ke ribosomes
  bhi 70S".


## 2026-12-04 · Chapter 11 (fx3) read by the blind reviewer and the AI student (jobs rv1, st1)

- A reviewer from another provider (Codex), given each heading's book items and lines, flagged 82 of 3,473 lines; after
  Claude's check 21 are plain errors that Navin's passed script still had, for example: pH 8 called "kam khatta" (it is
  basic), "PS I ko electron seedhe PS II se milta hai" (through the carriers), "roshni stroma tak bheji nahi ja sakti"
  (the real reason: the sugar enzymes need chemical energy), "Hydrogen paani se electron bankar NADPH ke raaste aaya"
  (electrons and H⁺), "ATP do jagah banta hai" (the cytoplasm too), "RuBisCO sugar banata hai" (it fixes CO₂).
- Where errors sit: in "why" lines (a third of the errors and loose lines, against 8 % of all lines) and in the
  answers to the teacher's own questions. A writer should check a "kyunki" line and an answer line twice: the cause must
  be the true cause, not a neat-sounding one.
- Loose words ("sirf", "kabhi nahi", "har", "seedhe") are a weak sign alone, but 42 lines were wrong only because of one.
  Say "khaas taur par", "zyadatar", "is model mein" where the book's own examples or settled science allow exceptions.
- Book against science (Navin's verdict pending): when a book word clashes with settled science (11.6's "greater redox
  potential"), say the book's word as a name for the exam and teach the science; never explain the word into a wrong
  meaning.
- The AI student scored 131 of 177; nearly all its "partly" answers had the missing part in the script. Its score is not
  the script's score until the gaps are checked against the lines (BIE now does this in code).

## 2026-12-05 · The review's own classes checked again, and Navin's test for every fix (07:39-08:30)

- Navin: "kya yeh jaanch ho chuki hai ki tum sahi ho". Two reviewers agreeing (Codex flagged, Claude confirmed) was not
  proof. Checked again with the neighbouring lines, the book items and sources: 10 plain errors (not 21), 42 loose or
  incomplete lines, 9 lines need no change, 1 follows the book (11.6.2's "ATP in mitochondria and chloroplasts" is the
  book's own parenthesis), and 1 was ours: "osmotic yaani membrane ke aar-paar jaana" is Peter Mitchell's own meaning of
  "osmotic" (group translocation across the membrane, Nobel lecture). "RuBisCO sugar banata hai" is loose, not an error.
- Learned: read a flagged line with the lines around it and the script's own definitions (11.5 defines "uchhalna" as an
  electron going up to a higher level, which makes "antenna mein electron nahi uchhlega" wrong); check a word's history
  before calling it wrong; where no source is found, soften the line instead of calling it an error.
- His test for every fix and every changed line, in his words: "kitab ke context mein kya wo baat sahi hai, dusra kya wo
  factually sahi baat hai ya nahi kya scientifically sahi baat hai, aur yhi cheej badli huyi lines ke liye hai". For the
  locked 11.7.2 error: "jo baat kitab ke context aur scientifically factually sahi baat hai wo chuno". Job fx4 applies
  the 52 lines with this test; every changed line is checked again on both counts.

## 2026-12-05 · Chapter 11 fixed in four line jobs (fx4-fx7), the second blind review (rv2), and Navin's verdict on book against science (08:20-10:00)

- fx4 (52 named lines), fx5 (31), fx6 (14) and fx7 (4) changed only the lines they named; BIE's guard put nothing back.
  Claude checked every changed line on Navin's two tests: all passed except two of fx4's, which fx5 then fixed (11.4's
  green light, where carotenoids absorb only to about 520 nm and chlorophyll itself takes the rest weakly; 11.8's
  circular "why", RuBisCO is in the bundle sheath because the Calvin cycle runs there and the other way round).
- The blind reviewer again (rv2, 12 minutes, ₹0) raised 60 points: 16 held, 25 were old points already judged, 14 were
  too fine, read out of context, or the book's own words. Most of the 16 were a claim fixed in one line and left in
  another ("saari energy", "gine-chune bundle sheath cells", "har pal ek hi factor", "(CH₂O)ₙ = chhe baar juda").
  Claude's own trial code then found four more the reviewer and Claude had both missed. Learned: when a claim is fixed,
  search the whole script for the same claim before the job goes out; this is code work, not a reviewer's.
- A dated figure no reviewer caught: "aaj ki hawa mein CO₂ 300 se 400". NOAA: 424.68 ppm in August 2026 (about 0.042 %).
  Give the book's number for the exam and today's number with its date and source.
- Navin asked whether the reviewer judges a line alone: it reads a whole heading and that heading's book items, never
  other headings or Claude's review, and it does sometimes judge a line that its neighbours complete. So no reviewer
  point is applied without checking the lines around it, the book item it cites and a source.
- Book against science, his card (09:35): "Option 1 par kitab ki lines ke context mein aur figure jo samjhana chah rahi
  hai us context mein fit baithakar". Keep the book's word or exam answer and add the right science, fitted to what the
  book's figure shows. For example, 11.6: "greater redox potential wala acceptor; greater yaani scale par sabse upar.
  Iska redox potential sabse zyada negative hai"; 11.6.3: "is model ke hisaab se aath H⁺ ... asal mein Q cycle se zyada;
  exam ke liye model wala hisaab"; 11.9: "C₃ ke liye No, CO₂ ki pehli pakad ke hisaab se; thoda PEPcase har paudhe mein".

## 2026-12-05 · The teaching voice before everything; the blind reviewer turned off (10:15-10:40)

- Navin (10:15): "tumhara padhane ka dhanga tareeka nhi badlna hai kahi script se uski aatma hi chali jaaye". Measured
  fx3 (his passed script) against fx8: 97 % of lines word for word; "ruko, pehle khud socho" 23 and 23, questions 284 and
  284, "yaad rakhein" 74 and 75, 17.8 and 18.0 words a line; every misaal and the order kept. The risk sat in a few
  fixed lines that grew into notes (the CO₂ line with NOAA, 424.68 ppm and a definition of ppm). Learned: a fix that
  adds a true fact can still sound like a textbook; say it the way the teacher would ("aaj yeh lagbhag 0.042 percent
  hai") and keep the line short.
- Navin (10:22): "yeh andha reviewer hatao yaar mai passed huye script ke andaj se samjhota nhi kar sakta badi mushkil se
  wo andaj seekhaya hai jisse mushkil se mushkil baat bhi asani se samjh aa jaati hai ... jab jis chapter par mai
  bolunga aage tab ise le aayenge jaise physics ka kaam kiya ya chemistry ka ... aur phir hata denge". NIYAM S-15: no
  blind reviewer after fx8 unless he asks, for that chapter only. Real errors per round had fallen 52 → 16 → 9.
- fx8 (9 lines from rv3) passed both of his tests. Its biggest lessons: never explain a book's word into a new meaning
  ("greater yaani scale par sabse upar" was wrong; say the book's name, then what the figure shows and what science
  says); "bond energy" is the energy to break a bond, so never say energy is stored in bonds and released by breaking
  them; "organic yaani carbon wala" would make CO₂ organic.
- Navin (10:02) on film A: the VM Claude's film A of 11.6.3c is passed; Claude had said otherwise without reading the
  record. Now first in `scene-planner/film-verdicts.md` and in NIYAM section 4.
- 18 Dec: a line can be true and still teach a wrong idea. "Osmotic yaani kisi cheez ka membrane ke aar-paar jaana" is
  Mitchell's own sense, but a Class 11 child knows osmosis as water crossing a membrane, so the line must say "yeh paani
  wala osmosis nahi". Read every true line once more as the child: what could they take away wrongly? (NIYAM S-17;
  fixed by job fx12; the self-check's R18 register now flags this kind of line.)

## 2026-12-19 · Heading 11.7.1 written three times on isolated copies, two blind tests (Navin's verdicts)

- Test 1, today's way against the material laid out per heading: "X behtar", X being today's way (the jasoos and the laal
  topi). Test 2, today's writer against a slim copy of its memory: his verdict at 14:03, "thik hai y par hi chalte hai",
  Y again today's writer (jasoos, laal topi, two autos); X the slim copy (maala, bus stop, tiffin). Both other ways stay out.
- Before his verdict he read two outside reviews (the words below are reviews, not his):
  - Astra, for Y: "Y storytelling, curiosity, conceptual flow aur natural teaching mein behtar hai. Y ki sabse badi khoobi
    hai ki pehle bachche ke mann ki asli uljhan suljhati hai, phir terminology samjhati hai ... X mein maala, bus stop aur
    tiffin ki alag-alag misaalon se thoda flow toot raha hai. X ki ek khoobi zaroor hai ki woh experiment ke zariye
    samjhati hai ki vaigyanikon ne RuBP ko kaise pehchana."
  - Gemini, slightly for X: X's CO₂-stop experiment makes the five-carbon acceptor feel earned; its maala maps closer to
    the molecule; Y is stronger on exam traps (phosphate has no carbon, acceptor against enzyme, the 3 of C₃) and on
    the order of the reveal.
- Learned (as the skill already says): untangle the child's own confusion first, then give the term; one running misaal
  carries the whole heading; tell a mistake of the scientists as a lesson, never as invented history (his 4 December
  fix in this same heading; X's "unhone sirf ek chhoti maala dekhi" was that kind of line). Worth keeping when it is
  true: an experiment that shows how the scientists found it (here Calvin's team stopping CO₂: RuBP piled up, PGA fell),
  and a worked count (two CO₂, two RuBP, four PGA).

## 2026-12-19 · Heading 11.7.1, blind test 3: a writer from a new session against today's writer

- A new session with this skill, the gold standard, the benchmarks and these yaadein (no taught chat) wrote 11.7.1 in 55
  calls; shown blind against today's writer's draft. ChatGPT and Gemini chose it; Navin left the choice to Claude
  ("jo sach mein behtar hai use chuno"), who chose it too (not blind).
- What made it better: the puzzle first and one running misaal kept, plus a true experiment built on what the child
  already saw (11.7's light-off experiment: PGA rises, the acceptor falls, because fixing alone needs no ATP or NADPH);
  atoms counted the way water's splitting was balanced; a misaal whose own limit is the science's (in the dark only
  the glowing red cap shows, as only ¹⁴C shows on the X-ray film, so the unmarked trolley passes uncounted).
- What it missed, keep for next time: say the acceptor is not the enzyme that joins CO₂ to it; a reason for the
  scientists' guess is told as a lesson ("aisa lagna aasaan hai, kyunki ..."), never as their history; "C=O" is said
  on the open chain; give a reason only when it is the true one (why "Ru": to tell ribulose from ribose).

## 2026-12-19 · Headings 11.4 and 11.8 by a new session (jobs n3, n4), beside Navin's passed fx13

- 11.4: one running misaal (cricket: wicket-keeper = chlorophyll a; fielders = the other pigments; the boundary = the
  green light that goes back to the eye; the fielder who takes the bouncers = carotenoids against photo-oxidation)
  carried every idea, the protection too. Keep the book's four names for the exam while teaching that xanthophylls
  and carotenes are both carotenoids (S-14). What fx13 did better: the chromatogram's bands in order, bottom to top
  (chlorophyll b, chlorophyll a, xanthophylls, carotenoids), and Tsvet (1906). Watch the length: 4,137 words to 3,421.
- 11.8: the rehat (a village well's wheel of buckets turned by a bullock) maps capture, carrying, the heap of CO₂ in
  the tank and the bullock's work (the 2 ATP per CO₂), so the cost has a place in the picture; say why the two enzymes
  are kept apart (PEPcase in the bundle sheath would catch the released CO₂ again). fx13's checkpoint was good: if
  PEPcase stops, does the bundle sheath's Calvin cycle go on?
- Cheaper next time without cutting anything: learn the script's format once (it is in this skill and the
  benchmarks) instead of reading BIE's code; read the headings you need once; fix the self-check's findings together,
  not one edit at a time.

## 2026-12-19 · What two outside reviewers found in 11.4 and 11.8 (both versions), checked line by line

- Science slips to never repeat:
  - green light is not "mostly reflected" by a leaf; most of it is still absorbed, only a part comes back;
  - the light-needing step in making chlorophyll is not its last step;
  - chlorophyll a is in every organism whose photosynthesis gives oxygen, not in "every" photosynthesis;
  - do not say chlorophyll a "catches the most light" when the figure shows chlorophyll b's blue peak taller;
  - Tsvet's first chromatography used a column, not paper;
  - "never", "every", "at all" need proof: a C₄ leaf lacks CO₂ far less, not never; the mesophyll does not run the
    Calvin cycle, which is not the same as "makes no sugar at all".
- Teaching both reviewers praised: open with the child's own puzzle and say why it matters before the name (the harm
  of photorespiration, then its name); answer a gap the graph leaves (why there is still photosynthesis at 550 nm:
  light passes many cell layers and chlorophyll takes a little at each); a "what if it stopped?" puzzle (if PEPcase
  stops, does the bundle sheath's Calvin cycle go on?); close a cause fully (more CO₂ at RuBisCO, so less O₂ is
  joined, so little photorespiration). Both said the main misaal came in mid-heading: bring it in from the start.


## 2026-12-20 · Chapter 12 by both writers, read blind by Gemini and ChatGPT (seven headings); Navin's decision

- Navin, 18:49: the new-session writer is the production writer; the lean way follows once it is strong. Over 12.3, 12.6,
  12.4.1 and 12.7 the new writer was better on two and equal on two, at 30 % of the tokens. Your heading's teacher brief
  (`brief/<heading>.md`, from BIE's code) carries what the reviewers found, matched to the heading: read it first.
- What both reviewers kept finding, in both writers' scripts, beyond what Claude's own science check had caught:
  - a misaal whose own physics goes against the science: hydrogen as jhoothan (the value in the waste), a tempo's "wahi
    chaar sawaari hamesha" against the true point that a turn's CO₂ carbons are OAA's old ones, air = O₂ and smoke = CO₂
    when burning ghee's real exhaust grows; map each part and run the picture as a real thing would run;
  - the book's form against the science left out: say the exam's FAD⁺ and "tripalmitin, a fatty acid" once, with the
    science beside them (S-14); a figure's arrow that puts water at the Krebs cycle, corrected where it shows;
  - sure words a heading's own count contradicts ("har kadam par hydrogen", "hamesha NADH + H⁺", "har beej", "har zinda
    cell din-raat"); "lactate is another name of lactic acid" (it is its ionised form); "enzyme ek protein hai" (almost all);
  - the exam's names the science rests on, left out: succinate dehydrogenase, oxidative decarboxylation, the full forms.
- What they praised: a mechanism the learner predicts before the answer ("fat jalega, toh RQ 1 se upar ya neeche?"), RQ as
  carbons against electrons (10 NADH + 2 FADH₂ = 12 pairs = 6 O₂), the coal mine that dumps its coal unburnt
  (fermentation), "if alcohol dehydrogenase stops, does glycolysis go on?", the misconceptions of the high-energy bond and
  of next-day muscle pain, a figure's misleading arrow corrected on the spot.
- Both said every script could lose 20-25 %, and named answers that open with their question's words and the recap at
  the end. Those are Navin's decided rules A4, C2 and B3: keep them. Cut only a line said a second time with nothing
  new (Navin: shorter only where truly needless). The self-check lists such lines ("lines to look at again"; never a
  retell, an overview, a "yaad karo" pointer or an answer's opening); change one only where it is truly overstated or
  needless.

## 2026-12-21 · 12.2 and 12.4 by both writers, each with its teacher brief

- Lean way: 4.2 M (12.2) and 2.7 M (12.4) on the first write, BIE's check clean after its own false flags were fixed,
  no science finding from Claude; the new writer 13.2 M and 10.7 M, one line repaired in 12.2 ("glycolysis is breaking
  glucose without oxygen" made "it runs without oxygen too"). Blind reviews pending.
- The check's false flags, now fixed in BIE: a figure's marks joined in one fact ("6C / 3C / 2 ×") are said one by one;
  a name the page glued to its number ("Fructose1" from "Fructose1,6-bisphosphate") is said as "fructose 1,6-bisphosphate",
  never as "Fructose1"; a count the map marked as a term ("two molecules of NADH") is not a term, "do NADH" is right.
- Both writers kept the S-14 forms of 12.2 the way the brief asked: the exam's "hexokinase phosphorylates glucose and
  fructose" with "fructose se seedhe fructose-6-phosphate"; the figure's "triose phosphate (3-phosphoglyceric acid)"
  said as an acid; Krebs' cycle "also called aerobic respiration" said as its large part, using no O₂ directly.

## 2026-12-24 · Physics 2.1 by both writers, read blind by ChatGPT, Gemini and a reader with no science; Navin's choice

- Both reviewers and Navin's non-science friend chose the new writer's script (ChatGPT 8.1 against 7.5, Gemini 8.2
  against 7.0, the friend B); Navin leans the same way. Both scripts were understood; B was chosen for what follows.
- One running misaal through the whole heading: B kept one train (the boy, the uncle, the farmer, the bridge, the time
  table) from the question to the recap; A's bed, car, school bus and train were read as stories stitched together.
- Name the term when its idea comes: A explained "a chosen place to measure from" and never said "reference point".
- Let the learner predict before the answer: one "ruko, socho" in 22 minutes was read as too few. Ask, give a moment,
  let the common wrong guess be made, then show (3 s from rest at 1 m/s each second is 4.5 m, not 3 m).
- Keep position, velocity and acceleration apart with their units: metre, metre per second, metre per second per second.
- Direction with the plus-minus number line: another thing's velocity as seen from you is its velocity minus yours
  (80 − 100 = −20; −80 − 100 = −180), said once in words; not "same way subtract, opposite way add".
- Show a conversion the first time it is used (100 km per ghanta ÷ 3.6 ≈ 28 metre per second), and say every number with
  its unit, on the screen too.
- A teacher's extra must be right as said: "a collision's force is set by relative velocity" was wrong (mass and how
  fast the velocity changes matter too; that is force, Chapter 4). No made-up threshold: "much smaller" has no fixed
  number ("sau guna, hazaar guna" sounded like a rule).
- The screen must be true at the moment shown: a 600 m train on a 400 m bridge at 20 m per second has its engine at the far
  end at 20 s while its last coach is still 200 m before the bridge; the coach comes on at 30 s and leaves at 50 s.
- A learner from zero is not told "Class 9 mein aapne padha tha"; open the idea instead. Blood vessels are "khoon ki
  naliyan", not "nasein" (heard as nerves).
- Cost, for the way of working: the new writer spent 104 turns (12.1 M tokens read) on 2.1 and 121 (14.9 M) on 2.2,
  about half of them searching chapter_map.json for its own heading; the lean way 35 turns (2.3 M) on 2.1.

## 2026-12-25 · Physics 2.3 (acceleration) by three writers, read blind by two ChatGPT sessions

- Two sessions (one that had worked with Navin before, one fresh) read the three scripts as X, Y and Z and chose the same
  one (8.5 and 8.6, the others 7.9 to 8.2). Which writer made which is held back until Navin's own reading. What made it
  best: one device carried the whole heading, a signed velocity ruler with zero in the middle beside the ramp. The ball
  climbs while the mark moves down; at the top the ball stops for an instant and the mark keeps moving; then the ruler
  stands up as the v–t graph's axis. "Nishaan zero se jitna door, gend utni tez" needs no algebra.
- Signs: choose the positive direction on the screen before the first signed number, and show every switch on the screen
  too. Numbers given before a direction is chosen are speeds, and are called speeds. (All three slipped here: downhill
  readings shown as plus before "upar ko plus maan lo".)
- Units: a change of velocity is in m/s, an acceleration in m/s²: "4 bata 2, yaani 2 metre per second square", never "2
  metre per second". Pieces added to a velocity are aΔt (2 m/s² × 1 s = 2 m/s), never "+a". A rate per metre is (m/s)/m
  and is an average over that stretch; label it so.
- Average and instant: never say an average is "kisi ek pal ka sach nahi"; a smooth motion has its average value at
  some instant. Say "sirf average se pata nahi chalta ki kisi ek pal par kitna tha".
- A tangent can be steep, never "khadi": a vertical tangent has no finite slope, on any graph against time.
- One instant is not a stretch of time: a = 0 at one instant does not keep a body at rest. "Tab gend wahin tiki reh
  jaati" was the most serious error of the three; only "a zero ho, aur zero hi rahe" keeps it there. A straight piece of
  an x–t graph means a = 0 over that piece; a single zero says little about what comes next.
- The example must match its figure: "signal se chali car" (starting from 0) beside a graph that starts at v₀ > 0 was
  wrong; take a car or a ball that is already moving.
- Ask, then wait: "aapne socha hoga ki ..." right after the question, or a line that gives the answer before "ruko",
  takes the learner's thinking away. Put the pause before the reveal.
- The learner's own question: the distance gone in a second against the velocity at its end. From 3 to 2 m/s the ball
  goes 2.5 m in that second; show both readings together.
- The picture's physics: gravity is drawn straight down, and only its part along the ramp moves the ball, so the ramp's
  arrow is labelled acceleration. A corner in v–t (a step in a–t) is not a jump (an ideal bounce) and not a quick smooth
  change. In one direction, distance = |Δx|. A speedometer shows speed, not acceleration; what is felt in a lift is not
  a meter of acceleration.
- Praised: area signed from its first appearance (+4 m and −4 m, displacement 0, distance 8 m); all four pairs of signs of
  v and a taught one by one; equal changes of velocity over unequal times (why we divide by time); the x–t graph seen
  with its axis turned round.
- Missing in all three: an unfamiliar graph for the learner to read alone. End a graph heading with one fresh prediction
  (in the manner of the book's exercise 2.18).
- BIE's own checks caught none of these. The science is still checked by two AI readers and Navin.

## 2026-12-27 · Physics Chapter 2: the science check of the four passed scripts (Astra; each point checked by Claude; jobs ph22-a to c)

- Of about 1,140 claims, eleven sentences were changed, one line for one line. Every number check had passed: the faults
  were in words. So after a heading is written, read each of its lines once for these:
  - A size or a signed value: once up is plus, a falling ball's velocity is −20 m/s and goes down to −49; 20 m/s and
    "badhti hai" are its speed. A line can contradict an earlier line of the same script (k19 said it right, k20 not).
  - What the picture really holds: a time table has places at a few times, so only averages between them come from it.
  - An average and an instant: a changing velocity is not "never" its average; at some moment it equals it.
  - "Near a moment it cannot turn" holds only where the thing is moving; round the turn itself every interval has the turn.
  - A rule of thumb with its exception: three of the five quantities can give two answers; the question picks one.
  - One instant is not a stretch (again, though 25 December's note says it): "zero ho aur zero hi rahe".
  - A hidden condition: 10 m in the first second needs "barabar badhte hue".
  - A unit is not its base: g is in m/s², never "metre mein".
  - The learner's own sum must agree: 2.3 squared is 5.3; say 2.27 when the square is to be 5.2.
- Not every point of a reviewer is taken: of nine lines called wrong one was right in its place (24 hours, with 23 h 56 min
  explained two lines before), and most of 117 "imprecise" lines asked for a caution a class does not need.

## 2026-12-27 · Physics Chapter 2: the four scripts in Navin's Hinglish (NIYAM S-21; jobs ph25-a to e, 305 lines, words only)

- Saying a line in plain English first found faults no check had: one Hindi word had two senses inside one heading.
  - "ghoomna" was turning on an axis and also going round the Sun, so the test for a point object ("sawaal ghoomne ka toh
    nahi") denied its own answer two lines later: "rotation ka".
  - "palatna" was a direction reversing and also a body tumbling: "direction reverse karna", and "ulat jaana".
  - "khadi" was a stopped train and also a vertical line: "ruki", and "vertical".
- A word swap can change the claim: "doori" is not always "distance". Where the signed area is meant, say displacement; "distance is
  the area" holds only while the thing does not turn back. Check each swapped word against the heading's own distance and
  displacement lines.
- More words that mislead: "do-munha teer" (two-faced) -> "dono taraf nok wala teer"; "par tikti hai" (depends) beside "par tiki
  rehti" (stays) -> "par depend karti hai"; "chaal" (a trick, a motion) -> "trick" or "motion"; "aaram se girti" -> "chhodi
  gayi"; "tedhi" for a steeper curve -> "steep"; "chotti" is heard as "chhoti" -> "highest point".
- "maan" hides in three places a sweep of the lines misses: "constant maan ke barabar", "g ka wahi maan lo", and the facts.
- "X ki jagah Y" (instead of) is not a position; "jagah" stays before "position" is taught, and in the story.
- Open an English word once, where it first comes ("vertical axis par, yaani neeche se upar jaane wali line par"); time, line, point,
  speed, rate, ratio and direction are known to this learner and are not opened.
- A listed line stays partly Hindi when the next line, which may not change, leans on its words.

## 2026-12-31 · Heading 11.7.2 (the benchmark), one line mended on Navin's yes ("Haan karwa do"; job bi7-h)

- "Dhyan do, yeh teen carbon wahi hain jo teen CO₂ lekar aaye the" was wrong in one word. The sum was right (three in, three
  out), the claim was not: each CO₂ joins a RuBP of its own and ends in a 3-PGA of its own, so the triose phosphate that leaves
  holds at the most one of the three. Now: "ginti barabar hai: teen CO₂ teen carbon lekar aaye the, aur bahar bhi teen hi
  carbon nikle". Every other line of the chapter stayed word for word.
- In any count of atoms, electrons or molecules (a cycle, a balanced equation): "utne hi" (as many), never "wahi" (the same
  ones), unless they really are the same: an isomer's atoms are ("atom wahi rehte hain" is right). It was found when a film was
  to show the line. Ask of a count line: could I colour these and follow them?

## 2026-12-31 · Heading 11.6.3, point k6, one line corrected as Navin decided on 17 December (job bi7-i)

- "Do paani ke molecule tootte hain, toh chaar H⁺ ek saath lumen mein aa jaate hain" was wrong in "ek saath": PS II splits two
  waters over a round of steps, one electron at a time, and lets the four H⁺ go on different steps. Now: "... toh kul chaar H⁺
  lumen mein aate hain. Par yeh chaaron ek saath nahi aate; yeh paani ke tootne ke alag-alag kadamon par nikalte hain."
- A count is safe, a timing word is not: "ek saath", "ek-ek karke" and "turant" each say how the thing happens. "Ek-ek karke"
  would have been a new error here (one step lets two go). Check each timing word against the mechanism, not only the numbers.

## 2026-12-31 · Heading 11.6, point k5, the line on "greater redox potential" (job bi8-a, Navin's ask of 31 December)

- Navin: "Greater redox potential ki scientific wording film aur notes dono mein dobara verify karke sudharo." The line was
  true but said only half: "greater = upar on this scale = zyada negative". A Class 11 learner meets the same words in
  Chemistry (Redox Reactions), where greater means more positive, a stronger pull on the electron. Left out, the learner
  takes the figure's meaning into Chemistry.
- Now, after the exam words kept word for word: "Yahan greater ka matlab hai is scale par upar hona, yaani zyada negative."
  / "Par Chemistry mein greater redox potential ka matlab ulta hai: zyada positive, yaani electron par zyada mazboot pakad.
  Toh sign se pakka karo: is acceptor ka redox potential zyada negative hai." The next line (more energy, easily given on)
  was left to say the result, so it is not said twice. Fact f21 and the screen's small note carry both meanings, each with
  its place.
- When a word means one thing on a figure and another in a sister subject, give both meanings, each with its place, and a
  sign or number to tell them apart. Do not call the book wrong and do not warn. "Bada number nahi" alone was not enough:
  the learner needs the second meaning by name.
- The point's `outside_book` still says the E° wording is "sirf yahan record mein". The job kept every other field word
  for word, so it stayed; it can be updated when the record is next opened.
