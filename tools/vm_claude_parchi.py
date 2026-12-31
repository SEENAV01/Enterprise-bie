"""The games of a heading in which the world answers, written by BIE's writer as short slips and made by code (28 December 2026).

Part of stage ``tags``: ``khel`` among ``videos`` ("h2-4,khel"; with "k23" too, only that teaching point) asks for it after the
form is right. The form's ``khel`` row already says what the child does, what he gets wrong and why; here the writer, in a new
sitting that is told only what it needs, turns each row into a slip (``bie.khel-parchi/1``): the world, the wrong ideas as the
same world with one thing changed, the words, and a number from outside that the world must give back. ``bie.brain.khel_parchi``
makes the whole game of it, runs it as every kind of player, and sends back in one sentence what no player could learn from.

Published: ``khel-parchi.json`` (every slip, or why that point's move is not this one, with what is still wrong) and
``khel-duniya.html``, the games that passed, playable. A point that is a chain (one part hands on to the next) is answered by another slip
(``bie.brain.dhaara_parchi``): its model, its asks and the order for its picture are kept in ``khel-dhaara.json``. A push or heat going through one thing (a string,
the air, a bar) is answered by a third (``bie.brain.jaal_parchi``), kept in ``khel-jaal.json``. Kinds that must be told apart are
answered by a table of kinds and features (``bie.brain.saancha.pehchaan``), kept in ``khel-pehchaan.json``. Friction and pushing by one's own
feet are shown by a person who walks, stops, pushes or jumps (``bie.brain.sharir_parchi``), kept in ``khel-sharir.json``. He is told of these three only when a point asks for such a thing. A point whose move is sorting, joining or drawing a way is not forced
into this game; it is named with its move, so that the count says which engine is missing most.
"""
from __future__ import annotations

import json
import os
import re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROUNDS = 3
WAHI_FILM = 0.8                      # this share of a film's lines stand as they were: the slip of its world stands too
MOVES = ("chhaantna", "jodna", "raasta kheenchna", "chunna", "aur")
# the cards of a scene: what moves along a line, what stands by itself, what is measured
SCENE = ("naap.rekha", "naap.gaadi", "naap.patti", "naap.nishan", "naap.bindu", "naap.teer", "naap.meter", "naap.ghadi", "naap.khambe", "naap.maidan", "naap.gola",
         "naap.raasta", "roz.board", "roz.deewar", "roz.grahak", "roz.pyaala", "rasayan.beaker")
INNER = re.compile(r"^(?:bada|mota|size|dikhe|jaali|aks|unchai|chaudai|lamba|rang\d?|p\d|roshan\w*|kata|takhta)$")

