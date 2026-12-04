# Khaka: Biology 11, Chapter 3, Plant Kingdom (kebo103)

Read fully on 4 Dec 2026. 14 pages, 5 figures:
- algae: Volvox, Ulothrix, Laminaria, Fucus, Dictyota, Porphyra, Polysiphonia;
- bryophytes: Marchantia female and male, Funaria, Sphagnum;
- pteridophytes: Selaginella, Equisetum, a fern, Salvinia;
- gymnosperms: Cycas, Pinus, Ginkgo;
- angiosperms: a dicot and a monocot.

1 table (Table 3.1, algae classes, scrambled in the text) and 11 exercises.

## What kind of chapter this is

**A gallery with a story under it.** On the surface: five groups of plants, many named organisms, and many structures to label (holdfast, stipe, frond; antheridiophore, archegoniophore, gemma cup; foot, seta, capsule; strobilus; dwarf and long shoots).

Under it, the real story of plant evolution:
- from water to land;
- from a dominant haploid gametophyte (mosses) to a dominant diploid sporophyte (ferns onward);
- heterospory leading to seeds (Selaginella → gymnosperms);
- naked seeds leading to seeds in fruits.

A golden film needs:
- **true pictures of many real organisms** (the living-things library again);
- **life cycles in the ploidy colour convention** (n and 2n), proposed after Biology 2;
- an **overview that shows the trend:** the gametophyte shrinking and the sporophyte growing, group by group (extra knowledge in the S-11 spirit, but it makes the whole chapter one story).

**Rationalisation hole:** the section on plant life cycles and alternation of generations (haplontic, diplontic, haplo-diplontic) was removed, yet **exercise 8 asks "diplontic"** and **exercise 4 asks the ploidy of the "primary endosperm nucleus in dicot"** (Class 12 content). Exercise 2 asks where meiosis happens in each group. The syllabus-gap list needs these; NEET still asks life-cycle patterns.

## Section by section

### Opening: classifying plants
- **Book content:**
  - The plant kingdom has changed: fungi, and Monera and Protista with walls, are out; cyanobacteria are "not algae any more".
  - **Artificial systems:** gross morphology, vegetative characters or the androecium (Linnaeus); equal weight to vegetative and sexual characters.
  - **Natural systems:** affinities, internal features (ultrastructure, anatomy, embryology, phytochemistry); Bentham and Hooker.
  - **Phylogenetic systems:** common ancestry.
  - **Numerical taxonomy:** all characters coded, equal weight, by computer.
  - **Cytotaxonomy:** chromosomes. **Chemotaxonomy:** chemicals.
- **How a golden film shows it:**
  - Three ways of sorting the same ten plants:
    - **by look** (all tall ones together: a palm with a pine; wrong neighbours);
    - **by nature** (flowers, anatomy);
    - **by family tree** (a branching tree with a common ancestor at each fork).
  - **Numerical taxonomy:** a table of coded characters (0/1) the computer clusters into a tree (a small real computation, extra knowledge, a neat link to data).
  - A chromosome count and a chemical fingerprint as two more clues.
- **Line kinds:** **three sorts of one set** (artificial, natural, phylogenetic; NEW); **data to tree** (character matrix clustered by code; NEW).
- **Vastu-kosh:**
  - ten plant cards (palm, pine, fern, moss, mango, wheat, cactus, lotus, banyan, Cycas);
  - character matrix;
  - dendrogram;
  - chromosome spread;
  - a chemical fingerprint (chromatogram).
- **Code computes:** the clustering (scipy hierarchical clustering on a small, declared, illustrative matrix).
- **Traps:**
  - "Artificial" here does not mean fake; it means based on a few convenient features.
  - Cyanobacteria are not algae.

