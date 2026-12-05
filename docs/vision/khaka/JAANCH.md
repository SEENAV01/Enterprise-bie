# Jaanch: the khakas' "the book is wrong" claims, checked again

Navin, 5 December 2026, 06:23: "dekho yeh books ncert ki hai inke mistakes niklna bahut mushkil hai to khi hum hi galti na kar rahe ho verify kar lena".

Every claim in the 62 khakas that the book is wrong (307 claims) was checked again:
- what the book printed: on the page image wherever a symbol or a number decides it (41 claims), otherwise from the text layer (words survive it);
- the science: recomputed in Python, or checked against a source;
- each claim placed in one class.

| Class | Meaning | Claims |
|---|---|---|
| Real error | the book is wrong (printed on the page, or wrong in science) | 84 |
| Small slip | a stale chapter, figure or equation number, a typo, a repeated sentence | 118 |
| Dated | right when written, changed since (figures, names, treaties) | 30 |
| Sources differ | reliable sources disagree | 7 |
| Simplification, not an error | a Class 11 simplification or loose wording; the script says it exactly | 50 |
| Too small to call an error | a rounding-size difference | 14 |
| Our mistake | the book is right; our text-layer reading or our claim was wrong | 4 |

Total: 307. The khakas were corrected where a claim was ours or overstated (31 places). Review page for Navin: artifact `FK9X2w9iMApswWsAtr1bne`.

Lessons for BIE:
- The text layer drops ± (an underlined plus), µ, Δ and superscripts; no symbol or number error is called a book error until the page image confirms it.
- A claim about a figure is made only from the figure image (the orbital claim, made from text, was wrong).
- Error, simplification and dated fact are handled differently in the script.

Notes are in Navin's Hinglish, as on the review page.


## Physics

| Chapter | Class | Note |
|---|---|---|
| Physics 1 (Units and Measurement) | Our mistake | Kitaab mein ± chhapa hai (page ki tasveer); PDF ke text ne ± ko + padha. Hamari galti. |
| Physics 3 (Motion in a Plane) | Small slip | Example 3.3 ke formula mein v_b² do baar chhapa (tasveer se pakka); jawab sahi. |
| Physics 3 (Motion in a Plane) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 5 (Work, Energy and Power) | Small slip | {x_i, x_j} chhapa (tasveer); hona chahiye {x_i, x_f}. |
| Physics 5 (Work, Energy and Power) | Small slip | "about the earth" chhapa (tasveer); "above" hona chahiye. |
| Physics 5 (Work, Energy and Power) | Real error | Joule (1811–1869) chhapa hai (tasveer se pakka); asal mein 1818–1889 (Britannica). |
| Physics 5 (Work, Energy and Power) | Real error | k = 5.25 × 10³ chhapa (tasveer se pakka); chhape jawab 6.25 × 10³ se aate hain (code se hisaab). |
| Physics 6 (Systems of Particles and Rotational Motion) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 6 (Systems of Particles and Rotational Motion) | Small slip | Table 6.2 mein "W = τ dθ" (tasveer); hona chahiye dW = τ dθ (Eq. 6.39 sahi). |
| Physics 6 (Systems of Particles and Rotational Motion) | Small slip | "OP₁ = OC + OP₁" chhapa (tasveer); OC + CP₁ hona chahiye. |
| Physics 6 (Systems of Particles and Rotational Motion) | Real error | Darpan (plane mirror) mein sirf ek nirdeshank ulatta hai; teeno ulatna bindu se ulatna (inversion) hai. |
| Physics 6 (Systems of Particles and Rotational Motion) | Simplification, not an error | Flywheel engine ki chaal ko samaan rakhta hai; kitaab ki bhasha dheeli hai, galti kehna zyada tha. |
| Physics 7 (Gravitation) | Small slip | "phobos and delmos" chhapa (tasveer); Deimos. |
| Physics 7 (Gravitation) | Small slip | Example 7.7: diye gaye ankon se 27.4 din aata hai, chhapa 27.3 (asli maan). Bahut chhota farq. |
| Physics 7 (Gravitation) | Simplification, not an error | Saral roop; galti nahi. |
| Physics 7 (Gravitation) | Sources differ | Aryabhata aur heliocentric model par itihaasakaron mein matbhed hai. |
| Physics 7 (Gravitation) | Too small to call an error | Mercury 2.95 bamukabla 2.97: rounding ka farq, galti kehna zyada tha. |
| Physics 7 (Gravitation) | Too small to call an error | 3.13 bamukabla 3.12 × 10⁹ J: rounding ka farq, galti kehna zyada tha. |
| Physics 8 (Mechanical Properties of Solids) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 8 (Mechanical Properties of Solids) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 8 (Mechanical Properties of Solids) | Small slip | Example 8.4 ke hal mein 9.4 × 10⁴ chhapa (tasveer), sawaal mein 9.0 × 10⁴; jawab 9.0 se. |
| Physics 8 (Mechanical Properties of Solids) | Real error | Point to Ponder 5 "dhaatuon ka Y mishra-dhaatuon se zyada": kitaab ki apni Table 8.1 mein steel (mishra dhaatu) 200 GPa, copper 110. |
| Physics 8 (Mechanical Properties of Solids) | Real error | Answer key: 8.6, 8.7, 8.11 ka tark galat (8.6 tasveer se pakka); 8.8, 8.10, 8.15 mein key kitaab ki table se alag maan leti hai; 8.12 ke data mein dabav badhne par volume badhta dikhaya. |
| Physics 9 (Mechanical Properties of Fluids) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 9 (Mechanical Properties of Fluids) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 9 (Mechanical Properties of Fluids) | Small slip | Mercury: table 0.4355 (tasveer), exercise 0.465; asli lagbhag 0.486 N/m. |
| Physics 9 (Mechanical Properties of Fluids) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 10 (Thermal Properties of Matter) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 10 (Thermal Properties of Matter) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 10 (Thermal Properties of Matter) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 10 (Thermal Properties of Matter) | Small slip | Charles (1747–1823) chhapa (tasveer); Britannica: janm 1746. "English chemist" Boyle ke liye dheela (Ireland mein janme). |
| Physics 10 (Thermal Properties of Matter) | Small slip | Ek hi vaakya box mein do baar. |
| Physics 10 (Thermal Properties of Matter) | Real error | Lead 0.29 × 10⁻⁵ chhapa (tasveer); asli lagbhag 2.9 × 10⁻⁵ K⁻¹. |
| Physics 10 (Thermal Properties of Matter) | Real error | Triple point "6.11 × 10⁻³ Pa" chhapa (tasveer); asli 611.657 Pa; box ka apna chitra 0.006 atm dikhata hai. |
| Physics 10 (Thermal Properties of Matter) | Dated | 2019 ke baad triple point maap hai, "exact" nahi. |
| Physics 10 (Thermal Properties of Matter) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 10 (Thermal Properties of Matter) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 10 (Thermal Properties of Matter) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 10 (Thermal Properties of Matter) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 10 (Thermal Properties of Matter) | Too small to call an error | Suraj 6060 K: Wien constant 2.88 × 10⁻³ lene par yahi aata hai; 60 W ek ank ki sateekta mein theek. Galti kehna zyada tha. |
| Physics 11 (Thermodynamics) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 11 (Thermodynamics) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 11 (Thermodynamics) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 11 (Thermodynamics) | Real error | Eq. 11.5, 11.11 mein Δ chhapa hi nahi (tasveer se pakka). |
| Physics 11 (Thermodynamics) | Real error | "caloric ... from the colder to the hotter body" chhapa (tasveer); caloric garam se thande ki or behta tha, kitaab ki apni tanki wali misaal bhi yahi kehti hai. |
| Physics 11 (Thermodynamics) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 11 (Thermodynamics) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 11 (Thermodynamics) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 11 (Thermodynamics) | Too small to call an error | 169.2 bamukabla 169.3 J: bahut chhota farq, galti kehna zyada tha. |
| Physics 12 (Kinetic Theory) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 12 (Kinetic Theory) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 12 (Kinetic Theory) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 12 (Kinetic Theory) | Small slip | "K varies with the volume" ek line ki chook; agli line sahi kehti hai. |
| Physics 12 (Kinetic Theory) | Small slip | Neon Cv 12.7 aur Cp − Cv = 8.12: kitaab ke apne niyam (Cp − Cv = R = 8.31) se mel nahi; He, Ar mein milta hai. |
| Physics 12 (Kinetic Theory) | Small slip | Mean free path: likha √2 wala formula, ank bina √2 wale se. |
| Physics 12 (Kinetic Theory) | Real error | Cv = (3/2)RT, γ = (9/7)R, 0.02 × 10²³ aur Eq. 12.37 mein Δ gayab: chaaron tasveer se pakke. |
| Physics 12 (Kinetic Theory) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 12 (Kinetic Theory) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 12 (Kinetic Theory) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 12 (Kinetic Theory) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 12 (Kinetic Theory) | Sources differ | Boyle ka niyam: Britannica 1662 deta hai; kuch itihaas 1661 (Towneley–Power ke prayog). Srot alag. |
| Physics 12 (Kinetic Theory) | Too small to call an error | 1.0044 bamukabla 1.0043: rounding. |
| Physics 13 (Oscillations) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 13 (Oscillations) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 13 (Oscillations) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 13 (Oscillations) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 13 (Oscillations) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 13 (Oscillations) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 13 (Oscillations) | Real error | Point to Ponder 6: do SHM ka jod tab bhi periodic hai jab frequency ka anupaat koi bhinn (jaise 3/2) ho; "sirf poorn guna" galat (cos 2t + cos 3t ka period 2π). |
| Physics 13 (Oscillations) | Real error | Answer key 13.16 ka hint: effective g "kam" hota hai likha; formula √(g² + v⁴/R²) khud batata hai ki badhta hai. |
| Physics 14 (Waves) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 14 (Waves) | Small slip | Purana chapter/figure/equation number (rationalisation ke baad), ya galat hawala. |
| Physics 14 (Waves) | Small slip | Exercise 14.15 ke ank "edge effect chhodo" se mel nahi khaate (pehle 25.5 se 76.5 aana chahiye, diya 79.3). |
| Physics 14 (Waves) | Real error | Eq. 14.35–14.36: lauti lehar a sin(kx − ωt + π) chhapi (tasveer), jo usi disha mein chalti hai; Summary sahi (kx + ωt). |
| Physics 14 (Waves) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |
| Physics 14 (Waves) | Simplification, not an error | Saral roop ya dheeli bhasha; galti kehna zyada tha, script mein sahi tarah kahenge. |