TASK = """You are BIE's writer. The thinking form of heading {title} is written. Now write the short slip of each teaching point's game.

THE GAME: the child picks no answer. His hand sets ONE number (where the brake board stands, when the alarm rings, how far to squeeze), he
presses Run, the world runs by its law, and he reads from the world itself why it went right or wrong. Then the same world comes on its
graph and he marks what will come. BIE's code makes all of it from your slip: where things stand, the axes, how near is near enough, new
situations without end. Work nothing out by hand and test nothing yourself: before a child sees it code plays it as a blind hand, as one who remembers a place, as one who copies a number off
the screen and as each wrong idea; none of them may win. You write only what needs a mind.
When what he must say is no amount but HOW IT IS (plus or minus, which way it flows, which law holds here), the step is "chunav": he chooses, and the
world AS HE SAID IT IS runs, with the true one beside it, faint. He is not told "wrong"; he sees what his words mean.
He is never asked for what a number on the card already says ("the tap is shut": "does water come?"). And what comes of it when one step of a round, a road or a row of carriers
stops is neither a number nor chunav: it is A CHAIN, below, where the round itself is seen to stop.

A SLIP (JSON; every field with ? may be left out):
{{"schema": "bie.khel-parchi/1", "point": "<teaching point>", "naam": {{"en", "hi"}},
 "maan": {{"<name>": {{"kya": {{"en": "speed", "hi": "speed"}}, "ikai": "m/s", "shuru": 20, "badle"?: [10, 30, 2], "shabd"?: {{"1": {{"en": "up", "hi": "upar"}}, "-1": {{...}}}}}}}},   the world's numbers: first value; badle
   [least, most, step] for one that a new situation may change (the child is shown those by themselves: never repeat them in kahe); shabd: when its values are words to him ("plus is: up")
 "hisaab"?: {{"<name>": "<sum of the numbers above>"}},
 "halat": {{"x": 0, "v": "v0"}},                                       what changes while it runs, each with its start
 "chaal": [{{"id": "...", "dar": {{"x": "v", "v": "-a"}}, "tak"?: "<ends when this reaches 0 from below>", "phir"?: {{}}}}],   the stages in order: the rate of each
 "ruko"?: [{{"id": "takkar", "jab": "x - L"}}],                          ends the whole run when it reaches 0; true (1) afterwards under its own name
 "had": "<the longest it may run, in t>",
 "theek"?: ["ruk < 0.8 * L"],                                          what a situation must keep to
 "gawaah": [{{"kya": "<a number or sum at the end>", "kitna": 40, "kahan": "2.4-k4 line 7", "maan": {{"v0": 20, "a": 5}}}}],   see below
 "soch": [{{"id": "...", "badlo": {{"a": "a * v0 / v1"}}, "kahe": {{"en", "hi"}}, "jab"?: "<only when this is true>", "kahan"?: "duniya", "chunav" or "graph"}}],
 "duniya"?: {{"jagah": one of {places}, "haath": {{"naam": "<the number his hand sets>", "kya": {{"en", "hi"}}, "ikai", "se": least, "tak": most, "par"?: "<the line it moves on>"}},
   "lakshya": "<how far off the run ended, signed: 0 is perfect, below 0 when he set too little>", "nahi"?: "<never a win when true: takkar>",
   "cheezein": [{{"naam", "card", "par"?: "<what it stands on>", "maan": {{...}}}}], "kahe", "kam", "zyada", "jeet", "madad": [2 or 3 hints, the last nearest]}},
 "chunav"?: {{"jagah", "chunna": [{{"naam": "<the number of the world he says>", "kya": {{"en", "hi"}}, "vikalp": [{{"maan": <its value or a sum>, "kahe": {{"en", "hi"}}}}]}}],
   "maan": {{"<that number>": "<what it truly is here, a sum>"}}, "cheezein": [as in duniya], "kahe", "jeet", "madad"}},
 "graph"?: {{"x": {{"naam": {{"en", "hi"}}, "ikai", "kis": "<the number that is along; it has badle>"}}, "y": {{"naam", "ikai", "kya": "<what is up: a number or sum at the end>"}},
   "maan"?: {{"<number>": "<what it is here>"}}, "jaana"?: [{{"x": "v1", "y": "<what the world gives there>"}}], "kahe", "jeet", "madad"}}}}
At least one of duniya, chunav and graph; more than one when the idea has them. For a graph against time, "kis" is the number that says when to look, "had" is
the hand's number, and graph.maan says that they are one ("alarm": "kab").
SUMS: + - * / ( ), < > <= >= == (true is 1), min max abs floor ceil round sqrt pow log10 sin cos clamp(v, a, b) agar(condition, then, else) pi. Names are Roman
letters. While it runs: t (from 0), t0 (when this stage began), s (how much of the run is over, 0 to 1), chala (running or over), pakka (over).
WORDS carry the world's numbers: {{ruk|~1}} is ruk to at most one decimal, {{v0}} as it is.

WHAT MAKES IT A GAME
- duniya is a place the child knows (a road, a cup, a shop, a tap), never a formula or a graph; graph is the same world with the eye of mathematics.
- A wrong idea is THE SAME WORLD WITH ONE THING CHANGED, not a list of wrong answers: "the driver needs no time" is {{"der": 0}}; "twice the speed, twice the
  distance" lets the braking grow with speed: {{"a": "a * v0 / v1"}}. When an idea needs another law, give the world a switch (shuru 0, no badle), read it in the
  rate with agar(), and let the idea set it to 1. Take them from the form's own wrong tries. Two ideas never lead to one place, and none to the right one.
- chunav: one to four choices of two to five options; all together at least four ways, or one choice of three. Which option is true follows from the
  situation (badle on what decides it: which way is plus, which side has more), or it is remembered and not thought. Every option, the wrong ones too, is a
  world that runs and is SEEN to go another way: an arrow, a ball on a standing line (naap.rekha with khadi 1), a level. At least one wrong idea is a choice.
- A thing that has come to the ground stays there (its dar is 0 from then on) when another is still falling.
- The hand may go along a lying line or up a standing one (naap.rekha with khadi 1: a height, a level); say which in haath.par.
- What the hand sets is never written on the screen as the answer, and changes the run or the aim.
- Situations differ enough that the right place moves; every one is possible in life.
- gawaah: at least one number said OUTSIDE your slip that this world must give back when it is run with "maan" (the hand's number too): a line of the script
  ("<point> line <n>": the line says that very number), or "kitab: <where>" or "model: <the ask>". A wrong law balances as well as a right one; only this tells
  them apart, so take one that depends on the law, not on a number you put in.
- Every sentence holds in every situation that badle allows ("four times the distance" is false when the speed may be three times): say it with the numbers.
- jeet says WHY with the numbers; kam and zyada say what the world did; a wrong idea's kahe says what he took to be true and what the world does instead.
- en: one short plain sentence for a learner of fourteen (18 words at most); hi: the same as a student says it, science words in English ("speed", "graph",
  "distance"; never raftaar, rekha, doori ka anupaat). No book's name, no "maan lo".

SCENE CARDS (say never where a thing stands or how wide it is; at most one number line and three things standing by themselves):
{cards}

{dhaara}
{jaal}{pehchaan}{sharir}A point whose move is something else (sorting many things into baskets, putting pieces in place or order, drawing a way with the finger; "chunna" only
when no world can show what a wrong pick means) is not bent into this game: {{"point": "<teaching point>", "nahi": one of {moves}, "kyun": "<a few words>"}}.
A point whose question is asked in the very world of another point's CHAIN is not written a second time (the chain's game asks by itself how much may leave a round so that it goes on, what gathers and what runs
out when a part stops, who goes on and who stops): {{"point": "<teaching point>", "wahi": "<the point that has the chain>", "kyun": "<which of these, a few words>"}}.

EXAMPLES, of other chapters: one with duniya and graph, one with chunav. Learn how they think, never copy:
{example}
{model}
THE TEACHING POINTS, each with its lines and its row of the form:
{points}

WRITE one file for each film in {work}: {files}; each {{"schema": "bie.khel-parchi-heading/1", "khel": [one entry for each of its teaching points above]}}. Then reply DONE."""

