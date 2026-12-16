# Sab kuchh: every finding of the 62 khakas, and where it goes (10 December 2026)

Navin, 10 December 2026, 07:29: "kuchh miss mat karna kitabon wale kaam mein ... jo tum nikal sakte the is books padhke
analyse karne wale kaam se nikal chuke hoge kuchh kaam ka chhuta nhi hoga". [TAIYAARI.md](TAIYAARI.md) used one part of the
khakas: which film ideas the film line can show. This file takes every other part and gives each one a place in the
roadmap. Claude's analysis, not BIE output. The counts are by code from the khaka files; the grouping was read by Claude.

## What the khakas hold

| Part of each khaka | Items | Where it was used before today | Where it goes now |
| --- | ---: | --- | --- |
| Golden-film ideas ("Section by section") | 1,187 | TAIYAARI: each idea labelled Y / P / N / G | Raasta 2a (bridge) and 2b (engines), in TAIYAARI's order |
| Predicted faults and their checks | 600 | nowhere | **2d (ii)**: 18 kinds of check, below |
| Tools and BIE status | 321 | partly, as TAIYAARI's gaps | about 180 are TAIYAARI's engines (2a/2b); 91 are checks and registers (2d ii); 45 are libraries and data sources (2d iii) |
| Reading findings | 290 | nowhere as code | **2d (i)**: reading guards, below |
| New line kinds and families | 936 | the families list in `naye-vishay` | **2d (iv)**: each subject's kinds into the chhaya's questions before its first chapter |
| Ideas this chapter gave | 258 | nowhere | grouped below; each group has a place |
| Book-error register ([JAANCH.md](JAANCH.md)) | 307 claims (84 real errors) | the script review of Chapter 11 (S-13, S-14) | **2d (ii)**: the misprint list each chapter's writer gets |

Also from the reading, in `naye-vishay` (the project doc):
- seven more families (13 Ank aur sateekta, 14 Tark aur seema, 15 Kan-drishya, 16 Itihaas aur kahani, 17 Sookshm duniya, 18 Kaimra
  aur drishti, 19 Khud karke dekho) and three renames;
- cross-cutting needs: formula speech in Hinglish, typography as content (italic binomials, nuclide notation), one ploidy colour
  convention, a book-wide colour key, scale bars, a sensitive-content rule;
- one set of simulators across the sciences (PDE, particles, feedback circuits, Nernst and Goldman, counter-current, sarcomere);
- a kit per subject for its promises (conservation, sign convention, SI units; atoms and charge, oxidation sums; boundary, direction,
  scale) and a misconception kit per subject.

## 2d (i) · Reading guards: what the book's text layer loses (290 findings)