### 3.1 Algae
- **Book content:**
  - Chlorophyll-bearing, simple, thalloid, autotrophic, mostly aquatic; also on moist stones, soil, wood; with fungi (lichen) and animals ("**on sloth bear**").
  - Forms: colonial (Volvox), filamentous (Ulothrix, Spirogyra), massive kelps.
  - **Reproduction:**
    - fragmentation;
    - zoospores (flagellated);
    - isogamy (Ulothrix: flagellated, equal; Spirogyra: non-flagellated, equal);
    - anisogamy (Eudorina);
    - oogamy (Volvox, Fucus).
  - **Uses:**
    - at least half of Earth's CO₂ fixation;
    - dissolved oxygen;
    - primary producers;
    - about 70 marine algae eaten (Porphyra, Laminaria, Sargassum);
    - hydrocolloids: algin (brown), carrageen (red);
    - agar (Gelidium, Gracilaria) for microbe culture, ice cream and jellies;
    - Chlorella as space food.
  - **Chlorophyceae (green):**
    - unicellular, colonial or filamentous; chlorophyll a and b;
    - chloroplasts discoid, plate-like, reticulate, cup-shaped, spiral or ribbon;
    - pyrenoids (protein + starch); oil;
    - wall: cellulose inside, pectose outside;
    - zoospores; iso-, aniso- or oogamy;
    - Chlamydomonas, Volvox, Ulothrix, Spirogyra, Chara.
  - **Phaeophyceae (brown):**
    - marine; Ectocarpus to kelps up to 100 m;
    - chlorophyll a and c, carotenoids, xanthophylls (fucoxanthin, olive to brown);
    - laminarin, mannitol;
    - cellulose wall + algin;
    - holdfast, stipe, frond;
    - pear-shaped biflagellate zoospores (unequal, lateral flagella);
    - union of gametes in water or the oogonium;
    - Ectocarpus, Dictyota, Laminaria, Sargassum, Fucus.
  - **Rhodophyceae (red):**
    - r-phycoerythrin; marine, warm; both near the surface and deep;
    - mostly multicellular; floridean starch (like amylopectin and glycogen);
    - non-motile spores and gametes; oogamy with complex post-fertilisation development;
    - Polysiphonia, Porphyra, Gracilaria, Gelidium.
  - Table 3.1: pigments, food, wall, flagella and habitat for the three classes.
- **How a golden film shows it:**
  - **Algae gallery at true scale:**
    - a Volvox colony rolling (a sphere of cells with daughter colonies inside);
    - Spirogyra's **spiral ribbon chloroplasts** (the defining look; it must be exact);
    - Ulothrix filaments;
    - Chara's whorls;
    - then up to a kelp forest (3D) with fish, the holdfast gripping rock, stipe and fronds swaying.
  - **The three gamete types as three dances:**
    - two equal swimmers meet (isogamy);
    - a big and a small swimmer (anisogamy);
    - a big still egg and a small swimmer (oogamy: Volvox, Fucus).
  - **Why red algae live deep** (extra knowledge, physics-true):
    - a column of sea water;
    - sunlight entering: red light dies out in the first few metres, blue-green reaches deepest;
    - green algae near the top;
    - red algae lower, their phycoerythrin catching the blue-green light that is left.
    - The colours of light fade by depth, from data on water absorption.
  - **Algae in daily life:**
    - agar from Gelidium: a lab petri dish with bacterial colonies, and ice cream and jelly (extra: Indian kulfi or jelly dessert);
    - Chlorella as a space-food tablet;
    - seaweed as food.
    - Navin-style links to things the learner knows.
  - **Table 3.1 as BIE's own grid** (S-10), rows lighting one at a time.
- **Line kinds:**
  - **organism gallery by class** (with true-scale bars);
  - **gamete-type comparison** (iso, aniso, oo as motions);
  - **depth-light column** (NEW: physics of light in water explains distribution);
  - **daily-life product link**;
  - comparison grid.
- **Vastu-kosh:**
  - Volvox, Chlamydomonas, Ulothrix, Spirogyra (spiral chloroplasts, pyrenoids), Chara;
  - Eudorina;
  - kelp forest (Laminaria, holdfast, stipe, frond);
  - Fucus;
  - Sargassum;
  - Ectocarpus;
  - Dictyota;
  - Porphyra;
  - Polysiphonia;
  - Gelidium;
  - Gracilaria;
  - petri dish with agar;
  - ice cream and jelly;
  - Chlorella tablet;
  - sea column with light colours;
  - gametes (iso, aniso, oo).
- **Code computes:**
  - light attenuation by wavelength in water (from absorption data);
  - true sizes from the size table;
  - the comparison grid from a class-fact table.
- **Traps:**
  - **"On sloth bear":** algae are known to grow on the fur of *sloths* (the slow tree mammals of South America), not on sloth bears. This is a likely book error (to verify against a source before any film). NEET follows NCERT, so this goes to Navin's exam-against-true decision list.
  - Spirogyra gametes are non-flagellated yet isogamous (a classic trap).
  - Brown algae have chlorophyll c, not b; red algae have chlorophyll d (the table).
  - Red algae have no flagella at all (the table: "Absent").
  - "Pectose" is the outer wall layer in green algae (exam wording).