## Chemistry

| Chapter | Class | Note |
|---|---|---|
| Chemistry 1 (Some Basic Concepts of Chemistry) | Small slip | "17th century" chhapa (tasveer; PDF ne "th" chhoda); I-tsing 7vi sadi mein aaye. "minimum" (minium), "power" (powder), "dying" (dyeing) bhi chhape. |
| Chemistry 1 (Some Basic Concepts of Chemistry) | Small slip | "1250 − 75.5 = 1074.5" chhapa (tasveer); 175.5 hona chahiye, jawab sahi. |
| Chemistry 1 (Some Basic Concepts of Chemistry) | Small slip | Dalton (1776–1884) page 16 par chhapa (tasveer); page 3 par sahi 1766–1844. |
| Chemistry 1 (Some Basic Concepts of Chemistry) | Small slip | "The Kelvin, symbol k" chhapa (tasveer); K hona chahiye. "zeta" (zetta). |
| Chemistry 1 (Some Basic Concepts of Chemistry) | Small slip | "a-tomio" chhapa (tasveer); Greek shabd atomos. |
| Chemistry 1 (Some Basic Concepts of Chemistry) | Our mistake | Kitaab mein "38.64" aur "±1" chhape hain (tasveer); PDF ne "38..64" aur "+1" padha. Hamari galti. |
| Chemistry 1 (Some Basic Concepts of Chemistry) | Real error | Exercise 1.24 mein "N₂ + H₂ → 2NH₃" chhapa (tasveer se pakka); santulit nahi. |
| Chemistry 1 (Some Basic Concepts of Chemistry) | Dated | Pt-Ir kilogram wala box 2019 se pehle ka; usi chapter ki Table 1.2 nayi paribhasha deti hai. |
| Chemistry 1 (Some Basic Concepts of Chemistry) | Simplification, not an error | Kram ki baat; galti nahi. |
| Chemistry 1 (Some Basic Concepts of Chemistry) | Too small to call an error | 3.864 × 10¹⁴ scientific notation ke hisaab wale hisse mein hai; wahan rounding zaroori nahi. Galti kehna zyada tha. |
| Chemistry 2 (Structure of Atom) | Small slip | "Milikan" ek jagah. |
| Chemistry 2 (Structure of Atom) | Our mistake | Tasveer dobara dekhi: d_z² ka chhalla bana hai, d_x²−y² ke lobe axes par hain, 2s ke dot plot mein node dikhta hai, p ke lobe nodal plane par milte hain (yahi aam chitra hai). Hamara daava galat tha. |
| Chemistry 2 (Structure of Atom) | Real error | Table 2.2 mein K = 2.25 eV (tasveer), yaani ν₀ = 5.44 × 10¹⁴ Hz; text kehta hai ν₀ = 5.0 × 10¹⁴ Hz aur peeli roshni (2.11–2.15 eV) electron nikaalti hai. Dono saath sahi nahi. |
| Chemistry 2 (Structure of Atom) | Dated | 112–118 sab ke naam 2010–2016 tak rakhe ja chuke. |
| Chemistry 2 (Structure of Atom) | Simplification, not an error | "Proportional" dheela shabd; KE frequency ke saath seedhi rekha mein badhti hai (ν₀ se). Script sahi kahegi. |
| Chemistry 2 (Structure of Atom) | Too small to call an error | "Around 10¹⁵ Hz" sirf andaze ka kram (order) hai; 4–7.5 × 10¹⁴ usi ke paas. Galti kehna zyada tha. |
| Chemistry 3 (Classification of Elements and Periodicity in Properties) | Small slip | "114 elements" aur usi chapter mein "118 tak, sab ke naam" — purani line reh gayi. |
| Chemistry 3 (Classification of Elements and Periodicity in Properties) | Small slip | "Ununnillium", "Unununnium" chhape (tasveer); sahi Ununnilium, Unununium; Roentgenium. |
| Chemistry 3 (Classification of Elements and Periodicity in Properties) | Small slip | "Pauling ... in 1922" chhapa (tasveer); unka electronegativity scale 1932 mein aaya. |
| Chemistry 3 (Classification of Elements and Periodicity in Properties) | Our mistake | Footnote ki paribhasha IUPAC Gold Book ki "isoelectronic" paribhasha se milti hai; text doosre arth (barabar electron) mein. Do arth hain, galti nahi. |
| Chemistry 4 (Chemical Bonding and Molecular Structure) | Small slip | Ek hi bandh ke maan alag-alag jagah alag (199/198 pm aadi). |
| Chemistry 4 (Chemical Bonding and Molecular Structure) | Small slip | "planer" (planar). |
| Chemistry 5 (Thermodynamics) | Small slip | Problem 5.4 "1 mol" leta hai, par Problem 5.2 ke 2 L, 10 atm, 298 K se 0.818 mol aata hai. |
| Chemistry 5 (Thermodynamics) | Small slip | ΔU ki ikai "kJK⁻¹" chhapi (tasveer); kJ hona chahiye. Problem 5.6 ke kalpanik ankon se graphite −248 aata hai, asli −393.5. |
| Chemistry 5 (Thermodynamics) | Real error | "H₂ + Br₂ → 2HBr; −178.3" upar wali CaO line ka maan dohraaya; kitaab ke apne ΔfH(HBr) se −72.8 aata hai. |
| Chemistry 5 (Thermodynamics) | Real error | Butane −2658 ke saath H₂O(l) chhapa (tasveer); NIST −2877.5 (−2658 bhaap wala maan). Glucose "(g)" chhapa (tasveer). Benzene ulatne par "−3267.0" chhapa (tasveer), hona +3267. |
| Chemistry 5 (Thermodynamics) | Real error | Kitaab: NO₂ aur CS₂ banna "endothermic yet spontaneous". Dono ka ΔfG° dhanatmak (+51.3, +65 kJ/mol): 298 K par spontaneous nahi. |
| Chemistry 5 (Thermodynamics) | Real error | Problem 5.14 ka "−763.8 kJ mol⁻¹" chhapa (tasveer); hisaab se lagbhag −0.80 kJ (−796 J). |
| Chemistry 5 (Thermodynamics) | Too small to call an error | 163,229 bamukabla 163000: rounding. |
| Chemistry 5 (Thermodynamics) | Too small to call an error | log 1.333 = 0.1248, chhapa 0.1239: bahut chhota. |
| Chemistry 6 (Equilibrium) | Small slip | "Maximillian" (Maximilian). |
| Chemistry 6 (Equilibrium) | Small slip | "4x² = 1.44 − x" chhapa (tasveer); agli line sahi (1.44 − 3x). |
| Chemistry 6 (Equilibrium) | Small slip | "Three steps" likha, paanch diye. |
| Chemistry 6 (Equilibrium) | Real error | Problem 6.5 mein Kp = 0.033 chhapa (tasveer); 3.75 × 10⁻⁶ × 88.83 = 3.33 × 10⁻⁴. |
| Chemistry 6 (Equilibrium) | Real error | "[Co(H₂O)₆]³⁺" chhapa (tasveer); gulabi complex cobalt(II), 2+; charge santulit nahi. ΔH ke do maan (−92.38, −91.8) alag jagah. |
| Chemistry 6 (Equilibrium) | Real error | Faraday "never had any assistant": Charles Anderson 1827 se 1866 tak unke sahayak rahe (Royal Institution). "Declined all honours": Royal Medal (1835), Copley Medal (1838) liye. "Greenhouse effect" naam pehli baar Nils Ekholm ne 1901 mein likha. |
| Chemistry 6 (Equilibrium) | Real error | Problem 6.21: antilog(−9.7) = 2.0 × 10⁻¹⁰, chhapa 1.67 × 10⁻¹⁰; isse Kb, pKb bhi galat. HF ke teen Ka maan ek hi unit mein. |
| Chemistry 6 (Equilibrium) | Real error | Problem 6.27: Ni(OH)₂ ki S = 7.9 × 10⁻⁶ M, chhapa 0.58 × 10⁻⁴; "6 × 0⁻¹⁷" chhapa (tasveer). Nateeja (Ni(OH)₂ zyada ghulta hai) sahi. |
| Chemistry 6 (Equilibrium) | Too small to call an error | 310 K par 6.78 exercise ka sahi jawab hai; text 298 K ki baat karta hai. Takraav nahi. |
| Chemistry 7 (Redox Reactions) | Small slip | "Now reaction takes place" — "No reaction" hona chahiye (thodi der baad wahi kaha). |
| Chemistry 7 (Redox Reactions) | Small slip | "Table 8.1" (purana number), Table 7.1 hai. |
| Chemistry 7 (Redox Reactions) | Real error | Period 3 ki table mein +7 ke liye "HClO" (tasveer); hona HClO₄. |
| Chemistry 7 (Redox Reactions) | Real error | Exercise 7.14 (charge) aur 7.17(b) (sulphur) santulit nahi (tasveer se pakka). |
| Chemistry 8 (Organic Chemistry: Some Basic Principles and Techniques) | Small slip | Purana paragraph reh gaya: "organic reactions mein ion nahi bante" — abhi abhi polar reactions padhaye. |
| Chemistry 8 (Organic Chemistry: Some Basic Principles and Techniques) | Small slip | Fig. 8.8 caption: "temperature below its vapour pressure" — shabd ki chook. |
| Chemistry 9 (Hydrocarbons) | Small slip | Naam likhne ka andaaz unit 8 se alag; "Kharash" (Kharasch); "Unit 12" purana hawala. |
| Chemistry 9 (Hydrocarbons) | Small slip | Summary mein chhota takraav. |

