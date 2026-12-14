/* BIE khel mechanisms: other ways to ask the same questions (Navin, 13 December 2026: "Jahan pe koi cheej kisi ko
   pahunchani hai wahan pe mechanism daalke, like gulel ... ya gun ke andar sahi molecule bharke shoot karna"; "even with
   limited effects and mechanism we can design games in different possible combinations").
   A question keeps its shape and its answers (a drag's right/wrong, a basket's need/decoys/missing, a gate's pads); the
   form's `as` says how it is played:
     drag   -> "sling" (load, pull back, let go: the thing flies where the pull aims), "launcher" (load the chamber, aim,
               fire), "conveyor" (the things ride a belt: tap the right one and it is sent to the place), or the plain drag;
     choose -> the same delivery ways when every option is a thing (BIE's code gives it right, tray and wrong), or
               "debate" (two characters each say an option: tap the one who is right) and "sachjhooth" (mark each
               statement true or false), played in the panel (khel_core.js);
     basket -> "catch" (the things float past: catch the right ones), "balance" (put the right number of each on the
               scale's pan until it balances), or the plain basket;
     gate   -> "switch" (a railway point: set it, and the thing runs down that track), or the plain gate.
   Every answer still arrives as the plain question's answer ({item, target}, {make}, {gate}), so the help ladder, the
   wrong lines and the play-tester work the same way. */
/* the cartoon friend (Navin, 14 December 2026). He works only inside a way, where a person would: the railway porter with
   the molecule on his back, the catcher by the basket, the hand at the belt, the gunner and the slinger, and the one on
   the true-or-false card (khel_core.js); and he walks the flags on the level screen. 17:36: "abhi jo aadmi wala system hai
   wo pasand nahi aaya ... permanent hi aadmi jagah jagah ghum raha hai": he no longer roams the picture. Faces right; the
   CSS poses (walk, carry, reach, throw, hold, pull, kick, yes, no) move his arms and legs. With the class "judge" he wears
   a judge's robe, bands and wig and holds a gavel (Navin, 18:42: on the true-or-false card "the aadmi will be in a judge
   costume"); the parts marked "jd" show only then. */
window.KhelPerson = `<svg viewBox="-30 -46 60 92" aria-hidden="true"><g class="pb">
  <g class="leg l"><path d="M-5 8 L-7 30" stroke="#343a40" stroke-width="6" stroke-linecap="round"/></g><g class="leg r"><path d="M5 8 L7 30" stroke="#343a40" stroke-width="6" stroke-linecap="round"/></g>
  <rect x="-10" y="-17" width="20" height="26" rx="7" fill="#1c7ed6" stroke="#0b4f8a" stroke-width="2"/>
  <g class="jd"><path d="M-11 -17 L11 -17 L17 23 L-17 23Z" fill="#212529" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/><path d="M0 -17 V3" stroke="#495057" stroke-width="1.2"/><path d="M-3.5 -17 H-0.6 V-8 H-3.5Z M0.6 -17 H3.5 V-8 H0.6Z" fill="#fff" stroke="#adb5bd" stroke-width=".6"/></g>
  <g class="jd jtxt"><text x="0" y="15" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9.5" font-weight="900" fill="#ffd43b" textLength="29" lengthAdjust="spacingAndGlyphs">JUDGE</text></g>
  <g class="arm l"><path d="M-10 -12 L-20 2" stroke="#ffd8a8" stroke-width="5" stroke-linecap="round"/><path class="jd" d="M-10 -12 L-16.5 -2.5" stroke="#212529" stroke-width="7.5" stroke-linecap="round"/></g>
  <g class="arm r"><path d="M10 -12 L20 2" stroke="#ffd8a8" stroke-width="5" stroke-linecap="round"/><path class="jd" d="M10 -12 L16.5 -2.5" stroke="#212529" stroke-width="7.5" stroke-linecap="round"/>
    <g class="jd"><path d="M19.5 2.5 L26 -8" stroke="#7a4a21" stroke-width="2.6" stroke-linecap="round"/><rect x="21" y="-12.5" width="10" height="6.5" rx="1.6" fill="#8a5300" stroke="#5c3b1e" stroke-width="1" transform="rotate(-32 26 -9)"/></g></g>
  <circle cx="0" cy="-30" r="13" fill="#ffd8a8" stroke="#7a4a21" stroke-width="2.5"/><path d="M-13 -36 Q0 -50 13 -36 Q8 -44 0 -45 Q-8 -44 -13 -36Z" fill="#5c3b1e"/>
  <g class="jd" fill="#f1f3f5" stroke="#adb5bd" stroke-width="1"><path d="M-14.5 -31 Q-15 -47 0 -46.5 Q15 -47 14.5 -31 Q10 -41 0 -41.5 Q-10 -41 -14.5 -31Z"/><circle cx="-14" cy="-28" r="3.6"/><circle cx="-14.5" cy="-21.5" r="3.6"/><circle cx="-13.5" cy="-15" r="3.4"/><circle cx="14" cy="-28" r="3.6"/><circle cx="14.5" cy="-21.5" r="3.6"/><circle cx="13.5" cy="-15" r="3.4"/></g>
  <circle cx="-4.5" cy="-31" r="2" fill="#1d1a16"/><circle cx="4.5" cy="-31" r="2" fill="#1d1a16"/>
  <path class="mo" d="M-5 -24 Q0 -20 5 -24" stroke="#1d1a16" stroke-width="2" fill="none" stroke-linecap="round"/>
  <path class="my" d="M-6 -25 Q0 -15 6 -25Z" fill="#a61e4d" stroke="#1d1a16" stroke-width="1.5" stroke-linejoin="round"/>
  <path class="mn" d="M-5 -21 Q0 -26 5 -21" stroke="#1d1a16" stroke-width="2" fill="none" stroke-linecap="round"/></g></svg>`;

