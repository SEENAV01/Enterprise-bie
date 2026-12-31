// The sums of "draw the graph, and it goes as you drew" (bie/brain/rekha_khel.py): the same as Python's, held together by the tests.
const Rekha = (() => {
  // a line through its places of time: its height at a moment. On a velocity graph that is the velocity, and the place is the area under the
  // line so far; on a position graph (kya "x") it is the place, and the velocity is how steep the line is there
  const y = (k, V, t) => { const T = k.t, n = T.length; if (t <= T[0]) return V[0]; for (let i = 1; i < n; i++) if (t <= T[i]) return V[i - 1] + (V[i] - V[i - 1]) * (t - T[i - 1]) / (T[i] - T[i - 1]); return V[n - 1]; };
  const v = (k, V, t) => { if (k.kya !== 'x') return y(k, V, t); const n = k.t.length; for (let i = 1; i < n; i++) if (t < k.t[i] || i === n - 1) return (V[i] - V[i - 1]) / (k.t[i] - k.t[i - 1]); return 0; };
  const x = (k, V, t) => { if (k.kya === 'x') return y(k, V, t); let s = k.x0; const T = k.t; for (let i = 1; i < T.length; i++) { if (t <= T[i - 1]) break; const e = Math.min(t, T[i]), m = V[i - 1] + (V[i] - V[i - 1]) * (e - T[i - 1]) / (T[i] - T[i - 1]); s += (V[i - 1] + m) / 2 * (e - T[i - 1]); } return s; };
  const same = (k, a, b) => Math.abs(a - b) < k.kadam * .25;
  const jeet = (k, V) => V.every((a, i) => same(k, a, k.v[i]));
  const mean = (k, V, h) => (x(k, V, h.tak) - x(k, V, h.se)) / (h.tak - h.se);
  // the first stretch in which his line is not the true one, and how it differs there: what the screen then says of it
  function farq(k, V) {
    const n = k.hisse.findIndex(h => k.t.some((t, i) => t >= h.se - 1e-9 && t <= h.tak + 1e-9 && !same(k, V[i], k.v[i]))); if (n < 0) return null;
    const h = k.hisse[n], pal = k.t.findIndex((t, i) => t >= h.se - 1e-9 && !same(k, V[i], k.v[i])), a = [y(k, k.v, h.se), y(k, k.v, h.tak)], b = [y(k, V, h.se), y(k, V, h.tak)], s = z => same(k, z[0], z[1]) ? 0 : z[1] > z[0] ? 1 : -1, ma = mean(k, k.v, h), mb = mean(k, V, h);
    return {n, pal: k.t[pal], pal_tum: V[pal], pal_asli: k.v[pal], asli: a, tum: b, asli_x: x(k, k.v, h.tak) - x(k, k.v, h.se), tum_x: x(k, V, h.tak) - x(k, V, h.se), kism: ma * mb < 0 ? 'ulti' : h.kism === 'ruka' ? 'ruka' : s(a) !== s(b) ? 'dhalaan' : mb > ma ? 'zyada' : 'kam'};
  }
  // a whole line that is another thing's graph: the road drawn in place of the velocity; every way back drawn as a way forward
  function soch(k, V) {
    if (k.kya === 'x') { let s = 0; const gaya = k.v.map((q, i) => { if (i) s += Math.abs(q - k.v[i - 1]); return Math.min(k.v[0] + s, k.y[1]); }); return !jeet(k, V) && V.every((q, i) => Math.abs(q - gaya[i]) <= k.kadam * .6) ? 'doori' : ''; }      // how far it has gone in all, drawn in place of where it is
    const big = Math.max(...V.map(Math.abs)), near = (a, b, lim) => a.every((q, i) => Math.abs(q - b[i]) <= lim), P = k.t.map(t => x(k, k.v, t) - k.x0), far = Math.max(...P.map(Math.abs)); if (!big || !far) return '';
    if (near(V, k.v.map(Math.abs), k.kadam * .6) && !jeet(k, V)) return 'plus';
    const road = P.map(p => p * big / far), up = V.filter((q, i) => i && q > V[i - 1] + 1e-9).length;
    return up >= 2 && near(V, road, big * .17) && !near(k.v, road, big * .25) ? 'raasta' : '';
  }
  // a wrong idea about where it will be, made into a motion of its own: where that one would be, and how quick (the ends are Python's galat_jagah)
  function socha(k, idea, t) {
    const V = k.v, n = V.length - 1, X = q => x(k, V, q); if (idea === 'aakhri' || idea === 'pehla') { const q = V[idea === 'pehla' ? 0 : n]; return {x: k.x0 + q * t, v: q}; }
    if (idea === 'shuru') return {x: X(t) - k.x0, v: y(k, V, t)}; if (idea !== 'raasta') return {x: k.x0, v: 0};
    let s = 0; const way = X(k.t[n]) >= k.x0 ? 1 : -1; for (let i = 1; i <= n && k.t[i - 1] < t; i++) { const e = Math.min(t, k.t[i]), a = V[i - 1], b = y(k, V, e), d = e - k.t[i - 1]; s += a * b < 0 ? (a * a + b * b) / (Math.abs(a) + Math.abs(b)) / 2 * d : (Math.abs(a) + Math.abs(b)) / 2 * d; }      // it never comes back
    return {x: k.x0 + way * s, v: way * Math.abs(y(k, V, t))};
  }
  return {y, v, x, jeet, farq, soch, socha};
})();
if (typeof module !== 'undefined') module.exports = Rekha;
