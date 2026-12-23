# h12-6e · 12.6 Amphibolic pathway · step 1 plan (only what departs from the chhaya)

Science of all 41 lines checked against book.md and NCERT: the claims are right (16 C → 8 acetyl CoA; 4 glucose → 8
pyruvic acid → 8 acetyl CoA + 8 CO₂ at the pyruvic acid → acetyl CoA step; α-KG ⇌ glutamic acid; kata/ana/amphi).
The faults below are in how the chhaya writes a few lines, read by my reading of `chhaya_film.counting`,
`count_cards` and `by_hisaab`.

## Fixed in fixes.json (ginti lines: badlaav not in the counter form BIE reads, so the screen counts the wrong thing)

- **L2** "16 carbon gine" with cheezein Fatty acid + Carbon atom: BIE counts with the first kit thing, so the counter
  reads "Fatty acid 0 → 16" and 8 fatty acids gather in the carbon dish (one palmitic acid has 16 carbons). Fix:
  cheezein Carbon atom, badlaav "16 carbon": a card "carbon 0 → 16".
- **L4** "16 carbon = 8 tukde x 2 carbon": BIE takes the last number: "Acetyl CoA 0 → 2". Fix: "16 carbon, 8 acetyl
  CoA" (two cards).
- **L10** "4 glucose x 2 = 8 acetyl CoA": the card reads "glucose x 0 → 4". Fix: "4 glucose, 8 acetyl CoA".
- **L11** "4 x 6 = 24 carbon" with Glucose + Carbon atom: "Glucose 0 → 24" and 8 glucose gather (there are 4). Fix:
  cheezein Carbon atom, "24 carbon".

## Faults fixes.json cannot reach (hisaab is not a fixable field): for the review (step 3) and BIE's writer

- **L6, L7** (judna): the said-only filter takes "CoA" as said (the token inside "acetyl CoA") and drops the unsaid
  fatty acid, so L6 shows one acetyl CoA splitting into 2 CoA and L7 one acetyl CoA splitting into a fatty acid + 2 CoA:
  a break where the line joins. Review: a meeting, acetyl CoA pieces coming together into one fatty acid chain, CoA
  handles leaving. BIE code (Seekh): `named_in` should not count "CoA" as said from "acetyl CoA".
- **L8**: the hisaab skips the line's own word (Glucose 1 + CoA 2 → Acetyl CoA 2 + CO₂ 2); with CO₂ unsaid the screen
  shows glucose (6 C) + 2 CoA → 2 acetyl CoA (4 C): no pyruvic acid, two carbons gone. Writer: two changes,
  [{Glucose 1 → Pyruvic acid 2}, {Pyruvic acid 2 + CoA 2 → Acetyl CoA 2 + CO₂ 2}]. Review: glucose splits into 2
  pyruvic acid on "do pyruvic acid", each then gives an acetyl CoA with a small CO₂ leaving.
- **L12**: "glucose" is not said, so CoA stands alone before and the split shows CoA breaking into acetyl CoA + CO₂.
  The line counts the same 24 carbons (16 + 8); it makes nothing new. Writer: a count (badlaav "16 carbon acetyl CoA
  mein, 8 carbon CO₂ mein"), not a hisaab. Review: two cards and grey CO₂ rising, no reaction on CoA.
- **L13**: the split shows 1 pyruvic acid + 2 CoA → 2 acetyl CoA + 3 CO₂ (BIE shows 2 of a big molecule, up to 5 small):
  3 C becomes 7. Writer: hisaab per one ({Pyruvic acid 1, CoA 1} → {Acetyl CoA 1, CO₂ 1}), "aath" on a card. Review:
  one pyruvic acid → one acetyl CoA + one CO₂ leaving.
- **L20, L21**: the amino group has no smiles, so it is not in the meeting: α-KG only turns into glutamic acid and back,
  and the NH₂ the lines are about is never seen. Review: a blue "NH₂" mark flies onto α-KG on "jud" (L20) and off
  glutamic acid on "chhode" (L21). Writer: a drawable amino donor in the vastu-kosh (NH₃, smiles N; reductive amination).
- **World "Protein zanjeer paas se"**: "har moti par neela NH₂ jhanda" is wrong for a chain: inside a protein each
  residue's nitrogen is in its peptide link and only the first residue has a free amino group; free NH₂ belongs to
  loose amino acids. The picture is asked that way (blue N in each link, one free amino group at the chain's start).
- **L2 after its fix** shows only the card: the review may bring one fatty acid (kit) up on the top strip on "palmitic
  acid", staying for L3.

## Pictures (8, no people, no grids, no states, no depth)

S1 counting table: matte photoreal top-down, empty but for the two seeds and one carbon bead; every molecule is BIE's
own. S2 ladder and S3 close look: structural, matte ball-and-stick molecules; roads in (breaking) orange on the right,
roads out (building) green on the left, the same colours as S5's halves. S4 railway: Tareeka 4 model seen straight from
above, so the Krebs loop is a true circle and can spin. S5 sphere: abstract model, green upper half (ana = up), orange
lower half (kata = down). S6 pond: one real photograph, the frog half in water, half on the bank (a grid would let a
small frog pass the frame-jump test and melt under FILM). S8 old book: real photograph, a blank stamp ring for BIE's
words. S11 cell: structural cutaway, the glucose painted as the part BIE cuts.