## Geography

| Chapter | Class | Note |
|---|---|---|
| Geography (Bharat) 1 (India — Location) | Real error | Mile box mein "(1.584 km)" aur "72,960 inches" chhape (tasveer); 1 mile = 1.609 km, 1 nautical mile = 72,913 inch; 12 nautical mile = 22.2 km, kitaab 21.9. |
| Geography (Bharat) 1 (India — Location) | Sources differ | USA ke time zone kitne: ginti par nirbhar (4, 6 ya 9); kitaab 7 kehti hai. |
| Geography (Bharat) 2 (Structure and Physiography) | Small slip | Arunachal mein "southwest to the northwest" — dakshin-paschim se uttar-poorv hona chahiye. |
| Geography (Bharat) 2 (Structure and Physiography) | Real error | "Minicoy sabse bada, 453 sq km": Lakshadweep prashasan ke hisaab se Minicoy 4.80 sq km, Andrott 4.90 sabse bada; poora kshetra lagbhag 32 sq km. |
| Geography (Bharat) 3 (Drainage System) | Small slip | Spelling ("Kogadu", "Affluents"). |
| Geography (Bharat) 3 (Drainage System) | Small slip | Spelling ("Kogadu", "Affluents"). |
| Geography (Bharat) 4 (Climate) | Real error | "55°C occasionally": Bharat ka sabse zyada darj taapmaan 51.0°C (Phalodi, 2016, IMD). "Jaisalmer 9 cm se kam": district ka saamaanya 181 mm (CGWB). |
| Geography (Bharat) 4 (Climate) | Real error | El Niño ulta likha: "garam dhaara ko thandi Peru dhaara hata deti hai" (text); asal mein thande paani ki jagah garam paani aata hai. Monsoon ki tareekhen 2020 mein IMD ne badli (purani). |
| Geography (Bharat) 4 (Climate) | Real error | Thiruvananthapuram January ka "mean maximum 21°C" chhapa (tasveer); January ka mean hi lagbhag 27.5°C hai, mean max isse kam nahi ho sakta. |
| Geography (Bharat) 4 (Climate) | Dated | "125 cm" purana; IMD saamaanya 116 cm (1971–2020). Brahmaputra ghaati 200 cm wala vaakya bhi aapas mein takraata hai. |
| Geography (Bharat) 4 (Climate) | Dated | 64% kheti par nirbhar (ab lagbhag 43–46%); IPCC 2001 ke anumaan (ab AR6). |
| Geography (Bharat) 4 (Climate) | Dated | 64% kheti par nirbhar (ab lagbhag 43–46%); IPCC 2001 ke anumaan (ab AR6). |
| Geography (Bharat) 4 (Climate) | Simplification, not an error | ITCZ "bhumadhya rekha par", phir khisakta hai: dheela; galti nahi. |
| Geography (Bharat) 4 (Climate) | Simplification, not an error | Do naam ek hi samay ke liye; galti nahi. |
| Geography (Bharat) 4 (Climate) | Sources differ | Mawsynram "duniya mein sabse zyada": WMO ise Asia ka record maanta hai; duniya ka record vivaadit. |
| Geography (Bharat) 5 (Natural Vegetation) | Small slip | "Uttaranchal" (2007 se Uttarakhand; usi chapter ki Table 5.1 mein Uttarakhand). 2,225–3,048 m feet se badla hua ank (galti nahi). "Sirf 1,500 m" dheela (Anamudi 2,695 m). |
| Geography (Bharat) 5 (Natural Vegetation) | Dated | "Do Ramsar sites" bahut purana (ab 100 se zyada; official soochi se pakka karna). Ramsar UN ki sandhi nahi (chhoti). |
| Geography (Bharat) 5 (Natural Vegetation) | Dated | Prajatiyon ka % aur national park/sanctuary ginti purani (MoSPI EnviStats 2022). |
| Geography (Bharat) 6 (Natural Hazards and Disasters) | Small slip | Numbering "(vi)" (iv) ki jagah; cyclone ki shart mein samudra ka taapmaan nahi. |
| Geography (Bharat) 6 (Natural Hazards and Disasters) | Small slip | "Vulnerability" sawaal mein poocha, text mein samjhaya nahi. |
| Geography (Bharat) 6 (Natural Hazards and Disasters) | Small slip | "vertical wind wedge" — "wind shear" hona chahiye. |
| Geography (Bharat) 6 (Natural Hazards and Disasters) | Real error | "Earth Summit ... 1993" (text); Rio Earth Summit June 1992 mein hua. Hyogo, Sendai framework nahi (purani). "lightening". |
| Geography (Bharat) 6 (Natural Hazards and Disasters) | Real error | "Indian plate 1 cm prati varsh": USGS ke hisaab se takkar ke baad lagbhag 4–5 cm/varsh. Paanch zone: ab IS 1893 (2016) ke chaar zone (2025 ka chhe zone wala code March 2026 mein waapas liya gaya). |
| Geography (Bharat) 6 (Natural Hazards and Disasters) | Real error | "Tsunami ki raftaar uthle paani mein zyada" (text) ulta hai: raftaar √(g·d), gehre paani mein tez. 2004 mein "3 lakh se zyada" maut: lagbhag 2.28 lakh (USGS). |
| Geography (Bharat) 6 (Natural Hazards and Disasters) | Real error | "Jaisalmer, Barmer 90 mm se kam": Jaisalmer saamaanya 181 mm (CGWB); chapter 4 wali galti dohraayi. Sookhe ke aankde aapas mein mel nahi khaate. |
| Geography (Bharat) 6 (Natural Hazards and Disasters) | Dated | "Disaster Management Bill, 2005" December 2005 mein Act ban gaya. |
| Geography (Bharat) 6 (Natural Hazards and Disasters) | Simplification, not an error | Glossary: jet stream "westerly" aam taur par sahi; easterly jet apvaad. Galti kehna zyada. |
| Geography (Bharat) 6 (Natural Hazards and Disasters) | Simplification, not an error | Glossary ka "depression" temperate ke liye; dheela. |
| Geography (Bhautik) 1 (Geography as a Discipline) | Small slip | Ek vaakya do baar. |
| Geography (Bhautik) 2 (The Origin and Evolution of the Earth) | Small slip | Purana chapter number. |
| Geography (Bhautik) 2 (The Origin and Evolution of the Earth) | Real error | "Taaron ka banna 5–6 arab saal pehle" (text): pehle taare 13 arab saal se pehle bane, aaj bhi bante hain; Suraj 4.6 arab saal pehle. |
| Geography (Bhautik) 2 (The Origin and Evolution of the Earth) | Real error | "Pehle teen minute mein pehla atom bana", phir "3 lakh saal baad" atom bane: pehle minute mein nucleus bane, atom lagbhag 3.8 lakh saal baad. |
| Geography (Bhautik) 3 (Interior of the Earth) | Small slip | Shabd ki chook: andar thanda hone wala magma (lava nahi); dharti tak pahunchne wala patthar meteorite (meteor nahi). |
| Geography (Bhautik) 3 (Interior of the Earth) | Small slip | Shabd ki chook: andar thanda hone wala magma (lava nahi); dharti tak pahunchne wala patthar meteorite (meteor nahi). |
| Geography (Bhautik) 3 (Interior of the Earth) | Real error | "Jitna ghana padarth, utni tez lehar" (text): raftaar √(modulus/ghanatva); core–mantle seema par ghanatva badhta hai par P lehar dheemi hoti hai. |
| Geography (Bhautik) 4 (Distribution of Oceans and Continents) | Small slip | Naam ki spelling (Gondawana, New Guiana, Rakinyoma aadi). "Java T rench" PDF ki spacing ho sakti hai. |
| Geography (Bhautik) 4 (Distribution of Oceans and Continents) | Real error | "1,000 fathom line" (text); Bullard (1965) ne 500 fathom (lagbhag 900 m) par milaya. |
| Geography (Bhautik) 4 (Distribution of Oceans and Continents) | Real error | "Ghana mein source rock bilkul nahi" (text): Ghana mein khud duniya ke samriddh sone ke bhandar hain (Ashanti/Obuasi). |
| Geography (Bhautik) 4 (Distribution of Oceans and Continents) | Real error | "Alpine-Himalaya mein gehre bhookamp" (text): gehre bhookamp (700 km tak) Pacific ke trench mein; Himalaya ke zyadatar uthle (USGS). |
| Geography (Bhautik) 4 (Distribution of Oceans and Continents) | Real error | "Australia ke poorv mein spreading ridge" (text): wahan seema mukhyatah takraav wali (Tonga, Kermadec trench) aur transform hai. |
| Geography (Bhautik) 4 (Distribution of Oceans and Continents) | Dated | "3,200 million saal" purana; sabse purani chattaan lagbhag 4,000 million saal (Acasta Gneiss). |
| Geography (Bhautik) 4 (Distribution of Oceans and Continents) | Simplification, not an error | "Lemurs occur in India..." Lemuria wale purane vichaar ka varnan hai (us samay loris bhi lemur gine jaate the). Script "lemur jaise primates" kahegi. |
| Geography (Bhautik) 4 (Distribution of Oceans and Continents) | Too small to call an error | "Chhe bhoo-bhaag" mein Bharat bhi gina hai (us samay dakshin golardh mein tha). Galti kehna zyada tha. |
| Geography (Bhautik) 5 (Geomorphic Processes) | Small slip | "Hundreds and thousands of years": bhoo-aakriti lakhon-karodon saal mein banti hai. |
| Geography (Bhautik) 5 (Geomorphic Processes) | Small slip | Purane hawale / hataye gaye hisson ke nishaan. |
| Geography (Bhautik) 5 (Geomorphic Processes) | Small slip | Purane hawale / hataye gaye hisson ke nishaan. |
| Geography (Bhautik) 5 (Geomorphic Processes) | Small slip | Purane hawale / hataye gaye hisson ke nishaan. |
| Geography (Bhautik) 5 (Geomorphic Processes) | Small slip | Purane hawale / hataye gaye hisson ke nishaan. |
| Geography (Bhautik) 5 (Geomorphic Processes) | Small slip | "Shear stress (separating forces)": shear sarakne wala bal hai, alag karne wala tensile. |
| Geography (Bhautik) 5 (Geomorphic Processes) | Small slip | "inferior plant bodies like mosses and lichens" aur bacteria ko paudha kehna: purane shabd. |
| Geography (Bhautik) 5 (Geomorphic Processes) | Simplification, not an error | Gradation ki paribhasha dheeli; exercise ke do jawab ban sakte hain. |
| Geography (Bhautik) 5 (Geomorphic Processes) | Simplification, not an error | "Jaiv-vividhata mool roop se jungle ka nateeja" zyada pakki baat; dheela. |
| Geography (Bhautik) 6 (Landforms and their Evolution) | Real error | Point bar "concave side" par (text), agle page par sahi: jamaav convex kinare par. |
| Geography (Bhautik) 6 (Landforms and their Evolution) | Real error | "Alps ki sabse oonchi choti Matterhorn" (text): sabse oonchi Mont Blanc (lagbhag 4,806 m); Matterhorn 4,478 m. |
| Geography (Bhautik) 6 (Landforms and their Evolution) | Dated | "Uttaranchal" (2007 se Uttarakhand). |
| Geography (Bhautik) 6 (Landforms and their Evolution) | Simplification, not an error | Shabdon ki baareekiyan (cut bank, doline). |
| Geography (Bhautik) 6 (Landforms and their Evolution) | Simplification, not an error | Shabdon ki baareekiyan (cut bank, doline). |
| Geography (Bhautik) 7 (Composition and Structure of Atmosphere) | Small slip | Lapse rate "165 m par 1°C" (6.1/km) bamukabla chapter 8 ka 6.5/km. |
| Geography (Bhautik) 7 (Composition and Structure of Atmosphere) | Small slip | Thermosphere aur ionosphere mila diye. |
| Geography (Bhautik) 7 (Composition and Structure of Atmosphere) | Simplification, not an error | "120 km par oxygen nagany": wahan sab gas kam hain; anupaat mein oxygen (atom roop) kaafi hai. Exam ka jawab 120 km; script dhyan se kahegi. |
| Geography (Bhautik) 7 (Composition and Structure of Atmosphere) | Simplification, not an error | Tropopause naam ki vyakhya dheeli. |
| Geography (Bhautik) 8 (Solar Radiation, Heat Balance and Temperature) | Small slip | "Figure 9.2" (purana number), Fig. 8.2. |
| Geography (Bhautik) 8 (Solar Radiation, Heat Balance and Temperature) | Real error | "51 units terrestrial radiation ke roop mein" (text): unme 9 convection aur 19 latent heat hain, radiation nahi. |
| Geography (Bhautik) 8 (Solar Radiation, Heat Balance and Temperature) | Dated | Albedo 35% purana anumaan; satellite se lagbhag 29–30%. |
| Geography (Bhautik) 8 (Solar Radiation, Heat Balance and Temperature) | Simplification, not an error | Tareeka maan kar chalta hai ki May sabse garam; dheela. |
| Geography (Bhautik) 9 (Atmospheric Circulation and Weather Systems) | Real error | "Coriolis ne 1844 mein bataya" (text): unhone 1835 mein likha aur September 1843 mein unki mrityu ho gayi (Britannica). |
| Geography (Bhautik) 9 (Atmospheric Circulation and Weather Systems) | Real error | "Coriolis bal latitude ke kone ke seedhe anupaat mein" (text): yeh sin(latitude) ke anupaat mein hai. |
| Geography (Bhautik) 9 (Atmospheric Circulation and Weather Systems) | Real error | "Coriolis bal pressure gradient bal ke lambvat" (text): yeh hawa ki gati ke lambvat hai; santulan mein pressure gradient ke ulta. |
| Geography (Bhautik) 9 (Atmospheric Circulation and Weather Systems) | Simplification, not an error | 150–250 km aur 600–1200 km shayad toofan ke alag hisse; script saaf karegi. |
| Geography (Bhautik) 10 (Water in the Atmosphere) | Real error | Fog aur mist ko drishyata se paribhashit kiya (fog ghana), phir kaha mist mein zyada nami, fog "sookha": aapas mein takraav. |
| Geography (Bhautik) 10 (Water in the Atmosphere) | Real error | Cumulus "4,000–7,000 m": WMO cloud atlas ke hisaab se cumulus ka aadhar neeche ke star (2 km tak) mein. |
| Geography (Bhautik) 10 (Water in the Atmosphere) | Real error | Ole (hail) ka varnan asal mein sleet ka hai; ole cumulonimbus ke andar oopar-neeche hokar parat-dar-parat bante hain (chapter 9 bhi yahi kehta hai). |
| Geography (Bhautik) 11 (World Climate and Climate Change) | Small slip | Spelling (Millankovitch, Pinatoba, El Cion aadi). |
| Geography (Bhautik) 11 (World Climate and Climate Change) | Small slip | Table 11.1 ka hawala; naksha ab kitaab mein nahi. |
| Geography (Bhautik) 11 (World Climate and Climate Change) | Real error | "500–300 million saal: Cambrian, Ordovician, Silurian" (text): ye kaal lagbhag 539–419 million saal; Ordovician ke ant mein himyug bhi tha. |
| Geography (Bhautik) 11 (World Climate and Climate Change) | Dated | Al Aziziyah 58°C ko WMO ne 2012 mein radd kiya; record 56.7°C (Death Valley, 1913). |
| Geography (Bhautik) 11 (World Climate and Climate Change) | Dated | "1990s sabse garam", "1940 ke baad garmi dheemi": 2000 ke aas-paas ki baat. |
| Geography (Bhautik) 11 (World Climate and Climate Change) | Dated | "CO₂ 20–50 saal mein adjust": purani IPCC ritiyon mein ek seema; aaj IPCC kehta hai iska ek hissa sadiyon-hazaar saal rehta hai. |
| Geography (Bhautik) 11 (World Climate and Climate Change) | Dated | Kyoto ke baad Paris (2015); 2024 sabse garam saal (WMO). |
| Geography (Bhautik) 11 (World Climate and Climate Change) | Dated | Kyoto ke baad Paris (2015); 2024 sabse garam saal (WMO). |
| Geography (Bhautik) 11 (World Climate and Climate Change) | Simplification, not an error | "GHG mein sabse zyada CO₂": jal-vaashp sabse zyada hai; kitaab "chinta wali gas" ki baat kar rahi hai. Dheela. |
| Geography (Bhautik) 11 (World Climate and Climate Change) | Too small to call an error | Sunspot wali baat kitaab "kuch meteorologists ke anusaar" kehti hai aur khud likhti hai ki nateeje pakke nahi. Galti kehna zyada tha; aaj ka vigyan alag maanta hai. |
| Geography (Bhautik) 12 (Water (Oceans)) | Small slip | Paanch mahasagar ginaye, phir "four large oceans". |
| Geography (Bhautik) 12 (Water (Oceans)) | Real error | "Saur mandal mein kahin aur paani nahi" (text): Mangal ke dhruv, Chandrama ke gaddhe, Europa, Enceladus, dhoomketu — barf ya paani hai. |
| Geography (Bhautik) 12 (Water (Oceans)) | Real error | "91% paani samudra mein" (text): USGS ke hisaab se lagbhag 96.5%. |
| Geography (Bhautik) 12 (Water (Oceans)) | Real error | "Samudra satah ka ausat 27°C" (text): kitaab ke apne latitude ke maan (22, 14, 0°C) aur golardh ausat (19, 16°C) se mel nahi; vaishvik ausat isse kaafi kam hai, 27°C garam patti ka maan hai. |
| Geography (Bhautik) 12 (Water (Oceans)) | Real error | "Garmi neeche convection se jaati hai" (text): oopar se garam paani halka hota hai aur oopar rehta hai; neeche hawa aur lehron ke mishran se jaati hai. |
| Geography (Bhautik) 12 (Water (Oceans)) | Real error | "Lake Van 330‰, Dead Sea 238‰" (text): Lake Van lagbhag 23‰, Dead Sea lagbhag 337‰. |
| Geography (Bhautik) 12 (Water (Oceans)) | Dated | 57 deeps, 10,000 seamounts purani ginti. |
| Geography (Bhautik) 13 (Movements of Ocean Water) | Small slip | Fundy box: 15–16 m kaha, hisaab mein 14.4 m liya; "bulge" range ke liye. |
| Geography (Bhautik) 13 (Movements of Ocean Water) | Real error | "Chandrama ka aakarshan suraj se do guna se zyada" (text): aakarshan lagbhag 180 guna kam hai; jwaar-bal (tidal force) lagbhag 2.2 guna (code se hisaab). |
| Geography (Bhautik) 13 (Movements of Ocean Water) | Dated | Durgaduani tidal project (3.75 MW) kharche ki wajah se chhod diya gaya (Mongabay, 2021). |
| Geography (Bhautik) 13 (Movements of Ocean Water) | Simplification, not an error | Lehar kinare par "ghharshan" se dheemi: mukhya kaaran gehraai (√gh); kitaab ka saral roop aam hai. Tootne ki shart bhi saral. |
| Geography (Bhautik) 13 (Movements of Ocean Water) | Simplification, not an error | Perihelion par jwaar "bahut zyada": asar kuch hi pratishat (code se); zyada pakki baat. |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Small slip | "Figure 14.5" (hai hi nahi) aur "Figure 14.1" (shola photo); hotspot naksha Fig. 14.4. |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Small slip | Prajati ki "half-life" galat shabd (ausat aayu). |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Small slip | "Pichhle chapter mein ecosystem" — woh chapter hata diya gaya. |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Real error | "Tropics: zameen ka chauthai, aabadi ka teen-chauthai" (text): kshetra lagbhag 40% (sin 23.4°, code se), aabadi lagbhag 40% (James Cook University). |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Real error | "Wild Life Act 1972 ke tahat biosphere reserve ghoshit" (text): biosphere reserve UNESCO ke MAB karyakram aur kendra ki yojana se; Act mein national park aur sanctuary hain. |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Real error | "IUCN ne hotspots pehchane" (text): hotspot ka vichaar Norman Myers (1988) ka, Conservation International ne apnaya; paribhasha mein khatre ki shart (70% kshetra khoya) bhi hai. |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Dated | Prajatiyon ki ginti: aaj ka anumaan lagbhag 87 lakh (Mora 2011). |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Dated | "Indira Gandhi National Park, Annamalai" ab Anamalai Tiger Reserve. |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Dated | IUCN ke "teen varg" (rare sahit) 1994 se badal gaye; ab CR, EN, VU aadi. |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Dated | CBD ab 196 sadasya; 2022 ka Kunming–Montreal framework. |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Dated | "12 megadiversity desh": Conservation International ne 1998 mein 17 ginaye. |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Simplification, not an error | Weathering mantle "jaiv-vividhata ka aadhar": zyada pakki baat (chapter 5 jaisi). |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Simplification, not an error | "2.5–3.5 arab saal" vikas: jeevan 3.5 arab saal se zyada purana; dheela. |
| Geography (Bhautik) 14 (Biodiversity and Conservation) | Too small to call an error | Madagascar "lagbhag 85%": paudhe 82%, reedh wale jeev 90% — kareeb hi hai. |

