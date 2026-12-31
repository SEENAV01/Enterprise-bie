// Change one thing, guess, run both worlds together, then why (bie/brain/jaal_khel.py, bie.jaal-khel/1). The runs were made and checked
// beforehand; which choice is right comes with them, and is said only after the child has seen. The cards' drawing is the film player's own.
(() => {
  window.HISSE = window.PACK.hisse || {};
  const PACK = window.PACK, $ = id => document.getElementById(id), REDUCED = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const steps = []; PACK.khel.forEach(g => g.kadam.forEach((k, j) => steps.push({g, k, j, ho: false, phir: 0})));
  let at = 0, S = null, run = '', u = 0, playing = false, last = 0, phase = 'dekho', chuna = '', layer = null, things = [], after = null, manchan = null; const t0 = performance.now(), log = [];
  const el = (t, s, p) => { const e = document.createElement(t); if (s != null) e.textContent = s; if (p) p.appendChild(e); return e; };
  function bol(kind, big, small) { const b = $('bol'); b.className = 'on ' + kind; b.textContent = ''; el('b', big, b); if (small) el('span', small, b); }
  const chup = () => { $('bol').className = ''; };
  function manch() { const m = $('maidan'); m.textContent = ''; m.dataset.kitne = 1; const p = el('div', null, m); p.className = 'panel duniya';
    wsvg = sv('svg', {viewBox: '0 0 100 56.25', role: 'img', 'aria-label': S.g.naam || ''}, p); sv('defs', {}, wsvg);
    if (S.g.tasveer) { const im = sv('image', {x: 0, y: 0, width: 100, height: 56.25, preserveAspectRatio: 'none'}, wsvg); im.setAttribute('href', PACK.tasveer[S.g.tasveer]); } layer = sv('g', {}, wsvg); }
  function lagao(id) { run = id; layer.textContent = ''; manchan = S.g.manch ? window.MANCH[S.g.manch](layer, S.g.runs[id], S.g, PACK) : null; if (manchan) { things = []; paint(); return; } things = S.g.runs[id].map(x => ({x, C: PACK.cards[x.card], fn: thFns(x.taar), g: sv('g', {}, layer)})); paint(); }
  function paint() { const now = (performance.now() - t0) / 1000; if (manchan) manchan(u, playing);
    for (const h of things) { const m = Object.assign({}, h.x.maan); if (m.dikhe === 0) continue;
      for (const k in h.x.jod || {}) { const e = Object.assign({}, h.fn); h.x.jod[k].refs.forEach((r, i) => { e['r' + i] = r[0] === S.g.ghadi ? u : 0; }); m[k] = thNum(h.x.jod[k].e, e); }
      thPaint({g: h.g, C: h.C, now: m}, thDraw(h.C, thEnv(h.C, m, h.fn, REDUCED ? 0 : now, false))); } }
  function chalo(id, then) { if (run !== id) lagao(id); u = 0; playing = true; last = performance.now(); after = then; $('chalao').disabled = true; }
  function tick(now) { if (S && playing) { u = Math.min(S.g.U, u + Math.max(0, now - last) / 1000 * (window.TEZ || 1)); last = now; paint(); if (u >= S.g.U) { playing = false; $('chalao').disabled = false; const f = after; after = null; if (f) f(); } } requestAnimationFrame(tick); }
  function text2(a, b) { const l = $('lakshya'); l.textContent = ''; el('b', a, l); el('span', b, l); }
  function button(s, f) { const b = $('chalao'); b.hidden = false; b.disabled = false; b.textContent = s; b.onclick = f; }
  // a step is done by a right answer only; the run has shown the answer to a wrong one, so that ask comes back after the others, its choices in another order
  function agla() { const left = steps.map((s, i) => i).filter(i => i !== at && !steps[i].ho), on = left.find(i => i > at); return on != null ? on : left.length ? left[0] : S.ho ? -1 : at; }
  function done(ok = true) { if (ok) S.ho = true; else S.phir++; const n = $('raasta').children[at]; if (n) { n.classList.toggle('ho', S.ho); n.classList.toggle('phir', !S.ho); } const g = agla(); $('aage').hidden = g < 0; $('aage').textContent = g === at || g >= 0 && steps[g].phir && !steps[g].ho ? 'Phir koshish karo' : 'Aage'; $('dobara').hidden = !steps.every(s => s.ho); }
  function vikalp() { const c = $('chunav'), k = S.k; c.textContent = ''; c.hidden = false; document.body.classList.add('chunta'); const w = el('div', null, c); w.className = 'ch'; w.setAttribute('role', 'radiogroup'); w.setAttribute('aria-label', k.poochho); const row = el('div', null, w);
    const ids = Object.keys(k.vikalp); for (const id of ids.map((q, i) => ids[(i + S.phir) % ids.length])) { const b = el('button', null, row); b.type = 'button'; b.dataset.id = id; b.setAttribute('role', 'radio'); b.setAttribute('aria-checked', 'false'); el('b', k.vikalp[id], b);
      b.onclick = () => { if (phase !== 'socho') return; chuna = id; for (const q of row.children) q.setAttribute('aria-checked', q === b); $('chalao').disabled = false; bol('', `Tumhara andaaza: ${k.vikalp[id]}.`, 'Ab Chalao dabao aur khud dekho.'); }; } }
  const DIKHAO = {
    dekho() { text2(S.g.naam, S.k.bol); lagao(''); button('Chalao', () => chalo('', () => { done(); if (S.k.ant) { $('chalao').textContent = 'Dobara dekho'; bol('jeet', S.k.ant); } else bol('jeet', 'Yeh hai pehle wali duniya.', 'Ab ismein ek cheez badlenge. Aage dabao.'); })); },
    badlo() { text2(`${S.k.kya}. ${S.k.poochho}`, S.g.manch ? 'Pehle andaaza lagao, phir Chalao. Baayein pehle wala, daayein badla hua. Dono saath chalenge.' : 'Pehle andaaza lagao, phir Chalao. Feeka wala pehle ka hai, rangeen wala badla hua.'); lagao(S.k.run); vikalp();
      button('Chalao', () => { if (phase === 'khula') { chalo(S.k.run, null); return; } if (!chuna) return; phase = 'chal'; $('chunav').querySelectorAll('button').forEach(b => { b.disabled = true; }); chup(); chalo(S.k.run, khulo); }); $('chalao').disabled = true; }};
  function khulo() { const k = S.k, ok = chuna === k.sahi; phase = 'khula'; document.body.classList.add('khula'); log.push({sawaal: k.run, chuna, sahi: ok}); done(ok); $('chalao').textContent = 'Dobara dekho';
    if (ok) bol('jeet', `Sahi. ${k.vikalp[k.sahi]}.`, k.wajah); else bol('soch', `Tumne kaha: ${k.vikalp[chuna]}. Hua: ${k.vikalp[k.sahi]}.`, k.galat[chuna] + ' ' + k.wajah); }
  function jao(n) { at = Math.max(0, Math.min(steps.length - 1, n)); S = steps[at]; phase = S.k.kism === 'badlo' ? 'socho' : 'dekho'; u = 0; playing = false; after = null; chuna = ''; chup(); manch(); for (const id of ['aage', 'dobara', 'madad', 'nayi', 'chunav']) $(id).hidden = true; document.body.classList.remove('chunta', 'khula'); document.body.classList.add('ek'); $('jaankari').textContent = '';
    [...$('raasta').children].forEach((b, i) => { b.classList.toggle('ab', i === at); b.classList.toggle('ho', steps[i].ho); b.classList.toggle('phir', !steps[i].ho && steps[i].phir > 0); if (i === at) b.scrollIntoView({block: 'nearest', inline: 'center'}); }); $('naam').textContent = [PACK.kicker, S.g.naam].filter(Boolean).join(' · '); DIKHAO[S.k.kism](); }
  steps.forEach((s, i) => { const b = el('button', i + 1, $('raasta')); b.type = 'button'; b.setAttribute('aria-label', `Step ${i + 1}`); if (!s.j) b.className = 'pehla'; b.onclick = () => jao(i); });
  $('aage').onclick = () => jao(agla()); $('dobara').onclick = () => { steps.forEach(s => { s.ho = false; }); jao(0); };
  window.KHEL = {log, steps, jao, state: () => ({at, phase, u, playing, run, chuna})};
  jao(0); requestAnimationFrame(tick);
})();
