# h12-2a · plan (step 1): where the chhaya is wrong

Eight lines changed in `fixes.json` (world and kriya kept). Each is a science fault, or a showing that BIE's code
would draw wrong from the words as they are.

| Line | What was wrong | Fix |
|---|---|---|
| 1 | The raasta goes through "stomata aur lenticels" as **one** stop. They are two places far apart, so O₂ would pass through the empty middle. Also, BIE moves one thing per line, so the second road "andar → bahar ki hawa" would carry **O₂ out**. In respiration O₂ comes in and CO₂ goes out. | Two roads, both O₂ going in: one through the stoma, one through the lenticel. CO₂ is taken off the line's cheezein. |
| 7 | `mitna` would cut **O₂** out of the photo as a picture part, but O₂ cannot be seen in a photo. Also, a flame goes out when the O₂ in the jar runs **low**, before it is all used up (S-17). | **Lau** (the flame) is the thing that goes out. The jar is already over the match in the picture (a jar coming down would need a second state picture, and `mitna` acts on one thing only). The O₂ grains in the jar thin out. |
| 10 | Splitting the word "GLYCOLYSIS" gives "GLYCO" + "LYSIS", not "GLYCOS". Line 12 joins "GLYCO" and "LYSIS" back together. | 'GLYCO' flies to the glucose (sugar). |
| 11 | "roshni gire aur paani toote" with no PS II shown teaches that light splits water directly (S-17). | Light falls on PS II, and the water splits at PS II's water-splitting site. PS II is added to the cheezein and drawn in the picture. |
| 13 | Asks for "asli photo (licence ke saath)". This job has no licensed photo, and W5 says use made-up faces with the names until Navin or a source he names gives one. | Old-style portraits with made-up faces, and the names under them. |
| 20 | The energy bar (energy patti) is a chart that BIE's code cannot fill or empty. On this line the code would gather **glucose molecules** into the bar and the pyruvic acid (wrong science on screen). | The small part of the energy comes out as an ATP leaving the chain for the ATP place (as line 3 taught: energy caught in ATP). The two pyruvic acids shine, because the big part stays locked in them. |
| 21 | 'PARTIAL' was to fly onto the energy bar, which is no longer drawn. | 'PARTIAL' flies onto the two pyruvic acids, which still hold most of the energy. |
| 27 | The raasta starts at "bahar", which is not a place. The code would drop it, and the ATP would not move. | ATP goes from the ATP place (above the chain) into the first group. |

No fix for line 19. Its second road ("CO₂ aur H₂O tak nahi") is one point, so nothing travels on it. The picture now
gives that end a real place: the wall of a mitochondrion at the right edge of the pathway picture. That is where full
oxidation would finish, and in this film it stays empty. The review should check that the CO₂ and H₂O names sit on
that empty end and that the travelling glucose does not read as glucose reaching the end whole.

## For step 2 (maps), because needs.json was written before these fixes

- **Jalti teeli:** cut the flame as part **"Lau"** (needs.json still says O₂). Add "Lau" to `at`.
- **Photolysis ki yaad:** add **"PS II"** to `at` (the green complex). The water sits at its lumen-side site.
- **Not drawn, on purpose:**
  - "Cell ka naksha", "Jeevon ki kataar" and "Photolysis ki yaad" are **not** in the glycolysis picture, and
    "Glycolysis ek nazar mein" is **not** in the photolysis picture or the pyruvate close-up. These are other worlds'
    names. The code looks them up to pull the camera out of a close-up, and none of these pictures holds the other
    world, so leave them out of the maps.
  - The energy bar ("Energy ki patti", "energy patti ka us bade hisse") is not used after the fixes to lines 20-21.
  - "stomata aur lenticels" is now two places.
- **Kept on purpose, for the zoom-outs:**
  - "Glycolysis ek nazar mein" sits on the open cytoplasm of the cell picture, so the camera comes out of the
    pathway into the cell on line 22.
  - "Cell ka naksha" sits on the plant's young leaves in the row of living things. The cell is drawn as a young plant
    cell, so the camera comes out of it into the plant on line 24.
  - "Molecule" sits on the lower pyruvic acid exit of the pathway, so the camera comes out of the pyruvate close-up
    there.
- **Molecule paas se:** the picture has no enzyme behind. Pyruvic acid losing its H⁺ is an acid giving up a proton
  at the cell's pH; no enzyme does it, so painting one would plant a wrong idea.

## For BIE (Seekh → BIE)

- One mover per line. A line where two things go opposite ways (O₂ in, CO₂ out) cannot be shown.
- A chart such as an energy bar that fills and empties has no tool.
- A raasta that starts at "bahar" is silently dropped.
- needs.json is not written again after fixes.json, so a fix that changes a line's cheezein leaves the maps asking
  for the old parts.
