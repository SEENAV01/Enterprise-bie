# h12-6e · AMPHIBOLIC PATHWAY · plan (step 1)

## Chhaya ki galtiyan (fixes.json mein theek ki)

- **Line 8:** pyruvic acid (3 moti) se acetyl CoA (2 moti) bante waqt teesra moti bas gayab ho jaata. Carbon gayab nahi
  hota; lines 11-13 isi carbon ka hisaab dete hain (8 CO₂). Fix: teesra moti CO₂ bankar upar daayein ude. Raasta ab
  "Glucose" se shuru hota hai, kyunki "chaar glucose (baayein)" map ke naamon mein nahi hai.
- **Line 12:** raasta mein 8 carbon seedhe glucose se CO₂ ki taraf udte hain. Isse lagta ki glycolysis mein CO₂ nikalti
  hai, jo galat hai (glycolysis mein CO₂ nahi nikalti). Yeh line 13 ke bhi ulat hai ("usi kadam mein jahan pyruvic acid
  se acetyl CoA banta hai"). Fix: dono raaste pyruvic acid (beech) se hokar jaate hain.
- **Line 37:** ek hi sawaari platform → station → kaarkhana jaati hai. Isse dikhta ki fatty acid tootkar seedha wapas
  fatty acid ban gaya, ek bekaar chakkar, jo line 15 wali galatfahmi jaisa padhta hai. Fix: lines 14 aur 24 ki tarah do
  alag sawaariyan, ek chadhe (todna) aur doosri utarkar kaarkhane jaaye (banana); fatty acid ke liye bhi, amino acid ke
  liye bhi.

## Kamzor jagahen, badli nahi (BIE ke writer ke liye)

- **Line 35 ("Todne ki disha"):** is duniya mein sirf neeche jaate teer hain, aur usi par muhar "amphibolic" chhapti
  hai, to tasveer ab bhi sirf todna dikhati hai. Is line ke liye "Metabolism ka gola" (jisme dono teer hain) behtar
  duniya hoti.
- **Line 33:** "Mendhak ka kinara" mein koi cut part nahi hai, isliye mendhak ka koodna 4 frame ki grid
  (mendhak-1..4) se dikhega; flips step 2 mein.
- **Line 9:** picture mein chaar glucose pehle se bane hain (lines 8-12 ko unki zaroorat hai), isliye "khaali khaane"
  khaali nahi dikhenge; line 9 par glucose ki jagah chamkegi aur "?" aayega.

## Pictures (7)

| Shot | Picture | Tareeka |
|---|---|---|
| S1 (S3 wapas) | ginti | moti ki ginti ka board: matte science illustration, abstract |
| S2 (S7, S12 wapas) | rail | railway ka museum diorama (Tareeka 4), do figurines (station master, coolie) bubbles ke liye |
| S4 (S6 wapas) | protein | amino acids, protein zanjeer, seedhi, Krebs' cycle: matte science illustration |
| S5 | seedhi | respiration ki seedhi: har kadam par molecule model |
| S8 (S10 wapas) | gola | metabolism ka gola: neeche todna, upar banana, beech mein patri |
| S9 | mendhak-1 | asli photo, 2x2 grid: mendhak paani se kinare tak, phir zameen par |
| S11 | muhar | teen bhandaar se neeche teer, CO₂, kone mein purani muhar |

## Step 2: koi picture nahi bani (20 December 2026)

`drawn/SUMMARY.json`: saari 7 pictures failed, har ek par wahi error: "The 'gpt-6.1-sol' model is not supported when
using Codex with a ChatGPT account" (model_not_found). Login "Logged in using ChatGPT" hai, par planType "free" hai.
Model `bie/model_gateway/live/codex_client.py` ke `DEFAULT_MODEL` se aata hai (badalne ke liye `BIE_CODEX_MODEL`).
Prompts mein galti nahi hai, kyunki ek bhi image ka call shuru nahi hua (0.46 minute). maps.json, flips.json aur
redraw.json jaan-boojh kar nahi likhe: points padhne ke liye koi picture hai hi nahi, aur redraw bhi isi model par
fail hota. Pehle VM par ChatGPT plan ya Codex ka model theek ho, phir isi run ka drawing step dobara chale; step 1 ka
kaam (plan, fixes, pictures.json, english, voices) waisa hi rahega.

Har prompt mein needs.json ke har naam ki jagah percent mein di hai; kuch naam khaali jagah ke liye rakhe hain, jo BIE
khud banata hai: soch ka badal (ginti: neeche daayein; rail: loop ke upar), jod ki patti (ginti: neeche) aur
"INTERMEDIATES" ka shabd (seedhi: beech daayein).
