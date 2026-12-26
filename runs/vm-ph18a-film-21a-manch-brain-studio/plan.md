# h2-1a · step 1 plan (chhaya se film)

## Chhaya ki galtiyan (fixes.json mein, BIE ke writer ke liye)

- **Line 1**: dekhna mein metre ki patti se naapi lambai par card "5 m" banta hai. Patti 1 m lambi hai (vastu_kosh).
  Seekhne wala dekhega ki 1 m ki patti "5 m" naap rahi hai, aur naap aur naapne ki cheez mel nahi khaayenge. Card "1 m".
- **Line 3**: raasta "beech → upar ka kona" card ki jagah (beech) se shuru hota hai, to code card hi le jaata, jabki
  cheezein aur dekhna patti aur ghadi ko kone mein bhejte hain. Aur agar patti aur ghadi kone mein chali jaayein, to line 4
  ka bindu patti par nahi chal sakta aur ghadi tik nahi kar sakti. Isliye do naap ke card ("1 m", "10 s") kone mein
  jaate hain, aur patti aur ghadi apni jagah rehti hain (cheezein: Naap ka card).
- **Line 4**: raasta "baayein (metre ki patti) → daayein (ghadi)" bindu ko patti se utha kar ghadi tak uda deta hai.
  Jagah patti ke upar padhi jaati hai, to bindu patti par hi aage badhe aur ghadi apni jagah tik kare. Naya raasta hai
  "patti ka shuru → patti ka aakhri sira". Yeh dono jagahen patti ke do sire hain, aur picture `naap` ka prompt inhe
  percent mein deta hai, taaki step 2 inhe maps.json mein rakhe. Bindu "patti ka shuru" par hi baitha hai.
- **Line 24**: dekhna do bachche maangta hai (baayein saada, daayein cutaway), par is duniya ki tasveer mein ek hi
  baccha hai. Isliye usi ek bacche par dikhaya jaata hai: bahar chehra, band aankhein aur haath-pair sthir; andar cutaway
  mein saans aur khoon chalte rahein; phir ✕.

## Galti nahi, review ke liye (tasveer ne kya alag kiya, ya code mein kya kam hai)

- **Pichhle chapter ki jhalak**: needs.json ke naam "kam", "zyada", "kam wali taraf", "zyada wali taraf" aur `levels`
  line 3 ke "sabse zyada kaam" se aaye hain. Yahan zyada ka matlab "sabse useful" hai, koi maatra ki tulna nahi. Isliye
  yeh naam tasveer mein jaan-boojh kar nahi rakhe, taaki code line 3 par bheed, side-words ya dhalaan na banaye.
  (Code ke liye: "sabse zyada" ko kam/zyada ki tulna nahi maanna chahiye.)
- **Sote bacche ka sharir**: tasveer saamne se hai, bagal se nahi (cheezon_ki_jagah "bagal se" kehti hai). Bagal se dono
  lungs ek doosre ke peeche aa jaate hain aur unke beech heart dikh nahi sakta. Chehra cutaway se bahar rakha hai (line 24).
  Arteries laal aur veins neeli hain, textbook ke chalan se; khoon dono mein laal hi hai.
- **Khidki / Train ke andar**: khidki mein salakhein nahi (vastu: "lohe ki salakhein"). Line 25 par aadmi, car aur
  jahaaz khidki ke peeche chalte hain, aur unke aage kuch nahi hona chahiye. Isliye dono tasveeron mein ek hi AC
  chair-car ki saaf sheeshe wali khidki hai.
- **Train ka rang**: laal, cream patti ke saath (manch ki engine-red / coach-red jaisi), "peeli patti" nahi, taaki S2 aur
  manch ka S3 ek hi train dikhayein.
- **Train ke andar (S6/S8)**: chaar frame ka grid; line 19 ke flips andar-1 se andar-4 tak (aankhein dheere band, sir
  thoda tika). Shot ki apni tasveer andar-4 hai (soya baccha), taaki line 25 (same_as) par bhi baccha soya hi dikhe.
- **Saur mandal**: Earth ka north pole camera ki taraf hai, taaki tasveer ke plane mein ghoomna sahi ghoomna lage (tircha
  globe ghoomaya jaaye to galat ghoomta). Earth par roshni ek jaisi hai, taaki ghoomte waqt raat wala aadha hissa saath
  na ghoome. Size aur doori scale par nahi hain (yeh sirf record mein hai, screen par nahi: D1-06). Bharat disc ke
  neeche ke kinare par hai, chhota dikhega.
- **Manch S3 (lines 6-12) aur S5 (lines 14-18)**: in shots ki tasveerein manch ki apni hain (plate aur movers), isliye
  pictures.json mein nahi. S5 ke gati scene mein sirf bus aur cycle hain. Chalta aadmi, daudte bacche, girte patte,
  baandh ka paani, cars, jahaaz aur yaatri (lines 14-16, 18) aur line 17 ke AUTO/MOBILE shabd manch par nahi
  dikhenge. Yeh review ke gaps hain (BIE ki needs list), chhaya ki galti nahi. S3 mein review dekhe ki uncle (line 7)
  aur kisaan (line 9) ki baat screen par pahunchti hai ya nahi.

## Tasveerein

| id | shot | tareeka |
|---|---|---|
| naap | S1 | saaf safed studio photo: patti, khaali card, stopwatch face-on |
| station | S2 | asli photo, bagal se: station par laal train, aage khula maidaan |
| khidki | S4 | asli photo: bacche ke kandhe ke peeche se khidki aur bahar ka gaon |
| andar (grid) | S6, S8 | Tareeka 1: chaar paas-paas frame, sirf sir aur palkein |
| sharir | S7 | photoreal anatomy cutaway (textbook, matte), wahi baccha |
| saur | S9 | photoreal antariksh: Sun beech mein, Earth apne raaste par |
