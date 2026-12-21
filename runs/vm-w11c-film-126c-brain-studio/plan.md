# h12-6c (AMPHIBOLIC PATHWAY), film plan, step 1

7 pictures for 12 shots (S3, S6, S10, S11, S12 come back as same_as). There are no people and no photos, so there is no depth.
The growing seed is one 2x2 time-lapse grid; step 2 plays it with flips (S4 line 5: frame 1; S4 line 6: frames 1→2;
S6 line 8: frames 2→3→4).

## Lines the chhaya gets wrong (fixed in fixes.json)

- **Line 3 (energy ka tarazu).** One gram is on each pan, but the chhaya has the oil pan sink. A balance weighs mass, so
  a sinking pan says "tel bhaari hai", which is false physics and plants a wrong idea (S-17). Fix: both pans stay
  level, because the weight is equal. Above each bowl stands a column of energy sparks, and the oil's column is more than
  twice as tall as the starch's (37 against 17 kJ). This shows weight equal, energy double. For BIE's writer: the world's
  misaal "palde ka jhukna = energy zyada" should become "chingariyon ka khamba = energy". Until then step 2 leaves
  "palde ka jhukna" unmapped, so the analogy pin falls back to "chingariyan = energy".
- **Line 19.** The dekhna says "pyruvic acid par NH₂ ki jagah khaali". That place is not empty: pyruvic acid has C=O
  there (CH₃-CO-COOH). This clashes with line 24 ("uski jagah C=O aaye") and with the pyruvic acid BIE draws from its
  smiles. Fixed.
- **Line 27.** The riders were the kit alanine, glutamic acid and aspartic acid, each still carrying NH₂, so they board
  against line 18 ("pehle amino group chhodna padta hai"). BIE's code also moves one thing per line, so alanine would go
  to all three stations. Fix: the riders are the carbon skeletons (the mapped "sawaari", as drops), one per station. The
  raasta is unchanged, and its brackets name whose skeleton goes where.
- **Line 23.** Acetyl CoA is the line's only kit thing, so code makes acetyl CoA travel both roads, as if the second
  skeleton also entered Krebs' cycle as acetyl CoA. Fix: two drops leave "amino acid ke dhaanche", one to the acetyl CoA
  stop and one to Krebs' cycle. The dekhna is worded so that no molecule's name is followed by a verb of going.

## Faults fixes.json cannot reach (for BIE's writer and code)

- **Line 25.** The hisaab is one change, {glutamic acid, aspartic acid} → {α-KG, OAA}. Code will draw it as one split
  (glutamic acid breaks into α-KG + OAA, with aspartic acid joining from the side), which reads as one reaction of two
  amino acids. It should be a list of two changes, glutamic acid → α-ketoglutaric acid and aspartic acid →
  oxaloacetic acid. Code also shows only the first change of a list; two side-by-side conversions on one line are a
  needed saancha.
- **Line 7.** A tootna line with a hisaab only splits (fat → glycerol + 3 fatty acids). Its raasta (glycerol to PGAL
  station, fatty acids to acetyl CoA station) is never played, so half the line is not shown. Needed: a split whose
  parts then go their raasta.
- **One mover per line** (`journey`): a raasta of several stretches should take the mover of each stretch from its
  bracket. Lines 23 and 27 work around this with drops.

## Picture choices

- **Protease (S8)** is drawn in its true shape: a globular enzyme with a groove, clamped on one bond of the chain. The
  chhaya's "kainchi jaisa" is its job, not its look; scissors in a molecular close-up make a toy ("khilone jaise", 3 Dec).
- The chain's beads repeat alanine mint, glutamic acid magenta and aspartic acid brick red-brown. The blue knob on each
  bead is the residue's nitrogen. Kit molecules are drawn by BIE in the clear middle band, so the painted chain is
  "painted" in maps.
- The railway has no painted train. The line says the train runs (flow), so a still train would contradict it. The
  riders wait on the front platform.

## Where each name sits (for step 2's maps; x, y in percent, read again off the drawn picture)

- **Tel wale beej (tel-beej):**
  - Sarson ka beej: mustard seed coat (14, 50).
  - kam / kam wali taraf: its small lifted lid (20, 39).
  - zyada / zyada wali taraf: its packed droplets (22, 56).
  - Moongphali: peanut, top edge (50, 38).
  - Tel ki boond: a droplet in the peanut's left half (44, 52).
  - Energy ki chingari: the larger droplet (56, 52).
  - Til: sesame (80, 50).
  - Parts that open: Moongphali, Til.