| What is lost | Findings | BIE today |
| --- | ---: | --- |
| Chemistry notation (charges, ⇌, nuclide notation, ion formulas) | 37 | part read (10 Dec: ⇌ drawn as two half-arrows, #379; the liquid's (l) and "-ol" printed as digits, 14 glyphs, #386; 11 Dec: nuclides in order, ³⁵₁₇Cl, 77 on the 94 files, #395; a small charge judged against the glyphs beside it, "ClO₄⁻", and every page's equations checked for balance, PR `books-notation`); charges the text layer never had missing |
| Symbol-font Greek and broken font maps (µ→m, θ→q, a Bookman subset losing letters and the digit 4) | 36 | read (10 Dec: 19,014 hidden glyphs in 21 chapters, Physics 7 alone 17,980; numbered glyphs of fonts with no text map, 73,098, Chemistry 8 whole, #386) |
| Two-column pages and reading order (worked problems scrambled, equation sides flipped) | 29 | read (11 Dec: the page in bands around a column divide found by a sweep; side columns, chapter titles, drop capitals; the 19 checked findings right, 12 before; PR `books-layout`); equation sides flipped: part 3 |
| Figure labels and captions | 27 | read where printed on the picture (11 Dec: OCR of each figure region, words the text layer lacks kept as the figure's words; PR `books-pictures`); a map's place names missing |
| Tables missing or scrambled | 25 | ruled tables read (11 Dec: cell by cell from their rules, records split, whole words to cells; the 9 checked tables right, 1 before; PR `books-layout`); tables printed as pictures: part 2; a grid of figures without rules read by the white bands its rows share (15 Dec, PR `books-river-tables`: Chemistry 5's Table 5.3(a)); a word the printer cut at a line's end mended (15 Dec, PR `books-printers-cuts`) |
| Equations printed as images | 17 | missing (11 Dec: tables printed as pictures read by OCR, PR `books-pictures`; equations need a mathematics reader: part 3) |
| Minus signs, superscripts, subscripts, exponents | 17 | read where printed small beside a column set higher (11 Dec: 206 lines, "4.700 × 10⁻³ km", "m s⁻²"; PR `books-notation`); letter subscripts read (15 Dec: Bohr's nᵢ and n_f, PR `books-bohr-subscripts`; a component's Aₓ, A_y, F_z and a vector's A₁, A₂, and a fraction whose lower half sits in the equation's line, tanθ = A_y/Aₓ, PR `books-marks`) |
| Degree signs read as zeros, √ and ½ lost | 14 | degrees read (10 Dec: 70 small raised o and 0 in Physics, Geography and Chemistry 1); √ and ½ read from their drawing (11 Dec: 110 roots, 647 fractions, "K = ½ mv²", "√(2gh)"; PR `books-notation`); a root drawn as separate strokes read (16 Dec, PR `books-bold`: Physics 6's √2 sin(ωt + π/4), Physics 5's √(2K_f/m); a root over a whole fraction, √(T/µ), still left as printed) |
| Whole pages with no text (OCR needed) | 8 | read (10 Dec: the outlined pages of Physics 7 and Chemistry 8 through the hidden-glyph guards, #386); full-page pictures' words through OCR (11 Dec, PR `books-pictures`) |
| Formatting that carries meaning (italic binomials, bold, underlines) | 6 | underlines read (15 Dec, PR `books-marks`: a line under each underlined glyph, NaH₂P̲O₄, 0̲.0̲0̲, and an underlined plus as ±); italic binomials set by the name register (`bie/brain/jeev.py`); bold read (16 Dec, PR `books-bold`: the words printed in bold inside the text kept as the page's key terms, 1,442 in 60 chapters, `bie/brain/kitab_bold.json.gz`; the writer's self-check lists each heading's and where the script says them) |
| Other (margin lines dropped, label runs, overprints, dingbats) | 73 | bullet fonts' signs read (15 Dec, PR `books-marks`: Wingdings' ● for "l", ▶ for "u", → for "g", ⦵ for "y"); the rest missing |

Two chapters could not be read at all (Physics keph106 and keph207: one zero-width glyph each stopped the whole chapter); both read since 10 December.

Chapter 11 was read and fixed by hand during its script work. The other subjects need these guards before their first chapter
(Physics 7 alone has 8 of 18 pages as outlines).

## 2d (ii) · Checks and registers: the 600 predicted faults, in 18 kinds

| Kind of check | Faults | Bio | Chem | Phy | Geo | BIE today |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| R5 fact register (sourced facts, species-verified pictures) | 81 | 24 | 8 | 14 | 35 | fact register `bie/brain/tathya.py` (11 Dec, PR `books-checks`): 22 facts with source; references to cut or renumbered items by code (`bie/brain/mel.py`); species-verified pictures missing (part 5); 16 Dec: the khakas' faults that need the meaning read, as sourced entries (a Koeppen map the chapter no longer prints, perihelion tides, the Bay of Fundy's range, diamond's specific heat as "Carbon", the heat budget's "terrestrial radiation", two answers to one MCQ, "some lower plants") |
| R6 names, terms, taxonomy (binomials in italics, IUPAC, synonyms) | 67 | 25 | 8 | 7 | 27 | name register `bie/brain/naam.py` (10 Dec): misprints, renamed places, synonyms, confused terms; 11 Dec: 90 text-layer misprints found by code; 11 Dec: scientific names against the GBIF Backbone (`bie/brain/jeev.py`, 95 names: old names, wrong case, the names to set in italics); 16 Dec: "break" for the monsoon's burst, the retreating and north-east monsoons, a vibrational mode's two squared terms; the Biology books' explicit "X belongs to Y" claims, 6, all right (16 Dec); chemical names through OPSIN, the open IUPAC parser (16 Dec, PR `books-rasayan`, `bie/brain/rasayan.py`: 270 of the books' 278 names read; Chemistry's "cholorethane", "2,5-Dimethyhexane", "Ethyene" and "methene" found with the names one letter away); "X belongs to Y" and the gazetteer still missing |
| R2 numbers, units, dimensions (number engine, answer keys) | 67 | 8 | 16 | 29 | 14 | number engine `bie/brain/ank.py` (10 Dec): units, constants, book rounding, conversions, dimensions; answer keys: the Physics answers (keph2an) are read, but checking them needs each exercise solved, so they wait for the solvers of 2b (16 Dec) |
| R14 film rules (colour conventions, sizes, views, no wrong-species picture) | 52 | 19 | 10 | 10 | 13 | some in the film rules; the book's colour key (`bie/brain/rang_kunji.py`, 10 Dec: from the golden film's look line, prompts fixed by code before drawing, the chhaya's kosh reported) |
| R1 reading-layer checks (tables, labels) | 40 | 10 | 11 | 13 | 6 | read (11 Dec, parts 1 to 3: layout, ruled tables, words in pictures, roots, fractions, charges, the balance check); 11 Dec: text printed sideways read along its own baseline (PR `books-sideways`); underlines read (15 Dec, PR `books-marks`) |
| R10 model and its limits ("all", "always", model said as world fact) | 40 | 19 | 0 | 9 | 12 | qualifier register in `tathya` (11 Dec): 10 entries |
| R13 truth from computation (simulation, laws, one data table drives the picture) | 36 | 6 | 10 | 14 | 6 | partly (RDKit molecules, counting rule) |
| R7 claims store (the book against itself across chapters and subjects) | 26 | 7 | 5 | 4 | 10 | claims in `tathya` (11 Dec): 8 entries, each with where the other side is taught |
| R8 inside one chapter (Summary against body, orphans of the 2023 cuts) | 25 | 15 | 1 | 4 | 5 | by code in `mel` (11 Dec): the Summary's words the body never uses, references to items the chapter never prints |
| R4 dated facts and attribution ("then and now") | 24 | 9 | 2 | 1 | 12 | dated-facts register `bie/brain/taaza.py` (10 Dec): 15 entries with source and date, 13 of the predicted found in the books' own words; renamed places in `naam.py`; 16 Dec: India's coastline, measured again by the Survey of India (11,098.81 km, 2024) where kegy101 prints 7,517 km |
| R9 coverage and syllabus gaps (exercises asking what is not taught) | 20 | 8 | 0 | 6 | 6 | by code in `mel` (11 Dec): the exercises' technical words the body never uses (about half real) |
| R3 ledgers that balance (atoms, charge, energy, water, NADH totals) | 18 | 1 | 10 | 1 | 6 | ledger engine `bie/brain/hisaab.py` (10 Dec): atoms, charge, carriers, carbons; energy totals: the books print 2 totals with their parts (kegy208's heat budget, 34 = 6 + 9 + 19 and 48 = 14 + 34), both balance (16 Dec); an engine waits until a book or film shows another |
| R18 misprint and misconception lists for the writer | 15 | 0 | 3 | 5 | 7 | joined (11 Dec): misconceptions in `tathya` (7; 16 Dec: a photon's "mass", the "normal reaction"); every register's findings in the chapter's own text reach the writer per heading (`kitab_jaanch.by_code`, jaanch.json for any chapter) |
| R12 history and timeline claims | 10 | 1 | 1 | 3 | 5 | history in `tathya` (11 Dec): 11 entries with source |
| R16 sensitive language and pictures | 9 | 2 | 0 | 1 | 6 | sensitive words in `tathya` (11 Dec): 4, with the respectful word; pictures missing |
| R11 logic and causation (a trigger for every arrow, definitions) | 7 | 2 | 0 | 2 | 3 | one entry in `tathya` (11 Dec); arrows' triggers belong to the film |
| R15 library gates (living things, licensed micrographs, PDB) | 4 | 1 | 0 | 1 | 2 | licence check exists; libraries missing |
| R17 Navin's policy decisions (exam word against science) | 2 | 2 | 0 | 0 | 0 | settled: NIYAM S-14 |
| Other (kits for traits and counts, state symbols, safety, data checks) | 57 | 9 | 12 | 19 | 17 | missing |

Most checks are cheap code once their register exists, and each register serves every subject. Built in this order: the
number engine and the constants table (R2, R3), the fact, term and dated-facts registers (R5, R6, R4), the claims store (R7),
the chapter-consistency and coverage checks (R8, R9), then the rest. The script writer and the chhaya get each chapter's lists
(misprints, misconceptions, qualifiers) before they write.

## 2d (iii) · Libraries and data sources (45 tools)

A living-things library (organism kit with parts and sizes, a microbe wing, species-verified licensed images), PDB structures,
a taxonomy backbone (GBIF, COL), a gazetteer, official statistics, drainage data, reanalysis winds (ERA5), plate boundaries
(PB2002), PREM, spectral data. Each needs its licence recorded (11 December 2026, Navin's card, `licence_policy.json` 2026-12-11.1: the GBIF Backbone allowed as CC BY 4.0; PB2002 and PREM allowed with their citations; the IUCN Red List API refused for a paid course, statuses said by hand with IUCN cited; winds from the NOAA reanalysis, not Copernicus ERA5). Two needed Navin's decision: data behind a token or licence terms
(the IUCN Red List API, Conservation International's hotspot layer), and India's boundary source (pending since 4 November). 16 December: OPSIN (MIT) added for the chemistry books' names (R6). The rest serve the films' pictures and worlds (half B: the living-things library, PDB, the gazetteer, ERA5, PB2002), each added with its licence recorded when the film that needs it is built.

## 2d (iv) · Line kinds per subject (936 items)

The chhaya's questions (sawaal-suchi) were built on biology. Each subject brings kinds the chhaya does not ask yet. The
families named most often:
- Asli niyam se chalti cheezein (34);
- Hisaab-kitaab wale chakra (17);
- Andaaza lagao (15);
- Samaanta (14);
- Vargikaran aur pehchaan (13);
- Sharir ke andar (13);
- Jagah ki soch (11);
- Itihaas ka dawa (10);
- Kan-drishya (9);
- Ank aur sateekta (8);
- many single kinds ("who proved what", "absorb against act", "proton bookkeeping", "the narrowest pipe").

Before a subject's first chapter, its kinds go into the chhaya's questions and the film code, tested on that chapter's golden
heading (NIYAM S-5: one golden heading per subject).

## The ideas (258)

| Group | Ideas | Where |
| --- | ---: | --- |
| A register or a check | 91 | 2d (ii) |
| One shared block across chapters or subjects (one redox ladder for photosynthesis, respiration and redox; one ledger engine) | 38 | 2b engines, built once |
| A data source or licence | 19 | 2d (iii) |
| Teaching: a story, a misconception, an analogy | 22 | the chhaya's questions and the writer's lists (2d iv, 2d ii R18) |
| Something the learner does (a slider, a choice) | 17 | the game (part 4 of the path) |
| A way of showing | 16 | 2a/2b, with TAIYAARI |
| Other | 55 | read one by one when their chapter comes; none is dropped |

## When each part is needed

- **Raasta 1b, Chapter 11:** its reading, misprints and science were fixed by hand in the script rounds (jobs fx1–fx11). Its
  graph headings need the bridge (2a, built).
- **Raasta 1c, more biology chapters:** first biology's share of 2d: names and taxonomy (R6), sourced facts and species-verified
  pictures (R5, R15), Summary against body (R8), qualifiers (R10), colour conventions (R14).
- **Milan, each other subject:** that subject's reading guards (2d i), its checks (2d ii), its data sources (2d iii) and its
  kinds (2d iv), before its first chapter.
