# h2-1d · lines whose showing changes from the chhaya

- **3, 9, 14, 22: no act on the moving thing.** The chhaya has the trains or cars move here ("bhaag rahi", "ja rahi",
  "bhaagti", "aa rahi"), but BIE's E8 word list (`studio_film.MOVING_WORDS`) knows none of these words, so it rejects
  any act on these lines. What is seen instead: on 3, speed lines behind both trains and the farmer's line of sight; on 9,
  the "−" flies onto the arrow from 0 to −20 and an arrow on the yellow train points back; on 14, a long green arrow
  "180 km/h" and speed lines (the train rushes out on line 15, which BIE does accept); on 22, green arrows from the
  cars pointing at each other. **BIE needs:** these four forms in `MOVING_WORDS`, with a test. Then these lines get
  their acts.
- **5: the trains stay where they are drawn; the clock, a measure "20 km" and an arrow "peeche" show the line.** BIE
  plays a line's acts one after another, at least 1.2 s apart. Two trains starting at 100 and 80 would look as if the
  yellow one first falls far behind and then catches up, which is wrong. The 40 and 60 of the chhaya are dropped
  because the line says only 20. **BIE needs:** acts that start together.
- **16-18: station world changed.** As written, the platform stands between the two trains. Then the window would show
  the platform too, and the "my train is moving" feeling would not happen. Fixed: the platform is on the other side of
  your train, and from your window only the next train is seen. The world is drawn as two pictures: the window from
  inside (16-17), and the station from above (18), which the camera pulls out to from the window (`enter: zoom_out`).
  On 17 the measure starts at the boy.
- **19: the train does not arrive.** The line has no word of moving, so E8 would reject the act. The camera goes to
  the farmer, who is named, and his line of sight runs to the train.
- **21: the ball rides with the moving train; it does not roll by itself.** A part cut from inside another moving part
  stays behind in the air. The ball's own 10 km/h is the small arrow joined head-to-tail onto the train's 100.
- **Pictures.** The windows have no iron bars, so the train moving behind them can be cut cleanly. The yellow train has
  a driver's cab at each end, so it can run either way (10, 14-15) without running backwards. On the road, the cars'
  parts are named "Neeli car" and "Dhoosar car", so that no name stays behind on an empty place when they move.
