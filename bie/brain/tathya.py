"""Facts, claims, qualifiers, history, sensitive words and misconceptions: the book's statements that need the writer's
care (books half A, part 4; registers R5, R7, R10, R11, R12, R16 and R18 of SAB.md 2d ii).

The 62 khakas (``docs/vision/khaka``) predicted 600 faults in 18 kinds. Some kinds already have their register: numbers
(``ank``, R2), ledgers (``hisaab``, R3), dated facts (``taaza``, R4) and names (``naam``, R6). This module holds the next
seven as data, each entry a statement as the book prints it (a pattern), what is right, the source, and the khaka that
found it. It calls no AI.

- ``tathya`` (R5): a fact the book states wrongly or loosely.
- ``dawa`` (R7): a claim that another chapter (or another subject) contradicts; ``taught`` says where.
- ``shart`` (R10): an absolute the science does not allow ("all", "only", a model said as the world).
- ``tark`` (R11): a definition or a cause stated the wrong way round.
- ``itihaas`` (R12): a date, a name or a priority claim of history.
- ``sanvedan`` (R16): a word that hurts or belittles people; the respectful word is given.
- ``bhram`` (R18): a wording that plants a common misconception.

How the writer uses them (the skill's rules, NIYAM S-14 and D1-06): the right science is taught; the book's own word is
kept where the exam asks for it; no line tells the learner the book is wrong, and no caution line reaches the screen.

``check(text)`` returns findings shaped like the number engine's (``bie.brain.ank``): ``{"kind", "key", "says",
"start", "why"}``. The register is also run on the writer's own script by ``tools/script_writer_check.py``, so a book
error copied into a script is caught.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass

KINDS = {
    "tathya": "R5 fact",
    "dawa": "R7 claim across chapters",
    "shart": "R10 qualifier",
    "tark": "R11 logic",
    "itihaas": "R12 history",
    "sanvedan": "R16 sensitive word",
    "bhram": "R18 misconception",
}


@dataclass(frozen=True)
class Entry:
    key: str
    kind: str           # one of KINDS
    says: str           # regex (case-insensitive) for the book's wording
    right: str          # what is right, in the words the writer can use
    source: str
    found: str          # the khaka (chapter code) that found it
    taught: str = ""    # dawa: where the other side is taught


S = r"[\s\S]{0,%d}?"    # a short gap that may cross a line break


def _gap(n: int) -> str:
    return S % n


ENTRIES: tuple[Entry, ...] = (
    # ---- R5 facts ----
    Entry("nucleotides5", "tathya", r"\b(?:5|five)\s+types\s+of\s+nucleotides\b",
          "there are 5 nitrogen bases (A, G, C, T, U); the common nucleotides are 8, four in DNA and four in RNA",
          "Lehninger, Principles of Biochemistry (8th ed.), ch. 8", "kebo109"),
    Entry("nadp_rich", "tathya", r"\benergy[- ]rich\s+NADP\s*(?:⁺|\+)",
          "NADP⁺ is the oxidised form that takes electrons; NADPH, the reduced form, is the energy-rich one",
          "Lehninger, Principles of Biochemistry, ch. 19", "kebo111"),
    Entry("o18", "tathya", r"\bproved\s+by\s+using\s+radio[- ]?isotopic\s+techniques\b",
          "Ruben and Kamen (1941) traced the oxygen with ¹⁸O, a stable (not radioactive) heavy isotope",
          "Ruben, Randall, Kamen and Hyde, J. Am. Chem. Soc. 63, 877 (1941)", "kebo111"),
    Entry("minerals_energy", "tathya", r"\bnutrients\b" + _gap(160) + r"\bact\s+as\s+(?:a\s+)?source\s+of\s+energy\b",
          "mineral nutrients build the plant's body and run its enzymes; they are not a source of energy (energy comes "
          "from respiring the food the plant made)", "Taiz and Zeiger, Plant Physiology and Development, ch. 5", "kebo113"),
    Entry("transplant_acute", "tathya", r"\btransplantation\b" + _gap(80) + r"\bacute\s+renal\s+failures?\b",
          "a kidney transplant treats end-stage (chronic) kidney failure; acute kidney failure is usually reversible and "
          "is treated with dialysis while the kidney recovers", "KDIGO clinical practice guidelines (AKI 2012; "
          "transplant 2020)", "kebo116"),
    Entry("insulin_targets", "tathya", r"\bglucose\s+from\s+blood\s+to\s+hepatocytes\s+and\s+adipocytes\b|"
                                       r"\binsulin\b" + _gap(60) + r"\bmainly\s+on\s+hepatocytes\s+and\s+adipocytes\b",
          "insulin's targets are the liver, skeletal muscle and fat; after a meal skeletal muscle takes up most of the "
          "glucose", "Guyton and Hall, Textbook of Medical Physiology (14th ed.), ch. 79", "kebo119"),
    Entry("oestrogen_voice", "tathya", r"\b(?:o?estrogens?)\b" + _gap(320) + r"\bhigh\s+pitch\s+of\s+voice\b",
          "the voice deepens in boys because testosterone enlarges the larynx; a girl's voice stays high because that "
          "does not happen, not because oestrogen raises it", "Guyton and Hall, ch. 81", "kebo119"),
    Entry("progesterone_milk", "tathya", r"\bprogesterone\b" + _gap(200) + r"\bmilk\s+secretion\b",
          "progesterone grows the milk glands' alveoli; milk is made under prolactin and let down by oxytocin (progesterone "
          "holds milk back during pregnancy)", "Guyton and Hall, ch. 83", "kebo119"),
    Entry("lemurs", "tathya", r"\blemurs\s+(?:occur|are\s+found)\s+in\s+India,?\s+Madagascar\s+and\s+Africa\b",
          "lemurs live only on Madagascar (and the nearby Comoros); India and Africa have their relatives, the lorises and "
          "galagos (this was the old 'Lemuria' argument)", "Mittermeier et al., Lemurs of Madagascar (3rd ed., 2010)",
          "kegy204"),
    Entry("matterhorn", "tathya", r"\bhighest\s+peak\s+in\s+the\s+Alps,?\s+(?:the\s+)?Matterhorn\b",
          "the Alps' highest peak is Mont Blanc (4,806 m); the Matterhorn (4,478 m) is the best-known horn peak",
          "Encyclopaedia Britannica, 'Mont Blanc' and 'Matterhorn'", "kegy206"),
    Entry("species_estimate", "tathya", r"\b10\s+million\s+being\s+the\s+best\s+estimate\b",
          "a widely used estimate is about 8.7 million eukaryotic species, with wide uncertainty",
          "Mora et al., PLoS Biology 9, e1001127 (2011)", "kegy214"),
    Entry("species_half_life", "tathya", r"\bhalf[- ]life\s+of\s+a\s+species\b",
          "say 'the average lifespan of a species' (about 1 to 10 million years in the fossil record); half-life is a "
          "word of radioactive decay", "May, Lawton and Stork, in Extinction Rates (1995)", "kegy214"),
    Entry("iucn_rare", "tathya", r"\bIUCN\b" + _gap(900) + r"\bRare\s+Species\b",
          "'Rare' was dropped from the IUCN categories in 1994; today they are Extinct, Extinct in the Wild, Critically "
          "Endangered, Endangered, Vulnerable, Near Threatened, Least Concern and Data Deficient",
          "IUCN Red List Categories and Criteria, version 3.1 (2001; 2nd ed. 2012)", "kegy214"),
    Entry("varuna_yamuna", "tathya", r"\bVaruna\b" + _gap(60) + r"\bjoin\s+it\s+on\s+its\s+left\s+bank\b",
          "the Varuna joins the Ganga at Varanasi, not the Yamuna", "Survey of India; Central Water Commission river "
          "atlas", "kegy103"),
    Entry("no_parallel", "tathya", r"\bno\s+parallel\s+in\s+any\s+other\s+part\s+of\s+the\s+world\b",
          "India's musical pillars (Hampi, Kanyakumari, Thiruvananthapuram) are famous examples; ringing stones are also "
          "known elsewhere (lithophones in Vietnam, the Ringing Rocks of Pennsylvania)",
          "Kumar et al., Current Science 94 (2008) on the Vittala temple pillars", "keph207"),
    Entry("no_water", "tathya", r"\bno\s+water\s+on\s+the\s+sun\s+or\s+anywhere\s+else\s+in\s+the\s+solar\s+system\b",
          "water, mostly as ice, is found on Mars, in the Moon's polar craters, in comets and on icy moons; Europa and "
          "Enceladus have oceans under their ice", "NASA Solar System Exploration", "kegy212"),
    Entry("benzene_coal", "tathya", r"\bbenzene\s+is\s+commercially\s+isolated\s+from\s+coal\s+tar\b",
          "today almost all benzene comes from petroleum (catalytic reforming and steam cracking); coal tar is a small "
          "source", "Ullmann's Encyclopedia of Industrial Chemistry, 'Benzene'", "kech203"),
    Entry("stars_5_6", "tathya", r"\bformation\s+of\s+stars\b" + _gap(60) + r"\b5\s*[-–]\s*6\s+billion\s+years\s+ago\b",
          "the first stars formed within a few hundred million years of the Big Bang, over 13 billion years ago; the Sun "
          "formed about 4.6 billion years ago", "NASA/ESA (Webb and Planck results)", "kegy202"),
    Entry("three_minutes_atom", "tathya", r"\bthree\s+minutes\b" + _gap(60) + r"\bfirst\s+atoms?\b",
          "in the first three minutes the first nuclei (hydrogen and helium) formed; neutral atoms formed about 380,000 "
          "years later", "Weinberg, The First Three Minutes; Planck 2018 results", "kegy202"),
    Entry("oxygen_120", "tathya", r"\boxygen\b" + _gap(40) + r"\bnegligible\s+quantity\s+at\s+the\s+height\s+of\s+120\s*km",
          "oxygen is not negligible at 120 km: above about 100 km it is mostly atomic oxygen, and atomic oxygen is the "
          "main gas above about 200 km", "NRLMSISE-00 atmosphere model (Picone et al., J. Geophys. Res. 107, 2002)",
          "kegy207"),
    Entry("fad_plus", "tathya", r"\bFAD\s*(?:⁺|\+)",
          "FAD carries no charge (oxidised FAD, reduced FADH₂); only NAD⁺ and NADP⁺ carry the plus",
          "Lehninger, Principles of Biochemistry, ch. 13", "kebo112"),
    Entry("richter_10", "tathya", r"\bmagnitude\b" + _gap(80) + r"\branges?\s+(?:from\s+)?0\s*(?:[-–]|to)\s*10\b",
          "the magnitude scale has no top at 10; the largest recorded is 9.5 (Chile, 1960), and the moment magnitude "
          "scale has replaced Richter's", "USGS Earthquake Hazards Program", "kegy203"),
    # ---- R7 claims across chapters ----
    Entry("frog_single", "dawa", r"\bclosed\s+with\s+single\s+circulation\b|\bfrogs?\b" + _gap(120) + r"\bsingle\s+circulation\b",
          "frogs have a double circulation, though an incomplete one (a three-chambered heart where some blood mixes)",
          "Hickman et al., Integrated Principles of Zoology, ch. 25", "kebo107", "Biology 11, Body Fluids and Circulation"),
    Entry("adh_tubules", "dawa", r"\b(?:vasopressin|ADH)\b" + _gap(80) + r"\bwater\s+and\s+electrolytes\s+by\s+the\s+distal\s+tubules\b",
          "ADH makes the late distal tubule and the collecting duct let water back in (aquaporin-2); it does not move "
          "electrolytes", "Guyton and Hall, ch. 29", "kebo119", "Biology 11, Excretory Products and their Elimination"),
    Entry("plastids_only", "dawa", r"\bplastids\b" + _gap(40) + r"\bfound\s+in\s+plant\s+cells\s+only\b",
          "plastids are also found in Euglena and in algae (the same chapter says 'in all plant cells and in euglenoides')",
          "NCERT Biology 11, Cell: The Unit of Life", "kebo108", "the same chapter, 8.5.5"),
    Entry("trade_ne", "dawa", r"\bsurface\s+wind\s+on\s+the\s+earth\s+blowing\s+in\s+from\s+north[- ]east\b",
          "trade winds blow from the north-east in the northern hemisphere and from the south-east in the southern",
          "NCERT Geography 11, Fundamentals of Physical Geography, Atmospheric Circulation", "keph203",
          "Geography 11, Atmospheric Circulation and Weather Systems"),
    Entry("shear_separating", "dawa", r"\bshear\s+stresses?\s*\(\s*separating\s+forces\s*\)",
          "shear stress acts along a surface and makes layers slide past each other; a force that pulls apart is tension",
          "NCERT Physics 11, Mechanical Properties of Solids", "kegy205", "Physics 11, Mechanical Properties of Solids"),
    Entry("inferior_plants", "dawa", r"\binferior\s+plant\s+bodies\s+like\s+mosses\s+and\s+lichens\b",
          "mosses are simple plants (bryophytes) and lichens are not plants at all (a fungus with an alga or a "
          "cyanobacterium); call them pioneer organisms", "NCERT Biology 11, Biological Classification and Plant "
          "Kingdom", "kegy205", "Biology 11, Biological Classification"),
    Entry("weathering_basis", "dawa", r"\bweathering\s+mantle\s+is\s+the\s+basis\s+for\b",
          "weathering makes the soil plants grow in; biodiversity also rests on climate, evolution and habitat, so say "
          "'one of the bases'", "NCERT Geography 11, Biodiversity and Conservation", "kegy214",
          "Geography 11, Biodiversity and Conservation"),
    Entry("autotrophy_plants", "dawa", r"\bgreen\s+plants\b" + _gap(120) + r"\ball\s+other\s+organisms\s+depend\s+on\s+them\b",
          "algae, cyanobacteria and chemosynthetic bacteria also make their own food; most, not all, life depends on "
          "photosynthesis", "NCERT Biology 11, Biological Classification", "kebo111", "Biology 11, Biological "
          "Classification"),
    # ---- R10 qualifiers ----
    Entry("marine_fish_urea", "shart", r"\bmarine\s+fishes\s+mainly\s+excrete\s+urea\b",
          "among fishes, sharks and rays (cartilaginous) are ureotelic; most marine bony fishes are ammonotelic",
          "Hill, Wyse and Anderson, Animal Physiology (4th ed.), ch. 29", "kebo116"),
    Entry("a_band_myosin", "shart", r"\b(?:A|‘A’|'A')\s+or\s+Anisotropic\s+band\s+contains\s+myosin\b",
          "the A band holds the thick (myosin) filaments and the overlapping ends of the thin (actin) filaments",
          "Alberts, Molecular Biology of the Cell, ch. 16", "kebo117"),
    Entry("z_elastic", "shart", r"\belastic\s+fibre\s+called\s+(?:‘Z’|'Z'|Z)\s+line\b",
          "the Z line is a protein disc (mainly α-actinin) that anchors the thin filaments, not an elastic fibre",
          "Alberts, Molecular Biology of the Cell, ch. 16", "kebo117"),
    Entry("macrophage_blood", "shart", r"\bmacrophages\s+and\s+leucocytes\s+in\s+blood\b",
          "macrophages live in tissues; in blood their forerunners circulate as monocytes",
          "Janeway's Immunobiology (9th ed.), ch. 1", "kebo117"),
    Entry("light_saturation", "shart", r"\blight\s+saturation\s+occurs\s+at\s+10\s*(?:per\s*cent|%)\s+of\s+the\s+full\s+sunlight\b",
          "about 10 % holds for shade leaves and many C₃ leaves; sun leaves and C₄ plants saturate at much higher light",
          "Taiz and Zeiger, Plant Physiology and Development, ch. 9", "kebo111"),
    Entry("cyclostome_parasites", "shart", r"\bcyclostomata\s+are\s+ectoparasites\b",
          "only some lampreys are parasites; hagfishes are scavengers, and many lampreys never feed as adults",
          "Nelson et al., Fishes of the World (5th ed., 2016)", "kebo104"),
    Entry("polar_cannot", "shart", r"\bpolar\s+molecules\s+cannot\s+pass\s+through\s+the\s+non-?polar\s+lipid\s+bilayer\b",
          "small polar molecules such as water cross the bilayer slowly by themselves, and fast through aquaporins; large "
          "or charged ones need carriers", "Alberts, Molecular Biology of the Cell, ch. 11", "kebo108"),
    Entry("liquid_incompressible", "shart", r"\bliquids?\s+(?:is|are)\s+incompressible\b",
          "liquids are nearly incompressible (water's bulk modulus is about 2.2 GPa); 'incompressible' is a model",
          "NCERT Physics 11, Mechanical Properties of Fluids (Table 8.3 bulk moduli)", "keph202"),
    Entry("oscillatory_periodic", "shart", r"\bevery\s+oscillatory\s+motion\s+is\s+periodic\b",
          "an oscillation is periodic only if it repeats exactly; a damped oscillation is not strictly periodic",
          "NCERT Physics 11, Oscillations (damped oscillations)", "keph206"),
    Entry("spring_same", "shart", r"\bspring\s+tides\b" + _gap(160) + r"\bpulling\s+the\s+earth\s+gravitationally\s+in\s+the\s+same\s+direction\b",
          "spring tides come at both new moon and full moon: the sun and the moon in a line, on the same side or on "
          "opposite sides of the earth", "NOAA, Tides and Water Levels", "kegy213"),
    # ---- R11 logic ----
    Entry("homologous", "tark", r"\bpaired\s+chromosomes\s+are\s+called\s+homologous\b",
          "homologous chromosomes are a pair with the same genes in the same order, one from each parent; they pair "
          "because they are homologous", "Alberts, Molecular Biology of the Cell, ch. 17", "kebo110"),
    # ---- R12 history ----
    Entry("coriolis_1844", "itihaas", r"\bCoriolis\b" + _gap(80) + r"\bdescribed\s+it\s+in\s+1844\b",
          "Gaspard-Gustave de Coriolis described the effect in 1835", "Coriolis, J. École Polytechnique 15, 142 (1835)",
          "kegy209"),
    Entry("deccan_60", "itihaas", r"\bDeccan\s+Traps\b" + _gap(60) + r"\baround\s+60\s+million\s+years\s+ago\b",
          "the Deccan Traps erupted about 66 million years ago, when India was in the southern hemisphere over the "
          "Réunion hotspot", "Schoene et al., Science 363, 862 (2019); Sprain et al., Science 363, 866 (2019)",
          "kegy204"),
    Entry("deccan_equator", "itihaas", r"\bsubcontinent\s+was\s+still\s+close\s+to\s+the\s+equator\b",
          "about 66 million years ago India lay south of the equator, over the Réunion hotspot (about 20° S)",
          "Chatterjee et al., J. Asian Earth Sciences 70 (2013)", "kegy204"),
    Entry("harappan", "itihaas", r"\b2,?000\s*[-–]\s*1,?700\s+B\.?\s*C\.?" + _gap(60) + r"\bHarappan\b",
          "the mature Harappan phase is dated about 2600 to 1900 BCE", "Possehl, The Indus Civilization (2002); "
          "Kenoyer, Ancient Cities of the Indus Valley Civilization (1998)", "kegy211"),
    Entry("charles_1747", "itihaas", r"\bJacques\s+Charles\s*\(\s*1747\s*[-–]",
          "Jacques Charles was born on 12 November 1746", "Encyclopaedia Britannica, 'Jacques Charles'", "keph203"),
    Entry("boyle_english", "itihaas", r"\bRobert\s+Boyle\b" + _gap(30) + r"\bthe\s+English\s+Chemist\b",
          "Robert Boyle was Anglo-Irish, born at Lismore Castle in Ireland (1627)", "Encyclopaedia Britannica, 'Robert "
          "Boyle'", "keph203"),
    Entry("boyle_1661", "itihaas", r"\bBoyle\s+discovered\s+the\s+law\s+named\s+after\s+him\s+in\s+1661\b",
          "Boyle published the law in 1662, in the second edition of 'New Experiments Physico-Mechanical'",
          "Encyclopaedia Britannica, 'Boyle's law'", "keph205"),
    Entry("kanada_date", "itihaas", r"\bKanada\s*\(\s*Sixth\s+century\s+B\.?\s*C\.?\s*\)",
          "Kanada's date is uncertain; scholars place him between the 6th and the 2nd century BCE",
          "Stanford Encyclopedia of Philosophy, 'Vaiśeṣika'", "keph205"),
    Entry("priestley_1770", "itihaas", r"\bPriestley\b" + _gap(40) + r"\bin\s+1770\s+performed\b",
          "Priestley's candle, mouse and mint experiments were done in 1771 and published in 1772",
          "Priestley, Philosophical Transactions 62, 147 (1772)", "kebo111"),
    Entry("sachs_1854", "itihaas", r"\babout\s+1854\s+that\s+Julius\s+von\s+Sachs\b",
          "Sachs showed starch forming in the chloroplasts of lit leaves in 1862 to 1864", "Encyclopaedia Britannica, "
          "'Julius von Sachs'", "kebo111"),
    Entry("virchow_first", "itihaas", r"\bVirchow\s*\(\s*1855\s*\)\s*first\b",
          "Robert Remak showed cells arising by division in 1852; Virchow (1855) made 'omnis cellula e cellula' famous",
          "Lagunoff, Pediatric and Developmental Pathology 5 (2002); Harris, The Birth of the Cell (1999)", "kebo108"),
    # ---- R16 sensitive words ----
    Entry("mental_retardation", "sanvedan", r"\bmental\s+retardation\b|\bretardation(?=,\s*low\s+intelligence)",
          "say 'intellectual disability' (the Rights of Persons with Disabilities Act, 2016)", "RPwD Act 2016, Schedule",
          "kebo119"),
    Entry("deaf_mute", "sanvedan", r"\bdeaf[- ]mut(?:ism|e|es)\b|\bdeaf\s+and\s+dumb\b",
          "say 'deafness and speech impairment' (or 'hearing and speech disability'); 'deaf-mute' is hurtful",
          "RPwD Act 2016, Schedule", "kebo119"),
    Entry("primitive_societies", "sanvedan", r"\bprimitive\s+(?:human\s+)?(?:societies|society|people|tribes?)\b",
          "say 'early human societies' or 'hunter-gatherer societies'", "UNESCO guidelines on inclusive language",
          "kegy201"),
    Entry("inferior_plant_word", "sanvedan", r"\binferior\s+plants?\b",
          "say 'simple plants'; no living thing is 'inferior' in biology", "NCERT Biology 11 (uses 'simple')",
          "kegy205"),
    # ---- R18 misconceptions ----
    Entry("quicksand_desert", "bhram", r"\bquicksands?\s+in\s+deserts?\b",
          "quicksand forms where water soaks loose sand (river banks, beaches, marshes), not in dry desert sand",
          "Khaldoun et al., Nature 437, 635 (2005)", "kegy206"),
    Entry("ghg_reflect", "bhram", r"\babsorbs\s+a\s+part\s+of\s+terrestrial\s+radiation\s+and\s+reflects\s+back\b",
          "greenhouse gases absorb the earth's infrared and give it out again in all directions, part of it back down; "
          "they do not reflect it", "IPCC AR6 WG1, FAQ 7.1", "kegy207"),
    Entry("blue_particles", "bhram", r"\bsuspended\s+particles\b" + _gap(400) + r"\bblue\s+colou?r\s+of\s+the\s+sky\b",
          "the sky is blue because air molecules (N₂, O₂) scatter short wavelengths far more (Rayleigh scattering); dust "
          "and haze make it whiter", "NCERT Physics 12, Ray Optics (scattering of light)", "kegy208"),
    Entry("skating_pressure", "bhram", r"\bskating\s+is\s+possible\b" + _gap(160) + r"\bdue\s+to\s+the\s+(?:increase\s+of\s+)?pressure\b",
          "a skate's pressure lowers the melting point by only a fraction of a degree; ice is slippery mainly because of "
          "a thin wet layer on its surface and the heat of friction", "Rosenberg, Physics Today 58(12), 50 (2005)",
          "keph203"),
    Entry("normal_reaction_weight", "bhram", r"\bnormal\s+(?:reaction|force)\b" + _gap(60) + r"\breaction\s+(?:to|of)\s+(?:its\s+|the\s+)?weight\b|"
                                               r"\bweight\s+and\s+(?:the\s+)?normal\s+(?:force|reaction)\s+(?:are|form)\s+(?:an?\s+)?"
                                               r"action[- ]reaction\b",
          "the normal force balances the weight but is not its reaction; the reaction to the earth's pull on a body is "
          "the body's pull on the earth", "NCERT Physics 11, Laws of Motion (third law)", "keph104"),
    Entry("big_bang_explosion", "bhram", r"\bbig\s+bang\b" + _gap(40) + r"\b(?:was\s+an?\s+)?explosion\b",
          "the Big Bang was not an explosion into space; space itself began expanding everywhere at once",
          "NASA, 'What is the Big Bang?'", "kegy202"),
    # 14 December 2026: the khakas' faults the registers had missed
    Entry("billions_cells", "tathya", r"\bhuman\s+body\s+is\s+(?:composed|made)\s+(?:up\s+)?of\s+billions\s+of\s+cells\b",
          "the human body has about 30 to 37 trillion cells (3.7 × 10¹³), a thousand times 'billions'",
          "Bianconi et al., Annals of Human Biology 40, 463 (2013)", "kebo107"),
    Entry("fog_mist", "tathya", r"\bmist\s+contains\s+more\s+moisture\s+than\s+(?:the\s+)?fog\b|\bfogs?\s+(?:are|is)\s+"
                                r"drier\s+than\s+mists?\b",
          "fog is the denser of the two: in fog one sees less than 1 km, in mist 1 km or more", "WMO, International Cloud "
          "Atlas (fog and mist)", "kegy210"),
    Entry("cyclone_monsoon", "tathya", r"\bcyclones?\s+originate\b[^.?!]{0,60}\bduring\s+the\s+monsoon\s+season\b",
          "in the north Indian Ocean most tropical cyclones form before (April to June) and after (October to December) "
          "the south-west monsoon; during the monsoon mostly depressions form", "India Meteorological Department, "
          "Cyclone eAtlas", "kegy106"),
    Entry("rain_steadily", "shart", r"\btowards\s+the\s+poles\b[^.?!]{0,40}\brainfall\s+goes\s+on\s+decreasing\s+steadily\b",
          "rainfall falls from the equator to the dry subtropical belts near 30°, rises again in the mid-latitude "
          "westerlies, and falls again towards the poles: not steadily", "Barry and Chorley, Atmosphere, Weather and "
          "Climate (global precipitation by latitude)", "kegy210"),
    Entry("waves_tides_axes", "shart", r"\bhorizontal\s+motion\s+refers\s+to\s+the\s+ocean\s+currents\s+and\s+waves\b|"
                                       r"\bvertical\s+motion\s+refers\s+to\s+tides\b",
          "a wave moves the water up and down in circles, and the tide also moves water sideways (tidal currents); "
          "'horizontal' and 'vertical' are only the main direction of each", "NOAA Ocean Service, 'What is a tidal "
          "current?' and the tides tutorial", "kegy213"),
    Entry("lactic_fatigue", "bhram", r"\baccumulation\s+of\s+lactic\s+acid\b[^.?!]{0,80}\bcausing\s+fatigue\b",
          "lactate is not the cause of fatigue (the muscle burns it as fuel); fatigue comes from many changes, among "
          "them phosphate and H⁺ build-up; the exam keeps the book's line", "Robergs, Ghiasvand and Parker, Am. J. "
          "Physiol. 287, R502 (2004); Brooks, Cell Metabolism 27, 757 (2018)", "kebo117"),
    Entry("centrifugal", "bhram", r"\bcentrifugal\s+force\s+(?:pushes|throws|pulls)\b",
          "in the ground frame there is no outward force; the body tends to go straight, and the inward (centripetal) "
          "force bends its path", "NCERT Physics 11, Motion in a Plane", "keph103"),
    # 16 December 2026: the khakas' faults that need the meaning read, each a reminder of a known book fault
    Entry("koeppen_map", "tathya", r"\bdistribution\s+of\s+climatic\s+groups\s+and\s+types\s+is\s+shown\s+in\s+"
                                   r"Table\s+11\.1\b",
          "Table 11.1 lists the groups and their traits; no map of their distribution is printed in the chapter: teach "
          "the distribution without pointing at the book (BIE's own map may show it)",
          "the chapter as printed (Reprint 2026-27): Table 11.1 is a list, and no figure maps the climates", "kegy211"),
    Entry("atmosphere_mcq", "tark", r"\bmost\s+important\s+constituent\s+of\s+the\s+atmosphere\s+for\s+human\s+beings\b",
          "two options can be argued: oxygen for breathing, water vapour for weather and the water cycle; a test or game "
          "made from it says which reason it asks for", "the chapter's own Composition of the Atmosphere", "kegy210"),
    Entry("lower_plants_mitosis", "dawa", r"\bin\s+some\s+lower\s+plants\b[^.?!]{0,60}\bhaploid\s+cells\s+also\s+"
                                          r"divide\s+by\s+mitosis\b",
          "in every plant with alternation of generations the haploid gametophyte grows by mitosis, not only in 'some "
          "lower plants'", "Raven, Biology of Plants (alternation of generations)", "kebo110",
          taught="the same chapter's 10.1 ('the plants can show mitotic divisions in both haploid and diploid cells') "
                 "and Chapter 3"),
    Entry("perihelion_tides", "tathya", r"\bperihelion\b[^.?!]{0,80}\btidal\s+ranges\s+are\s+also\s+much\s+greater\b",
          "at perihelion the Sun is about 3 % nearer than at aphelion, so its tide-raising force (∝ 1/d³) is only about "
          "10 % stronger, and the Moon's tide is about twice the Sun's: tidal ranges are a little greater, not much",
          "NOAA Ocean Service, Tides and Water Levels (perigean and perihelion tides); Earth's orbit 0.983–1.017 AU",
          "kegy213"),
    Entry("fundy_range", "tathya", r"\btidal\s+bulge\s+is\s+15\s*[-–]\s*16\s*m\b",
          "15–16 m is the Bay of Fundy's tidal range (high water to low water), not a 'bulge'; the box's own estimate then "
          "uses 14.4 m (1,440 cm ÷ 6 h ≈ 2.4 m an hour): say a range of up to about 16 m, rising about 2.5 m an hour",
          "Fisheries and Oceans Canada, Bay of Fundy tides", "kegy213"),
    Entry("carbon_specific_heat", "tathya", r"\bCarbon\s*\|\s*506\.5\b",
          "506.5 J kg⁻¹ K⁻¹ is the specific heat of diamond (about 509); graphite's is about 710: say which carbon",
          "CRC Handbook of Chemistry and Physics, heat capacity of the elements (diamond 0.509, graphite 0.709 J g⁻¹ K⁻¹)",
          "keph204"),
    Entry("budget_terrestrial", "tathya", r"\b34\s+units\s+from\s+terrestrial\s+radiation\b",
          "of the 34 units the atmosphere gets from the earth only 6 are radiation; 9 come by convection and turbulence and "
          "19 by the latent heat of condensation, as the lines above say: 'from the earth', not all 'terrestrial "
          "radiation'", "the chapter's own heat budget; Barry and Chorley, Atmosphere, Weather and Climate", "kegy208"),
    Entry("photon_mass", "bhram", r"\bmass\s+of\s+a\s+photon\b",
          "a photon has no rest mass; the 'mass' here is m = h/(λc), its momentum divided by c (the mass-equivalent of its "
          "energy), not matter it carries", "Okun, 'The concept of mass', Physics Today 42(6), 31 (1989)", "kech102"),
    # 18 December 2026 (Navin, NIYAM S-17: "scientifically accurate statements should also be checked for potential
    # learner misconceptions"): a true line whose term the learner already knows in another sense
    Entry("osmotic_not_water", "bhram", r"\bosmotic\s+(?:yaani|matlab|ka\s+matlab|means|is)\b"
                                        r"(?![^.;]{0,200}\b(?:paani|water|solvent)\b)",
          "Mitchell's 'osmotic' (chemiosmotic) is substances, here H⁺, crossing a membrane; the learner knows osmosis as "
          "water crossing a membrane, so say in the same breath that this is not water osmosis",
          "Mitchell, Nobel Lecture 1978, 'David Keilin's respiratory chain concept and its chemiosmotic consequences' "
          "(the 'osmotic barrier', translocation across it)", "kebo111"),
    Entry("normal_reaction_name", "bhram", r"\bnormal\s+reaction\b",
          "'normal reaction' is the normal force the surface pushes with; it balances the weight but is not the weight's "
          "third-law reaction (that is the body's pull on the earth)", "NCERT Physics 11, Laws of Motion (third law)",
          "keph104"),
)


def check(text: str, kinds: tuple = ()) -> list[dict]:
    """The registers' findings for a text (a book's text or a script), in text order."""
    out = []
    for e in ENTRIES:
        if kinds and e.kind not in kinds:
            continue
        for m in re.finditer(e.says, text, re.IGNORECASE):
            why = f"{KINDS[e.kind]}: {e.right} ({e.source})"
            if e.taught:
                why += f"; taught in {e.taught}"
            out.append({"kind": e.kind, "key": e.key, "says": m.group(0), "start": m.start(), "why": why})
    return sorted(out, key=lambda f: f["start"])


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    text = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    for f in check(text):
        print(f"- [{f['kind']}:{f['key']}] '{f['says'][:80]}': {f['why']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