### 3.2 Bryophytes
- **Book content:**
  - Mosses and liverworts, in moist shaded hills; the "amphibians of the plant kingdom" (they live on soil but need water for sex); succession on bare rock.
  - Thalloid; rhizoids; no true roots, stems or leaves.
  - **The haploid gametophyte is the main body.** Multicellular sex organs: the antheridium (biflagellate antherozoids) and the flask-shaped archegonium (one egg). Antherozoids swim in water to the archegonium.
  - The zygote does not undergo meiosis at once; it forms a **multicellular sporophyte, attached to and fed by the gametophyte**. Meiosis gives spores, which give gametophytes.
  - **Uses:**
    - food for animals;
    - Sphagnum peat (fuel, packing living material);
    - the first colonisers with lichens, breaking down rock;
    - mats prevent erosion.
  - **Liverworts:**
    - moist shady banks, bark, woods;
    - Marchantia thallus dorsiventral, pressed to the ground; leafy ones with leaf-like appendages in two rows;
    - fragmentation; **gemmae in gemma cups**;
    - sex organs on the same or different thalli;
    - sporophyte foot, seta, capsule.
  - **Mosses:**
    - **protonema** (from a spore: creeping, green, filamentous), then the **leafy stage** (from the secondary protonema as a lateral bud; upright axes with spiral leaves; branched multicellular rhizoids; sex organs at the apex);
    - fragmentation and budding;
    - a more elaborate sporophyte (foot, seta, capsule);
    - spore dispersal;
    - Funaria, Polytrichum, Sphagnum.
  - Fig 3.2 labels.
- **How a golden film shows it:**
  - **A moss mat on a hill rock after rain** (an Indian hill station). Zoom in: green leafy shoots, brown stalks with capsules on top.
  - **The bryophyte life cycle in ploidy colours:**
    - the green shoot is **n (haploid colour)**, the main plant;
    - at the tip, an antheridium releases swimmers into a raindrop film;
    - they swim to an archegonium's neck and one fertilises the egg (the zygote turns **2n colour**);
    - the zygote grows into the stalk and capsule (sporophyte, 2n), **standing on the n plant and fed by it** (an arrow of food from n to 2n);
    - inside the capsule meiosis gives n spores;
    - spores land, grow a protonema, then buds, then new leafy shoots.
  - **Marchantia:** gemma cups like tiny bowls holding green discs, splashed out by raindrops (extra: splash dispersal) to grow new plants; male and female thalli with their umbrella-like stalks (antheridiophore, archegoniophore).
  - **Pioneers:** a bare rock, lichens, then mosses, then soil, then grasses (succession time-lapse, extra knowledge, linking to the ecology chapter).
  - Sphagnum peat bog; peat used as fuel and as packing (holding water).
- **Line kinds:**
  - **life cycle with ploidy colours and dominance** (NEW form: who feeds whom);
  - **water-dependent fertilisation** (swimming sperm);
  - dispersal by splash;
  - succession time-lapse;
  - BIE's own labelled figure (S-10: walk "is figure", name the parts in order).
- **Vastu-kosh:**
  - moss mat;
  - Funaria (leafy shoot, rhizoids, sporophyte with foot, seta, capsule);
  - Polytrichum;
  - Sphagnum and peat;
  - protonema;
  - Marchantia (female thallus with archegoniophore, male thallus with antheridiophore, gemma cups, rhizoids);
  - antheridium;
  - archegonium (flask, neck, egg);
  - biflagellate antherozoid;
  - raindrop film;
  - bare rock with lichens.
- **Code computes and checks:** ploidy labels at each stage (one table for the cycle; the colour check per frame).
- **Traps:**
  - **In bryophytes the visible green plant is n,** the reverse of ferns onward.
  - The sporophyte is not free-living.
  - The zygote does not undergo meiosis immediately.
  - The protonema comes from a spore; the leafy shoot is a bud on the secondary protonema.

