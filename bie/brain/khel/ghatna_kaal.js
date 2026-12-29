// A diary (bie/brain/saancha/ghatna.py) made ready to be looked at, at any moment: where each thing is, what each part does, where each cart
// stands and for what it waits. Nothing is decided here; it only reads what was written.
window.Kaal = class {
  constructor(run, game) { this.run = run; this.game = game; this.T = run.T; this.seg = {}; this.kaamF = {}; this.gaadi = {}; const open = {}, put = (n, s) => (this.seg[n] = this.seg[n] || []).push(s), end = (n, t) => { if (open[n]) { open[n].b = t; delete open[n]; } };
    const rest = (n, a, key, slot) => { const s = {a, b: Infinity, k: 'jagah', key, slot}; open[n] = s; put(n, s); }, bed = (n, a, f, g, seat) => { const s = {a, b: Infinity, k: 'bed', f, g, seat}; open[n] = s; put(n, s); };
    for (const [n, key, slot] of run.shuru) rest(n, -1, key, slot);
    for (const h of game.hisse) { this.kaamF[h.id] = []; if (h.gaadi) this.gaadi[h.id] = Array.from({length: h.gaadi.kitni}, () => ({ev: [], at: []})); }
    const todo = []; for (const e of run.kaam) todo.push([e.t0, 1, e]), ['do', 'laad', 'utaar'].includes(e.k) && todo.push([e.t1, 0, e]); todo.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
    for (const [t, first, e] of todo) {
      if (first) { if (e.f && this.kaamF[e.f] && e.k === 'kaam') this.kaamF[e.f].push(e); if (e.f && this.gaadi[e.f] && e.g != null) this.gaadi[e.f][e.g].ev.push(e);
        if (e.k === 'kaam') { const made = e.bana.map(r => r[0]), late = at => e.ruki && at > e.ruki[0] ? at + e.ruki[1] - e.ruki[0] + .05 : at, held = (n, s) => { s.b = Infinity; open[n] = s; put(n, s); };       // in its hands till it gives it on
          for (const [n, key, slot] of e.liya) { end(n, t); const i = made.indexOf(n), s = {a: t, b: t + 1.3, k: 'le', e, se: [key, slot], i, of: made.length}; if (i >= 0) held(n, s); else put(n, s); } e.bana.forEach(([n, key, at], i) => { if (!e.liya.some(r => r[0] === n)) held(n, {a: late(at), k: 'haath', e, i, of: made.length}); }); }
        else if (e.k === 'do') { end(e.nag, t); put(e.nag, {a: t, b: e.t1, k: 'do', e}); }
        else if (e.k === 'laad' || e.k === 'utaar') { end(e.nag, t); put(e.nag, {a: t, b: e.t1, k: e.k, e}); }
        else if (e.k === 'aaya') rest(e.nag, t, e.key, e.slot); else if (e.k === 'haath') { if (e.gaya) { end(e.nag, t); put(e.nag, {a: t, b: t + .6, k: 'kharch', key: e.key, slot: e.slot}); } else { put(e.nag, {a: t - .55, b: t, k: 'gira', key: e.key, slot: e.slot}); rest(e.nag, t, e.key, e.slot); } } else if (e.k === 'kharch') { end(e.nag, t); put(e.nag, {a: t, b: e.t1, k: 'kharch', key: e.key, slot: e.slot}); } }
      else if (e.k === 'laad') bed(e.nag, t, e.f, e.g, e.seat); else rest(e.nag, t, e.key, e.slot); }
    for (const f in this.gaadi) for (const v of this.gaadi[f]) { let kahan = 'A', a = 0; for (const e of v.ev) { if (e.k === 'jaana') { v.at.push({kahan, a, b: e.t0}); kahan = 'B'; a = e.t1; } if (e.k === 'lautna') { v.at.push({kahan, a, b: e.t0}); kahan = 'A'; a = e.t1; } } v.at.push({kahan, a, b: Infinity}); }
    this.nags = Object.keys(this.seg).map(Number); }
  static u(e, t) { let off = 0, all = 0; if (e.ruki) { const [p, q] = e.ruki; all = q - p + .05; off = t <= p ? 0 : Math.min(t, q + .05) - p; } return Math.max(0, Math.min(1, (t - e.t0 - off) / Math.max(.01, e.t1 - e.t0 - all))); }
  // the same for a picture: what was stopped on its way is still in hand. A thing taken up has left its place, one brought has not come to it, as the diary counts them
  static haath(e, t, uthi = .5, rakhi = .5) { const u = Kaal.u(e, t); if (!e.ruki) return u; const r = Kaal.u(e, e.ruki[0]), q = e.k === 'laad' ? Math.max(r, uthi) : e.k === 'utaar' ? Math.min(r, rakhi) : r; return u <= r ? (r > 0 ? u * q / r : q) : q + (u - r) * (1 - q) / Math.max(1e-6, 1 - r); }
  kahan(n, t) { const s = this.seg[n]; for (let i = s.length - 1; i >= 0; i--) if (t >= s[i].a) return t < s[i].b ? s[i] : null; return null; }
  pichhla(n, s) { const q = this.seg[n], i = q.indexOf(s); return i > 0 && q[i - 1].i >= 0 ? q[i - 1] : null; }
  kaam(f, t) { const r = this.kaamF[f] || []; for (let i = r.length - 1; i >= 0; i--) if (r[i].t0 <= t) return t < r[i].t1 ? {e: r[i], u: Kaal.u(r[i], t)} : null; return null; }
  ruk(f, t, g) { for (const [a, b, why, who] of this.run.ruka[f] || []) if (t >= a && (t < b || b >= this.T - .01) && (g == null || who === g || who == null)) return {why, a}; return null; }
  gaadiPar(f, g, t) { const v = this.gaadi[f][g]; let e = null; for (const x of v.ev) if (x.t0 <= t) e = x; else break; const at = v.at.find(p => t >= p.a && t < p.b), chal = e && t < e.t1 ? e : null;
    if (chal && (chal.k === 'jaana' || chal.k === 'lautna')) return {kya: chal.k, u: Kaal.u(chal, t), e: chal, q: 0}; const here = at ? at.kahan : 'B'; let q = 0; this.gaadi[f].forEach((w, i) => { if (i === g) return; const o = w.at.find(p => t >= p.a && t < p.b); if (o && o.kahan === here && (o.a < (at ? at.a : 0) || (o.a === (at ? at.a : 0) && i < g))) q++; });
    return {kya: here, u: chal ? Kaal.u(chal, t) : 0, e: chal, q, se: at ? at.a : 0}; }
  bed(f, g, t) { const out = []; for (const n of this.nags) { const s = this.kahan(n, t); if (s && s.k === 'bed' && s.f === f && s.g === g) out[s.seat] = n; } return out; }
  ginti(key, t) { let n = 0; for (const i of this.nags) { const s = this.kahan(i, t); if (s && s.k === 'jagah' && s.key === key) n++; } return n; }
};
