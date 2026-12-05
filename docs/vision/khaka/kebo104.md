# Khaka: Biology 11, Chapter 4, Animal Kingdom (kebo104)

Read fully on 4 Dec 2026.
- 18 pages; 24 figures, about 60 organism drawings. Key diagrams: Fig 4.1 symmetry, 4.2 germ layers, 4.3 coelom types, 4.4 classification tree, 4.7 cnidoblast, 4.16 chordate features.
- 2 tables: Table 4.1 chordates against non-chordates; Table 4.2 phylum features.
- 1 vertebrate classification chart in the text.
- 15 exercises.

## Reading findings
- **Italics survive as a font property.** Scientific names are set in Bookman-LightItalic or Bookman Italic. pdfplumber reads 132 distinct italic words, almost all genus names (*Sycon*, *Taenia*, *Panthera* …). Plain text (pdftotext) drops the italics. **The reading stage must keep font style** so binomials come out tagged, the script keeps them, and the film sets them in italics (the typography rule from earlier chapters). This is a real, cheap fix: font name contains "Italic".
- **Headings are overprinted 5 times** for a bold effect ("CCCCChhhhhooooonnnnn…" at character level). pdftotext dedupes them, but character-level readers (pdfplumber) don't. Dedupe needed (as with the duplicated ITCZ box in Geography 4).
- **Table 4.2 is scrambled.** In reading order the phylum names, levels, symmetry, coelom and the distinctive features come out in separate runs, so the rows cannot be rebuilt from text. Table reading from layout or image is needed (as found in Physics and Chemistry).
- **Fig 4.4 (the classification tree) is the chapter's spine and is only an image.** Its footnote ("*Echinodermata exhibits radial or bilateral symmetry depending on the stage") came through, but the tree didn't. Figure reading (2b) is needed.
- Page numbers mixed into the text (37, 93, 14, 34 …) are leftover printer marks; filter them.

## What kind of chapter this is
**A sorting key for all animals, then a gallery of body plans.**
1. Six yes/no features: level of organisation, symmetry, germ layers, coelom, segmentation, notochord.
2. These build a tree.
3. Each phylum is a card: body plan, key organs, life cycle, examples.

The vertebrate classes add physiology series: heart chambers, cold or warm blood, buoyancy, flight.

A golden film must:
- make the **key itself** the story, a branching tree that grows as each feature is explained;
- show each feature with **true 3D cross-sections in a fixed colour convention**;
- show **each phylum as a living, species-verified animal plus its body plan**.

Every animal image must be the right species: the **living-things library gate** (licensed, species-verified images, from Biology 1–3).

## Section by section

### 4.1 Basis of classification: the six features
- **Book content:**
  - Over a million species described; classification also places new species.
  - **Levels of organisation:**
    - cellular (sponges: loose aggregates with some division of labour);
    - tissue (coelenterates);
    - organ (Platyhelminthes);
    - organ system (annelids, arthropods, molluscs, echinoderms, chordates).
  - Digestive systems incomplete (one opening) or complete (two). Circulation open (tissues bathed in blood) or closed (vessels).
  - **Symmetry:** asymmetrical (most sponges); radial (any plane through the central axis; coelenterates, ctenophores, echinoderms); bilateral (one plane; annelids, arthropods …).
  - **Germ layers:** diploblastic (ectoderm and endoderm with mesoglea between; coelenterates) against triploblastic (mesoderm; Platyhelminthes to chordates).
  - **Coelom:** a cavity lined by mesoderm. Coelomates: annelids, molluscs, arthropods, echinoderms, hemichordates, chordates. Pseudocoelomates (mesoderm in scattered pouches): aschelminthes. Acoelomates: Platyhelminthes.
  - **Segmentation:** metameric, as in the earthworm; metamerism.
  - **Notochord:** a mesodermal dorsal rod in the embryo; chordates against non-chordates (Porifera to echinoderms).
- **How a golden film shows it:**
  - **Levels of organisation as a zoom ladder:**
    - a sponge's loose cells (each doing its own work);
    - Hydra's two tissue layers;
    - a flatworm's organs (pharynx, flame cells);
    - an earthworm's organ systems (gut, blood vessels, nerve cord) lighting up one by one.
    - Each step is a real animal's micro-anatomy, from licensed micrographs or accurate 3D.
  - **Digestive and circulatory types:**
    - a dye particle going in and out of the same mouth (Planaria) against a one-way trip (earthworm);
    - blood leaving vessels to bathe tissues (open, a cockroach) against staying in vessels (closed, an earthworm), animated flow.
  - **Symmetry by cut planes (computed):**
    - a 3D starfish or jellyfish is cut by a plane that rotates around its axis; each cut gives matching halves, shown by a mirror overlay that **code checks**;
    - a butterfly or earthworm matches in **only one** plane;
    - a sponge matches in none.
    - The test is done live by reflecting the mesh and comparing it, not asserted.
  - **Germ layers in a fixed colour convention** (standard in embryology, extra knowledge): ectoderm blue, mesoderm red, endoderm yellow, mesoglea grey jelly. A Hydra cross-section with two layers and jelly; a flatworm with three.
  - **The three coelom cross-sections side by side** (golden; Fig 4.3 done right):
    - **acoelomate:** mesoderm (red) fills the space between body wall and gut; no cavity;
    - **pseudocoelomate:** a cavity with mesoderm only on the body-wall side, the gut wall bare;
    - **coelomate:** mesoderm lines **both** sides, the cavity sits inside the red.
    - The colour makes the rule visible: "coelom = cavity jiske dono taraf mesoderm".
  - **Segmentation:** an earthworm's rings with the repeated organs (nephridia, ganglia, blood vessels) copying segment after segment; then a segmented animal against one that only looks ringed.
  - **Notochord:** a chordate embryo with a dorsal rod forming (red, mesoderm), then (in vertebrates) the vertebrae forming around it and replacing it.
  - **The key grows as the chapter goes:** after each feature a branch is added to the tree (Fig 4.4). By the end the tree is complete, and a "kaun sa phylum?" game uses it.
