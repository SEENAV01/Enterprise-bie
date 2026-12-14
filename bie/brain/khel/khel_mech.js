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
    let ammo = b.tray ? null : (b.items && b.items[0]) || demoItem, pouch = null, bands = null, aimLine = null, st = null;
    // where the sling stands along the bottom: by the tray, in the middle, or across. A pull under 18 px is no shot, so a
    // right target close beside the sling could not be hit (job kh5: RuBisCO above the sling, the play-tester stuck);
    // it stands where every right target needs a real pull (MIND away), else where they are farthest.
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
      const s = fxSvg(), l = L(), q = p || l;
      run.mechRect = [l.x - 70, l.y - 70, l.x + 70, H()];
      s.innerHTML = `<g class="slingY"><path d="M${l.x} ${l.y + 80} L${l.x} ${l.y + 30} M${l.x} ${l.y + 30} L${l.x - 30} ${l.y - 18} M${l.x} ${l.y + 30} L${l.x + 30} ${l.y - 18}" stroke="#7a4a21" stroke-width="13" stroke-linecap="round" fill="none"/>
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
        stand();
        ld = loader(run, b, side, L, load);
        drawSling(null); if (ammo) load(ammo); else run.mech = {kind: 'sling', launch: L(), K: K(), loaded: null};
        st = {down: e => {
          if (!run.want || !ammo || !pouch) return;
          const r0 = frame.getBoundingClientRect(), p = {x: e.clientX - r0.left, y: e.clientY - r0.top}, l = L();
          if (Math.hypot(p.x - l.x, p.y - l.y) > 80) return;
          e.preventDefault(); e.stopPropagation();
          const mv = ev => {
            let q = {x: ev.clientX - r0.left, y: ev.clientY - r0.top}, dx = q.x - l.x, dy = q.y - l.y, m = Math.hypot(dx, dy);
            if (m > MAXP) { dx *= MAXP / m; dy *= MAXP / m; } q = {x: l.x + dx, y: l.y + dy};
            drawSling(q);
            const land = {x: l.x - dx * K(), y: l.y - dy * K()}, tg = nearestTarget(run, land); run.v.hover(tg ? tg.id : null);
            st.q = q;
          };
          const up = async () => {
            window.removeEventListener('pointermove', mv); window.removeEventListener('pointerup', up); run.v.hover(null);
            const q = st.q; st.q = null;
            if (!q || Math.hypot(q.x - l.x, q.y - l.y) < 18) { drawSling(null); return; }
            const land = {x: l.x - (q.x - l.x) * K(), y: l.y - (q.y - l.y) * K()};
            const flier = pouch; pouch = null; drawSling(null); AU.sfx('whoosh');
            await flyArc(flier, q, land, Math.hypot(land.x - q.x, land.y - q.y) * .22, 650);
            const tg = nearestTarget(run, land);
            if (!tg) { hit(land.x, land.y, false); flier.remove(); load(ammo); return; }      // missed everything: try again
            flier.remove(); hit(tg.x, tg.y, right.some(([i, t]) => (i === '*' || i === ammo) && t === tg.id));
            run.give({item: ammo, target: tg.id});
          };
          window.addEventListener('pointermove', mv); window.addEventListener('pointerup', up);
        }};
        frame.addEventListener('pointerdown', st.down, true);
      },
      check: async ans => {
        if (right.some(([i, t]) => (i === '*' || i === ans.item) && t === ans.target)) { cleanup(); run.bubble(null); return {ok: true}; }
        const line = run.wrongLine(b.wrong, ans.item, ans.target);
        return {ok: false, line, act: async () => { await run.v.act('reject', {item: ans.item, to: ans.target}); if (b.tray) { ammo = null; drawSling(null); } else load(ammo); }};
      },
      demoRun: async () => {
        if (!demoItem) return;
        if (ammo !== demoItem) load(demoItem);
        const l = L(), tp = run.tgtPx(demoTarget), q = {x: l.x - (tp.x - l.x) / K(), y: l.y - (tp.y - l.y) / K()};
        run.v.glow([], [demoTarget]); drawSling(q); await wait(fast ? 100 : 1300); drawSling(null); run.v.glow([], []);
      },
      vary: () => { if (ld && ld.list) ld.draw(); }
    });
    const cleanup = () => { if (st) frame.removeEventListener('pointerdown', st.down, true); st = null; pouch?.remove(); pouch = null; clearSvg(); run.tray(null); run.mech = null; run.mechRect = null; };
    return run.ask(spec).finally(cleanup);
  }

  /* ---- launcher: load the chamber, aim, fire ---- */
  function launcher(run, b) {
    const right = b.right || [], [demoItem, demoTarget] = right[0] || [];
    const side = run.sideFor(b.focus, b.cam), W = () => frame.clientWidth, H = () => frame.clientHeight;
    let ammo = b.tray ? null : (b.items && b.items[0]) || demoItem, shell = null, ang = -60, st = null, ld = null;
    const B = () => ({x: side === 'right' ? W() - run.trayW() - 80 : run.trayW() + 80, y: H() - 46});
    const draw = (aim) => {
      const s = fxSvg(), o = B();
      run.mechRect = [o.x - 60, o.y - 100, o.x + 110, H()];
      if (aim) ang = Math.atan2(aim.y - o.y, aim.x - o.x) * 180 / Math.PI;
      s.innerHTML = `${aim ? `<line x1="${o.x}" y1="${o.y}" x2="${aim.x}" y2="${aim.y}" stroke="#ff6b6b" stroke-width="3" stroke-dasharray="10 8" opacity=".85"/><circle cx="${aim.x}" cy="${aim.y}" r="14" fill="none" stroke="#ff6b6b" stroke-width="3"/>` : ''}
        <g transform="translate(${o.x} ${o.y})"><rect x="-44" y="10" width="88" height="26" rx="10" fill="#495057"/>
        <g transform="rotate(${ang})"><rect x="0" y="-15" width="86" height="30" rx="12" fill="#343a40" stroke="#fffdf2" stroke-width="3"/><rect x="70" y="-19" width="20" height="38" rx="6" fill="#f08c00"/></g>
        <circle r="30" fill="${ammo ? '#2f9e44' : '#868e96'}" stroke="#fffdf2" stroke-width="4"/></g>`;
      if (shell) place(shell, o.x, o.y, .5);
    };
    const load = id => { ammo = id; shell?.remove(); shell = thingDiv(run, id, 'pouch'); AU.sfx('pump'); draw(null); run.mech = {kind: 'launcher', base: B(), loaded: ammo}; };
    const fire = async aim => {
      const o = B(), flier = shell; shell = null; draw(aim); AU.sfx('zap');
      await tween(fast ? 60 : 420, t => place(flier, o.x + (aim.x - o.x) * t, o.y + (aim.y - o.y) * t, .5 + .5 * t), ease.in || ease.out);
      draw(null);
      const tg = nearestTarget(run, aim);
      flier.remove();
      if (!tg) { hit(aim.x, aim.y, false); load(ammo); return; }
      hit(tg.x, tg.y, right.some(([i, t]) => (i === '*' || i === ammo) && t === tg.id));
      run.give({item: ammo, target: tg.id});
    };
    const spec = Object.assign({mode: 'mech', wantExtra: {items: []}}, b, {demoItem, demoTarget,
      show: async () => {
        run.panel(null);
        await run.frameFor(b.cam, b.tray ? side : null, b.tray ? run.trayW() : 0);
        ld = loader(run, b, side, B, load);
        draw(null); if (ammo) load(ammo); else run.mech = {kind: 'launcher', base: B(), loaded: null};
        st = {down: e => {
          if (!run.want || !ammo || !shell) return;
          if (e.target.closest('.tray, .panel, .hb, button, .card')) return;
          e.preventDefault(); e.stopPropagation();
          const r0 = frame.getBoundingClientRect(), at = ev => ({x: ev.clientX - r0.left, y: ev.clientY - r0.top});
          let aim = at(e); draw(aim);
          const mv = ev => { aim = at(ev); draw(aim); const tg = nearestTarget(run, aim); run.v.hover(tg ? tg.id : null); };
          const up = () => { window.removeEventListener('pointermove', mv); window.removeEventListener('pointerup', up); run.v.hover(null); fire(aim); };
          window.addEventListener('pointermove', mv); window.addEventListener('pointerup', up);
        }};
        frame.addEventListener('pointerdown', st.down, true);
      },
      check: async ans => {
        if (right.some(([i, t]) => (i === '*' || i === ans.item) && t === ans.target)) { cleanup(); run.bubble(null); return {ok: true}; }
        return {ok: false, line: run.wrongLine(b.wrong, ans.item, ans.target), act: async () => { await run.v.act('reject', {item: ans.item, to: ans.target}); if (b.tray) { ammo = null; draw(null); } else load(ammo); }};
      },
      demoRun: async () => { if (!demoItem) return; if (ammo !== demoItem) load(demoItem); run.v.glow([], [demoTarget]); draw(run.tgtPx(demoTarget)); await wait(fast ? 100 : 1400); draw(null); run.v.glow([], []); },
      vary: () => { if (ld && ld.list) ld.draw(); }
    });
    const cleanup = () => { if (st) frame.removeEventListener('pointerdown', st.down, true); st = null; shell?.remove(); shell = null; clearSvg(); run.tray(null); run.mech = null; run.mechRect = null; };
    return run.ask(spec).finally(cleanup);
  }

  /* ---- pakdo: the things float past; catch the ones the basket needs ---- */
  function catcher(run, b) {
    const side = run.sideFor(b.at, b.cam), have = new Set(), need = b.need || [], decoys = b.decoys || {}, missing = b.missing || {};
    let floats = [], raf = 0, last = 0;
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
        const f = {k, d, x: x0 + (x1 - x0) * ((i * .37 + .1) % 1), y: top + lane * (i + .5), vx: (i % 2 ? -1 : 1) * (26 + 10 * (i % 3)), ph: i * 1.7, x0, x1};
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
      show: async () => { run.panel(null); await run.frameFor(b.cam, side, run.trayW()); box(); spawn(); run.mech = {kind: 'catch'}; },
      check: async ans => {
        if (ans.make) {
          const miss = need.find(k => !have.has(k));
          if (!miss) { cleanup(); run.bubble(null); return {ok: true}; }
          return {ok: false, line: missing[miss] || b.hint};
        }
        const f = ans.float, p = f ? {x: f.x, y: f.y} : run.tgtPx(b.at);
        if (decoys[ans.item]) { hit(p.x, p.y, false); return {ok: false, line: decoys[ans.item]}; }
        if (f) { floats = floats.filter(x => x !== f); const bx = fx.querySelector('.basket').getBoundingClientRect(), r0 = frame.getBoundingClientRect();
          await flyArc(f.d, p, {x: bx.left - r0.left + bx.width / 2, y: bx.top - r0.top + 30}, 60, 450); f.d.remove(); }
        have.add(ans.item); hit(p.x, p.y, true); box();
        return {soft: true};
      },
      demoRun: async () => { for (const k of need) if (!have.has(k)) { const f = floats.find(x => x.k === k); if (f) { f.d.classList.add('glowing'); await wait(fast ? 50 : 900); f.d.classList.remove('glowing'); } } },
      vary: () => spawn()
    });
    const cleanup = () => { cancelAnimationFrame(raf); floats.forEach(f => f.d.remove()); floats = []; fx.querySelector('.basket')?.remove(); run.mech = null; };
    return run.ask(spec).finally(cleanup);
  }

  /* ---- taraazu: put the right number of each thing on the pan until the scale balances ---- */
  function balance(run, b) {
    const side = run.sideFor(b.at, b.cam), want = b.need_n || {}, decoys = b.decoys || {}, missing = b.missing || {}, extra = b.extra || {};
    const n = Object.fromEntries((b.tray || []).map(k => [k, 0]));
    let tilt = -12, el = null;
    const total = () => Object.values(n).reduce((a, x) => a + x, 0), goal = Object.values(want).reduce((a, x) => a + x, 0);
    const draw = () => {
      if (!el) { el = document.createElement('div'); el.className = 'scale'; fx.appendChild(el); }
      el.dataset.side = side;
      const lab = k => esc((F().things[k] || {}).label || k);
      el.innerHTML = `<div class="bt">${esc(run.boxTitle(b, 'Taraazu'))}</div>
        <svg viewBox="-150 -40 300 150"><g transform="rotate(${tilt})"><rect x="-130" y="-6" width="260" height="10" rx="5" fill="#7a4a21"/>
          <g transform="translate(-110 0) rotate(${-tilt})"><path d="M-40 60 L40 60 L30 75 L-30 75Z" fill="#adb5bd"/><path d="M0 0 L-38 60 M0 0 L38 60" stroke="#868e96" stroke-width="2"/>
            <text y="54" text-anchor="middle" font-size="15" font-weight="900" fill="#15202b">${esc((b.have || ['?'])[0])}</text></g>
          <g transform="translate(110 0) rotate(${-tilt})"><path d="M-40 60 L40 60 L30 75 L-30 75Z" fill="#adb5bd"/><path d="M0 0 L-38 60 M0 0 L38 60" stroke="#868e96" stroke-width="2"/>
            <text y="54" text-anchor="middle" font-size="15" font-weight="900" fill="#15202b">${Object.entries(n).filter(([, v]) => v).map(([k, v]) => `${v} ${lab(k)}`).join(' + ') || '—'}</text></g></g>
          <path d="M0 0 L-16 100 L16 100Z" fill="#495057"/></svg>
        <div class="rows">${(b.tray || []).map(k => `<div class="row1" data-k="${esc(k)}"><span class="ti">${run.v.thingSvg(k)}</span><span class="nm">${lab(k)}</span><button class="mn" type="button">−</button><b>${n[k]}</b><button class="pl" type="button">+</button></div>`).join('')}</div>
        <button class="btn mk" type="button">${esc(b.button || 'Taulo')}</button>`;
      el.querySelectorAll('.row1').forEach(r => {
        const k = r.dataset.k;
        r.querySelector('.pl').onclick = () => { if (!run.want) return; if (decoys[k]) { run.give({item: k, target: b.at}); return; } n[k]++; AU.sfx('pop'); tilt = Math.max(-12, Math.min(12, (goal - total()) * -3)); draw(); };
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
          await wait(fast ? 50 : 500); cleanup(); return {ok: true};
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
    const from = run.v.pt(b.from), token = b.token || null;
    const rails = () => { const rm = pads.map(p => run.v.path([from, [p.x, p.y]], 'rail')); return () => rm.forEach(f => f()); };
    let unrail = null;
    const ride = async (to, good) => {
      const a = run.v.px(from[0], from[1]), z = run.v.px(to.x, to.y);
      const d = token ? thingDiv(run, token, 'rider') : null;
      AU.sfx('whoosh');
      if (d) await tween(fast ? 80 : 900, t => place(d, a.x + (z.x - a.x) * t, a.y + (z.y - a.y) * t, .7), ease.inOut);
      hit(z.x, z.y, good); d?.remove();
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
    let riders = [], raf = 0, last = 0, belt = null;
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
        for (const r of riders) { if (!fast && !r.busy) { r.x += 34 * dt; if (r.x > W + 30) r.x = -30; } if (!r.busy) place(r.d, r.x, r.y, .62); }
        raf = requestAnimationFrame(step);
      };
      cancelAnimationFrame(raf); raf = requestAnimationFrame(step);
    };
    const send = async r => {
      r.busy = true; const z = run.tgtPx(to); AU.sfx('whoosh');
      await flyArc(r.d, {x: r.x, y: r.y}, z, 90, 520);
      hit(z.x, z.y, right.some(([i, t]) => (i === '*' || i === r.k) && t === to));
      r.d.style.opacity = 0; run.give({item: r.k, target: to});
    };
    const spec = Object.assign({mode: 'mech', wantExtra: {items: []}}, b, {demoItem, demoTarget,
      show: async () => { run.panel(null); run.tray(null); await run.frameFor(b.cam, null, 0); lay(); run.v.glow([], [to]); run.mech = {kind: 'conveyor'}; },
      check: async ans => {
        if (right.some(([i, t]) => (i === '*' || i === ans.item) && t === ans.target)) { cleanup(); run.bubble(null); return {ok: true}; }
        return {ok: false, line: run.wrongLine(b.wrong, ans.item, ans.target), act: async () => { await run.v.act('reject', {item: ans.item, to: ans.target}); lay(); }};
      },
      demoRun: async () => { const r = riders.find(x => x.k === demoItem); if (r) { r.d.classList.add('glowing'); await wait(fast ? 50 : 1200); r.d.classList.remove('glowing'); } },
      vary: () => lay()
    });
    const cleanup = () => { cancelAnimationFrame(raf); riders.forEach(r => r.d.remove()); riders = []; belt?.remove(); belt = null; run.v.glow([], []); run.mech = null; };
    return run.ask(spec).finally(cleanup);
  }

  return {sling, launcher, catch: catcher, balance, switch: railSwitch, conveyor};
};