### 3.3 Pteridophytes
- **Book content:**
  - Horsetails and ferns; medicinal, soil binders, ornamentals.
  - **The first land plants with vascular tissue** (xylem, phloem); cool damp shade, some in sand.
  - **The sporophyte is the main body** (true roots, stems, leaves); microphylls (Selaginella) or macrophylls (ferns); sporophylls; strobili or cones (Selaginella, Equisetum).
  - Meiosis in sporangia gives spores, which give a small, free-living, photosynthetic thalloid gametophyte, the **prothallus** (cool, damp, shady); water is needed for the antherozoids. Their spread is limited.
  - **Homosporous** (most) against **heterosporous** (Selaginella, Salvinia: megaspores and microspores give female and male gametophytes). The female gametophyte is retained on the sporophyte, and the embryo develops within it. **This is the precursor to the seed habit.**
  - Classes: Psilopsida (Psilotum), Lycopsida (Selaginella, Lycopodium), Sphenopsida (Equisetum), Pteropsida (Dryopteris, Pteris, Adiantum).
- **How a golden film shows it:**
  - **A fern on a damp wall** (an Indian monsoon scene). Its leaf underside has brown dots (sori, extra knowledge) full of sporangia that snap open and fling spores.
  - **The fern life cycle in ploidy colours:**
    - the big fern is **2n**;
    - spores are n;
    - a tiny heart-shaped prothallus (n, green, free-living) on wet soil;
    - swimmers in water to the archegonium;
    - the zygote (2n) grows a new fern **out of the prothallus**, which then dies.
    - **Contrast with the moss:** now the big plant is 2n and the small one n. The same colours make the flip obvious.
  - **Heterospory as a step to seeds:** Selaginella's two spore sizes, the big one staying on the plant and the embryo starting inside. "Yahin se beej ki kahani shuru hoti hai."
  - The four classes as a gallery (Psilotum's bare stems, Selaginella's small leaves and cones, Equisetum's jointed stems and strobilus, ferns' big fronds). Salvinia floating on water (an aquatic fern; Indian ponds, extra).
- **Line kinds:**
  - **life cycle with ploidy colours** (the flip against bryophytes);
  - **evolutionary step** (heterospory → seed habit; NEW: a feature as a step in a trend);
  - organism gallery;
  - mechanism close-up (a sporangium flinging spores, extra).
- **Vastu-kosh:**
  - fern (Dryopteris, Pteris, Adiantum) with sori;
  - sporangium;
  - prothallus (heart-shaped, rhizoids, antheridia, archegonia);
  - young sporophyte on the prothallus;
  - Selaginella (microphylls, strobilus, megaspores and microspores);
  - Equisetum (nodes, internodes, strobilus, rhizome);
  - Psilotum;
  - Lycopodium;
  - Salvinia floating;
  - a damp wall.
- **Traps:**
  - The prothallus is the gametophyte (n), not a young fern.
  - Pteridophytes still need water for fertilisation.
  - Heterospory is not the seed, only its precursor.

### 3.4 Gymnosperms
- **Book content:**
  - Naked seeds: the ovules are not enclosed, before and after fertilisation.
  - Medium to tall trees and shrubs; Sequoia among the tallest.
  - Tap roots; mycorrhiza (Pinus); **coralloid roots with N₂-fixing cyanobacteria (Cycas)**.
  - Stems unbranched (Cycas) or branched (Pinus, Cedrus). Leaves simple or compound; Cycas's pinnate leaves last for years. **Needles, a thick cuticle and sunken stomata** cut water loss.
  - Heterosporous: male strobili (microsporophylls, microsporangia) → **pollen grain = a highly reduced male gametophyte**; female strobili (megasporophylls with ovules).
  - Pinus has both cones on one tree; **in Cycas, male cones and megasporophylls are on different trees.**
  - The megaspore mother cell (from the nucellus) → 4 megaspores → one becomes the multicellular female gametophyte with 2+ archegonia, retained in the megasporangium.
  - The gametophytes are not free-living.
  - Pollen travels on the wind to the ovule's opening; the pollen tube carries the male gametes to the archegonia; fertilisation; the embryo forms, and the ovule becomes a seed, uncovered.
  - Fig 3.4: Cycas, Pinus (dwarf and long shoots), Ginkgo.
