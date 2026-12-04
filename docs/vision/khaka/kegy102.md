# Khaka: Geography 11 (India: Physical Environment), Chapter 2, Structure and Physiography (kegy102)

Read fully on 4 Dec 2026. 9 pages, 8 figures (a gorge, India physical map, Himalaya, northern plain, peninsular plateau, Indian desert, coastal plains, an island), 2 MCQs, 3 short and 3 long questions, 2 activities.

## What kind of chapter this is

**India's body, from deep time to today.** The chapter has two layers:
1. Geology: how India's three blocks came to be (an old rigid plateau, young Himalaya, a plain filled with river mud), with the Indian plate's journey north.
2. Physiography: six land regions (mountains, northern plain, peninsular plateau, desert, coasts, islands), each with landforms and facts (heights, widths, names).

A golden film needs three new powers:
- **deep-time animation** from a real plate model (BIE has pygplates and the Müller 2019 model, demo_proven);
- **3D relief and cross-sections** of real terrain (GMT earth relief, demo_proven);
- **landform-making processes** shown truthfully (a meander becoming an oxbow lake, a fault block dropping into a rift valley, a barchan moving with its horns downwind, a coast drowning or emerging).

All of it sits on the India map, so **the boundary decision blocks this chapter too**, and the many named places need a gazetteer.

## Section by section

### Opening: the Earth's history and the Indian plate
- **Book content:**
  - The Earth is about 4600 million years old; endogenic and exogenic forces.
  - The Indian plate was south of the equator, larger, with the Australian plate part of it. It broke; Australia went south-east and India north, and India is still moving.
  - Three geological divisions: the Peninsular Block, "the Himalayas and other Peninsular Mountains", the Indo-Ganga-Brahmaputra plain.
- **How a golden film shows it:**
  - **India's journey, from the real reconstruction:**
    - a globe with the Müller 2019 plate model (pygplates);
    - a time counter running from about 200 Ma to today;
    - Gondwana breaks; India separates from Antarctica and Australia and speeds north;
    - it meets Asia (about 50 Ma, extra knowledge from the model, not the book) and the Himalaya rise;
    - the counter keeps running into the present, with India still pushing (about 5 cm per year, extra knowledge, sourced).
  - The two kinds of forces: endogenic (from inside, building) against exogenic (from outside, wearing), as a builder and a sculptor working on the same land.
- **Line kinds:**
  - **deep-time animation** (NEW: real reconstruction with a time counter);
  - two forces (analogy: builder and sculptor).
- **Vastu-kosh:**
  - globe with plates (pygplates);
  - time counter;
  - India's outline through time: the model's polygons. Political boundaries never appear on ancient maps; only the plate shape.
- **Code computes:** plate positions per time step (pygplates + the Müller 2019 rotation file); motion rates.
- **Traps:**
  - "**Himalayas and other Peninsular Mountains**" is the book's phrase, but the Peninsular Block is called rigid and old. The meaning is the *extra-peninsular* (young) mountains. The film says "Himalaya aur doosre naye pahad". The review page notes the wording.
  - Whatever the film says of dates beyond the book must come from the model or a cited source.

### The Peninsular Block
- **Book content:**
  - Its northern edge runs from Kachchh along the Aravali's west flank near Delhi, then parallel to the Yamuna and Ganga, to the Rajmahal hills and the Ganga delta.
  - Extensions: Karbi Anglong and the Meghalaya plateau; Rajasthan. The Malda fault separates the north-east.
  - Ancient gneisses and granites, rigid since the Cambrian. Vertical movements and block faulting:
    - rift valleys of the Narmada, Tapi and Mahanadi;
    - Satpura block mountains.
  - Relict and residual mountains: Aravali, Nallamala, Javadi, Veliconda, Palkonda, Mahendragiri.
  - Shallow valleys with low gradients; east-flowing rivers make deltas (Mahanadi, Krishna, Kaveri, Godavari).
  - Activity: compare the gradients of Himalayan and Peninsular rivers.
