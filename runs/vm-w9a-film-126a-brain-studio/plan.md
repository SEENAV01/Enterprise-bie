# h12-6a (12.6 Amphibolic pathway, film 1 of 7) · plan, step 1

## Lines the chhaya gets wrong (corrected in fixes.json)

- **Line 3**: the route takes glucose down the ladder *into the ETS* ("Krebs' cycle mein aur phir ETS tak jaaye").
  Science: no carbon of glucose ever reaches the ETS. Its carbons leave as CO₂ at pyruvic acid → acetyl CoA and inside
  the Krebs' cycle; what reaches the ETS is the electrons that NADH and FADH₂ carry. Line 31 of this same script says
  all the carbons leave as CO₂, so a glucose seen arriving in the ETS contradicts it. Fix: the route stops at the
  Krebs' cycle, and the ETS lights up on its word.
- **Line 21**: "starch aur sucrose ab glucose": sucrose does not turn wholly into glucose; it gives one glucose and one
  fructose. The script itself says so on line 23 and builds lines 24-28 on the fructose. Showing sucrose turning into
  glucose beads two lines earlier contradicts it. Fix: line 21 shows starch → glucose going to the path; sucrose's split
  stays on line 23.
- **Line 30**: the same fault as line 3 ("glucose ke carbon ... ETS tak chalein"). Fix: the carbon goes on to the
  Krebs' cycle, and the ETS lights up as the last name.
- **Line 31**: all six CO₂ fly out of the Krebs' cycle. Science (NCERT 12.4): two CO₂ leave as each pyruvic acid
  becomes acetyl CoA (one per pyruvic acid), and four leave in the Krebs' cycle. Fix: two routes, 2 + 4, with the
  count to 6 kept.

## Picture choices the review should know (not chhaya faults)

- Ways: ATP ka hisaab and Teen bhandaar are real photographs. Sarson ka khet, Kolhu and Railway line are Tareeka 4
  museum cutaways (the mustard plant is larger than life with its stem and one pod cut open, so the sugar's road and
  the seeds can be seen; the kolhu's screw wheel is face-on so it can spin). Glycolysis ki seedhi, Bhandaar se glucose
  and Tel wale beej are matte textbook science illustrations (molecules in their true ball-and-stick shapes).
- Invertase is drawn in its true folded protein shape with a cleft holding the sucrose, not as scissors (vastu_kosh:
  "kainchi ki shakal"). Navin, 3 December: "Yeh sab khilone jaise bane aisa kyu". A cutting mark on line 23 is fine;
  the enzyme's shape is not scissors.
- Tel wale beej: only the mustard seed is drawn (one big cut seed and a small heap for scale). Line 11 speaks of the
  mustard seed, and needs.json names only Sarson ke beej and Tel; the peanut and sesame of the world note are left out.
- Railway line: the CO₂ platform touches the Krebs' loop (the script says "aakhir ke stationon"; CO₂ leaves inside the
  cycle and at acetyl CoA, never after the cycle).
- needs.json, Railway line, "thylakoid": there is no thylakoid in this heading. `chhaya_film.py` (the end-of-film
  zoom-out, around line 811) looks it up by default, which is a Chapter 11 leftover for BIE to fix. Not drawn.
  "Glycolysis ki seedhi" is placed on the straight track for that zoom-out.
- zyada/kam (Teen bhandaar, Bhandaar se glucose): this heading has no gradient ("sabse zyada" means used the most).
  The prompts leave clear spaces. Step 2 should map them only if a line needs them, so that no H⁺-style crowd or
  gradient arrow is drawn.
