# Khaka: Geography 11 (India: Physical Environment), Chapter 1, India — Location (kegy101)

Read fully on 4 Dec 2026. 6 pages, 2 maps (Fig 1.1 India: administrative divisions; Fig 1.2 location of India in the Eastern world), 1 box, 4 MCQs, 4 short questions, 7 map and data activities.

## What kind of chapter this is

A short, **map-first** chapter. Almost every sentence is about a place, a line on the globe, a distance or a time. A golden film here *is* a map film: a globe, the graticule, India's extent, the Tropic of Cancer, the standard meridian, the sun rising across the country, the neighbours, the seas.

**It cannot be made without the official map of India.** AGREEMENT 8 says the Survey of India boundary only; until then no outline, only a "भारत" label. Fig 1.1 (states and UTs) and Fig 1.2 (neighbours) are the chapter's core. So **Navin's pending decision on the India boundary source blocks the whole of Geography Part I** (6 chapters) and much of Part II. This is the first and biggest geography finding.

## Section by section

### Opening: extent, territorial sea, the mile box
- **Book content:**
  - The mainland runs from Kashmir to Kanniyakumari and from Arunachal to Gujarat.
  - Territorial sea 12 nautical miles, "about 21.9 km".
  - Box: statute mile 63,360 inches ≈ 1.6 km ("1.584 km"); nautical mile 72,960 inches ≈ 1.8 km (1.852 km).
  - Southern limit 6°45′ N (Bay of Bengal, Indira Point; the book does not name it).
  - Both extents are about 30°, yet N–S is 3,214 km and E–W only 2,933 km, because longitudes converge toward the poles while latitudes stay equally spaced.
  - The south lies in the tropics, the north in the subtropical or warm temperate zone, hence varied landforms, climate, soils and vegetation.
- **How a golden film shows it:**
  - A globe turns to India and the graticule appears.
  - The extreme points light up: north (Indira Col, extra), south mainland Kanniyakumari, south of all Indira Point at 6°45′, east (Kibithu, extra), west (Guhar Moti, extra). An extent box is drawn.
  - **Convergence made visible:** a 1° × 1° cell at the equator, at 8° N and at 35° N. The longitude side shrinks as cos(latitude), the latitude side stays 111 km.
  - The two distances fall out of the picture: 3,214 against 2,933 km.
  - The Tropic of Cancer runs across the middle, splitting the tropical south from the subtropical north.
  - The territorial sea as a band 12 nm wide along the coast. Extra knowledge (S-11; it serves CUET and UPSC more than NEET): contiguous zone 24 nm, EEZ 200 nm.
- **Line kinds:**
  - **map locate** (a point or line placed on the map as it is named);
  - **sphere geometry** (graticule, convergence; NEW);
  - extent box;
  - zone band.
- **Vastu-kosh:**
  - globe with graticule;
  - **official India outline** (blocked until the boundary decision);
  - extreme-point markers;
  - Tropic of Cancer line;
  - coast band;
  - 1° cells at three latitudes;
  - mile and nautical-mile bars.
- **Code computes:**
  - degree lengths (111.32 cos φ km);
  - extents (latitude 8°4′–37°6′ N = 29.03°; longitude 68°7′–97°25′ E = 29.3°);
  - the E–W distance at India's middle latitude (about 2,990 km at 23.5° N, against the book's 2,933);
  - unit conversions.
- **Book errors found by recomputation:**
  - **"1 statute mile = 1.584 km" is wrong.** 63,360 in × 2.54 cm = **1.609 km**.
  - **"72,960 inches" for a nautical mile is wrong.** 1.852 km = **72,913 in**; 72,960 in would be 1.853 km.
  - **"12 nautical miles (about 21.9 km)" does not match the book's own 1.852 km.** 12 × 1.852 = **22.2 km**. The 21.9 is a long-repeated NCERT figure.
  - The film says 22.2 km. The review page lists all three; the screen shows none of the doubt (D1-06).