- **How a golden film shows it:**
  - The block outlined on the relief map, with its northern boundary line drawn exactly through the named places.
  - **Block faulting animated:** a slab cracks along two faults; the middle drops (rift valley, graben: the Narmada) or rises (block mountain, horst: the Satpura). A river then takes the trough.
  - **Old against young mountains:** the rounded, worn Aravali beside the sharp Himalaya, with the ages on screen. The Aravali is among the oldest fold mountains on Earth (extra knowledge, a common exam line).
  - **Gradient computed:** Himalayan against Peninsular river profiles from DEM data (elevation against distance), the slope as a number (the activity done by code).
- **Line kinds:**
  - boundary tracing;
  - **landform process** (fault → rift or block mountain; NEW);
  - comparison by age;
  - **river profile** (DEM-computed; NEW).
- **Vastu-kosh:**
  - relief map;
  - fault-block 3D model;
  - granite and gneiss textures;
  - Aravali and Himalaya views (licensed photos with location);
  - delta shapes;
  - river profile plot.
- **Code computes:** river profiles and gradients (GMT or pygmt on earth relief); the boundary line from the named places (gazetteer).
- **Traps:**
  - A rift valley is a dropped block, not a river-cut valley.
  - East-flowing rivers make deltas; west-flowing ones mostly make estuaries (extra knowledge, needed by exercise 2.iii).

### The Himalayas (young mountains)
- **Book content:**
  - Young, weak and flexible; still active: faults, folds and thrusts.
  - Tectonic origin; youthful rivers: gorges, V-shaped valleys, rapids, waterfalls (Fig 2.1, a gorge).
- **How a golden film shows it:**
  - **Folding animated:** layers of rock pushed from the south fold up and break into thrusts as India pushes into Asia (a 2D cross-section with layers).
  - Youthful-river landforms as a set: a V-valley cut by a fast river, a gorge, rapids, a waterfall. Real places named from licensed photos with locations (e.g. the Indus gorge; extra knowledge, verified).
- **Line kinds:** **cross-section process** (folding; NEW for geography); landform set (identification).
- **Vastu-kosh:**
  - layered rock cross-section;
  - V-valley;
  - gorge;
  - rapids;
  - waterfall (real, verified locations).
- **Traps:**
  - **Fig 2.1 "A Gorge" has no place name.** A film must not guess the location of the book's photo. BIE's own picture is a named, verified place.

### Indo-Ganga-Brahmaputra plain (geology)
- **Book content:**
  - Originally a geosynclinal depression, at its maximum in the third phase of Himalayan formation, "about 64 million years ago".
  - Filled by Himalayan and Peninsular sediments; alluvium 1,000–2,000 m deep.
- **How a golden film shows it:**
  - **Cross-section, south to north:** the Peninsular basement dips under the plain; a trough 1–2 km deep fills with layers of river mud (time-lapse); the Himalaya rise beyond. The depth is on a true vertical scale with an exaggeration label.