window.KhelMech = function (K) {
  const {fx, frame, AU, wait, tween, ease, shuffle, esc, form, fast} = K;
  const F = () => form();
  const svgNS = 'http://www.w3.org/2000/svg';
  const fxSvg = () => {   // one overlay for the mechanisms' drawings, in frame pixels
    let s = fx.querySelector('svg.mech');
    if (!s) { s = document.createElementNS(svgNS, 'svg'); s.setAttribute('class', 'mech'); fx.appendChild(s); }
    s.setAttribute('viewBox', `0 0 ${frame.clientWidth} ${frame.clientHeight}`);
    return s;
  };
  const clearSvg = () => fx.querySelector('svg.mech')?.remove();
  const nearestTarget = (run, p, slack = 1.35) => {
    let best = null, bd = 1e9;
    for (const t of run.v.targets()) { const d = Math.hypot(t.x - p.x, t.y - p.y); if (d < t.r * slack && d < bd) { bd = d; best = t; } }
    return best;
  };
  const thingDiv = (run, id, cls) => {
    const d = document.createElement('div'); d.className = 'mthing ' + (cls || ''); d.dataset.item = id;
    d.innerHTML = run.v.ghost(id); fx.appendChild(d); return d;
  };
  const place = (d, x, y, s = 1, r = 0) => { d.style.transform = `translate(${x}px, ${y}px) translate(-50%, -50%) rotate(${r}deg) scale(${s})`; };
  const sparks = (x, y, color = '#ffd43b', n = 14) => {   // frame-pixel sparks for a hit
    for (let i = 0; i < n; i++) {
      const s = document.createElement('i'); s.className = 'spark'; s.style.background = color; fx.appendChild(s);
      const a = Math.random() * Math.PI * 2, r = 40 + Math.random() * 70;
      tween(fast ? 60 : 650, t => { s.style.transform = `translate(${x + Math.cos(a) * r * t}px, ${y + Math.sin(a) * r * t - 30 * t * (1 - t)}px) scale(${1 - t})`; s.style.opacity = 1 - t; }, ease.out).then(() => s.remove());
    }
  };
  const ring = (x, y, color = '#fff3a0') => {
    const r = document.createElement('i'); r.className = 'hitring'; r.style.borderColor = color; fx.appendChild(r);
    tween(fast ? 60 : 520, t => { r.style.transform = `translate(${x}px, ${y}px) translate(-50%, -50%) scale(${.3 + 1.7 * t})`; r.style.opacity = 1 - t; }, ease.out).then(() => r.remove());
  };
  const flyArc = (d, a, b, h, ms) => tween(fast ? 80 : ms, t => {
    const x = a.x + (b.x - a.x) * t, y = a.y + (b.y - a.y) * t - h * 4 * t * (1 - t);
    place(d, x, y, 1, t * 540);
  }, ease.lin);
  // the friend: made for one way and removed with it; feet() stands him with his feet at (x, y), facing left if flip
  const person = cls => { const d = document.createElement('div'); d.className = 'person ' + (cls || ''); d.innerHTML = window.KhelPerson || ''; fx.appendChild(d); return d; };
  const feet = (d, x, y, flip) => { if (!d) return; d.style.transform = `translate(${x}px, ${y}px) translate(-50%, -100%)`; if (flip !== undefined) d.classList.toggle('flip', !!flip); };
  const act = (d, k, ms = 1300) => { if (!d) return; d.classList.remove(k); void d.offsetWidth; d.classList.add(k); if (ms) setTimeout(() => d.classList.remove(k), fast ? 80 : ms); };
  let railN = 0;   // the railway's rider: the porter, then the buggy, by turns
  const hit = (x, y, good) => { ring(x, y, good ? '#b2f2bb' : '#ffa8a8'); sparks(x, y, good ? '#ffd43b' : '#ff8787', good ? 16 : 8); AU.sfx(good ? 'pop' : 'crack'); };

  /* the loading tray shared by the sling and the launcher: drag (or tap) a thing into the pouch or chamber */
  function loader(run, b, side, at, onLoad) {
    const list = b.tray ? shuffle(b.tray) : null;
    if (!list) return {list: null, draw() { }};
    const draw = () => run.tray(list, side);
    draw();
    const t = fx.querySelector('.tray');
    t.querySelectorAll('.tile').forEach(tile => {
      tile.addEventListener('pointerdown', e => {
        if (!run.want) return;
        e.stopPropagation(); e.preventDefault();
        const id = tile.dataset.item, r0 = frame.getBoundingClientRect();
        const g = thingDiv(run, id, 'drag'); let moved = false;
        const pos = ev => ({x: ev.clientX - r0.left, y: ev.clientY - r0.top});
        place(g, pos(e).x, pos(e).y);
        const mv = ev => { moved = true; const p = pos(ev); place(g, p.x, p.y); };
        const up = ev => {
          window.removeEventListener('pointermove', mv); window.removeEventListener('pointerup', up);
          const p = pos(ev); g.remove();
          if (!moved || Math.hypot(p.x - at().x, p.y - at().y) < 90) onLoad(id); else AU.sfx('back');
        };
        window.addEventListener('pointermove', mv); window.addEventListener('pointerup', up);
      });
    });
    return {list, draw};
  }

  /* ---- gulel: pull back and let go; the thing lands where the pull aims ---- */
  function sling(run, b) {
    const right = b.right || [], [demoItem, demoTarget] = right[0] || [];
    const side = run.sideFor(b.focus, b.cam), W = () => frame.clientWidth, H = () => frame.clientHeight;
    const MAXP = 150, K = () => Math.max(frame.clientWidth, frame.clientHeight) * 1.05 / MAXP;   // a full pull reaches across the frame
    let ammo = b.tray ? null : (b.items && b.items[0]) || demoItem, pouch = null, bands = null, aimLine = null, st = null, guy = null;
    // where the sling stands along the bottom: by the tray, in the middle, or across. A pull under 18 px is no shot, so a
    // right target close beside the sling could not be hit (job kh5: RuBisCO above the sling, the play-tester stuck);
    // it stands where every right target needs a real pull (MIND away), else where they are farthest.
    let rs = [];
    const MIND = 170, X = {near: () => side === 'right' ? W() - run.trayW() - 96 : run.trayW() + 96,
      mid: () => side === 'right' ? (W() - run.trayW()) / 2 : run.trayW() + (W() - run.trayW()) / 2,
      far: () => side === 'right' ? 96 : W() - 96};
    let at = 'near';
    const L = () => ({x: X[at](), y: H() - 92});
    const stand = () => {
      const ts = [];
      for (const [, t] of right) { try { if (t) ts.push(run.tgtPx(t)); } catch (e) { /* not a place */ } }
      let best = 'near', most = -1;
      for (const k of ['near', 'mid', 'far']) {
        at = k; const l = L(), d = ts.length ? Math.min(...ts.map(t => Math.hypot(t.x - l.x, t.y - l.y))) : Infinity;
        if (d >= MIND) { best = k; break; }
        if (d > most) { most = d; best = k; }
      }
      at = best;
    };
    const drawSling = (p) => {
      const s = fxSvg(), l = L(), q = p || l, gx = l.x + (side === 'right' ? 62 : -62);
      run.mechRect = [Math.min(l.x - 70, gx - 26), l.y - 70, Math.max(l.x + 70, gx + 26), H()];
      feet(guy, gx, H() - 4, side === 'right');   // the slinger stands by his sling
      s.innerHTML = `${ringSvg(rs, run)}<g class="slingY"><path d="M${l.x} ${l.y + 80} L${l.x} ${l.y + 30} M${l.x} ${l.y + 30} L${l.x - 30} ${l.y - 18} M${l.x} ${l.y + 30} L${l.x + 30} ${l.y - 18}" stroke="#7a4a21" stroke-width="13" stroke-linecap="round" fill="none"/>
        <path d="M${l.x - 30} ${l.y - 18} L${q.x} ${q.y} L${l.x + 30} ${l.y - 18}" stroke="#c0392b" stroke-width="5" fill="none"/></g>
        ${p ? (() => { const land = {x: l.x - (p.x - l.x) * K(), y: l.y - (p.y - l.y) * K()}, h = Math.hypot(land.x - l.x, land.y - l.y) * .22;
          let d = ''; for (let i = 0; i <= 24; i++) { const t = i / 24, x = l.x + (land.x - l.x) * t, y = l.y + (land.y - l.y) * t - h * 4 * t * (1 - t); d += (i ? 'L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1); }
          return `<path d="${d}" stroke="#fffdf2" stroke-width="5" stroke-dasharray="3 12" stroke-linecap="round" fill="none" opacity=".95"/><circle cx="${land.x}" cy="${land.y}" r="16" fill="none" stroke="#fffdf2" stroke-width="4"/>`; })() : ''}`;
      if (pouch) place(pouch, q.x, q.y, .62);
    };
    const load = id => { ammo = id; if (pouch) pouch.remove(); pouch = thingDiv(run, id, 'pouch'); AU.sfx('pick'); drawSling(null); run.mech = {kind: 'sling', launch: L(), K: K(), loaded: ammo}; };
    let ld = null;
    const spec = Object.assign({mode: 'mech', wantExtra: {items: []}}, b, {demoItem, demoTarget,
      show: async () => {
        run.panel(null);
        await run.frameFor(b.cam, b.tray ? side : null, b.tray ? run.trayW() : 0);
        stand(); rs = rings(run, b); guy = guy || person('hold');
        ld = loader(run, b, side, L, load);
        drawSling(null); if (ammo) load(ammo); else run.mech = {kind: 'sling', launch: L(), K: K(), loaded: null};
        st = {down: e => {
          if (!run.want || !ammo || !pouch) return;
          const r0 = frame.getBoundingClientRect(), p = {x: e.clientX - r0.left, y: e.clientY - r0.top}, l = L();
          if (Math.hypot(p.x - l.x, p.y - l.y) > 80) return;
          e.preventDefault(); e.stopPropagation(); AU.sfx('stretch'); guy?.classList.add('pull');
          const mv = ev => {
            let q = {x: ev.clientX - r0.left, y: ev.clientY - r0.top}, dx = q.x - l.x, dy = q.y - l.y, m = Math.hypot(dx, dy);
            if (m > MAXP) { dx *= MAXP / m; dy *= MAXP / m; } q = {x: l.x + dx, y: l.y + dy};
            drawSling(q);
            st.q = q;   // no place lights up while aiming: only the hint shows where (Navin, 14 December 2026)
          };
          const up = async () => {
            window.removeEventListener('pointermove', mv); window.removeEventListener('pointerup', up);
            const q = st.q; st.q = null; guy?.classList.remove('pull');
            if (!q || Math.hypot(q.x - l.x, q.y - l.y) < 18) { drawSling(null); return; }
            act(guy, 'throw', 450);   // let go from his hand
            let land = {x: l.x - (q.x - l.x) * K(), y: l.y - (q.y - l.y) * K()};
            const ring = rs.find(t => Math.hypot(t.x - land.x, t.y - land.y) < Math.max(24, t.r * .8) * 1.6);
            if (ring) land = {x: ring.x, y: ring.y};   // a shot near a ring goes into it
            const flier = pouch; pouch = null; drawSling(null); AU.sfx('shoot');
            const tg0 = nearestTarget(run, land), good0 = tg0 && right.some(([i, t]) => (i === '*' || i === ammo) && t === tg0.id);
            const h = Math.hypot(land.x - q.x, land.y - q.y) * .22, arcPts = Array.from({length: 25}, (_, i) => { const t = i / 24; return {x: q.x + (land.x - q.x) * t, y: q.y + (land.y - q.y) * t - h * 4 * t * (1 - t)}; });
            const wall = !good0 && tg0 ? wallOn(run, arcPts.slice(2, -2), tg0.id) : null;
            if (wall) {
              const stop = wall.at; await flyArc(flier, q, stop, h * .6, 420); AU.sfx('thud'); hit(stop.x, stop.y, false);
              await tween(fast ? 40 : 380, t => place(flier, stop.x, stop.y + 70 * t, .62 * (1 - .4 * t))); flier.remove();
              act(guy, 'no'); run.give({item: ammo, target: tg0.id}); return;
            }
            await flyArc(flier, q, land, h, 650);
            const tg = nearestTarget(run, land);
            if (!tg) { hit(land.x, land.y, false); flier.remove(); act(guy, 'no'); load(ammo); return; }      // missed everything: try again
            const good = right.some(([i, t]) => (i === '*' || i === ammo) && t === tg.id);
            flier.remove(); hit(tg.x, tg.y, good); act(guy, good ? 'yes' : 'no');
            run.give({item: ammo, target: tg.id});
          };
          window.addEventListener('pointermove', mv); window.addEventListener('pointerup', up);
        }};
        frame.addEventListener('pointerdown', st.down, true);
      },
      check: async ans => {
        if (right.some(([i, t]) => (i === '*' || i === ans.item) && t === ans.target)) { cleanup(); run.bubble(null); return {ok: true}; }
        const line = run.wrongLine(b.wrong, ans.item, ans.target);
        return {ok: false, line, act: async () => { AU.sfx('thud'); await run.v.act('reject', {item: ans.item, to: ans.target}); if (b.tray) { ammo = null; drawSling(null); } else load(ammo); }};
      },
      demoRun: async () => {
        if (!demoItem) return;
        if (ammo !== demoItem) load(demoItem);
        const l = L(), tp = run.tgtPx(demoTarget), q = {x: l.x - (tp.x - l.x) / K(), y: l.y - (tp.y - l.y) / K()};
        run.v.glow([], [demoTarget]); drawSling(q); await wait(fast ? 100 : 1300); drawSling(null); run.v.glow([], []);
      },
      vary: () => { if (ld && ld.list) ld.draw(); }
    });
    const cleanup = () => { if (st) frame.removeEventListener('pointerdown', st.down, true); st = null; pouch?.remove(); pouch = null; guy?.remove(); guy = null; clearSvg(); run.tray(null); run.v.glow([], []); run.mech = null; run.mechRect = null; };
    return run.ask(spec).finally(cleanup);
  }

  /* ---- bandook (gun): load it, aim it, fire. Navin, 14 December 2026, on 11.8's game: "gun ko handle karne mein
     pareshani ho rahi hai, also shoot sound and the dashed line should always be there taaki player exact place par
     shoot kar sake, kahan shoot karna hai wo hint se hi aaye, aur jab shoot ho to shoot sound ke sath molecule waha
     pahunche". So: a dashed line runs from the muzzle to a cross-hair all the time; a touch or a drag anywhere moves the
     cross-hair there and leaves it (a touch never fires); the Chalao button fires; the shot flies down the line to the
     cross-hair and lands on the place under it; no place lights up while aiming (only the hint shows where). ---- */
  function launcher(run, b) {
    const right = b.right || [], [demoItem, demoTarget] = right[0] || [];
    const side = run.sideFor(b.focus, b.cam), W = () => frame.clientWidth, H = () => frame.clientHeight;
    let ammo = b.tray ? null : (b.items && b.items[0]) || demoItem, shell = null, st = null, ld = null, btn = null, busy = false, aim = null, rs = [], guy = null;
    // the gun stands a little out from the tray; the gunner stands between them, hands on it
    const B = () => ({x: side === 'right' ? W() - run.trayW() - 114 : run.trayW() + 114, y: H() - 46});
    const G = () => ({x: B().x + (side === 'right' ? 70 : -70), y: H() - 4});
    const home = () => ({x: B().x + (side === 'right' ? -170 : 170), y: H() * .55});   // beside the gun, off the talk
    const draw = () => {
      const s = fxSvg(), o = B(), q = aim || home(), ang = Math.atan2(q.y - o.y, q.x - o.x) * 180 / Math.PI;
      const m = {x: o.x + Math.cos(ang * Math.PI / 180) * 88, y: o.y + Math.sin(ang * Math.PI / 180) * 88};
      const g = G(); feet(guy, g.x, g.y, side === 'right');
      run.mechRect = [Math.min(o.x - 60, g.x - 26), o.y - 100, Math.max(o.x + 110, g.x + 26), H()];
      s.innerHTML = `${ringSvg(rs, run)}<line x1="${m.x}" y1="${m.y}" x2="${q.x}" y2="${q.y}" stroke="#fffdf2" stroke-width="6" stroke-dasharray="4 12" stroke-linecap="round" opacity=".95"/>
        <line x1="${m.x}" y1="${m.y}" x2="${q.x}" y2="${q.y}" stroke="#e8590c" stroke-width="3" stroke-dasharray="4 12" stroke-linecap="round"/>
        <g transform="translate(${q.x} ${q.y})" class="xhair"><circle r="17" fill="none" stroke="#fffdf2" stroke-width="6"/><circle r="17" fill="none" stroke="#e8590c" stroke-width="3"/>
          <path d="M-26 0 H-9 M9 0 H26 M0 -26 V-9 M0 9 V26" stroke="#e8590c" stroke-width="3" stroke-linecap="round"/><circle r="2.5" fill="#e8590c"/></g>
        <g transform="translate(${o.x} ${o.y})"><rect x="-44" y="10" width="88" height="26" rx="10" fill="#495057"/>
        <g class="barrel" transform="rotate(${ang})"><rect x="0" y="-15" width="86" height="30" rx="12" fill="#343a40" stroke="#fffdf2" stroke-width="3"/><rect x="70" y="-19" width="20" height="38" rx="6" fill="#f08c00"/></g>
        <circle r="30" fill="${ammo ? '#2f9e44' : '#868e96'}" stroke="#fffdf2" stroke-width="4"/></g>`;
      if (shell) place(shell, o.x, o.y, .5);
      if (btn) { btn.disabled = !ammo || busy; btn.style.left = (side === 'right' ? o.x - 160 : o.x + 64) + 'px'; btn.style.top = (o.y - 24) + 'px'; }
      run.mech = Object.assign(run.mech || {kind: 'launcher'}, {base: o, aim: q, loaded: ammo});
    };
    const aimAt = p => {
      const ring = rs.find(t => Math.hypot(t.x - p.x, t.y - p.y) < Math.max(24, t.r * .8) * 1.5);
      aim = ring ? {x: ring.x, y: ring.y} : {x: Math.max(8, Math.min(W() - 8, p.x)), y: Math.max(8, Math.min(H() - 60, p.y))};
      draw();
    };
    const load = id => { ammo = id; shell?.remove(); shell = thingDiv(run, id, 'pouch'); AU.sfx('pump'); run.mech = {kind: 'launcher'}; draw(); };
    const fire = async () => {
      if (!run.want || !ammo || !shell || busy) return;
      busy = true; const o = B(), q = aim || home(), flier = shell; shell = null; draw();
      AU.sfx('shoot'); frame.classList.remove('kick'); void frame.offsetWidth; frame.classList.add('kick'); act(guy, 'kick', 350);
      const tg0 = nearestTarget(run, q), good0 = tg0 && right.some(([i, x]) => (i === '*' || i === ammo) && x === tg0.id);
      const line = Array.from({length: 25}, (_, i) => ({x: o.x + (q.x - o.x) * i / 24, y: o.y + (q.y - o.y) * i / 24}));
      const wall = !good0 && tg0 ? wallOn(run, line.slice(3, -2), tg0.id) : null;
      const end = wall ? wall.at : q;
      await tween(fast ? 60 : Math.max(260, Math.hypot(end.x - o.x, end.y - o.y) * .9), k => place(flier, o.x + (end.x - o.x) * k, o.y + (end.y - o.y) * k, .5 + .4 * k), ease.lin);
      if (wall) { AU.sfx('thud'); hit(end.x, end.y, false); await tween(fast ? 40 : 380, t => place(flier, end.x, end.y + 70 * t, .9 * (1 - .4 * t))); flier.remove(); busy = false; act(guy, 'no'); run.give({item: ammo, target: tg0.id}); return; }
      flier.remove(); busy = false;
      const tg = nearestTarget(run, q);
      if (!tg) { hit(q.x, q.y, false); act(guy, 'no'); load(ammo); return; }
      const good = right.some(([i, x]) => (i === '*' || i === ammo) && x === tg.id);
      hit(tg.x, tg.y, good); act(guy, good ? 'yes' : 'no');
      run.give({item: ammo, target: tg.id});
    };
    const spec = Object.assign({mode: 'mech', wantExtra: {items: []}}, b, {demoItem, demoTarget,
      show: async () => {
        run.panel(null);
        await run.frameFor(b.cam, b.tray ? side : null, b.tray ? run.trayW() : 0);
        ld = loader(run, b, side, B, load); rs = rings(run, b); guy = guy || person('hold');
        btn = document.createElement('button'); btn.type = 'button'; btn.className = 'fireBtn'; btn.textContent = '💥 Chalao'; fx.appendChild(btn);
        btn.addEventListener('pointerdown', e => { e.stopPropagation(); });
        btn.onclick = e => { e.stopPropagation(); AU.init(); fire(); };
        if (ammo) load(ammo); else { run.mech = {kind: 'launcher'}; draw(); }
        st = {down: e => {
          if (!run.want || busy) return;
          if (e.target.closest('.tray, .panel, .hb, button, .card, .eq')) return;
          e.preventDefault(); e.stopPropagation();
          const r0 = frame.getBoundingClientRect(), at = ev => ({x: ev.clientX - r0.left, y: ev.clientY - r0.top});
          aimAt(at(e));
          const mv = ev => aimAt(at(ev));
          const up = () => { window.removeEventListener('pointermove', mv); window.removeEventListener('pointerup', up); AU.sfx('tap'); };
          window.addEventListener('pointermove', mv); window.addEventListener('pointerup', up);
        }};
        frame.addEventListener('pointerdown', st.down, true);
      },
      check: async ans => {
        if (right.some(([i, t]) => (i === '*' || i === ans.item) && t === ans.target)) { cleanup(); run.bubble(null); return {ok: true}; }
        return {ok: false, line: run.wrongLine(b.wrong, ans.item, ans.target), act: async () => { AU.sfx('thud'); await run.v.act('reject', {item: ans.item, to: ans.target}); if (b.tray) { ammo = null; draw(); } else load(ammo); }};
      },
      demoRun: async () => { if (!demoItem) return; if (ammo !== demoItem) load(demoItem); run.v.glow([], [demoTarget]); aimAt(run.tgtPx(demoTarget)); await wait(fast ? 100 : 1400); },
      vary: () => { if (ld && ld.list) ld.draw(); }
    });
    const cleanup = () => { if (st) frame.removeEventListener('pointerdown', st.down, true); st = null; shell?.remove(); shell = null; btn?.remove(); btn = null; guy?.remove(); guy = null; clearSvg(); run.tray(null); run.v.glow([], []); run.mech = null; run.mechRect = null; };
    return run.ask(spec).finally(cleanup);
  }

  /* a wall the world marks (a place with "wall": true, such as a bundle sheath's thick wall) stops a shot that goes the
     wrong way: the molecule hits it with a thud and falls (Navin, 14 December 2026: the play's move is the science's
     move: "impervious to gaseous exchange" is felt, not only read). A right shot is never stopped. */
  const wallOn = (run, pts, land) => {
    const P = (F().world || {}).places || {};
    const seg = (p, a, b) => { const dx = b.x - a.x, dy = b.y - a.y, L2 = dx * dx + dy * dy || 1, t = Math.max(0, Math.min(1, ((p.x - a.x) * dx + (p.y - a.y) * dy) / L2)); return Math.hypot(p.x - a.x - dx * t, p.y - a.y - dy * t); };
    for (const [id, pl] of Object.entries(P)) {
      if (!pl.wall || id === land) continue;
      // a long wall is its lines ("paths": [[[x, y], ...], ...] in picture units, gaps left open); a short one, its circle
      const lines = (pl.paths || []).map(l => l.map(([x, y]) => run.v.px(x, y))), thick = Math.max(14, (pl.thick || 24) * run.v.scale());
      let hitAt = null;
      if (lines.length) hitAt = pts.find(p => lines.some(l => l.some((a, i) => i && seg(p, l[i - 1], a) < thick)));
      else { let q; try { q = run.tgtPx(id); } catch (e) { continue; } const r = Math.max(22, (pl.r || 40) * run.v.scale()); hitAt = pts.find(p => Math.hypot(p.x - q.x, p.y - q.y) < r); }
      if (hitAt) return {id, at: hitAt};
    }
    return null;
  };
  /* where a shot may go: the right place and the wrong places the question names (and, if fewer than three, the nearest
     other places on the screen), each a ring the learner chooses among (Navin, 14 December 2026, 15:19: "gun mein jagah
     ke liye shoot karne mein bacha confuse ho jaayega ... multiple round circles jahan aim karna hai, bacha unme se sahi
     jagah ko shoot karega; yahi principle gulel wale ke liye bhi"). Which one is right only the hint shows. */
  const rings = (run, b) => {
    const all = run.v.targets(), by = Object.fromEntries(all.map(t => [t.id, t]));
    const want = new Set((b.right || []).map(([, t]) => t));
    for (const k of Object.keys(b.wrong || {})) { const t = k.includes('@') ? k.split('@')[1] : ''; if (t && t !== '*') want.add(t); }
    const W = frame.clientWidth, H = frame.clientHeight, on = t => t.x > 30 && t.x < W - 30 && t.y > 50 && t.y < H - 30;
    let out = [...want].map(id => by[id]).filter(t => t && on(t));
    if (out.length < 3) {
      const r0 = out[0] || {x: W / 2, y: H / 2};
      out = out.concat(all.filter(t => !want.has(t.id) && on(t) && !(((F().world || {}).places || {})[t.id] || {}).wall)
        .sort((a, z) => Math.hypot(a.x - r0.x, a.y - r0.y) - Math.hypot(z.x - r0.x, z.y - r0.y)).slice(0, 3 - out.length));
    }
    return out.slice(0, 5);
  };
  // each ring carries its place's name (Navin, 14 December 2026, after kh6: "gulel ya gun mein jin spots ke options diye gaye
  // hai jinme se chunna hai, un spots ke naam to do unke sath"), unless the picture's own name chip already shows it
  const ringName = (run, t) => { const p = ((F().world || {}).places || {})[t.id] || {}; return p.name && (!run.names || !p.label) ? p.name : ''; };
  const ringSvg = (list, run) => list.map(t => { const R = Math.max(24, t.r * .8), n = run ? ringName(run, t) : '', H = frame.clientHeight, below = t.y + R + 18 < H - 8;
    return `<g class="aimring"><circle cx="${t.x}" cy="${t.y}" r="${R}" fill="rgba(255,253,242,.14)" stroke="#fffdf2" stroke-width="5" stroke-dasharray="9 7"/><circle cx="${t.x}" cy="${t.y}" r="${R}" fill="none" stroke="#1c7ed6" stroke-width="2.5" stroke-dasharray="9 7"/>${n ? `<text class="ringname" x="${t.x}" y="${below ? t.y + R + 17 : t.y - R - 8}" text-anchor="middle">${esc(n)}</text>` : ''}</g>`; }).join('');
  const kitOf = k => (((F().kit || {}).molecules || {})[((F().things || {})[k] || {}).what] || {});
  const rise = (x, y, text) => {
    const d = document.createElement('div'); d.className = 'risetag'; d.textContent = text; fx.appendChild(d);
    tween(fast ? 120 : 1400, t => { d.style.transform = `translate(${x}px, ${y - 46 * t}px)`; d.style.opacity = t > .75 ? (1 - t) / .25 : 1; }, ease.lin).then(() => d.remove());
  };

  /* ---- pakdo: the things float past; catch the ones the basket needs ---- */
  function catcher(run, b) {
    const side = run.sideFor(b.at, b.cam), have = new Set(), need = b.need || [], decoys = b.decoys || {}, missing = b.missing || {};
    let floats = [], raf = 0, last = 0, guy = null;
    // the catcher waits beside the basket; a tap sends him running under that thing: he jumps, catches it, and carries it
    // back over his head into the basket (Navin, 17:36: "hawa mein udte molecule pakadne ke liye")
    // he waits in the strip between the basket and the frame's edge, clear of the directive chip in the middle
    const home = () => { const W = frame.clientWidth, m = (run.trayW() + 14) / 2;
      return {x: side === 'right' ? W - m : m, y: frame.clientHeight - 6}; };
    const runTo = async (from, x) => { guy.classList.add('walk'); feet(guy, from, home().y, x < from);
      await tween(fast ? 40 : Math.min(650, 180 + Math.abs(x - from) * 1.1), t => feet(guy, from + (x - from) * t, home().y), ease.inOut); guy.classList.remove('walk'); };
    const box = () => {
      let x = fx.querySelector('.basket');
      if (!x) { x = document.createElement('div'); x.className = 'basket'; fx.appendChild(x); }
      x.dataset.side = side; x.style.setProperty('--tw', run.trayW() + 'px');
      x.innerHTML = `<div class="bt">${esc(run.boxTitle(b, 'Tokri'))}</div><div class="bi">${(b.have || []).map(h => `<span class="chip e">${esc(h)}</span>`).join('')}${[...have].map(k => `<span class="chip">${esc((F().things[k] || {}).label || k)}</span>`).join('')}</div><button class="btn mk" type="button">${esc(b.button || 'Make')}</button>`;
      x.querySelector('.mk').onclick = () => run.give({make: true});
      return x;
    };
    const spawn = () => {
      floats.forEach(f => f.d.remove());
      const W = frame.clientWidth, H = frame.clientHeight, top = (document.getElementById('hud')?.offsetHeight || 40) + 40;
      // the floats stay above the basket, so its button is never under one (job kh4: the play-tester could not press it)
      const bx = fx.querySelector('.basket')?.getBoundingClientRect(), r0 = frame.getBoundingClientRect();
      const floor = bx ? Math.max(top + 60, bx.top - r0.top - 46) : H - 70;
      const list = shuffle((b.tray || []).filter(k => !have.has(k))), lane = (floor - top) / Math.max(1, list.length);
      const x0 = side === 'right' ? 70 : run.trayW() + 70, x1 = side === 'right' ? W - run.trayW() - 70 : W - 70;
      floats = list.map((k, i) => {
        const d = thingDiv(run, k, 'float'); d.dataset.item = k;
        const speed = 1 + .3 * Math.max(0, (run.s.round || 1) - 1);   // later rounds, quicker hands
        const f = {k, d, x: x0 + (x1 - x0) * ((i * .37 + .1) % 1), y: top + lane * (i + .5), vx: (i % 2 ? -1 : 1) * (26 + 10 * (i % 3)) * speed, ph: i * 1.7, x0, x1};
        d.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); if (run.want) tap(f); });
        return f;
      });
      const step = now => {
        const dt = Math.min(.05, (now - (last || now)) / 1000); last = now;
        for (const f of floats) {
          if (!fast) { f.x += f.vx * dt; if (f.x < f.x0 || f.x > f.x1) f.vx *= -1; }
          place(f.d, f.x, f.y + (fast ? 0 : Math.sin(now / 600 + f.ph) * 10), .8);
        }
        raf = requestAnimationFrame(step);
      };
      cancelAnimationFrame(raf); raf = requestAnimationFrame(step);
    };
    const tap = f => run.give({item: f.k, target: b.at, float: f});
    const spec = Object.assign({}, b, {mode: 'mech', wantExtra: {items: []}, demoTarget: b.at,
      show: async () => { run.panel(null); await run.frameFor(b.cam, side, run.trayW()); box(); spawn(); guy = guy || person(); feet(guy, home().x, home().y, side === 'left'); run.mech = {kind: 'catch'}; },
      check: async ans => {
        if (ans.make) {
          const miss = need.find(k => !have.has(k));
          if (!miss) { cleanup(); run.bubble(null); return {ok: true}; }
          return {ok: false, line: missing[miss] || b.hint};
        }
        const f = ans.float, p = f ? {x: f.x, y: f.y} : run.tgtPx(b.at);
        const W = frame.clientWidth, h = home(), gx = f ? Math.max(26, Math.min(W - 26, f.x)) : h.x;
        if (decoys[ans.item]) {
          if (f && guy) { await runTo(h.x, gx); act(guy, 'reach', 420); await wait(fast ? 30 : 200); }
          hit(p.x, p.y, false); act(guy, 'no');
          if (f) { f.d.classList.remove('slip'); void f.d.offsetWidth; f.d.classList.add('slip'); }   // it slips out of the hand
          if (f && guy) runTo(gx, h.x);
          return {ok: false, line: decoys[ans.item]};
        }
        if (f) { floats = floats.filter(x => x !== f); const bx = fx.querySelector('.basket').getBoundingClientRect(), r0 = frame.getBoundingClientRect(), Z = {x: bx.left - r0.left + bx.width / 2, y: bx.top - r0.top + 30};
          if (guy) {
            await runTo(h.x, gx); guy.classList.add('reach');
            const top = {x: gx, y: h.y - 76}; await flyArc(f.d, p, top, 20, 300); AU.sfx('catch');
            guy.classList.add('walk'); feet(guy, gx, h.y, h.x < gx);
            await tween(fast ? 40 : Math.min(650, 180 + Math.abs(h.x - gx) * 1.1), t => { const x = gx + (h.x - gx) * t; feet(guy, x, h.y); place(f.d, x, h.y - 76, .8); }, ease.inOut);
            guy.classList.remove('walk', 'reach'); act(guy, 'throw', 450);
            await flyArc(f.d, {x: h.x, y: h.y - 76}, Z, 50, 320); act(guy, 'yes');
          } else await flyArc(f.d, p, Z, 60, 450);
          f.d.remove(); }
        have.add(ans.item); AU.sfx('catch'); hit(p.x, p.y, true); box();
        const km = kitOf(ans.item), fm = km.formula || '', nC = (/^C(\d*)(?![a-z])/.exec(fm) || [])[1];
        if (fm) rise(p.x, p.y - 20, `${km.shown || fm.replace(/([+-])(\d*)$/, '').replace(/\d/g, dd => '₀₁₂₃₄₅₆₇₈₉'[+dd])} · ${nC === undefined ? 0 : (nC || 1)}C`);   // what it is, in its own atoms
        return {soft: true};
      },
      demoRun: async () => { for (const k of need) if (!have.has(k)) { const f = floats.find(x => x.k === k); if (f) { f.d.classList.add('glowing'); await wait(fast ? 50 : 900); f.d.classList.remove('glowing'); } } },
      vary: () => spawn()
    });
    const cleanup = () => { cancelAnimationFrame(raf); floats.forEach(f => f.d.remove()); floats = []; fx.querySelector('.basket')?.remove(); guy?.remove(); guy = null; run.mech = null; };
    return run.ask(spec).finally(cleanup);
  }

  /* ---- taraazu: put the right number of each thing on the pan until the scale balances ---- */
  function balance(run, b) {
    const side = run.sideFor(b.at, b.cam), want = b.need_n || {}, decoys = b.decoys || {}, missing = b.missing || {}, extra = b.extra || {};
    const n = Object.fromEntries((b.tray || []).map(k => [k, 0]));
    let tilt = -12, el = null;
    const total = () => Object.values(n).reduce((a, x) => a + x, 0), goal = Object.values(want).reduce((a, x) => a + x, 0);
    const coin = row => {   // a coin flies from the row into the right pan (the scale is a shop: pay, and take what you bought)
      const sv = el && el.querySelector('svg'); if (!sv) return;
      const r0 = frame.getBoundingClientRect(), a = row.getBoundingClientRect(), z = sv.getBoundingClientRect();
      const c = document.createElement('i'); c.className = 'coin'; c.textContent = '●'; fx.appendChild(c);
      const A = {x: a.left - r0.left + 40, y: a.top - r0.top + a.height / 2}, Z = {x: z.left - r0.left + z.width * .87, y: z.top - r0.top + z.height * .55};
      tween(fast ? 40 : 420, t => { c.style.transform = `translate(${A.x + (Z.x - A.x) * t}px, ${A.y + (Z.y - A.y) * t - 50 * Math.sin(Math.PI * t)}px)`; }, ease.inOut).then(() => { c.remove(); AU.sfx('clink'); });
    };
    const draw = () => {
      if (!el) { el = document.createElement('div'); el.className = 'scale'; fx.appendChild(el); }
      el.dataset.side = side;
      const lab = k => esc((F().things[k] || {}).label || k);
      el.innerHTML = `<div class="bt">${esc(run.boxTitle(b, 'Taraazu'))}</div>
        <svg viewBox="-150 -40 300 150"><g transform="rotate(${tilt})"><rect x="-130" y="-6" width="260" height="10" rx="5" fill="#7a4a21"/>
          <g transform="translate(-110 0) rotate(${-tilt})"><path d="M-40 60 L40 60 L30 75 L-30 75Z" fill="#adb5bd"/><path d="M0 0 L-38 60 M0 0 L38 60" stroke="#868e96" stroke-width="2"/>
            <text y="54" text-anchor="middle" font-size="15" font-weight="900" fill="#15202b">${esc((b.have || ['?'])[0])}${b.makes ? ' → ' + esc(b.makes) : ''}</text></g>
          <g transform="translate(110 0) rotate(${-tilt})"><path d="M-40 60 L40 60 L30 75 L-30 75Z" fill="#adb5bd"/><path d="M0 0 L-38 60 M0 0 L38 60" stroke="#868e96" stroke-width="2"/>
            <text y="54" text-anchor="middle" font-size="15" font-weight="900" fill="#15202b">${Object.entries(n).filter(([, v]) => v).map(([k, v]) => `${v} ${lab(k)}`).join(' + ') || '—'}</text></g></g>
          <path d="M0 0 L-16 100 L16 100Z" fill="#495057"/></svg>
        <div class="rows">${(b.tray || []).map(k => `<div class="row1" data-k="${esc(k)}"><span class="ti">${run.v.thingSvg(k)}</span><span class="nm">${lab(k)}</span><button class="mn" type="button">−</button><b>${n[k]}</b><button class="pl" type="button">+</button></div>`).join('')}</div>
        <button class="btn mk" type="button">${esc(b.button || 'Taulo')}</button>`;
      el.querySelectorAll('.row1').forEach(r => {
        const k = r.dataset.k;
        r.querySelector('.pl').onclick = () => { if (!run.want) return; if (decoys[k]) { run.give({item: k, target: b.at}); return; } n[k]++; AU.sfx('coin'); coin(r); tilt = Math.max(-12, Math.min(12, (goal - total()) * -3)); draw(); };
        r.querySelector('.mn').onclick = () => { if (!run.want || !n[k]) return; n[k]--; AU.sfx('back'); tilt = Math.max(-12, Math.min(12, (goal - total()) * -3)); draw(); };
      });
      el.querySelector('.mk').onclick = () => run.give({make: true});
    };
    const spec = Object.assign({}, b, {mode: 'mech', wantExtra: {items: []}, demoTarget: b.at,
      show: async () => { run.panel(null); run.tray(null); await run.frameFor(b.cam, side, run.panelW()); draw(); run.mech = {kind: 'balance'}; },
      check: async ans => {
        if (ans.item) { const r = el.querySelector(`.row1[data-k="${CSS.escape(ans.item)}"]`)?.getBoundingClientRect(), r0 = frame.getBoundingClientRect(); if (r) hit(r.left - r0.left + 30, r.top - r0.top + r.height / 2, false); return {ok: false, line: decoys[ans.item]}; }
        const less = Object.keys(want).find(k => (n[k] || 0) < want[k]), more = Object.keys(want).find(k => (n[k] || 0) > want[k]);
        if (!less && !more) {
          await tween(fast ? 50 : 500, t => { tilt = tilt * (1 - t); el.querySelector('svg > g').setAttribute('transform', `rotate(${tilt})`); });
          tilt = 0; draw(); const r = el.getBoundingClientRect(), r0 = frame.getBoundingClientRect(); hit(r.left - r0.left + r.width / 2, r.top - r0.top + 70, true);
          const sp = document.createElement('div'); sp.className = 'stamp'; sp.textContent = b.makes ? `✅ Sauda pakka: ${b.makes}` : '✅ Sauda pakka!'; el.appendChild(sp); AU.sfx('stamp');
          // the deal in words, slowly (Navin, 15:19: "itni fast swap hote dikhate hai, samajh nahi aata hua kya")
          const paid = Object.entries(want).map(([k, v]) => `${v} ${(F().things[k] || {}).label || k}`).join(' + ');
          const deal = document.createElement('div'); deal.className = 'deal';
          deal.innerHTML = `<b>${esc((b.have || [''])[0])}</b> + <i>${esc(paid)}</i> → <b>${esc(b.makes || '✓')}</b>`; el.appendChild(deal);
          await wait(fast ? 60 : 2400);
          await wait(fast ? 50 : 300); cleanup(); return {ok: true};
        }
        tilt = less ? -12 : 12; draw();
        return {ok: false, line: less ? (missing[less] || b.hint) : (extra[more] || b.hint)};
      },
      demoRun: async () => { for (const k in n) n[k] = want[k] || 0; tilt = 0; draw(); await wait(fast ? 100 : 1600); for (const k in n) n[k] = 0; tilt = -12; draw(); },
      vary: () => draw()
    });
    const cleanup = () => { el?.remove(); el = null; run.mech = null; };
    return run.ask(spec).finally(cleanup);
  }

  /* ---- railway kaanta: set the point; the thing runs down the chosen track ---- */
  function railSwitch(run, b) {
    const pads = b.pads.map(p => Object.assign({}, p, {label: run.names ? p.label : ''}));
    const who = (((F().lines || {})[b.q]) || {}).who;
    const from = run.v.pt(b.from), token = b.token || ((F().thing_faces || {})[who] && (F().things || {})[(F().thing_faces || {})[who]] ? F().thing_faces[who] : null);
    // the thing rides a little buggy along the track, its wheels turning (Navin, 14 December 2026, 15:19: "railway track
    // mein molecule ... ek chhoti buggy mein jaati dikhe")
    const buggy = id => { const d = document.createElement('div'); d.className = 'buggy';
      d.innerHTML = `<div class="cargo">${id ? run.v.ghost(id) : ''}</div><svg viewBox="-60 -10 120 50"><rect x="-50" y="-6" width="100" height="26" rx="8" fill="#f08c00" stroke="#fffdf2" stroke-width="4"/><rect x="-40" y="-2" width="80" height="6" rx="3" fill="#ffd8a8"/><g class="wh"><circle cx="-30" cy="26" r="11" fill="#343a40" stroke="#fffdf2" stroke-width="3"/><path d="M-30 17 V35 M-39 26 H-21" stroke="#adb5bd" stroke-width="2.5"/></g><g class="wh"><circle cx="30" cy="26" r="11" fill="#343a40" stroke="#fffdf2" stroke-width="3"/><path d="M30 17 V35 M21 26 H39" stroke="#adb5bd" stroke-width="2.5"/></g></svg>`;
      fx.appendChild(d); return d; };
    // or a porter carries it on his back, walking the track (Navin, 17:36: "ya aadmi apni kamar par laadke"); by turns
    const porter = !!token && (F().things || {})[token] && railN++ % 2 === 0;
    const carrier = id => { const d = person('walk carry porter'), c = document.createElement('div'); c.className = 'pcargo'; c.innerHTML = run.v.ghost(id); d.prepend(c); return d; };
    const rails = () => { const rm = pads.map(p => run.v.path([from, [p.x, p.y]], 'rail')); return () => rm.forEach(f => f()); };
    let unrail = null;
    const ride = async (to, good) => {
      const a = run.v.px(from[0], from[1]), z = run.v.px(to.x, to.y);
      if (porter) {
        const d = carrier(token); AU.sfx('hop');
        await tween(fast ? 80 : 1900, t => feet(d, a.x + (z.x - a.x) * t, a.y + (z.y - a.y) * t + 14, z.x < a.x), ease.inOut);
        d.classList.remove('walk', 'carry'); hit(z.x, z.y, good);
        if (good) { d.querySelector('.pcargo')?.remove(); act(d, 'yes'); await wait(fast ? 60 : 900); }
        else { AU.sfx('thud'); act(d, 'no'); rise(z.x, z.y - 60, '❓ bhatak gaya'); await wait(fast ? 60 : 900); await tween(fast ? 40 : 400, t => { d.style.opacity = 1 - t; }); }
        d.remove(); return;
      }
      const d = buggy(token);
      AU.sfx('whistle');
      if (d) await tween(fast ? 80 : 1500, t => place(d, a.x + (z.x - a.x) * t, a.y + (z.y - a.y) * t, .75), ease.inOut);
      hit(z.x, z.y, good);
      if (d && !good) {   // the wrong track's end: the rider is lost there (what a wrong way does, not only a cross)
        AU.sfx('thud'); rise(z.x, z.y - 30, '❓ bhatak gaya');
        await tween(fast ? 60 : 700, t => { place(d, z.x + Math.sin(t * 18) * 8 * (1 - t), z.y + 10 * t, .7 * (1 - .5 * t)); d.style.opacity = 1 - t; });
      }
      d?.remove();
    };
    return run.ask(Object.assign({mode: 'pads', wantExtra: {kind: 'gate'}}, b, {
      show: async () => { run.panel(null); run.tray(null); await run.frameFor(b.cam, null, 0); unrail?.(); unrail = rails(); run.spots(pads); run.mech = {kind: 'switch'}; },
      check: async ans => {
        const p = pads.find(q => q.id === ans.gate), good = ans.gate === b.right;
        run.v.padMark(ans.gate, 'on'); await ride(p, good);
        if (good) return {ok: true};
        run.v.padMark(ans.gate, 'bad');
        return {ok: false, line: (b.wrong || {})[ans.gate] || null};
      },
      demoRun: async () => { const p = pads.find(q => q.id === b.right); run.v.padMark(b.right, 'ok'); await ride(p, true); run.v.padMark(b.right, null); },
      vary: () => run.spots(pads)
    })).finally(() => { unrail?.(); unrail = null; run.spots(null); run.mech = null; });
  }

  /* ---- conveyor: the things ride a belt; tap the right one and it is sent to the place ---- */
  function conveyor(run, b) {
    const right = b.right || [], [demoItem, demoTarget] = right[0] || [], to = demoTarget;
    let riders = [], raf = 0, last = 0, belt = null, guy = null, gy = 0;
    // the belt's hand stands on the belt (or under it, when it runs along the top): the tapped thing jumps into his hands
    // and he throws it to the place (Navin, 17:36: "conveyor belt ... ke liye use karenge")
    const gx = () => Math.max(40, frame.clientWidth * .18);   // left of the directive chip (bottom middle)
    const beltY = () => {   // along the bottom, or along the top when the bottom would hide more of what is on the screen: names, faces, beads, things (job kh5: the belt hid the air's CO₂)
      const H = frame.clientHeight, f = frame.getBoundingClientRect(), low = H - 54, high = 100;
      const els = [...document.querySelectorAll('#kLabels > g, #kBeads > g, #kItems > g, .cface')]
        .filter(e => +getComputedStyle(e.closest('#kLabels') || e).opacity > .05);
      const on = y => els.filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.bottom - f.top > y - 30 && r.top - f.top < y + 30 && r.right > f.left && r.left < f.right; }).length;
      return on(high) < on(low) ? high : low;
    };
    const lay = () => {
      riders.forEach(r => r.d.remove()); belt?.remove();
      const W = frame.clientWidth, y = beltY(), list = shuffle(b.tray || [demoItem]);
      belt = document.createElement('div'); belt.className = 'belt'; belt.style.top = (y - 26) + 'px'; fx.appendChild(belt);
      guy = guy || person(); gy = y > frame.clientHeight / 2 ? y - 22 : y + 104; feet(guy, gx(), gy); guy.classList.toggle('under', gy > y);
      const gap = W / Math.max(3, list.length);
      riders = list.map((k, i) => {
        const d = thingDiv(run, k, 'float rider'); d.dataset.item = k;
        const r = {k, d, x: gap * (i + .5), y};
        d.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); if (run.want) send(r); });
        return r;
      });
      const step = now => {
        const dt = Math.min(.05, (now - (last || now)) / 1000); last = now;
        belt.style.backgroundPositionX = (fast ? 0 : (now / 25) % 40) + 'px';
        for (const r of riders) { if (!fast && !r.busy) { r.x += 34 * dt; if (r.x > W + 30) r.x = -30; } if (!r.busy) place(r.d, r.x, r.y, .95); }
        raf = requestAnimationFrame(step);
      };
      cancelAnimationFrame(raf); raf = requestAnimationFrame(step);
    };
    const send = async r => {
      r.busy = true; const z = run.tgtPx(to); AU.sfx('catch');
      if (guy) {
        const hp = {x: gx(), y: gy - 78}; guy.classList.add('reach'); guy.classList.toggle('flip', z.x < hp.x);
        await flyArc(r.d, {x: r.x, y: r.y}, hp, 30, 300); guy.classList.remove('reach'); act(guy, 'throw', 450); AU.sfx('whoosh');
        await flyArc(r.d, hp, z, 90, 520);
      } else { AU.sfx('whoosh'); await flyArc(r.d, {x: r.x, y: r.y}, z, 90, 520); }
      act(guy, right.some(([i, t]) => (i === '*' || i === r.k) && t === to) ? 'yes' : 'no');
      hit(z.x, z.y, right.some(([i, t]) => (i === '*' || i === r.k) && t === to));
      r.d.style.opacity = 0; run.give({item: r.k, target: to});
    };
    const spec = Object.assign({mode: 'mech', wantExtra: {items: []}}, b, {demoItem, demoTarget,
      show: async () => { run.panel(null); run.tray(null); await run.frameFor(b.cam, null, 0); lay(); run.mech = {kind: 'conveyor'}; },
      check: async ans => {
        if (right.some(([i, t]) => (i === '*' || i === ans.item) && t === ans.target)) { cleanup(); run.bubble(null); return {ok: true}; }
        return {ok: false, line: run.wrongLine(b.wrong, ans.item, ans.target), act: async () => { AU.sfx('thud'); await run.v.act('reject', {item: ans.item, to: ans.target}); lay(); }};
      },
      demoRun: async () => { const r = riders.find(x => x.k === demoItem); if (r) { r.d.classList.add('glowing'); await wait(fast ? 50 : 1200); r.d.classList.remove('glowing'); } },
      vary: () => lay()
    });
    const cleanup = () => { cancelAnimationFrame(raf); riders.forEach(r => r.d.remove()); riders = []; belt?.remove(); belt = null; guy?.remove(); guy = null; run.v.glow([], []); run.mech = null; };
    return run.ask(spec).finally(cleanup);
  }

  return {sling, launcher, catch: catcher, balance, switch: railSwitch, conveyor};
};
