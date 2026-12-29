// Shut a part and say what stops; see what went wrong and find the part (bie/brain/dhaara_khel.py, bie.dhaara-khel/1). Every run was
// made and checked beforehand; this page only plays them and hears the child. Nothing here knows a subject, a picture or a part by
// its name. The cards' drawing (thEnv, thDraw, thPaint ...) is the film player's own.
(() => {
  const PACK = window.PACK, $ = id => document.getElementById(id), REDUCED = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const steps = []; PACK.khel.forEach((g, i) => g.kadam.forEach((k, j) => steps.push({g, k, i, j, ho: false})));
  let at = 0, S = null, run = '', u = 0, playing = false, last = 0, phase = 'socho', chune = new Set(), layer = null, marks = null, hits = {}, things = [], after = null, t0 = performance.now(), missed = 0;
  const log = [];
  const part = id => S.g.hisse.find(h => h.id === id), naam = id => part(id).naam, text = (e, s) => { e.textContent = s; return e; };
  const el = (t, s, p) => { const e = document.createElement(t); if (s != null) e.textContent = s; if (p) p.appendChild(e); return e; };
  function bol(kind, big, small) { const b = $('bol'); b.className = 'on ' + kind; b.textContent = ''; el('b', big, b); if (small) el('span', small, b); }
  const chup = () => { $('bol').className = ''; };

  // ---- the picture and one run of it
  function manch() { const m = $('maidan'); m.textContent = ''; m.dataset.kitne = 1; const p = el('div', null, m); p.className = 'panel duniya';
    wsvg = sv('svg', {viewBox: '0 0 100 56.25', role: 'img', 'aria-label': S.g.naam || ''}, p); sv('defs', {}, wsvg);
    const im = sv('image', {x: 0, y: 0, width: 100, height: 56.25, preserveAspectRatio: 'none'}, wsvg); im.setAttribute('href', PACK.tasveer[S.g.tasveer]);
    layer = sv('g', {}, wsvg); marks = sv('g', {}, wsvg); const over = sv('g', {}, wsvg); hits = {};
    for (const h of S.g.hisse) { const d = 'M' + h.poly.map(q => q.join(' ')).join('L') + 'Z', e = sv('path', {d, fill: 'rgba(255,255,255,0)', stroke: 'none', 'stroke-width': .75, 'stroke-linecap': 'round', 'pointer-events': 'all', tabindex: 0, role: 'button', 'aria-label': h.naam, style: 'cursor:pointer;outline:none'}, over);
      e.addEventListener('click', () => chhua(h.id)); e.addEventListener('keydown', v => { if (v.key === 'Enter' || v.key === ' ') { v.preventDefault(); chhua(h.id); } }); hits[h.id] = e; } }
  function lagao(id) { run = id; layer.textContent = ''; things = S.g.runs[id].map(x => ({x, C: PACK.cards[x.card], fn: thFns(x.taar), g: sv('g', {}, layer)})); paint(); }
  function paint() { const now = (performance.now() - t0) / 1000;
    for (const h of things) { const m = Object.assign({}, h.x.maan); if (m.dikhe === 0) continue;
      for (const k in h.x.jod || {}) { const e = Object.assign({}, h.fn); h.x.jod[k].refs.forEach((r, i) => { e['r' + i] = r[0] === S.g.ghadi ? u : 0; }); m[k] = thNum(h.x.jod[k].e, e); }
      if (S.k.kism === 'pakdo' && phase !== 'khula') m.band = 0;                          // nobody says which one is shut
      thPaint({g: h.g, C: h.C, now: m}, thDraw(h.C, thEnv(h.C, m, h.fn, REDUCED ? 0 : now, false))); } }
  function chalo(id, then) { if (run !== id) lagao(id); u = 0; playing = true; last = performance.now(); after = then; $('chalao').disabled = true; }
  function tick(now) { if (S) { if (playing) { u = Math.min(S.g.U, u + Math.max(0, now - last) / 1000 * (window.TEZ || 1)); last = now; }
      paint(); if (playing && u >= S.g.U) { playing = false; $('chalao').disabled = false; const f = after; after = null; if (f) f(); } } requestAnimationFrame(tick); }

  // ---- what the child has touched
  function rang() { for (const id in hits) { const on = chune.has(id); hits[id].setAttribute('stroke', on ? '#ffcf3f' : 'none'); hits[id].setAttribute('stroke-dasharray', on ? '1.7 1.6' : ''); hits[id].setAttribute('fill', on ? 'rgba(255,207,63,.28)' : 'rgba(255,255,255,0)'); hits[id].setAttribute('aria-pressed', on); } }
  function nishaan(id, ok, word, tum) { const p = part(id).poly, x = p.reduce((a, q) => a + q[0], 0) / p.length, y = p.reduce((a, q) => a + q[1], 0) / p.length, g = sv('g', {}, marks);
    sv('circle', {cx: x, cy: y, r: 2.5, fill: ok ? '#1d8a4a' : '#e8502f', stroke: '#fff', 'stroke-width': .4}, g); sv('path', {d: ok ? `M${x - 1.2} ${y}l.9 1 1.6-2` : `M${x - 1} ${y - 1}l2 2M${x + 1} ${y - 1}l-2 2`, stroke: '#fff', 'stroke-width': .7, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round'}, g);
    if (word) { const w = sv('text', {x, y: y + 5, 'text-anchor': 'middle', 'font-size': 2.1, fill: '#fff', stroke: '#0b1622', class: 'vtx'}, g); w.textContent = word; if (tum) { const v = sv('text', {x, y: y + 7.2, 'text-anchor': 'middle', 'font-size': 1.8, fill: '#ffd9cf', stroke: '#0b1622', class: 'vtx'}, g); v.textContent = tum; } } }
  function chhua(id) { const k = S.k;
    if (k.kism === 'dekho') { bol('madad', part(id).kaam, 'Aur kisi hisse ko chhuo, ya Chalao dabao.'); chune = new Set([id]); rang(); return; }
    if (phase === 'socho' && k.kism === 'rukega') { if (id === k.band) { bol('madad', part(id).kaam, 'Yeh band hai. Baaki mein se chuno.'); return; }
      if (chune.has(id)) chune.delete(id); else chune.add(id); rang(); $('chalao').disabled = false; bol('', part(id).kaam, chune.has(id) ? 'Tumne kaha: yahan kaam ruk jaayega.' : 'Tumne kaha: yahan kaam chalta rahega.'); return; }
    if (phase === 'pakdo') { chune = new Set([id]); rang(); jaancho(); return; }
    if (phase === 'khula') bol('madad', part(id).kaam, k.kyun && k.kyun[id] || ''); }

  // ---- a step
  const DIKHAO = {
    dekho() { text2('Pehle dekho: sab chal raha hai', 'Kisi hisse ko chhuo, woh apna kaam batayega. Phir Chalao.'); lagao(''); button('Chalao', () => chalo('', () => { S.ho = true; done(); bol('jeet', 'Dekha? Ek hisse ka banaya doosre ka khaana hai.', 'Ab ek hissa band karenge. Socho kya hoga.'); })); },
    rukega() { text2(`${naam(S.k.band)} band. Ab aur kahan kaam ruk jaayega?`, 'Jahan-jahan ruk jaayega un sab hisson ko chhuo, phir Chalao.'); lagao(S.k.band); const n = $('nayi'); n.hidden = false; n.textContent = 'Kahin nahi rukega'; n.onclick = () => { chune.clear(); rang(); $('chalao').disabled = false; bol('', 'Tumne kaha: baaki sab chalte rahenge.', 'Ab Chalao dabao aur dekho.'); };
      button('Chalao', () => { if (phase !== 'socho') return; phase = 'chal'; $('nayi').hidden = true; chup(); chalo(S.k.band, rukaDekho); }); $('chalao').disabled = true; },
    pakdo() { text2('Ek hissa chupke se band hai. Kaunsa?', 'Chalao. Dekho kahan kya jam gaya aur kya nahi pahuncha. Phir us hisse ko chhuo.'); lagao(S.k.band); button('Chalao', () => { phase = 'chal'; chune.clear(); rang(); chup(); chalo(S.k.band, () => { phase = 'pakdo'; bol('madad', 'Kaunsa hissa band hai? Use chhuo.', 'Dobara dekhna ho to Chalao dabao.'); }); }); }};
  function text2(a, b) { const l = $('lakshya'); l.textContent = ''; el('b', a, l); el('span', b, l); }
  function button(s, f) { const b = $('chalao'); b.hidden = false; b.disabled = false; b.textContent = s; b.onclick = f; }
  function done() { const n = $('raasta').children[at]; if (n) n.classList.add('ho'); $('aage').hidden = at >= steps.length - 1; $('dobara').hidden = at < steps.length - 1; }
  function rukaDekho() { const k = S.k, ids = S.g.hisse.map(h => h.id).filter(id => id !== k.band), wrong = ids.filter(id => chune.has(id) !== k.sahi.includes(id)); phase = 'khula'; const said = new Set(chune); chune.clear(); rang();
    for (const id of ids) nishaan(id, said.has(id) === k.sahi.includes(id), k.sahi.includes(id) ? 'kaam ruka' : 'kaam chala', said.has(id) === k.sahi.includes(id) ? '' : said.has(id) ? 'tumne: rukega' : 'tumne: chalega');
    log.push({kism: 'rukega', band: k.band, kaha: [...said], galat: wrong}); S.ho = true; done();
    if (!wrong.length) bol('jeet', 'Bilkul sahi!', k.sahi.length ? k.kyun[k.sahi[k.sahi.length - 1]] : 'Koi nahi ruka: ' + k.kyun[ids[0]]); else bol('soch', `${naam(wrong[0])}: ${part(wrong[0]).kya} ${k.sahi.includes(wrong[0]) ? 'ruk gaya' : 'chalta raha'}.`, k.kyun[wrong[0]]); }
  function jaancho() { const id = [...chune][0], k = S.k; log.push({kism: 'pakdo', band: k.band, kaha: id});
    if (id === k.band) { phase = 'khula'; chune.clear(); rang(); nishaan(id, true, 'band'); S.ho = true; done(); bol('jeet', `Pakda! ${naam(id)} band tha.`, k.nateeja); return; }
    missed++; phase = 'chal'; bol('soch', `Agar ${naam(id)} band hota, to aisa hota. Dekho.`, 'Yeh tumhare jawab ki duniya hai.');
    chalo(id, () => { phase = 'pakdo'; chune.clear(); rang(); lagao(k.band); u = S.g.U; bol('soch', 'Fark dikha? Asli tasveer yeh hai.', missed > 1 ? 'Jahan kuch jam gaya, uske theek aage wala hissa dekho.' : 'Phir se chuno, ya Chalao dabakar dobara dekho.'); }); }
  function kunji() { const j = $('jaankari'); j.textContent = ''; for (const c of S.g.cheez) { const s = el('span', null, j), d = document.createElement('i'); d.style.cssText = `display:inline-block;width:.85em;height:.85em;border-radius:50%;margin-right:.4em;vertical-align:-.06em;border:1.5px solid #0b1622;background:${THC[c.rang] || c.rang}`; s.append(d, c.naam); } }      // what each colour is
  function jao(n) { at = Math.max(0, Math.min(steps.length - 1, n)); S = steps[at]; phase = 'socho'; u = 0; playing = false; after = null; chune = new Set(); missed = 0; chup(); manch(); document.body.classList.add('ek'); $('aage').hidden = true; $('dobara').hidden = true; $('madad').hidden = true; $('nayi').hidden = true; kunji();
    [...$('raasta').children].forEach((b, i) => { b.classList.toggle('ab', i === at); b.classList.toggle('ho', steps[i].ho); if (i === at) b.scrollIntoView({block: 'nearest', inline: 'center'}); }); $('naam').textContent = [PACK.kicker, S.g.naam].filter(Boolean).join(' · '); DIKHAO[S.k.kism](); rang(); }
  steps.forEach((s, i) => { const b = el('button', i + 1, $('raasta')); b.type = 'button'; b.setAttribute('aria-label', `Step ${i + 1}`); if (!s.j) b.className = 'pehla'; b.onclick = () => jao(i); });
  $('aage').onclick = () => jao(at + 1); $('dobara').onclick = () => { steps.forEach(s => { s.ho = false; }); jao(0); };
  window.KHEL = {log, steps, jao, chhua, state: () => ({at, phase, u, playing, run, chune: [...chune]})};
  jao(0); requestAnimationFrame(tick);
})();