DHAARA = """A CHAIN. When the point is how one thing hands on to the next (a chain of carriers, a road through organs, a cycle, a supply line, a relay of signals), the
question is not a number but "what stops when this part is shut, and why?" Then write THIS slip instead, for the same teaching point. Code runs the chain thing by thing, shuts
each part, asks the child how every other one will fare (it goes on, it stops with nothing to work on, it stops with no room), hides a shut part for him to find, tells why as a
string of events (each sentence with its own event: "PC ne ek electron le liya. Ab PC ko yeh PS I ko dena hai. Lekin PS I band hai."), and orders the picture.
{{"schema": "bie.dhaara-parchi/1", "point", "naam": "<a few words>", "drishya": "<the scene in one English line: what is seen, from where, what stands left to right>",
 "cheez": {{"H⁺": {{"nishan": "<what is written on it, or empty>", "rang": "red"}}}},          the kinds of thing, by the name the voice says; "naam"? when it is said otherwise than
   written (e⁻: "electron"), "bahut"? its plural (bori: "boriyan"), "ling"? "f" when it is feminine
 "jagah": {{"<key>": {{"naam": "<on the screen>", "kahan": "<its name on the picture>", "roop": "<how it looks, in English>", "hai": {{"H⁺": 2}}, "seat": {{"e⁻": 4}}, "chhota": true}}}},
   where things are: hai is how many are drawn there at the start (0 for what only comes there), seat how many it can hold when it cannot hold any number, chhota for a small
   carrier; a place without kahan is not drawn (what goes away). All the seats together hold clearly less than the first store gives. A CYCLE that comes back to its start has no store:
   what goes round stands in its places from the first (hai), more of it than any one place can hold, on different places; then a shut part jams it before and leaves it empty after, and there is something to ask. When something leaves the
   cycle or comes into it in every round, write the turns so that one round makes good what it has used (five grains sown, six come up: five kept as seed, one sold): code works out from them whose how much
   is, and sends the slip back when a part of the cycle would never get its share. What its parts use up and give back changed (ATP as ADP) heaps up where nobody takes it: when the lines or the book
   say who makes it whole again, write that part too, with "sirf_dikhao". A store that comes from outside needs few (6 to 12). "par"?: true when one says "counter par" and
   not "mein"; "tirchha"? the name before mein, se and ka when more of it bends than its " ka " ("Dukaan ka store" is bent by code), "ling"? for a place and a part too.
 "hisse": [{{"naam", "kahan", "roop", "leta": {{"H₂O@lumen": 2}}, "deta": {{"H⁺@lumen": 4}}, "kab"?: {{"kya": "Ca²⁺@cell", "se": ">", "itna": 5}}, "kam_zyada"?: "<why the turn does not balance>", "srot"}}],
   three to seven parts, each a THING that does the work (a protein, a carrier, a person), never an arrow or a step of the book's figure, in order: each with what ONE turn of it takes and gives, in whole things (at most 8 of a kind). A chemical turn balances, atoms and charge. kab: it works only
   while something is many (>) or few (<) there. Its picture is one thing with an edge of its own that touches the places it carries between.
   One that GOES from place to place (a cart, a blood cell) has no kahan but "gaadi": {{"kitni": <1 to 4 of them>, "bhaar": <1 to 6 things on one>, "rukti": <does it wait till it is
   loaded or has room to unload? a cart does; a blood cell goes on, empty or full>, "roop"?: "thaali" (a red cell's disc, unsaid) | "protein" | "gola" | "goli", "rang"?: its colour}}, one thing from one place to one place. A part that only DRIVES such ones (a heart) takes and gives
   nothing: "chalata": ["<their naam>"]. "bina"?: ["roshni"]: it works by light (a photosystem): the sun's light is then seen falling on it and its electron leaping ("nm"?: its wavelength, when the lines say it). "ghoomta"?: ["<the name on the picture of a
   piece of it>"]: what of it turns while it works (the ring and the stalk of ATP synthase, a pump's wheel), and "dwar"?: "<the piece through which a thing only passes>": an ATP synthase takes H⁺ and ADP and Pi in one turn and gives
   the same H⁺ on the other side and one ATP. "khulta"?: ["<piece>", ...]: what of it OPENS to let the thing through and closes behind it (the two leaves of a valve, the gate of a channel, a guard cell); three or more
   are the petals of a ring seen from straight above. The picture shows them shut; code opens each at its own hinge, in the very turn.
   What light throws on is there BEFORE the light: a photosystem's own centre has its electron from the first ("hai" as many as one turn takes; one body with one electron has "seat" 1), its acceptor has none. Then
   code shows and names each state by itself (P700, P700*, P700⁺; acceptor⁻); you write no state. A place where only light is ("photon") has "nm": its wavelength (code has the colour from it) and no kahan and no roop:
   code draws the light. What stands inside a part (its reaction centre, its first acceptor; the seat of an enzyme) has a roop that says so by that
   part's own name ("a pair of pigments inside PS I, low down"): the picture then shows that part CUT OPEN, with it in its place, and the child sees what happens within.
   A SMALL CARRIER THAT ITSELF GOES from the one part to the next (plastoquinone in the membrane, plastocyanin along its lumen side, a messenger, a porter) is a part with no kahan and no roop but "chalta": {{"jagah": "<the key of
   the open place it goes through>", "roop": "protein", "anu" (a small molecule with a tail), "gola", "thaali" or "goli", "rang": "blue"}}, one thing from one seat to the next seat, the same in leta and deta. A row of carriers is
   never one long part that a thing slides down: write each carrier that hands on, the standing ones with a picture, the going ones with chalta, and a seat (1) where each gives to the next. "sirf_dikhao": true: it is seen at its work, and never shut or asked of (one that is not of the point's chain, but without which what gathers is never used). "band_nahi": true: never shut itself, only asked how it fares (the families at the end). Name exactly what stops: a heart beats on when the
   cells take no oxygen. A part and a place never share their word ("Cytochrome kadi" that takes from "Kadi"): the voice says both in one sentence.
   A WALL that a thing goes across by itself, from where there is more of it to where there is less (O₂ through the wall of an alveolus; no pump, no energy) has "paar": "<the measure the
   book names: partial pressure, concentration>" (or true): the same one thing in leta and deta, 1 and 1. It takes nothing: the voice says that the gas goes across, and stops when it is alike on both sides.
 "raaste"?: [{{"hissa": "PS II", "kya": "H⁺@lumen", "naam": "<what this way is called>", "bol": ["<what happens at that part>", "<where the thing is now>"]}}, <the other way>]: when the point is how ONE thing gathers at
   one place by TWO ways: the tour then follows that thing alone, way by way, and the child is asked which way stops first when a part is shut.
 What is among these is drawn as its real molecule, taken, broken and joined atom by atom before his eyes: {anu}. Write such a thing by its formula, and let the turn balance: then the child sees where each atom has gone.
 "duniya"?: "jeeti": when it can all be seen with bare eyes (grain from a field to a home), it is played as a living world: carts, lorries and people go about, no picture is
   ordered. Then every place has "roop" and no kahan ("paas": "<another place's key>" when it is a corner of that one), every mover and every thing too, from these alone:
   places {jagahen}; movers {gaadiyan}; things {cheezein}. Who drives, serves or goes on foot is "kaun": "kisaan", "mazdoor" or "mahila"; they speak and show what they feel by code. If any is missing among them, leave duniya out.
   One part may be a machine that is seen at its work, so that the child sees how the one thing becomes the other: "mashine": {{"banta": "packet", "kitne": 6, "se": "doodh"}} on a part that stands
   in a "kaarkhana", takes one thing (a can) and gives one "crate": it is poured in, so many packets come out, and they fill the crate. For any other work leave mashine out.
 "sach": [{{"kya": "H⁺@lumen", "hota": "badhta", "ghatta" or "utna hi", "srot"}}],           what the script or the book says has grown or fallen in the end
 "ruke"?: [{{"band": "<a part>", "ruka": ["<parts that stop>"], "chala": ["<parts that go on>"], "srot"}}]}}      only what the script or the book itself says of it
"samooh"?: {{"kadi": {{"naam": "<what the voice calls several parts together: Electron transport chain>", "hisse": ["<their naam>", ...]}}}}: when the lines speak of a row of parts by one name.
"star"?: {{"naam": "<the scale the lines speak of: redox potential scale, energy, price, pressure>", "of": "e⁻", "upar": "<what high on it means: zyada energy>", "neeche": "<and low>", "upar_bhi"?, "neeche_bhi"?: "<the same end said in
  the measure: redox potential zyada negative>", "kahan": {{"<a place's key or a part's naam>": <its height, a number; only the order counts>, "p700*": <the height to which light lifts it>}}, "girta"?: true (a thing comes down this scale by itself, as energy and pressure do; a price does not), "srot"}}: when the lines say that something stands
  higher or lower on a scale. Code shows it as a graph beside the picture, with the same thing on both, so height in the picture never has to stand for energy. Write them in the order in which the thing comes to
  them. Only what the lines or the book place on it: a thing of which neither says where it stands is left out. With girta it stands lower from one to the next, and higher only where light lifts it (an excited centre stands higher than the acceptor that takes from it).
"bolte": {{"<a name from the point's "film speaks of" list>": "<the key of a place, a part's naam, a samooh's key, a thing, or star>"}}: THE FILM of the point is told on this very world: what its lines name must be in it, each in its order,
  also what stands before and behind the point's own part: who sends the thing here, each one it passes, who takes it on, and what this one is held against on the scale. Answer every name of the list:
  whose name it is here ("the empty place of X" is X's own place), or null when it is no thing of the chain (a meter, an arrow, a label, a thing of the misaal).
"galat"?: [{{"n": <the n of a wrong thought in the point's form>, "band": "<a part's naam>"}}]: a wrong thought that, were it true, would mean just this in your world: that ONE part never does its work ("the mill grinds one sack
  and is done" is so where nobody brings it another: the cart). Code runs that world beside the true one, and the learner sees where they part. A thought about a word, a scale or a number has no
  such part: leave it out.
"ginti"?: {{"do": ["photon@roshni2", "photon@roshni1"], "bane": "NADPH@stroma", "kitne": 1, "jawab": <how many it takes, as the source says>, "srot"}}: for a point that asks HOW MANY of one thing
  make one of another (photons for an NADPH, CO₂ for a glucose, turns of a cycle). The child says a number, then sends them one by one, each to the place of his choice, and the world itself
  shows how many it takes. do: the stores his hand fills, each with "hai" 1 and no maker, each taken by a part; light that falls where nothing can use it is gone: write "tikta": false on that
  cheez. Write so many parts that ONE of them does what ONE thing starts (one photon lifts one electron; the part that splits water is another part). Code sends them in every order and
  refuses the slip when the fewest is not jawab. A how-many point is never a number line: write the chain. When another point has the same chain, write one and the same chain in both slips.
srot: "<teaching point> line <n>", a line that speaks of that very part or thing, or "kitab: <where>". No rate, no time, no unit: the book gives none, code sets them and never
writes one. If the chain in your slip does not do what sach and ruke say, something it takes is missing or a carrier has no seat: mend the chain, not the claim.
Use only the words written here: a word code does not know sends the slip back, for it would be left out and the world would be another than you mean. When the point hangs on something no word here tells
(what one knows and another does not, who may do what, that nothing may ever run out), write no chain for it.
EXAMPLE, of no chapter: {example}
"""

