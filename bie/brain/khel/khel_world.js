/* BIE khel world: the section's film picture as a stage. Places take drops; characters have faces; regions hold counted
   beads (H⁺); a few general moves (wake, hop, bring, split, carry, join, flow, leak, seal, light) are all the world can
   do, and the game form says which, where and with what. Round 3 mirrors the stage; text stays readable.
   Map units: the picture is 1600 x 900 (a film map's percent x 16, y 9). */
window.KhelWorld = function (root, api, D, ART) {
  const {tween, ease, wait} = api;
  const NS = 'http://www.w3.org/2000/svg';
  const P = D.places, CAM = Object.assign({all: [0, 0, 1600, 900]}, D.cams || {}), REG = D.regions || {}, FACES = D.faces || {}, PARTS = D.parts || {};
  const PAIR = D.pair || null;
  let vb = CAM.all.slice(), camName = 'all', ins = {l: 0, r: 0}, raf = 0, alive = true, uid = 0;
  let svg, fixed, L = {};
  const st = {open: {}, at: PAIR ? PAIR.start : null, vis: !!PAIR, mood: 'sleep', items: {}, beads: {}, labelsOn: false, mir: false, faces: {}, parts: {}, badges: [], marks: {}};
  for (const r in REG) st.beads[r] = [];
  const el = (tag, attrs = {}, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; };
  const W = () => root.clientWidth, H = () => root.clientHeight;
  const mx = x => st.mir ? 1600 - x : x;
  const toPx = (x, y) => [(mx(x) - vb[0]) * W() / vb[2], (y - vb[1]) * H() / vb[3]];
  const camBox = n => { const b = CAM[n] || CAM.all; return st.mir ? [1600 - b[0] - b[2], b[1], b[2], b[3]] : b; };
  const pt = p => Array.isArray(p) ? p : P[p] ? [P[p].x, P[p].y] : REG[p] ? REG[p].at : PAIR && PAIR.spots[p] ? PAIR.spots[p] : [800, 450];
  const spot = p => !Array.isArray(p) && PAIR && PAIR.spots[p] ? PAIR.spots[p] : pt(p);   // the pair sits on its own spots
  // a region can lie on both sides (the stroma above and below the sac): the side nearest a point
  const side = (r, near) => { const R = REG[r]; if (!R) return near; const pts = R.points || [R.at]; return pts.reduce((a, b) => Math.hypot(b[0] - near[0], b[1] - near[1]) < Math.hypot(a[0] - near[0], a[1] - near[1]) ? b : a); };
  const fitCam = (b, I = ins) => {
    const Wv = Math.max(80, W() - I.l - I.r), a = Wv / H(); let [x, y, w, h] = b, nw, nh;
    if (a >= w / h) { nh = h; nw = h * a; } else { nw = w; nh = w / a; }
    if (nw > 1600) { nw = 1600; nh = 1600 / a; }
    if (nh > 900) { nh = 900; nw = 900 * a; }
    let nx = x + w / 2 - nw / 2, ny = y + h / 2 - nh / 2;
    nx = nw >= 1600 ? (1600 - nw) / 2 : Math.max(0, Math.min(1600 - nw, nx));
    ny = nh >= 900 ? (900 - nh) / 2 : Math.max(0, Math.min(900 - nh, ny));
    const k = nw / Wv;
    return [nx - I.l * k, ny, W() * k, nh];
  };
  const pocket = () => { const s = Math.max(64, H() * .2), top = (document.getElementById('hud')?.offsetHeight || 40) + 6; return {x: 8, y: top, s, cx: 8 + s / 2, cy: top + s / 2}; };
  const sc = () => W() / vb[2];
  const arc = (a, b, h, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - h * 4 * t * (1 - t)];
  const setXY = (g, x, y, s = 1) => g.setAttribute('transform', `translate(${x} ${y})${s !== 1 ? ` scale(${s})` : ''}`);

  /* ---------- faces ---------- */
  function makeFace(who, parent, x, y, s) {
    const g = el('g', {class: 'cface', 'data-who': who}, parent); setXY(g, x, y, s);
    g.innerHTML = `<g class="fe"></g><g class="fm"></g><g class="fx"></g>`;
    st.faces[who] = {g, x, y, s, state: '', talk: false, blink: 2 + Math.random() * 3};
    setFace(who, 'sleep');
  }
  function setFace(who, state) {
    const f = st.faces[who]; if (!f) return;
    if (f.talk && state !== 'talk') state = 'talk';
    if (f.state === state) return; f.state = state;
    const d = ART.FACE[state];
    f.g.querySelector('.fe').innerHTML = d.e; f.g.querySelector('.fm').innerHTML = d.m; f.g.querySelector('.fx').innerHTML = d.x || '';
  }

  /* ---------- build ---------- */
  async function init() {
    const partLayers = Object.entries(PARTS).map(([id, p]) => {
      if (p.kind === 'carrier') return `<g data-plate="${id}" opacity="0"><image href="${p.plate.src}" x="${p.plate.x}" y="${p.plate.y}" width="${p.plate.w}" height="${p.plate.h}"/></g>`;
      if (p.kind === 'turn') return `<g data-turn="${id}"><image data-plate="${id}" href="${p.plate.src}" x="${p.plate.x}" y="${p.plate.y}" width="${p.plate.w}" height="${p.plate.h}" opacity="0"/><clipPath id="kc-${id}"><rect x="${p.strip.x}" y="${p.strip.y}" width="${p.strip.w}" height="${p.strip.h}"/></clipPath><image data-strip="${id}" href="${p.strip.src}" x="${p.strip.x}" y="${p.strip.y}" width="${p.strip.w * p.strip.n}" height="${p.strip.h}" clip-path="url(#kc-${id})" opacity="0"/></g>`;
      return '';
    }).join('');
    const carriers = Object.entries(PARTS).filter(([, p]) => p.kind === 'carrier').map(([id, p]) => `<g data-carrier="${id}"><image href="${p.src}" x="${-p.w / 2}" y="${-p.h / 2}" width="${p.w}" height="${p.h}"/></g>`).join('');
    root.innerHTML = `<svg class="fw" viewBox="${vb.join(' ')}" preserveAspectRatio="xMidYMid slice">${ART.defs}
      <g id="kAll">
      <rect x="-2400" y="-1400" width="6400" height="3700" fill="${D.paper || '#e6d8bc'}"/>
      <image href="${D.picture}" x="0" y="0" width="1600" height="900"/>
      <g id="kMarks"></g>${partLayers}
      <g id="kPath"></g><g id="kBeads"></g><g id="kCarriers">${carriers}</g>
      <g id="kFaces"></g><g id="kItems"></g><g id="kFx"></g><g id="kPads"></g>
      <g id="kLabels" opacity="0">${Object.entries(P).filter(([, p]) => p.label && p.name).map(([k, p]) => `<g data-l="${k}">${ART.chip(p.name, p.label[0], p.label[1])}</g>`).join('')}${Object.entries(REG).filter(([, r]) => r.label && r.name).map(([k, r]) => `<g data-l="${k}">${ART.chip(r.name, r.label[0], r.label[1])}</g>`).join('')}</g>
      <g id="kRings"></g><g id="kPair">${PAIR ? ART.pair('sleep', PAIR.mark) : ''}</g>
      </g>
    </svg>
    <svg class="ff" viewBox="0 0 800 450" style="pointer-events:none"><rect id="kPocket" rx="16" fill="#14241f" fill-opacity=".34" stroke="#fff8e7" stroke-opacity=".55" stroke-width="2"/><g id="kBeamG"></g><g id="kSunG">${D.light ? ART.sun() : ''}</g></svg>`;
    svg = root.querySelector('.fw'); fixed = root.querySelector('.ff');
    ['kAll', 'kMarks', 'kPath', 'kBeads', 'kCarriers', 'kFaces', 'kItems', 'kFx', 'kPads', 'kLabels', 'kRings', 'kPair', 'kBeamG', 'kSunG', 'kPocket'].forEach(id => L[id] = root.querySelector('#' + id));
    if (!D.light) L.kPocket.style.display = 'none';
    for (const [id, p] of Object.entries(PARTS)) if (p.kind === 'carrier') { const g = L.kCarriers.querySelector(`[data-carrier="${id}"]`); st.parts[id] = {g, x: p.home[0], y: p.home[1], riders: []}; setXY(g, p.home[0], p.home[1]); if (p.face) makeFace(p.who || id, g, ...p.face); }
    for (const who in FACES) makeFace(who, L.kFaces, ...FACES[who]);
    if (PAIR) placePair(PAIR.start);
    layoutFixed();
    await Promise.all([D.picture, ...Object.values(PARTS).flatMap(p => [p.src, p.plate && p.plate.src, p.strip && p.strip.src])].filter(Boolean).map(u => new Promise(res => { const im = new Image(); im.onload = res; im.onerror = res; im.src = u; })));
    loop();
  }
  function layoutFixed() {
    fixed.setAttribute('viewBox', `0 0 ${W()} ${H()}`);
    vb = fitCam(camBox(camName)); svg.setAttribute('viewBox', vb.join(' '));
    const k = pocket();
    L.kPocket.setAttribute('x', k.x); L.kPocket.setAttribute('y', k.y); L.kPocket.setAttribute('width', k.s); L.kPocket.setAttribute('height', k.s);
    L.kSunG.setAttribute('transform', `translate(${k.cx} ${k.cy}) scale(${k.s / 190})`);
    fitLabels(); fitItems();
  }
  const underPocket = (x, y) => { if (!D.light) return false; const k = pocket(); return x < k.x + k.s + 22 && y < k.y + k.s + 22; };
  function fitItems() {
    for (const r in st.beads) for (const b of st.beads[r]) { const [x, y] = toPx(b.x, b.y); b.g.style.visibility = underPocket(x, y) ? 'hidden' : ''; }
    for (const k in st.items) { const it = st.items[k]; const [x, y] = toPx(it.x, it.y); it.g.style.visibility = underPocket(x, y) ? 'hidden' : ''; }
  }
  // a name chip shows only where it is fully seen: not under the top bar, the sun's pocket, a side panel or the edge
  function fitLabels() {
    if (!L.kLabels) return;
    const fr = root.getBoundingClientRect(), hud = (document.getElementById('hud')?.offsetHeight || 40), k = pocket();
    L.kLabels.querySelectorAll('[data-l]').forEach(g => {
      g.style.display = '';
      const r = g.getBoundingClientRect(), x0 = r.left - fr.left, y0 = r.top - fr.top, x1 = x0 + r.width, y1 = y0 + r.height;
      const off = x0 < 2 + ins.l || y0 < hud + 2 || x1 > fr.width - 2 - ins.r || y1 > fr.height - 2 || (D.light && x0 < k.x + k.s + 4 && y0 < k.y + k.s + 4);
      g.style.display = off ? 'none' : '';
    });
  }
  function addBead(region, x, y, what) {
    const kind = what || (REG[region] || {}).bead, g = el('g', {}, L.kBeads); g.innerHTML = kind && kind !== 'H+' ? ART.molecule(kind, .82) : ART.bead();
    const b = {g, x, y, id: ++uid, ph: Math.random() * 6}; setXY(g, x, y); st.beads[region].push(b); if (svg) setTimeout(fitItems, 900); return b;
  }
  function slots(region) { return (REG[region] || {}).slots || [[800, 450]]; }
  function layout(region, ms = 600) {
    const S = slots(region);
    return Promise.all(st.beads[region].map((b, i) => { const [tx, ty] = S[i % S.length], x0 = b.x, y0 = b.y; b.busy = true; return tween(ms, t => { b.x = x0 + (tx - x0) * t; b.y = y0 + (ty - y0) * t; setXY(b.g, b.x, b.y); }).then(() => { b.busy = false; }); }));
  }
  function takeBeads(region, n, near) {
    const list = st.beads[region] || [];
    const idx = list.map((b, i) => [near ? Math.hypot(b.x - near[0], b.y - near[1]) : i, i]).sort((a, b) => a[0] - b[0]).slice(0, n).map(a => a[1]).sort((a, b) => b - a);
    return idx.map(i => list.splice(i, 1)[0]);
  }
  function addThing(k, x, y) {
    if (st.items[k]) st.items[k].g.remove();
    const g = el('g', {'data-item': k}, L.kItems); g.innerHTML = ART.thing((D.things || {})[k]);
    st.items[k] = {g, x, y, ph: Math.random() * 6}; setXY(g, x, y);
    const who = Object.keys(D.thingFaces || {}).find(w => D.thingFaces[w] === k);
    if (who) makeFace(who, g, 0, -2, .62);
    return st.items[k];
  }
  function dropThing(k) { const it = st.items[k]; if (!it) return; it.g.remove(); delete st.items[k]; const who = Object.keys(D.thingFaces || {}).find(w => D.thingFaces[w] === k); if (who) delete st.faces[who]; }
  function placePair(at) { if (!PAIR) return; st.at = at; const [x, y] = spot(at); st.px = x; st.py = y; setXY(L.kPair, x, y); }
  function movePair(path, ms, h = 60) {
    const pts = path.map(spot);
    let a = [st.px, st.py];
    return pts.reduce((pr, b) => pr.then(() => { const a0 = a; a = b; return tween(ms, t => { const [x, y] = arc(a0, b, h, t); st.px = x; st.py = y; setXY(L.kPair, x, y); }, ease.inOut); }), Promise.resolve());
  }
  function moveTo(g, obj, to, ms = 600, h = 40) {
    const a = [obj.x, obj.y];
    return tween(ms, t => { const [x, y] = arc(a, to, h, t); obj.x = x; obj.y = y; setXY(g, x, y); });
  }
  function fade(g, to, ms = 300) { const a = +(g.getAttribute('opacity') ?? 1); return tween(ms, t => g.setAttribute('opacity', a + (to - a) * t)); }
  function burst(x, y, color = '#ffe066', n = 10, r = 70) {
    const g = el('g', {}, L.kFx);
    const parts = Array.from({length: n}, (_, i) => ({c: el('circle', {r: 5 + Math.random() * 4, fill: color}, g), a: i / n * Math.PI * 2 + Math.random() * .4, s: .8 + Math.random() * .6}));
    tween(650, t => parts.forEach(p => { p.c.setAttribute('cx', x + Math.cos(p.a) * r * p.s * t); p.c.setAttribute('cy', y + Math.sin(p.a) * r * p.s * t); p.c.setAttribute('opacity', 1 - t); }), ease.out).then(() => g.remove());
  }
  function flash(x, y, r = 120) {
    const c = el('circle', {cx: x, cy: y, r: 10, fill: 'url(#kgGlow)'}, L.kFx);
    return tween(520, t => { c.setAttribute('r', 10 + r * t); c.setAttribute('opacity', 1 - t); }, ease.out).then(() => c.remove());
  }
  async function beam(to) {
    const k = pocket(), sx = k.cx, sy = k.cy;
    const [tx, ty] = toPx(...to);
    const ang = Math.atan2(ty - sy, tx - sx), len = Math.hypot(tx - sx, ty - sy);
    if (!L.kBeamG.closest('svg').querySelector('#kfBeam')) L.kBeamG.closest('svg').insertAdjacentHTML('afterbegin', '<defs><linearGradient id="kfBeam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff3a8" stop-opacity=".95"/><stop offset="1" stop-color="#ffd43b" stop-opacity=".55"/></linearGradient></defs>');
    const g = el('g', {transform: `translate(${sx} ${sy}) rotate(${ang * 180 / Math.PI})`}, L.kBeamG);
    const p = el('path', {d: `M0 -10 L${len} -34 L${len} 34 L0 10Z`, fill: 'url(#kfBeam)', opacity: 0}, g);
    const core = el('path', {d: `M0 -3 L${len} -8 L${len} 8 L0 3Z`, fill: '#fffbe0', opacity: 0}, g);
    await tween(280, t => { p.setAttribute('opacity', t * .9); core.setAttribute('opacity', t); p.setAttribute('d', `M0 -10 L${len * t} -34 L${len * t} 34 L0 10Z`); core.setAttribute('d', `M0 -3 L${len * t} -8 L${len * t} 8 L0 3Z`); }, ease.out);
    flash(...to, 150);
    wait(500).then(() => tween(400, t => { p.setAttribute('opacity', .9 * (1 - t)); core.setAttribute('opacity', 1 - t); }).then(() => g.remove()));
  }
  async function riseMark(txt, x, y) {   // a small product leaves upward ([O]: one oxygen atom; two make O₂)
    const g = el('g', {}, L.kFx); g.innerHTML = ART.molecule('O', .8) + `<text y="42" text-anchor="middle" font-size="20" font-weight="900" fill="#c92a2a" font-family="Nunito" paint-order="stroke" stroke="#fff" stroke-width="5">${ART.esc(txt)}</text>`;
    await tween(1600, t => { setXY(g, x + Math.sin(t * 9) * 8, y - 120 * t); g.setAttribute('opacity', t < .75 ? 1 : (1 - t) * 4); }, ease.lin); g.remove();
  }
  function badge(txt, fill, x, y) { const g = el('g', {}, L.kFx); g.innerHTML = ART.pill(txt, fill); setXY(g, x, y, .1); st.badges.push(g); return g; }
  function mark(key, svgText) { if (st.marks[key]) st.marks[key].remove(); const g = el('g', {opacity: 0}, L.kMarks); g.innerHTML = svgText; st.marks[key] = g; return g; }
  function unmark(key) { const g = st.marks[key]; if (!g) return Promise.resolve(); delete st.marks[key]; return fade(g, 0, 500).then(() => g.remove()); }
  // a turning part (ATP synthase's head): the film's spin frames through a window one frame wide
  function turner(id) {
    const p = PARTS[id]; if (!p || p.kind !== 'turn') return {start() { }, frame() { }, stop() { return Promise.resolve(); }};
    const strip = svg.querySelector(`[data-strip="${id}"]`), plate = svg.querySelector(`[data-plate="${id}"]`);
    const frame = f => strip.setAttribute('x', p.strip.x - (f % p.strip.n) * p.strip.w);
    return {
      start() { strip.setAttribute('opacity', 1); plate.setAttribute('opacity', 1); },
      frame,
      stop() { return tween(300, t => strip.setAttribute('opacity', 1 - t)).then(() => { plate.setAttribute('opacity', 0); frame(0); }); }
    };
  }

  /* ---------- idle life ---------- */
  function loop() {
    const t0 = performance.now();
    const frame = now => {
      if (!alive) return;
      const t = (now - t0) / 1000;
      for (const r in st.beads) for (const b of st.beads[r]) if (!b.busy) setXY(b.g, b.x + Math.sin(t * 1.6 + b.ph) * 4, b.y + Math.cos(t * 1.3 + b.ph) * 4);
      for (const k in st.items) { const it = st.items[k]; if (!it.busy) setXY(it.g, it.x + Math.sin(t * 1.3 + it.ph) * 4, it.y + Math.cos(t * 1.1 + it.ph) * 5); }
      const rays = L.kSunG.querySelector('.rays'); if (rays) rays.setAttribute('transform', `rotate(${t * 12})`);
      if (PAIR && !st.moving) setXY(L.kPair, st.px, st.py + (st.mood === 'sleep' ? Math.sin(t * 2) * 2 : Math.sin(t * 3) * 3), st.mood === 'sleep' ? 1 + Math.sin(t * 2) * .025 : 1);
      L.kPair.querySelectorAll('.zz').forEach(z => z.setAttribute('transform', `translate(${Math.sin(t * 2) * 3} ${-((t * 8) % 10)})`));
      for (const who in st.faces) {
        const f = st.faces[who];
        if (f.talk) { const m = f.g.querySelector('.mo'); if (m) m.setAttribute('ry', (2 + 8 * Math.abs(Math.sin(t * 11) * Math.sin(t * 6.3 + 1))).toFixed(1)); }
        const z = f.g.querySelector('.zz'); if (z) z.setAttribute('transform', `translate(${Math.sin(t * 2) * 2} ${-((t * 7) % 9)})`);
        if (f.state === 'awake' || f.state === 'talk') {
          const e = f.g.querySelector('.fe');
          if (t > f.blink) { e.style.transform = 'scaleY(.12)'; e.style.transformBox = 'fill-box'; e.style.transformOrigin = 'center'; if (t > f.blink + .13) { e.style.transform = ''; f.blink = t + 2.5 + Math.random() * 3.5; } }
        }
      }
      raf = requestAnimationFrame(frame);
    };
    raf = requestAnimationFrame(frame);
  }

  /* ---------- the view's answers to the game ---------- */
  const view = {
    init,
    px(x, y) { const [a, b] = toPx(x, y); return {x: a, y: b}; },
    pt,
    scale: sc,
    items() {
      const s = sc(), out = [];
      if (D.light) { const k = pocket(); out.push({id: 'sun', x: k.cx, y: k.cy, r: k.s * .62}); }
      if (PAIR && st.vis) { const [x, y] = toPx(st.px, st.py); out.push({id: PAIR.id, x, y, r: Math.max(32, 56 * s)}); }
      return out.filter(i => i.x > -20 && i.y > -20 && i.x < W() + 20 && i.y < H() + 20);
    },
    targets() {
      const s = sc(), out = [];
      for (const k in P) { if (P[k].hidden && !st.open[k]) continue; const [x, y] = toPx(P[k].x, P[k].y); out.push({id: k, x, y, r: Math.max(26, P[k].r * s)}); }
      return out;
    },
    ghost(id) {
      const inner = id === 'sun' ? ART.sun() : PAIR && id === PAIR.id ? ART.pair('joy', PAIR.mark) : ART.thing((D.things || {})[id]);
      return `<svg viewBox="-70 -70 140 140">${ART.defs}${inner}</svg>`;
    },
    thingSvg(id) { const s = (D.things || {})[id] || {}; const pill = !ART.small(s); return `<svg viewBox="${pill ? '-68 -30 136 60' : '-46 -40 92 80'}">${ART.defs}${ART.thing(s, true)}</svg>`; },
    lift(id, on) { const g = id === 'sun' ? L.kSunG : PAIR && id === PAIR.id ? L.kPair : null; if (g) g.style.opacity = on ? .25 : ''; },
    hover(id) {
      L.kRings.querySelectorAll('.hot').forEach(n => n.remove());
      if (!id || !P[id]) return;
      const p = P[id];
      el('ellipse', {class: 'hot', cx: p.x, cy: p.y, rx: p.r, ry: p.r * .85, fill: '#fff6b0', 'fill-opacity': .22, stroke: '#fff3a0', 'stroke-width': 6}, L.kRings);
    },
    glow(items, targets) {
      L.kRings.querySelectorAll('.hint').forEach(n => n.remove());
      L.kSunG.querySelectorAll('.hint').forEach(n => n.remove());
      const ring = (x, y, r, parent) => { const c = el('circle', {class: 'hint', cx: x, cy: y, r, fill: 'none', stroke: '#fff3a0', 'stroke-width': 6, 'stroke-dasharray': '14 10'}, parent); el('animate', {attributeName: 'r', values: `${r};${r * 1.18};${r}`, dur: '1.2s', repeatCount: 'indefinite'}, c); };
      for (const id of items) { if (id === 'sun') ring(0, 0, 80, L.kSunG); else if (PAIR && id === PAIR.id) ring(st.px, st.py, 52, L.kRings); }
      for (const t of targets) { const p = P[t]; if (p) ring(p.x, p.y, p.r, L.kRings); }
    },
    // a soft spotlight on a place while its name is spoken
    highlight(id, ms = 1500, color = null) {
      const big = !!REG[id], p = big ? REG[id].at : P[id] ? [P[id].x, P[id].y] : null; if (!p) return;
      const c = el('ellipse', {cx: p[0], cy: p[1], rx: big ? 260 : Math.max(60, P[id].r * .9), ry: big ? 70 : Math.max(55, P[id].r * .8), fill: color || '#fff3a0', 'fill-opacity': 0, stroke: color || '#ffe066', 'stroke-width': 5, 'stroke-opacity': 0}, L.kRings);
      tween(ms, t => { const k = Math.sin(Math.PI * t); c.setAttribute('fill-opacity', (color ? .16 : .2) * k); c.setAttribute('stroke-opacity', .9 * k); }, ease.lin).then(() => c.remove());
    },
    // where a place's name chip is on the screen (frame pixels), or null when it is not shown
    chipAt(id) {
      const g = L.kLabels && st.labelsOn ? L.kLabels.querySelector(`[data-l="${id}"]`) : null;
      if (!g || g.style.display === 'none') return null;
      const r = g.getBoundingClientRect(), f = root.getBoundingClientRect();
      return r.width ? {x: r.left - f.left + r.width / 2, y: r.top - f.top + r.height / 2} : null;
    },
    // a place's name chip lit in a colour for a moment, with a little bounce (false when the chip is not on screen)
    lightChip(id, color, ms = 1500) {
      const g = L.kLabels && st.labelsOn ? L.kLabels.querySelector(`[data-l="${id}"]`) : null;
      if (!g || g.style.display === 'none') return false;
      const inner = g.firstElementChild, rect = g.querySelector('rect'), base = inner.getAttribute('transform') || '';
      const f0 = rect.getAttribute('fill'), o0 = rect.getAttribute('fill-opacity');
      rect.setAttribute('fill', color); rect.setAttribute('fill-opacity', 1);
      tween(ms, t => { const k = t < .25 ? Math.sin(Math.PI * t / .25) : 0; inner.setAttribute('transform', `${base} scale(${1 + .22 * k})`); }, ease.lin)
        .then(() => { inner.setAttribute('transform', base); rect.setAttribute('fill', f0); rect.setAttribute('fill-opacity', o0); });
      return true;
    },
    labels(on) { st.labelsOn = on; L.kLabels.setAttribute('opacity', on ? 1 : 0); fitLabels(); },
    chipRects() { if (!st.labelsOn || !L.kLabels) return []; return [...L.kLabels.querySelectorAll('[data-l]')].filter(g => g.style.display !== 'none').map(g => g.getBoundingClientRect()).filter(r => r.width > 0); },
    face(who, state) { setFace(who, state); },
    talk(who, on) { const f = st.faces[who]; if (!f) return; f.talk = on; if (on) setFace(who, 'talk'); else { f.state = ''; setFace(who, 'awake'); } },
    awake(who) { const f = st.faces[who]; return !!f && f.state !== 'sleep'; },
    hasFace(who) { return !!st.faces[who]; },
    // where a speaker's bubble points: just above its face (px), or null if it is not on screen
    anchorOf(who) {
      let x, y;
      if (PAIR && who === PAIR.id) { if (!st.vis) return null; x = st.px; y = st.py - 30; }
      else if (PARTS[who] && PARTS[who].kind === 'carrier') { const c = st.parts[who], f = PARTS[who].face || [0, 0, 1]; x = c.x + f[0]; y = c.y + f[1] - 18; }
      else if ((D.thingFaces || {})[who]) { const it = st.items[D.thingFaces[who]]; if (!it) return null; x = it.x; y = it.y - 26; }
      else { const f = FACES[who]; if (!f) return null; x = f[0]; y = f[1] - 22 * f[2]; }
      const [a, b] = toPx(x, y); return {x: a, y: b};
    },
    mood(m) { st.mood = m; if (PAIR) L.kPair.innerHTML = ART.pair(m, PAIR.mark); },
    mirror(on) { st.mir = !!on; L.kAll.setAttribute('transform', on ? 'matrix(-1 0 0 1 1600 0)' : ''); svg.classList.toggle('mir', !!on); layoutFixed(); },
    camera(name, inset) {
      const I = inset || {l: 0, r: 0};
      if (!CAM[name]) name = 'all';
      if (name === camName && I.l === ins.l && I.r === ins.r) return Promise.resolve();
      camName = name; ins = I; const a = vb.slice(), b = fitCam(camBox(name));
      L.kLabels.querySelectorAll('[data-l]').forEach(g => { g.style.display = 'none'; });
      return tween(1000, t => { vb = a.map((v, i) => v + (b[i] - v) * t); svg.setAttribute('viewBox', vb.join(' ')); }).then(() => { fitLabels(); fitItems(); });
    },
    camName() { return camName; },
    counts() { const c = {}; for (const r in st.beads) c[r] = st.beads[r].length; return c; },
    sync(c) {
      for (const region in REG) {
        const list = st.beads[region], want = c[region] || 0;
        while (list.length > want) list.pop().g.remove();
        while (list.length < want) { const S = slots(region); addBead(region, ...S[list.length % S.length]); }
      }
    },
    pads(list) {
      L.kPads.innerHTML = '';
      for (const p of list || []) {
        const g = el('g', {'data-pad': p.id}, L.kPads); setXY(g, p.x, p.y);
        const r = p.r || 46;
        g.innerHTML = `<circle r="${r}" fill="#fffdf2" fill-opacity="${p.op ?? .3}" stroke="#1f7a72" stroke-width="5" stroke-dasharray="12 8"/>` +
          (p.label ? `<text y="${p.up ? -r - 14 : r + 30}" text-anchor="middle" font-size="24" font-weight="900" fill="#173b36" font-family="Nunito" paint-order="stroke" stroke="#fffdf2" stroke-width="6">${ART.esc(p.label)}</text>` : '');
      }
    },
    padMark(id, kind) { const g = L.kPads.querySelector(`[data-pad="${id}"] circle`); if (g) { g.setAttribute('stroke', kind === 'on' ? '#f08c00' : kind === 'bad' ? '#e03131' : kind === 'ok' ? '#2f9e44' : '#1f7a72'); g.setAttribute('stroke-dasharray', kind ? '' : '12 8'); } },
    path(points, kind = 'ok') {
      const col = kind === 'bad' ? '#e03131' : kind === 'demo' ? '#f08c00' : '#2f9e44';
      const d = points.map((p, i) => (i ? 'L' : 'M') + p[0] + ' ' + p[1]).join(' ');
      const g = el('g', {}, L.kPath);
      if (kind === 'rail') {   // a railway track: sleepers under two rails (the switch mechanism)
        el('path', {d, fill: 'none', stroke: '#6b4423', 'stroke-width': 30, 'stroke-dasharray': '8 14', opacity: .9}, g);
        el('path', {d, fill: 'none', stroke: '#adb5bd', 'stroke-width': 20, opacity: .95}, g);
        el('path', {d, fill: 'none', stroke: '#495057', 'stroke-width': 12}, g);
        el('path', {d, fill: 'none', stroke: '#ced4da', 'stroke-width': 4}, g);
        return () => g.remove();
      }
      el('path', {d, fill: 'none', stroke: '#fffdf2', 'stroke-width': 20, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: .85}, g);
      const line = el('path', {d, fill: 'none', stroke: col, 'stroke-width': 10, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-dasharray': kind === 'bad' ? '18 12' : ''}, g);
      const [a, b] = points.slice(-2), ang = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI;
      if (kind === 'bad') el('path', {d: `M${b[0] - 18} ${b[1] - 18} l36 36 M${b[0] + 18} ${b[1] - 18} l-36 36`, stroke: col, 'stroke-width': 10, 'stroke-linecap': 'round'}, g);
      else {
        el('path', {d: 'M0 0 L-34 -20 L-26 0 L-34 20Z', fill: col, stroke: '#fffdf2', 'stroke-width': 3, transform: `translate(${b[0]} ${b[1]}) rotate(${ang})`}, g);
        const len = line.getTotalLength ? line.getTotalLength() : 600;
        line.style.strokeDasharray = `${len}`; line.style.strokeDashoffset = len; tween(700, t => { line.style.strokeDashoffset = len * (1 - t); });
      }
      return () => g.remove();
    },
    resize() { layoutFixed(); },
    destroy() { alive = false; cancelAnimationFrame(raf); root.innerHTML = ''; },
    async act(name, arg = {}) {
      if (!acts[name]) throw new Error('unknown act ' + name);
      st.moving = true;
      try { await acts[name](arg); } finally { st.moving = false; }
    }
  };

  /* ---------- the moves (every one named by the game form) ---------- */
  const acts = {
    async reset({counts, mirror}) {
      st.badges.forEach(g => g.remove()); st.badges = [];
      for (const k of Object.keys(st.items)) dropThing(k);
      for (const k of Object.keys(st.marks)) { st.marks[k].remove(); delete st.marks[k]; }
      st.open = {};
      L.kPath.innerHTML = ''; L.kPads.innerHTML = ''; L.kFx.innerHTML = '';
      for (const [id, c] of Object.entries(st.parts)) { const p = PARTS[id]; c.x = p.home[0]; c.y = p.home[1]; setXY(c.g, c.x, c.y); c.riders.forEach(b => b.g.remove()); c.riders = []; const pl = svg.querySelector(`[data-plate="${id}"]`); if (pl) pl.setAttribute('opacity', 0); }
      for (const who in st.faces) { st.faces[who].talk = false; st.faces[who].state = ''; setFace(who, 'sleep'); }
      for (const r in st.beads) { st.beads[r].forEach(b => b.g.remove()); st.beads[r] = []; }
      view.sync(counts || {});
      if (PAIR) { st.vis = true; L.kPair.setAttribute('opacity', 1); placePair(PAIR.start); view.mood('sleep'); }
      st.mir = !!mirror; L.kAll.setAttribute('transform', mirror ? 'matrix(-1 0 0 1 1600 0)' : ''); svg.classList.toggle('mir', !!mirror);
      camName = ''; await view.camera('all');
    },
    // light reaches a place; the pair there wakes and leaps to the spot named by "to"; "hole" leaves its empty place
    async wake({place, to, hole}) {
      const p = pt(place);
      await beam(p);
      if (!PAIR || !to) return;
      view.mood('startle');
      await tween(420, t => setXY(L.kPair, st.px + Math.sin(t * 40) * 4 * (1 - t), st.py));
      view.mood('joy');
      if (hole) fade(mark('hole:' + place, ART.hole(st.px, st.py)), 1, 500);
      burst(st.px, st.py, '#a5d8ff', 12, 80);
      await movePair([to], 750, 120); st.at = to;
      burst(st.px, st.py, '#ffe066', 10, 60);
    },
    async light({place}) { await beam(pt(place)); },
    async hop({to, via}) { await movePair([...(via || []), to], via && via.length ? 420 : 650, via && via.length ? 25 : 70); st.at = to; },
    // a thing the child chose comes to where it acts
    async bring({thing, from, to}) {
      const a = from ? pt(from) : pt(to), b = pt(to);
      const it = addThing(thing, a[0], a[1] + (from ? 0 : 70)); it.g.setAttribute('opacity', 0); it.busy = true;
      fade(it.g, 1, 300);
      await moveTo(it.g, it, b, 600, 20); it.busy = false;
      const who = Object.keys(D.thingFaces || {}).find(w => D.thingFaces[w] === thing); if (who) setFace(who, 'awake');
    },
    // a thing breaks at a place: n beads go to a region, a small mark rises, an empty place closes
    async split({thing, at, out, rise, close}) {
      const p = pt(at), it = st.items[thing];
      if (it) { it.busy = true; await moveTo(it.g, it, p, 550, 10); }
      flash(p[0], p[1], 90); dropThing(thing);
      if (rise) riseMark(rise, p[0] + 30, p[1] - 30);
      for (const o of out || []) for (let i = 0; i < o.n; i++) addBead(o.to, p[0] + (i - (o.n - 1) / 2) * 36, p[1] + 10, o.what);
      await Promise.all((out || []).map(o => layout(o.to, 800)));
      if (close) await unmark('hole:' + close);
    },
    // a carrier picks beads from one region, takes them (and the pair riding on it) to a point, lets them go into another
    async carry({carrier, take, to, drop, rider_to}) {
      const C = st.parts[carrier], spec = PARTS[carrier]; if (!C) return;
      const home = [C.x, C.y], dest = pt(to);
      const n = take ? take.n : 0, beads = n ? takeBeads(take.from, n, home) : [];
      const spots = (spec.seats || [[34, -40], [64, -20], [4, -44], [-26, -40]]);
      await Promise.all(beads.map((b, i) => { b.busy = true; return moveTo(b.g, b, [home[0] + spots[i % spots.length][0], home[1] + spots[i % spots.length][1]], 600 + i * 120, 50); }));
      beads.forEach((b, i) => { b.g.remove(); C.g.appendChild(b.g); b.x = spots[i % spots.length][0]; b.y = spots[i % spots.length][1]; setXY(b.g, b.x, b.y, .8); });
      C.riders = beads; if (n) layout(take.from, 500);
      const plate = svg.querySelector(`[data-plate="${carrier}"]`); if (plate) plate.setAttribute('opacity', 1);
      const ride = PAIR && st.vis && rider_to && Math.hypot(st.px - home[0], st.py - home[1]) < 140, off = [st.px - home[0], st.py - home[1]];
      await tween(800, t => { const x = home[0] + (dest[0] - home[0]) * t, y = home[1] + (dest[1] - home[1]) * t + Math.sin(t * Math.PI * 4) * 4; C.x = x; C.y = y; setXY(C.g, x, y); if (ride) { st.px = x + off[0]; st.py = y + off[1]; setXY(L.kPair, st.px, st.py); } });
      flash(dest[0] + 50, dest[1] - 20, 110);
      if (drop) {
        const toward = REG[drop] ? side(drop, dest) : [dest[0], dest[1] + 80], u = Math.hypot(toward[0] - dest[0], toward[1] - dest[1]) || 1;
        await Promise.all(beads.map((b, i) => { b.g.remove(); L.kBeads.appendChild(b.g); b.x = dest[0] + spots[i % spots.length][0]; b.y = dest[1] + spots[i % spots.length][1]; b.busy = true;
          const out = [dest[0] + (toward[0] - dest[0]) / u * 90 + i * 34, dest[1] + (toward[1] - dest[1]) / u * 90 + i * 14];
          return moveTo(b.g, b, out, 600 + i * 150, -20).then(() => { b.busy = false; st.beads[drop].push(b); }); }));
        C.riders = []; layout(drop, 700); burst(dest[0], dest[1] + 90, '#fff6b0', 8, 50);
      }
      if (ride) { await movePair([rider_to], 500, 50); st.at = rider_to; }
      await tween(700, t => { const x = dest[0] + (home[0] - dest[0]) * t, y = dest[1] + (home[1] - dest[1]) * t; C.x = x; C.y = y; setXY(C.g, x, y); });
      if (plate) plate.setAttribute('opacity', 0);
    },
    // things meet at a place and make one product; the pair leaves riding it when "away"
    async join({at, thing, take, out, away}) {
      const p = pt(at), up = [p[0], p[1] - 62];
      const it = thing ? addThing(thing, p[0] + 120, p[1] - 110) : null; if (it) it.busy = true;
      const bs = take ? takeBeads(take.from, take.n, p) : []; bs.forEach(b => { b.busy = true; });
      await Promise.all([it ? moveTo(it.g, it, up, 650, 40) : null, ...bs.map(b => moveTo(b.g, b, up, 750, 60))]);
      flash(up[0], up[1], 120); if (thing) dropThing(thing); bs.forEach(b => b.g.remove());
      if (take) layout(take.from, 500);
      if (!out) return;
      const nb = badge(out.label, out.colour || '#1c7ed6', up[0], up[1] - 15);
      await tween(450, t => setXY(nb, up[0], up[1] - 15 - 30 * t, .1 + .9 * ease.back(t)), ease.lin);
      burst(up[0], up[1] - 45, '#a5d8ff', 12, 90);
      await wait(500);
      if (away && PAIR) {
        const a = [up[0], up[1] - 45];
        await tween(1300, t => { const x = a[0] + 480 * t * (st.mir ? 1 : 1), y = a[1] - 300 * t; setXY(nb, x, y); st.px = x; st.py = y - 44; setXY(L.kPair, st.px, st.py); }, ease.inOut);
        nb.remove(); st.vis = false; L.kPair.setAttribute('opacity', 0);
      }
    },
    // beads flow from one region through a channel into another; each one turns the part a step; a product comes out
    async flow({n, from, via, to, turn, thing, out}) {
      const V = pt(via), A = side(from, V), B = side(to, V);
      const ua = Math.hypot(A[0] - V[0], A[1] - V[1]) || 1, ub = Math.hypot(B[0] - V[0], B[1] - V[1]) || 1, r = (P[via] || {r: 50}).r;
      const inn = [V[0] + (A[0] - V[0]) / ua * r * 1.1, V[1] + (A[1] - V[1]) / ua * r * 1.1], outp = [V[0] + (B[0] - V[0]) / ub * r * 1.3, V[1] + (B[1] - V[1]) / ub * r * 1.3];
      const T = turn ? turner(turn) : null, tp = turn ? pt(turn) : V;
      let it = null;
      if (thing) { it = addThing(thing, tp[0] + 150, tp[1] + 60); it.busy = true; await moveTo(it.g, it, [tp[0], tp[1] + 25], 600, 40); }
      if (T) T.start();
      const flow = takeBeads(from, n, inn);
      let f = 0, push = 0, spinning = !!T;
      if (T) (async () => { while (spinning) { T.frame(f++); await wait(push > 0 ? 45 : 140); push = Math.max(0, push - 1); } T.frame(0); })();
      await Promise.all(flow.map(async (b, i) => {
        b.busy = true; await wait(i * 520);
        await moveTo(b.g, b, inn, 520, 10); push += 14;
        await moveTo(b.g, b, outp, 480, 0);
        await moveTo(b.g, b, [outp[0] + (B[0] - outp[0]) * .3 - i * 40, outp[1] + (B[1] - outp[1]) * .3 + (i % 2) * 30], 420, 0); b.busy = false; st.beads[to].push(b);
      }));
      layout(from, 600);
      await wait(700); spinning = false;
      if (thing) dropThing(thing);
      if (out) {
        const ab = badge(out.label, out.colour || '#e8590c', tp[0], tp[1] + 25), dest = out.to ? pt(out.to) : [tp[0] + 190, tp[1] - 70];
        await tween(500, t => setXY(ab, tp[0] + (dest[0] - tp[0]) * t, tp[1] + 25 + (dest[1] - tp[1] - 25) * t, .1 + .9 * ease.back(t)), ease.lin);
        burst(dest[0], dest[1], '#ffd8a8', 14, 90);
      }
      layout(to, 700);
      await wait(500); if (T) await T.stop();
    },
    // what if the wall leaks: beads rush out through a hole; the turning part hardly turns
    async leak({at, n, from, to, turn}) {
      const p = pt(at), B = REG[to] ? side(to, p) : [p[0], p[1] + 120], A = REG[from] ? side(from, p) : [p[0], p[1] - 120];
      const ua = Math.hypot(A[0] - p[0], A[1] - p[1]) || 1, ub = Math.hypot(B[0] - p[0], B[1] - p[1]) || 1;
      const inn = [p[0] + (A[0] - p[0]) / ua * 44, p[1] + (A[1] - p[1]) / ua * 44], outp = [p[0] + (B[0] - p[0]) / ub * 56, p[1] + (B[1] - p[1]) / ub * 56];
      if (typeof at === 'string') st.open[at] = true;
      await fade(mark('crack:' + JSON.stringify(at), ART.crack(p[0], p[1])), 1, 300); burst(p[0], p[1], '#ff8787', 12, 80);
      const T = turn ? turner(turn) : null; if (T) T.start(); let f = 0, go = !!T;
      if (T) (async () => { while (go) { T.frame(f++); await wait(260); } })();
      const flow = takeBeads(from, n, inn);
      await Promise.all(flow.map(async (b, i) => {
        b.busy = true; await wait(i * 260);
        await moveTo(b.g, b, inn, 500, 10); await moveTo(b.g, b, outp, 420, 0);
        await moveTo(b.g, b, [outp[0] + (B[0] - outp[0]) * .4 + (i - 1) * 46, outp[1] + (B[1] - outp[1]) * .4 + (i % 2) * 30], 420, 0); b.busy = false; st.beads[to].push(b);
      }));
      layout(from, 600); await wait(600); go = false; if (T) await T.stop();
      layout(to, 700);
    },
    async seal({at, thing}) {
      const p = pt(at);
      const it = addThing(thing, p[0], p[1] + 110); it.busy = true;
      await moveTo(it.g, it, p, 500, 30); burst(p[0], p[1], '#63e6be', 14, 90); flash(p[0], p[1], 90);
      await unmark('crack:' + JSON.stringify(at)); if (typeof at === 'string') delete st.open[at];
      await fade(it.g, 0, 600); dropThing(thing);
    },
    async bonk({to}) {
      if (!PAIR) return;
      view.mood('worried');
      const p = P[to] ? [P[to].x, P[to].y] : [st.px + 100, st.py];
      const a = [st.px, st.py], mid = [a[0] + (p[0] - a[0]) * .55, a[1] + (p[1] - a[1]) * .55];
      await tween(350, t => { const [x, y] = arc(a, mid, 40, t); setXY(L.kPair, x, y); });
      burst(mid[0], mid[1], '#ff8787', 8, 40);
      await tween(420, t => { const [x, y] = arc(mid, a, 30, t); setXY(L.kPair, x, y); }, ease.out);
      st.px = a[0]; st.py = a[1]; view.mood('joy');
    },
    async reject({item, to}) {
      const p = P[to] ? [P[to].x, P[to].y] : [800, 450];
      if (item === 'sun') { await beam(p); return; }
      const g = el('g', {}, L.kFx); g.innerHTML = ART.thing((D.things || {})[item]); setXY(g, p[0], p[1] - 10);
      burst(p[0], p[1], '#ff8787', 8, 50);
      await tween(260, t => setXY(g, p[0] + Math.sin(t * 30) * 9, p[1] - 10));
      await tween(380, t => { setXY(g, p[0], p[1] - 10 + 60 * t, 1 - .6 * t); g.setAttribute('opacity', 1 - t); });
      g.remove();
    }
  };
  view.ACTS = Object.keys(acts);
  return view;
};