- **Line kinds:** **cross-section with fill** (NEW); time-lapse.
- **Code computes:** the cross-section geometry (schematic but with the book's numbers: 1,000–2,000 m).
- **Traps:**
  - **"About 64 million years ago" for the third Himalayan phase is doubtful.** Most sources date the main Himalayan uplift phases much later (Miocene to Pleistocene). Say the book's number only if it is checked against a source; the review page holds the question (D1-06).
  - A cross-section's vertical exaggeration must be stated, or the depths mislead.

### Physiography: six divisions
- **Book content:** physiography = structure + process + stage. Six divisions: northern and north-eastern mountains, northern plain, peninsular plateau, Indian desert, coastal plains, islands (Fig 2.2, India physical map).
- **How a golden film shows it:** **one relief map of India** (official boundary, decision pending), the six regions lighting up one by one in their own colours. That colour key is kept across all of Geography's films (the N2 book-wide colour idea).
- **Line kind:** region reveal (map locate for areas).
- **Vastu-kosh:** physical map (relief shading, rivers, region polygons). Region polygons are needed from an authoritative source or drawn from relief and geology data with care.

### The northern and north-eastern mountains
- **Book content:**
  - Parallel ranges ("Greater Himalayan range, which includes the Great Himalayas and the Shiwalik").
  - **Orientation:** NW–SE in north-west India; E–W in Darjiling and Sikkim; "in Arunachal Pradesh they are from southwest to the northwest"; N–S in Nagaland, Manipur and Mizoram.
  - The Great Himalayan range is 2,500 km long, 160–400 km wide.
  - A wall, and a climatic, drainage and cultural divide.
- **How a golden film shows it:**
  - A relief flight along the arc from Kashmir to Arunachal; an arrow showing the range direction turns as the arc bends (NW–SE → E–W → SW–NE → N–S in the north-east hills).
  - **The divide shown four ways:**
    - monsoon clouds stopped on the south face (climate);
    - rivers splitting to two sides (drainage);
    - cold dry winds blocked from Central Asia (extra knowledge: a winter barrier);
    - cultures on either side.
- **Line kinds:** relief flight; **direction along a curve** (NEW: orientation changing along a feature); one feature, many roles.
- **Code computes:** range orientation from DEM ridge lines; lengths along the arc.
- **Traps:**
  - **"In Arunachal Pradesh they are from southwest to the northwest" is a misprint** (SW to NE). The film says the true direction.
  - **Rationalisation hole:** the Himalayan parallel ranges (Himadri, Himachal, Shiwalik) and the regional divisions (Kashmir, Himachal and Uttarakhand, Darjiling and Sikkim, Arunachal, the eastern hills) were cut. "Greater Himalayan range, which includes the Great Himalayas and the Shiwalik" is confused. **Exercise 2(ii) asks about the cold desert (Ladakh), which the body no longer teaches.** These go to the syllabus-gap list; the film teaches the three ranges and Ladakh as extra knowledge (CBSE, CUET and UPSC still ask).

### The northern plain
- **Book content:**
  - Alluvium of the Indus, Ganga and Brahmaputra; 3,200 km E–W; 150–300 km wide; 1,000–2,000 m deep.
  - **From north to south:**
    - **Bhabar:** 8–10 km at the slope break; boulders; streams disappear;
    - **Tarai:** 10–20 km; streams re-emerge; marshy; rich forest and wildlife;
    - **alluvial plains:** Bhangar (old), Khadar (new).
  - Mature landforms: sand bars, meanders, oxbow lakes, braided channels; Brahmaputra riverine islands; floods and shifting courses.
  - Deltas: the Sundarbans.
  - 50–150 m elevation, featureless.
  - Haryana and Delhi form the Indus–Ganga water divide.
  - The Brahmaputra flows NE → SW, then turns about 90° south at Dhubri into Bangladesh.
  - Crops: wheat, rice, sugarcane, jute; a large population.
- **How a golden film shows it:**
  - **The Bhabar–Tarai–alluvial profile, as a cross-section with water:**
    - a river leaves the Shiwalik and drops boulders on the steep break (Bhabar);
    - the water sinks into the gravel and the stream line disappears;
    - further down, where finer soil starts, it rises again as springs and marsh (Tarai: tall grass, a rhino or swamp deer, extra knowledge of Tarai wildlife, verified);
    - then the old high terrace (Bhangar, kankar nodules, extra knowledge) above the new floodplain (Khadar), renewed by each flood.
  - **The meander-to-oxbow process:** a river bend grows by eroding the outer bank and depositing on the inner; two bends meet; the river cuts through and the old loop is left as a lake. Time-lapse from a simple meander model. Braided channels as many threads around sand bars (the Brahmaputra). Majuli as the great river island (extra knowledge).
  - **Water divide:** rain on Delhi's west runs to the Indus, on its east to the Ganga (relief and drainage computed).
  - **Dhubri turn:** the Brahmaputra's path traced, the 90° bend highlighted.
  - The plain's crops and people as a living map (extra knowledge, census density).
- **Line kinds:**
  - **cross-section with water** (NEW: groundwater and surface flow in a profile);
  - **landform process over time** (meander → oxbow; NEW);
  - water divide;
  - path trace;
  - living-map overlay.
- **Vastu-kosh:**
  - Shiwalik foothill slope with boulders;
  - gravel cross-section;
  - marsh with tall grass;
  - Tarai animals (verified species);
  - terrace profile (Bhangar and Khadar);
  - meandering river;
  - oxbow lake;
  - braided river;
  - Majuli island;
  - Sundarbans delta (mangroves; verified photos);
  - crops (wheat, rice, sugarcane, jute).
- **Code computes:**
  - drainage divides from the DEM (flow direction);
  - the Brahmaputra path (Natural Earth rivers or HydroSHEDS; licence);
  - the meander time-lapse (a simple model).
- **Traps:**
  - **Bhangar is old, Khadar is new.** Students swap them; colour-code them consistently.
  - Bhabar comes before Tarai going south.
  - The "featureless" plain still has bluffs, levees and terraces (extra knowledge, only if useful).

### The peninsular plateau
- **Book content:**
  - 150 m rising to 600–900 m; an irregular triangle (Delhi ridge, Rajmahal, Gir, Cardamom); NE extensions Shillong and Karbi Anglong.
  - Patland plateaus: Hazaribagh, Palamu, Ranchi, Malwa, Coimbatore, Karnataka.
  - Oldest and most stable; "general elevation … from the west to the east" (river flow proves it).
  - Features: tors, block mountains, rift valleys, spurs, bare rocks, hummocky hills, quartzite dykes (water storage). Black soil in the west and north-west.
  - Uplift and submergence, faults: the **Bhima fault** (seismic).
  - Ravines of Chambal, Bhind, Morena.
  - **Three groups:**
    - **Deccan Plateau:**
      - Western Ghats: Sahyadri; Nilgiri; Anaimalai and Cardamom. About 1,500 m, rising from north to south.
      - Anaimudi 2,695 m (the highest of the peninsula), Dodabetta 2,637 m.
      - Most rivers rise there.
      - Eastern Ghats: discontinuous and eroded (Javadi, Palconda, Nallamala, Mahendragiri).
      - The two meet at the Nilgiris.
    - **Central Highlands:**
      - the Aravali on the west;
      - the Satpura, 600–900 m, relict;
      - the extension to Jaisalmer under longitudinal dunes and barchans;
      - metamorphic rocks (marble, slate, gneiss);
      - 700–1,000 m, sloping north and north-east;
      - Yamuna tributaries from the Vindhyan and Kaimur;
      - the Banas, the Chambal's only significant tributary from the Aravali;
      - the Rajmahal hills; Chotanagpur's minerals.
    - **North-eastern plateau:**
      - a fault between the Rajmahal hills and the Meghalaya plateau, filled by rivers;
      - Garo, Khasi and Jaintia hills (named after their peoples); Karbi Anglong;
      - minerals (coal, iron ore, sillimanite, limestone, uranium);
      - heavy SW-monsoon rain, so an eroded surface; Cherrapunji bare and rocky.
- **How a golden film shows it:**
  - **The tilted table:** the plateau as a table higher on the west edge, so the big rivers (Godavari, Krishna, Kaveri, Mahanadi) all run east to the Bay. The Narmada and Tapi run west through their rift valleys: the exception, explained by the faults.
  - **Western against Eastern Ghats:**
    - a continuous high wall against broken low hills;
    - heights drawn to scale;
    - Anaimudi and Dodabetta marked;
    - the two meeting at the Nilgiris.
  - **Peninsular landforms identified:** a tor (rounded boulders stacked, granite weathering), a quartzite dyke (a wall of rock), a ravine field (the Chambal badlands from above).
  - **Meghalaya's detachment:** the fault forms, the gap fills with Brahmaputra and Ganga mud (time-lapse), and Meghalaya stands apart. Then the world's heaviest rain (Mawsynram and Cherrapunji, extra knowledge) washes the plateau bare.
- **Line kinds:**
  - analogy (the tilted table);
  - exception explained;
  - comparison of two ranges;
  - landform identification;
  - time-lapse (fault and fill).
- **Vastu-kosh:**
  - plateau relief;
  - Western Ghats escarpment;
  - Eastern Ghats hills;
  - peak markers;
  - tor;
  - dyke;
  - ravines;
  - black soil;
  - mineral icons;
  - Meghalaya plateau with rain;
  - Garo, Khasi and Jaintia hill labels (people named respectfully; the book's words).
- **Code computes:** heights from the gazetteer and DEM (Anaimudi 2,695 m, the book's value); river directions from the DEM; slopes.
- **Traps:**
  - **"The general elevation of the plateau is from the west to the east" is garbled.** It means the plateau slopes from west to east.
  - **The Satpura sentence sits under "Central Highlands" but says the Satpura "forms the northernmost boundary of the Deccan plateau"** (rationalisation residue). Teach both clearly.
  - The Banas is the Chambal's only significant tributary *from the Aravali*, not its only tributary.
  - Cherrapunji and Mawsynram rainfall records: say only sourced figures.

### The Indian desert
- **Book content:**
  - North-west of the Aravali; longitudinal dunes and barchans; rainfall below 150 mm; Marusthali.
  - Under the sea in the Mesozoic: the Aakal wood fossil park and marine deposits at Brahmsar near Jaisalmer (about 180 million years).
  - Physical weathering and wind: mushroom rocks, shifting dunes, oases (in the south).
  - The north slopes to Sindh, the south to the Rann of Kachchh.
  - Ephemeral rivers; the Luni; inland drainage to playas; brackish lakes give salt.
  - Fig 2.6: "Can you identify the type of sand dunes shown in this picture?"
- **How a golden film shows it:**
  - **Barchan physics:** wind blows from one side; sand climbs the gentle windward slope and avalanches down the steep slip face; the horns point **downwind**; the dune creeps forward (a simple dune model, or an accurate animated geometry with the wind arrow).
  - Longitudinal dunes as long ridges parallel to the wind.
  - **Mushroom rock:** sand-laden wind blasts hardest near the ground, so the base narrows.
  - **The sea that was:** the desert turns back into a Mesozoic sea, then the fossil wood of Aakal (a real park; licensed photo).
  - Playa: a stream ends in a salty flat lake that dries to salt (Sambhar, extra knowledge).
- **Line kinds:** **physics of a landform** (the shape follows from the wind; NEW); deep-time flashback; identification ("which dune is this?", which is also a game).
- **Vastu-kosh:**
  - barchan 3D with wind arrow;
  - longitudinal dunes;
  - mushroom rock;
  - oasis;
  - playa and salt flat;
  - fossil wood;
  - Luni river;
  - Rann of Kachchh.
- **Code computes:** dune orientation from the wind direction; rainfall (sourced).
- **Traps:**
  - **Barchan horns point downwind,** the most common drawing error.
  - The desert's rock base is the peninsular block.
  - "Oasis mostly in the south" is the book's claim.

### The coastal plains
- **Book content:**
  - **West:**
    - submerged (Dwaraka believed submerged);
    - narrow, so natural ports: Kandla, Mazagaon, JLN (Nhava Sheva), Marmagao, Mangalore, Cochin;
    - divisions: Kachchh and Kathiawar, Konkan, Goan, Malabar;
    - narrow in the middle, broader north and south;
    - no deltas;
    - Kayals (backwaters): fishing, navigation, tourism; the Nehru Trophy Vallamkali at Punnamada Kayal.
  - **East:**
    - broader;
    - emergent;
    - deltas (Mahanadi, Godavari, Krishna, Kaveri);
    - fewer ports;
    - continental shelf up to 500 km.
- **How a golden film shows it:**
  - **Submerged against emergent, side by side:**
    - the sea level rises over a coast (west): valleys become inlets, deep water near shore, good harbours;
    - the land rises (east): a broad flat plain, shallow sea far out, deltas building, a harbour hard to dig.
    - Computed from DEM and bathymetry with a moving sea plane.
  - **Kayals:** a lagoon behind sand bars (backwater geography); then a Vallamkali snake-boat race at Punnamada (a vivid, true Indian scene; generic boats, no copyrighted footage).
  - **Ports map** (needs the boundary decision).
- **Line kinds:** **paired process** (submergence against emergence; NEW); scene of life (boat race); ports map.
- **Vastu-kosh:**
  - coast DEM with a sea-level plane;
  - inlet;
  - delta;
  - continental-shelf profile;
  - backwater lagoon;
  - snake boat (chundan vallam);
  - port icons.
- **Code computes:** shelf profiles from bathymetry (GMT earth relief includes ocean depth); port locations (gazetteer).
- **Traps:**
  - **"Goan coast and Malabar coast in Karnataka and Kerala respectively" is garbled.** The Goan coast is in Goa; the Kanara coast is in Karnataka; Malabar is in Kerala. The film says it correctly; the review page notes it.
  - **"Mazagaon"** is the book's name in a list of ports (Mumbai's Mazagon dock). Use the port names from an official list.
  - Dwaraka's submergence is "believed" (the book's hedge). Keep the hedge.

### The islands
- **Book content:**
  - **Bay of Bengal:**
    - about 572 islands and islets, 6°–14° N, 92°–94° E;
    - Ritchie's archipelago, Labyrinth island;
    - the Andaman (north) and Nicobar (south), separated by the Ten Degree Channel;
    - elevated submarine mountains, some volcanic; **Barren Island, India's only active volcano**;
    - peaks: Saddle Peak 738 m, Mount Diavolo 515 m, Mount Koyob 460 m, Mount Thuiller 642 m;
    - convectional rain, equatorial vegetation.
  - **Arabian Sea:**
    - Lakshadweep and Minicoy, 8°–12° N, 71°–74° E, 220–440 km off Kerala;
    - coral; about 36 islands, 11 inhabited;
    - "Minicoy is the largest island with an area of 453 sq km";
    - the Nine Degree Channel (Amini to the north, Cannanore to the south);
    - storm beaches of pebbles and boulders on the eastern seaboard.
  - Box: the 26 December 2004 tsunami.
- **How a golden film shows it:**
  - **Two island families, two births:**
    - Andaman as the peaks of a drowned mountain chain (a cross-section under the sea, linked to the Arakan Yoma, extra knowledge);
    - Lakshadweep as **coral atolls**: a reef grows around a sinking volcanic island until only a ring of coral is left (Darwin's model, extra knowledge, a classic animation).
  - **Barren Island** erupting (a real, sourced event; extra knowledge).
  - The Ten Degree and Nine Degree channels drawn on the latitude lines they are named after.
  - The tsunami of 2004 (the book asks): the wave's spread across the Indian Ocean, from a sourced model or a schematic, with respect for the lives lost. Kept short and factual.
- **Line kinds:**
  - **two origins compared** (NEW in geography form);
  - landform process (atoll formation);
  - map locate (channels on latitudes);
  - disaster event (factual, sensitive).
- **Vastu-kosh:**
  - Andaman ridge cross-section;
  - atoll formation stages;
  - Barren Island volcano;
  - coral reef;
  - storm beach;
  - channel lines;
  - peak markers;
  - tsunami spread map.
- **Code computes:** coordinates; peak heights (the book's); channel latitudes.
- **Book error found by checking (two errors in one line):**
  - **"Minicoy is the largest island with an area of 453 sq km" is wrong.**
  - The Lakshadweep administration's own island page gives **Minicoy 4.80 sq km**, and **Andrott 4.90 sq km is the largest**. The whole territory is about 30–32 sq km.
  - So the area is off by a factor of about 100 (a lost decimal point), and Minicoy is not the largest.
  - Source: ceolakshadweep.gov.in/inhabited-islands, read 4 Dec 2026.
  - The film says the correct figure (S-11), the review page records it, and an exam answer key that copies 453 is noted for Navin. This is a quality decision: say the true figure, or the book's number for the exam? It is his call (a card later).
- **Traps:**
  - Andaman north, Nicobar south.
  - The Ten Degree Channel lies between Andaman and Nicobar; the Nine Degree Channel lies within Lakshadweep (exercise 1.i).
  - "Labrynth" (sic) island; Saddle Peak's height differs between sources (738 against 732 m): use the book's.

### Exercises
- Ten Degree Channel; Dodabetta on the Nilgiri hills.
- Lakshadweep travel from the Malabar coast (nearest).
- **Cold desert: Ladakh** (not taught in the body; gap).
- No deltas on the west coast (short, fast rivers over hard rock, narrow plain).
- Compare the island groups.
- River-valley plain landforms.
- **"Badrinath to the Sundarbans along the Ganga": a golden film in itself.** A relief flight down the river, each landform appearing where it truly is: glacier and gorge (youthful), Devprayag confluence, the Rishikesh exit from the hills (Bhabar), the plains with meanders and oxbows (Khadar and Bhangar), the delta with mangroves.
- Activities: Himalayan peaks from west to east (gazetteer); your own state's landforms against economic activity (needs state data).

## Predicted faults and their checks

| Fault | Check |
|---|---|
| India outline or region polygons from an unapproved source | Map base allow-list (pending decision) |
| A place or peak in the wrong spot or at the wrong height | Gazetteer coordinates and heights; the label sits within distance of its true point |
| Barchan horns upwind; mushroom rock wide at the base | Landform kit with physics rules (wind arrow against horn direction; abrasion height) |
| Plate positions invented for deep time | Only the pygplates and Müller 2019 reconstruction; the time counter matches the model's time |
| Cross-section depth misleading | Vertical exaggeration label required; the book's numbers drive the depths |
| Bhangar and Khadar swapped; Bhabar and Tarai order wrong | Fixed order and colours in the kit; a script check against the kit |
| Book errors spoken (Minicoy 453 sq km, the Arunachal direction, the coast-state mix-up, "Peninsular mountains" for young mountains) | Data checks (area and direction from data); a misprint log; Navin's call on exam-figure conflicts |
| Rationalisation gaps (cold desert, Himalayan ranges) left untaught while exercises ask them | Syllabus-gap list; "an exercise needs X, the body lacks X" check |
| Wrong photo place (a gorge labelled as another) | Licensed photos with location metadata only; never relabel the book's unnamed photos |
| Disaster shown sensationally | A sensitive-events rule: factual, short, no gore, respect |

## Tools and BIE status
- **pygplates + gplates-muller2019:** demo_proven. Not joined to films; the deep-time globe animation is to be built.
- **GMT, pygmt, earth-relief:** demo_proven. Relief flights, cross-sections, river profiles, sea-level plane on DEM are to be built as BIE blocks.
- **Rivers and drainage:** natural-earth rivers (demo_proven, coarse); HydroSHEDS for real drainage divides and flow (MISSING; licence check).
- **Gazetteer:** MISSING (from Geography 1).
- **Landform process kit** (meander → oxbow, fault blocks, folding, barchan, atoll, submergence and emergence): MISSING. A mix of simple models (meander, dune) and accurate stage geometry.
- **Licensed place photos with location:** wikimedia-commons and openverse (demo_proven); the location metadata check is not built.
- **India boundary:** BLOCKED on the decision.

## New line kinds from this chapter
1. **Deep-time animation:** real plate reconstruction with a time counter.
2. **Landform process:** a landform forms step by step (fault block, meander → oxbow, folding, atoll).
3. **River profile:** elevation against distance computed from data.
4. **Cross-section with fill:** a basin filling with sediment over time.
5. **Cross-section with water:** groundwater and streams in a profile (Bhabar and Tarai).
6. **Direction along a curve:** orientation changing along a long feature.
7. **One feature, many roles:** the Himalaya as a wall and as a climate, drainage and culture divide.
8. **Physics of a landform:** a shape explained by the force that made it (barchan, mushroom rock).
9. **Paired process:** submergence against emergence, side by side.
10. **Two origins compared:** Andaman against Lakshadweep.
11. **Source-to-mouth journey:** a river film from glacier to delta.
12. **Disaster event:** factual and respectful.
13. **Living-map overlay:** crops and people on the land.

Families:
- 1, 2, 4, 5, 8, 9 and 10 belong to **"Kaat-chitra aur parten"** and a new **"Bhu-aakriti ka banna"** (landform making). These two may be one family: "Dharti ka badalna" (the changing Earth).
- 3, 6, 11 and 13 go into "Naksha aur dharti".
- 7 goes into "Tark aur seema"/comparison.
- 12 is new (sensitive), with history.

## Ideas this chapter gave
- **Geography is half made already in BIE's toolbox:** pygplates, GMT relief and Natural Earth are demo_proven. What is missing is joining them to the film stage, and three data gates: the boundary decision, a gazetteer and drainage data.
- **A landform kit with physics rules** (dune horns downwind, rift = dropped block, Khadar = new) turns Geography's commonest picture errors into code checks.
- **The Badrinath → Sundarbans journey** is the model for a golden geography film: one continuous camera path over real terrain, each landform appearing exactly where it is, each fact said as the camera reaches it.
- **Exam figure against true figure** (Minicoy 453 against 4.4 sq km) needs Navin's rule. The khaka collects such conflicts for one decision card later, not one card each.