JAAL = """A PUSH OR HEAT GOING THROUGH ONE THING. When the point is how a push goes along a string or through air, water or a rod, or how heat goes along a bar (what makes it
faster, what comes back, which stuff hands it on), write THIS slip for that teaching point. Code cuts the thing into pieces that pull, push or warm only their neighbours, runs it
as it is and with ONE thing changed, asks the child before the second run, shows both runs together, and only then says why.
{{"schema": "bie.jaal-parchi/1", "point", "naam": "<a few words>", "drishya": "<the scene in one English line, seen from the side>", "kya": "dori" | "awaaz" | "garmi",
 "cheez": {{"naam": "<on the screen>", "lambai": "<with its unit>", "tanaav" and "bhaar" (of the whole thing) for a dori, "kisse" for the others: what it is of, by name (awaaz: {dhwani};
   garmi: {garmi}; its numbers are BIE's), "chuna": [those of these that no source gives], "srot": "<where the rest is given>", "kahan"?: "<awaaz inside something: the tube's name on the picture>"}},
 "sire": [<left>, <right>], each {{"kya", "naam": "<what stands there, on the screen>", "roop": "<how it looks, in English>", "kahan"?: "<the part of it that is touched, when not all of it: Bhatti ka munh>", "kitna": "300 °C" for heat}}: left is "dhakka" (heat: "garam"), right
   "bandha" (held), "khula" (free; heat: nothing leaves), "sokhta" (nothing comes back) or, for heat, "thanda",
 "dekho"?: {{"<name of one bit>": "beech" | "aakhir"}}, "pehle": "<said before the first run>", "gawaah"?: {{"chaal": "<the wave's speed there, when the source tells it>", "srot"}},
 "sawaal": [{{"badlo": {{<ONE of dori: tanaav, bhaar, dhakka ("zyada", "kam"), daayan ("khula", "bandha"); awaaz: kisse, dhakka; garmi: kisse, garam>: <its new value>}}, "kya": "<the change, in words
   that do not tell the answer>", "poochho", "dekho": "raftaar" | "lautna" (what comes back of a dori) | "garmi" (how hot the far place is), "hoga": what the source says happens: "kam", "wahi",
   "zyada", or "ulta" (what comes back stands the other way than before), "srot": "<the line that says so>", "vikalp": {{two or three of these four: "<the choice in words>"}}, "wajah": "<why, by what
   one bit does to the next>", "galat": {{each other choice: "<why it is not so>"}}}}]}}
Two to four asks, each a thing learners get wrong; at least one where nothing changes ("wahi") when the source says so. srot as above. If the run does not do what hoga says, code tells you both.
EXAMPLE, of no chapter: {example}

"""
PEHCHAAN = """KINDS THAT MUST BE TOLD APART. When the point is which kind a thing is, or how two or more kinds differ (groups, types, families, acids and bases, forests, tissues), a list of
"what goes in which basket" teaches the list. Write the TABLE instead, for that teaching point; one table may serve several points (then give the others {{"nahi": "chhaantna", "kyun": "<the point whose
table has it>"}}). Code covers a specimen and lets the child ask it one feature after another and strike out who it cannot be, asks which ONE question would part two that look alike, and what a thing
would be were one feature other; every answer and every reason is read from the table.
{{"schema": "bie.pehchaan/1", "point", "naam": "<of the table, a few words>", "cheez": "<what one of them is called>",
 "lakshan": [{{"id", "naam": "<up to 30 letters>", "poochho": "<the question to a specimen, a whole sentence>", "maan": {{"<value>": "<its words, up to 24 letters>"}}, "shabd": ["<words by which the lines speak of it>"]}}],   two to eight, each parting some kinds from others
 "samooh": [{{"id", "naam": "<up to 24 letters>", "misaal": "<one of them>", "hai": {{"<lakshan>": "<value>" or [both, when the kind has both]}}, "srot": ["<point>" or "<point> line <n>" or "kitab: <where>"], "apna"?: ["<lakshan the lines do not
   tell of this kind but you know for sure>"], "roop": "<how one of them looks, in English>"}}],   three to nine. Leave out what neither the lines nor you know for sure: never guess a cell
 "gawaah": [{{"sirf": [ids] | "sivay": [ids] | "sab": true | "koi_nahi": true, "lakshan", "maan", "srot"}}]}}   what the source says across the kinds: only these have it, all but these, all, none. At least two, from other lines than the cells
EXAMPLE, of no chapter: {example}

"""
SHARIR = """A PERSON WHO PUSHES THE GROUND. When the point is friction, the push back (the third law) or what takes a walker ahead, a formula with an arrow teaches the formula. Show a PERSON
instead, for that teaching point: he walks, stops, pushes a thing or jumps, ONE thing is changed (the ground, the weight, where the foot is put), the child guesses, and both go side by side.
How far he gets is written nowhere: code makes every joint and works out the rest from what the ground gives him.
{{"schema": "bie.sharir-parchi/1", "point", "naam": "<a few words>", "kaun": "ladka" | "ladki", "karta": "chalta" (three steps) | "rukta" (comes walking, stops on one foot) | "dhakelta" (pushes a
   thing along) | "koodta" (straight up), "zameen": "<one of: {farsh}; the friction is BIE's>",
 "cheez": {{"naam", "vazan": "<with kg>", "kisse": {kisse}, "srot" or "chuna": true}} only for dhakelta, "pehle": "<said before the first run>",
 "sawaal": [{{"badlo": {{ONE of "zameen": "<another>" (under his feet only), "pair": "neeche" (rukta: his foot comes down under him, not ahead), "vazan": "30 kg"}}, "kya": "<the change, in words that do not
   tell the answer>", "poochho", "dekho": "aage" | "gira" | "cheez" (how far the thing goes) | "upar", "hoga": what the source says happens: "nahi" (not at all), "kam", "wahi", "zyada" or "gira",
   "srot": "<the line that says so>", "vikalp": {{two or three of those five: "<the choice in words>"}}, "wajah": "<why, by who pushes whom>", "galat": {{each other choice: "<why it is not so>"}}}}]}}
One to three asks. The person is Dev (ladka) or Asha (ladki). srot as above. "bilkul chikni barf" has no friction at all; on real "barf" he does get on, and slides past. If the run does not do what hoga says, code tells you both.
EXAMPLE, of no chapter: {example}

"""
SHARIR_KI_BAAT = re.compile(r"(?i)\b(?:friction\w*|gharshan\w*|ragad\w*|phisal\w*|slip(?:s|ped|ping|pery)?|third law|teesr[ae] niyam|action[- ]reaction|locomotion|walk(?:s|ed|ing|er)?|koodn?[aei]\w*|jump\w*)\b|घर्षण|रगड़|फिसल|तीसरा नियम|कूद")
FARQ_KI_BAAT = re.compile(r'"chaal":"chhaanto"|(?i:\b(?:farq|antar|prakaar|kism(?:on|ein)?|types?|parivaar|differences?|differ|classif\w*|classes|groups?|kingdoms?|phyl(?:um|a))\b)|अंतर|प्रकार|वर्ग')
JAAL_KI_BAAT = re.compile(r"(?i)\b(?:lehar\w*|leher\w*|tarang\w*|waves?|pulse\w*|awaa?z\w*|dhwani|sound|goonj|echo|vibrat\w*|kampan|conduct\w*|chaalak\w*|kuchaalak|garmi|ooshma|ushma|heat)\b|लहर|तरंग|आवाज|ध्वनि|ऊष्मा|गर्मी|चालक")

