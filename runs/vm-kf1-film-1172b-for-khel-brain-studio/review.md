# h11-7-2b · review of the first build (frames of every line, watch.json, build-report)

Reviewer: Claude (VM, skill bie-scene-planner), 13 December 2026. I looked at the frames of every line (twice a second
where things move) and read the watcher's 37 screen findings. No new pictures: the four drawn pictures are right
(3-PGA's structure exact, RuBisCO L8S8 with its active-site cleft, the leaf, the shop).

## Causes first (each touched many lines)

1. **A moved molecule vanishes when its trip ends.** RuBP and CO₂ that "bind" on line 3 were gone a second later, so lines
   4-11 put a lock, rings and "padaav" on an **empty** cleft, and lines 5-7 sent a fresh CO₂ into an empty pocket each time
   ("Molecule par CO₂ jodkar" with no molecule there). Fix: line 3's two trips carry `stay: true`, so the bound pair rests at
   the site for the whole shot; lines 5-7 no longer send new CO₂ (they point at the resting one); line 12's meeting takes
   the resting pair as `held` inputs (BIE's way for a molecule resting since an earlier line named it), and line 13 breaks
   that same pair.
2. **The generic `molecule` sprite read as nothing** (a gold ball between two white ones, like a small gas molecule) on
   lines 1, 12 and 26. Fix: a joining's product is now the two named molecules sitting stuck together at the site (RuBP +
   CO₂ on 1 and 12, RuBP + O₂ on 26); the sprite stays only for line 13's two halves, where the beads say "teen carbon".
3. **Big words were placed where they cannot fit.** A word at x 30 that is half the screen wide ran off the left
   (STABLE ORGANIC INTERMEDIATE, RuBP, RuBP CARBOXYLASE-OXYGENASE); words at y 12-14 sat under the top cards and the
   question card; words at x 80 ran off the right (GLYCERIC ACID). The open stroma is only 44 % wide. Fix: long terms
   stacked or shortened into the open left column below the card band (y 22-45); on the 3-PGA close-up the name sits in the
   empty top band (y 6).
4. **The came-from inset sits top-left**, over my count beads on lines 1 and 12. Fix: counts moved to the lower-left open
   stroma (26, 72).
5. **Names that stay where nothing is.** S2's move label "CO₂ gas" came back in the sky of S6 (a picture shown again keeps
   its names) beside the line-30 map; the coin's pin pointed at an empty counter once the coin went into the pouch; the
   RuBisCO part's own name (shown at its top when it glows) collided with the top cards. Fix: label removed; the coin's
   mapping is its part name, so it rides with the coin; no glow on the two card lines (22, 23).

## Line by line

| Line | What was wrong | What I changed |
|---|---|---|
| 1 | Product a meaningless sprite; came-inset hid the 5 + 1 beads | Outputs RuBP + CO₂ stuck at the site; count to (26, 72) |
| 2 | "CO₂ gas" label lingered into S6 | Label removed (the kit tag already says CO₂) |
| 3 | RuBP vanished before CO₂ arrived; pocket left empty | Both trips `stay`; CO₂ lands beside RuBP (55, 44) |
| 4 | Lock on an empty cleft | Now on the resting pair; word moved below the card band (26, 22) |
| 5 | Fresh CO₂ hidden 1.3 s under CARBOXYL, into an empty pocket | No new CO₂: COOH formula + arrow from the resting CO₂ |
| 6 | Fresh CO₂ into an empty pocket | Ring round the resting pair on "jodkar", word swap only |
| 7 | STABLE ORGANIC INTERMEDIATE off-screen and over COOH | Three stacked words in the left column, each on its own word |
| 8 | Card over CARBOXYLATION | Words now at y 22+, card band clear; clock beside the pair |
| 9 | Formulas under the new word column; 4 s still | Formulas to (38, 52/60); CO₂ arrives late on "inorganic", ✕ on it |
| 10 | Road ran through "padaav"; dot on empty pocket | Ring on the resting pair = padaav; text above the road |
| 11 | – | Clears the four words and every mark |
| 12 | Inset over beads; output sprite; nothing at the site to look at | Held pair flashes as one, gold ring "chhe", beads 5 + 1 → 6 lower-left |
| 13 | Halves invisible, 4 s still | The same pair breaks: ring shatters on "toot", two halves fly out, beads 6 → 3 + 3 |
| 14 | Pin "3-PGA" doubled the kit's own tag, over the L13 beads | Pin removed; beads 5 + 1 → 3 + 3 labelled "3-PGA" (carbons stay beads) |
| 15 | Name off the right edge | Name and its split in the empty top band (50, 6) |
| 16 | PHOSPHO and "Teesra carbon" over the Phosphate pin | PHOSPHO flies to the clear space right of the phosphate (77, 44); pin "Teesra carbon" dropped (ring + "3-" + number 3 show it) |
| 17-18 | Fine (the CO₂ fades into the COOH it becomes) | – |
| 19-21 | Fine | – |
| 22-23 | Cards collided with the RuBisCO name at the top | No glow on these two lines (the line still names the enzyme; BIE lights it) |
| 24 | "RuBP" off the left edge; under the question card next line | Show/split at y 24, centred so every part stays inside |
| 26 | Sprite product; dashed CO₂ route through CARBOXYL | Outputs RuBP + O₂ stuck at the site; CO₂'s route drawn from the lower left |
| 27 | OXYGENATION ACTIVITY over the enzyme | Shorter word OXYGENATION in the left column; ring on the joined O₂ |
| 28 | Joined name off-screen | Two lines: "RuBP CARBOXYLASE-" / "OXYGENASE" in the left column |
| 29-30 | Stray "CO₂ gas" in the sky | Gone with the S2 label |
| 31 | Mapping pin left on an empty counter | Coin's part name "CO₂ = naya rupaya" rides into the pouch; "Poonji = RuBP" stays on the pouch |

## Still weak (not fixable without a new picture or new code)

- RuBisCO fills x 49-93, so BIE's camera cannot lean in on the active site (room report); the meetings get the light, and
  the kit molecules there are 85-140 px on a phone upright.
- Words on a phone held upright are under 24 px on 19 lines (BIE's word size, the same in every film).
- Line 13's halves are BIE's generic sprite: the kit has no 6-carbon intermediate and no "half" (needs list, item 1).
- Lines 21-25 are naming lines with long still stretches (3.5-6 s); the golden's naming lines are quiet too.
