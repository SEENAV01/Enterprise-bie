# h2-1d · plan (step 1): where the chhaya is wrong

Lines 1-15 are on the manch (two scenes of gati model keph102_2_1; plate and movers are the manch's own pictures).
Five pictures are drawn for the other shots: S3 station, S4/S6 khet, S5 dibba, S7 sadak, S8 naksha.

## Lines the chhaya gets wrong

- **L10, L11: the screen gives the answer before the learner has thought.** L10's dekhna puts "−80" over the train
  coming from the other side, and L11's sutra is "−80 − 100 = ?". But L11 says "Pehle socho", and L13 is the line that
  works it out ("Uski disha ulti hai, toh zameen ke hisaab se ... minus 80"). The minus sign of the ground velocity is
  the step the learner has to find. Fix (fixes.json): L10 shows only "?" and L11 shows "aapse dekhne par velocity = ?".
  **For BIE:** manch.json's `sutra` was copied from the uncorrected chhaya when the job started (`manch.on_stage`), and
  `manch.apply` reads it from there. So this fix does not reach the manch card for L11 unless the fixes are applied to
  manch.json too.
- **L22-L24, world "Saath chalti gaadiyan": two cars are one thing ("Do gaadiyan").** A single cut part cannot come
  closer to itself, so L22's "ek-doosre ki or badhein, doori ghat-ti" and L23's "halke se chhoo" cannot happen as
  written. In this film the part is the grey car only, and the blue car stays where it is: seen from the blue car, the
  grey one closes the gap (L22: door → paas), then drifts slightly into it (L23). That is exactly what relative velocity
  means. L23's first road "dono lane par peeche → aage" would send that one part forward, away from the blue car, so the
  touch would never happen. Both cars going forward is the world's background flow anyway. Fix (fixes.json): L23 raasta
  "daayan lane → baayan lane ki or (zara sa)". **For BIE's writer:** give two cars as two things (neeli gaadi, dhoosar
  gaadi), each with its own road.
- **World "Station par do trainein": the platform is placed between the two trains** ("platform, uske ek taraf apni
  train, doosri taraf bagal wali"). The boy's window would then show the platform, and he would not be fooled, which
  goes against L17 ("khidki se aapko sirf bagal wali train dikh rahi hai"). The picture puts the other train on the next
  track on the window side, and the platform on the far side of our train. A world field cannot be fixed per line, so
  this is for BIE's writer.

- **L21 (added in step 2, after looking at the khet picture): its road sends the ball out of the train.** The first road
  is "patri (baayein) → patri (daayein)", and the only cut part that can go is the ball. The train runs off both edges
  of the picture, so cut and slid it would show its chopped end. Fix (fixes.json): raasta "Gend → dibbe ke andar gend
  aage", so the ball rolls inside the cut coach, and the arrows 100 + 10 = 110 carry what the farmer sees.

## For step 2 and for BIE (not chhaya faults)

- L16 (station) and L20 (dibba) each name two cut parts: the train or ball, and the boy. Code then makes the boy the
  pusher that follows (`do: push`), so he would slide away with the train or the ball. In maps, give the boy a face (for
  L16's thought bubble), not a cut part.
- Station `levels: true` and sadak `people: true`: no line of these worlds has water levels or words for anyone. They
  are left empty (the sadak is seen from straight above, so no faces show).
- L19-L21 (a ball rolled in the moving train, seen by the farmer) belong on the manch: a ground camera, with the train
  and the ball from one gati model (ball = train + 10 km/h). A still picture with cut parts cannot show a passing 600 m
  train and a 7 cm ball at true scale, or the ball outrunning its coach. Here the ball is drawn clearly visible, a little
  larger than life, and the arrows 100 + 10 = 110 carry L21. This is a new scene for keph102_2_1.