AGAIN = """BIE's code made the games from your slips in {work} and played them. These do not stand yet; the reason is after each:
{problems}
Mend the world or the idea, never a number alone to get past a check: "remembered place" means the right place hardly moves (widen badle, or let the reach stay
fixed); "a wrong idea wins" means it does not differ enough here (a theek or a jab keeps such situations out). If the point's move is truly another one, say so
("nahi"). Change only what is named and reply DONE."""


def cards() -> str:
    """The scene's cards in short: what each is and the names it is set by."""
    from bie.brain import vastu
    lib, out = vastu.cards(), []
    for name in SCENE:
        c = lib[name]
        out.append(f"  {name}: {c['kya']}. maan: {', '.join(n for n in c.get('maan') or {} if not INNER.match(n))}")
    return "\n".join(out)


def rows_of(thought: dict, points: dict, texts: dict, only=()) -> dict:
    """{film: [(teaching point, its lines, its row)]} for the points whose form names a move of the child's."""
    out = {}
    for film, form in thought.items():
        rows = []
        for b in form.get("baatein") or []:
            pid = str(b.get("point") or "")
            if not (b.get("khel") or {}).get("chaal") or only and pid.rpartition("-")[2] not in only:
                continue
            rows.append((pid, [t for t, p in zip(texts[film], points[film]) if p == pid], {k: b[k] for k in ("shart", "kyun", "galat", "khel") if b.get(k)}))
        if rows:
            out[film] = rows
    return out


