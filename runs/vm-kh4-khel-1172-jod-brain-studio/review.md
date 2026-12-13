# Review of kh4 (11.7.2 The Calvin Cycle): BIE's phone and tablet plays

I looked at all 8 sheets, opened `r1_01_gas`, `r1_07_back`, `r1_09_earn`, `r2_11_earn` and `r3_04_redbill_wrong` at full
size, and read both `report.json` files. I fixed 5 faults. After the fixes,
`tools/khel_check.py … --en-only` prints `0 problem(s)`.

## Faults fixed

### 1. A tangle of big molecules hid the stroma, the names and the faces
- **Seen in:** `r1_01_gas`, `r1_04_redbill`, `r1_07_back`, `r1_09_earn`, `r2_01_acceptor`, `r2_05_redbill`,
  `r3_01_where`, `r3_04_redbill`, and the challenge backgrounds `c_01`–`c_11`.
- **What went wrong:** the ATP (9), NADPH (6), ADP and NADP⁺ pools are drawn as full ball-and-stick molecules, each
  about a tenth of the picture wide. Together they made one mass over the left half and the edge of RuBisCO. The ATP and
  NADPH faces and name chips were lost in it, and so was the start of the 3-PGA and triose phosphate pools.
- **Changed in `world-plan.json`:**
  - Removed the ATP, NADPH, ADP and NADP⁺ bead pools, and the ADP and NADP⁺ homes. ATP and NADPH keep their homes,
    faces and name chips, now on clear ground.
  - Re-laid the four pools that are left (CO₂ 3, RuBP 3, 3-PGA 6, triose phosphate 6) with wider discs: RuBP `r` 8,
    3-PGA and triose phosphate `r` 8.5. This lets the 6 large molecules spread out.
- **Changed in `khel.json`:**
  - Counts are now `air_pool` 3, `rubp_pool` 3, `pga_pool` 0, `tp_pool` 0.
  - In reduction, ATP and NADPH come in as labelled pills, "6 ATP" and "6 NADPH" (new things `atp6` and `nadph6`, each
    joined in with the six 3-PGA).
  - After "what comes out of reduction?" is answered, a grey label "6 ADP + 6 NADP⁺" appears where reduction happened.
    It shows what is left over, without 12 more big molecules.
  - In regeneration, a "3 ATP" pill (`atp3`) joins the five triose phosphate.
  - `s_rubp` now ends "…and 3 ATP gave each its second phosphate, leaving 3 ADP." The English changed, so its `hi`
    and `dev` need writing again.
  - The counts are still true, and `khel_check` plays them through every round. The ATP and NADPH numbers are shown on
    the pills and on the bills, so "9 ATP and 6 NADPH on 3 CO₂" still matches what the learner saw.

### 2. The three bills were played without their counts
- **Seen in:** `r1_04_redbill`, `r1_08_genbill`, `r1_10_cobill`, `r2_05_redbill`, `r2_10_genbill`, `r3_04_redbill`.
- **What went wrong:** each bill showed as a plain "Tokri" with a "Make" button. Dropping one ATP and one NADPH
  passed it. The number, which is the point of the question (6 + 6 for six 3-PGA, 3 ATP to rebuild 3 RuBP, 3 + 2 per
  CO₂), was never asked. The "too many" lines could never play.
- **Cause, in BIE's code:** `khel_jod.pool` gives a basket with `need_n` only one way, `("balance",)`. But
  `khel_jod.choose` skips every question that has fewer than two ways. So the balance its own docstring promises is
  never written into `as_by_round`, and the player falls back to the plain basket.
- **Changed in `khel.json`:** `"as": "balance"` on `redbill`, `genbill` and `cobill`. This is the one mechanism BIE's
  code already assigns to a counted basket, and form.md allows `as` where one mechanism is the only fair way to ask.
  I chose no other mechanism.
- **To fix in BIE's code:** `khel_jod.choose` should also write a question whose shape has only one way when that way
  is not the plain one (the balance).

### 3. Round 3 got stuck: "Dikhao" covered the basket's "Make" button
- **Seen in:** `r3_04_redbill_wrong` and `r3_stopped`. The phone report says: "round 3: … Timeout … waiting for
  `.basket .mk`".
- **What went wrong:** in the mirrored round the basket sits on the right. The player's floating hint button is placed
  at the tray's width plus 10 px from the right edge, which lands on the basket's "Make" button, so it could not be
  pressed.
- **Changed:** fault 2's fix makes these bills balances. A balance opens in its own panel with its own button, so this
  basket no longer comes up.
- **To fix in BIE's code:** the hint button's position (`hintBtn`) still overlaps any right-side basket in other games.

### 4. On a tablet, the earning gate could not be answered
- **Seen in:** the tablet report: "round 1/2/3: question 'earn' not passed after 7 tries".
- **What went wrong:** the gate used the "all" view. On a 1180 × 820 screen that view crops the picture's sides to
  about x 9.5–90.5 %, and the "Sucrose, starch" pad sat at x 4.5 %, off the screen.
- **Changed:**
  - A new view, "earn" (triose phosphate and its pool, "Sucrose, starch", RuBP, 3-PGA), so the camera always fits all
    three pads.
  - The `earn` gate now uses it.
  - Every place and pool is now inside x ≥ 9.5 % (triose phosphate home at [18, 66]; "Sucrose, starch" at [12, 87]),
    so the views that use "all" keep them on a tablet too.

### 5. On a phone, the "Sucrose, starch" pad was cut off at the bottom
- **Seen in:** `r1_09_earn` and `r2_11_earn`. The pad was half under the bottom edge, and its name chip was hidden.
- **Changed:** the "earn" view (fault 4) and moving the place up to y 87 %, inside the phone's landscape crop.

## Seen, not changed

- **Negative `<circle> r` errors:** both reports log errors like "<circle> attribute r: A negative value is not
  valid". They come from the player's drawing, not from any value in the form.
- **Translucent panels:** some answer panels were caught translucent (`r1_07_back`, `r2_07_eat`, `r2_09_back`). They
  look like they were captured mid-fade. The text is readable, and nothing in the form controls it.
- **Hint bubble over the 6-carbon pill:** in `r3_03_stable_wrong` the hint bubble partly covers the "6-carbon
  (unstable)" pill on RuBisCO. The pill is not what the question asks about (the options are in the panel), so I left
  it.
- **Wrong-answer lines and book cards:** each wrong try showed its own reason or a climbing hint, never a shared "try
  again". No book card came before the answer it proves.
