// Jaal in the browser (bie/brain/saancha/jaal.py, bie.jaal/1): the same pieces, the same one step for each, the same answers, so that a
// child's own change runs here and now. A form is checked in Python before it comes to a page; here it is only run. Nothing knows a subject.
(function (root) {
  'use strict';
  const FRAME = 600, KAM = 160, ZYADA = 4000, PAAS = 0.003;
  const galat = s => { throw new Error(s); };
  const line = (p, x) => { if (x <= p[0][0]) return p[0][1]; for (let i = 1; i < p.length; i++) if (x <= p[i][0]) return p[i - 1][1] + (p[i][1] - p[i - 1][1]) * (x - p[i - 1][0]) / (p[i][0] - p[i - 1][0]); return p[p.length - 1][1]; };
  const round = x => { const f = Math.floor(x), d = x - f; return d > 0.5 || d === 0.5 && f % 2 ? f + 1 : f; };      // as Python rounds: a half goes to the even one
  const after = (a, v) => { let lo = 0, hi = a.length; while (lo < hi) { const m = lo + hi >> 1; if (v < a[m]) hi = m; else lo = m + 1; } return lo; };
  const biggest = a => { let m = 0; for (const v of a) { const w = Math.abs(v); if (w > m) m = w; } return m; };
  const kism = r => 'gehrai' in r || 'tanaav' in r || 'ghanatva' in r ? 'lehar' : 'K' in r || 'phail' in r ? 'behav' : 'badhna' in r ? 'badhat' : 'bhaar';

  function parat(m, r, a, b) {
    if ('gehrai' in r) {
      const deep = Array.isArray(r.gehrai) ? r.gehrai : [[a, r.gehrai], [b, r.gehrai]], h = x => line(deep, x), fine = new Set(deep.map(p => p[1])).size === 1 ? 1 : 2000, xs = [], clock = [0];
      for (let i = 0; i <= fine; i++) xs.push(a + (b - a) * i / fine);
      for (let i = 0; i < fine; i++) clock.push(clock[i] + (xs[i + 1] - xs[i]) / Math.sqrt(r.g * h((xs[i] + xs[i + 1]) / 2)));
      return {a, b, samay: clock[fine], h, z: x => 1 / Math.sqrt(r.g * h(x)), kahan: part => { const t = part * clock[fine], i = Math.min(Math.max(after(clock, t) - 1, 0), fine - 1); return xs[i] + (xs[i + 1] - xs[i]) * (t - clock[i]) / (clock[i + 1] - clock[i]); }};
    }
    const stiff = 'tanaav' in r ? r.tanaav : 'dabaav' in r ? r.gamma * r.dabaav : 'Y' in r ? r.Y : 'B' in r ? r.B : r.G;
    const mass = 'tanaav' in r ? ('bhaar_m' in r ? r.bhaar_m : m.bhaar / m.hisse[m.hisse.length - 1].tak) : r.ghanatva;
    return {a, b, samay: stiff ? (b - a) / Math.sqrt(stiff / mass) : 0, h: null, z: () => Math.sqrt(stiff * mass), kahan: part => a + (b - a) * part};
  }
  function tukde(m) {
    let a = 0; const layers = m.hisse.map(r => { const w = parat(m, r, a, r.tak); a = r.tak; return w; }), moving = layers.filter(w => w.samay);
    if (!moving.length) galat('no stretch can carry a wave');
    const whole = moving.reduce((s, w) => s + w.samay, 0), pushes = m.sire.filter(e => e.der).map(e => e.der).concat(m.sire.filter(e => e.baar).map(e => 1 / e.baar)), push = pushes.length ? Math.min(...pushes) : whole;
    const want = Math.max(KAM, Math.floor(whole / push * 40) + 1); if (want > ZYADA) galat('the push is too short for a thing this long');
    let best = null;
    for (let n = want; n <= Math.min(2 * want, ZYADA); n++) { const dt = whole / n, cut = moving.map(w => Math.max(1, round(w.samay / dt))), off = Math.max(...cut.map((c, i) => Math.abs(c * dt / moving[i].samay - 1)));
      if (!best || off < best.off - 1e-12) best = {off, dt, cut}; if (off <= PAAS) break; }
    const g = {x: [0], z: [], gehrai: [], dt: best.dt, farq: best.off}; let k = 0;
    for (const w of layers) { const many = w.samay ? best.cut[k++] : Math.max(1, round((w.b - w.a) / (moving[0].b - moving[0].a) * best.cut[0]));
      for (let i = 0; i < many; i++) { const mid = w.kahan((i + 0.5) / many); g.x.push(w.kahan((i + 1) / many)); g.z.push(w.z(mid)); g.gehrai.push(w.h ? w.h(mid) : 0); } }
    g.n = g.z.length; return g;
  }
  const dhakka = (e, t) => 'baar' in e ? e.kitna * Math.sin(2 * Math.PI * e.baar * t) : t > 0 && t < e.der ? e.kitna * Math.sin(Math.PI * t / e.der) ** 2 : 0;

  function lehar(m) {
    const g = tukde(m), {n, z, dt} = g, [left, right] = m.sire, ring = left.kya === 'gol', steps = Math.max(2, Math.floor(m.T / dt + 0.999999)), pts = (m.shuru || {}).points;
    const deep = new Float64Array(n + 1).fill(1); if (g.gehrai[0]) { deep[0] = g.gehrai[0]; deep[n] = g.gehrai[n - 1]; for (let j = 1; j < n; j++) deep[j] = (g.gehrai[j - 1] + g.gehrai[j]) / 2; }
    const now = Float64Array.from(g.x, (x, j) => pts ? line(pts, x) * deep[j] : 0), on = new Float64Array(n + 1), back = new Float64Array(n + 1); if (ring) now[n] = now[0];
    for (let j = 1; j < n; j++) { const s = z[j - 1] + z[j]; if (s) { on[j] = 2 * z[j] / s; back[j] = 2 * z[j - 1] / s; } }
    const sides = [[left, 0, 1, 0], [right, n, n - 1, n - 1]];
    const ends = (row, t, was, older) => { for (const [e, j, near, k] of sides) row[j] = e.kya === 'dhakka' ? dhakka(e, t) * deep[j] : e.kya === 'bandha' ? 0 : e.kya === 'sokhta' ? was[near] : z[k] ? 2 * was[near] - older[j] : 0; };
    const step = (was, older, t) => { const row = new Float64Array(n + 1); for (let j = 1; j < n; j++) if (on[j] || back[j]) row[j] = on[j] * was[j + 1] + back[j] * was[j - 1] - older[j];
      if (ring) row[0] = row[n] = 2 / (z[0] + z[n - 1]) * (z[0] * was[1] + z[n - 1] * was[n - 1]) - older[0]; else ends(row, t, was, older); return row; };
    if (!ring) for (const [e, j] of sides) if (e.kya === 'bandha' || e.kya === 'dhakka') now[j] = 0;
    const first = step(now, new Float64Array(n + 1), dt).map(v => v / 2);
    if (!ring) { const o = new Float64Array(n + 1); if (left.kya === 'khula') o[0] = now[1]; if (right.kya === 'khula') o[n] = now[n - 1]; ends(first, dt, now, o); for (const [e, j, near] of sides) if (e.kya === 'sokhta') first[j] = (now[j] + now[near]) / 2; }
    const rows = [now, first]; for (let s = 2; s <= steps; s++) rows.push(step(rows[s - 1], rows[s - 2], s * dt));
    const run = {model: m, kism: 'lehar', x: g.x, t: rows.map((_, s) => s * dt), u: rows, tukde: g, dt};
    if (g.gehrai[0]) { run.beha = rows; run.u = rows.map(r => r.map((v, j) => v / deep[j])); } return run;
  }
  function behav(m) {
    const rows = m.hisse, L = rows[rows.length - 1].tak, x = [0], give = [], hold = []; let a = 0;
    for (const r of rows) { const many = Math.max(8, round(80 * (r.tak - a) / L)), dx = (r.tak - a) / many, [k, c] = 'K' in r ? [r.K * r.area, r.garmi_m3 * r.area] : [r.phail, 1]; for (let i = 0; i < many; i++) { x.push(a + (i + 1) * dx); give.push(k / dx); hold.push(c * dx); } a = r.tak; }
    const n = give.length, cap = x.map((_, j) => ((j ? hold[j - 1] : 0) + (j < n ? hold[j] : 0)) / 2), start = m.shuru || {}, held = {}; let u = Float64Array.from(x, v => start.points ? line(start.points, v) : start.kitna || 0);
    m.sire.forEach((e, i) => { if (e.kya === 'bandha') { held[i ? n : 0] = 1; u[i ? n : 0] = e.kitna; } });
    const rate = u => u.map((v, j) => held[j] ? 0 : ((j ? give[j - 1] * (u[j - 1] - v) : 0) - (j < n ? give[j] * (v - u[j + 1]) : 0)) / cap[j]);
    const solve = (rhs, h) => { const c = new Float64Array(n + 1), d = new Float64Array(n + 1); for (let j = 0; j <= n; j++) { if (held[j]) { d[j] = rhs[j]; continue; } const lo = j ? h * give[j - 1] / cap[j] : 0, hi = j < n ? h * give[j] / cap[j] : 0, den = 1 + lo + hi - lo * (j ? c[j - 1] : 0); c[j] = hi / den; d[j] = (rhs[j] + lo * (j ? d[j - 1] : 0)) / den; } for (let j = n - 1; j >= 0; j--) d[j] += c[j] * d[j + 1]; return d; };
    const dt = m.T / FRAME, out = [u], y = 1 - 1 / Math.SQRT2;
    for (let s = 0; s < FRAME; s++) { const k = rate(solve(u, y * dt)); u = solve(u.map((v, j) => v + (1 - y) * dt * k[j]), y * dt); out.push(u); }
    return {model: m, kism: 'behav', x, t: out.map((_, i) => i * dt), u: out, give, cap};
  }
  function bhaar(m) {
    const rows = m.hisse, dt = m.T / FRAME, edge = [0, ...rows.map(r => r.tak)], L = edge[rows.length], x = [0]; rows.forEach((r, i) => { const a = edge[i], b = edge[i + 1], many = Math.max(4, round(40 * (b - a) / L)); for (let k = 1; k <= many; k++) x.push(a + (b - a) * k / many); });
    const tilt = c => { const o = [c[0]]; for (const p of c.slice(1)) o.push([p[0], Math.max(p[1], o[o.length - 1][1] + 1e-9 * c[c.length - 1][1])]); return o.map(p => [p[1], p[0]]); };
    const top = rows.map(() => 0), stay = rows.map(() => 0), u = [], zor = [], bacha = []; let broke = null;
    for (let s = 0; s <= FRAME; s++) { let F = broke ? 0 : line(m.bhaar_pal, s * dt);
      let strain = rows.map((r, i) => { const stress = F / r.area, c = r.curve, Y = c ? c[1][1] / c[1][0] : r.Y;
        if (c && stress > top[i]) { top[i] = stress; const end = c[c.length - 1][1]; if (stress > end && (!broke || stress / end > broke.kitna)) broke = {i, t: s * dt, kitna: stress / end}; else stay[i] = Math.max(stay[i], line(tilt(c), stress) - stress / Y); } return stress / Y + stay[i]; });
      if (broke && F) { F = 0; strain = stay.slice(); }
      const whole = strain.reduce((q, e, i) => q + e * (edge[i + 1] - edge[i]), 0), gap = broke ? Math.max(0, (u.length ? u[s - 1][x.length - 1] : 0) - whole) : 0, at = broke ? (edge[broke.i] + edge[broke.i + 1]) / 2 : 1 / 0;
      u.push(x.map(v => strain.reduce((q, e, i) => q + e * Math.max(0, Math.min(v, edge[i + 1]) - edge[i]), 0) + (v > at ? gap : 0))); zor.push(F); bacha.push(stay.reduce((q, e, i) => q + e * (edge[i + 1] - edge[i]), 0)); }
    return {model: m, kism: 'bhaar', x, t: u.map((_, i) => i * dt), u, zor, bacha, toota: broke && {t: broke.t, hissa: rows[broke.i].id, kahan: (edge[broke.i] + edge[broke.i + 1]) / 2}};
  }
  function badhat(m) {
    const rows = m.hisse, L = rows[rows.length - 1].tak, dt = m.T / FRAME, x = [0], dar = [], u = []; let a = 0; for (const r of rows) { const many = Math.max(4, round(40 * (r.tak - a) / L)); for (let i = 0; i < many; i++) { x.push(a + (r.tak - a) * (i + 1) / many); dar.push(r.badhna); } a = r.tak; }
    for (let s = 0; s <= FRAME; s++) { const row = [0]; for (let j = 0; j < dar.length; j++) row.push(row[j] + (x[j + 1] - x[j]) * (Math.exp(dar[j] * s * dt) - 1)); u.push(row); }
    return {model: m, kism: 'badhat', x, t: u.map((_, i) => i * dt), u, dar};
  }
  const chalao = m => ({lehar, behav, bhaar, badhat})[kism(m.hisse[0])](m);

  // ---- ask it
  const kab = (r, t) => { const i = Math.min(Math.max(after(r.t, t) - 1, 0), r.t.length - 2); return [i, Math.min(Math.max((t - r.t[i]) / (r.t[i + 1] - r.t[i]), 0), 1)]; };
  const kahan = (r, x) => { const q = r.model.nishaan || {}; x = x in q ? q[x] : x; const i = Math.min(Math.max(after(r.x, x) - 1, 0), r.x.length - 2); return [i, (x - r.x[i]) / (r.x[i + 1] - r.x[i])]; };
  const par = (r, x, t) => { const [i, a] = kab(r, t), [k, b] = kahan(r, x), f = w => (1 - b) * w[k] + b * w[k + 1]; return (1 - a) * f(r.u[i]) + a * f(r.u[i + 1]); };
  const dhaal = (r, x, t, u = r.u) => { const [i, a] = kab(r, t), [k] = kahan(r, x), lo = Math.max(k - 1, 0), hi = Math.min(k + 2, r.x.length - 1), f = w => (w[hi] - w[lo]) / (r.x[hi] - r.x[lo]); return (1 - a) * f(u[i]) + a * f(u[i + 1]); };
  const samay = (r, x) => { const [k, b] = kahan(r, x); return r.u.map(w => (1 - b) * w[k] + b * w[k + 1]); };
  function pahunch(r, x) { const y = samay(r, x).map(Math.abs), top = biggest(y); let i = 1; while (i < y.length && !(y[i] > 0.3 * top && (i + 1 === y.length || y[i + 1] <= y[i]))) i++; if (!top || i + 1 >= y.length) galat('it does not come there in this run');
    const half = y[i] / 2; let j = i; while (!(y[j - 1] < half && half <= y[j])) j--; return r.t[j - 1] + (half - y[j - 1]) / (y[j] - y[j - 1]) * (r.t[j] - r.t[j - 1]); }
  function nikalo(r, p) {
    const at = v => { const q = r.model.nishaan || {}; return v in q ? q[v] : v; }, x = p.kahan, t = p.t, end = r.x[r.x.length - 1];
    switch (p.kya) {
      case 'jagah': case 'matra': return par(r, x, t);
      case 'chaal': { const d = r.kism === 'lehar' ? r.dt : r.t[r.t.length - 1] / 2000, a = Math.max(t - d, 0), b = Math.min(t + d, r.t[r.t.length - 1]); return (par(r, x, b) - par(r, x, a)) / (b - a); }
      case 'khinchaav': return dhaal(r, x, t);
      case 'satah': return -dhaal(r, x, t, r.beha);
      case 'bahaav': { const [i, a] = kab(r, t), [k] = kahan(r, x), f = w => r.give[k] * (w[k] - w[k + 1]); return (1 - a) * f(r.u[i]) + a * f(r.u[i + 1]); }
      case 'pahunch': return pahunch(r, x);
      case 'raftaar': return (at(p.tak) - at(p.se)) / (pahunch(r, p.tak) - pahunch(r, p.se));
      case 'sabse': return samay(r, x).reduce((m, v, i) => r.t[i] >= (p.t_se || 0) && Math.abs(v) > Math.abs(m) ? v : m, 0);
      case 'lambai': return end + par(r, end, t);
      case 'badha': return par(r, end, t);
      case 'bacha': { const [i, a] = kab(r, t); return (1 - a) * r.bacha[i] + a * r.bacha[i + 1]; }
      case 'toota': return r.toota ? r.toota.t : galat('it does not break in this run');
      default: return galat('kya: ' + p.kya + ' is asked in Python only');
    }
  }
  function agar(m, badlav) { const o = JSON.parse(JSON.stringify(m)); for (const path in badlav) { const way = path.split('.'), last = way.pop(); way.reduce((h, k) => h[k], o)[last] = badlav[path]; } delete o.gawaah; return o; }
  function sawaal(m, badlav, puch, barabar = 0.02) { const a = nikalo(chalao(m), puch), b = nikalo(chalao(agar(m, badlav)), puch), top = Math.max(Math.abs(a), Math.abs(b));
    return {pehle: a, baad: b, sahi: a * b < 0 && Math.min(Math.abs(a), Math.abs(b)) > 0.05 * top ? 'ulta' : Math.abs(Math.abs(a) - Math.abs(b)) <= barabar * top ? 'wahi' : Math.abs(b) > Math.abs(a) ? 'zyada' : 'kam'}; }
  const Jaal = {chalao, nikalo, agar, sawaal};
  if (typeof module !== 'undefined' && module.exports) module.exports = Jaal; else root.Jaal = Jaal;
})(typeof window !== 'undefined' ? window : globalThis);