- **Energy ka tarazu (tarazu):**
  - Tarazu: pillar and base (50, 66).
  - Tel ki katori: (30, 55).
  - Starch ki katori: (70, 55).
  - zyada: oil spark column (30, 42).
  - chingariyan: its top (30, 26).
  - Energy ki chingari: a spark in it (32, 34).
  - zyada wali taraf: left pan's outer rim (21, 58).
  - kam: starch column (70, 49).
  - kam wali taraf: right pan's outer rim (79, 58).
  - levels: top of the oil column (≈22), top of the starch column (≈41).
  - palde ka jhukna: leave unmapped.
- **Mitti mein ugta beej (ugta-beej):**
  - Ugta beej: the seed's upper edge (54, 59).
  - Tel ki boond: its oil droplets (47, 65).
  - Energy ki chingari: base of the shoot just above the seed (50, 55).
  - flow: from the seed down the root and up the shoot.
- **Railway line (railway):**
  - railway line: track (36, 44).
  - station: PGAL station's platform (28, 50).
  - Station board: station 2's board (28, 37).
  - board ka naam badalna / station par board ka naam badalna: station 3's board (44, 37) and station 4's board (60, 37).
  - pyruvic acid station (alanine): station 3 (44, 50).
  - α-ketoglutaric acid station (glutamic acid): station 5 at the loop's top (80, 31).
  - oxaloacetic acid station (aspartic acid): station 6 at the loop's bottom (80, 62).
  - Also map PGAL station = station 2 (28, 50), acetyl CoA station = station 4 (60, 50), glucose 6-phosphate station = station 1 (12, 50).
  - battery bharna: battery stand in the loop (80, 46).
  - kaarkhana / utar kar kaarkhana jaana: factory (68, 18).
  - beech ke station par utar kar kaarkhana jaana: footpath (64, 32).
  - aakhri station par utarna / utarna: exit gate (90, 24).
  - chadhna / beech ke station par chadhna: station 3's platform edge (46, 53).
  - platform: front platform (42, 71).
  - sawaari: waiting riders (18, 70).
  - Fat molecule: clear ground (42, 59).
  - Glycerol: (30, 59).
  - Fatty acid: (58, 59).
  - Alanine / Glutamic acid / Aspartic acid: front platform (30, 72), (52, 72), (62, 72).
  - flow: along the track and round the loop.
- **Daal ke daane (daal):**
  - Moong: the heap (26, 46).
  - Chana: the heap (74, 46).
  - Protein: the cut chickpea's inside (72, 64). This is also the dive point into S8.
- **Protein zanjeer paas se (zanjeer):**
  - Protein: chain left of the enzyme (22, 19).
  - zanjeer (upar): chain right part (86, 19).
  - Protease: (50, 18).
  - enzyme: its lower lobe (50, 29).
  - Alanine: mint bead (62, 19).
  - Glutamic acid: magenta bead (69, 19).
  - Aspartic acid: brick bead (76, 19).
  - Amino group (NH₂): the mint bead's knob (62, 13).
  - nitrogen: the magenta bead's knob (69, 13).
  - n: the brick bead's knob (76, 13).
  - DE: (22, 44).
  - alag moti (beech): (40, 44).
  - Pyruvic acid: (62, 42).
  - carbon ka dhaancha (neeche): (40, 58).
  - α-ketoglutaric acid: (62, 58).
  - Oxaloacetic acid: (82, 50).
  - raaste ke station (sabse neeche): middle port (50, 72).
  - Respiration ki seedhi: tube's left part (16, 74).
  - painted: Protein.
  - from: Daal ke daane at the cut chickpea.
- **Respiration ki seedhi (seedhi):**
  - pyruvic acid: yellow plate (50, 46).
  - acetyl CoA: coral plate (50, 54).
  - Krebs' cycle: ring (50, 68).
  - Oxaloacetic acid: ring's upper-left plate (44, 62).
  - α-ketoglutaric acid: ring's lower-right plate (57, 74).
  - bahar (CO₂): pipe end (80, 52).
  - banane ki shaakha (bahar): branch mouth (22, 34).
  - Protein zanjeer: bead coil (16, 70).
  - Alanine: (32, 48).
  - amino acid (seedhi ke bahar): (28, 57).
  - amino acid ke dhaanche: (32, 67).
  - flow: down the channel into the ring, CO₂ out of the pipe.