- **How a golden film shows it:**
  - **Pine forest** (Himalayan chir pine, an Indian example, extra knowledge): small papery male cones releasing clouds of yellow pollen; pollen grains with two air sacs drifting (true shape); woody female cones with ovules on scales.
  - A pollen grain lands near an ovule; a pollen tube grows; fertilisation inside; the **seed sits on the cone scale, uncovered** ("nanga beej"). Contrast with a mango seed hidden in fruit.
  - **Cycas** in a garden (common in Indian parks): a male tree with a big cone, a female tree with a crown of megasporophylls bearing ovules. **Two separate trees.** Coralloid roots coming up out of the soil with blue-green cyanobacteria inside (a cross-section).
  - **Adaptations:** a needle beside a broad leaf; a cross-section showing the thick cuticle and the stomata sunk in pits. Snow on pine needles (cold, dry, windy).
  - **Size:** a Sequoia beside the Qutub Minar for scale (an Indian anchor, extra; heights from sources: Sequoia more than 100 m against the Qutub Minar 72.5 m).
- **Line kinds:**
  - **contrast of seed exposure** (naked against enclosed);
  - pollination by wind (true pollen shape);
  - **adaptation cross-section** (structure → function);
  - **Indian scale anchor** (NEW habit: compare sizes with Indian landmarks);
  - two-tree (dioecious) scene.
- **Vastu-kosh:**
  - pine tree (long and dwarf shoots, needles);
  - male and female cones;
  - winged pollen grains;
  - ovule;
  - pollen tube;
  - archegonia;
  - seed on a scale;
  - Cycas male and female plants;
  - coralloid roots;
  - cyanobacteria;
  - Ginkgo leaves (fan-shaped) and seeds;
  - Cedrus (deodar, the Indian Himalayan cedar);
  - Sequoia;
  - Qutub Minar silhouette;
  - needle cross-section with sunken stomata.
- **Code computes:** scale comparisons (sourced heights).
- **Traps:**
  - **Pinus: both cones on one tree; Cycas: separate trees.** A favourite exam item.
  - The pollen grain *is* the male gametophyte (reduced).
  - "Naked" means not inside an ovary or fruit, not "without a coat".
  - Cycas is not a palm, though it looks like one (extra knowledge).

### 3.5 Angiosperms
- **Book content:**
  - Pollen and ovules in flowers; seeds in fruits; huge range, from the smallest **Wolffia** to Eucalyptus over 100 m.
  - Food, fodder, fuel, medicines.
  - Dicots and monocots (Fig 3.5).
- **How a golden film shows it:**
  - A mango flower, then a fruit, then the seed inside: "seed in fruit".
  - **The size range:** Wolffia (a dot on a fingertip, about 1 mm, sourced) against a eucalyptus tall as a 30-storey building.
  - **Dicot against monocot** in a side-by-side (extra knowledge, needed for Chapter 5): net against parallel veins; flower parts in 4s and 5s against 3s; tap against fibrous roots; two cotyledons against one (a gram seed against a maize grain, opened).
- **Line kinds:** size extremes; paired comparison; daily-life uses.
- **Vastu-kosh:**
  - mango flower and fruit;
  - Wolffia on a fingertip;
  - eucalyptus;
  - a dicot plant (gram or mustard);
  - a monocot plant (maize or wheat);
  - leaves (net and parallel veins);
  - seeds (gram and maize, opened).
- **Traps:**
  - The book's two classes (dicotyledons, monocotyledons) are the older system; today's APG differs (review page only).

### The whole-chapter overview (extra, S-11)
- **How a golden film shows it** (one minute at the end): five groups in a row, each with its life cycle drawn as two circles, **n and 2n, sized by dominance:**
  - algae: mostly n;
  - bryophytes: big n, small 2n riding on it;
  - pteridophytes: big 2n, small free n;
  - gymnosperms: big 2n, tiny n hidden inside;
  - angiosperms: big 2n, n reduced to a few cells.
  - The **water-for-fertilisation** icon fades from left to right. The seed appears at gymnosperms; the fruit wraps it at angiosperms.
