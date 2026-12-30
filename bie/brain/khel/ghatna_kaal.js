// A diary (bie/brain/saancha/ghatna.py) made ready to be looked at, at any moment: where each thing is, what each part does, where each cart
// stands and for what it waits. Nothing is decided here; it only reads what was written.
window.Kaal = class {
  constructor(run, game) { this.run = run; this.game = game; this.T = run.T; for (const e of run.kaam) if (e.ruki) e.ant = e.ruki[1] >= run.T - .01; this.seg = {}; this.kaamF = {}; this.gaadi = {}; const open = {}, put = (n, s) => (this.seg[n] = this.seg[n] || []).push(s), end = (n, t) => { if (open[n]) { open[n].b = t; delete open[n]; } };
    const rest = (n, a, key, slot) => { const s = {a, b: Infinity, k: 'jagah', key, slot}; open[n] = s; put(n, s); }, bed = (n, a, f, g, seat) => { const s = {a, b: Infinity, k: 'bed', f, g, seat}; open[n] = s; put(n, s); };
    for (const [n, key, slot] of run.shuru) rest(n, -1, key, slot);
    for (const h of game.hisse) { this.kaamF[h.id] = []; if (h.gaadi) this.gaadi[h.id] = Array.from({length: h.gaadi.kitni}, () => ({ev: [], at: []})); }
    const todo = []; for (const e of run.kaam) todo.push([e.t0, 1, e]), ['do', 'laad', 'utaar'].includes(e.k) && todo.push([e.t1, 0, e]); todo.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
    for (const [t, first, e] of todo) {
      if (first) { if (e.f && this.kaamF[e.f] && e.k === 'kaam') this.kaamF[e.f].push(e); if (e.f && this.gaadi[e.f] && e.g != null) this.gaadi[e.f][e.g].ev.push(e);
        if (e.k === 'kaam') { const made = e.bana.map(r => r[0]), late = at => Kaal.baad(e, at - e.t0), held = (n, s) => { s.b = Infinity; open[n] = s; put(n, s); };       // in its hands till it gives it on
          for (const [n, key, slot] of e.liya) { end(n, t); const i = made.indexOf(n), s = {a: t, b: Kaal.baad(e, 1.3), k: 'le', e, se: [key, slot], i, of: made.length}; if (i >= 0) held(n, s); else put(n, s); } e.bana.forEach(([n, key, at], i) => { if (!e.liya.some(r => r[0] === n)) held(n, {a: late(at), k: 'haath', e, i, of: made.length}); }); }
        else if (e.k === 'do') { end(e.nag, t); put(e.nag, {a: t, b: e.t1, k: 'do', e}); }
        else if (e.k === 'laad' || e.k === 'utaar') { end(e.nag, t); put(e.nag, {a: t, b: e.t1, k: e.k, e}); }
        else if (e.k === 'aaya') rest(e.nag, t, e.key, e.slot); else if (e.k === 'haath') { if (e.gaya) { end(e.nag, t); put(e.nag, {a: t, b: t + .6, k: 'kharch', key: e.key, slot: e.slot}); } else { put(e.nag, {a: t - .55, b: t, k: 'gira', key: e.key, slot: e.slot}); rest(e.nag, t, e.key, e.slot); } } else if (e.k === 'kharch') { end(e.nag, t); put(e.nag, {a: t, b: e.t1, k: 'kharch', key: e.key, slot: e.slot}); } }
      else if (e.k === 'laad') bed(e.nag, t, e.f, e.g, e.seat); else rest(e.nag, t, e.key, e.slot); }
    for (const f in this.gaadi) for (const v of this.gaadi[f]) { let kahan = 'A', a = 0; for (const e of v.ev) { if (e.k === 'jaana') { v.at.push({kahan, a, b: e.t0}); kahan = 'B'; a = e.t1; } if (e.k === 'lautna') { v.at.push({kahan, a, b: e.t0}); kahan = 'A'; a = e.t1; } } v.at.push({kahan, a, b: Infinity}); }
    this.nags = Object.keys(this.seg).map(Number); }
  // one clock for all that is done in a turn: how many seconds of its own a turn has gone on (``chala``), while it was stopped none; the moment at which it comes to so many (``baad``); and what
  // share of the whole that is (``u``). Seconds of a turn are never had from the share: a turn that was stopped is as long as it was stopped, and the share knows nothing of that
  static tham(e) { return e.ruki ? e.ruki[1] - e.ruki[0] + (e.ant ? 0 : .05) : 0; }      // a stop that ends is written down one step of the diary (.05 s) before it goes on
  static chala(e, t) { const p = e.ruki ? e.ruki[0] : Infinity, all = Kaal.tham(e); return Math.max(0, Math.min(e.t1 - e.t0 - all, t - e.t0 - (t <= p ? 0 : Math.min(t - p, all)))); }
  static baad(e, s) { return e.t0 + s + (e.ruki && e.t0 + s > e.ruki[0] ? Kaal.tham(e) : 0); }
  static u(e, t) { return Math.max(0, Math.min(1, Kaal.chala(e, t) / Math.max(.01, e.t1 - e.t0 - Kaal.tham(e)))); }
  // the same for a picture: what was stopped on its way is still in hand. A thing taken up has left its place, one brought has not come to it, as the diary counts them
  static haath(e, t, uthi = .5, rakhi = .5) { const u = Kaal.u(e, t); if (!e.ruki) return u; const r = Kaal.u(e, e.ruki[0]), q = e.k === 'laad' ? Math.max(r, uthi) : e.k === 'utaar' ? Math.min(r, rakhi) : r; return u <= r ? (r > 0 ? u * q / r : q) : q + (u - r) * (1 - q) / Math.max(1e-6, 1 - r); }
  // how far a thing is on its way from its place into a worker's hands (``der``: s that this takes). One that was stopped as it was being taken has left its place, for the diary counts it no more there
  static le(e, t, der, uthi = .6) { const u = Math.min(1, Kaal.chala(e, t) / der); if (!e.ruki) return u; const r = Math.min(1, Kaal.chala(e, e.ruki[0]) / der); return r >= uthi || r >= 1 ? u : u <= r ? (r > 0 ? u * uthi / r : uthi) : uthi + (u - r) * (1 - uthi) / (1 - r); }
  kahan(n, t) { const s = this.seg[n]; for (let i = s.length - 1; i >= 0; i--) if (t >= s[i].a) return t < s[i].b ? s[i] : null; return null; }
  pichhla(n, s) { const q = this.seg[n], i = q.indexOf(s); return i > 0 && q[i - 1].i >= 0 ? q[i - 1] : null; }
  kaam(f, t) { const r = this.kaamF[f] || []; for (let i = r.length - 1; i >= 0; i--) if (r[i].t0 <= t) return t < r[i].t1 || r[i].haath && r[i].t1 >= this.T - .01 ? {e: r[i], u: Kaal.u(r[i], t)} : null; return null; }
  ruk(f, t, g) { for (const [a, b, why, who] of this.run.ruka[f] || []) if (t >= a && (t < b || b >= this.T - .01) && (g == null || who === g || who == null)) return {why, a}; return null; }
  gaadiPar(f, g, t) { const v = this.gaadi[f][g]; let e = null; for (const x of v.ev) if (x.t0 <= t) e = x; else break; const at = v.at.find(p => t >= p.a && t < p.b), chal = e && t < e.t1 ? e : null;
    if (chal && (chal.k === 'jaana' || chal.k === 'lautna')) return {kya: chal.k, u: Kaal.u(chal, t), e: chal, q: 0}; const here = at ? at.kahan : 'B'; let q = 0; this.gaadi[f].forEach((w, i) => { if (i === g) return; const o = w.at.find(p => t >= p.a && t < p.b); if (o && o.kahan === here && (o.a < (at ? at.a : 0) || (o.a === (at ? at.a : 0) && i < g))) q++; });
    return {kya: here, u: chal ? Kaal.u(chal, t) : 0, e: chal, q, se: at ? at.a : 0}; }
  bed(f, g, t) { const out = []; for (const n of this.nags) { const s = this.kahan(n, t); if (s && s.k === 'bed' && s.f === f && s.g === g) out[s.seat] = n; } return out; }
  ginti(key, t) { let n = 0; for (const i of this.nags) { const s = this.kahan(i, t); if (s && s.k === 'jagah' && s.key === key) n++; } return n; }
  // a small plate with a name or a word on it. ``room``: what is taken already ([x, y, w, h] in the world's measure): it moves up or down till it covers no other; one that may be left out (``chaho`` true) is not drawn where there is no room for it, ``chaho`` a list: the shifts to be tried, in its own heights
  static takhti(c, o, x, y, s, bg, fg, px, room, chaho) { const k = 1 / o.k, h = px * k * (o.bada || 1); c.font = `800 ${h}px Nunito,sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; const w = (Kaal.naapa[s] = Kaal.naapa[s] || (c.font = '800 100px Nunito,sans-serif', c.measureText(s).width / 100)) * h + h * .95; c.font = `800 ${h}px Nunito,sans-serif`; if (x < o.x - o.W / 2 * k - w * .3 || x > o.x + o.W / 2 * k + w * .3) return; const X = Math.max(o.x - o.W / 2 * k + w / 2 + 4 * k, Math.min(o.x + o.W / 2 * k - w / 2 - 4 * k, x)); if (room) { const y0 = y, par = Y => room.some(b => Math.abs(b[0] - X) < (b[2] + w) / 2 + 2 * k && Math.abs(b[1] - Y) < (b[3] || h * 1.56) / 2 + h * .8); y = (Array.isArray(chaho) ? chaho : chaho ? [0, -1.7, 1.7] : [0, -1.7, -3.4, 1.7, -5.1, -6.8, 3.4]).map(n => y0 + n * h).find(Y => !par(Y)); if (y == null) { if (chaho === true) return; y = y0; } room.push([X, y, w, h * 1.56]); } c.fillStyle = bg; c.beginPath(); c.roundRect(X - w / 2, y - h * .78, w, h * 1.56, h * .5); c.fill(); c.fillStyle = fg; c.fillText(s, X, y + h * .05); }
};
window.Kaal.naapa = {};
if (typeof document !== 'undefined' && document.fonts && document.fonts.ready) document.fonts.ready.then(() => { window.Kaal.naapa = {}; });      // measured before the letters had come: measured again
