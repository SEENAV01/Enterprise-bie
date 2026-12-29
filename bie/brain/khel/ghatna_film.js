// A film of a chain on the diary of its game (bie/brain/ghatna_film.py, bie.ghatna-film/1): which moment of the world stands at which moment of the
// film, where to look and which names stand were all worked out beforehand; here they are drawn. The raw film's page and the film player both use it.
// Nothing here knows a subject.
window.GHATNA_FILM = (g, F, PACK) => {
  const M = window.MANCH[g.duniya](g, PACK), KAAL = {}, kaal = r => KAAL[r] || (KAAL[r] = new window.Kaal(g.runs[r], g));
  // the world's clock over the film's: through every knot, never back, with no jerk at a knot (slopes after Fritsch and Carlson)
  const P = []; for (const [f, d, r] of F.gaanth) { const q = P[P.length - 1]; if (q && f - q[0] < .02) { q[1] = Math.max(q[1], d); q[2] = r; } else P.push([f, d, r]); } if (P.length < 2) P.push([P[0][0] + 1, P[0][1] + .45, P[0][2]]);
  const S = P.slice(1).map((p, i) => (p[1] - P[i][1]) / (p[0] - P[i][0])), T = P.map((_, i) => i === 0 ? S[0] : i === P.length - 1 ? S[i - 1] : S[i - 1] * S[i] <= 0 ? 0 : 2 / (1 / S[i - 1] + 1 / S[i]));
  function duniya(f) { let i = 0; while (i < P.length - 2 && P[i + 1][0] <= f) i++; const h = P[i + 1][0] - P[i][0], u = Math.max(0, Math.min(1, (f - P[i][0]) / h)), a = u * u * (3 - 2 * u), b = u * (1 - u) * (1 - u), e = u * u * (u - 1), late = Math.max(0, f - P[P.length - 1][0]) * .45; return {t: P[i][1] + (P[i + 1][1] - P[i][1]) * a + h * (T[i] * b + T[i + 1] * e) + late, r: f >= P[P.length - 1][0] ? P[P.length - 1][2] : P[i][2]}; }
  const naam = id => F.naye_naam[id] || (id[0] === '@' ? g.manch.jagah[id.slice(1)] && g.manch.jagah[id.slice(1)].naam : (g.hisse.find(h => h.id === id) || {}).naam);
  let cam = null, W = 0, H = 0;
  const jod = bs => bs.filter(Boolean).reduce((a, b) => a ? [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[2], b[2]), Math.max(a[3], b[3])] : b.slice(), null);
  function hadd(v) { const b = M.hadd || M.bounds, k = Math.max(W / (b[2] - b[0]), H / (b[3] - b[1]), v.k), hw = W / 2 / k, hh = H / 2 / k, mid = (a, lo, hi) => lo > hi ? (lo + hi) / 2 : Math.max(lo, Math.min(hi, a)); return {k, x: mid(v.x, b[0] + hw, b[2] - hw), y: mid(v.y, b[1] + hh, b[3] - hh)}; }
  // where to look: round what the word speaks of, with its name, clear of the line under it (``low``: how far down the picture is free)
  function nazar(row, K, t, low) { const at = id => (id[0] === '@' ? g.manch.jagah[id.slice(1)] : (g.manch.hisse || {})[id]) || {}, b = row && jod([...row.dekho.map(id => M.box(id, K, t)), ...row.dekho.map(at).filter(r => r.naam_at).map(r => [r.naam_at[0] - 4, r.naam_at[1] - 1.5, r.naam_at[0] + 4, r.naam_at[1] + 1.5]), ...row.nag.map(n => M.nagBox(n, K, t))]), q = M.bounds, all = q[2] - q[0]; if (!b) return hadd({k: W / all, x: (q[0] + q[2]) / 2, y: (q[1] + q[3]) / 2});
    const w = Math.max(b[2] - b[0], all * .3), h = Math.max(b[3] - b[1], all * .15), k = hadd({k: Math.min(W / (w * 1.5), low / (h * 1.5), M.sabse ? M.sabse(W, H) : 1e9), x: 0, y: 0}).k; return hadd({k, x: (b[0] + b[2]) / 2, y: (b[1] + b[3]) / 2 + (H - low) / 2 / k}); }
  // one moment of the film: ``dt`` seconds since the last picture (null: at once, no way of the eye), ``now`` for what only shimmers
  function paint(c, w, h, D, f, now, low, dt) { if (w !== W || h !== H) { W = w; H = h; cam = null; } const at = duniya(f), K = kaal(at.r); let i = -1; while (i < F.nazar.length - 1 && F.nazar[i + 1].a <= f) i++; const row = F.nazar[i], want = nazar(row, K, at.t, low), e = dt == null || !cam ? 1 : 1 - Math.exp(-Math.min(.08, dt) * 2.3);
    if (!cam) cam = want; else { cam.k *= Math.pow(want.k / cam.k, e); cam.x += (want.x - cam.x) * e; cam.y += (want.y - cam.y) * e; cam = hadd(cam); }
    c.setTransform(D, 0, 0, D, 0, 0); c.clearRect(0, 0, W, H); const names = {}; for (const id of row ? row.naam : []) names[id] = naam(id);
    M.draw(c, K, at.t, {now, k: cam.k, x: cam.x, y: cam.y, W, H, D, marks: row ? row.nishan : [], ank: {}, teer: null, nag: row && row.nag.length ? new Set(row.nag) : null, saath: null, shak: null, bada: Math.max(1, Math.min(2, W / 1050)), chuna: row && row.kya === 'dekho' && row.dekho.length === 1 && row.dekho[0][0] === 'f' ? row.dekho[0] : null, naam: names}); }
  return {M, kaal, duniya, paint};
};
