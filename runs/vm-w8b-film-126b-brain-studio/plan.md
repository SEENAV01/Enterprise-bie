# h12-6b · 12.6 AMPHIBOLIC PATHWAY (film 2 of 7) · step 1

## Lines the chhaya gets wrong (corrected in fixes.json)

- **3**: the raasta sends fats and proteins to "raaste ki shuruaat (neeche)", the place glucose went on line 1. Lines
  6-7 then say they do *not* enter at the first step, so the film would first show the opposite (a misconception
  planted, W7). Line 3 only says that they too can be burned: the energy spark rises out of the fats box and the
  proteins box. Nothing goes to the start of the road.
- **7**: the dekhna has the whole fat and protein board the train at the middle stations. A whole fat never gets in:
  line 18 shows it stuck at the door, and line 8 has only its broken, changed pieces boarding. The fix: the riders
  walk along the platform to the middle stations and wait there. Boarding happens on line 8.
- **17**: the world puts COOH "unke sire par", which reads as the free tips of the tails. In a fat, each fatty acid is
  joined to glycerol by its acid (COOH) end, and the free end is CH₃. The fix: the COOH label goes on the end joined to
  glycerol. The fat picture draws that joint (two red oxygens) at the glycerol side.
- **31**: "farq sirf phosphate ki jagah par" is wrong. PGAL differs from glycerol both by its phosphate and by its
  aldehyde end (CHO where glycerol has OH). That is why glycerol, once phosphorylated, still has to change (be oxidised)
  into DHAP on line 32. The fix: both differences shine.

## World and kosh notes (no line field to change; the pictures draw them right)

- Glycolysis ki seedhi: the world sets "bagal se aata teer" at the fructose-6-phosphate rung. Its only line (24)
  brings the fatty acids' acetyl CoA, which joins at the acetyl CoA step. The picture leaves the side entry clear and
  level with the acetyl CoA step, so the piece does not slide down past the glycolysis rungs.
- Figure 12.6 ka naqsha: "Fatty acids and glycerol" has a line only to Acetyl CoA. Glycerol's line to DHAP/PGAL (in
  the book's text and in lines 34-35) is missing. The picture draws both lines.
- vastu_kosh, Glucose ("chhe-kona chhalla, chhe kaale carbon moti"): the real glucose ring has five carbons and one
  oxygen, with the sixth carbon on a side arm. Fructose's ring has five members. The pictures draw the true rings, and
  all six carbons can still be counted.
- needs.json: for "Fat molecule paas se", dive_from is only "Railway line", because `Writer.need` keeps the last world
  it sees (S8 → S9). Its first visit, S7, comes from the oil box in the Teen bhandaar (line 13 opens it; line 14 goes
  "tel ki boond ke andar"), and that dive is lost. For BIE's code: dive_from per shot, not per world.

## Pictures (5; no grids, states or depth; no people)

| Shots | Picture | Way |
|---|---|---|
| S1 (S3, S6) | bhandaar | Tareeka 4 model: three glass store boxes (oil, sugar and starch, moong), a model of each one's molecule in front, the fats box with a lid that opens; a railway track starts only below carbohydrates |
| S2 (S4, S8, S14) | railway | Tareeka 4 model railway: the train at the first station, a halt, three more stations, the Krebs loop, the last station, a factory, an ATP battery; the platform left clear for BIE's riders |
| S5 | naqsha | BIE's own flat figure of 12.6 (S-10), with no text |
| S7 (S9, S11, S13) | fat-paas | structural textbook close-up: the fat (a glycerol column and 3 tails joined at their acid ends), scissors at the acid end, a phosphate; below it DHAP, PGAL, the top of the ladder, the cut pieces and three acetyl CoA |
| S10 (S12) | seedhi | the glycolysis ladder of molecules down to a round Krebs cycle; a fat on the right; a side entry left clear at the acetyl CoA step |

Points asked for each needs.json name (x, y in percent; step 2 checks them on the ruled copies):

- **bhandaar**: Fats 24,36 · fats (baayein) 24,50 · Fat molecule 24,67 · Carbohydrates 50,36 · carbohydrates (beech)
  50,50 · Glucose 50,67 · Proteins 76,36 · proteins (daayein) 76,50 · Protein zanjeer 76,67 · Organic acids 88,66 ·
  Energy ki chingari 50,13 · kuch paudhe… label 78,13 · raaste ki shuruaat (neeche) 50,78. Part: Fats (the left box
  and its lid).
- **railway**: Gaadi 12,46 · gaadi ka darwaza 20,48 · sawaari 21,40 · Glucose 6-phosphate station (pehla) 13,34 ·
  Station board 13,25 · station (the small halt) 27,34 · patri 30,47 · PGAL station 36,35 · Pyruvic acid station 45,35
  · Acetyl CoA station 55,35 · pehle station par chadhna 12,55 · beech ke station par chadhna 36,55 · chadhna 45,55 ·
  aur har andar aate teer 55,55 · Glucose 15,62 · Fat molecule 25,62 · Glycerol 34,62 · Amino acid 43,62 · Fatty acid
  52,62 · bagal ka platform 22,71 · Pyruvic acid 43,71 · Acetyl CoA 54,71 · utar kar kaarkhane jaana (the footpath)
  60,23 · beech ke station par utar kar kaarkhane jaana (the factory) 64,12 · aakhri station par utarna 86,39 · utarna
  86,51 · ATP battery 86,15. Part: Gaadi. Flow: along the track.
- **naqsha**: Figure 12.6 50,44.
- **fat-paas**: Tel 10,12 · Fatty acid ki kainchi 41,9 · Carbon (the top glycerol carbon) 27,17 · Glycerol 27,29 ·
  glycerol ki reedh (baayein) 27,41 · Fatty acid (the top tail) 52,17 · Fat molecule 52,29 · fatty acid ki poonchh
  (daayein) 66,41 · Phosphate 14,38 · glycerol → PGAL 24,51 · fatty acids → acetyl CoA 72,51 · aur kat-te tukdon 66,57
  · DHAP 20,66 · PGAL 36,66 · DHAP aur PGAL (neeche baayein) 28,76 · Glycolysis ki seedhi 50,66 · raaste ki or (neeche)
  50,77 · Acetyl CoA 62,68 · CoA 73,73 · acetyl CoA ke tukde (neeche daayein) 82,68. Part: Carbon.
- **seedhi**: fructose 1,6-bisphosphate 44,33 · DHAP 31,42 · PGAL 44,42 · pyruvic acid 44,51 · acetyl CoA 44,59 ·
  Krebs' cycle 44,71 · Fat molecule 80,44 · bagal se aata teer 64,59. Parts: Acetyl CoA, Krebs' cycle (a round ring
  drawn face-on).