def task(rows: dict, title: str, work: Path, model: dict | None, films: dict | None = None) -> str:
    from bie.brain import ghatna_khel, jeeti, khel_parchi
    from bie.brain.saancha import gati, padarth
    example = [json.loads((Path(khel_parchi.__file__).resolve().parent / "khel" / f"{n}_namuna.json").read_text(encoding="utf-8")) for n in ("parchi", "chunav")]
    said = "\n\n".join(f"[{pid}] ({film})\n" + "\n".join(f"  line {n}: {t}" for n, t in enumerate(lines, 1)) + "\n  form: " + json.dumps(row, ensure_ascii=False, separators=(",", ":")) + (f"\n  film speaks of: {', '.join(names)}" if (names := film_naam((films or {}).get(pid) or [])) else "")
                       for film, them in rows.items() for pid, lines, row in them)
    chain = json.loads((Path(khel_parchi.__file__).resolve().parent / "khel" / "dhaara_namuna.json").read_text(encoding="utf-8"))
    jaal = ""
    if JAAL_KI_BAAT.search(said):                         # a heading with no wave and no heat is not told of it: every word he reads is paid for
        push = json.loads((Path(khel_parchi.__file__).resolve().parent / "khel" / "jaal_namuna.json").read_text(encoding="utf-8"))
        jaal = JAAL.format(dhwani=padarth.suchi("dhwani"), garmi=padarth.suchi("garmi"), example=json.dumps(push, ensure_ascii=False, separators=(",", ":")))
    pehchaan = ""
    if FARQ_KI_BAAT.search(said):
        table = json.loads((Path(khel_parchi.__file__).resolve().parent / "khel" / "pehchaan_namuna.json").read_text(encoding="utf-8"))
        pehchaan = PEHCHAAN.format(example=json.dumps(table, ensure_ascii=False, separators=(",", ":")))
    sharir = ""
    if SHARIR_KI_BAAT.search(said):
        body = json.loads((Path(khel_parchi.__file__).resolve().parent / "khel" / "sharir_namuna.json").read_text(encoding="utf-8"))
        sharir = SHARIR.format(farsh=", ".join(padarth.FARSH), kisse=" | ".join(f'"{k}"' for k in padarth.RAGAD), example=json.dumps(body, ensure_ascii=False, separators=(",", ":")))
    return TASK.format(jaal=jaal, pehchaan=pehchaan, sharir=sharir, dhaara=DHAARA.format(anu=", ".join(ghatna_khel.anu_naam()), **{k: ", ".join(f"{n} ({how})" if how else n for n, how in them.items()) for k, them in (("jagahen", jeeti.JAGAHEN), ("gaadiyan", jeeti.SAWAARI), ("cheezein", jeeti.CHEEZEIN))}, example=json.dumps(chain, ensure_ascii=False, separators=(",", ":"))), title=title, work=work, places=", ".join(f'"{n}" ({x["kya"]})' for n, x in khel_parchi.jagahen().items()), cards=cards(), moves=", ".join(f'"{m}"' for m in MOVES),
                       example="\n".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in example), points=said, files=", ".join(f"khel-{f}.json" for f in rows),
                       model=f"\nTHE HEADING'S MOTIONS, held and checked by BIE (a gawaah may ask them: \"model: ...\"):\n" + "\n".join(f"  {x}" for x in gati.sutr(model)) + "\n" if model else "")


def film_lines(thought: dict, points: dict, texts: dict) -> dict:
    """{teaching point: its film's lines [{"point", "n", "bol", "pal"}]}: what is to be seen on which word (the line form), numbered as the slip's srot numbers them, within the point."""
    out: dict = {}
    for film, form in thought.items():
        pal = {x.get("n"): x.get("pal") or [] for x in form.get("lines") or []}
        for n, (pid, text) in enumerate(zip(points.get(film) or [], texts.get(film) or []), 1):
            rows = out.setdefault(pid, [])
            rows.append({"point": pid, "n": len(rows) + 1, "bol": text, "pal": pal.get(n, [])})
    return out


