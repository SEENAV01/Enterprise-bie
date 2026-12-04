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