- **Line kind:** **evolutionary trend across groups** (NEW: one picture of the whole kingdom's story).

### Exercises
- The basis of algae classification (pigments, food, wall, flagella).
- **Where meiosis happens** in a liverwort or moss (capsule), a fern (sporangia), a gymnosperm (micro- and megasporangia), an angiosperm (anther and ovule). Not taught in this rationalised chapter; gap.
- Groups with archegonia: bryophytes, pteridophytes, gymnosperms.
- **Ploidy questions:**
  - moss protonema (n);
  - **primary endosperm nucleus of a dicot (3n; Class 12 content, gap)**;
  - moss leaf (n);
  - fern prothallus (n);
  - Marchantia gemma (n);
  - monocot meristem (2n);
  - liverwort ovum (n);
  - fern zygote (2n).
  This is a perfect **game**: drag each cell to n, 2n or 3n.
- Economic importance of algae and gymnosperms.
- Why gymnosperms and angiosperms are separate.
- Heterospory (Selaginella, Salvinia).
- Terms (protonema, antheridium, archegonium, **diplontic (gap)**, sporophyll, isogamy).
- Differences (red against brown algae; liverwort against moss; homo- against heterosporous).
- Match (Chlamydomonas: alga; Cycas: gymnosperm; Selaginella: pteridophyte; Sphagnum: moss).
- Gymnosperm features.
- "ferm" (typo).

## Predicted faults and their checks

| Fault | Check |
|---|---|
| Organism pictures wrong (Spirogyra chloroplasts as blobs, a moss sporophyte standing alone, the fern gametophyte missing or fern-shaped, male and female pine cones swapped, Cycas as a palm) | Organism kit with key visual features per species; a vision check against the feature list; verified photos |
| Ploidy colours wrong at a stage (the moss leafy shoot shown 2n, the prothallus 2n) | One ploidy table per life cycle; a per-frame colour check (the convention from Biology 2) |
| Dominance shown wrongly (the moss sporophyte as big as the plant) | Relative sizes from the kit; the dominance rule per group |
| Book claim spoken as fact when likely wrong ("algae on sloth bear") | To-verify list; Navin's exam-against-true card |
| Exercises asking untaught content (diplontic, primary endosperm nucleus, meiosis sites) | Syllabus-gap list; the writer teaches the needed basics as extra knowledge |
| Table 3.1 rows scrambled | Page-image table reading; a class-fact table as the single source |
| Scale lies (a kelp drawn small; Wolffia large) | Size table; a scale bar or a familiar anchor in each comparison |

## Tools and BIE status
- **Living-things library** (plants wing: algae, bryophytes, pteridophytes, gymnosperms, angiosperms): MISSING. Needs verified photos (iNaturalist research-grade, Wikimedia with licences), accurate illustrations with labelled parts, local names, sizes.
- **Life-cycle engine with ploidy colours and dominance:** MISSING. It is now needed in Biology 2, 3 and 10 (cell cycle) and in Class 12.
- **Ocean light attenuation:** simple data and code; MISSING.
- **Clustering demo:** scipy (demo_proven).

## New line kinds from this chapter
1. **Three sorts of one set:** artificial, natural, phylogenetic.
2. **Data to tree:** a character matrix clustered by code.
3. **Organism gallery by class**, at true scale.
4. **Gamete-type comparison:** iso, aniso, oo as motions.
5. **Depth-light column:** the physics of light in water explains where algae live.
6. **Life cycle with ploidy colours and dominance:** who is big, who feeds whom.
7. **Water-dependent fertilisation:** swimming sperm in a film of water.
8. **Evolutionary step:** heterospory → seed habit.
9. **Contrast of seed exposure:** naked against enclosed.
10. **Adaptation cross-section:** structure → function (sunken stomata).
11. **Indian scale anchor:** sizes against familiar Indian landmarks.
12. **Evolutionary trend across groups:** the whole kingdom in one picture.

Families:
- 1, 2 and 3 are in "Vargikaran aur naam".
- 4, 6 and 7 are in the life-cycle sub-kit (with n/2n colours).
- 5 is in "Asli niyam se chalti cheezein" (physics in biology).
- 8 and 12 are in a proposed **"Vikas ki kahani"** (evolution story: change across groups or time). It will grow in the Animal Kingdom, evolution (Class 12) and geography's deep time.
- 9 and 10 are comparisons and structure-function.
- 11 is a cross-cutting style habit.

## Ideas this chapter gave
- **The n/2n colour convention pays off most here:** the moss-to-fern flip becomes visible in one glance, and the whole chapter becomes one evolution story.
- **Physics explains biology** (the depth-light column for red algae). BIE's physics engines serve biology too; the families are not walls.
- **Indian anchors for scale** (Qutub Minar, a 30-storey building, a fingertip) make sizes memorable, Navin's way.
- **Exercises reveal the syllabus gaps** most clearly in Biology. Each chapter's exercise list should be checked against its own body by code ("an exercise needs X, the body never teaches X"; the writer rule already exists).