def film_naam(lines: list) -> list:
    """The names these lines speak of, each once, in their order: what the slip's "bolte" answers."""
    from bie.brain.ghatna_film import KAAM
    out = []
    for x in lines:
        for p in x["pal"]:
            out += [n for n in (p.get("cheez"), *((p.get("se"), p.get("tak")) if p.get("kriya") in KAAM else ())) if n and re.search(r"[^\W\d]", str(n)) and n not in out]
    return out


def _one(job: tuple) -> tuple:
    from bie.brain import dhaara_parchi, jaal_parchi, khel_parchi, pehchaan_khel, sharir_parchi
    slip, points, film = job
    try:
        if slip.get("schema") == pehchaan_khel.ph.SCHEMA:
            return pehchaan_khel.bina_tasveer(slip, points)
        if slip.get("schema") == sharir_parchi.SCHEMA:
            return sharir_parchi.bina_tasveer(slip, points)
        if slip.get("schema") == jaal_parchi.SCHEMA:
            return jaal_parchi.bina_tasveer(slip, points)
        if slip.get("schema") == dhaara_parchi.SCHEMA:
            return dhaara_parchi.bina_tasveer(slip, points, film)
        return khel_parchi.banao(slip, points)
    except Exception as exc:                        # code's own fault is told as such and never costs the writer his other slips
        return None, [f"BIE's code could not read it ({type(exc).__name__}: {str(exc)[:160]}); write it more simply"]


def _wahi_film(then: list, now: list) -> bool:
    """The film's lines are the ones a slip was written for: all of them, or all but a few reworded ones (``WAHI_FILM`` of them stand): the world a slip draws is not another one because one line of thirty says a thing better."""
    import difflib
    plain = lambda some: [" ".join(re.findall(r"\w+", str(x).lower())) for x in some]
    same = sum(m.size for m in difflib.SequenceMatcher(None, plain(then), plain(now), autojunk=False).get_matching_blocks())
    return same >= WAHI_FILM * max(len(then), len(now), 1)


def rakhe(before: dict, thought: dict, texts: dict, now: dict, lines: dict) -> dict:
    """{teaching point: its slip} of an earlier run that still stand (31 December 2026: one picture of heading 11.7.2 was to be ordered again, and all its thirteen slips would have been written, and paid for, a second time with it). ``before``: that run's
    khel-parchi.json; ``thought`` and ``texts``: the form and the film lines it was written from; ``now`` and ``lines``: today's. A slip stands when BIE made its game, or when it was honestly told that its move is another one, and nothing under it has
    changed: the lines of its film, but for a few reworded ones, and the row of its point. The rest is asked for."""
    made, out = set(before.get("bane") or []), {}
    given = {str(x.get("point")): x for x in before.get("khel") or [] if isinstance(x, dict)}
    for film, form in now.items():
        then = {str(b.get("point")): b for b in (thought.get(film) or {}).get("baatein") or []}
        if not texts.get(film) or not _wahi_film(texts[film], lines.get(film) or []):
            continue
        for b in form.get("baatein") or []:
            pid = str(b.get("point") or "")
            x, old = given.get(pid), then.get(pid) or {}
            bina_n = lambda v: [{k: q for k, q in y.items() if k != "n"} if isinstance(y, dict) else y for y in v] if isinstance(v, list) else v      # a line that moved up or down says the same
            if x and (pid in made or x.get("nahi") in MOVES or x.get("wahi") in made) and all(bina_n(b.get(k)) == bina_n(old.get(k)) for k in ("shart", "kyun", "galat", "khel")):
                gaya = {o.get("n"): w.get("n") for o, w in zip(old.get("galat") or [], b.get("galat") or []) if isinstance(o, dict) and isinstance(w, dict)}
                out[pid] = dict(x, galat=[dict(g, n=gaya.get(g.get("n"), g.get("n"))) for g in x["galat"]]) if x.get("galat") else x
    return out


def parkho(work: Path, rows: dict, points: dict, done: dict, films: dict | None = None, kept: dict | None = None) -> tuple:
    """(entries of every film in order, {point: form}, problems) of what stands in the work folder. ``done`` keeps what was
    already made, by its text, so that a second round costs only what was changed. ``kept``: the slips of an earlier run that stand (``rakhe``)."""
    entries, found, todo, kept = [], [], [], kept or {}
    for film, them in rows.items():
        path, want = work / f"khel-{film}.json", [pid for pid, _, _ in them]
        try:
            data = json.loads(path.read_text(encoding="utf-8")) if not all(pid in kept for pid in want) else {}
            given = {**{str(x.get("point")): x for x in data.get("khel") or [] if isinstance(x, dict)}, **kept}
        except FileNotFoundError:
            found.append(f"khel-{film}.json was not written")
            continue
        except (ValueError, AttributeError) as exc:
            found.append(f"khel-{film}.json is not JSON in the form asked: {exc}")
            continue
        found += [f"khel-{film}.json {pid}: missing" for pid in want if pid not in given]
        for pid in want:
            x = given.get(pid)
            if x is None:
                continue
            entries.append(x)
            if "nahi" in x:
                if x["nahi"] not in MOVES:
                    found.append(f"khel-{film}.json {pid}: nahi is one of {', '.join(MOVES)}")
                continue
            if "wahi" in x:                                      # told of when every slip has been made (below)
                continue
            key = json.dumps(x, sort_keys=True, ensure_ascii=False)
            if key not in done:
                todo.append((key, x))
    if todo:
        with ProcessPoolExecutor(max_workers=max(1, min(4, os.cpu_count() or 1))) as pool:
            for (key, _), got in zip(todo, pool.map(_one, [(x, points, [y for p in x.get("points") or [x.get("point")] for y in (films or {}).get(p) or []]) for _, x in todo])):
                done[key] = got
    forms = {}
    for x in entries:
        if "nahi" in x or "wahi" in x:
            continue
        form, why = done[json.dumps(x, sort_keys=True, ensure_ascii=False)]
        if form:
            forms[x["point"]] = form
        film = next(f for f, them in rows.items() if x["point"] in [p for p, _, _ in them])
        found += [f"khel-{film}.json {x['point']}: {w}" for w in why]
    from bie.brain import dhaara_parchi
    for film, them in rows.items():
        for x in [x for x in entries if "wahi" in x and x["point"] in [p for p, _, _ in them]]:
            of = forms.get(str(x["wahi"]))
            if not of or of.get("schema") != dhaara_parchi.SCHEMA:
                found.append(f"khel-{film}.json {x['point']}: wahi: {x['wahi']} has no chain that stands")
            elif not of.get("kadam"):                                # a world for its film, with no fair ask in it, asks nothing for another point either
                found.append(f"khel-{film}.json {x['point']}: wahi: the chain of {x['wahi']} has no game of its own ({str(of.get('khel_nahi') or '')[:120]}): mend that chain, or say nahi")
    return entries, forms, found


