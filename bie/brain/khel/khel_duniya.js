// A world the child sets, lets run and reads (bie/brain/khel_duniya.py, bie.duniya/1). The run here is the same as Python's,
// step by step, so what the hand sets is really run; tests/test_khel_duniya.py holds both to one answer. Nothing here knows
// a subject, a heading or a thing by its name. The cards' drawing (thNum, thDraw, thPaint ...) is the film player's own.
const Duniya = (() => {
  const KADAM = 48, OWNS = Object.prototype.hasOwnProperty;
  const bare = (d, maan) => { const e = Object.assign({}, maan); for (const n in d.hisaab || {}) e[n] = thNum(d.hisaab[n], e); return e; };
  function chalao(d, maan) {
    let env = bare(d, Object.assign({}, maan, {t: 0, t0: 0}));
    const names = Object.keys(d.halat), stops = d.ruko || [];
    for (const n of names) env[n] = thNum(d.halat[n], env);
    for (const r of stops) env[r.id] = 0;
    const T = thNum(d.had, env), taar = {}, ghatna = [], h = T / KADAM; for (const n of names) taar[n] = [];
    const step = (f, e, q) => {
      const a = names.map(n => e[n]), tmp = Object.assign({}, e), put = (k, w) => names.forEach((n, i) => { tmp[n] = a[i] + w * k[i]; });
      const k1 = f.map(r => thNum(r, tmp)); tmp.t = e.t + q / 2; put(k1, q / 2);
      const k2 = f.map(r => thNum(r, tmp)); put(k2, q / 2);
      const k3 = f.map(r => thNum(r, tmp)); tmp.t = e.t + q; put(k3, q);
      const k4 = f.map(r => thNum(r, tmp)), out = Object.assign({}, e, {t: e.t + q});
      names.forEach((n, i) => { out[n] = a[i] + q / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]); }); return out; };
    const knot = (f, e) => names.forEach((n, i) => taar[n].push([e.t, e[n], thNum(f[i], e)]));
    let done = false;
    for (const p of d.chaal) {
      if (done || env.t >= T - 1e-9) break;
      env.t0 = env.t; const has = 'tak' in p, f = names.map(n => p.dar[n] == null ? 0 : p.dar[n]); if (has && thNum(p.tak, env) >= 0 && thNum(p.tak, step(f, env, h / 1000)) >= 0) continue;
      const watch = stops.map(r => r.jab).concat(has ? [p.tak] : []);
      knot(f, env);
      while (env.t < T - 1e-9) {
        const q = Math.min(h, T - env.t), nxt = step(f, env, q);
        if (watch.some(w => thNum(w, nxt) >= 0)) {
          let lo = 0, hi = q; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2, x = step(f, env, m); if (watch.some(w => thNum(w, x) >= 0)) hi = m; else lo = m; }
          env = step(f, env, hi); knot(f, env);
          const hit = stops.find(r => thNum(r.jab, env) >= 0); if (hit) { env[hit.id] = 1; done = true; ghatna.push([hit.id, env.t]); }
          break; }
        env = nxt; knot(f, env); }
      if (done) break;
      if (p.phir && (!has || thNum(p.tak, env) >= 0)) { const to = {}; for (const n in p.phir) to[n] = thNum(p.phir[n], env); Object.assign(env, to); }
      ghatna.push([p.id || '', env.t]); }
    for (const n of names) taar[n].push([env.t, env[n], 0]);
    return {T: env.t, taar, ant: env, ghatna}; }
  function pal(d, run, t) { const e = Object.assign({}, run.ant, {t: Math.min(t, run.T)}); for (const n in run.taar) e[n] = thTaar(run.taar[n])(t); if (t < run.T - 1e-9) for (const r of d.ruko || []) e[r.id] = 0; return e; }
  function sochMein(d, maan, s) { if (!s) return maan; const e = bare(d, maan), o = Object.assign({}, maan); for (const n in s.badlo) o[n] = thNum(s.badlo[n], e); return o; }
  function natija(d, k, maan, hand) { const m = Object.assign({}, maan, {[k.haath.naam]: hand}), run = chalao(d, m), e = run.ant, L = k.lakshya;
    const kami = thNum(L.kami, e), chhoot = thNum(L.chhoot, e); return {kami, chhoot, jeet: Math.abs(kami) <= chhoot + 1e-9 && !thNum(L.nahi || 0, e), run}; }
  function pehchano(k, hal, ideas, hand) { const reach = hal.tak - hal.se; if (hal.jeet.some(([a, b]) => a - 1e-9 <= hand && hand <= b + 1e-9)) return {kya: 'jeet', soch: ''};
    const near = Object.keys(ideas).filter(n => ideas[n] != null).map(n => [Math.abs(hand - ideas[n]) / reach, n]).sort((a, b) => a[0] - b[0] || (a[1] < b[1] ? -1 : 1));
    const slip = Math.min(...hal.jeet.map(([a, b]) => Math.min(Math.abs(hand - a), Math.abs(hand - b)))) / reach;
    if (near.length && near[0][0] <= .03 && near[0][0] < slip && (near.length < 2 || near[1][0] > 1.6 * near[0][0] + 1e-9)) return {kya: 'soch', soch: near[0][1]};
    if (slip <= .02) return {kya: 'paas', soch: ''};
    return {kya: hand < (hal.jeet[0][0] + hal.jeet[0][1]) / 2 ? 'kam' : 'zyada', soch: ''}; }
  function rekhaen(d, k, maan, s) { const out = {}; for (const name in k.rekhaen || {}) { const r = k.rekhaen[name], e = bare(d, maan), lo = thNum(r.se, e), hi = thNum(r.tak, e), n = r.n || 24, at = [], got = [];
      for (let i = 0; i <= n; i++) { at.push(lo + (hi - lo) * i / n); got.push(thNum(r.naap, chalao(d, sochMein(d, Object.assign({}, maan, {[r.kis]: at[i]}), s)).ant)); }
      const m = at.map((_, i) => { const a = Math.max(0, i - 1), b = Math.min(n, i + 1); return (got[b] - got[a]) / (at[b] - at[a]); });
      m[0] = 2 * (got[1] - got[0]) / (at[1] - at[0]) - m[1]; m[n] = 2 * (got[n] - got[n - 1]) / (at[n] - at[n - 1]) - m[n - 1];
      out[name] = at.map((x, i) => [x, got[i], m[i]]); } return out; }
  // the world as he has said it (bie/brain/khel_chunav.py): one option of each choice, by its number
  function chuna(d, k, maan, pick) { const e = bare(d, maan), o = Object.assign({}, maan); k.chunav.forEach((c, i) => { if (pick[i] != null) o[c.naam] = thNum(c.vikalp[pick[i]].maan, e); }); return o; }
  const wahi = (a, b) => a.length === b.length && a.every((x, i) => x === b[i]);
  const chunaSoch = (ideas, pick) => Object.keys(ideas).sort().find(n => wahi(ideas[n], pick)) || '';
  return {bare, chalao, pal, natija, pehchano, rekhaen, sochMein, chuna, chunaSoch, wahi}; })();
