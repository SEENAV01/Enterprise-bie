# h12-6d · AMPHIBOLIC PATHWAY · step 1: where the chhaya is wrong

Every other line is planned in the chhaya and is left as it is. Two faults, both of science, both fixed in `fixes.json`.

## 1. Lines 15, 25, 26, 27: acetyl CoA goes in and out of the plastid

- **What the chhaya does:** line 15 and line 27 send acetyl CoA from the cytoplasm into the plastid
  ("cytoplasm (glycolysis) → plastid (kaarkhana)"). Line 26 sends it out of the plastid towards the mitochondrion and
  back again ("acetyl CoA → mitochondrion (Krebs' cycle) ki or → mud kar plastid (kaarkhana)"; dekhna "acetyl CoA mud
  kar plastid ki or jaaye").
- **Why it is wrong:** a seed makes its fatty acids inside the plastid, from acetyl CoA that is also made inside the
  plastid. Pyruvic acid comes in from the cytoplasm, and the plastid's own pyruvate dehydrogenase turns it into acetyl
  CoA (line 25's route already sends the pyruvic acid into the plastid). Acetyl CoA does not cross the plastid's
  envelope. So it never comes in from the cytoplasm, and it never leaves the plastid and comes back. The film would
  draw a route through the cell that does not exist. The script's own words are right: "Krebs' cycle mein nahi jaata"
  is the road it does not take.
- **The fix:** the acetyl CoA has its own place inside the plastid, on its right side ("Acetyl CoA" in the koshika
  picture), and stays inside the plastid:
  - Line 25 ends there ("cytoplasm (glycolysis) → Acetyl CoA"): the pyruvic acid comes in and is changed into acetyl
    CoA and CO₂ inside the plastid.
  - Line 15, 26 and 27 start there ("Acetyl CoA → plastid (kaarkhana)"): the acetyl CoA moves to the fatty-acid
    factory in the same plastid.
  - Line 26 crosses out (✕) the road towards Krebs' cycle in the mitochondrion. The acetyl CoA does not go along that
    road.
  - Line 28 (plastid → oil drops) stays as the chhaya has it.
- **For BIE's writer:** when a world shows organelles, a molecule's road must stay inside the compartment where it is
  made, unless the molecule really crosses the membrane.

## 2. Line 12: the search leaves out Krebs' cycle

- **What the chhaya does:** the magnifier searches only the PGAL, pyruvic acid and acetyl CoA stations "jahan fat aur
  protein chadhe the".
- **Why it is wrong:** NCERT 12.6 says amino acids enter "at some stage within the Krebs' cycle or even as pyruvate or
  acetyl CoA". Most of them get on at Krebs' cycle stations; the chhaya's own vastu says glutamic acid becomes
  α-ketoglutaric acid. A search for "where protein got on" that skips Krebs' cycle teaches an incomplete answer.
- **The fix:** Krebs' cycle is added to the line's things, and the magnifier also goes round the gol chakkar.

## Pictures (for the review)

There are 6 pictures, one for each shot without `same_as`. None of the worlds has people, so there are no grids,
`states` or `depth`.

| Picture | Shot | World | Way |
|---|---|---|---|
| bhandaar | S1 | Teen bhandaar | structural cutaway in a cell: an oil drop, a starch grain and a protein body at the top, the road down the middle |
| kitaab | S2 | Purani kitaab | real photograph: an old open book with an ink drawing of the pathway (no writing), a rubber stamp beside it |
| koshika | S3 | Pakte beej ki koshika | structural cutaway of one cell of a ripening mustard embryo: the seed coat at the top, the plastid on the left, the mitochondrion on the right, oil drops at the bottom |
| rail | S4 | Railway line | Tareeka 4: a 3D cutaway of a model railway (its prompt avoids the words museum, diorama and toy, because "Carbon atom" is in it) |
| fat-paas | S7 | Fat molecule paas se | structural close-up at the size of molecules: the edge of an oil drop, open space for BIE's fatty acid, CoA and acetyl CoA |
| seedhi | S9 | Respiration ki seedhi | the pathway built as a matte path in space: a blue glycolysis staircase, a green Krebs' ring, a copper branch going out |

BIE's code draws every molecule (RDKit, from the vastu kosh). So no picture paints loose molecules; each picture
leaves open space at the places of the molecules' names.
