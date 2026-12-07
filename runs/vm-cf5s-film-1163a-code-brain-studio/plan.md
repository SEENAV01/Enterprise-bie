# h11-6-3a · Chemiosmotic Hypothesis · step 1: where the chhaya goes wrong

The chhaya's worlds and showing are kept. Below: the lines where the chhaya, as BIE's code reads it, would put wrong
science or something that cannot be drawn on the screen; each with why, and the fix for the review (step 3) and for
BIE's writer or code.

## Science faults (the film would teach something wrong)

- **L3** · badlaav "seedhe raaste ke aakhir mein ATP bana, NADP⁺ judkar NADPH bana": code reads only the first clause,
  finds no recipe, and joins the line's kit things: **ATP + NADP⁺ → NADPH**. ATP is not an input of NADPH. Fix: NADP⁺
  (+ H⁺) → NADPH at the route's end, and ATP from ADP + Pᵢ beside it. Writer: "NADP⁺ judkar NADPH; ADP aur Pᵢ judkar ATP".
- **L4** · badlaav "sirf ATP bana": the only kit inputs are Electron and ATP, so code draws **e⁻ → ATP at P700**: the
  electron turning into ATP, the very wrong idea L5 and L9-10 break. Fix: the electron only returns to P700; ATP from
  ADP + Pᵢ. Writer: "ADP aur Pᵢ judkar ATP (sirf ATP, NADPH nahi)".
- **L25** · badlaav "ATP bana" with H⁺ the only kit input: **H⁺ joins into ATP**. H⁺ only passes through CF₀; ATP is
  made from ADP + Pᵢ at CF₁. Fix as L23. Writer: "ADP aur Pᵢ judkar ATP".
- **L24** · raasta "neeche → membrane → upar" sends H⁺ **through the lipid bilayer**; H⁺ cannot cross the bilayer, only
  the CF₀ channel (book: "the transmembrane channel of the CF₀"). Step 2 maps "membrane" to the CF₀ channel and
  "membrane tak" (L47) to a point on the bilayer. Writer: "→ ATP synthase (CF₀) →" as in L25.
- **L27** · mover = the whole Hydrogen atom (its kosh line "electron nikal jaata hai" reads as moving): **the atom flies
  out**, the proton does not stay. Fix: the picture is a grid of four process frames (cloud → electron at the edge →
  electron going → proton alone), given as S11's `states`; the review sets `to_step` on "nikal" (or a react H → e⁻
  bahar + H⁺) and drops the code's move. Writer: badlaav "hydrogen atom toota, electron nikla, proton bacha".
- **L18** · mover = ATP (the only kit thing): **ATP is carried from pH 4 to pH 8**. The thylakoid sacs go from the
  acid to the base; ATP appears only afterwards, from ADP + Pᵢ, in the dark. Fix: the test tube (a cut part, it stands
  in a rack) goes to the pH 8 beaker; ATP made at the instrument; ✓. Writer: cheezein + ADP, Pᵢ; badlaav "ADP aur Pᵢ
  judkar ATP".
- **L1** · mover = Roshni (kosh "upar se aati hain"): **light runs the Z** instead of the electron. Light falls on PS II
  and PS I; the electron runs both routes.
- **L7** · mover = ADP (first kit thing): **ADP flies to its own empty place**. Pᵢ comes to the empty third place and
  bounces back. The picture draws Pᵢ apart with clear space round it (cut part `try`, or the kit Pᵢ).

## Cannot be drawn as written, or BIE's code reads it wrongly

- **L6** · 'kahan?' / 'kaise?' are lower case after "teer", so code draws its zyada → kam arrow, not the branching
  arrow (`forward()` matches only "Kahan"/"Kaise"). S1's map puts "zyada" on the ATP spot and "kam" on the empty space
  it points to, so the arrow at least goes where the chhaya says. Code: read the question words case-free.
- **L8** · 'purani galatfahmi' after "teer" is also read as a zyada → kam arrow: S3 puts "zyada" at the top of the
  ladder (the electron) and "kam" at ADP.
- **L11** · the thought cloud comes out empty: code writes into a cloud only what the dekhna has in brackets ("(e⁻ →
  ADP)"); Navin named an empty cloud a gap on 3 December.
- **L13, L15** · kriya `mitna` has no table: the hazy molecule (S4, painted with clear air round it) never vanishes and
  the chalk molecule (S5) is never crossed; the review cuts the first and lets it `leave` on "mila hi nahi", and adds a
  chalk ✕ on "hai hi nahi". The hand reaching for the molecule is not done on photo frames (an arm moving on a photo
  melts or leaves a mark); the heads drop in the last frame instead.
- **L22, L23** · "beech se toot kar" and "ud kar" are not BIE's phrases ("do tukdon mein toot", "ude ... par"):
  CHEMIOSMOTIC would not split and CHEMI / OSMOTIC would not fly.
- **L35** · the reverse arrow ("ulte teer par '?'") is drawn zyada → kam, the forward way; it must go kam → zyada.
- **L37** · "Khushboo" is asked as a cut part: a scent has no edge to cut, and the room opens with the incense unlit
  (L29), so no smoke can be painted in it. The hand is a seated woman's, resting on her knee through L29-36 (L32: no
  hand pushes); the review swings her forearm toward the incense corner on "dhakelne" (code gives the cut hand a `go`
  to the corner, which would fly it across the room). A haze pushed back is a tool BIE lacks (needs list).
- **L42** · the water must climb along the pump's pipe, not straight (Navin, 4 Dec, on cx4): step 2 gives S13 a named
  path for "neeche ka paani → pump → deewaar ke peeche upar ka paani" along the drawn pipe.
- **L43** · code draws the slope 33 % above "zyada" and 40 % below "kam": with the dam's real waters it runs into the
  subtitle band; step 2 places zyada / kam for that slope, not on the waters.
- **L48** · "magnifier uski membranes par ghoome" is read as the thylakoid membrane spinning (a part need): it is not
  cut. The zoom out from "Membrane ka tukda" lands on the single thylakoid, which half answers "kis membrane" before
  the next film; the review may enter at the chloroplast's middle.
- **S1** leaves out ATP synthase and CF₁ (code looks them up only as a site for L4's ATP): the last film's Z had none,
  and showing it would answer L6's "kis jagah" before its film.
- needs.json misses the raasta places (code's `route()` does not record them): PS II, kadi, PS I (S1), "ADP ki khaali
  jagah" (S2), the room's corners (S12), the dam's waters and pump (S13), "membrane" (S10). The prompts place them.

## Ways chosen (from the skill)

Science worlds (S1, S2, S3, S10, S11, S16): photoreal structural-biology look on one dark-navy background, the
chhaya's colours (membrane rose-pink, CF₀ amber, stalk copper, CF₁ purple, electron blue, H⁺ gold-orange, carriers
blue-grey, PS I and PS II green), no molecule BIE draws itself painted in. Story worlds (S4-S8): Tareeka 1 grids of
four photo frames, only heads move, one made-up Mitchell face (W5: no licensed photo yet). Analogies (S12 room, S13
dam): Tareeka 4 museum dioramas; the room is a model, not a photo, so the scent's haze reads on its teal walls and the
woman's arm can be cut and swung. S14: a real photograph with the 2.5D camera.
