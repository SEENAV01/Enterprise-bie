// A film of a chain on the diary of its game (bie/brain/ghatna_film.py, bie.ghatna-film/1). Which moment of the world stands at which moment of the
// film, where to look and which names stand were all worked out beforehand. Nothing here knows a subject.
(() => {
  const PACK = window.PACK, F = PACK.film, g = PACK.khel[0], $ = id => document.getElementById(id), cv = $('duniya'), c = cv.getContext('2d'), M = window.MANCH[g.duniya](g, PACK), KAAL = {};
  const kaal = r => KAAL[r] || (KAAL[r] = new window.Kaal(g.runs[r], g)), G = F.gaanth, END = F.lines[F.lines.length - 1].b;
  // the world's clock over the film's: through every knot, never back, with no jerk at a knot (slopes after Fritsch and Carlson)
  const P = []; for (const [f, d, r] of G) { const q = P[P.length - 1]; if (q && f - q[0] < .02) { q[1] = Math.max(q[1], d); q[2] = r; } else P.push([f, d, r]); }
  const S = P.slice(1).map((p, i) => (p[1] - P[i][1]) / (p[0] - P[i][0])), T = P.map((_, i) => i === 0 ? S[0] : i === P.length - 1 ? S[i - 1] : S[i - 1] * S[i] <= 0 ? 0 : 2 / (1 / S[i - 1] + 1 / S[i]));
  function duniya(f) { let i = 0; while (i < P.length - 2 && P[i + 1][0] <= f) i++; const h = P[i + 1][0] - P[i][0], u = Math.max(0, Math.min(1, (f - P[i][0]) / h)), a = u * u * (3 - 2 * u), b = u * (1 - u) * (1 - u), e = u * u * (u - 1); return {t: P[i][1] + (P[i + 1][1] - P[i][1]) * a + h * (T[i] * b + T[i + 1] * e), r: P[i][2]}; }
  const naam = id => F.naye_naam[id] || (id[0] === '@' ? g.manch.jagah[id.slice(1)] && g.manch.jagah[id.slice(1)].naam : (g.hisse.find(h => h.id === id) || {}).naam);
  let W = 0, H = 0, D = 1, f = 0, play = false, last = performance.now(), cam = null, line = -1; const t0 = last;
  const jod = bs => bs.filter(Boolean).reduce((a, b) => a ? [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[2], b[2]), Math.max(a[3], b[3])] : b.slice(), null);
  function hadd(v) { const b = M.hadd || M.bounds, k = Math.max(W / (b[2] - b[0]), H / (b[3] - b[1]), v.k), hw = W / 2 / k, hh = H / 2 / k, mid = (a, lo, hi) => lo > hi ? (lo + hi) / 2 : Math.max(lo, Math.min(hi, a)); return {k, x: mid(v.x, b[0] + hw, b[2] - hw), y: mid(v.y, b[1] + hh, b[3] - hh)}; }
  // where to look: round what the word speaks of, clear of the line under it
  function nazar(row, K, t) { const low = H - (H - $('line').getBoundingClientRect().top), b = row && jod([...row.dekho.map(id => M.box(id, K, t)), ...row.dekho.map(id => (id[0] === '@' ? g.manch.jagah[id.slice(1)] : (g.manch.hisse || {})[id]) || {}).filter(r => r.naam_at).map(r => [r.naam_at[0] - 4, r.naam_at[1] - 1.5, r.naam_at[0] + 4, r.naam_at[1] + 1.5]), ...row.nag.map(n => M.nagBox(n, K, t))]); if (!b) { const q = M.bounds; return hadd({k: W / (q[2] - q[0]), x: (q[0] + q[2]) / 2, y: (q[1] + q[3]) / 2}); }
    const all = M.bounds[2] - M.bounds[0], w = Math.max(b[2] - b[0], all * .3), h = Math.max(b[3] - b[1], all * .15), k = hadd({k: Math.min(W / (w * 1.5), low / (h * 1.5), M.sabse ? M.sabse(W, H) : 1e9), x: 0, y: 0}).k; return hadd({k, x: (b[0] + b[2]) / 2, y: (b[1] + b[3]) / 2 + (H - low) / 2 / k}); }
  function paint(now, cut) { const w = duniya(f), K = kaal(w.r); let i = -1; while (i < F.nazar.length - 1 && F.nazar[i + 1].a <= f) i++; const row = F.nazar[i], want = nazar(row, K, w.t), e = cut || !cam ? 1 : 1 - Math.exp(-Math.min(.08, (now - last) / 1000) * 2.3);
    if (!cam) cam = want; else { cam.k *= Math.pow(want.k / cam.k, e); cam.x += (want.x - cam.x) * e; cam.y += (want.y - cam.y) * e; cam = hadd(cam); }
    c.setTransform(D, 0, 0, D, 0, 0); c.clearRect(0, 0, W, H); const names = {}; for (const id of row ? row.naam : []) names[id] = naam(id);
    M.draw(c, K, w.t, {now: play ? f : (now - t0) / 1000, k: cam.k, x: cam.x, y: cam.y, W, H, D, marks: row ? row.nishan : [], ank: {}, teer: null, nag: row && row.nag.length ? new Set(row.nag) : null, saath: null, shak: null, bada: Math.max(1, Math.min(2, W / 1050)), chuna: row && row.kya === 'dekho' && row.dekho.length === 1 && row.dekho[0][0] === 'f' ? row.dekho[0] : null, naam: names});
    let n = F.lines.findIndex(x => f < x.b); if (n < 0) n = F.lines.length - 1; if (n !== line) { line = n; $('line').textContent = F.lines[n].bol; const no = F.baaki.filter(b => b.n === F.lines[n].n && b.point === F.lines[n].point); $('kami').hidden = !no.length; $('kami').textContent = no.length ? 'Is duniya mein nahi: ' + no.map(b => b.shabd).join(', ') : ''; }
    $('samay').value = Math.round(f / END * 1000); last = now; }
  function naap() { D = Math.min(devicePixelRatio || 1, 1.6); W = innerWidth; H = innerHeight; cv.width = Math.round(W * D); cv.height = Math.round(H * D); cam = null; }
  function chalo(on) { play = on && f < END - .05 || on && (f = 0, true); $('chalao').textContent = play ? '❚❚' : '▶'; $('chalao').setAttribute('aria-label', play ? 'Roko' : 'Chalao'); }
  function tick(now) { if (play) { f = Math.min(END, f + Math.min(.1, (now - last) / 1000)); if (f >= END) chalo(false); } paint(now); requestAnimationFrame(tick); }
  addEventListener('resize', naap); $('chalao').onclick = cv.onclick = () => chalo(!play); $('samay').oninput = () => { f = $('samay').value / 1000 * END; cam = null; }; addEventListener('keydown', e => { if (e.key === ' ') { e.preventDefault(); chalo(!play); } });
  $('kicker').textContent = PACK.kicker; cv.setAttribute('aria-label', F.naam); document.title = F.naam;
  window.FILM = {END, duniya, jao(x) { f = x; play = false; cam = null; paint(performance.now(), true); return {f, ...duniya(f)}; }, kahan(n) { const w = duniya(f), b = M.nagBox(n, kaal(w.r), w.t); return b && [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; }, dabba: id => { const w = duniya(f); return M.box(id, kaal(w.r), w.t); }};
  naap(); M.taiyaar.then(() => requestAnimationFrame(tick));
})();