- **Line kinds:**
  - **zoom ladder** (levels, from Biology 2–3);
  - **flow comparison** (open against closed; one opening against two);
  - **cut-plane symmetry test** (NEW: planes sweep through a 3D body and code checks the mirror match);
  - **colour-coded germ layers** (NEW: a fixed embryology colour convention across all films);
  - **cross-section triad** (NEW: three cutaways side by side with one rule made visible by colour);
  - **repeating unit** (metamerism);
  - **dichotomous key tree** (NEW: the classification tree growing branch by branch as features are taught).
- **Vastu-kosh:**
  - micro-anatomy of a sponge, Hydra, Planaria and an earthworm (3D or licensed micrographs);
  - 3D animals for the symmetry test (starfish, jellyfish, butterfly, earthworm, sponge);
  - embryo cross-sections with germ-layer colours;
  - coelom triad;
  - a segmented earthworm with organs;
  - a chordate embryo with the notochord;
  - a key-tree renderer.
- **Code computes:**
  - the mirror test on meshes (plane reflection plus distance tolerance);
  - the key tree from a data table (features → phylum), checked against Table 4.2;
  - colours from the convention table.
- **Traps:**
  - **"Pseudocoelom" is a real cavity**, just not fully lined, not a fake cavity.
  - **Radial symmetry has many planes through one axis**, not "any plane".
  - **Echinoderm adults are radial but their larvae bilateral** (Fig 4.4's footnote). Don't call echinoderms simply radial without it.
  - The book's "inspite" for "in spite".
  - **The level of organisation of Platyhelminthes:** "organ level" in 4.1.1 and 4.2.4, but Table 4.2's row reads "Organ & Organ-system" (scrambled, to confirm from the image). One value per film.

### 4.2 The phyla, each as a card
For every phylum the golden film uses the same **phylum card**:
- the living animal (species-verified footage or photo);
- a 3D body plan with the key organs labelled;
- the six-feature checklist ticking (level, symmetry, layers, coelom, segmentation, notochord) **from the same data table as the key**;
- one signature animation;
- examples with genus names in italics and common names in Hinglish where they exist.

#### Porifera
- **Book content:**
  - Sponges, mostly marine, mostly asymmetrical, cellular level.
  - **The canal system:** water in through the ostia → spongocoel → out of the osculum; it serves food, respiration and waste. Choanocytes (collar cells) line the canals.
  - Intracellular digestion. A skeleton of spicules or spongin.
  - Hermaphrodite; asexual fragmentation; internal fertilisation; indirect development with a larva.
  - Examples: *Sycon* (*Scypha*), *Spongilla* (freshwater), *Euspongia* (bath sponge).
- **Signature animation:** **water flowing through a sponge.**
  - Particles enter thousands of ostia, swirl through the canals driven by the beating flagella of the collar cells, and leave through the big osculum.
  - The flow is computed (a simple potential-flow or particle model) with real proportions: many small inlets and one big outlet, so the outflow is faster (continuity, extra knowledge).
  - Close-up: a choanocyte's flagellum pulling water and its collar catching food.
- **Traps:**
  - Ostia are inlets and the osculum is the outlet. This is the most common swap.
  - "Fertilisation is internal" in sponges means sperm carried in by the water current, inside the parent body. Say how.

#### Coelenterata (Cnidaria)
- **Book content:**
  - Aquatic, mostly marine; sessile or free-swimming; radial.
  - **Cnidoblasts** with nematocysts on the tentacles, for anchorage, defence and prey capture.
  - Tissue level, diploblastic. A gastrovascular cavity with one opening (the mouth on the hypostome). Extracellular plus intracellular digestion.
  - Corals with CaCO₃ skeletons.
  - **Polyp** (sessile, cylindrical: *Hydra*, *Adamsia*) and **medusa** (umbrella, free-swimming: *Aurelia*).
  - **Metagenesis:** polyps produce medusae asexually; medusae form polyps sexually (*Obelia*).
  - Examples: *Physalia*, *Adamsia*, *Pennatula*, *Gorgonia*, *Meandrina*.
- **Signature animations:**
  - **The nematocyst firing:** the trigger (cnidocil) is touched, the capsule bursts, the coiled thread shoots out and turns inside out. Real high-speed microscopy footage if licensed; otherwise an accurate 3D sequence. It is one of the fastest events in biology (extra knowledge, sourced).
  - **Polyp ↔ medusa as one body plan flipped:** a polyp turned upside down and flattened becomes a medusa (a classic, accurate geometric idea).
  - **The *Obelia* life cycle:** a polyp colony buds medusae (asexual), medusae release gametes, a larva settles and grows into a polyp (sexual). A cycle diagram that loops.
- **Line kinds:**
  - **micro-mechanism in slow motion** (nematocyst);
  - **body-plan morph** (polyp ↔ medusa);
  - **life-cycle loop** (alternating generations; links to the plant cycles in Biology 3).
- **Traps:**
  - **"Medusae form polyps sexually"** means through a fertilised egg and a planula larva. Name the larva only as extra knowledge.
  - The "Portuguese man-of-war" (*Physalia*) is a colony, not a single jellyfish (extra knowledge, sourced).

#### Ctenophora
- **Book content:**
  - Sea walnuts or comb jellies; exclusively marine, radial, diploblastic, tissue level.
  - **Eight rows of ciliated comb plates** for locomotion. Extracellular and intracellular digestion. **Bioluminescence well marked.**
  - Hermaphrodite; sexual only; external fertilisation; indirect development.
  - Examples: *Pleurobrachia*, *Ctenoplana*.
- **Signature animation:** the eight comb rows beating in waves (metachronal), the animal gliding.
- **Trap (important for film):** **the rainbow shimmer of comb plates in daylight is light scattering by the moving cilia, not bioluminescence.** Bioluminescence is the animal's own light, seen in the dark (often blue or green). Real footage of comb jellies always shows the rainbow. Without a note, the film would plant a misconception. Show both with labels: daylight rainbow = "roshni ka bikharna"; darkness glow = "apni roshni".

#### Platyhelminthes
- **Book content:**
  - Dorso-ventrally flattened (flatworms); mostly endoparasites, including in humans.
  - Bilateral, triploblastic, acoelomate, organ level.
  - Hooks and suckers in parasites; absorb nutrients through the body surface.
  - **Flame cells** for osmoregulation and excretion.
  - Hermaphrodite; internal fertilisation; many larval stages. *Planaria* regenerates.
  - Examples: *Taenia* (tapeworm), *Fasciola* (liver fluke).
- **Signature animations:**
  - **A flame cell flickering** (a tuft of cilia beating like a candle flame, pushing fluid into a duct).
  - ***Planaria* regeneration:** cut into pieces, each regrows the missing parts. Real time-lapse footage (licensed) or an accurate animation.
  - **The tapeworm scolex:** hooks and suckers anchoring to the gut wall; a body without a gut absorbing food.
- **Sensitive content:** parasites in humans. Factual, not gross; no graphic medical images (the sensitive-content rule).
- **Trap:** "acoelomate" doesn't mean "no space at all"; it means a solid mesoderm-filled body. Use the triad colours.

#### Aschelminthes (roundworms)
- **Book content:**
  - Circular in cross-section; free-living (aquatic or terrestrial) or parasitic.
  - Organ-system level, bilateral, triploblastic, **pseudocoelomate**.
  - Complete gut with a muscular pharynx; an excretory tube and pore.
  - **Dioecious; females often longer than males.** Internal fertilisation; direct or indirect development.
  - Examples: *Ascaris*, *Wuchereria* (filaria), *Ancylostoma* (hookworm).
- **Signature animation:** the roundworm cross-section (a circle, a pseudocoel, a gut floating free) against a flatworm's flat solid section; male and female *Ascaris* side by side to scale (female longer; sizes sourced).
- **Trap:** "Aschelminthes" is the book's phylum name; modern texts often use Nematoda. Say the book's name; the review page notes it.

#### Annelida
- **Book content:**
  - Aquatic or terrestrial; free-living, sometimes parasitic.
  - Organ-system, bilateral, triploblastic, **metamerically segmented, coelomate** (*annulus* = little ring).
  - Longitudinal and circular muscles for locomotion. **Parapodia** in *Nereis*.
  - Closed circulation; nephridia; paired ganglia joined to a double ventral nerve cord.
  - *Nereis* dioecious; earthworms and leeches monoecious.
  - Examples: *Nereis*, *Pheretima*, *Hirudinaria*.
- **Signature animation:** **earthworm locomotion by two muscle sets.**
  - Circular muscles squeeze (the segment gets long and thin);
  - longitudinal muscles contract (the segment gets short and fat);
  - a wave passes backwards and the worm moves forward;
  - the coelomic fluid works as a hydrostatic skeleton (extra knowledge).
  - Computed from a segment-volume rule (volume constant, length × area).
- **Line kinds:** **muscle-wave locomotion** (NEW, computed); repeating unit (segments).
- **Trap:** a closed circulatory system in annelids, but an open one in arthropods. They are often confused because both are segmented.

#### Arthropoda
- **Book content:**
  - The largest phylum; "**over two-thirds of all named species on earth**".
  - Organ-system, bilateral, triploblastic, segmented, coelomate.
  - A chitinous exoskeleton; "head, thorax and abdomen"; jointed appendages.
  - Gills, book gills, book lungs or tracheae; open circulation; antennae, compound and simple eyes, statocysts; **Malpighian tubules**.
  - Mostly dioecious, internal fertilisation, oviparous; direct or indirect development.
  - Examples:
    - economic: *Apis*, *Bombyx*, *Laccifer*;
    - vectors: *Anopheles*, *Culex*, *Aedes*;
    - gregarious pest: *Locusta*;
    - **living fossil: *Limulus* (king crab)**.
- **Signature animations:**
  - **Jointed legs as levers:** a leg of exoskeleton tubes hinged at joints, muscles inside pulling. Mechanics from the lever kit (Physics).
  - **Moulting:** the exoskeleton can't grow, so the animal splits it, steps out soft, swells and hardens. Real footage (licensed: a cicada or crab moult).
  - **Diversity as a number** (data): of described animal species, the arthropod share shown as a bar (beetles alone a big slice). From IUCN Table 1a, with the year.
- **Line kinds:** **mechanism by analogy to physics** (legs as levers); **growth through moulting**; **diversity bar** (data).
- **Book claims to check or qualify:**
  - **"Over two-thirds of all named species on earth"**: check against IUCN Red List Table 1a, latest version. Arthropods are commonly cited as about four-fifths of described *animal* species; whether they exceed two-thirds of *all* named species (with plants and fungi) depends on the count. The film says exactly what the source table gives.
  - **"Head, thorax and abdomen"** is true of insects. Spiders and scorpions have a cephalothorax plus abdomen; centipedes a head plus trunk. Say "keedon mein"; an extra note for the rest.
  - **"Excretion through Malpighian tubules"** is true of insects and many arachnids. Crustaceans use green (antennal) glands. Qualify with "zyadatar".
- **Traps:**
  - Mosquitoes are **vectors**, carriers of the parasite, not the disease's cause.
  - "Living fossil" doesn't mean unchanged in every detail (extra caution).

#### Mollusca
- **Book content:**
  - The second largest phylum; terrestrial or aquatic.
  - Organ-system, bilateral, triploblastic, coelomate.
  - **"Body covered by a calcareous shell"**; unsegmented; a distinct head, muscular foot and visceral hump.
  - The mantle over the hump; the mantle cavity with feather-like gills (respiratory and excretory).
  - Head tentacles; the **radula**, a file-like rasping organ.
  - Usually dioecious, oviparous, indirect.
  - Examples: *Pila*, *Pinctada*, *Sepia*, *Loligo*, *Octopus*, *Aplysia*, *Dentalium*, *Chaetopleura*.
- **Signature animations:**
  - **The molluscan body plan** (head-foot, visceral hump, mantle, shell) as one generic plan, then morphing into a snail (coiled hump), a clam (two shells), an octopus (shell lost, foot into arms). This is the book's examples placed on one plan (a "body-plan morph", as for the cnidarians).
  - **The radula rasping:** a ribbon of tiny teeth scraping algae. Licensed SEM micrographs of radula teeth if available.
- **Book claim to qualify:** **"Body is covered by a calcareous shell"**, yet its own example *Octopus* has none (and *Sepia* and *Loligo* have internal shells). Say "zyadatar mein khol hota hai; octopus mein nahi"; the review page notes it.
- **Trap:** "Devil fish" (Octopus) and "cuttlefish" are not fish. Say so once (a misconception from the names).

#### Echinodermata
- **Book content:**
  - An endoskeleton of calcareous ossicles, "hence the name (spiny bodied)".
  - All marine; organ-system level; adults radial, larvae bilateral; triploblastic, coelomate.
  - A complete gut, the mouth below and the anus above.
  - **The water vascular system** (locomotion, food, respiration). No excretory system.
  - Dioecious; sexual; usually external fertilisation; indirect development with a free-swimming larva.
  - Examples: *Asterias*, *Echinus*, ***Antedon* (sea lily)**, *Cucumaria*, *Ophiura*.
- **Signature animation:** **tube feet as hydraulics.**
  - Seawater enters the madreporite, travels through the ring and radial canals to hundreds of tube feet;
  - each foot's bulb (ampulla) squeezes and the foot extends; suction holds; muscles retract;
  - a starfish walks.
  - The hydraulics are computed (volume conserved: the ampulla squeezes and the foot lengthens). A pressure-and-volume model links to Physics (fluids).
- **Line kinds:** **hydraulic mechanism** (computed); **adult against larva symmetry**.
- **Book errors:**
  - ***Antedon* is a feather star (a free-living crinoid), not a sea lily**; sea lilies are the stalked crinoids. The film uses the right common name, "feather star"; the review page notes the book's label. Images must match the species.
  - **The name's meaning:** *echinos* (spiny, hedgehog) + *derma* (skin), so "spiny-skinned". The book's "spiny bodied" is close; the "hence" ties the name to the ossicles. Say "kaanton wali tvacha".
- **Trap:** "no excretory system" doesn't mean no waste removal (diffusion; extra knowledge).

#### Hemichordata
- **Book content:**
  - Earlier a subphylum of Chordata, now a separate non-chordate phylum.
  - The **stomochord** in the collar, similar to a notochord.
  - Worm-like, marine; organ-system, bilateral, triploblastic, coelomate.
  - Proboscis, collar, trunk. Open circulation; **respiration through gills**; the proboscis gland for excretion.
  - Dioecious; external fertilisation; indirect development.
  - Examples: *Balanoglossus*, *Saccoglossus*.
- **Signature animation:** the acorn worm's three parts; a burrow in sand; the stomochord shown against a true notochord (where it sits, why it is "similar but not the same").
- **Line kind:** **reclassification story** (NEW: "pehle chordate maana, ab nahi", with the reason).
- **Over-generalisation (not a plain error; checked 5 December 2026):** **Table 4.1 says non-chordates have no gill slits, but hemichordates (classed as non-chordates) breathe through gills, through pharyngeal gill slits** (extra knowledge, sourced). The table's row is an over-generalisation. Say "zyadatar non-chordates mein gill slits nahi; hemichordates apvaad hain"; the review page notes it.

#### Chordata
- **Book content:**
  - **Four features:** notochord, dorsal hollow nerve cord, paired pharyngeal gill slits, post-anal tail. Also bilateral, triploblastic, coelomate, organ-system level, closed circulation.
  - **Table 4.1, chordates against non-chordates:** notochord present or absent; CNS dorsal, hollow and single against ventral, solid and double; gill slits present or absent; heart ventral against dorsal; post-anal tail present or absent.
  - **Subphyla:** Urochordata (Tunicata), Cephalochordata (both protochordates, marine) and Vertebrata.
    - Urochordates: the notochord only in the larval tail.
    - Cephalochordates: head to tail, for life.
    - Examples: *Ascidia*, *Salpa*, *Doliolum*; *Branchiostoma*.
  - **Vertebrata:** the notochord in the embryo, replaced by a vertebral column. "All vertebrates are chordates but not all chordates are vertebrates." A ventral muscular heart with 2, 3 or 4 chambers; kidneys; paired fins or limbs.
- **Signature animations:**
  - **The four features on one transparent body** (a lancelet, *Branchiostoma*, where all four are visible for life), lighting up one by one.
  - **A human embryo-stage outline showing pharyngeal arches and a tail** (extra knowledge, accurate, non-graphic): "hum bhi chordate hain".
  - **Chordate against non-chordate as a mirror pair** (Table 4.1): an earthworm and a fish side by side; the nerve cord on top against below, the heart below against above; each row lights up.
  - **The tunicate twist:** a tadpole-like larva (notochord in the tail) settles on a rock and becomes a sac-like adult that loses it. The two forms of one animal.
  - **The nested-sets diagram:** vertebrates inside chordates, chordates inside animals. The "all vertebrates are chordates" logic made visible (a Venn diagram, extra structure).
- **Line kinds:**
  - **feature checklist on a transparent body**;
  - **mirror-pair comparison** (Table 4.1 as two animals);
  - **larva-to-adult transformation**;
  - **nested sets** (NEW: logical inclusion shown as a Venn diagram; logic family).
- **Traps:**
  - **Table 4.1 "gill slits absent" in non-chordates** (see hemichordates).
  - "Heart dorsal (if present)" in non-chordates.
  - The post-anal tail can be lost in adults (humans: the coccyx; extra knowledge).

#### The vertebrate classes
- **Book content:**
  - **Agnatha (jawless):** Cyclostomata.
  - **Gnathostomata (jawed):**
    - Pisces (fins): Chondrichthyes, Osteichthyes;
    - Tetrapoda (limbs): Amphibia, Reptilia, Aves, Mammals.
  - **Cyclostomata:**
    - "**all living members are ectoparasites on some fishes**";
    - 6–15 pairs of gill slits; a sucking, circular jawless mouth; no scales or paired fins; cartilaginous cranium and vertebral column; closed circulation;
    - "**marine but migrate to fresh water to spawn, die within a few days, larvae return to the ocean**";
    - examples: *Petromyzon* (lamprey), ***Myxine* (hagfish)**.
  - **Chondrichthyes:**
    - marine, streamlined, cartilaginous; a ventral mouth;
    - "**notochord persistent throughout life**";
    - separate gill slits without an operculum; placoid scales; teeth are modified placoid scales; powerful jaws; predaceous;
    - "**no air bladder, so they must swim constantly to avoid sinking**";
    - a two-chambered heart; electric organs (*Torpedo*), poison sting (*Trygon*); poikilothermous; claspers on males; internal fertilisation; many viviparous;
    - examples: *Scoliodon*, *Pristis*, *Carcharodon*, *Trygon*.
  - **Osteichthyes:**
    - marine and freshwater; bony; a terminal mouth;
    - four pairs of gills under an operculum; cycloid or ctenoid scales; **an air bladder for buoyancy**;
    - a two-chambered heart; cold-blooded; usually external fertilisation; oviparous; direct development;
    - examples: *Exocoetus*, *Hippocampus*, *Labeo* (rohu), *Catla*, *Clarias* (magur), *Betta*, *Pterophyllum*.
  - **Amphibia:**
    - dual life;
    - two pairs of limbs; head and trunk; a tail in some; moist skin without scales; eyelids; a tympanum;
    - a cloaca; gills, lungs and skin respiration;
    - **a three-chambered heart** (2 auricles, 1 ventricle); cold-blooded; **external fertilisation**; oviparous; indirect development;
    - examples: *Bufo*, *Rana*, *Hyla*, *Salamandra*, *Ichthyophis*.
  - **Reptilia:**
    - creeping; dry cornified skin with scales or scutes;
    - "**no external ear openings; tympanum represents ear**"; two pairs of limbs when present;
    - **a three-chambered heart, four in crocodiles**; poikilotherms; shed skin;
    - internal fertilisation; oviparous; direct development;
    - examples: *Chelone*, *Testudo*, ***Chameleon***, *Calotes*, ***Crocodilus***, *Alligator*, *Hemidactylus*, *Naja*, ***Bangarus***, *Vipera*.
  - **Aves:**
    - feathers; flight except the flightless (ostrich); a beak; forelimbs as wings; scaly hind limbs;
    - dry skin with only the oil gland; a fully ossified skeleton with **pneumatic** long bones; a crop and gizzard;
    - a four-chambered heart; homoiothermous; lungs plus **air sacs**;
    - internal fertilisation; oviparous; direct development;
    - examples: *Corvus*, *Columba*, *Psittacula*, *Struthio*, *Pavo*, *Aptenodytes*, *Neophron*.
  - **Mammalia:**
    - many habitats; **mammary glands** (the most unique feature);
    - "**two pairs of limbs**"; hair; pinnae; different kinds of teeth;
    - a four-chambered heart; homoiothermous; lungs;
    - internal fertilisation; viviparous with few exceptions; direct development;
    - examples: *Ornithorhynchus* (egg-laying platypus); *Macropus*, *Pteropus*, *Camelus*, *Macaca*, *Rattus*, *Canis*, *Felis*, *Elephas*, *Equus*, *Delphinus*, *Balaenoptera*, *Panthera tigris*, *Panthera leo*.
- **How a golden film shows it:**
  - **The vertebrate tree** (jaws? fins or limbs?) growing from the chart in the text, then the class cards.
  - **The heart-chamber series (golden):**
    - a fish's 2 chambers (one circuit; all blood deoxygenated through the heart);
    - an amphibian's 3 (oxygenated red and deoxygenated blue **partly mixing** in the single ventricle);
    - a reptile's 3 with a partial wall (less mixing), and the crocodile's 4;
    - a bird's or mammal's 4 (complete separation, two circuits).
    - Blood shown as red and blue particles flowing; the mixing fraction is illustrative but in the right order (extra knowledge, labelled).
    - The book lists the chamber numbers; the film shows **why the numbers matter**.
  - **Cold-blooded against warm-blooded (computed):**
    - a graph with ambient temperature on the x-axis and body temperature on the y-axis;
    - a lizard's line follows the diagonal (body = surroundings);
    - a bird's or mammal's line is flat at about 37–40°C.
    - Then the lizard basking in the morning to warm up (behavioural regulation, extra knowledge).
    - **The book's "lack the capacity to regulate" is a simplification:** ectotherms regulate by behaviour. Say it gently as extra.
  - **Buoyancy (physics):**
    - a bony fish adjusts its air bladder to hover (Archimedes: its density matches water's);
    - a shark has no bladder, so it is slightly denser than water and its fins give lift as it swims;
    - **its oily liver also helps** (extra knowledge, sourced).
    - Computed density and force arrows.
    - **The book's "must swim constantly to avoid sinking"** is true for many open-water sharks but not for bottom-resting sharks and rays. Say "kai sharks ko".
  - **Bird flight adaptations** (exercise 11):
    - a hollow bone cross-section with struts (pneumatic; light but strong);
    - **air sacs and one-way airflow through the lungs** (extra knowledge, accurate);
    - feathers; forelimbs as wings; the keel (extra);
    - a weight comparison.
  - **Mammals' exceptions:** the platypus laying eggs yet feeding milk; a whale's flipper with finger bones inside (limb homology, extra knowledge) and no hind limbs visible.
  - **Indian fish, frogs, snakes and birds:** rohu, catla, magur; *Rana*; cobra, krait, viper; the peacock (national bird), with genus names in italics and Hindi common names. Species-verified images only.
- **Line kinds:**
  - **vertebrate tree** (extending the key tree);
  - **heart-chamber series** (NEW: one organ across classes, with blood mixing shown);
  - **physiology curve** (NEW: body temperature against surroundings);
  - **buoyancy physics** (forces and density; physics in biology);
  - **flight adaptations exploded view**;
  - **exception spotlight** (NEW: the rule shown, then the animal that breaks it: platypus, crocodile, octopus, whale);
  - **local names** (Hindi common names beside genus names).
- **Vastu-kosh:**
  - a vertebrate class tree;
  - animated hearts with 2, 3, 3+ and 4 chambers and blood particles;
  - ectotherm and endotherm graphs;
  - fish with a bladder and a shark with an oily liver;
  - bird bone cross-sections and the air-sac system;
  - platypus, whale and the other animals (species-verified);
  - the Indian species list.
- **Code computes:**
  - the class tree from the data table;
  - temperature curves (illustrative but labelled);
  - buoyancy from densities (sourced typical values);
  - chamber and circuit logic.
- **Book errors and claims to qualify:**
  1. **"All living members of Cyclostomata are ectoparasites on some fishes"**: hagfish (*Myxine*, the book's own example) are scavengers, not parasites, and not all lampreys are parasitic as adults (extra knowledge, sourced).
  2. **"Cyclostomes are marine but migrate to fresh water to spawn … die"** is true of migratory lampreys only. Hagfish stay marine and don't migrate. Say "lamprey" specifically.
  3. **The Summary says cyclostomes "are the most primitive chordates"**, but the chapter itself places urochordates and cephalochordates (protochordates) before vertebrates. Cyclostomes are the most primitive *living vertebrates*. An internal contradiction; the film says "sabse purane/saral vertebrates".
  4. **The Summary misplaces a sentence:** "The molluscs have a soft body surrounded by an external calcareous shell. **The body is covered with external skeleton made of chitin.**" The chitin line belongs to arthropods. A teaching error if copied.
  5. **"Reptiles do not have external ear openings"**: many lizards have visible ear openings (geckos such as *Hemidactylus*, the book's own example), and crocodiles have ear flaps. Say "saanp mein bahari kaan ka chhed nahi hota; kai chhipkaliyon mein dikhta hai".
  6. **"Mammals have two pairs of limbs"**: whales and dolphins (the book's examples) have flippers and no external hind limbs. "Zyadatar".
  7. **"Notochord persistent throughout life" in Chondrichthyes**: in sharks it is largely replaced by vertebral centra and persists only in parts. Say it as the book does in the film (it is the exam fact); the review page notes the nuance.
  8. **Name errors:** "*Bangarus*" → ***Bungarus*** (krait); "*Chameleon*" used as a genus → ***Chamaeleo***; "*Crocodilus*" is an old spelling of ***Crocodylus***. The italic genus must be correct, so a **name check against a taxonomy database** (GBIF or Catalogue of Life) is needed.
  9. **"Amphibians: fertilisation external"** is true of frogs and toads; many salamanders and caecilians fertilise internally. Qualify.
  10. "Mammals" against "Mammalia" in the chart; "Wor m-like" spacing.
- **Traps:**
  - **Jawless doesn't mean toothless** (lampreys have horny teeth).
  - "Cold-blooded" animals aren't always cold (a lizard at noon can be warmer than you).
  - A bat (*Pteropus*) is a mammal and flies; a flying fish (*Exocoetus*) glides; a penguin (*Aptenodytes*) is a flightless swimmer. The film's common names must not mislead.
  - Hippocampus the seahorse against hippocampus the brain part (extra, only if asked).

### Table 4.2 and the exercises
- **Table 4.2 as a living grid:** phylum rows × feature columns, each cell filling with an icon (from the same data table as the key and the cards). Then games: hide a cell and ask; sort by feature; "odd one out".
- **Exercises:**
  - 1–3: why fundamental features; the steps to classify a specimen; why the coelom matters. These are **the key used as a procedure**: a game where a specimen is given and the student walks the key.
  - 4–5: intracellular against extracellular digestion; direct against indirect development (definition pairs).
  - 6: parasitic flatworm features.
  - **7: why arthropods are the largest group.** Reasoning beyond the text (exoskeleton, small size, flight, metamorphosis: extra knowledge). The student layer may mark it "incomplete" unless the script gives reasons.
  - 8: the water vascular system (Echinodermata).
  - 9: all vertebrates are chordates (nested sets).
  - 10: the air bladder.
  - 11: bird flight modifications.
  - **12: could oviparous and viviparous mothers have equal numbers of young?** Reasoning (survival, parental care) not in the text, so extra.
  - **13: "Segmentation first observed in":** Annelida.
  - **14, match:** operculum → Osteichthyes; parapodia → Annelida; scales → Reptilia; comb plates → Ctenophora; radula → Mollusca; hairs → Mammalia; choanocytes → Porifera; gill slits → Cyclostomata and Chondrichthyes. A **matching game** with drag lines, checked by code.
  - **15: parasites on humans.** The chapter gives *Taenia*, *Fasciola*, *Ascaris*, *Wuchereria*, *Ancylostoma* and the leech *Hirudinaria*. **Mosquitoes are vectors, not parasites in the strict sense.** The answer key must not list them as parasites.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| A wrong-species image (sea lily for *Antedon*, any frog for *Rana*) | The **living-things library gate**: species-verified images with licence and identifier |
| Genus names misspelled or not italic (*Bangarus*, *Chameleon*) | A taxonomy name check (GBIF/COL) plus a typography rule: italics from the font property, genus capitalised |
| A coelom cross-section with mesoderm on the wrong side | The fixed germ-layer colour convention; the cross-section triad from one template |
| A symmetry claim not matching the shown animal | The computed mirror test on the mesh |
| Comb-jelly rainbow called bioluminescence | A film-kit rule: ctenophore daylight shimmer = light scattering |
| The book's over-generalisations stated as absolute ("all", "no", "always") | A **qualifier check**: every absolute in the book (all cyclostomes are parasites; no ear openings; two pairs of limbs; gill slits absent) is checked against its own examples; if an example breaks it, the line says "zyadatar" |
| Summary sentences copied with errors (chitin for molluscs; cyclostomes most primitive chordates) | A cross-check that summary claims match the section text |
| Hearts animated with wrong mixing (the amphibian ventricle fully separated) | The chamber-series template with the class table |
| The key tree disagreeing with the phylum cards | **One data table** (features × phyla) drives the key, the cards and Table 4.2 |
| Mosquitoes listed as parasites | A term rule: vector ≠ parasite |

## Tools and BIE status
- **Font-style-aware reading (italics):** pdfplumber is available and works (132 italic words read). MISSING in BIE's reading stage. A small change with big value: binomials are tagged at reading time.
- **Taxonomy check:** the GBIF API (CC0 backbone) or Catalogue of Life (CC-BY). MISSING.
- **Species-verified image library:** a **GATE**. Sources: Wikimedia Commons (licence per file) and iNaturalist research-grade photos (licence per photo; many CC-BY-NC, so check commercial use). A species ID plus the licence recorded per image.
- **3D anatomy:** cross-section templates (coelom, germ layers) are simple to build in-house. Animal models (starfish, jellyfish, earthworm …) need licensed models or procedural geometry (Blender, own work).
- **Mirror-symmetry test:** trimesh (MIT). MISSING.
- **Physics links:** the lever kit (legs), hydraulics (tube feet), buoyancy (fish). MISSING as reusable blocks.
- **Trait data table** (features × phyla, classes) as one source for keys, cards, tables and games. MISSING (simple JSON, with values from the book plus flagged qualifiers).

## New line kinds from this chapter
1. **Cut-plane symmetry test** (computed mirror check).
2. **Colour-coded germ layers** (one convention for all films).
3. **Cross-section triad** (coelom).
4. **Dichotomous key tree** (classification growing with the chapter).
5. **Phylum card** (organism + body plan + feature checklist from data).
6. **Body-plan morph** (polyp ↔ medusa; molluscan plan → snail, clam, octopus).
7. **Micro-mechanism in slow motion** (nematocyst).
8. **Muscle-wave locomotion** (earthworm, computed).
9. **Hydraulic mechanism** (tube feet, computed).
10. **Growth through moulting.**
11. **Diversity bar** (data).
12. **Reclassification story** (hemichordates).
13. **Mirror-pair comparison** (chordate against non-chordate).
14. **Larva-to-adult transformation** (tunicate).
15. **Nested sets** (Venn logic).
16. **Heart-chamber series** (one organ across classes).
17. **Physiology curve** (ectotherm against endotherm).
18. **Exception spotlight** (the rule, then the animal that breaks it).
19. **Living grid** (Table 4.2 interactive).
20. **Light-effect disambiguation** (scattering against bioluminescence).

Families:
- 1–5, 13, 15 and 19 form a new **"Vargikaran aur pehchaan"** sub-kit inside "Sookshm duniya" / living-things. The key tree and the phylum card are the core blocks for the plant kingdom (Biology 3) and animal kingdom (Biology 4) chapters and for later taxonomy.
- 8, 9 and the buoyancy line are in "Asli niyam se chalti cheezein" (physics in living bodies).
- 16 belongs to **"Vikas ki kahani"** (organ series across classes), told with care: the book gives chamber counts, not evolution.
- 18 and 20 join "Galat dhaarna todna".
- 12 joins "Itihaas aur kahani" (science changes its mind).

## Ideas this chapter gave
- **One data table drives everything.** For classification chapters the facts are a grid. If the grid is the single source, the key tree, the phylum cards, the comparison tables, the quizzes and the matching games can never disagree. This is code doing the work that AI would otherwise repeat (and drift on).
- **A "qualifier check" is a cheap, strong code check.** The book's absolutes ("all", "no", "absent") can be tested against the book's own example lists. Six such clashes were found here (cyclostomes, reptile ears, mammal limbs, mollusc shells, gill slits, amphibian fertilisation). The same check works on every biology chapter.
- **Read italics at reading time:** a few lines in the reading stage (font name contains "Italic") give BIE correct scientific names for free.
- **Biology needs physics blocks:** levers (legs), hydraulics (tube feet, earthworm), buoyancy (fish) and optics (comb jellies). Building physics blocks once pays off across subjects.