def rekha(model: dict | None, work: Path) -> dict:
    """The heading's own motion as a graph the child draws (``rekha_khel``): made by code alone, no slip and no picture is asked for.
    ``khel-rekha.json`` and ``khel-rekha.html`` when the motion has one; the count for the run's summary."""
    from bie.brain import rekha_khel
    try:
        game = rekha_khel.banao(model or {})
    except rekha_khel.RekhaError as e:
        return {"rekha": {"kadam": 0, "nahi": str(e)[:300]}} if model else {}
    (work / "khel-rekha.json").write_text(json.dumps(game, ensure_ascii=False, indent=1), encoding="utf-8")
    rekha_khel.page([game], work / "khel-rekha.html", kicker="jaanch ka namuna")
    return {"rekha": {"kadam": len(game["kadam"]), "nahi": game["nahi"]}}


def likho(ask, work: Path, *, title: str, thought: dict, points: dict, texts: dict, script_points: dict, model: dict | None, only=(), kept: dict | None = None) -> dict:
    """The slips written, made and played. ``ask(task, session)`` calls the writer and gives (his session, his usage). Leaves
    ``khel-parchi.json`` and ``khel-duniya.html`` in the work folder; returns the count for the run's summary. ``kept``: slips of an earlier run that stand (``rakhe``): made again by code, asked of nobody."""
    from bie.brain import dhaara_parchi, jaal_parchi, khel_parchi, sharir_parchi
    from bie.brain.saancha import pehchaan
    rows, graph = rows_of(thought, points, texts, only), rekha(model, work)
    if not rows:
        return dict({"points": 0}, **graph)
    session, done, steps, entries, forms, found = "", {}, [], [], {}, []
    films = film_lines(thought, points, texts)
    kept = {pid: x for pid, x in (kept or {}).items() if any(pid == q for them in rows.values() for q, _, _ in them)}
    mine = {film: left for film, them in rows.items() if (left := [row for row in them if row[0] not in kept])}      # what is asked for now
    told = tuple(f"{pid}:" for pid in kept)                # what is still said against a slip that stands was said then too: it sends nobody back to the desk
    if kept:
        entries, forms, found = parkho(work, {f: [row for row in them if row[0] in kept] for f, them in rows.items()}, script_points, done, films, kept)
    for turn in range(ROUNDS if mine else 0):
        words = task(mine, title, work, model, films) if not turn else AGAIN.format(work=work, problems="\n".join(f"- {p}" for p in wrong[:80]))
        session, used = ask(words, session)
        entries, forms, found = parkho(work, rows, script_points, done, films, kept)
        wrong = [p for p in found if p.partition(" ")[2].partition(" ")[0] not in told]
        steps.append({"round": turn, "usage": used, "bane": len(forms), "problems": len(wrong), "why": wrong[:40]})      # what was sent back is what BIE learns from
        if not wrong:
            break
    moves: dict = {}
    wahi = [str(x["point"]) for x in entries if "wahi" in x and not any(f" {x['point']}: wahi:" in p for p in found)]      # asked in another point's world
    for x in entries:
        if "nahi" in x:
            moves[str(x["nahi"])] = moves.get(str(x["nahi"]), 0) + 1
    (work / "khel-parchi.json").write_text(json.dumps({"schema": "bie.khel-parchi-heading/1", "khel": entries, "bane": list(forms), "problems": found}, ensure_ascii=False, indent=1), encoding="utf-8")
    aside = {}
    for name, kind in (("dhaara", dhaara_parchi), ("jaal", jaal_parchi), ("pehchaan", pehchaan), ("sharir", sharir_parchi)):      # these wait for a picture: the order, the asks and the slip are kept for the step that draws it
        aside[name] = [f for f in forms.values() if f.get("schema") == kind.SCHEMA]
        if name == "dhaara" and len(aside[name]) > 1:     # one chain for two points is one game and one picture
            aside[name] = [dict(dhaara_parchi.bina_tasveer(p, None, [x for q in p.get("points") or [p.get("point")] for x in films.get(q) or []])[0], points=p.get("points") or [p.get("point")]) for p in dhaara_parchi.ek_jaise([f["parchi"] for f in aside[name]])]
        if aside[name]:
            (work / f"khel-{name}.json").write_text(json.dumps({"schema": f"bie.{name}-parchi-heading/1", "khel": aside[name]}, ensure_ascii=False, indent=1), encoding="utf-8")
    worlds = [f for f in forms.values() if f.get("schema") not in (dhaara_parchi.SCHEMA, jaal_parchi.SCHEMA, pehchaan.SCHEMA, sharir_parchi.SCHEMA)]
    if worlds:
        khel_parchi.page(worlds, work / "khel-duniya.html", kicker="jaanch ka namuna")
    return {**graph, **{k: len(v) for k, v in aside.items()}, "points": sum(len(x) for x in rows.values()), "rakhe": len(kept), "wahi": wahi, "bane": len(forms), "khele": sum(1 for f in forms.values() if f.get("kadam")), "nahi": moves, "kadam": sum(len(f["kadam"]) for f in forms.values()), "problems": found, "steps": steps}