if (typeof module !== 'undefined') module.exports = Duniya;

if (typeof document !== 'undefined') (() => {
  const PACK = window.PACK, NS = 'http://www.w3.org/2000/svg', $ = id => document.getElementById(id), D = Duniya;
  const CARDS = PACK.cards, REDUCED = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const step = []; PACK.duniya.forEach((w, i) => w.form.kadam.forEach((k, j) => step.push({d: w.form, k, list: w.sthitiyan[j], w: i, j, at: 0, jeeta: 0})));
  let S = null, panels = {}, order = [], hand = 0, run = null, lines = {}, pick = [], phase = 'socho', frame = 0, hints = 0, tries = 0, bhoot = null, held = false, touched = false;
  const log = []; window.KHEL = {log, state: () => ({step: step.indexOf(S), at: S.at, phase, hand, pick, sthiti: S.list[S.at]}), shuru: i => shuru(i), rakho: v => { hand = snap(v); paint(0); }, chuno: (i, j) => chuno(i, j), chalao: () => chalo(), aage: () => nayi()};
  const now = () => S.list[S.at], maan = () => S.k.chunav ? D.chuna(S.d, S.k, now().maan, pick) : Object.assign({}, now().maan, {[S.k.haath.naam]: hand}), pura = () => !S.k.chunav || pick.every(x => x != null);
  const snap = v => { const h = S.k.haath, by = h.kadam || 0, H = now().hal; v = Math.max(H.se, Math.min(H.tak, v)); return by ? Math.max(H.se, Math.min(H.tak, Math.round(v / by) * by)) : v; };

  function pieces(box, list, e) { const C = {id: 'peeche', maan: {}, banao: list}, it = {C, g: box}; wsvg = box.ownerSVGElement; thPaint(it, thDraw(C, Object.assign({t: 0, badal: 0}, e))); }
  function build() { const area = $('maidan'); area.textContent = ''; panels = {}; order = []; const K = S.k, seen = [...new Set(K.cheezein.map(x => x.panel || 'duniya'))];
    area.dataset.kitne = seen.length;
    for (const p of seen) { const v = (K.khidki || {})[p] || [0, 0, 100, 56.25], svg = document.createElementNS(NS, 'svg'), wrap = document.createElement('div'); wrap.className = 'panel ' + p; wrap.style.setProperty('--ang', v[2] / v[3]);
      svg.setAttribute('viewBox', v.join(' ')); svg.setAttribute('preserveAspectRatio', 'xMidYMid meet'); svg.appendChild(document.createElementNS(NS, 'defs')); wrap.appendChild(svg); area.appendChild(wrap); wsvg = svg;
      const back = sv('g', {}, svg), saaya = sv('g', {class: 'saaya'}, svg), front = sv('g', {}, svg); panels[p] = {svg, back, saaya, front, v}; if ((K.peeche || {})[p]) pieces(back, K.peeche[p], {}); }
    for (const x of K.cheezein) { const C = CARDS[x.card]; order.push({x, C, p: panels[x.panel || 'duniya'], g: sv('g', {}, panels[x.panel || 'duniya'].front), gs: x.soch_mein ? sv('g', {}, panels[x.panel || 'duniya'].saaya) : null}); }
    if (K.chunav) for (const p in panels) panels[p].svg.appendChild(panels[p].saaya);      // the true world is seen over his, not hidden under it
    S.hp = null; const niche = !!K.chunav || K.haath.taraf === 'S'; document.body.classList.toggle('chunta', niche); $('chunav').hidden = !niche; $('chunav').textContent = ''; if (!K.haath || K.haath.taraf === 'S') return;
    const hp = panels[(K.cheezein.find(x => x.naam === K.haath.par) || {}).panel || 'duniya']; if (K.haath.kinare || K.haath.taraf === 'V') hp.dhaaga = sv('line', {class: 'dhaaga'}, hp.svg); hp.grip = sv('g', {class: 'pakad', tabindex: 0, role: 'slider', 'aria-label': K.haath.cheez || 'haath'}, hp.svg); hp.grip.dataset.taraf = K.haath.taraf;
    wire(hp); S.hp = hp; }
  // every thing's numbers from the running world at this moment, in the things' own order (a dot after the graph it stands on)
  function lay(e, r, L, pick2) { const done = {}; for (const it of order) { const x = it.x, C = it.C, P = Object.assign({}, C.maan, COMMON), props = {}; for (const n in C.maan) props[n] = C.maan[n].default; for (const n in COMMON) props[n] = COMMON[n].default;
      for (const n in x.maan || {}) { const s = P[n], v = x.maan[n]; props[n] = s.type === 'number' ? Math.max(s.min == null ? -1e9 : s.min, Math.min(s.max == null ? 1e9 : s.max, thNum(v, e))) : s.type === 'text' ? thWords(v, e) : v; }
      if (pick2 === 'saaya') { if ('naam' in C.maan) props.naam = ''; if ('ank' in C.maan) props.ank = 0; } else if (S.k.chunav && !pura() && (now().chhupa || []).includes(x.naam)) props.dikhe = 0;
      const up = x.par ? done[x.par] : null, fn = {}; for (const n in x.taar || {}) fn[n] = thTaar(L[x.taar[n]] || (x.taar[n] === 'pal' ? [[0, 0, 1], [Math.max(1e-6, r.T), Math.max(1e-6, r.T), 1]] : r.taar[x.taar[n]] || [[0, thNum(x.taar[n], r.ant), 0], [Math.max(1e-6, r.T), thNum(x.taar[n], r.ant), 0]]));
      const size = (up ? up.size : 1) * props.size, X = (up ? up.x : x.x == null ? 50 : x.x) + ((x.dx || 0) + props.hat_x) * (up ? up.size : 1), Y = (up ? up.y : (x.y == null ? 50 : x.y) * .5625) + ((x.dy || 0) + props.hat_y) * (up ? up.size : 1);
      const env = thEnv(C, props, Object.assign({}, up ? up.on : null, fn), performance.now() / 1000, 0); done[x.naam] = {x: X, y: Y, size, on: thScale(C, env)};
      const g = pick2 === 'saaya' ? it.gs : it.g; if (!g) continue; wsvg = it.p.svg; g.setAttribute('transform', `translate(${X.toFixed(3)} ${Y.toFixed(3)}) scale(${size.toFixed(4)})`); g.style.opacity = props.dikhe; it.C.tasveer = it.C.tasveer || {};
      if (props.dikhe > 0) thPaint({C, g}, thDraw(C, env)); else g.textContent = ''; } return done; }
  function sach(u) { const T = Math.max(run.T, bhoot.run.T), t = Math.min(u * T, bhoot.run.T), e = D.pal(S.d, bhoot.run, t); e.s = t / bhoot.run.T; e.chala = 1; e.pakka = u >= 1 ? 1 : 0; return e; }
  function world(u) { if (S.k.chunav && phase !== 'socho') { const T = Math.max(run.T, bhoot ? bhoot.run.T : 0), t = Math.min(u * T, run.T), e = D.pal(S.d, run, t); e.s = t / run.T; e.chala = 1; e.pakka = phase === 'dekho' ? 1 : 0; return e; }
    const e = D.pal(S.d, run, u * run.T); e.s = phase === 'socho' ? 0 : u; e.chala = phase === 'socho' ? 0 : 1; e.pakka = phase === 'dekho' ? 1 : 0; return e; }
  function paint(u) { if (phase === 'socho') run = D.chalao(S.d, maan()); const e = world(u); S.done = lay(e, run, lines, ''); if (bhoot && S.k.chunav) { if (phase !== 'socho') lay(sach(u), bhoot.run, bhoot.lines, 'saaya'); } else if (bhoot && phase === 'dekho') lay(Object.assign({}, bhoot.run.ant, {s: 1, chala: 1, pakka: 1}), bhoot.run, bhoot.lines, 'saaya'); else for (const it of order) if (it.gs) it.gs.textContent = ''; grip(); }
  const kahan = () => S.k.haath.ulta ? -hand : hand;      // a depth stands on its line the other way
  function spot() { const h = S.k.haath, a = S.done[h.par], o = h.pakad || [0, 0]; if (h.taraf === 'V' || h.kinare) return [a.x + (h.kinare ? a.on.XH(0) * a.size : 0) + o[0], a.y + a.on[h.taraf](kahan()) * a.size + o[1]]; return h.taraf === 'X' ? [a.x + a.on.X(kahan()) * a.size + o[0], a.y + o[1]] : [a.x + a.on.X(h.saath == null ? 0 : thNum(h.saath, D.bare(S.d, maan()))) * a.size + o[0], a.y + a.on.Y(hand) * a.size + o[1]]; }
  const unit = () => S.hp.svg.getBoundingClientRect().width / S.hp.v[2] || 4;
  function grip() { if (S.patti) { S.patti.value = hand; S.patti.disabled = phase === 'chalta'; S.patti.nextSibling.textContent = thWords('{x|~2}', {x: hand}) + (S.k.haath.ikai ? ' ' + S.k.haath.ikai : ''); } if (!S.hp) return; const g = S.hp.grip, [x, y] = spot(), on = S.done[S.k.haath.par], r = Math.max(3.1, 21 / unit()), k = r / 3.1, along = S.k.haath.taraf === 'X'; g.style.display = phase === 'chalta' ? 'none' : ''; if (S.hp.dhaaga) { const at = S.k.haath, x0 = on.x + (at.taraf === 'V' ? 0 : on.on.X(at.saath == null ? 0 : thNum(at.saath, D.bare(S.d, maan()))) * on.size); S.hp.dhaaga.style.display = g.style.display; for (const [n, v] of [['x1', x0], ['x2', x], ['y1', y], ['y2', y]]) S.hp.dhaaga.setAttribute(n, v.toFixed(2)); } g.setAttribute('transform', `translate(${x.toFixed(2)} ${y.toFixed(2)}) scale(${k.toFixed(3)})${along ? '' : ' rotate(90)'}`);
    if (!g.childNodes.length) { sv('circle', {r: 6.4, fill: 'transparent'}, g); sv('circle', {class: 'halo', r: 4.1}, g); sv('circle', {r: 3.1, fill: '#fff', stroke: '#1f3b57', 'stroke-width': .45}, g); sv('path', {d: 'M-.9 -1.1L-2 0L-.9 1.1M.9 -1.1L2 0L.9 1.1', fill: 'none', stroke: '#e8502f', 'stroke-width': .75, 'stroke-linecap': 'round', 'stroke-linejoin': 'round'}, g); }
    g.setAttribute('aria-valuenow', hand); g.classList.toggle('naya', !touched); }
  function wire(p) { let off = 0; const at = ev => { const m = p.svg.getScreenCTM().inverse(), q = new DOMPoint(ev.clientX, ev.clientY).matrixTransform(m), h = S.k.haath, a = S.done[h.par], along = h.taraf === 'X', want = ((along ? q.x : q.y) - (along ? a.x : a.y)) / a.size - (along ? (h.pakad || [0, 0])[0] : (h.pakad || [0, 0])[1]) / a.size, F = x => a.on[h.taraf](h.ulta ? -x : x);
      let lo = now().hal.se, hi = now().hal.tak; const up = F(hi) > F(lo); for (let i = 0; i < 40; i++) { const m2 = (lo + hi) / 2; if ((F(m2) < want) === up) lo = m2; else hi = m2; } return (lo + hi) / 2; };
    p.svg.addEventListener('pointerdown', ev => { if (phase === 'chalta') return; const [x, y] = spot(), m = p.svg.getScreenCTM(), dx = ev.clientX - (m.a * x + m.e), dy = ev.clientY - (m.d * y + m.f); if (Math.hypot(dx, dy) > 58) return; ev.preventDefault(); back(); held = true; touched = true; off = at(ev) - hand; try { p.svg.setPointerCapture(ev.pointerId); } catch (e) {} });
    p.svg.addEventListener('pointermove', ev => { if (!held) return; const v = snap(at(ev) - off); if (v !== hand) { hand = v; paint(0); } });
    for (const n of ['pointerup', 'pointercancel']) p.svg.addEventListener(n, () => { held = false; });
    p.grip.addEventListener('keydown', ev => { const by = S.k.haath.kadam || (now().hal.tak - now().hal.se) / 100, way = {ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1, PageUp: 10, PageDown: -10}[ev.key]; if (way && phase !== 'chalta') { ev.preventDefault(); back(); touched = true; hand = snap(hand + way * by); paint(0); } if (ev.key === 'Enter') { ev.preventDefault(); chalo(); } }); }
  function back() { if (phase === 'dekho') { phase = 'socho'; bhoot = null; bolo(null); buttons(); } }
  // ---- what he sets is no place in the scene: a slider under it
  function patti() { const B = $('chunav'), h = S.k.haath, box = document.createElement('div'), q = document.createElement('p'), r = document.createElement('input'), o = document.createElement('output'), H = now().hal; B.textContent = ''; box.className = 'ch patti'; q.id = 'ch0'; put(q, h.kya); Object.assign(r, {type: 'range', min: H.se, max: H.tak, step: h.kadam || (H.tak - H.se) / 200}); r.setAttribute('aria-labelledby', 'ch0');
    r.oninput = () => { if (phase === 'chalta' || won()) return; back(); touched = true; hand = snap(+r.value); paint(0); buttons(); }; box.append(q, r, o); B.appendChild(box); S.patti = r; }
  // ---- he says how the world is, by choosing: his world runs, the true one beside it, faint
  function vikalp() { const B = $('chunav'), K = S.k; B.textContent = ''; const e = D.bare(S.d, now().maan); K.chunav.forEach((c, i) => { const box = document.createElement('div'), q = document.createElement('p'), row = document.createElement('div'); box.className = 'ch'; q.id = 'ch' + i; put(q, said(c.kya, e)); row.setAttribute('role', 'radiogroup'); row.setAttribute('aria-labelledby', q.id);
      for (const j of now().kram[i]) { const b = document.createElement('button'); b.type = 'button'; b.setAttribute('role', 'radio'); b.dataset.i = i; b.dataset.j = j; b.classList.toggle('chinh', /^[^a-z]{1,2}$/i.test(c.vikalp[j].kahe.en)); put(b, said(c.vikalp[j].kahe, e)); b.onclick = () => chuno(i, j); row.appendChild(b); } box.append(q, row); B.appendChild(box); }); chune(); }
  function chune() { for (const b of document.querySelectorAll('#chunav button')) { b.setAttribute('aria-checked', String(pick[+b.dataset.i] === +b.dataset.j)); b.disabled = phase === 'chalta'; } }
  function chuno(i, j) { if (phase === 'chalta' || won()) return; back(); pick[i] = j; touched = true; buttons(); paint(0); }
  const won = () => phase === 'dekho' && $('bol').classList.contains('jeet');
  function chalao2() { if (!pura()) return; const true_ = D.wahi(pick, now().sahi); run = D.chalao(S.d, maan()); bhoot = true_ ? null : {run: D.chalao(S.d, now().maan), lines: D.rekhaen(S.d, S.k, now().maan)}; lines = D.rekhaen(S.d, S.k, maan()); phase = 'chalta'; bolo(null); buttons();
    const T = Math.max(run.T, bhoot ? bhoot.run.T : 0), dur = REDUCED ? 400 : T >= 2.2 && T <= 5.5 ? T * 1000 : T < 2.2 ? 2600 : 5000, t0 = performance.now();
    const go = t => { const u = Math.min(1, Math.max(0, (t - t0) / dur)); if (u >= 1) phase = 'dekho'; paint(u); if (u < 1) frame = requestAnimationFrame(go); else ant2(true_); }; cancelAnimationFrame(frame); frame = requestAnimationFrame(go); }
  function ant2(true_) { const soch = true_ ? '' : D.chunaSoch(now().soch, pick), s = (S.k.soch || []).find(x => x.id === soch), kya = true_ ? 'jeet' : s ? 'soch' : 'galat', e = Object.assign({}, run.ant, {s: 1, chala: 1, pakka: 1}); tries += true_ ? 0 : 1;
    log.push({step: S.d.id + '/' + S.k.id, at: S.at, pick: pick.slice(), kya, soch, hints}); if (true_) S.jeeta++; bolo(kya, said(true_ ? S.k.jeet : s ? s.kahe : S.k.alag, e)); buttons(); }
  function chalo() { if (phase === 'chalta') return; if (S.k.chunav) return chalao2(); const N = D.natija(S.d, S.k, now().maan, hand), T = N.run.T, dur = REDUCED ? 400 : T >= 2.2 && T <= 5.5 ? T * 1000 : T < 2.2 ? 2600 : 5000, t0 = performance.now(); run = N.run; phase = 'chalta'; bhoot = null; bolo(null); buttons();
    const go = t => { const u = Math.min(1, Math.max(0, (t - t0) / dur)); if (u >= 1) phase = 'dekho'; paint(u); if (u < 1) frame = requestAnimationFrame(go); else ant(N); }; cancelAnimationFrame(frame); frame = requestAnimationFrame(go); }
  function ant(N) { const q = now(), r = D.pehchano(S.k, q.hal, q.soch, hand), kya = N.jeet ? 'jeet' : r.kya === 'jeet' ? 'paas' : r.kya, s = (S.k.soch || []).find(x => x.id === r.soch); tries += kya === 'jeet' || kya === 'paas' ? 0 : 1;
    log.push({step: S.d.id + '/' + S.k.id, at: S.at, hand, kya, soch: r.soch, hints}); const side = N.kami < 0 ? 'kam' : 'zyada', e = Object.assign({}, N.run.ant, {s: 1, chala: 1, pakka: 1});
    if (kya === 'jeet') { S.jeeta++; bolo('jeet', said(S.k.jeet, e)); } else if (kya === 'soch') { const m = D.sochMein(S.d, maan(), s); bhoot = {run: D.chalao(S.d, m), lines: D.rekhaen(S.d, S.k, now().maan, s)}; bolo('soch', said(s.kahe, e)); paint(1); }
    else if (kya === 'paas') bolo('paas', {en: 'Very near! Move it a hair.', hi: 'Bahut paas! Zara sa khiskao.'}, said(S.k[side], e)); else bolo('galat', said(S.k[side], e));
    buttons(); }
  // a number that is a word to him (air: on, plus is: up) is said by its word
  const bolna = (e, q) => { const o = Object.assign({}, e); for (const n in S.d.maan) { const w = S.d.maan[n].shabd; if (w && w[String(o[n])]) o[n] = w[String(o[n])][q]; } return o; };
  const said = (x, e) => ({en: thWords(x.en, bolna(e, 'en')), hi: thWords(x.hi, bolna(e, 'hi'))});
  function put(el, x) { el.textContent = ''; const a = document.createElement('b'), b = document.createElement('span'); a.textContent = x.en; b.textContent = x.hi; el.append(a); if (x.hi !== x.en) el.append(b); }
  function bolo(kind, x) { const b = $('bol'); b.className = kind ? 'on ' + kind : ''; if (kind) put(b, x); else b.textContent = ''; }
  function buttons() { const won = phase === 'dekho' && $('bol').classList.contains('jeet'); $('chalao').hidden = won; $('chalao').disabled = phase === 'chalta' || !pura(); if (S.k.chunav) chune(); $('madad').hidden = won || phase === 'chalta' || hints > S.k.madad.length; $('nayi').hidden = !won; $('aage').hidden = !(won && step.indexOf(S) < step.length - 1); $('dobara').hidden = !(won && step.indexOf(S) === step.length - 1); }
  function madad() { if (S.k.chunav) { const M = S.k.madad, e = D.bare(S.d, now().maan); back(); if (hints < M.length) bolo('madad', said(M[hints], Object.assign({}, D.chalao(S.d, now().maan).ant, e))); else { pick = now().sahi.slice(); paint(0); bolo('madad', {en: 'It is so. Run it and see why; then a new one is yours.', hi: 'Aisa hai. Chalao aur dekho kyun; phir nayi sthiti tumhari.'}); } hints++; buttons(); return; }
    const e = Object.assign(D.bare(S.d, now().maan), {[S.k.haath.naam]: hand}), M = S.k.madad; Object.assign(e, D.chalao(S.d, Object.assign({}, now().maan, {[S.k.haath.naam]: beech()})).ant, {[S.k.haath.naam]: hand}); back();
    if (hints < M.length) bolo('madad', said(M[hints], e)); else { hand = snap(beech()); paint(0); bolo('madad', {en: 'This is the place. Run it and see why; then a new one is yours.', hi: 'Jagah yeh hai. Chalao aur dekho kyun; phir nayi sthiti tumhari.'}); } hints++; buttons(); }
  const beech = () => { const H = now().hal; return H.beech != null ? H.beech : (H.jeet[0][0] + H.jeet[0][1]) / 2; };
  function sthiti() { const K = S.k; pick = (K.chunav || []).map(() => null); if (K.haath) hand = snap(thNum(K.haath.shuru, D.bare(S.d, now().maan))); phase = 'socho'; hints = 0; tries = 0; bhoot = null; lines = D.rekhaen(S.d, K, now().maan); run = D.chalao(S.d, maan()); const e = Object.assign({}, run.ant); put($('lakshya'), said(K.kahe, e));
    const J = $('jaankari'); J.textContent = ''; for (const x of K.jaankari || []) { if (x.jab != null && !thNum(x.jab, e)) continue; const li = document.createElement('span'), w = said(x, e); li.textContent = w.en; li.title = w.hi; J.appendChild(li); } bolo(null); S.patti = null; if (K.chunav) vikalp(); else if (K.haath.taraf === 'S') patti(); buttons(); paint(0); }
  function shuru(i) { S = step[i]; touched = false; build(); $('naam').textContent = [S.d.naam.en, PACK.kicker].filter(Boolean).join(' · '); document.querySelectorAll('#raasta button').forEach((b, j) => { b.classList.toggle('ab', j === i); b.classList.toggle('ho', step[j].jeeta > 0); if (j === i) { const r = b.parentNode; r.scrollLeft = b.offsetLeft - r.offsetLeft - (r.clientWidth - b.offsetWidth) / 2; } }); sthiti(); }
  function nayi() { S.at = (S.at + 1) % S.list.length; touched = true; sthiti(); }
  $('chalao').onclick = chalo; $('madad').onclick = madad; $('nayi').onclick = nayi; $('aage').onclick = () => shuru(step.indexOf(S) + 1); $('dobara').onclick = () => shuru(0);
  const R = $('raasta'); step.forEach((s, i) => { const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', s.d.naam.en + ' ' + (s.j + 1)); if (!s.j) b.className = 'pehla'; b.textContent = i + 1; b.onclick = () => { if (phase !== 'chalta') shuru(i); }; R.appendChild(b); });
  addEventListener('resize', () => { if (S) paint(phase === 'dekho' ? 1 : 0); });
  shuru(Math.max(0, Math.min(step.length - 1, (+(location.hash.slice(1)) || 1) - 1)));
})();