## Biology

| Chapter | Class | Note |
|---|---|---|
| Biology 2 (Biological Classification) | Real error | "Vibrium (pl.: vibrio)" (text): genus Vibrio; comma jaisa jeevanu vibrio. |
| Biology 2 (Biological Classification) | Real error | "Chemosynthetic bacteria nitrates ko oxidise karte hain" (text): nitrate pehle se poora oxidised hai; ammonia aur nitrite oxidise hote hain. |
| Biology 2 (Biological Classification) | Real error | "Golden algae (desmids)" (text): desmids hari algae hain. |
| Biology 2 (Biological Classification) | Simplification, not an error | "Host ko maar dete hain": aksar, hamesha nahi (lysogeny). Dheela. |
| Biology 4 (Animal Kingdom) | Small slip | "Antedon (Sea lily)" (text): Antedon feather star hai (bina danthal ka crinoid); sea lily danthal wale. |
| Biology 4 (Animal Kingdom) | Real error | "Saare cyclostomes machhliyon par ectoparasite" (text): hagfish (Myxine) murda khane wale hain. Migration wali baat sirf lamprey par. Summary mein mollusc ke saath chitin wali line (arthropod ki). "Reptiles mein bahari kaan ka chhed nahi" (text): kai chhipkaliyon mein hota hai. Naam: Bangarus (Bungarus). |
| Biology 4 (Animal Kingdom) | Simplification, not an error | Table 4.1 "non-chordates mein gill slits nahi", par hemichordates mein hain: aam niyam ka apvaad. |
| Biology 5 (Morphology of Flowering Plants) | Small slip | Peter Raven ka pad galat likha (Missouri Botanical Garden ke director the). |
| Biology 5 (Morphology of Flowering Plants) | Small slip | "obligately placed" (obliquely): ek shabd se arth badla. |
| Biology 5 (Morphology of Flowering Plants) | Real error | "Aam aur nariyal monocarpellary ovary se" (text): nariyal ki ovary tricarpellary hai (teen mein se ek beej banta hai). |
| Biology 5 (Morphology of Flowering Plants) | Simplification, not an error | "Half inferior" kitaab ka shabd; kai kitaabein perigynous ko superior maanti hain. |
| Biology 6 (Anatomy of Flowering Plants) | Real error | "Endodermis ki tangential aur radial deewaron par Casparian strip" (text): strip radial aur transverse (anticlinal) deewaron par hoti hai, tangential par nahi. |
| Biology 7 (Structural Organisation in Animals) | Real error | Frog ke Summary mein "single circulation"; usi kitaab ka chapter 15 amphibians ko "incomplete double circulation" kehta hai. |
| Biology 8 (Cell: The Unit of Life) | Small slip | Bacteria text mein 3–5 µm, Fig. 8.2 mein 1–2 µm. |
| Biology 8 (Cell: The Unit of Life) | Small slip | Shabd ki chook ("briefly" ki jagah freely; grana "or" intergranal thylakoids). |
| Biology 8 (Cell: The Unit of Life) | Small slip | Shabd ki chook ("briefly" ki jagah freely; grana "or" intergranal thylakoids). |
| Biology 8 (Cell: The Unit of Life) | Small slip | Summary: plastids "sirf paudhon mein"; text euglenoids mein bhi kehta hai. |
| Biology 8 (Cell: The Unit of Life) | Simplification, not an error | Prokaryote ribosome "plasma membrane se jude": zyadatar cytoplasm mein mukt. Dheela. |
| Biology 8 (Cell: The Unit of Life) | Simplification, not an error | "Dark reactions" naam (chapter 11 khud ise bhatkane wala kehta hai). |
| Biology 9 (Biomolecules) | Small slip | Section 9.10 ka hawala; ab hai nahi. |
| Biology 9 (Biomolecules) | Small slip | Summary: "5 types of nucleotides" — paanch bases hain. |
| Biology 10 (Cell Cycle and Cell Division) | Small slip | "apical and lateral cambium": apical meristem hota hai, cambium lateral. |
| Biology 10 (Cell Cycle and Cell Division) | Small slip | Haploid mitosis "kuch nichle paudhon mein" bamukabla "paudhon mein haploid aur diploid dono". |
| Biology 10 (Cell Cycle and Cell Division) | Small slip | "Jude hue chromosome homologous kehlate hain": homologous gene ki wajah se hote hain; jodi bivalent kehlaati hai. |
| Biology 10 (Cell Cycle and Cell Division) | Real error | "Paudhon aur jaanwaron mein meiosis se gametes" (text): paudhon mein meiosis se spores bante hain, gametes baad mein mitosis se. |
| Biology 10 (Cell Cycle and Cell Division) | Simplification, not an error | Saral roop. |
| Biology 11 (Photosynthesis in Higher Plants) | Small slip | "xanthophylls aur carotenoids" chromatogram par: xanthophyll khud carotenoid hai; chautha band carotenes. |
| Biology 11 (Photosynthesis in Higher Plants) | Small slip | C4 mein photorespiration "hota hi nahi" bamukabla "kam karta hai" (sahi: bahut kam). |
| Biology 11 (Photosynthesis in Higher Plants) | Real error | "Autotrophic nutrition sirf paudhon mein" (text): chapter 2 hi autotrophic bacteria padhata hai. |
| Biology 11 (Photosynthesis in Higher Plants) | Real error | "Radioisotopic techniques se siddh" (text): Ruben–Kamen (1941) ne ¹⁸O (sthir isotope, radioactive nahi) liya. |
| Biology 11 (Photosynthesis in Higher Plants) | Real error | Summary: "NAD forming NADH" aur stroma mein "chemosynthetic pathway" (text): NADP⁺ → NADPH, aur stroma mein Calvin cycle. |
| Biology 11 (Photosynthesis in Higher Plants) | Dated | "Photorespiration ka kaam pata nahi": ab zehreele phosphoglycolate ko hataana maana jaata hai. |
| Biology 11 (Photosynthesis in Higher Plants) | Dated | CO₂ "0.03–0.04%": ab lagbhag 0.042% (NOAA, 2026). |
| Biology 11 (Photosynthesis in Higher Plants) | Sources differ | "Greater redox potential": kitaab redox potential ko urja ki oonchai ki tarah bolti hai; E° ki paripati mein upar wala acceptor zyada negative. Paripati ka sawaal; aapke chapter 11 wale faisle mein pehle se. |
| Biology 11 (Photosynthesis in Higher Plants) | Sources differ | Priestley (aam taur par 1771–72) aur Sachs (1860s) ki tareekhen srot mein alag. |
| Biology 11 (Photosynthesis in Higher Plants) | Sources differ | Priestley (aam taur par 1771–72) aur Sachs (1860s) ki tareekhen srot mein alag. |
| Biology 12 (Respiration in Plants) | Small slip | "4 H⁺ per ATP" aur "3 ATP per NADH" saath mein mel nahi khaate (10 H⁺/4 = 2.5). |
| Biology 12 (Respiration in Plants) | Small slip | "Pehle sab glucose bante hain" bamukabla fructose seedhe glycolysis mein. |
| Biology 12 (Respiration in Plants) | Small slip | "Fatty acid, tripalmitin": tripalmitin fat (triglyceride) hai. |
| Biology 12 (Respiration in Plants) | Small slip | "FAD⁺" chhapa (tasveer); FAD hona chahiye. |
| Biology 12 (Respiration in Plants) | Real error | "Glucose aur fructose dono se glucose-6-phosphate" (text): fructose se fructose-6-phosphate banta hai. |
| Biology 12 (Respiration in Plants) | Simplification, not an error | "Saat pratishat se kam" lagbhag; dheela. |
| Biology 12 (Respiration in Plants) | Simplification, not an error | "Aath NADH" sirf mitochondria wale; dheela. |
| Biology 13 (Plant Growth and Development) | Small slip | "Indeterminate or determinate" — determinate samjhaya nahi. |
| Biology 13 (Plant Growth and Development) | Small slip | "respiratory climactic" (climacteric). |
| Biology 13 (Plant Growth and Development) | Small slip | Photoperiodism ka vaada; section hata, par exercises poochhte hain. |
| Biology 13 (Plant Growth and Development) | Small slip | Vriddhi ke charan "lag, log, senescent" bamukabla figure ka "stationary". |
| Biology 13 (Plant Growth and Development) | Real error | "Poshak tatva urja ka srot" (text): khanij tatva urja nahi dete; urja roshni aur shwasan se. |
| Biology 14 (Breathing and Exchange of Gases) | Real error | Corti box: "He died in the year 1888" (text); Corti ki mrityu 2 October 1876 (Würzburg vishvavidyalaya). |
| Biology 14 (Breathing and Exchange of Gases) | Real error | "Shuruaati bronchioles ko cartilage ke chhalle sahara dete hain" (text): bronchioles mein cartilage nahi hota. |
| Biology 14 (Breathing and Exchange of Gases) | Simplification, not an error | "Breathing commonly known as respiration": do arth; dheela. |
| Biology 14 (Breathing and Exchange of Gases) | Simplification, not an error | "O₂ ki bhoomika nagany": aam halaat ke liye theek; pahaad par O₂ sensor kaam karte hain. |
| Biology 14 (Breathing and Exchange of Gases) | Too small to call an error | Kitaab tulnatmak (zoology) dishayein leti hai: antero-posterior = sir se poonchh, dorso-ventral = peeth se pet; is arth mein sahi. Galti kehna zyada tha. |
| Biology 15 (Body Fluids and Circulation) | Small slip | Summary: tissue fluid ko hi "lymph" kaha. |
| Biology 15 (Body Fluids and Circulation) | Small slip | "AV bundle se bundle of His" (text): dono ek hi cheez. |
| Biology 15 (Body Fluids and Circulation) | Real error | "Teen muscular flaps (cusps)" (text): valve ke cusp fibrous (connective tissue) hote hain, muscle nahi. |
| Biology 15 (Body Fluids and Circulation) | Simplification, not an error | "Universal recipient" ke liye Rh bhi mel khaana chahiye; dheela. |
| Biology 16 (Excretory Products and their Elimination) | Small slip | Dialysis wala vaakya do baar. |
| Biology 16 (Excretory Products and their Elimination) | Real error | "1100–1200 ml khoon har minute filter hota hai" (text): itna khoon kidney se guzarta hai; filter lagbhag 125 ml/min hota hai. |
| Biology 16 (Excretory Products and their Elimination) | Real error | "Renin angiotensinogen ko angiotensin I aur aage angiotensin II mein" (text): angiotensin I se II ACE banata hai. |
| Biology 16 (Excretory Products and their Elimination) | Real error | "Transplant acute renal failure ka antim upaay" (text): transplant chronic, end-stage failure ke liye; acute aksar theek ho jaata hai. |
| Biology 16 (Excretory Products and their Elimination) | Dated | "Coiled cellophane tube": ab hollow-fibre dialyser. |
| Biology 17 (Locomotion and Movement) | Small slip | "myofilaments or myofibrils" (text) ek hi maana; Z line ko "elastic fibre"; A band mein actin bhi. |
| Biology 17 (Locomotion and Movement) | Small slip | "Har pasli sternum se judi" phir false/floating. |
| Biology 17 (Locomotion and Movement) | Dated | Lactic acid se thakaan: purana vichaar (Allen & Westerblad 2001). |
| Biology 17 (Locomotion and Movement) | Simplification, not an error | Muscle "40–50%" vazan: purushon mein lagbhag 40%, mahilaon mein 30% (Janssen 2000). Zyada pakki baat. |
| Biology 17 (Locomotion and Movement) | Simplification, not an error | "Meromyosin" exam ka shabd; sahi chitra ke saath rakhenge. |
| Biology 18 (Neural Control and Coordination) | Small slip | Summary aur exercises hataye gaye hisson ke baare mein poochhte hain. |
| Biology 18 (Neural Control and Coordination) | Small slip | "spiral cord", "autonomous" (text). |
| Biology 18 (Neural Control and Coordination) | Simplification, not an error | Resting potential ka shreya pump ko: saral roop; mukhya kaaran K⁺ ka risna. |
| Biology 19 (Chemical Coordination and Integration) | Real error | "Thyroid cancer se hyperthyroidism" (text): sabse aam kaaran Graves disease; cancer aam kaaran nahi (NIDDK). |
| Biology 19 (Chemical Coordination and Integration) | Real error | "Lambe samay ki zyada sugar se diabetes" (ulta kaaran; Summary sahi). Insulin ka mukhya nishana skeletal muscle (kitaab: hepatocytes, adipocytes). |
| Biology 19 (Chemical Coordination and Integration) | Real error | Progesterone "doodh nikalna" (asal mein uske girne se lactation shuru). Oestrogen se "oonchi awaaz" (asal mein testosterone awaaz bhaari karta hai). |
| Biology 19 (Chemical Coordination and Integration) | Real error | "JG cells erythropoietin banaate" (text): lagbhag 90% renal interstitial fibroblasts banaate; JG cells renin banaate. |
| Biology 19 (Chemical Coordination and Integration) | Dated | "Mental retardation", "deaf-mutism" purane shabd. |
| Biology 19 (Chemical Coordination and Integration) | Dated | GIP ka naya naam (glucose-dependent insulinotropic polypeptide). |
