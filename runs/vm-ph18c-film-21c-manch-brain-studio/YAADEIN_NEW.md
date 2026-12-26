## 26 December 2026 · 2.1c (Physics, motion: velocity, acceleration, rectilinear), job ph18c: the film with the manch

- A cut part goes to its mask's centroid (`built/parts/result.json` "centre"), not to the box you gave. A thin
  pantograph falls outside the mask, so a train road at the box centre lifted both trains about 2 % off their rails
  after every go. Put a vehicle's road at its centroid y (about the wheel line minus half the body).
- A push's `with_part` gets no plate (only a part's own acts count), so the rider leaves a whole copy behind (the yellow
  train doubled). Give the rider its own go to the same end point.
- A cut-part journey goes only to the raasta's last stop, in one 1.9 s go. A route back to its start (the ball) does not
  move at all, and a fast-slow-stop route jumps. Write each leg as its own act; acts are 1.2 s apart, and a go that
  overrides another mid-way keeps the motion smooth.
- A manch scene runs at real pace after its last anchor, and anchors must strictly increase (they cannot hold or
  rewind). For a story that stops at 3 s, anchor every later line at 3.00, 3.01 …; else the model runs to 54 s and
  contradicts its own cards. Read the card texts: the model's fact "script kehti hai … 4.5 m" went on screen word for
  word.
- On manch lines, text goes as `cards` (line, until): they do not count as big words, and big words (with their "gone"
  lines) may be on a third of the lines at most.
- A name of a thing goes on the thing: "acceleration" placed in the empty space above its box grew over the whole
  background and was outlined in gold. An arrow code draws to a "Velocity ka teer" point points wherever that point
  is (it pointed straight up); draw the velocity arrow along the motion yourself.
- film_check runs only as `/var/lib/bie/venv/bin/python tools/film_check.py …` (the job's own python, from the repo);
  every other form was refused.
