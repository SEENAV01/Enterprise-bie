// The covered thing answers, the child strikes out (bie/brain/pehchaan_khel.py, bie.pehchaan-khel/1). Who can still be is read from the
// table each time; no step carries a list of right strikes.
(() => {
  const PACK = window.PACK, $ = id => document.getElementById(id), steps = []; PACK.khel.forEach(g => g.kadam.forEach((k, j) => steps.push({g, k, j, ho: false})));
  let at = 0, S = null, dekha = {}, kate = new Set(), phase = 'socho', chuna = '', galat = 0, puchhe = 0; const log = [];
  const el = (t, s, p) => { const e = document.createElement(t); if (s != null) e.textContent = s; if (p) p.appendChild(e); return e; };
  const grp = id => S.g.samooh.find(x => x.id === id), lak = id => S.g.lakshan.find(x => x.id === id), shabd = (f, v) => lak(f).maan[v];
  const ho_sakta = (id, seen) => Object.keys(seen).every(f => !grp(id).hai[f] || grp(id).hai[f].includes(seen[f])), kyun = (id, seen) => Object.keys(seen).find(f => grp(id).hai[f] && !grp(id).hai[f].includes(seen[f]));
  const uska = (id, f) => grp(id).hai[f].map(v => shabd(f, v)).join(' ya ');
  function bol(kind, big, small) { const b = $('bol'); b.className = 'on ' + kind; b.textContent = ''; el('b', big, b); if (small) el('span', small, b); }
  function text2(a, b) { const l = $('lakshya'); l.textContent = ''; el('b', a, l); el('span', b, l); }
  function button(s, f, on) { const b = $('chalao'); b.hidden = false; b.disabled = !on; b.textContent = s; b.onclick = f; }
  function done() { S.ho = true; phase = 'khula'; document.body.classList.add('khula'); $('raasta').children[at].classList.add('ho'); $('chalao').hidden = true; $('aage').hidden = at >= steps.length - 1; $('dobara').hidden = at < steps.length - 1; }
  function khana(p, id, tap) { const x = grp(id), c = el(tap ? 'button' : 'div', null, p); c.className = 'khana'; c.dataset.id = id; const i = el('i', null, c); if (x.tasveer) { i.style.backgroundImage = `url(${PACK.tasveer[x.tasveer]})`; i.appendChild(document.createComment('')); } const u = el('u', null, c); el('b', x.naam, u); if (x.misaal) el('span', x.misaal, u); if (tap) { c.type = 'button'; c.onclick = () => tap(id, c); } return c; }
  function almaari(p, ids, tap) { const a = el('div', null, p), n = ids.length; a.className = 'almaari'; const row = n <= 4 ? 2 : n <= 6 || n === 9 ? 3 : 4, last = n % row || row, W = row * last; a.style.gridTemplateColumns = `repeat(${W},minmax(0,1fr))`; ids.forEach((id, i) => { khana(a, id, tap).style.gridColumn = `span ${i >= n - last ? W / last : W / row}`; }); return a; }
  const card = id => document.querySelector(`.khana[data-id="${id}"]`);
  function maidan() { const m = $('maidan'); m.textContent = ''; m.dataset.kitne = 1; return m; }
  const DIKHAO = {
    pehchaano() { text2(`Dabbe mein kaunsa ${S.g.cheez} chhupa hai?`, 'Sawaal poochho. Jo nahi ho sakta, use chhuo aur kaato. Jo aakhir mein bacha, wahi hai.'); const w = el('div', null, maidan()); w.className = 'sab';
      const d = el('div', null, w); d.className = 'dabba'; const box = el('div', null, d); box.className = 'dhaka'; el('div', '?', box).className = 'q'; const p = el('div', null, d); p.className = 'poochh';
      for (const f of S.g.lakshan) { const b = el('button', f.naam, p); b.type = 'button'; b.title = f.poochho; b.setAttribute('aria-label', f.poochho); b.onclick = () => poochho(f.id, b); }
      almaari(w, S.g.samooh.map(x => x.id), kaato); $('chalao').hidden = true; },
    farq() { const [a, b] = S.k.do; text2(`${grp(a).naam} ya ${grp(b).naam}? Sirf ek sawaal poochh sakte ho.`, 'Kaunsa sawaal dono ko alag kar dega? Chuno, phir Poochho dabao.'); const w = el('div', null, maidan()); w.className = 'do'; khana(w, a); khana(w, b);
      chunav(S.k.vikalp.map(f => [f, lak(f).naam])); button('Poochho', puchha, false); },
    badlo() { const x = grp(S.k.kaun), f = lak(S.k.lakshan); text2(`${x.misaal || x.naam} mein sab wahi, bas ek baat badli: ${f.naam}: ${shabd(S.k.lakshan, S.k.maan)}`, 'Ab ise kis khaane mein rakhoge? Chhuo, phir Rakho dabao.'); const w = el('div', null, maidan()); w.className = 'sab';
      const d = el('div', null, w); d.className = 'dabba'; d.style.gridTemplateRows = 'minmax(0,1fr)'; const box = el('div', null, d); box.className = 'dhaka'; if (x.tasveer) { const im = el('img', null, box); im.src = PACK.tasveer[x.tasveer]; im.alt = x.naam; } else el('div', '?', box).className = 'q';
      el('em', `${f.naam}: ${shabd(S.k.lakshan, S.k.maan)}`, box);
      almaari(w, S.k.vikalp, (id, c) => { if (phase !== 'socho') return; chuna = id; document.querySelectorAll('.khana').forEach(q => q.classList.toggle('chuna', q === c)); $('chalao').disabled = false; }); button('Rakho', rakho, false); }};
  function chunav(rows) { const c = $('chunav'); c.textContent = ''; c.hidden = false; document.body.classList.add('chunta'); const w = el('div', null, c); w.className = 'ch'; w.setAttribute('role', 'radiogroup'); const row = el('div', null, w);
    for (const [id, word] of rows) { const b = el('button', null, row); b.type = 'button'; b.dataset.id = id; b.setAttribute('role', 'radio'); b.setAttribute('aria-checked', 'false'); el('b', word, b); b.onclick = () => { if (phase !== 'socho') return; chuna = id; for (const q of row.children) q.setAttribute('aria-checked', q === b); $('chalao').disabled = false; }; } }
  // ---- the covered one
  function poochho(f, b) { if (phase !== 'socho') return; b.disabled = true; b.classList.add('chuna'); if (!S.k.namuna[f]) { puchhe++; b.textContent = lak(f).naam + ': '; el('b', 'lagta nahi', b); bol('madad', `${lak(f).naam}: yeh sawaal is par lagta hi nahi.`, 'Isse abhi kuchh pata nahi chala. Doosra sawaal poochho.'); return; } dekha[f] = S.k.namuna[f]; b.textContent = lak(f).naam + ': '; el('b', shabd(f, dekha[f]), b);
    const out = S.g.samooh.filter(x => !kate.has(x.id) && !ho_sakta(x.id, dekha)).length; bol('madad', `${lak(f).naam}: ${shabd(f, dekha[f])}.`, out ? 'Ab almaari dekho: kaun yeh nahi ho sakta? Use chhuo.' : 'Isse koi nahi kata. Socho, kaunsa sawaal inhe alag karega?'); }
  function kaato(id, c) { if (phase !== 'socho' || kate.has(id)) return; const f = kyun(id, dekha);
    if (!f) { galat++; c.classList.remove('hila'); void c.offsetWidth; c.classList.add('hila'); const n = Object.keys(dekha), g = n[n.length - 1]; bol('soch', `Ruko. ${grp(id).naam} abhi bhi ho sakta hai.`, !n.length ? 'Pehle ek sawaal poochho.' : grp(id).hai[g] ? `${grp(id).naam} · ${lak(g).naam}: ${uska(id, g)}. Yahi to jawab mila hai.` : 'Ab tak ke kisi jawab se yeh nahi katta.'); return; }
    kate.add(id); c.classList.add('kata'); c.setAttribute('aria-disabled', 'true'); bol('', `${grp(id).naam} kata.`, `${grp(id).naam} · ${lak(f).naam}: ${uska(id, f)}. Yahan jawab hai: ${shabd(f, dekha[f])}.`);
    const left = S.g.samooh.filter(x => !kate.has(x.id)); if (left.length === 1) { const x = left[0], box = document.querySelector('.dhaka'), q = Object.keys(dekha).length + puchhe, best = S.k.raasta.length; card(x.id).classList.add('jeeta'); box.querySelector('.q').remove();
      if (x.tasveer) { const im = document.createElement('img'); im.src = PACK.tasveer[x.tasveer]; im.alt = x.naam; box.prepend(im); } const k = el('div', x.naam, box); k.className = 'kaun'; if (x.misaal) el('span', x.misaal, k);
      log.push({kism: 'pehchaano', sahi: x.id, sawaal: q, kam: best, galat}); done(); bol('jeet', `Pakda! Yeh ${x.naam} hai.`, q > best ? `Tumne ${q} sawaal poochhe. ${best} mein bhi ho jaata: ${S.k.raasta.map(r => lak(r).naam).join(', phir ')}.` : `Sirf ${q} sawaal mein. Isse kam mein nahi ho sakta tha.`); } }
  // ---- two that look alike
  function puchha() { if (!chuna) return; const [a, b] = S.k.do, ok = S.k.sahi.includes(chuna); for (const id of [a, b]) { const c = card(id), old = c.querySelector('em'); if (old) old.remove(); el('em', `${lak(chuna).naam}: ${uska(id, chuna)}`, c); }
    log.push({kism: 'farq', do: [a, b], chuna, sahi: ok}); if (ok) { document.querySelectorAll('#chunav button').forEach(q => { q.disabled = true; }); done(); bol('jeet', 'Bas, dono alag ho gaye.', `Jawab alag aaya: ${grp(a).naam}: ${uska(a, chuna)}. ${grp(b).naam}: ${uska(b, chuna)}.`); }
    else bol('soch', 'Dono ka ek hi jawab aaya. Isse kuchh pata nahi chala.', 'Doosra sawaal chuno: aisa, jiska jawab dono mein alag ho.'); }
  // ---- one feature other than it is
  function rakho() { if (!chuna) return; const seen = {}; const x = grp(S.k.kaun); for (const f in x.hai) seen[f] = x.hai[f][0]; seen[S.k.lakshan] = S.k.maan; const f = kyun(chuna, seen), c = card(chuna); log.push({kism: 'badlo', kaun: S.k.kaun, chuna, sahi: chuna === S.k.sahi});
    if (chuna === S.k.sahi) { c.classList.add('jeeta'); done(); bol('jeet', `Haan, ab yeh ${grp(chuna).naam} hoga.`, `${x.naam} aur ${grp(chuna).naam} ke beech yahi ek baat ka farq hai: ${lak(S.k.lakshan).naam}.`); }
    else { c.classList.remove('hila'); void c.offsetWidth; c.classList.add('hila'); bol('soch', `${grp(chuna).naam} nahi ho sakta.`, f ? `${grp(chuna).naam} · ${lak(f).naam}: ${uska(chuna, f)}. Iska jawab hai: ${shabd(f, seen[f])}.` : 'Ek baar phir se dekho.'); } }
  function jao(n) { at = Math.max(0, Math.min(steps.length - 1, n)); S = steps[at]; dekha = {}; kate = new Set(); phase = 'socho'; chuna = ''; galat = 0; puchhe = 0; $('bol').className = ''; for (const id of ['aage', 'dobara', 'madad', 'nayi', 'chunav']) $(id).hidden = true; document.body.classList.remove('chunta', 'khula'); $('jaankari').textContent = '';
    [...$('raasta').children].forEach((b, i) => { b.classList.toggle('ab', i === at); b.classList.toggle('ho', steps[i].ho); if (i === at) b.scrollIntoView({block: 'nearest', inline: 'center'}); }); $('naam').textContent = [PACK.kicker, S.g.naam].filter(Boolean).join(' · '); DIKHAO[S.k.kism](); }
  steps.forEach((s, i) => { const b = el('button', i + 1, $('raasta')); b.type = 'button'; b.setAttribute('aria-label', `Step ${i + 1}`); if (!s.j) b.className = 'pehla'; b.onclick = () => jao(i); });
  $('aage').onclick = () => jao(at + 1); $('dobara').onclick = () => { steps.forEach(s => { s.ho = false; }); jao(0); };
  window.KHEL = {log, steps, jao, state: () => ({at, phase, dekha, kate: [...kate], chuna})}; jao(0);
})();
