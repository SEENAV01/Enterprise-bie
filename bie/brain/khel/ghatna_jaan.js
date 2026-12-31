// Life for the chain game's worlds (Navin, 30 December 2026: "o2 ke molecules circle 2d unrealistic ... jabki pehle humne realistic molecules, unka tootna judna
// pakadna saath le jaana dikhaya tha ... bolte bubbles, judge, mayush khush chehra, arrow, cross ... game mein jaan daal denge"). Molecules drawn from BIE's own kit
// (bie/brain/molecule_kit.json) as lit balls that turn in space, one molecule becoming another atom by atom, faces that feel, words in the first person, light,
// sparks and sounds. Nothing is decided here: who works, who waits and for what is read from the diary (ghatna_kaal.js).
window.JAAN = PACK => {
  if (window.JAAN.ek && window.JAAN.ek.PACK === PACK) return window.JAAN.ek;      // one for a page: one voice, one judge
  const KIT = PACK.kit || {}, MOL = KIT.molecules || {}, EL = KIT.elements || {}, TAU = Math.PI * 2;
  const ease = u => (u = Math.max(0, Math.min(1, u)), u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2), kas = u => Math.max(0, Math.min(1, u)), mix = (a, b, u) => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u];
  const naya = (w, h) => { const q = document.createElement('canvas'); q.width = w; q.height = h; return q; };

  // ---- a ball that has weight (Navin, 30 December 2026, of the electron, the light, the red cell and O₂: solid-looking things, and no flat discs): every point of it is lit by itself, by a lamp above on the
  // left, by the sky and by what is thrown back from below, with the shine of a smooth skin and an edge that turns away from the eye. Painted once for each colour
  const GOLAK = {}, RGB = {};
  function rgb(rang) { if (Array.isArray(rang)) return rang; if (RGB[rang]) return RGB[rang]; const x = naya(1, 1).getContext('2d', {willReadFrequently: true}); x.fillStyle = rang; x.fillRect(0, 0, 1, 1); return RGB[rang] = [...x.getImageData(0, 0, 1, 1).data].slice(0, 3); }
  function golak(rang) {
    const naam = String(rang); if (GOLAK[naam]) return GOLAK[naam];
    const N = 176, R = N / 2 - 2, q = GOLAK[naam] = naya(N, N), x = q.getContext('2d'), im = x.createImageData(N, N), base = rgb(rang), l = [-.47, -.6, .648], H = Math.hypot(l[0], l[1], l[2] + 1), h = [l[0] / H, l[1] / H, (l[2] + 1) / H];
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const u = (i + .5 - N / 2) / R, v = (j + .5 - N / 2) / R, d = Math.sqrt(u * u + v * v); if (d > 1.02) continue;
      const m = Math.min(1, d), z = Math.sqrt(Math.max(0, 1 - m * m)), n = u * l[0] + v * l[1] + z * l[2], sh = Math.max(0, u * h[0] + v * h[1] + z * h[2]), kinara = Math.pow(1 - z, 3);
      const ujala = .4 + .9 * Math.pow(Math.max(0, (n + .3) / 1.3), 1.45) + .24 * Math.max(0, v * .85 - u * -.25 - .3) * (1 - .5 * kinara), chamak = .92 * Math.pow(sh, 90) + .2 * Math.pow(sh, 13), k = 4 * (j * N + i);
      for (let c = 0; c < 3; c++) { const b = base[c] / 255, lit = b * ujala + (1 - b) * .16 * Math.max(0, n) * Math.max(0, n); im.data[k + c] = 255 * Math.min(1, lit * (1 - .5 * kinara) + chamak); }
      im.data[k + 3] = 255 * Math.min(1, Math.max(0, (1 - d) * R + .5));
    }
    x.putImageData(im, 0, 0); return q;
  }
  const goli = (c, rang, p, r) => c.drawImage(golak(rang), p[0] - r, p[1] - r, 2 * r, 2 * r);
  // it hangs a little before what is behind it: a soft shade on that, below it on the right
  function chhaya(c, p, r, a) { const x = p[0] + r * .24, y = p[1] + r * .38, g = c.createRadialGradient(x, y, r * .5, x, y, r * 1.35); g.addColorStop(0, `rgba(6,16,28,${.42 * a})`); g.addColorStop(1, 'rgba(6,16,28,0)'); c.fillStyle = g; c.beginPath(); c.arc(x, y, r * 1.35, 0, TAU); c.fill(); }

  // ---- atoms: a ball for each element
  const gend = el => golak((EL[el] || ['', '#c9d3dc'])[1]);

  // ---- a molecule of the kit: its atoms, and which of them are joined
  const ANU = {};
  function anu(name) {
    if (name in ANU) return ANU[name];
    const m = MOL[name]; if (!m) return ANU[name] = null;
    const a = m.parts.filter(p => p[0] === 'a').map(p => ({el: p[1], x: p[2], y: p[3], r: p[4]})), b = [];
    if (!a.length) return ANU[name] = {name, a: [], b: [], R: 1, chhota: true};
    for (const p of m.parts) if (p[0] === 'b') {
      const near = (x, y) => a.reduce((k, q, i) => Math.hypot(q.x - x, q.y - y) < Math.hypot(a[k].x - x, a[k].y - y) ? i : k, 0), i = near(p[1], p[2]), j = near(p[3], p[4]);
      if (i !== j) b.push([i, j]);
    }
    const cx = a.reduce((s, q) => s + q.x, 0) / a.length, cy = a.reduce((s, q) => s + q.y, 0) / a.length;
    a.forEach(q => { q.x -= cx; q.y -= cy; });
    return ANU[name] = {name, a, b, R: Math.max(...a.map(q => Math.hypot(q.x, q.y) + q.r)), chhota: a.length <= 7, tag: m.tag || ''};
  }
  // where its atoms are when it has been turned in space: a flat small molecule is truly turned, about two axes
  function ghuma(m, yaw, pitch, roll) {
    const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch), cr = Math.cos(roll), sr = Math.sin(roll);
    return m.a.map(q => { const x = q.x * cr - q.y * sr, y = q.x * sr + q.y * cr, X = x * cy, z = -x * sy, Y = y * cp - z * sp, Z = y * sp + z * cp; return {el: q.el, x: X, y: Y, z: Z, r: q.r}; });
  }
  const chaal = (i, now) => [i * 2.399 + now * .55, .55 * Math.sin(now * .7 + i * 1.7), i * 1.13 + now * .21];
  function chhad(c, a, b, w) {                                             // a bond: a rod with a light side
    const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy); if (L < 1e-4) return;
    c.lineCap = 'round';
    for (const [col, k, o] of [['rgba(20,30,40,.55)', 1.5, 0], ['#aeb9c2', 1.12, 0], ['#eef3f6', .5, -.18]]) { c.strokeStyle = col; c.lineWidth = w * k; c.beginPath(); c.moveTo(a[0] - dy / L * w * o, a[1] + dx / L * w * o); c.lineTo(b[0] - dy / L * w * o, b[1] + dx / L * w * o); c.stroke(); }
  }
  function atomon(c, p, s, at, bonds, a, khich) {
    c.globalAlpha = a;
    if (bonds) for (const [i, j] of bonds) { const A = at[i], B = at[j]; chhad(c, [p[0] + A.x * s, p[1] + A.y * s], [p[0] + B.x * s, p[1] + B.y * s], .15 * s * (khich || 1)); }
    at.map((q, i) => [q.z, i]).sort((u, v) => u[0] - v[0]).forEach(([, i]) => { const q = at[i], r = q.r * s * (1 + q.z * .1); c.drawImage(gend(q.el), p[0] + q.x * s - r, p[1] + q.y * s - r, 2 * r, 2 * r); });
    c.globalAlpha = 1;
  }
  // a big molecule is painted once and rocks where it stands
  const BADE = {};
  function bada(m) {
    if (BADE[m.name]) return BADE[m.name];
    const px = 340, q = naya(px, px), x = q.getContext('2d'), s = px / 2 / m.R / 1.03;
    atomon(x, [px / 2, px / 2], s, m.a.map(v => ({...v, z: 0})), m.b, 1);
    return BADE[m.name] = q;
  }

  // the atoms of one element among the others: these alone stand clear, each in a ring, and how many they are is written beside them ("har ek mein paanch carbon")
  function ginoAtom(c, m, p, s, at, el, a, r, k) {
    const mine = at.filter(q => q.el === el); if (!mine.length) return; c.globalAlpha = a;
    for (const q of mine) { const x = p[0] + q.x * s, y = p[1] + q.y * s, R = Math.max(q.r * s, r * .2); c.drawImage(gend(el), x - R, y - R, 2 * R, 2 * R); c.lineWidth = R * .34; c.strokeStyle = '#ffcb3d'; c.beginPath(); c.arc(x, y, R * 1.08, 0, TAU); c.stroke(); }
    const h = Math.min(r * 1.25, k ? 25 / k : 1e9), x = p[0] + m.R * s * .82, y = p[1] - m.R * s * .7; c.fillStyle = '#ffcb3d'; c.beginPath(); c.arc(x, y, h * .78, 0, TAU); c.fill(); c.lineWidth = h * .1; c.strokeStyle = '#15293c'; c.stroke(); c.fillStyle = '#15293c'; c.font = `900 ${h}px Nunito,sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(mine.length, x, y + h * .06); c.globalAlpha = 1;
  }

  const kit = name => { const k = (KIT.naam || {})[name]; return MOL[k] ? k : /^photon/i.test(name) ? 'photon' : null; };
  const naap = (id, r) => { const m = anu(id); return !m || !m.a.length ? r : m.a.length === 1 ? r : m.chhota ? r * 1.3 : r * Math.min(3, 1.6 + m.a.length * .034); };

  // the electron: a small thing full of energy, with a minus on it; excited it burns yellow round about
  function electron(c, p, r, a, now, josh) {
    const J = josh || 0, R = r * (2.2 + J * 1.7), g = c.createRadialGradient(p[0], p[1], r * .5, p[0], p[1], R); c.globalAlpha = a; chhaya(c, p, r * .86, 1);
    g.addColorStop(0, J ? `rgba(255,232,120,${.35 + .6 * J})` : 'rgba(120,190,255,.75)'); g.addColorStop(.45, J ? `rgba(255,200,50,${.12 + .38 * J})` : 'rgba(80,155,255,.3)'); g.addColorStop(1, J ? 'rgba(255,190,40,0)' : 'rgba(60,130,255,0)'); c.fillStyle = g; c.beginPath(); c.arc(p[0], p[1], R, 0, TAU); c.fill();
    c.fillStyle = J > .3 ? 'rgba(255,246,214,.95)' : 'rgba(238,247,255,.95)'; c.beginPath(); c.arc(p[0], p[1], r * 1.04, 0, TAU); c.fill();      // a pale rim, so that it is seen on a thing of its own colour too (blue on the blue plastocyanin: 11.6's second film)
    goli(c, '#2d74f5', p, r * .9); c.lineCap = 'round';
    for (const [col, w, y] of [['rgba(4,18,60,.55)', .27, .035], ['#ffffff', .19, 0]]) { c.strokeStyle = col; c.lineWidth = r * w; c.beginPath(); c.moveTo(p[0] - r * .36, p[1] + r * y); c.lineTo(p[0] + r * .36, p[1] + r * y); c.stroke(); } c.globalAlpha = 1;
  }
  // where it was a moment ago, and before that: [[x, y], ...], the nearest first: the eye keeps to the one it follows
  function poonchh(c, at, r, a, josh) { c.save(); at.forEach((p, i) => { const u = (i + 1) / (at.length + 1), R = r * (1.15 - .75 * u), g = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], R), col = josh > .3 ? '255,212,80' : '120,190,255'; g.addColorStop(0, `rgba(${col},${a * .6 * (1 - u)})`); g.addColorStop(1, `rgba(${col},0)`); c.fillStyle = g; c.beginPath(); c.arc(p[0], p[1], R, 0, TAU); c.fill(); }); c.restore(); }

  // ---- light that falls: a shaft with no edge, brighter in some of its rays than in others, with dust drifting in it, and a bright place where it comes to rest. ``rang``: "r,g,b"; ``v``: how strong; ``w``: half its breadth above and below
  const DHAAR = {}, tez = rang => { const q = String(rang).split(',').map(Number), m = Math.max(1, ...q); return q.map(v => Math.round(66 + 189 * v / m)); };      // light is bright, whatever its colour: a deep red too
  function dhaar(rang, beej) {
    const naam = rang + '/' + beej; if (DHAAR[naam]) return DHAAR[naam];
    const W = 128, H = 192, q = DHAAR[naam] = naya(W, H), x = q.getContext('2d'), im = x.createImageData(W, H), col = tez(rang), ray = s => .5 + .5 * Math.sin(s * 9.1 + beej * 2.1) * Math.sin(s * 23.7 + beej * 5.3 + 1.2 * Math.sin(s * 5));
    for (let j = 0; j < H; j++) { const v = j / (H - 1), half = .62 + .38 * v, lamba = Math.min(1, v * 14) * Math.pow(1 - v, .55) * (1 - .25 * v); for (let i = 0; i < W; i++) { const u = (i / (W - 1) * 2 - 1) / half, d = Math.abs(u); if (d >= 1) continue; const g = Math.exp(-3.4 * u * u) * (1 - d * d * d), t = Math.min(.86, g * lamba * 1.5 * (.74 + .36 * ray(u))), k = 4 * (j * W + i), s = Math.exp(-16 * u * u) * .5 * (.6 + .4 * ray(u + .3)); for (let c = 0; c < 3; c++) im.data[k + c] = col[c] + (255 - col[c]) * s; im.data[k + 3] = 255 * Math.min(1, t); } }
    x.putImageData(im, 0, 0); return q;
  }
  function kiranDhaar(c, a, b, rang, v, now, w = [2.8, 4.4]) {
    const L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < .5 || v < .01) return; const ang = Math.atan2(b[1] - a[1], b[0] - a[0]) - Math.PI / 2, W = w[1] * 1.25;
    const col = tez(rang).join(','); c.save(); c.translate(a[0], a[1]); c.rotate(ang);      // laid on what is behind it, never added to it: red light added to a green ground would be seen as yellow
    for (const k of [0, 1]) { c.globalAlpha = v * (.66 + .24 * Math.sin(now * (.7 + .33 * k) + 2.6 * k)); c.drawImage(dhaar(rang, k), -W, 0, 2 * W, L); }
    for (let i = 0; i < 16; i++) { const u = ((i * .618 + now * (.016 + .009 * (i % 3))) % 1), x = (((i * .377) % 1) * 2 - 1) * W * .5 * (.62 + .38 * u) + .5 * Math.sin(now * .6 + i * 2.1), t = Math.sin(Math.PI * u) * (.5 + .5 * Math.sin(now * 1.7 + i * 1.9)); if (t <= .02) continue; c.globalAlpha = v * t * .85; c.fillStyle = '#fff'; c.beginPath(); c.arc(x, u * L, .1 + .06 * (i % 3), 0, TAU); c.fill(); }
    c.translate(0, L); c.scale(1, .5); const R = w[1] * 1.15, g = c.createRadialGradient(0, 0, 0, 0, 0, R); g.addColorStop(0, `rgba(${col},.55)`); g.addColorStop(1, `rgba(${col},0)`); c.globalAlpha = v; c.fillStyle = g; c.beginPath(); c.arc(0, 0, R, 0, TAU); c.fill(); c.restore();
  }
  // one packet of light on its way: a short wave that burns, in its own colour. ``n``: its direction (a unit)
  function lehar(c, p, n, rang_, now, lamba = 7, unch = 1.15) {
    const rang = tez(rang_).join(',');
    const N = 44, at = []; for (let i = 0; i <= N; i++) { const s = (i / N - .5) * lamba, A = unch * Math.pow(Math.cos(Math.PI * (i / N - .5)), 1.4) * Math.sin(s * 2.7 * 7 / lamba + now * 9); at.push([p[0] + n[0] * s - n[1] * A, p[1] + n[1] * s + n[0] * A]); }
    c.save(); c.lineCap = c.lineJoin = 'round'; const g = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], lamba * .5); g.addColorStop(0, `rgba(${rang},.55)`); g.addColorStop(1, `rgba(${rang},0)`); c.fillStyle = g; c.beginPath(); c.arc(p[0], p[1], lamba * .5, 0, TAU); c.fill();
    const line = (w, col) => { c.lineWidth = w; c.strokeStyle = col; c.beginPath(); at.forEach((q, i) => i ? c.lineTo(...q) : c.moveTo(...q)); c.stroke(); }; line(lamba * .26, `rgba(${rang},.22)`); line(lamba * .15, `rgba(${rang},.45)`); line(lamba * .075, `rgb(${rang})`); line(lamba * .034, '#fffdf2'); c.restore();
  }
  // one packet of light: a short wave that glows
  function photon(c, p, r, a, now, i) { const w = .5 * Math.sin(now * .8 + i); c.save(); c.globalAlpha = a; lehar(c, p, [Math.cos(w), Math.sin(w)], '255,206,40', now * .8, r * 2.9, r * .62); c.restore(); c.globalAlpha = 1; }
  function proton(c, p, r, a) {
    c.globalAlpha = a; c.drawImage(gend('H'), p[0] - r, p[1] - r, 2 * r, 2 * r);
    c.fillStyle = '#c2261a'; c.font = `900 ${r * 1.02}px Nunito,sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('H', p[0] - r * .16, p[1] + r * .1); c.font = `900 ${r * .84}px Nunito,sans-serif`; c.fillText('+', p[0] + r * .42, p[1] - r * .3); c.globalAlpha = 1;
  }
  // one small thing of the world. false: it is not in the kit, and is drawn as before
  function cheez0(c, id, p, r, a, now, i, o = {}) {
    if (!id) return false;
    if (id === 'e-') { electron(c, p, r, a, now, o.josh); return true; }
    if (id === 'H+') { proton(c, p, r * .92, a); return true; }
    if (id === 'photon') { photon(c, p, r, a, now, i || 0); return true; }
    const m = anu(id); if (!m || !m.a.length) return false;
    const R = naap(id, r);
    if (m.chhota) { c.globalAlpha = a; chhaya(c, p, R * .74, .9); c.globalAlpha = 1; }      // it hangs a little before what is behind it
    if (o.tatva && m.a.some(q => q.el === o.tatva)) { const at = ghuma(m, ...(m.chhota ? chaal(i, 0) : [0, 0, 0])), s = R * (m.chhota ? 1.1 : 1) / m.R; atomon(c, p, s, at, m.b, a * .42); ginoAtom(c, m, p, s, at, o.tatva, a, r, o.k); return true; }
    if (m.chhota) atomon(c, p, R / m.R, ghuma(m, ...chaal(i, o.sthir ? 0 : now)), m.b, a);
    else { c.save(); c.translate(p[0], p[1]); c.rotate(.16 * Math.sin(now * .6 + i)); c.globalAlpha = a; c.drawImage(bada(m), -R, -R, 2 * R, 2 * R); c.restore(); c.globalAlpha = 1; }
    if ((o.naam || !m.chhota) && m.tag && !o.bina) likho(c, !m.chhota && o.patti || m.tag, p[0], p[1] + (m.chhota ? R + r * .5 : R * .62), Math.min(r * .92, o.k ? 19 / o.k : 1e9), a);      // a big one is known by its name, not by its atoms
    return true;
  }
  function likho(c, s, x, y, h, a) { c.globalAlpha = a; c.font = `900 ${h}px Nunito,sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineWidth = h * .34; c.strokeStyle = 'rgba(255,250,240,.94)'; c.strokeText(s, x, y); c.fillStyle = '#15293c'; c.fillText(s, x, y); c.globalAlpha = 1; }

  // ---- one becomes another, atom by atom. ``se``, ``ko``: [{id, p, r, i}] what goes in and what comes out; u: how far. The atoms that go in are the atoms that come out:
  // each goes to where its like is wanted; what the kit counts no atom for (an electron) leaves from the hydrogen that loses it
  function badle(c, se, ko, u, now, k) {
    const cheez = (c, id, p, r, a, now, i) => cheez0(c, id, p, r, a, now, i, {k});
    const bade = [...se, ...ko].filter(q => q.id && anu(q.id) && !anu(q.id).chhota), flash = (p, r, v) => { if (v <= 0 || v >= 1) return; chamak(c, p, r, v, '#ffe36b', 9); };
    if (bade.length) {                                                     // a big one keeps its body: the small ones go to it, or leave it, in a flash
      const A = bade.find(q => se.includes(q)), B = bade.find(q => ko.includes(q)), v = ease((u - .45) / .3), at = A && B ? mix(A.p, B.p, ease(u)) : (A || B).p, R = naap((A || B).id, (A || B).r);
      if (A) cheez(c, A.id, at, A.r, B ? 1 - v : 1 - ease((u - .6) / .4), now, A.i); if (B) cheez(c, B.id, at, B.r, A ? v : ease((u - .3) / .5), now, B.i);
      for (const q of se) if (q !== A) { const w = ease(u / .5), p = mix(q.p, [at[0] + R * .7, at[1] - R * .2], w); if (u < .52) cheez(c, q.id, p, q.r, 1, now, q.i); }
      for (const q of ko) if (q !== B) { const w = ease((u - .5) / .5), p = mix([at[0] + R * .7, at[1] - R * .2], q.p, w); if (u > .5) cheez(c, q.id, p, q.r, 1, now, q.i); }
      flash([at[0] + R * .7, at[1] - R * .2], R * .9, (u - .42) / .3); return;
    }
    const pool = [], ends = [];
    se.forEach(q => { const m = anu(q.id); if (!m || !m.a.length) return; const s = q.id === 'H+' ? 1 : naap(q.id, q.r) / m.R; (q.id === 'H+' ? [{el: 'H', x: 0, y: 0, z: 0, r: q.r}] : ghuma(m, ...chaal(q.i, now))).forEach((v, n) => pool.push({q, n, el: v.el, p: [q.p[0] + v.x * s, q.p[1] + v.y * s], r: v.r * s})); });
    ko.forEach(q => { const m = anu(q.id); if (q.id === 'e-') return ends.push({q, el: 'e', p: q.p, r: q.r}); if (!m || !m.a.length) return; const s = q.id === 'H+' ? 1 : naap(q.id, q.r) / m.R; (q.id === 'H+' ? [{el: 'H', x: 0, y: 0, z: 0, r: q.r * .92}] : ghuma(m, ...chaal(q.i, now))).forEach((v, n) => ends.push({q, n, el: v.el, p: [q.p[0] + v.x * s, q.p[1] + v.y * s], r: v.r * s})); });
    const left = pool.slice(); for (const e of ends) if (e.el !== 'e') { let k = -1, d = 1e9; left.forEach((a, i) => { if (a.el !== e.el) return; const D = Math.hypot(a.p[0] - e.p[0], a.p[1] - e.p[1]); if (D < d) { d = D; k = i; } }); if (k >= 0) e.se = left.splice(k, 1)[0]; }
    const hs = ends.filter(e => e.el === 'H' && e.se), es = ends.filter(e => e.el === 'e'); es.forEach((e, i) => { e.maa = hs[i % Math.max(1, hs.length)] || null; });
    const kas_ = kas(u / .24), chal = ease((u - .2) / .58), jod = ease((u - .72) / .28), hil = (u < .24 ? kas_ : 0) * .12;
    se.forEach(q => { const m = anu(q.id); if (!m || !m.b.length || u > .3) return; const at = pool.filter(a => a.q === q), w = .15 * naap(q.id, q.r) / m.R; c.globalAlpha = 1 - kas((u - .16) / .12); for (const [i, j] of m.b) { const A = at.find(a => a.n === i), B = at.find(a => a.n === j); if (A && B) chhad(c, A.p, B.p, w * (1 - .6 * kas_)); } c.globalAlpha = 1; });
    ko.forEach(q => { const m = anu(q.id); if (!m || !m.b.length || !jod) return; const at = ends.filter(a => a.q === q); c.globalAlpha = jod; for (const [i, j] of m.b) { const A = at.find(a => a.n === i), B = at.find(a => a.n === j); if (A && B) chhad(c, mix((A.se || A).p, A.p, chal), mix((B.se || B).p, B.p, chal), .15 * naap(q.id, q.r) / m.R); } c.globalAlpha = 1; });
    const rakho = (p, r, el, a) => { c.globalAlpha = a; c.drawImage(gend(el), p[0] - r, p[1] - r, 2 * r, 2 * r); c.globalAlpha = 1; };
    for (const a of left) rakho([a.p[0], a.p[1] - chal * a.r * 2], a.r, a.el, 1 - ease((u - .5) / .4));
    for (const e of ends) if (e.el !== 'e' && e.se) { const p = mix(e.se.p, e.p, chal), j = [p[0] + Math.sin(now * 37 + e.p[0]) * hil, p[1] + Math.cos(now * 41 + e.p[1]) * hil]; rakho(j, e.se.r + (e.r - e.se.r) * chal, e.el, 1); if (e.q.id === 'H+' && jod) proton(c, p, e.r, jod); }
    for (const e of ends) if (e.el !== 'e' && !e.se) { const v = ease((u - .3) / .5); if (v > 0) rakho(mix([e.p[0] - e.r * 9, e.p[1] + e.r * 7], e.p, v), e.r, e.el, kas(v * 3)); }
    for (const e of es) { const v = ease((u - .45) / .5); if (v <= 0) continue; const from = e.maa ? mix(e.maa.se.p, e.maa.p, chal) : (se[0] || e.q).p; electron(c, mix(from, e.p, v), e.r, kas(v * 4), now, 1 - v); }
    se.forEach(q => { const m = anu(q.id); if (m && m.b.length) flash(q.p, naap(q.id, q.r) * 1.3, (u - .14) / .3); });
  }

  // ---- sparks, light
  function chamak(c, p, R, u, rang, n = 10) {
    const a = 1 - u; c.save(); c.globalAlpha = a; c.strokeStyle = rang; c.lineCap = 'round'; c.lineWidth = R * .13 * a + .02;
    for (let i = 0; i < n; i++) { const w = i * TAU / n + .3, r0 = R * (.35 + .75 * u), r1 = r0 + R * .42 * (1 - u * .6) * (i % 2 ? 1 : .6); c.beginPath(); c.moveTo(p[0] + Math.cos(w) * r0, p[1] + Math.sin(w) * r0); c.lineTo(p[0] + Math.cos(w) * r1, p[1] + Math.sin(w) * r1); c.stroke(); }
    const g = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], R); g.addColorStop(0, 'rgba(255,250,210,.85)'); g.addColorStop(1, 'rgba(255,230,120,0)'); c.fillStyle = g; c.beginPath(); c.arc(p[0], p[1], R, 0, TAU); c.fill(); c.restore();
  }
  function suraj(c, p, r, now, jal) {
    c.save(); c.translate(p[0], p[1]); const g = c.createRadialGradient(0, 0, r * .5, 0, 0, r * 2.4); g.addColorStop(0, `rgba(255,225,110,${jal ? .75 : .4})`); g.addColorStop(1, 'rgba(255,225,110,0)'); c.fillStyle = g; c.beginPath(); c.arc(0, 0, r * 2.4, 0, TAU); c.fill();
    c.rotate(now * .2); c.fillStyle = '#ffb81f'; for (let i = 0; i < 12; i++) { c.rotate(TAU / 12); c.beginPath(); c.moveTo(-r * .16, -r * 1.12); c.lineTo(r * .16, -r * 1.12); c.lineTo(0, -r * (1.5 + (jal ? .16 * Math.sin(now * 9 + i) : 0))); c.fill(); }
    const b = c.createRadialGradient(-r * .3, -r * .3, r * .1, 0, 0, r); b.addColorStop(0, '#fffbd6'); b.addColorStop(.6, '#ffd53e'); b.addColorStop(1, '#f39a0a'); c.fillStyle = b; c.beginPath(); c.arc(0, 0, r, 0, TAU); c.fill(); c.restore();
  }
  // one packet of light on its way: a wave that is short, with a head
  function kiran(c, a, b, u, r) {
    const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, n = 34, lamba = Math.min(L * .45, r * 11), head = u * (L + lamba * .3); c.save(); c.translate(a[0], a[1]); c.rotate(Math.atan2(dy, dx)); c.lineCap = 'round'; c.lineJoin = 'round';
    for (const [col, w] of [['rgba(255,214,60,.4)', .62], ['#fff6b8', .24]]) { c.strokeStyle = col; c.lineWidth = r * w; c.beginPath(); let pen = false; for (let i = 0; i <= n; i++) { const x = head - lamba + lamba * i / n; if (x < 0 || x > L) continue; const y = Math.sin(x / r * 2.3) * r * .75 * Math.sin(Math.PI * i / n); pen ? c.lineTo(x, y) : c.moveTo(x, y); pen = true; } c.stroke(); }
    const x = Math.min(head, L); if (head < L) { c.fillStyle = '#ffe36b'; c.beginPath(); c.moveTo(x + r * .9, 0); c.lineTo(x - r * .2, -r * .55); c.lineTo(x - r * .2, r * .55); c.fill(); } c.restore();
  }

  // ---- faces. Measured in the faces of BIE's first games (60 wide, khel_art.js), so that they are of one family
  const RE = 'rgba(29,26,22,1)';
  function chehra(c, x, y, s, bhaav, now, i = 0, nazar = null) {
    c.save(); c.translate(x, y); c.scale(s, s); c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = RE; const line = (w, f) => { c.lineWidth = w; c.beginPath(); f(); c.stroke(); };
    const so = bhaav === 'so', khush = bhaav === 'khush', jhapak = (now * .31 + i * .37) % 1 < .035, dekh = nazar ? [Math.max(-4.6, Math.min(4.6, nazar[0] * 4.6)), Math.max(-4.6, Math.min(4.6, nazar[1] * 4.6))] : [1.5 * Math.sin(now * .5 + i), 1.6];
    for (const X of [-15, 15]) {
      if (so || jhapak && !khush) line(3.6, () => { c.moveTo(X - 10, 1); c.quadraticCurveTo(X, 9, X + 10, 1); });
      else if (khush) line(3.8, () => { c.moveTo(X - 10, 3); c.quadraticCurveTo(X, -9, X + 10, 3); });
      else { const b = bhaav === 'hairan' ? 1.18 : 1; c.fillStyle = '#fffef8'; c.beginPath(); c.ellipse(X, 0, 10 * b, 12.5 * b, 0, 0, TAU); c.fill(); c.lineWidth = 3; c.stroke(); c.fillStyle = '#1d1a16'; c.beginPath(); c.arc(X + dekh[0], dekh[1], bhaav === 'hairan' ? 4.2 : 5.4, 0, TAU); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(X + dekh[0] + 1.9, dekh[1] - 2.4, 1.9, 0, TAU); c.fill(); }
    }
    if (bhaav === 'pareshan') { line(3.4, () => { c.moveTo(-27, -13); c.lineTo(-13, -20); c.moveTo(27, -13); c.lineTo(13, -20); }); line(3.4, () => { c.moveTo(-12, 23); c.quadraticCurveTo(-8, 18, -4, 23); c.quadraticCurveTo(0, 28, 4, 23); c.quadraticCurveTo(8, 18, 12, 23); }); const t = (now * .7 + i) % 1; c.globalAlpha = 1 - t; c.fillStyle = '#8fd0ff'; c.beginPath(); c.moveTo(32, -14 + 16 * t); c.quadraticCurveTo(39, -3 + 16 * t, 32, 1 + 16 * t); c.quadraticCurveTo(25, -3 + 16 * t, 32, -14 + 16 * t); c.fill(); c.globalAlpha = 1; }
    else if (bhaav === 'udaas') { line(3.4, () => { c.moveTo(-27, -12); c.lineTo(-14, -18); c.moveTo(27, -12); c.lineTo(14, -18); }); line(3.6, () => { c.moveTo(-9, 25); c.quadraticCurveTo(0, 17, 9, 25); }); }
    else if (bhaav === 'hairan') { line(3.2, () => { c.moveTo(-26, -20); c.quadraticCurveTo(-16, -27, -6, -20); c.moveTo(6, -20); c.quadraticCurveTo(16, -27, 26, -20); }); c.fillStyle = '#5c1f24'; c.beginPath(); c.ellipse(0, 23, 6.5, 8.5, 0, 0, TAU); c.fill(); c.lineWidth = 3; c.stroke(); }
    else if (bhaav === 'josh') { c.strokeStyle = '#f08c00'; line(3, () => { for (const [a, b, d, e] of [[-15, -20, -15, -27], [15, -20, 15, -27], [-25, -18, -30, -23], [25, -18, 30, -23]]) { c.moveTo(a, b); c.lineTo(d, e); } }); c.strokeStyle = RE; c.fillStyle = '#5c1f24'; c.beginPath(); c.moveTo(-15, 14); c.quadraticCurveTo(0, 36, 15, 14); c.closePath(); c.fill(); c.lineWidth = 3; c.stroke(); }
    else if (khush) { c.fillStyle = '#5c1f24'; c.beginPath(); c.moveTo(-12, 15); c.quadraticCurveTo(0, 31, 12, 15); c.closePath(); c.fill(); c.lineWidth = 3; c.stroke(); }
    else if (bhaav === 'bol') { const m = Math.abs(Math.sin(now * 11 + i) * Math.sin(now * 6.3 + 1)); c.fillStyle = '#5c1f24'; c.beginPath(); c.ellipse(0, 21, 9 - 2 * m, 2 + 8 * m, 0, 0, TAU); c.fill(); c.lineWidth = 3; c.stroke(); }
    else if (so) { line(3, () => { c.moveTo(-5, 20); c.quadraticCurveTo(0, 23, 5, 20); }); c.fillStyle = '#20403b'; for (const [k, h] of [[0, 18], [1, 13]]) { const t = (now * .35 + k * .5 + i * .3) % 1; c.globalAlpha = Math.sin(Math.PI * t); c.font = `900 ${h}px Nunito,sans-serif`; c.textAlign = 'center'; c.lineWidth = 4; c.strokeStyle = '#fff'; c.strokeText('z', 31 + 12 * t + 3 * Math.sin(now * 2), -14 - 22 * t); c.fillText('z', 31 + 12 * t + 3 * Math.sin(now * 2), -14 - 22 * t); } c.globalAlpha = 1; }
    else line(3.6, () => { c.moveTo(-9, 19); c.quadraticCurveTo(0, 26, 9, 19); });
    c.restore();
  }

  // ---- what one says, at his own mouth: over him, or under him or beside him where the words of the page lie. ``room`` is what is taken ([x, y, w, h], and for a face or a name how much it weighs: half of a small one hidden is as bad as half of a large one); its own place is added to it
  const LINES = {};
  function lines(c, s, max) { const k = s + max; if (LINES[k]) return LINES[k]; const out = ['']; for (const w of s.split(' ')) { const q = out[out.length - 1]; q && (q + ' ' + w).length > max ? out.push(w) : out[out.length - 1] = q ? q + ' ' + w : w; } c.font = '800 100px "Baloo 2",Nunito,sans-serif'; return LINES[k] = {out, w: Math.max(...out.map(x => c.measureText(x).width)) / 100}; }
  if (typeof document !== 'undefined' && document.fonts && document.fonts.ready) document.fonts.ready.then(() => { for (const k in LINES) delete LINES[k]; });
  function bolo(c, o, x, y, bade, s, rang, room, u = 1, kiska = null, yaad = {}) {      // ``kiska``: his own face, shown large beside his words where he himself is small; ``yaad``: on which side of him they were written, for they stay there as long as they can
    const k = 1 / o.k, h = 16.5 * k * (o.bada || 1), L = lines(c, s, o.W < 620 ? 20 : 25), mukh = kiska ? h * 3.3 : 0, w = L.w * h + h * 1.5 + mukh, H = Math.max(L.out.length * h * 1.12 + h * .8, kiska ? h * 3 : 0), X0 = o.x - o.W / 2 * k + w / 2 + 6 * k, X1 = o.x + o.W / 2 * k - w / 2 - 6 * k, Y0 = o.y - o.H / 2 * k + H / 2 + 6 * k, Y1 = o.y + o.H / 2 * k - H / 2 - 6 * k;
    if (x < X0 - w * .8 || x > X1 + w * .8) return null;
    const tail = 13 * k, tries = [[0, -1], [.5, -1], [-.5, -1], [1.1, -.35], [-1.1, -.35], [0, 1], [.5, 1], [-.5, 1]].map(([a, b]) => [Math.max(X0, Math.min(X1, x + a * (w * .62 + bade[0]))), Math.max(Y0, Math.min(Y1, y + b * (H / 2 + tail + bade[1])))]);
    const apna = [x, y, 2 * bade[1], 2 * bade[1], 1], dhak = ([X, Y]) => [...(room || []), apna].reduce((n, b) => n + Math.max(0, Math.min(X + w / 2, b[0] + b[2] / 2) - Math.max(X - w / 2, b[0] - b[2] / 2)) * Math.max(0, Math.min(Y + H / 2, b[1] + (b[3] || h) / 2) - Math.max(Y - H / 2, b[1] - (b[3] || h) / 2)) * (b[4] ? b[4] * w * H / (b[2] * b[3]) : 1), 0);
    let n = 0, d = 1e18; const kimat = tries.map((q, i) => dhak(q) + i * h * h * .3); kimat.forEach((v, i) => { if (v < d - 1e-6) { d = v; n = i; } }); if (yaad.taraf != null && kimat[yaad.taraf] < d + w * H * .45) n = yaad.taraf; yaad.taraf = n; const [X, Y] = tries[n];
    c.save(); const z = ease(u); c.translate(x + (X - x) * z, y + (Y - y) * z); c.scale(.4 + .6 * z, .4 + .6 * z); c.globalAlpha = kas(u * 2);
    const dx = x - X, dy = y - Y, up = Math.abs(dy) * w > Math.abs(dx) * H, r = h * .62; c.beginPath(); c.roundRect(-w / 2, -H / 2, w, H, r);
    c.shadowColor = 'rgba(6,18,30,.35)'; c.shadowBlur = 12; c.shadowOffsetY = 3; c.fillStyle = '#fffdf6'; c.fill(); c.shadowColor = 'transparent'; c.lineWidth = 3 * k; c.strokeStyle = rang; c.stroke();
    const px = up ? Math.max(-w / 2 + r + h * .3, Math.min(w / 2 - r - h * .3, dx * .5)) : Math.sign(dx) * w / 2, py = up ? Math.sign(dy) * H / 2 : Math.max(-H / 2 + r, Math.min(H / 2 - r, dy * .5)), t = h * .34, q = [px + (up ? (dx - px) * .35 : Math.sign(dx) * tail), py + (up ? Math.sign(dy) * tail : (dy - py) * .35)];
    c.fillStyle = '#fffdf6'; c.beginPath(); up ? (c.moveTo(px - t, py), c.lineTo(...q), c.lineTo(px + t, py)) : (c.moveTo(px, py - t), c.lineTo(...q), c.lineTo(px, py + t)); c.stroke(); c.fill(); c.fillRect(up ? px - t + 1.5 * k : px - Math.sign(dx) * 3 * k - (dx < 0 ? 0 : 0) - 1.6 * k, up ? py - Math.sign(dy) * 3 * k - 1.6 * k : py - t + 1.5 * k, up ? 2 * t - 3 * k : 3.2 * k, up ? 3.2 * k : 2 * t - 3 * k);
    c.fillStyle = '#15293c'; c.font = `800 ${h}px "Baloo 2",Nunito,sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; L.out.forEach((s, i) => c.fillText(s, mukh / 2 - h * .1, (i - (L.out.length - 1) / 2) * h * 1.12 + h * .06));
    if (kiska) { const m = h * 3.5, mw = m * kiska.w / kiska.h, X_ = -w / 2 + mukh / 2 + h * .15; c.save(); c.beginPath(); c.roundRect(-w / 2 + 1.5 * k, -H / 2 - h * 1.4, mukh + h * .2, H + h * 1.4 - 1.5 * k, r); c.clip(); c.drawImage(kiska.im, X_ - mw / 2, H / 2 - m, mw, m); c.restore(); } c.restore();
    const box = [X, Y, w, H]; if (room) room.push(box); return box;
  }

  // ---- what a part feels and says at a moment, from the diary alone. ``chup``: nobody says or shows why he stands (it is just what is asked)
  const AATE = .55, JAATE = 1.5;
  function haal(K, h, t, band, chup) {
    if (band) return {bhaav: 'so'};
    const w = K.kaam(h.id, t), b = h.boli || {}, r = K.ruk && K.ruk(h.id, t);
    const evs = K.kaamF[h.id] || []; let e = null; for (const x of evs) if (x.t0 <= t) e = x; else break;
    if (w && !(e && e.ruki && t > e.ruki[0] && t < e.ruki[1])) { const s = window.Kaal.chala(w.e, t), was = new Set(w.e.liya.map(q => q[0])), naya = Math.min(...w.e.bana.filter(q => !was.has(q[0])).map(q => q[2] - w.e.t0)), ho = w.u > .72 && (naya === Infinity || s >= naya - .03);      // "ATP taiyaar!" is not said before there is one
      return s < AATE ? {bhaav: 'hairan', kaho: b.liya, se: w.e.t0} : {bhaav: ho ? 'khush' : 'josh', kaho: ho ? b.diya : s < AATE + JAATE ? b.liya : b.karta || b.liya, se: w.e.t0 + (ho ? 9 : s < AATE + JAATE ? 0 : 5)}; }
    if (r) { if (chup) return {bhaav: 'aam'}; const der = t - r.a, why = (r.why || [])[0], said = why && (b[why[0] === 'bhara' ? 'bhara' : 'khaali'] || {})[why[1]]; return {bhaav: der < 1.1 ? 'aam' : der < 1.9 ? 'hairan' : der > 8 ? 'udaas' : 'pareshan', kaho: der > 1.3 ? said : null, se: r.a, dukh: true}; }
    return e && t < e.t1 + .9 ? {bhaav: 'khush', kaho: b.diya, se: e.t1} : {bhaav: 'aam'};
  }

  // the same of one that carries (a cart and he who drives it, or one on foot): loaded, on its way, giving, coming back empty, or standing
  function haalGaadi(K, h, i, t, band, chup) {
    const b = h.boli || {}, v = K.gaadiPar(h.id, i, t), e = v.e, s = e ? t - e.t0 : 0; if (band) return {bhaav: 'udaas', kaho: b.band, se: K.run.band_se};
    if (e && e.k === 'jaana') return {bhaav: 'khush', kaho: s < 3 ? b.jaana : null, se: e.t0};
    if (e && e.k === 'lautna') return {bhaav: 'aam', kaho: s > .8 && s < 3.6 ? b.lautna : null, se: e.t0 + .8};
    if (e && (e.k === 'laad' || e.k === 'utaar')) return {bhaav: v.u > .6 ? 'khush' : 'aam', kaho: e.seat ? null : e.k === 'laad' ? v.u > .5 ? b.liya : null : s < 2.6 ? b.diya : null, se: e.t0};
    const r = v.q ? null : K.ruk(h.id, t, i); if (!r) return {bhaav: 'aam'}; if (chup) return {bhaav: 'aam'};
    const der = t - Math.max(r.a, v.se || 0), why = (r.why || [])[0], said = why && (b[why[0] === 'bhara' ? 'bhara' : 'khaali'] || {})[why[1]]; return {bhaav: der < 1 ? 'aam' : der < 1.8 ? 'hairan' : der > 9 ? 'udaas' : 'pareshan', kaho: der > 1.2 ? said : null, se: r.a, dukh: true};
  }

  // ---- one at a time speaks: he whose turn it is, or the one who has just begun to wait; and he is let finish. ``sab``: [{id, f, kaho, se, nag: [...], dikhe()}]
  const BOLE = 1.7;
  function bolnewala() {
    let ab = null; return {chup() { ab = null; }, chuno(K, o, sab, now) {
      let q = sab.filter(x => x.kaho && x.dikhe()); if (o.nag && o.nag.size) { const m = q.filter(x => (x.nag || []).some(n => n != null && (o.nag.has(n) || o.nag.has(+n)))); if (m.length) q = m; } if (o.kiski) q = q.filter(x => o.kiski.includes(x.f)); q.sort((a, b) => b.se - a.se);
      if (ab && (ab.K !== K || now < ab.a || o.kiski && !o.kiski.includes(ab.f) || !sab.some(x => x.id === ab.id && x.dikhe()) || !sab.some(x => x.id === ab.id && x.kaho) && now - ab.a > .9)) ab = null;
      if (q.length && (!ab || now - ab.a > BOLE)) { const p = q[0]; if (!ab || ab.id !== p.id || ab.kaho !== p.kaho) ab = {id: p.id, f: p.f, kaho: p.kaho, a: now, K}; } return ab; }};
  }

  // ---- sounds, made on the spot. They begin with the first touch, and can be shut
  let AC = null, chup = false; const awaaz = {
    chalu() { try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); if (AC.state === 'suspended') AC.resume(); } catch (e) { AC = null; } }, get band() { return chup; }, set band(v) { chup = v; },
    sur(f, d, kism = 'sine', g = .09, f1 = f, se = 0) { if (!AC || chup || AC.state !== 'running') return; const t = AC.currentTime + se, o = AC.createOscillator(), a = AC.createGain(); o.type = kism; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(Math.max(20, f1), t + d); a.gain.setValueAtTime(0, t); a.gain.linearRampToValueAtTime(g, t + .012); a.gain.exponentialRampToValueAtTime(.0006, t + d); o.connect(a).connect(AC.destination); o.start(t); o.stop(t + d + .05); },
    shor(d, g = .1, f = 1200, se = 0) { if (!AC || chup || AC.state !== 'running') return; const n = Math.floor(AC.sampleRate * d), b = AC.createBuffer(1, n, AC.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = (Math.random() * 2 - 1) * (1 - i / n); const s = AC.createBufferSource(), q = AC.createBiquadFilter(), a = AC.createGain(); s.buffer = b; q.type = 'bandpass'; q.frequency.value = f; a.gain.value = g; s.connect(q).connect(a).connect(AC.destination); s.start(AC.currentTime + se); },
    baja(k) { const A = awaaz; ({liya: () => A.sur(520, .11, 'sine', .06, 760), diya: () => A.sur(700, .12, 'sine', .05, 420), toot: () => { A.shor(.14, .16, 2400); A.sur(240, .12, 'triangle', .06, 90); }, bana: () => { A.sur(660, .14, 'sine', .07); A.sur(990, .22, 'sine', .06, 990, .09); }, ruka: () => { A.sur(220, .3, 'triangle', .09, 120); }, motor: () => { A.sur(62, .7, 'sawtooth', .05, 118); A.shor(.5, .05, 180); }, ghanti: () => [0, .16, .34].forEach(s => A.sur(1480, .22, 'sine', .03, 1470, s)), kiran: () => A.sur(300, .35, 'sine', .035, 1500),
      dhap: () => { A.shor(.12, .22, 260); A.sur(110, .14, 'sine', .12, 60); }, sahi: () => [523, 659, 784, 1047].forEach((f, i) => A.sur(f, .22, 'triangle', .08, f, i * .09)), galat: () => { A.sur(330, .22, 'triangle', .09, 300); A.sur(247, .4, 'triangle', .09, 200, .2); }, hathauda: () => { A.shor(.09, .4, 900); A.sur(180, .1, 'square', .05, 90); }, tap: () => A.sur(440, .05, 'sine', .04, 520)}[k] || (() => {}))(); }
  };

  // ---- the judge: what the child has said is judged before his eyes, with a face and a hammer (Navin named it among what was missed)
  let nyaay = null;
  // ``saada``: in a calm world only the word itself, aside from what is looked at (Navin, 30 December 2026, 11:55: "jaruri nhi tha ki judge hathoda maarta hi dikhe")
  function faisla(ok, kaha, saada) {
    if (typeof document === 'undefined') return; if (!nyaay) { nyaay = document.createElement('div'); nyaay.id = 'nyaay'; nyaay.setAttribute('role', 'status'); document.body.appendChild(nyaay); }
    nyaay.className = ''; nyaay.textContent = ''; const q = naya(300, 250), b = document.createElement('b'); b.textContent = kaha || (ok ? 'Sahi!' : 'Dobara socho'); if (saada) { nyaay.append(b); void nyaay.offsetWidth; nyaay.className = 'dikho saada ' + (ok ? 'sahi' : 'galat'); awaaz.baja(ok ? 'sahi' : 'galat'); return; } nyaay.append(q, b); void nyaay.offsetWidth; nyaay.className = 'dikho ' + (ok ? 'sahi' : 'galat'); const t0 = performance.now(), x = q.getContext('2d'), T = window.TEZ ? 120 : 1700; let baja = false; awaaz.baja('hathauda');
    const frame = now => { const s = (now - t0) / 1000; if (now - t0 > T || !nyaay.isConnected) { nyaay.className = ''; return; } x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, 300, 250); const u = kas(s / .22), g = s < .22 ? -1.15 + 1.45 * u * u : .3 - .5 * Math.abs(Math.sin((s - .22) * 9)) * Math.exp(-(s - .22) * 6);
      if (s > .2 && !baja) { baja = true; awaaz.baja(ok ? 'sahi' : 'galat'); } if (s > .2 && s < .75) chamak(x, [212, 196], 46, (s - .2) / .55, ok ? '#ffd43b' : '#ff8a70', 12); const hop = ok && s > .25 ? -9 * Math.abs(Math.sin((s - .25) * 8)) * Math.exp(-(s - .25) * 1.4) : 0; x.translate(0, hop);
      x.fillStyle = '#23303d'; x.beginPath(); x.moveTo(42, 240); x.quadraticCurveTo(48, 158, 112, 150); x.quadraticCurveTo(178, 158, 184, 240); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.moveTo(96, 150); x.lineTo(128, 150); x.lineTo(121, 190); x.lineTo(112, 178); x.lineTo(103, 190); x.fill();      // the gown and the bands
      x.fillStyle = '#d99a68'; x.strokeStyle = '#8f5d38'; x.lineWidth = 3; x.beginPath(); x.ellipse(112, 98, 48, 54, 0, 0, TAU); x.fill(); x.stroke(); x.fillStyle = '#f4f1ea'; x.strokeStyle = '#c9c2b4'; for (const [X, Y, r] of [[112, 42, 30], [80, 50, 24], [144, 50, 24], [60, 76, 19], [164, 76, 19], [55, 104, 16], [169, 104, 16], [57, 130, 14], [167, 130, 14]]) { x.beginPath(); x.arc(X, Y, r, 0, TAU); x.fill(); x.stroke(); }
      chehra(x, 112, 92, 1.12, ok ? 'khush' : s < .3 ? 'aam' : 'udaas', s, 2); x.setTransform(1, 0, 0, 1, 0, 0); x.fillStyle = '#7a4a22'; x.beginPath(); x.roundRect(176, 208, 76, 16, 6); x.fill(); x.save(); x.translate(262, 150); x.rotate(-g - .2); x.fillStyle = '#a5672f'; x.fillRect(-58, -5, 76, 10); x.fillStyle = '#7a4a22'; x.beginPath(); x.roundRect(-84, -24, 34, 48, 6); x.fill(); x.fillStyle = '#e4b04a'; x.fillRect(-73, -24, 6, 48); x.restore(); requestAnimationFrame(frame); }; requestAnimationFrame(frame);
  }
  return window.JAAN.ek = {PACK, anu, kit, naap, cheez: cheez0, golak, goli, chhaya, poonchh, kiranDhaar, lehar, badle, chamak, suraj, kiran, chehra, bolo, haal, haalGaadi, bolnewala, awaaz, faisla, likho, ease, mix};
};