- **Traps:**
  - Mainland extremes against the whole country (6°45′ is Great Nicobar).
  - A latitude gap of 1° is the same distance everywhere; a longitude gap is not.
  - Tropical and subtropical describe zones, not "hot" and "cold".

### Longitude and time
- **Book content:**
  - About 30° of longitude gives about 2 hours of sun-time difference.
  - The standard meridian is chosen in multiples of 7°30′, so 82°30′ E.
  - IST = GMT + 5 h 30 min.
  - The sun rises in the north-east about 2 hours earlier than in Jaisalmer, yet clocks in Dibrugarh, Imphal, Jaisalmer, Bhopal and Chennai show the same time.
  - The USA has seven time zones (book).
- **How a golden film shows it:**
  - **The sunrise sweep:** a real day's terminator line crosses India from Arunachal to Gujarat. Code computes real sunrise times for a chosen date (skyfield): on 21 June about 04:15 IST at Dibrugarh against about 05:52 at Jaisalmer, a difference of about 1 h 37 min (checked here with the NOAA solar formula; skyfield gives the exact times).
  - Two clocks, Kohima and Delhi, show the same 06:00, but the sun is high in one sky and just rising in the other.
  - 4 minutes per degree: 360° in 24 h, so 15° per hour and 7°30′ per half hour. 82°30′ ÷ 7°30′ = 11, so IST = 11 half-hours = 5 h 30 min ahead of Greenwich.
  - The 82°30′ E line drawn through Mirzapur. Extra knowledge (exam favourite): it passes through UP, MP, Chhattisgarh, Odisha and Andhra Pradesh.
  - The debate (exercise 2.i): one time zone against two (the north-east's own demand; extra knowledge from the public debate, flagged as a debate).
- **Line kinds:**
  - **time from longitude** (calculation; NEW in geography form);
  - **sky scene computed** (sunrise and terminator from real astronomy; NEW);
  - clock comparison;
  - debate (two sides).
- **Vastu-kosh:**
  - rotating Earth with sun and terminator;
  - sky dome over a city;
  - two clocks;
  - standard meridian line;
  - Greenwich marker;
  - time-zone band map of the USA (generic, from Natural Earth).
- **Code computes:**
  - sunrise and sunset times (skyfield, demo_proven);
  - time differences (4 min per degree);
  - the multiple-of-7°30′ rule.
- **Traps:**
  - East is ahead in time, never behind; a sign slip is the classic error.
  - "About 2 hours" is 117 minutes for 29.3°.
  - The USA's number of time zones depends on what is counted (4 in the contiguous states, 6 with Alaska and Hawaii, 9 by law with the territories). The book says seven. Review page, not the screen.

### Size
- **Book content:**
  - 3.28 million sq km, 2.4% of the world's land, seventh largest (find the six larger countries).
  - The size gives diversity: Himalaya; rivers Ganga, Brahmaputra, Mahanadi, Krishna, Godavari, Kaveri; forested hills in the north-east and south; Marusthali.
  - **The Indian subcontinent,** bounded by the Himalaya, Hindukush and Sulaiman (north-west), Purvachal (north-east) and the Indian Ocean: Pakistan, Nepal, Bhutan, Bangladesh, India.
  - The mountains were a barrier, crossed only by passes: Khyber, Bolan, Shipki La, Nathu La, Bomdi La. Hence a regional identity.
  - Coastline 6,100 km (mainland) and 7,517 km (with islands); Andaman and Nicobar, Lakshadweep.
  - School Bhuvan NCERT portal (ISRO).
- **How a golden film shows it:**
  - A bar race of the seven largest countries (Russia, Canada, USA, China, Brazil, Australia, India) from an official data table, plus a 2.4% slice.
  - **A relief flight over the subcontinent's walls** (GMT earth relief, demo_proven): the mountain ring rises in 3D, each pass a notch with its name; the barrier and the gateways.
  - A journey Kashmir → Kanniyakumari and Jaisalmer → Imphal as a route over the relief: snow, plains, plateau, coast; desert, plains, hills.
  - The coastline drawn and its length counted.
- **Line kinds:**
  - **data chart from an official table** (NEW: data from outside the book, with source discipline);
  - **relief flight** (3D terrain; NEW for Geography);
  - journey across a map;
  - barrier and gateway.
- **Vastu-kosh:**
  - world map (Natural Earth; India's boundary per the decision);
  - bar chart;
  - 3D relief of South Asia;
  - pass markers;
  - river lines (major rivers, Natural Earth);
  - Marusthali sand texture;
  - island groups.
- **Code computes:**
  - areas and shares (World Bank or UN area data; the licence recorded);
  - the ranking;
  - coastline lengths (book values; do not recompute from a coarse map, a known geometry trap: coastline length depends on scale).
- **Traps:**
  - The book's 3.28 million sq km against other figures (3.287): use the book's.
  - **Passes must sit in their true places:**
    - Khyber is on the Pakistan–Afghanistan border;
    - Bolan is in Pakistan;
    - Shipki La is in Himachal;
    - Nathu La is in Sikkim;
    - Bomdi La is in Arunachal.
    A gazetteer with coordinates is needed; never guessed.
  - The "subcontinent" here lists five countries (the book's list). Some books add Sri Lanka and the Maldives; say the book's.

### India and its neighbours
- **Book content:**
  - India sits in south-central Asia on the Indian Ocean with its two arms, the Bay of Bengal and the Arabian Sea; a maritime position gives sea and air links.
  - Neighbours (list from the map).
  - Sri Lanka across the Gulf of Mannar and Palk Strait; the Maldives.
  - Gulf against strait.
  - Are barriers still a hindrance? Activity on border districts and villages.
- **How a golden film shows it:**
  - Fig 1.2 as a living map: India at the centre of the Indian Ocean rim, with sea lanes radiating to West Asia, Africa, South-East Asia and Australia.
  - Neighbours light up one by one with their land-border lengths (extra knowledge: Bangladesh is the longest, about 4,096 km, which answers MCQ ii).
  - Gulf against strait shown as shapes: a gulf is a large sea inlet, a strait a narrow sea channel between two lands. The Palk Strait and the Gulf of Mannar stand side by side.
  - Modern answers to barriers: roads over passes, tunnels (Atal tunnel, extra knowledge), flights, sea links.
- **Line kinds:** map locate; shape definition (landform or water-form defined by its shape; NEW); then and now.
- **Vastu-kosh:**
  - Indian Ocean rim map;
  - sea lanes;
  - neighbour countries;
  - Palk Strait and Gulf of Mannar close-up;
  - generic gulf and strait shapes;
  - tunnel and road scenes.
- **Code computes:** border lengths (official figures, sourced); distances.
- **Traps:**
  - **Every boundary on these maps must follow India's official position** (AGREEMENT 8). Neighbour outlines from Natural Earth's India point-of-view file only if Navin approves that as the base; Survey of India otherwise.
  - Sri Lanka is "separated by" the Palk Strait; Adam's Bridge (Ram Setu) lies between (extra knowledge, a sensitive name; use the book's words only unless asked).

### Exercises and activities
- MCQ answers, verified:
  - latitudinal extent (b) 8°4′N–37°6′N. The extraction reorders the options to (a), (c), (b), (d), so the reading stage must keep option letters with their text.
  - longest land frontier: Bangladesh;
  - larger than India: China;
  - standard meridian: 82°30′E.
- Short answers:
  - more than one time zone (a debate);
  - coastline implications (trade, fishing, monsoon, navy, tourism);
  - advantages of latitudinal spread (variety of crops, climate);
  - Kohima and Delhi clocks (IST).
- Activities need **official data the book does not give**:
  - districts against area of states (MP, Karnataka, Meghalaya, Goa, Kerala, Haryana);
  - the densest and the least dense state;
  - coastal states;
  - land-locked states from west to east;
  - coastal UTs;
  - Delhi against Andaman and Nicobar (area and population);
  - bar diagram of the UTs.
  BIE needs Census of India data and the current list of states and UTs (2019 changes: J&K and Ladakh UTs; Dadra and Nagar Haveli and Daman and Diu merged in 2020). Official sources only, licence recorded, date stated. Facts that change go through the "look it up" rule, never memory.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| India's outline or a neighbour's border from an unapproved source | The map base allow-list (padav 1 pending check): only the approved boundary file may draw India; any other outline is a hard failure |
| A place put in the wrong spot (a pass, a city, an extreme point) | Gazetteer coordinates for every named place; the label sits within a set distance of its true point |
| Tropic of Cancer or the standard meridian at the wrong place | Lines computed from coordinates (23°26′ N today; the book rounds to 23°30′), never drawn by hand |
| Time sign error (west ahead) or a sun rising in the west | Time computed from longitude; the sun's direction from astronomy (promise 3: true direction) |
| Book unit errors spoken (1.584 km, 21.9 km) | Recomputation of every conversion; misprint log |
| A changing fact said from memory (number of states and UTs, district counts, population) | Facts tagged "changes over time" must come from a dated official source |
| Coastline "recomputed" from a coarse map giving a different number | Coastline is a book value, never recomputed (scale-dependence noted in code) |
| Map scrambled in text (Fig 1.1's labels not in the text at all) | Page-image map reading for any map figure (padav 2b) |
| A sensitive name or border claim beyond the book | Geography sensitivity list (borders, disputed names) → only the book's wording and the official map |

## Tools and BIE status
- **Official India boundary:** BLOCKED on Navin's decision (Survey of India source). natural-earth with the India point-of-view file is demo_proven but is not approved as the base.
- **Map drawing:**
  - d3 and topojson-client, demo_proven;
  - shapely, demo_proven;
  - GMT, pygmt and gmt-earth-relief for relief, demo_proven.
  None of them is joined to the film stage.
- **Sunrise and sky:** skyfield + jpl-de421, demo_proven.
- **Gazetteer** (place coordinates): MISSING. GeoNames (CC-BY 4.0) is a candidate; Survey of India place names are preferred for India; licence check needed.
- **Official statistics** (Census, areas): MISSING. world-bank is demo_proven for country areas; Census of India for states and districts is not in the toolbox.
- **Sphere-geometry template** (graticule, convergence cells): not built (three or d3-geo).

## New line kinds from this chapter
1. **Map locate:** a place or line appears on the map exactly when named.
2. **Sphere geometry:** graticule, degree lengths, convergence.
3. **Time from longitude:** 4 min per degree, standard meridian arithmetic.
4. **Computed sky scene:** sunrise, terminator, sun height from real astronomy for a real date and place.
5. **Data chart from an official table:** outside-the-book data with source and date.
6. **Relief flight:** 3D terrain journey.
7. **Barrier and gateway:** mountains as walls, passes as gates.
8. **Shape definition:** a gulf, a strait or an isthmus defined by its shape.
9. **Debate:** two sides of a public question, shown as sides.
10. **Then and now:** how a barrier is crossed today.

All except 9 sit in "Naksha aur dharti". The family needs sub-kits: graticule, time, relief, gazetteer and statistics. Kind 9 is a new **"Bahas/vichaar"** kind (opinion questions), also in the economics and civics books BIE will meet later.

## Ideas this chapter gave
- **The map base is a gate, not a detail.** Geography needs the boundary decision first, then a gazetteer, then official statistics. Without them a golden geography film is not possible; with them most of this chapter is code-drawn and error-free.
- **Real astronomy makes the sunrise line truthful.** Asking "when does the sun rise in Dibrugarh on 21 June?" and showing the real answer is both golden teaching and zero-error.
- **The book's numbers in boxes are not safe.** Three of the mile box's numbers are wrong. Every geography number must be recomputed or sourced.
- **Facts that change** (states, UTs, districts, population) need a dated official source and a "changes over time" tag in the vastu-kosh.
