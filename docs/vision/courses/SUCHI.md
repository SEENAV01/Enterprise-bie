# The courses Navin gave, and their state (10 December 2026)

Navin sent these on 9 December 2026: Gemini's lists, which he forwarded as three attachments. They were:
- four groups of NPTEL NOC courses;
- eight NPTEL Special Series (ACM schools);
- a four-week checklist of chosen lectures.

On 10 December he added "Applied Accelerated Artificial Intelligence". He also said (07:29): "Nptel courses mein sirf visual
communication design for digital media hi nhi hai aur bhi kayi courses hain jo maine btaye the".

Roadmap: Raasta 2c. Claude reads them for BIE (NIYAM TG-7: the technical how is Claude's). Each lecture's insight becomes code
(a rule, a check or a tool) with a measured before and after, logged in `docs/roadmap/SEEKH_LOG.md`.

**Why Navin gave them (10 December 2026, 09:02, his words):** "mujhe padhne mein bahut time lag jaaega jisse jo advanced
cheejen tum kar rahe ho wo mai samjh aur samjha sakun sath hi inse bie ke liye kya karna chahiye is knowledge ke base par jo
tumhari superintelligence hai jo in courses se bhi aage jaati hai in courses ki onowledge par jo advanced knowledge hai
technology hai research papers hai tum kuchh invent kar pao experiment kar paao hmare raaste mein aani wali dikkate solve
karne ke liye maksad ke bottle necks dur karne ke liye aur broder principles hai courses ko behetar karne ke liye jaise
visual communication wala course hua stem pedagogy wala hua inse bhi ek kadam aage badhne current tech practices aur achhi
chijen jo ho rahi hai jo tumhe pata hai ki yeh achha rahega bie ke liye kar paao". So:
- the courses are a map, not the limit: Claude goes beyond them (research, current practice) to solve the bottlenecks on the
  way to the maksad, by experiments measured before and after;
- what Claude does is explained to Navin simply, with a small picture, so that he understands it and can explain it;
- transcripts are not waited for: Claude knows these subjects and more. The first such experiment is eyes v5 (SAM cuts
  where the grow is ragged; Computer Vision, segmentation), job k14's fixes, in `SEEKH_LOG.md`.

**Check before study.** Gemini's lecture numbers are checked against NPTEL's own course page first. For 106106238 they did not
match: its syllabus has no ONNX, TensorRT, LoRA or "spatial and temporal rules" lectures, and no "Lec 48–49". Its week 11 is
smart-city video analytics with DeepStream.

State (10 December 2026): the checklist's four lecture lists checked on NPTEL; first experiment from them in BIE: eyes v5.

## Where the courses stand (18 December 2026; reconciled at Navin's request, nothing reduced)

The four checklist courses are a first subset, not the programme. Every course below stays a commitment: read deeply,
asked Application, Innovation and Invention, and turned into measured code. The saancha-kit waits until 2c and 2d are
complete (ROADMAP).

- **Studied and used (the checklist's four).** All four lecture lists were checked on NPTEL's own pages.
  - Visual Communication Design: the word-contrast check (a word under 3:1 stops a film) is IMPLEMENTED and measured.
    A saliency map was tried and not made a check.
  - Deep Learning for Computer Vision: eyes v5 (SAM cuts) is IMPLEMENTED and was used on jobs k16 and k17. A small CLIP
    test scored 62 % against 15 % chance; it is not adopted, kept as evidence.
  - Geometric Algorithms: one placement engine for words, names and arrows is IMPLEMENTED.
  - Computer Graphics: only a demonstration so far (the PS II model from PDB 3WU2, Claude's demo).
  - None of the four is finished; each still has its own list in the register's "Course directions".
- **Touched through work, not yet studied as a course.**
  - Software Testing: mutation testing (R2) and the held-out batches.
  - AI Knowledge Representation and Reasoning: claims kept as data (`bie/brain/gyaan.py`), judged supported,
    contradicted or unverified.
  - Introduction to Information Retrieval: the almaari's index.
  - These count as related work, not as the course studied.
- **Not yet studied.**
  - Group A: Generative AI for CV, CV (IIT Kharagpur), Modern CV, and the backups.
  - Group B: Learner-Centric E-learning in STEM, and Interactive Games.
  - Group C: Compiler Design, and AI Search Methods.
  - Group D: LLMs, Generative AI and its mathematics, Reinforcement Learning, Graph Theory, the game theories, Systems for
    ML, Scalable Data Science, and Applied Accelerated AI.
  - All eight Special Series schools.
- **Deferred to their stage, still committed.**
  - Applied Accelerated AI, Systems for ML, Scalable Data Science and High Performance Computing: the factory (part 5).
  - Reinforcement Learning and Algorithmic Aspects of ML: a learning checker, later.
  - Game theory and Network Science: economics and policy content.
  - Shape Modelling: drawn science pictures.

**When a course counts as complete (Navin, 18 December 2026, his card and 18:31; ROADMAP).** A course is complete for 2c
when four things hold:
- (a) its lecture list is checked on NPTEL, and it is read deeply;
- (b) its Application, Innovation and Invention questions are answered in the research register;
- (c) every opportunity that can be tested today has at least one measured experiment, successful or failed;
- (d) every other opportunity is parked with its reason and its activation trigger.

Every successful, sufficiently verified experiment that can improve BIE today with approved resources is integrated into
BIE with tests and measured evidence; a demonstration or a note is not the end. Research beyond the courses goes on. 2c is
complete when every course meets (a) to (d); the saancha-kit then starts with 2d, and parked implementation does not hold
it back.

## First: the four-week checklist (they touch today's film faults)

| Course | ID | Lectures chosen | For BIE | State |
| --- | --- | --- | --- | --- |
| Visual Communication Design for Digital Media | 124107002 | elements and principles of design, typography, semiotics, visual perception, design methodology (animation), case studies (10 of 20) | hierarchy on the screen, words against pictures, figure and ground | lecture list checked: 20 lectures (English transcripts listed "to be verified") |
| Deep Learning for Computer Vision | 106106224 | image representation, filtering, edges and blobs, scale space, segmentation, detection, faces, vision and language (11 of 79) | BIE's eyes (areas, outlines, faces, finding a named thing) | lecture list checked: 79 lectures in 12 weeks (the course's own book, dl4cv-nptel.github.io); first use: eyes v5 |
| Computer Graphics | 106103224 | boundary representation, splines, transformations, viewing and window-to-viewport, clipping, hidden surfaces, animation (11 of 46) | outlines, curved paths, the camera and the frame edge, overlap order, motion | lecture list checked: 32 lectures, not 46, and no animation lecture |
| ACM Summer School on Geometric Algorithms | 128106010 | plane sweep, triangulation, point location, smallest enclosing disc, Voronoi and Delaunay, KD trees, visibility and motion planning, packing (8) | places as areas, things inside a space, labels without overlap, roads that keep off walls | lecture list checked: 38 lectures |

## Group A · BIE's eyes and pictures

| Course | ID | For BIE |
| --- | --- | --- |
| Deep Learning for Computer Vision | 106106224 | (above) |
| Generative AI for Computer Vision | 106103001 | layout-guided pictures, open detectors, frame checks by a vision model |
| Computer Vision (IIT Kharagpur) | 106105216 | camera geometry, feature matching, colour |
| Modern Computer Vision (IIT Madras) | 108106189 | classical and deep vision together, depth from a picture |
| Backups: Digital Image Processing; CV and Image Processing | 117105135; 108103174 | basics, only if needed |

## Group B · Showing and teaching

| Course | ID | For BIE |
| --- | --- | --- |
| Computer Graphics | 106103224 | (above) |
| Visual Communication Design for Digital Media | 124107002 | (above) |
| Designing Learner-Centric E-learning in STEM Disciplines | 127101013 | misconceptions, learner-centred visual design: the script and the chhaya |
| Making Learning Engaging Through Interactive Games | 127106533 | the game (part 4 of the path) |

## Group C · The almaari, the exam bank, the compiler

| Course | ID | For BIE |
| --- | --- | --- |
| Introduction to Information Retrieval | 106106852 | the almaari's index and search across Hindi, English and Hinglish |
| Software Testing | 106101163 | the imtihaan and the fixtures: kinds of faults turned into tests |
| Compiler Design (first lectures: parsing, IR, checks) | 106105190 or 106108113 | the chhaya → film form compiler |
| AI: Search Methods for Problem Solving | 106106226 | roads, planning, game logic |

## Group D · The future brain, knowledge, scale

| Course | ID | For BIE |
| --- | --- | --- |
| Introduction to Large Language Models | 106102576 | BIE's own model later; text to knowledge graph |
| Fundamentals of Generative AI and LLMs; Mathematical Foundations of Generative AI | 106108002; 106108004 | generative systems |
| AI: Knowledge Representation and Reasoning | 106106140 | the claims store, hidden links across books (2d ii, R7) |
| Reinforcement Learning | 106106143 | a checker that learns from rewards, later |
| Graph Theory | 111106102 | matching structures across subjects |
| Game Theory and Mechanism Design; Algorithmic Game Theory | 106101237; 106105237 | economics and policy content |
| Computer System Optimizations for ML; Scalable Data Science | 106108003; 106105186 | many books at speed (part 5 of the path) |
| Applied Accelerated Artificial Intelligence | 106106238 | the factory: containers, GPUs, faster running (part 5) |

## NPTEL Special Series (ACM schools)

| School | ID | For BIE |
| --- | --- | --- |
| Geometric Algorithms and their Applications | 128106010 | (above) |
| Shape Modelling | 128106020 | curves and surfaces for drawn science pictures |
| Compiler Design and Construction; Compilers and PL | 128106018 | the film form compiler |
| Algorithmic and Theoretical Aspects of ML | 128106011 | learning theory, later |
| Recent Trends in AI and ML (Dec 2023) | (ID to find) | an overview |
| Algorithmic Game Theory; Network Science | 128106007; 128108020 | economics and policy content |
| Design, Implementation and Verification of Computer Systems | (ID to find) | invariants that never break |
| High Performance Computing; Algorithms for Data Science | 128106014; 128108017 | many books at speed |
