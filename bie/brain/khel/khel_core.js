/* BIE khel: the section's revision game, played from a game form (bie.khel/1).
   Every protein or thing with a part in the process is a character with a face; its line leaves its mouth in a soap
   bubble that pops into the text, with no box around it, the key words in their own colours, each lighting its thing
   in the same colour as it is said (tap one: its thing lights up). A book line is said the same way (a card only when the
   form's book_style is "card"); no line or label names the book (Navin, 13 December 2026). The child decides before the world moves. Help is a ladder: a hint, then a shown example,
   then the same question again changed. Round 1 with names and book lines, round 2 from memory (plus the form's "what
   if"), round 3 in a mirrored world; a final challenge with no help, whose mistakes come first next time. Own answers
   score 2, hinted 1, shown 0; "why" answers count double. */
window.Khel = (() => {
  const FAST = /[?&]fast=1/.test(location.search);   // tests only: lines are skipped quickly, moves run at 4x
  const SPEED = FAST ? .25 : 1;
  const wait = ms => new Promise(r => setTimeout(r, ms * SPEED));
  const ease = {
    inOut: t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
    out: t => 1 - Math.pow(1 - t, 3),
    back: t => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
    lin: t => t
  };
  const tween = (ms, fn, e = ease.inOut) => new Promise(res => {
    const t0 = performance.now(); ms = Math.max(16, ms * SPEED);
    // a frame's time can be a little before the tween began (job kh4: a circle's radius went negative at 4x speed)
    const step = now => { const t = Math.max(0, Math.min(1, (now - t0) / ms)); fn(e(t), t); if (t < 1) requestAnimationFrame(step); else res(); };
    requestAnimationFrame(step);
  });
  let NS = 'khel';
  const store = {
    get(k, d) { try { const v = localStorage.getItem(NS + ':' + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(NS + ':' + k, JSON.stringify(v)); } catch (e) { } }
  };
  const shuffle = a => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
  const PERSON = window.KhelPerson || '';   // the cartoon friend (khel_mech.js draws him)
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
  let LINES = {}, F = null;

  const bytesOf = uri => { const s = atob(uri.slice(uri.indexOf(',') + 1)), a = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) a[i] = s.charCodeAt(i); return a.buffer; };

  /* ---------------- sound: synthesized effects, a soft music bed, the characters' recorded lines ---------------- */
  const AU = {
    ctx: null, on: true, buf: {}, cur: null,
    init() {
      if (!this.ctx) {
        try {
          const C = window.AudioContext || window.webkitAudioContext; this.ctx = new C();
          this.master = this.ctx.createGain(); this.master.gain.value = this.on ? 1 : 0; this.master.connect(this.ctx.destination);
          this.fx = this.ctx.createGain(); this.fx.gain.value = .5; this.fx.connect(this.master);
          this.mus = this.ctx.createGain(); this.mus.gain.value = 0; this.mus.connect(this.master);
          this.vo = this.ctx.createGain(); this.vo.gain.value = 1; this.vo.connect(this.master);
          const n = this.ctx.sampleRate; this.noise = this.ctx.createBuffer(1, n, n);
          const d = this.noise.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
        } catch (e) { this.ctx = null; }
      }
      if (this.ctx && this.ctx.state === 'suspended') this.ctx.resume().catch(() => { });
    },
    toggle() { this.on = !this.on; store.set('sound', this.on); if (this.master) this.master.gain.setTargetAtTime(this.on ? 1 : 0, this.ctx.currentTime, .05); return this.on; },
    load() {
      if (!this.ctx) return;
      Object.keys(LINES).forEach(id => {
        if (this.buf[id] || !LINES[id].f) return;
        this.buf[id] = 'loading';
        // a voice inside the page is read from its own text: the artifact viewer's content policy refuses fetch() of a
        // data: address, so in the viewer every voice failed and the characters spoke without sound (Navin, 13 December)
        const f = LINES[id].f, bytes = f.startsWith('data:') ? Promise.resolve().then(() => bytesOf(f)) : fetch(f).then(r => r.arrayBuffer());
        bytes.then(a => this.ctx.decodeAudioData(a)).then(b => { this.buf[id] = b; }).catch(() => { this.buf[id] = null; });
      });
    },
    tone(type, f0, f1, dur, vol = .3, at = 0) {
      if (!this.ctx) return; const c = this.ctx, t = c.currentTime + at;
      const o = c.createOscillator(), g = c.createGain(); o.type = type;
      o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(Math.max(20, f1), t + dur);
      g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + Math.min(.02, dur / 4)); g.gain.exponentialRampToValueAtTime(.0008, t + dur);
      o.connect(g); g.connect(this.fx); o.start(t); o.stop(t + dur + .05);
    },
    hiss(dur, f0, f1, vol = .25, at = 0, q = 1.2) {
      if (!this.ctx) return; const c = this.ctx, t = c.currentTime + at;
      const s = c.createBufferSource(); s.buffer = this.noise; const bp = c.createBiquadFilter(); bp.type = 'bandpass'; bp.Q.value = q;
      bp.frequency.setValueAtTime(f0, t); bp.frequency.exponentialRampToValueAtTime(f1, t + dur);
      const g = c.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + dur * .2); g.gain.exponentialRampToValueAtTime(.001, t + dur);
      s.connect(bp); bp.connect(g); g.connect(this.fx); s.start(t); s.stop(t + dur + .05);
    },
    sfx(name) {
      if (!this.ctx) return;
      const T = this.tone.bind(this), N = this.hiss.bind(this);
      ({
        pick: () => T('sine', 520, 880, .09, .22), back: () => T('sine', 500, 300, .12, .15), tap: () => T('sine', 700, 900, .06, .15),
        good: () => { T('sine', 1046, 1046, .16, .2); T('sine', 1318, 1318, .22, .2, .09); T('sine', 1568, 1568, .3, .16, .18); },
        bad: () => { T('square', 150, 110, .28, .12); T('sawtooth', 110, 70, .35, .1, .05); N(.25, 400, 200, .15); },
        zap: () => { N(.45, 600, 4000, .2); T('sine', 300, 1600, .4, .18); T('triangle', 900, 2400, .25, .1, .1); },
        pop: () => T('sine', 380, 1300, .08, .25), whoosh: () => N(.42, 300, 1800, .22, 0, .8), hop: () => T('sine', 420, 760, .12, .18),
        pump: () => { T('sine', 120, 60, .2, .35); T('sine', 130, 60, .2, .3, .22); N(.2, 900, 300, .1, .05); },
        crack: () => { N(.25, 2500, 800, .3); N(.18, 1800, 600, .25, .12); T('square', 90, 60, .2, .08); },
        seal: () => { T('sine', 900, 500, .25, .15); T('sine', 1318, 1318, .3, .14, .2); },
        spin: () => { const c = this.ctx, t = c.currentTime; const o = c.createOscillator(), f = c.createBiquadFilter(), g = c.createGain(); o.type = 'sawtooth'; o.frequency.setValueAtTime(60, t); o.frequency.exponentialRampToValueAtTime(240, t + 1.6); o.frequency.exponentialRampToValueAtTime(90, t + 2.6); f.type = 'lowpass'; f.frequency.value = 700; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.12, t + .3); g.gain.exponentialRampToValueAtTime(.001, t + 2.7); o.connect(f); f.connect(g); g.connect(this.fx); o.start(t); o.stop(t + 2.8); },
        sparkle: () => { for (let i = 0; i < 6; i++) T('sine', 1800 + Math.random() * 1600, 2400 + Math.random() * 1200, .12, .07, i * .06); },
        win: () => { [523, 659, 784, 1046, 1318].forEach((f, i) => T('triangle', f, f, .35, .16, i * .12)); },
        book: () => { T('sine', 660, 660, .12, .1); T('sine', 990, 990, .18, .08, .08); },
        blow: () => { N(.32, 500, 1400, .1, 0, 2.5); T('sine', 300, 620, .3, .06); },
        // Navin, 14 December 2026: "shoot sound", "hurray sound"; each mechanism's own sound
        shoot: () => { N(.16, 3200, 700, .38, 0, .9); T('sine', 170, 45, .28, .45); T('square', 95, 40, .14, .12); },
        stretch: () => T('sawtooth', 110, 240, .32, .05),
        thud: () => { T('sine', 120, 50, .22, .4); N(.12, 400, 150, .2); },
        gavel: () => { T('square', 220, 90, .09, .25); N(.08, 1200, 400, .25); T('sine', 160, 80, .18, .2, .02); },
        coin: () => { T('triangle', 1975, 1975, .07, .14); T('triangle', 2637, 2637, .16, .12, .06); },
        stamp: () => { T('square', 140, 70, .12, .22); N(.1, 900, 300, .2); },
        clink: () => { T('triangle', 1760, 1720, .16, .16); T('sine', 2637, 2600, .22, .09, .02); },
        belt: () => { T('sawtooth', 70, 72, .7, .05); for (let i = 0; i < 5; i++) T('square', 900, 700, .03, .05, .1 + i * .12); },
        smirk: () => { T('sine', 300, 520, .14, .14); T('sine', 520, 380, .2, .12, .14); },
        catch: () => { T('sine', 660, 990, .08, .2); T('sine', 990, 1320, .1, .15, .06); },
        whistle: () => { T('sine', 1420, 1500, .45, .11); T('sine', 1780, 1880, .42, .07, .04); N(.3, 320, 220, .12, .42); },
        cheer: () => { for (let i = 0; i < 7; i++) N(.9 + Math.random() * .4, 700 + Math.random() * 900, 1000 + Math.random() * 1300, .09, i * .04, .6);
          T('sawtooth', 330, 660, .42, .05, .05); [784, 988, 1175, 1568].forEach((f, i) => T('triangle', f, f, .3, .14, .15 + i * .1)); }
      }[name] || (() => { }))();
    },
    music(on) {
      if (!this.ctx) return;
      if (!on) { if (this.mtimer) clearInterval(this.mtimer); this.mtimer = null; this.mus.gain.setTargetAtTime(0, this.ctx.currentTime, .4); return; }
      if (this.mtimer) return;
      this.mus.gain.setTargetAtTime(.4, this.ctx.currentTime, 1);
      const chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]];
      let k = 0;
      const bar = () => {
        const c = this.ctx, t = c.currentTime, ch = chords[k++ % 4];
        ch.forEach((f, i) => {
          const o = c.createOscillator(), g = c.createGain(); o.type = i ? 'sine' : 'triangle'; o.frequency.value = f / (i ? 1 : 2);
          g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.05, t + 1.2); g.gain.linearRampToValueAtTime(0, t + 4.1);
          o.connect(g); g.connect(this.mus); o.start(t); o.stop(t + 4.2);
        });
      };
      bar(); this.mtimer = setInterval(bar, 4000);
    },
    stop() { if (this.cur) { try { this.cur.onended = null; this.cur.stop(); } catch (e) { } this.cur = null; } if (this.endCur) { const f = this.endCur; this.endCur = null; f(); } },
    say(id) {   // resolves when the line ends, or is cut short by the child answering
      const L = LINES[id]; if (!L) return Promise.resolve();
      this.stop();
      if (FAST) return new Promise(res => { const t = setTimeout(() => { this.endCur = null; res(); }, 220); this.endCur = () => { clearTimeout(t); res(); }; });
      const b = this.buf[id];
      if (this.ctx && b && b !== 'loading') {
        const s = this.ctx.createBufferSource(); s.buffer = b; s.connect(this.vo);
        this.mus.gain.setTargetAtTime(.12, this.ctx.currentTime, .15);
        s.start(); this.cur = s;
        return new Promise(res => {
          const end = () => { if (this.cur === s) this.cur = null; this.endCur = null; this.mus.gain.setTargetAtTime(.4, this.ctx.currentTime, .6); res(); };
          this.endCur = end; s.onended = end;
        });
      }
      return new Promise(res => { const t = setTimeout(() => { this.endCur = null; res(); }, (L.d || 2) * 1000 + 150); this.endCur = () => { clearTimeout(t); res(); }; });
    }
  };
  const ACT_SOUND = {wake: 'zap', light: 'zap', hop: 'hop', bring: 'pop', split: 'pop', carry: 'whoosh', join: 'pop', flow: 'spin', leak: 'crack', seal: 'seal'};
  const ACT_AFTER = {carry: 'pump', join: 'sparkle', flow: 'sparkle'};

  /* ---------------- frame ---------------- */
  let view = null, frame, fx, hud, screen, run = null, WHO = {}, TERMS = [], TERM_RE = /$^/, TERM_C = {}, MECH = null;
  // a key word in the colour of what it names: a speaker's own colour, else one of these, the same all game long
  const PAL = ['#0b7285', '#c2255c', '#5f3dc4', '#d9480f', '#2b8a3e', '#1864ab', '#a61e4d', '#862e9c', '#e67700', '#087f5b'];
  const mark = s => esc(s).replace(TERM_RE, (m0, w) => {
    const t = TERMS.find(x => x[0] === w) || [w, null], key = t[1] || w;
    return `<b class="term" data-t="${esc(t[1] || '')}" style="--tc:${TERM_C[key] || '#0b5f56'}">${w}</b>`;
  });
  /* a molecule's formula as the screen writes it (from BIE's molecule kit, where RDKit wrote it from the structure;
     never from memory): digits low, the charge high, or the kit's own "shown" (Pi: HPO₄²⁻) */
  const SUB = '₀₁₂₃₄₅₆₇₈₉', SUP = {0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹', '+': '⁺', '-': '⁻'};
  const fmla = k => {
    const m = ((F.kit || {}).molecules || {})[k] || {};
    if (m.shown) return m.shown;
    if (!m.formula) return '';
    const g = /^(.*?)([+-])(\d*)$/.exec(m.formula), body = (g ? g[1] : m.formula).replace(/\d/g, d => SUB[+d]);
    return g ? body + (g[3] && g[3] !== '1' ? [...g[3]].map(c => SUP[c]).join('') : '') + SUP[g[2]] : body;
  };
  const SP_NAME = {CO2: 'CO₂', H2O: 'H₂O', O2: 'O₂', 'H+': 'H⁺', 'e-': 'e⁻', Pi: 'Pi', 'NADP+': 'NADP⁺', 'HCO3-': 'HCO₃⁻'};
  const spName = k => { const t = Object.values(F.things || {}).find(x => x.what === k); return (t && t.label) || SP_NAME[k] || k; };
  const escRe = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  function fit() {
    if (!frame) return;
    const W = window.innerWidth, H = window.innerHeight;
    let w = W, h = H;
    if (w / h > 2.4) w = h * 2.4; else if (w / h < 4 / 3) h = w * 3 / 4;
    frame.style.width = w + 'px'; frame.style.height = h + 'px';
    frame.style.setProperty('--u', (Math.min(w, h * 16 / 9) / 100) + 'px');
    document.getElementById('rotate').hidden = !(H > W && W < 700) || store.get('rotateOk', false);
  }
  async function start(form) {
    F = form; LINES = form.lines; NS = 'khel:' + (form.id || 'x');
    AU.on = store.get('sound', true);
    WHO = Object.fromEntries(Object.entries(form.cast || {}).map(([k, c]) => [k, {n: c.name, c: c.colour || '#1f7a72'}]));
    TERMS = form.terms || [];
    if (TERMS.length) TERM_RE = new RegExp('(' + TERMS.map(t => t[0].replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).sort((a, b) => b.length - a.length).join('|') + ')', 'g');
    let pi = 0;
    for (const [w, place] of TERMS) { const key = place || w; if (!TERM_C[key]) TERM_C[key] = (WHO[key] && WHO[key].c) || PAL[pi++ % PAL.length]; }
    frame = document.getElementById('frame'); fx = document.getElementById('fx'); hud = document.getElementById('hud'); screen = document.getElementById('screen');
    MECH = window.KhelMech ? window.KhelMech({fx, frame, AU, wait, tween, ease, shuffle, esc, form: () => F, fast: FAST}) : null;
    window.addEventListener('resize', () => { fit(); if (view) view.resize(); if (run) run.relayout(); });
    document.getElementById('rotateOk').onclick = () => { store.set('rotateOk', true); fit(); };
    fit();
    screen.innerHTML = `<div class="card loading"><div class="spinner"></div><p>Khel taiyaar ho raha hai...</p></div>`;
    const art = KhelArt(form.kit || {elements: {}, molecules: {}});
    view = KhelWorld(document.getElementById('world'), {wait, tween, ease}, Object.assign({}, form.world, {things: form.things, thingFaces: form.thing_faces || {}}), art);
    try { await view.init(); } catch (e) { console.error(e && e.stack || e); screen.innerHTML = `<div class="card"><h2>Khel khul nahi paaya</h2><p>${esc(e && e.message || e)}</p></div>`; return; }
    run = new Run(view);
    run.title();
  }

  /* ---------------- one game ---------------- */
  class Run {
    constructor(v) {
      this.v = v; this.alive = true; this.cc = store.get('cc', false);
      this.s = {round: 0, made: {}};
      this.res = {}; this.mistakes = []; this.missedQ = new Set(store.get('missq', []));
      this.bindHud(); this.bindInput();
    }
    get R() { return (F.rounds || []).find(r => r.n === this.s.round) || {}; }
    get names() { return !!this.R.names; }
    relayout() { this.placeBubble(); this.sjGuy(); }

    /* --- screens --- */
    title() {
      this.s.round = 0; this.inCh = false; this.v.labels(false); this.hideAll(); this.drawHud();
      const weak = store.get('weak', []), miss = store.get('miss', []), T = F.title_card || {};
      const legend = (T.legend || []).map(l => `<span class="lg ${esc(l.kind)}"></span> ${esc(l.t)}`).join(' ');
      screen.innerHTML = `<div class="card title"><div class="kicker">${esc(T.kicker || '')}</div>
        <h1>${esc(F.title)}</h1>
        <p>${esc(T.text || '')}</p>
        ${legend ? `<p class="legend">${legend}${T.note ? ` <i>(${esc(T.note)})</i>` : ''}</p>` : ''}
        <div class="rounds">${(F.rounds || []).map(r => `<button class="rb" data-r="${r.n}"><b>${esc(r.title)}</b><small>${esc(r.sub || '')}</small></button>`).join('')}
          ${(F.challenge || []).length ? `<button class="rb ch" data-r="ch"><b>Aakhri challenge</b><small>${miss.length ? `pichhli ${miss.length} galtiyan pehle` : 'koi madad nahi'}</small></button>` : ''}</div>
        ${weak.length ? `<div class="miss"><b>Pichhli baar madad se kiya:</b> ${weak.slice(0, 4).map(esc).join(' · ')}</div>` : ''}
        <div class="row small"><button class="link" id="ccBtn">CC: Hinglish captions ${this.cc ? 'on' : 'off'}</button><button class="link" id="fullBtn">⛶ Poori screen</button></div></div>`;
      screen.querySelectorAll('[data-r]').forEach(b => b.onclick = () => { AU.init(); AU.load(); const r = b.dataset.r; r === 'ch' ? this.challenge() : this.round(+r); });
      screen.querySelector('#ccBtn').onclick = e => { this.cc = !this.cc; store.set('cc', this.cc); e.currentTarget.textContent = `CC: Hinglish captions ${this.cc ? 'on' : 'off'}`; this.drawHud(); };
      const fb = screen.querySelector('#fullBtn');
      fb.onclick = () => { const el = document.documentElement; try { (el.requestFullscreen || el.webkitRequestFullscreen).call(el).then?.(() => { try { window.screen.orientation.lock('landscape').catch(() => { }); } catch (e) { } }).catch?.(() => { }); } catch (e) { } fb.hidden = true; };
    }
    hideAll() { this.bubble(null); this.panel(null); this.tray(null); this.bookCard(null); this.spots(null); this.hintBtn(null); fx.querySelector('.basket')?.remove(); }

    /* --- hud --- */
    bindHud() {
      const M = F.meter, goals = F.goals || [];
      hud.innerHTML = `<button class="hb" id="hBack" aria-label="Menu">☰</button><span class="rchip" id="hRound"></span>
        ${M ? `<div class="meter"><span class="ml">${esc(M.label || '')}</span><span class="mc"><em>${esc(M.a_name || M.a)}</em> <b id="mA"></b></span><div class="bar"><i id="mFill"></i></div><span class="mc"><em>${esc(M.b_name || M.b)}</em> <b id="mB"></b></span></div>` : '<span class="sp"></span>'}
        <div class="goals" title="Game target">${goals.map((g, i) => `<span class="tag" id="g${i}" style="--gc:${esc(g.colour || '#1f7a72')}">1 ${esc(g.label)}</span>`).join('')}</div>
        <span class="own" id="hOwn" title="Answers on your own">★ 0</span>
        <button class="hb cc" id="hCC" aria-label="Captions">CC</button><button class="hb" id="hSound" aria-label="Sound">${AU.on ? '🔊' : '🔈'}</button>`;
      hud.querySelector('#hBack').onclick = () => { if (this.s.round || this.inCh) this.quit(); };
      hud.querySelector('#hSound').onclick = e => { AU.init(); e.currentTarget.textContent = AU.toggle() ? '🔊' : '🔈'; };
      hud.querySelector('#hCC').onclick = () => { this.cc = !this.cc; store.set('cc', this.cc); this.drawHud(); this.refreshCaptions(); };
    }
    drawHud() {
      frame.style.setProperty('--hudh', hud.offsetHeight + 'px');
      const set = (id, v) => { const e = hud.querySelector(id); if (e) e.textContent = v; };
      const M = F.meter;
      if (M) {
        const c = this.v.counts(), a = c[M.a] || 0, b = c[M.b] || 0;
        set('#mA', a); set('#mB', b);
        const f = hud.querySelector('#mFill'); if (f) f.style.width = (Math.max(0, Math.min(8, a - b + 4)) / 8 * 100) + '%';
      }
      const lv = !this.inCh && this.s.round && this.levels && this.levels.length ? ` · 🚩 ${Math.min(this.level + 1, this.levels.length)}/${this.levels.length}` : '';
      set('#hRound', this.inCh ? 'Challenge' : this.s.round ? (this.R.title || `Round ${this.s.round}`) + lv : '');
      hud.querySelector('#hRound').hidden = !this.s.round && !this.inCh;
      (F.goals || []).forEach((g, i) => hud.querySelector('#g' + i)?.classList.toggle('done', !!this.s.made[g.key || g.label]));
      const r = this.res[this.s.round] || {}; set('#hOwn', '★ ' + Object.values(r).filter(x => x.how === 'self').length);
      hud.querySelector('#hCC').classList.toggle('on', this.cc);
    }
    quit() { this.stopAll(); this.twist(null); this.inCh = false; fx.querySelector('.lmap')?.remove(); fx.querySelector('.person.sjp')?.remove(); this.levels = null; this.title(); }
    /* a round's twist, chosen by BIE's code (khel_jod): "raat", the picture in the dark with a torch that follows the
       finger and the speaker; "ghadi", a clock on every question (answers in time are counted). Names gone and the
       mirrored world are the rounds' own (names: false, mirror: true). */
    twist(kind) {
      document.getElementById('world').querySelector('.night')?.remove();
      this.clock = kind === 'ghadi'; this.torch = null;
      hud.querySelector('#hClock')?.remove();
      if (kind === 'raat' && false) {   // retired: the dark hid the picture more than it helped recall (Navin, 16:03)
        const n = document.createElement('div'); n.className = 'night'; document.getElementById('world').appendChild(n);
        const at = (x, y) => { n.style.setProperty('--tx', x + 'px'); n.style.setProperty('--ty', y + 'px'); };
        at(frame.clientWidth / 2, frame.clientHeight / 2);
        this.torch = at;
        if (!this.torchBound) { this.torchBound = true; frame.addEventListener('pointermove', e => { if (this.torch) { const r = frame.getBoundingClientRect(); this.torch(e.clientX - r.left, e.clientY - r.top); } }); }
        AU.sfx('back');
      }
      if (kind === 'ghadi') { const c = document.createElement('span'); c.id = 'hClock'; c.className = 'clock'; c.innerHTML = '<i></i>⏱'; hud.querySelector('#hOwn')?.before(c); }
    }
    stopAll() { this.gen = (this.gen || 0) + 1; AU.stop(); if (this.want) { this.want.cancel(); this.want = null; } AU.music(false); }
    live(g) { if (g !== this.gen) throw new Error('stale'); }
    whoOf(id) { return (LINES[id] || {}).who; }
    isPair(who) { return F.world.pair && who === F.world.pair.id; }

    /* --- speech --- */
    async say(id, o = {}) {
      const L = LINES[id]; if (!L) return;
      const g = this.gen, who = L.who;
      if (this.isPair(who)) { if (o.mood) this.v.mood(o.mood); }
      else this.v.talk(who, true);
      if (!o.noBubble) this.bubble(id, o);
      if (this.torch) { const a = this.v.anchorOf(who); if (a) this.torch(a.x, a.y + 30); }
      if (this.names && !o.noLight && !L.ask) this.lightTerms(L.en, L.d || 2);
      const quiet = this.waves(who);
      await AU.say(id);
      quiet();
      if (!this.isPair(who)) this.v.talk(who, false);
      if (o.face && !this.isPair(who)) { this.v.face(who, o.face); setTimeout(() => { if (this.v.awake(who)) this.v.face(who, 'awake'); }, 1600); }
      this.live(g);
      if (!o.keep) { const rest = FAST ? 80 : Math.max(600, L.en.split(' ').length * 260 - (L.d || 2) * 1000); await wait(Math.min(rest, 2600)); this.live(g); if (this.bubbleId === id) this.bubble(null); }
    }
    lightTerms(text, dur) {
      const seen = new Set(), n = text.length;
      let m; TERM_RE.lastIndex = 0;
      while ((m = TERM_RE.exec(text))) {
        const t = TERMS.find(x => x[0] === m[1]); if (!t || !t[1] || seen.has(t[1])) continue; seen.add(t[1]);
        const at = m.index / n * dur * 1000, place = t[1];
        setTimeout(() => { if (this.alive) this.link(place); }, at + (FAST ? 0 : 380));
      }
    }
    bubble(id, o = {}) {
      let b = fx.querySelector('.bubble');
      if (!id) { if (b) b.classList.add('gone'); this.bubbleId = null; return; }
      const L = LINES[id], w = WHO[L.who] || {n: '', c: '#1f7a72'};
      if (!b) { b = document.createElement('div'); b.className = 'bubble'; fx.appendChild(b); }
      const fresh = this.bubbleId !== id;
      if (fresh) this.bPick = null;
      this.bubbleId = id; b.classList.remove('gone'); b.classList.toggle('bk', !!o.book); b.classList.toggle('air', F.text_style !== 'box');
      b.style.setProperty('--wc', w.c);
      b.innerHTML = `${this.names || this.isPair(L.who) ? `<span class="who">${esc(w.n)}</span>` : ''}<span class="en">${o.book ? mark(L.en) : this.fm(id, L.en)}</span>${this.cc ? `<span class="hi">${esc(L.hi)}</span>` : ''}`;
      this.placeBubble();
      if (fresh && !o.still && F.text_style !== 'box') this.emerge(b, L.who);
      cancelAnimationFrame(this.bRaf);
      const follow = () => { this.placeBubble(); if (this.alive && !b.classList.contains('gone')) this.bRaf = requestAnimationFrame(follow); };
      this.bRaf = requestAnimationFrame(follow);
    }
    /* Navin, 13 December 2026, on kh4: "card looks boring ... aisa background card na dikhe"; "ek ek karke word achha
       nhi lag rha pura text hi shi hai"; "the sentence appears to come from mouth of the object with sound bubble type
       effect". So a line is said with no box: the whole sentence leaves the speaker's mouth in a soap bubble that pops
       where the text stands, sound rings come from the mouth while it speaks, and in the rounds with names each key
       word, as it is said, lights its thing on the picture in its own colour (link, below). */
    emerge(b, who) {
      if (FAST) return;
      const a = this.v.anchorOf(who), fr = frame.getBoundingClientRect(), br = b.getBoundingClientRect();
      const to = {x: br.left - fr.left + br.width / 2, y: br.top - fr.top + br.height / 2};
      const from = a || {x: to.x, y: to.y + 50}, big = Math.max(40, Math.min(br.width * .8, br.height * 2.4, 200));
      const s = document.createElement('i'); s.className = 'soap'; s.style.setProperty('--wc', b.style.getPropertyValue('--wc')); fx.appendChild(s);
      b.classList.add('hid'); AU.sfx('blow');
      const g = this.bubbleId;
      tween(360, t => {
        const d = 16 + (big - 16) * t;
        s.style.width = s.style.height = d + 'px';
        s.style.transform = `translate(${from.x + (to.x - from.x) * t - d / 2}px, ${from.y + (to.y - from.y) * t - d / 2 - 26 * Math.sin(Math.PI * t)}px)`;
      }, ease.out).then(() => {
        s.classList.add('pop'); setTimeout(() => s.remove(), 300);
        if (this.bubbleId !== g) return;
        AU.sfx('pop'); b.classList.remove('hid'); b.classList.add('popin'); setTimeout(() => b.classList.remove('popin'), 450);
      });
    }
    waves(who) {   // sound rings from the speaker's mouth while it speaks
      if (FAST || this.isPair(who)) return () => { };
      const w = document.createElement('div'); w.className = 'waves'; w.innerHTML = '<i></i><i></i><i></i>';
      w.style.setProperty('--wc', (WHO[who] || {c: '#1f7a72'}).c); fx.appendChild(w);
      let on = true;
      const go = () => { if (!on) return; const a = this.v.anchorOf(who); w.style.display = a ? '' : 'none'; if (a) w.style.transform = `translate(${a.x}px, ${a.y + 14}px)`; requestAnimationFrame(go); };
      go();
      return () => { on = false; w.remove(); };
    }
    /* a key word and its thing, linked as the word is said, with nothing drawn across the picture: the word gives a
       little jump and, in its colour at the same moment, the thing's name chip lights up and bounces (the thing glows
       where its chip is not on screen). Navin, 13 December 2026, 22:04, on a dashed thread: "kheechdi bhi na pakaye ...
       simple bhi ho aur kuchh dhake bhi na"; 22:22, of four tried: "naam patti hi shi hai kyuki chingari se to aisa lag
       rha hai jaise kuchh len den ho rha hai" (in a game where things move only when they are carried, a spark hopping
       from a word reads as a transfer). */
    link(place) {
      const term = fx.querySelector(`.bubble:not(.gone) b.term[data-t="${CSS.escape(place)}"]`); if (!term || FAST) return;
      const col = getComputedStyle(term).color;
      term.classList.remove('lit'); void term.offsetWidth; term.classList.add('lit');
      if (!this.v.lightChip(place, col, 1600)) this.v.highlight(place, 1600, col);
    }
    refreshCaptions() { if (this.bubbleId) this.bubble(this.bubbleId); if (this.bookId) this.bookCard(this.bookId); if (this.panelSpec) this.panelText(); }
    // what a bubble must not cover: pads, the place the answer goes, the thing being moved, the hint button, a basket
    avoidRects() {
      const out = [], v = this.v, sc = v.scale();
      for (const s of this.spotList || []) { const q = v.px(s.x, s.y), r = (s.r || 46) * sc + 26; out.push([q.x - r, q.y - r, q.x + r, q.y + r + 24]); }
      const c = this.cur, w = this.want;
      if (c && c.demoTarget && w) { const p = F.world.places[c.demoTarget]; if (p) { const q = v.px(p.x, p.y), r = Math.max(30, p.r * sc); out.push([q.x - r, q.y - r, q.x + r, q.y + r]); } }
      if (w && w.items) for (const it of v.items()) if (w.items.includes(it.id)) out.push([it.x - it.r, it.y - it.r, it.x + it.r, it.y + it.r]);
      const f = frame.getBoundingClientRect();
      if (this.mechRect) out.push(this.mechRect);   // a sling or launcher on the stage
      for (const e of fx.querySelectorAll('.hintf, .basket, .scale, .belt, .eq, .fireBtn, .dir, .person, svg.mech .ringname')) { const r = e.getBoundingClientRect(); out.push([r.left - f.left - 6, r.top - f.top - 6, r.right - f.left + 6, r.bottom - f.top + 6]); }
      // a place's name chip, lightly: a bubble may sit beside a name rather than on it (the code-built world of 11.6: CF1)
      for (const r of (v.chipRects ? v.chipRects() : [])) out.push([r.left - f.left, r.top - f.top, r.right - f.left, r.bottom - f.top, .2]);
      return out;
    }
    placeBubble() {
      const b = fx.querySelector('.bubble'); if (!b || !this.bubbleId) return;
      const who = LINES[this.bubbleId].who;
      const p = this.v.anchorOf(who), W = frame.clientWidth, H = frame.clientHeight, top = hud.offsetHeight + 4;
      const l = this.ins.l + 6, r = W - this.ins.r - 6, bot = H - 6;
      const bw = b.offsetWidth, bh = b.offsetHeight, sc = this.v.scale();
      const dock = (x, y) => ({x, y, cls: 'dock'});
      const cands = [];
      if (p && p.x >= l && p.x <= r && p.y >= top && p.y <= H) {
        const below = p.y + 70 * Math.min(1.2, sc * 1.4);
        cands.push({x: p.x - 28, y: p.y - bh - 16, cls: ''}, {x: p.x - bw + 28, y: p.y - bh - 16, cls: ''},
          {x: p.x - 28, y: below, cls: 'below'}, {x: p.x - bw + 28, y: below, cls: 'below'},
          {x: p.x + 70 * sc, y: p.y - bh / 2, cls: 'side'}, {x: p.x - bw - 70 * sc, y: p.y - bh / 2, cls: 'side'});
      }
      cands.push(dock(l + 4, bot - bh - 4), dock(r - bw - 4, bot - bh - 4), dock(r - bw - 4, top + 4));
      const avoid = this.avoidRects();
      const score = c => {
        let x = Math.max(l, Math.min(r - bw, c.x)), y = Math.max(top, Math.min(bot - bh, c.y));
        const moved = Math.abs(x - c.x) + Math.abs(y - c.y);
        let o = 0; for (const a of avoid) o += (a[4] ?? 1) * Math.max(0, Math.min(x + bw, a[2]) - Math.max(x, a[0])) * Math.max(0, Math.min(y + bh, a[3]) - Math.max(y, a[1]));
        return {x, y, cls: c.cls, bad: o + (c.cls === '' || c.cls === 'below' ? moved * 40 : 0) + (c.cls === 'dock' ? 400 : 0) + (c.cls === 'side' ? 150 : 0)};
      };
      const scored = cands.map(score);
      let best = scored.reduce((a, c) => c.bad < a.bad ? c : a);
      const prev = this.bPick != null && scored[this.bPick];
      if (prev && prev.bad <= best.bad + 200) best = prev; else this.bPick = scored.indexOf(best);
      b.classList.toggle('dock', best.cls === 'dock' || best.cls === 'side'); b.classList.toggle('below', best.cls === 'below');
      b.style.left = best.x + 'px'; b.style.top = best.y + 'px';
      if (p) b.style.setProperty('--tx', Math.max(14, Math.min(bw - 26, p.x - best.x - 9)) + 'px');
    }
    /* --- a book line: the exact NCERT words on a card; the speaker says what they mean --- */
    async book(id, o = {}) {
      const L = LINES[id]; if (!L) return;
      if (F.book_style !== 'card') { AU.sfx('book'); await this.say(id, Object.assign({book: true}, o)); return; }
      const g = this.gen;
      AU.sfx('book');
      this.bookCard(id);
      if (!this.isPair(L.who)) this.v.talk(L.who, true);
      if (this.names && !o.noLight) this.lightTerms(L.en, L.d || 2);
      const t0 = performance.now(); this.skip = false;
      await AU.say(id);
      if (!this.isPair(L.who)) this.v.talk(L.who, false);
      this.live(g);
      const read = Math.min(9000, L.en.split(' ').length * 300) - (performance.now() - t0);
      if (!this.skip) await Promise.race([wait(FAST ? 200 : Math.max(900, read)), new Promise(res => { this.nextRes = res; })]);
      this.nextRes = null;
      this.live(g);
      this.bookCard(null);
    }
    bookCard(id) {
      let c = fx.querySelector('.book');
      if (!id) { if (c) c.classList.add('gone'); this.bookId = null; return; }
      const L = LINES[id], w = WHO[L.who] || {n: '', c: '#1f7a72'};
      if (!c) { c = document.createElement('div'); c.className = 'book'; fx.appendChild(c); }
      this.bookId = id; c.classList.remove('gone');
      c.style.setProperty('--wc', w.c);
      c.innerHTML = `<div class="bh"><span class="ncert${L.book ? '' : ' eqk'}">Yaad rakho</span>${this.names || this.inCh ? `<span class="who">${esc(w.n)} says</span>` : ''}<button class="nx" type="button">Aage ▸</button></div>
        <blockquote>${mark(L.en)}</blockquote>${L.eq ? `<div class="eq">${esc(L.eq)}</div>` : ''}${this.cc ? `<p class="hi">${esc(L.hi)}</p>` : ''}`;
      c.querySelector('.nx').onclick = () => { this.skip = true; AU.stop(); if (this.nextRes) { const f = this.nextRes; this.nextRes = null; f(); } };
      const p = this.v.anchorOf(L.who), H = frame.clientHeight;
      c.classList.toggle('top', !!p && p.y > H * .55);
      c.style.left = this.ins.l + 'px'; c.style.right = this.ins.r + 'px';
    }

    /* --- side panel, tray, pads, hint button --- */
    get ins() { return this._ins || {l: 0, r: 0}; }
    setIns(side, w) { this._ins = side === 'left' ? {l: w, r: 0} : side === 'right' ? {l: 0, r: w} : {l: 0, r: 0}; }
    sideFor(focus, cam) {
      const p = this.v.pt(focus || 'all'), c = (F.world.cams || {})[cam] || [0, 0, 1600, 900];
      const mir = !!this.R.mirror, fxp = mir ? 1600 - p[0] : p[0], cx = mir ? 1600 - (c[0] + c[2] / 2) : c[0] + c[2] / 2;
      return fxp <= cx ? 'right' : 'left';
    }
    async frameFor(cam, side, w) { this.setIns(side, w); await this.v.camera(cam || 'all', this.ins); }
    panel(spec) {
      let p = fx.querySelector('.panel');
      if (!spec) { if (p) p.remove(); this.panelSpec = null; fx.querySelector('.person.sjp')?.remove(); return; }
      if (!p) { p = document.createElement('div'); p.className = 'panel'; fx.appendChild(p); }
      this.panelSpec = spec;
      p.dataset.side = spec.side; p.style.setProperty('--wc', (WHO[LINES[spec.q].who] || {c: '#1f7a72'}).c); p.style.width = this.panelW() + 'px';
      this.panelText();
      return p;
    }
    panelText() {
      const p = fx.querySelector('.panel'), spec = this.panelSpec; if (!p || !spec) return;
      const L = LINES[spec.q], w = WHO[L.who] || {n: ''};
      const shown = spec.shown ? spec.order.filter(o => spec.shown.includes(o.id)) : spec.order;
      let opts;
      if (spec.style === 'debate') {          // two characters argue; tap the one who is right
        opts = shown.map((o, i) => { const c = WHO[spec.voices[i]] || {n: '?', c: '#1f7a72'};
          return `<button class="opt deb${spec.reveal && spec.reveal.has(o.id) ? ' show' : ''}" data-o="${esc(o.id)}" style="--ac:${esc(c.c)}"><i class="av">${esc((c.n || '?').slice(0, 1))}</i><span><b class="sp">${esc(c.n)}:</b> “${mark(o.t)}”</span></button>`; }).join('<div class="vs">VS</div>');
      } else if (spec.style === 'sachjhooth') {   // each statement marked true or false
        const fixRow = o => { const f = o.fix, done = (spec.fixed || {})[o.id];
          const txt = mark(o.t).replace(esc(f.word), done ? `<b class="fixed">${esc(f.right)}</b>` : `<s class="fixw">${esc(f.word)}</s>`);
          return `<div class="sj done fix${done ? ' ok' : ''}" data-sj="${esc(o.id)}"><span>${txt}</span>${done ? '<em class="nowtrue">✓ ab sach</em>' : `<span class="fixq">Sahi shabd?</span>${shuffle([f.right, ...(f.wrong || [])]).map(w => `<button type="button" class="fxb" data-w="${esc(w)}">${esc(w)}</button>`).join('')}`}</div>`; };
        // a face on each of the two buttons, Sach and Jhooth (Navin, 14 December 2026, 17:40: "just emoji on sach and
        // jhuth: agar galat chunav ho to dusre wala cunning smile de, aur sahi chuna to dusre wala emoji kuchh reaction
        // de"; chor-sipahi was only his example of the feeling, not words for the screen)
        const face = (o, v) => { const f = spec.sjBtn && spec.sjBtn.id === o.id ? spec.sjBtn[v] : null, m = spec.marks[o.id];
          return f || (m ? (m === v ? '😄' : '😖') : '🙂'); };
        opts = shown.map(o => { if (o.fix && !o.ok && spec.marks[o.id] === 'j' && (spec.fixing === o.id || (spec.fixed || {})[o.id])) return fixRow(o); const m = spec.marks[o.id];
          const btn = (v, w) => `<button type="button" class="sjb ${v}${m === v ? ' on' : ''}${spec.sjBtn && spec.sjBtn.id === o.id && spec.sjBtn[v] === '😏' ? ' sly' : ''}" data-v="${v}"${m ? ' disabled' : ''}><i class="sjf">${face(o, v)}</i>${w}</button>`;
          // the two buttons go together under the statement when the card is narrow, so they never cover its words
          // (Navin, after kh6: "sach jhooth questions ke options ke text ko dhak rahe hai")
          return `<div class="sj${m ? ' done' : ''}${spec.reveal && spec.reveal.has(o.id) ? ' show' : ''}${spec.sjBtn && spec.sjBtn.id === o.id && !m ? ' smirk' : ''}" data-sj="${esc(o.id)}"><span class="sjx">${mark(o.t)}</span><span class="sjbs">${btn('s', 'Sach')}${btn('j', 'Jhooth')}</span></div>`; }).join('');
      } else opts = shown.map(o => `<button class="opt${spec.sel && spec.sel.has(o.id) ? ' sel' : ''}${spec.reveal && spec.reveal.has(o.id) ? ' show' : ''}" data-o="${esc(o.id)}">${spec.multi ? '<i></i>' : ''}<span>${mark(o.t)}</span></button>`).join('');
      const tag = spec.style === 'debate' ? '<span class="why db">⚖️ Behas: kaun sahi?</span>' : spec.style === 'sachjhooth' ? '<span class="why sjt">Sach ya jhooth?</span>' : spec.why ? '<span class="why">Kyon?</span>' : spec.predict ? '<span class="why pr">Andaaza</span>' : '';
      p.innerHTML = `<div class="ph">${tag}${spec.why && spec.style ? '<span class="why">Kyon?</span>' : ''}${this.names || this.isPair(L.who) ? `<span class="who">${esc(w.n)}</span>` : ''}</div>
        <p class="q">${mark(L.en)}</p>${this.cc ? `<p class="hi">${esc(L.hi)}</p>` : ''}<div class="opts">${opts}</div>
        <div class="pf">${spec.multi && spec.style !== 'sachjhooth' ? '<button class="btn chk" type="button">Check</button>' : ''}<button class="hint" type="button" hidden>💡 Hint</button></div>`;
      p.querySelectorAll('[data-o]').forEach(b => b.onclick = () => this.pick(b.dataset.o));
      p.querySelectorAll('[data-sj] .sjb').forEach(b => b.onclick = () => this.sjMark(b.closest('[data-sj]').dataset.sj, b.dataset.v));
      p.querySelectorAll('[data-sj] .fxb').forEach(b => b.onclick = () => this.sjFix(b.closest('[data-sj]').dataset.sj, b.dataset.w));
      const chk = p.querySelector('.chk'); if (chk) chk.onclick = () => this.give({check: true});
      this.sjGuy(); setTimeout(() => this.sjGuy(), FAST ? 0 : 360);   // and again once the card has slid in
      p.querySelector('.hint').onclick = () => this.give({hint: true});
      this.hintBtn(spec.hintOn ? (spec.level ? '👀 Dikhao' : '💡 Hint') : null);
    }
    sjMark(id, v) {   // sach/jhooth: a right mark stays, a wrong one is a wrong answer
      const spec = this.panelSpec; if (!spec || !this.want) return;
      AU.init(); AU.sfx('tap');
      const o = spec.order.find(x => x.id === id), truth = o && o.ok ? 's' : 'j';
      if (v !== truth) {
        spec.sjBtn = {id, [truth]: '😏'}; AU.sfx('smirk'); this.panelText(); this.sjGuy('no', id);   // the right one smiles slyly
        setTimeout(() => { if (spec.sjBtn) { spec.sjBtn = null; if (this.panelSpec === spec) this.panelText(); } }, FAST ? 100 : 2200);
        this.give(spec.multi ? {sjBad: id} : {opt: o && o.ok ? '__said_false' : id}); return;
      }
      spec.marks[id] = v; spec.sjBtn = null; AU.sfx('pop');   // the right one beams, the other one is beaten 😖
      if (v === 'j' && o.fix) spec.fixing = id; else setTimeout(() => this.sjGuy('yes', id), 0);   // a false statement is then made true (Navin, 14 December 2026)
      this.panelText(); this.sjDone();
    }
    sjFix(id, w) {
      const spec = this.panelSpec; if (!spec || !this.want) return;
      const o = spec.order.find(x => x.id === id); if (!o || !o.fix) return;
      AU.init();
      if (w === o.fix.right) { spec.fixed = spec.fixed || {}; spec.fixed[id] = true; spec.fixing = null; AU.sfx('sparkle'); this.panelText(); this.sjGuy('yes', id); this.sjDone(); }
      else { AU.sfx('bad'); const r = fx.querySelector(`.panel [data-sj="${CSS.escape(id)}"]`); if (r) { r.classList.remove('nope'); void r.offsetWidth; r.classList.add('nope'); } }
    }
    sjDone() {
      const spec = this.panelSpec; if (!spec || !this.want) return;
      const fixedAll = spec.shown.every(x => { const o = spec.order.find(y => y.id === x); return !(o && o.fix && !o.ok) || (spec.fixed || {})[x]; });
      if (spec.shown.every(x => spec.marks[x]) && fixedAll) {
        // a tick question marked statement by statement (Navin, 14 December 2026): every true one is its answer
        if (spec.multi) { spec.sel = new Set(spec.order.filter(x => x.ok).map(x => x.id)); this.give({check: true}); }
        else this.give({opt: spec.order.find(x => x.ok).id});
      }
    }
    pick(id) {
      const spec = this.panelSpec; if (!spec || !this.want) return;
      AU.init(); AU.sfx('tap');
      if (spec.multi) { spec.sel.has(id) ? spec.sel.delete(id) : spec.sel.add(id); this.panelText(); return; }
      this.give({opt: id});
    }
    tray(list, side) {
      let t = fx.querySelector('.tray');
      if (!list) { if (t) t.remove(); return; }
      if (!t) { t = document.createElement('div'); t.className = 'tray'; fx.appendChild(t); }
      t.dataset.side = side; t.style.width = this.trayW() + 'px';
      // every tile in view: on a phone held sideways five tiles of the usual size run past the bottom (job kh1)
      const room = frame.clientHeight - hud.offsetHeight - 22 - (list.length - 1) * 6, each = room / Math.max(1, list.length);
      const pic = Math.max(24, Math.min((this.trayW() - 4) / 1.35, each - 22));
      t.innerHTML = list.map(k => `<div class="tile" data-item="${esc(k)}"><span class="ti" style="height:${pic.toFixed(1)}px;aspect-ratio:auto">${this.v.thingSvg(k)}</span><span class="tl">${esc((F.things[k] || {}).label || k)}</span></div>`).join('');
    }
    hintBtn(label) {
      const inPanel = fx.querySelector('.panel .hint');
      let b = fx.querySelector('.hintf');
      if (inPanel) { if (b) b.remove(); inPanel.hidden = !label; if (label) inPanel.textContent = label; return; }
      if (!label) { if (b) b.remove(); return; }
      if (!b) { b = document.createElement('button'); b.className = 'hintf'; b.type = 'button'; b.onclick = () => this.give({hint: true}); fx.appendChild(b); }
      b.textContent = label;
      // beside a gun or a sling standing at the bottom right, the button goes to the left (job kh5: the gun hid "Dikhao")
      const rr = this.ins.r ? this.ins.r + 10 : 10, fw = frame.clientWidth, fh = frame.clientHeight, f = frame.getBoundingClientRect();
      const spot = [fw - rr - 150, fh - 60, fw - rr, fh], over = r => r && r[0] < spot[2] && r[2] > spot[0] && r[1] < spot[3] && r[3] > spot[1];
      const blocks = [this.mechRect, ...[...fx.querySelectorAll('.scale, .basket')].map(e => { const q = e.getBoundingClientRect(); return [q.left - f.left, q.top - f.top, q.right - f.left, q.bottom - f.top]; })];
      if (blocks.some(over)) { b.style.right = ''; b.style.left = ((this.ins.l || 0) + 10) + 'px'; }   // a scale, a basket or a gun there: the other corner
      else { b.style.left = ''; b.style.right = rr + 'px'; }
    }
    spots(list) { this.v.pads(list); this.spotList = list; }

    /* --- input --- */
    bindInput() {
      let drag = null, sel = null, line = null;
      const pos = e => { const r = frame.getBoundingClientRect(); return {x: e.clientX - r.left, y: e.clientY - r.top}; };
      const near = (list, p, slack = 1) => { let best = null, bd = 1e9; for (const it of list) { const d = Math.hypot(it.x - p.x, it.y - p.y); if (d < it.r * slack && d < bd) { bd = d; best = it; } } return best; };
      const padsPx = () => (this.spotList || []).map(s => { const q = this.v.px(s.x, s.y); return {id: s.id, x: q.x, y: q.y, r: Math.max(30, (s.r || 46) * this.v.scale() * 1.2)}; });
      const worldItems = () => { const w = this.want; return w && w.items ? this.v.items().filter(i => w.items.includes(i.id)) : []; };
      const arrowLine = (a, b) => {
        if (!line) { line = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); line.setAttribute('class', 'drawn'); fx.appendChild(line); }
        line.innerHTML = `<line x1="${a.x}" y1="${a.y}" x2="${b.x}" y2="${b.y}" stroke="#fffdf2" stroke-width="16" stroke-linecap="round"/><line x1="${a.x}" y1="${a.y}" x2="${b.x}" y2="${b.y}" stroke="#f08c00" stroke-width="8" stroke-linecap="round"/><circle cx="${b.x}" cy="${b.y}" r="9" fill="#f08c00"/>`;
      };
      const down = e => {
        const tm = e.target.closest('b.term');
        if (tm && !tm.closest('.panel, button')) { e.preventDefault(); AU.init(); AU.sfx('tap'); if (tm.dataset.t) this.v.highlight(tm.dataset.t, 1600); tm.classList.remove('lit'); void tm.offsetWidth; tm.classList.add('lit'); return; }
        if (!this.want) return;
        if (e.target.closest('.hb, .card, .panel, .book, .hintf, .basket, .scale, .float, button')) return;
        const p = pos(e), w = this.want;
        if (w.mode === 'pads') {
          const pd = near(padsPx(), p, 1.1);
          if (!pd) return;
          e.preventDefault(); AU.init(); AU.sfx('pick');
          if (w.kind === 'gate') { this.give({gate: pd.id}); return; }
          if (sel && sel !== pd.id) { const a = sel; sel = null; this.v.padMark(a, null); this.give({from: a, to: pd.id}); return; }
          sel = pd.id; this.v.padMark(pd.id, 'on');
          drag = {pad: pd, p0: p, moved: false};
          try { frame.setPointerCapture(e.pointerId); } catch (er) { }
          return;
        }
        const tile = e.target.closest('.tile');
        const it = tile ? {id: tile.dataset.item, tile} : near(worldItems(), p, 1.15);
        if (!it) { if (sel) { const tg = near(this.v.targets(), p); if (tg) { const s0 = sel; sel = null; this.markSel(null); this.give({item: s0, target: tg.id}); } } return; }
        e.preventDefault(); try { frame.setPointerCapture(e.pointerId); } catch (er) { }
        AU.init(); AU.sfx('pick');
        drag = {id: it.id, p0: p, moved: false, ghost: null, hot: null, touch: e.pointerType !== 'mouse'};
      };
      const move = e => {
        if (!drag) return;
        const p = pos(e);
        if (drag.pad) { if (!drag.moved && Math.hypot(p.x - drag.p0.x, p.y - drag.p0.y) > 10) drag.moved = true; if (drag.moved) arrowLine(drag.pad, p); return; }
        if (!drag.moved && Math.hypot(p.x - drag.p0.x, p.y - drag.p0.y) > 9) {
          drag.moved = true; if (sel) { sel = null; this.markSel(null); }
          const g = document.createElement('div'); g.className = 'ghost'; g.innerHTML = this.v.ghost(drag.id); fx.appendChild(g); drag.ghost = g;
          this.v.lift(drag.id, true);
        }
        if (!drag.moved) return;
        const q = {x: p.x, y: p.y - (drag.touch ? 34 : 0)};
        drag.ghost.style.transform = `translate(${q.x}px, ${q.y}px)`;
        const tg = near(this.v.targets(), q), id = tg ? tg.id : null;
        if (id !== drag.hot) { drag.hot = id; this.v.hover(id); }
      };
      const up = e => {
        if (!drag) return;
        const d = drag; drag = null;
        if (d.pad) {
          if (line) { line.remove(); line = null; }
          if (!d.moved) return;
          const pd = near(padsPx(), pos(e), 1.2);
          this.v.padMark(d.pad.id, null); sel = null;
          if (pd && pd.id !== d.pad.id) this.give({from: d.pad.id, to: pd.id}); else AU.sfx('back');
          return;
        }
        if (!d.moved) { if (sel === d.id) { sel = null; this.markSel(null); return; } sel = d.id; this.markSel(d.id); return; }
        this.v.hover(null); d.ghost.remove(); this.v.lift(d.id, false);
        const p = pos(e), q = {x: p.x, y: p.y - (d.touch ? 34 : 0)};
        const tg = near(this.v.targets(), q);
        if (tg && this.want) this.give({item: d.id, target: tg.id}); else AU.sfx('back');
      };
      this.clearSel = () => { sel = null; this.markSel(null); (this.spotList || []).forEach(s => this.v.padMark(s.id, null)); };
      frame.addEventListener('pointerdown', down); frame.addEventListener('pointermove', move);
      frame.addEventListener('pointerup', up); frame.addEventListener('pointercancel', up);
    }
    markSel(id) {
      fx.querySelectorAll('.tile.sel').forEach(t => t.classList.remove('sel'));
      if (!id) { this.v.glow([], []); return; }
      const t = fx.querySelector(`.tile[data-item="${CSS.escape(id)}"]`); if (t) t.classList.add('sel'); else this.v.glow([id], []);
    }
    answer(mode, extra = {}) { return new Promise((res, rej) => { this.want = Object.assign({mode, res, cancel: () => rej(new Error('stale'))}, extra); }); }
    give(ans) {
      const w = this.want; if (!w) return;
      if (ans.hint && !this.helpOn) return;
      this.want = null; this.clearSel && this.clearSel();
      if (!ans.hint) AU.stop();
      w.res(ans);
    }

    /* --- the help ladder, shared by every question --- */
    async ask(spec) {
      const g = this.gen;
      spec.level = 0; this.cur = spec;
      await spec.show();
      this.live(g);
      const qd = this.say(spec.q, {keep: true, noBubble: !!spec.panel});
      this.helpOn = false;
      const helpT = setTimeout(() => { if (g === this.gen) { this.helpOn = true; spec.hintOn = true; this.hintBtn(spec.level ? '👀 Dikhao' : '💡 Hint'); const aw = this.whoOf(spec.q); if (aw && this.v.hasFace(aw)) this.emote(aw, '🤔'); } }, this.names ? 9000 : 15000);
      const t0 = performance.now(), LIMIT = 25000, ring = hud.querySelector('#hClock i');
      let tick = 0;
      const clockT = this.clock ? setInterval(() => {
        const k = Math.min(1, (performance.now() - t0) / LIMIT);
        if (ring) ring.style.setProperty('--k', k.toFixed(3));
        if (k > .8 && tick++ % 4 === 0) AU.sfx('tap');
        if (k >= 1) { clearInterval(clockT); hud.querySelector('#hClock')?.classList.add('late'); }
      }, 250) : 0;
      try {
        for (;;) {
          const ans = await this.answer(spec.mode, spec.wantExtra || {});
          this.live(g);
          if (ans.hint) { spec.level = await this.ladder(spec, spec.level); this.live(g); this.reprompt(spec); continue; }
          const r = await spec.check(ans);
          this.live(g);
          if (r.soft) continue;
          if (r.ok) {
            this.record(spec);
            AU.sfx('good');
            if (!this.inCh && this.levels) { this.level++; this.drawHud(); }
            this.cheer(spec);
            if (spec.level === 0 && !spec.quietOk && LINES.good && Math.random() < .5) this.say(Math.random() < .5 || !LINES.good2 ? 'good' : 'good2', {noLight: true}).catch(() => { });
            return ans;
          }
          AU.sfx('bad'); frame.classList.remove('shake'); void frame.offsetWidth; frame.classList.add('shake'); this.streak = 0;
          this.mistakes.push(spec.key); spec.wrongs = (spec.wrongs || 0) + 1;
          if (spec.key && !this.inCh) { this.missedQ.add(spec.key); store.set('missq', [...this.missedQ]); }
          if (r.act) await r.act();
          this.live(g);
          if (r.line) { const ww = this.whoOf(r.line); if (ww && this.v.hasFace(ww)) this.emote(ww, Math.random() < .5 ? '😟' : '❗'); await this.say(r.line, {face: 'worried', mood: 'worried'}); }
          this.live(g);
          this.helpOn = true; spec.hintOn = true;
          spec.level = await this.ladder(spec, spec.level);
          this.live(g);
          this.reprompt(spec);
        }
      } finally {
        clearTimeout(helpT); clearInterval(clockT); this.helpOn = false; this.hintBtn(null); this.undirect();
        if (this.clock) { const r = (this.res[this.s.round] || {})[spec.key]; if (r) r.inTime = performance.now() - t0 < LIMIT; hud.querySelector('#hClock')?.classList.remove('late'); if (ring) ring.style.setProperty('--k', 0); }
        await qd.catch(() => { });
      }
    }
    cheer(spec) {
      const who = this.whoOf(spec.q);
      if (who && !this.isPair(who) && this.v.hasFace(who)) { this.v.face(who, spec.level === 0 ? 'proud' : 'happy'); this.emote(who, spec.level === 0 ? '⭐' : '👍'); setTimeout(() => { if (this.v.awake(who)) this.v.face(who, 'awake'); }, 1500); }
      const star = hud.querySelector('#hOwn'), fr = frame.getBoundingClientRect();
      if (spec.level === 0 && star) {
        const r = star.getBoundingClientRect(), x = r.left - fr.left + r.width / 2, y = r.top - fr.top + r.height / 2;
        for (let i = 0; i < 10; i++) { const s = document.createElement('i'); s.className = 'spark'; fx.appendChild(s); const a = Math.random() * Math.PI * 2, d = 30 + Math.random() * 40; tween(600, t => { s.style.transform = `translate(${x + Math.cos(a) * d * t}px, ${y + Math.sin(a) * d * t}px) scale(${1 - t})`; s.style.opacity = 1 - t; }, ease.out).then(() => s.remove()); }
      }
      this.streak = spec.level === 0 ? (this.streak || 0) + 1 : 0;
      if (this.streak >= 3) {
        const t = document.createElement('div'); t.className = 'streak'; t.textContent = `🔥 ${this.streak} lagatar khud se!`; fx.appendChild(t);
        tween(1500, k => { t.style.opacity = k < .15 ? k / .15 : k > .8 ? (1 - k) / .2 : 1; t.style.transform = `translate(-50%, ${-20 * k}px) scale(${k < .15 ? .6 + k * 2.6 : 1})`; }, ease.lin).then(() => t.remove());
      }
    }
    reprompt(spec) { if (spec.panel) this.panelText(); else this.bubble(spec.q); this.hintBtn(spec.hintOn ? (spec.level ? '👀 Dikhao' : '💡 Hint') : null); }
    async ladder(spec, level) {
      if (level === 0 && spec.hint) {
        if (spec.mode === 'mech' && spec.demoTarget && /sling|launcher|conveyor/.test((this.mech || {}).kind || '')) this.v.glow([], [spec.demoTarget]);   // only the hint shows where (Navin, 14 December 2026)
        const hw = this.whoOf(spec.hint); if (hw && this.v.hasFace(hw)) { this.v.face(hw, 'thinking'); this.emote(hw, '💡'); }
        await this.say(spec.hint, {keep: true}); return 1;
      }
      if (LINES.watch) await this.say('watch', {keep: true});
      if (spec.demoRun) await spec.demoRun();
      if (spec.demo) await this.say(spec.demo, {keep: true});
      if (spec.vary) spec.vary();
      if (LINES.yourturn) await this.say('yourturn', {keep: true});
      return 2;
    }
    record(spec) {
      const r = this.res[this.s.round] = this.res[this.s.round] || {};
      if (!r[spec.key]) r[spec.key] = {how: ['self', 'hint', 'demo'][Math.min(2, spec.level)], why: !!spec.why, label: spec.label || spec.key};
      this.drawHud();
    }
    async ghostMove(fromPx, toPx, html) {
      const g = document.createElement('div'); g.className = 'ghost demo'; g.innerHTML = html; fx.appendChild(g);
      const hand = document.createElement('div'); hand.className = 'hand'; hand.textContent = '👆'; fx.appendChild(hand);
      await tween(1400, t => { const x = fromPx.x + (toPx.x - fromPx.x) * t, y = fromPx.y + (toPx.y - fromPx.y) * t - 60 * Math.sin(Math.PI * t); g.style.transform = `translate(${x}px, ${y}px)`; hand.style.transform = `translate(${x + 8}px, ${y + 14}px)`; });
      this.v.hover(null); await wait(500); g.remove(); hand.remove();
    }
    srcPx(item) {
      const t = fx.querySelector(`.tile[data-item="${CSS.escape(item)}"]`);
      if (t) { const r = t.getBoundingClientRect(), f = frame.getBoundingClientRect(); return {x: r.left - f.left + r.width / 2, y: r.top - f.top + r.height / 2}; }
      const it = this.v.items().find(i => i.id === item); return it ? {x: it.x, y: it.y} : {x: 60, y: 60};
    }
    tgtPx(id) { const p = this.v.pt(id); return this.v.px(p[0], p[1]); }
    /* a molecule's formula after its name, the first time the game shows the name (Navin, 14 December 2026: "kayi
       jagah kayi prakar ke molecules jaise pyruvate aaye but at least ek baar to unka chemical formula in text mein
       mention hona tha"); a name that is its own formula (CO₂, O₂) gets none */
    fm(id, html) {
      this.fmSeen = this.fmSeen || new Set(); this.fmOf = this.fmOf || {};
      if (!(id in this.fmOf)) {
        const en = (LINES[id] || {}).en || '', add = [];
        for (const t of Object.values(F.things || {})) {
          const f = t.what && fmla(t.what), lab = t.label || '';
          if (!f || !lab || f === lab || this.fmSeen.has(lab)) continue;
          if (new RegExp(`(?<![\\w])${escRe(lab)}(?![\\w])`, 'i').test(en)) { add.push([lab, f]); this.fmSeen.add(lab); }
        }
        this.fmOf[id] = add;
      }
      let text = html, k = 0;   // html: the line's own words; the formulas go in as markers, the key words are marked after
      const fs = [];
      for (const [lab, f] of this.fmOf[id]) text = text.replace(new RegExp(`(?<![\\w])(${escRe(lab)})(?![\\w])`, 'i'), m => { fs.push(f); return m + '\uE000' + (k++) + '\uE001'; });
      return mark(text).replace(/\uE000(\d+)\uE001/g, (m, i) => ` <small class="fm">(${esc(fs[+i])})</small>`);
    }
    /* a reaction the world is about to make, written with its formulas: the child taps the arrow, the products come,
       a cheer, then the talk goes on (Navin, 14 December 2026: "jo agar koi reaction hai to wo reaction interactive way
       mein aaye with hurray sound uske baad jo bolna hai wo as it is chalta hi rahega") */
    async react(eq, at) {
      const g = this.gen;
      const term = ([n, k]) => { const nm = spName(k), f = fmla(k); return `<span class="sp">${n > 1 ? `<em>${n}</em>` : ''}<b>${esc(nm)}</b>${f && f !== nm ? `<i>${esc(f)}</i>` : ''}</span>`; };
      const side = list => list.map(term).join('<span class="pl">+</span>');
      fx.querySelectorAll('.eq').forEach(x => x.remove());   // one reaction on the screen at a time
      const d = document.createElement('div'); d.className = 'eq';
      d.innerHTML = `<div class="eqrow"><span class="eql">${side(eq.left)}</span><button class="eqgo" type="button" aria-label="Reaction">→</button><span class="eqr">${eq.right.map(() => '<span class="sp q"><b>?</b></span>').join('<span class="pl">+</span>')}</span></div><div class="eqtip">👆 Teer dabao: reaction chalao</div>`;
      fx.appendChild(d); AU.sfx('pop');
      if (at && this.v.hasFace(at)) { this.v.face(at, 'excited'); this.emote(at, '🤩'); }
      const key = JSON.stringify(eq); this.eqSeen = this.eqSeen || {};
      const again = this.eqSeen[key] === this.s.round; this.eqSeen[key] = this.s.round;   // once a round the child makes it; a repeat plays itself
      if (again) { d.querySelector('.eqtip')?.remove(); d.querySelector('.eqgo').disabled = true; await wait(FAST ? 60 : 700); }
      else await new Promise(res => { d.querySelector('.eqgo').onclick = () => { AU.init(); res(); }; });
      this.live(g);
      d.querySelector('.eqgo').disabled = true; d.querySelector('.eqtip')?.remove();
      return () => {
        d.querySelector('.eqr').innerHTML = side(eq.right); d.classList.add('done');
        AU.sfx('cheer'); const r = d.getBoundingClientRect(), f = frame.getBoundingClientRect();
        for (let i = 0; i < 18; i++) { const c = document.createElement('i'); c.className = 'spark conf'; c.style.setProperty('--h', Math.floor(Math.random() * 360)); fx.appendChild(c);
          const x = r.left - f.left + r.width * Math.random(), y = r.top - f.top + r.height / 2, a = -Math.PI * Math.random(), v = 60 + Math.random() * 90;
          tween(900, t => { c.style.transform = `translate(${x + Math.cos(a) * v * t}px, ${y + Math.sin(a) * v * t + 120 * t * t}px)`; c.style.opacity = 1 - t; }, ease.lin).then(() => c.remove()); }
        if (at && this.v.hasFace(at)) this.emote(at, '🎉');
        return wait(FAST ? 80 : 1700).then(() => { d.classList.add('gone'); setTimeout(() => d.remove(), 400); });
      };
    }
    /* the first time a learner meets a way of playing, a hand shows how, once per device (Navin, 14 December 2026:
       "khelna smooth ho") */
    teach(kind) {
      const HOW = {sling: '👆 Patthar ko peeche kheecho aur chhodo: jahan nishaan, wahan girega', launcher: '👆 Screen chhoo kar nishana lagao, phir 💥 Chalao dabao',
        conveyor: '👆 Belt par sahi wale ko tap karo', catch: '👆 Tairte hue sahi wale tap karke pakdo, phir Ho gaya', balance: '👆 + dabakar sikke rakho, phir Taulo',
        switch: '👆 Patri chuno: gaadi usi par chalegi', debate: '⚖️ Dono ki suno, jo sahi hai uspar tap karo', sachjhooth: '👆 Har baat par Sach ya Jhooth dabao',
        arrow: '👆 Ungli se ek jagah se doosri tak raasta kheecho'};
      if (!kind || !HOW[kind] || FAST) return;
      try { if (localStorage.getItem('khel:how:' + kind)) return; localStorage.setItem('khel:how:' + kind, '1'); } catch (e) { }
      const d = document.createElement('div'); d.className = 'how'; d.textContent = HOW[kind]; fx.appendChild(d);
      setTimeout(() => { d.classList.add('gone'); setTimeout(() => d.remove(), 500); }, 3600);
    }
    /* a short directive for what to do now, on every question until the learner's first touch (Navin, 14 December
       2026, 15:19: "pehli baar game khelne wale ko pata nahi hota ki karna kya hai to chhote directive dena sahi rahega,
       jaise tumne teer dabao mein diya tha") */
    direct(kind) {
      const NAME = {launcher: '🎯 Gun', sling: '🪨 Gulel', conveyor: '🏭 Conveyor belt', catch: '🧺 Pakdo', balance: '🛒 Dukaan', switch: '🚂 Railway',
        debate: '⚖️ Behas', sachjhooth: '👍👎 Sach ya Jhooth', arrow: '✏️ Raasta kheencho', predict: '🔮 Kya hoga agar'};
      const DO = {launcher: '👆 Gola chuno, phir 💥 Chalao', sling: '👆 Patthar peeche kheecho, gole par chhodo', conveyor: '👆 Belt par sahi wala tap karo',
        catch: '👆 Sahi wale pakdo, phir Ho gaya', balance: '👆 + se sikke rakho, phir tolo', switch: '👆 Sahi patri tap karo',
        debate: '👆 Jo sahi bol raha hai, use tap karo', sachjhooth: '👆 Har line par Sach ya Jhooth', arrow: '👆 Ek gole se doosre gole tak kheecho',
        gate: '👆 Sahi raasta tap karo', drag: '👆 Molecule ko sahi jagah tak kheecho', basket: '👆 Sahi cheezein tokri mein daalo',
        choose: '👆 Sahi jawab tap karo', multi: '👆 Saare sahi chuno, phir Check', predict: '👆 Pehle andaaza lagao'};
      this.undirect();
      if (!DO[kind]) return;
      if (NAME[kind]) {   // its name, big, the first time it comes in a round
        this.seenWay = this.seenWay || {}; const key = this.s.round + ':' + kind;
        if (!this.seenWay[key] && !FAST) { this.seenWay[key] = 1; const t = document.createElement('div'); t.className = 'waypop'; t.textContent = NAME[kind]; fx.appendChild(t); AU.sfx(kind === 'conveyor' ? 'belt' : 'pop'); setTimeout(() => { t.classList.add('gone'); setTimeout(() => t.remove(), 450); }, 1200); }
      }
      const d = document.createElement('div'); d.className = 'dir'; d.textContent = (NAME[kind] ? NAME[kind] + ' · ' : '') + DO[kind]; fx.appendChild(d); this.dirEl = d;
      const off = e => { if (e.target.closest && e.target.closest('.hb')) return; frame.removeEventListener('pointerdown', off, true); setTimeout(() => this.undirect(), 250); };
      frame.addEventListener('pointerdown', off, true); this.dirOff = off;
    }
    undirect() { if (this.dirOff) frame.removeEventListener('pointerdown', this.dirOff, true); this.dirOff = null; this.dirEl?.remove(); this.dirEl = null; }
    /* levels: every question of a round is a level (Navin, 14 December 2026, 16:03); they are shown on a screen of
       their own in the middle of a round and at its end, the cartoon friend walking from flag to flag (17:36: "yeh level
       jhande wala system game ke beech mein alag se ek screen par dikha sakte hai ... aadmi har jhande par pahunche";
       the friend no longer roams the picture: "permanent hi aadmi jagah jagah ghum raha hai" was not liked) */
    levelsInit(n) { this.levels = F.beats.filter(b => b.ask && (!b.rounds || b.rounds.includes(n))).map(b => b.key); this.level = 0; this.halfMap = false; this.drawHud(); }
    levelMap(final) {
      const N = (this.levels || []).length; if (!N) return Promise.resolve();
      const done = Math.min(this.level, N), from = Math.min(final ? (this.mapAt || 0) : 0, done);
      return new Promise(res => {
        const d = document.createElement('div'); d.className = 'lmap';
        // the flags snake across the board, row by row (a board game's path), in percent of the board
        const per = Math.min(8, N), rows = Math.ceil(N / per), pts = [];
        for (let i = 0; i < N; i++) { const r = Math.floor(i / per), c = i % per, cc = r % 2 ? per - 1 - c : c;
          pts.push({x: per > 1 ? 8 + cc * 84 / (per - 1) : 50, y: rows > 1 ? 30 + r * 58 / (rows - 1) : 62}); }
        const path = pts.map((q, i) => (i ? 'L' : 'M') + q.x.toFixed(1) + ' ' + q.y.toFixed(1)).join(' '), at = pts[Math.max(0, from - 1)];
        d.innerHTML = `<div class="lmh">${final ? '🎉 Round poora!' : '🚩 Aadha raasta paar!'}<b>Level ${done} / ${N}</b></div>
          <div class="lmb"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="${path}" fill="none" stroke="#c9b48a" stroke-width="3" stroke-dasharray="1 7" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>
          ${pts.map((q, i) => `<span class="lf${i < done ? ' ok' : ''}" style="left:${q.x}%;top:${q.y}%">${i < done ? '✅' : '🚩'}<i>${i + 1}</i></span>`).join('')}
          <div class="person lmp${from < done ? ' walk' : ''}" style="left:${at.x}%;top:${at.y}%">${PERSON}</div></div>
          <button class="btn lgo" type="button">Aage ▸</button>`;
        fx.appendChild(d); AU.sfx('pop');
        const P = d.querySelector('.lmp'), go = () => { if (!d.isConnected) return; d.remove(); res(); };
        d.querySelector('.lgo').onclick = () => { AU.init(); go(); };
        // the friend walks from the flag he last stood on to the last one cleared, one flag at a time, and cheers
        (async () => {
          for (let i = Math.max(1, from); i < done; i++) {
            if (!d.isConnected) return;
            const a = pts[i - 1], b = pts[i]; P.classList.toggle('flip', b.x < a.x);
            await tween(FAST ? 10 : 230, t => { P.style.left = (a.x + (b.x - a.x) * t) + '%'; P.style.top = (a.y + (b.y - a.y) * t) + '%'; }, ease.inOut);
            AU.sfx('tap');
          }
          P.classList.remove('walk'); P.classList.add('yes'); this.mapAt = done;
          setTimeout(go, FAST ? 60 : 2400);
        })();
      });
    }
    /* the friend on the true-or-false card: he stands at the card's edge by the statement just marked, and says "No!" or
       "Yess!" with his whole body (Navin, 16:03 and 17:36: "sach jhooth wale task option card ke upar aadmi with emotions
       actions") */
    sjGuy(kind, id) {
      const pn = fx.querySelector('.panel'), spec = this.panelSpec; let g = fx.querySelector('.person.sjp');
      if (!pn || !spec || spec.style !== 'sachjhooth') { g?.remove(); return; }
      if (this.sjSpec !== spec) { this.sjSpec = spec; this.sjAt = null; }
      if (id) this.sjAt = id;
      const rows = [...pn.querySelectorAll('[data-sj]')]; if (!rows.length) return;
      const row = (this.sjAt && rows.find(r => r.dataset.sj === this.sjAt)) || rows.find(r => !r.classList.contains('done')) || rows[0];
      if (!g) { g = document.createElement('div'); g.className = 'person sjp judge'; g.innerHTML = PERSON + '<div class="psay"></div>'; fx.appendChild(g); }   // a judge (Navin, 18:42)
      const r = pn.getBoundingClientRect(), q = row.getBoundingClientRect(), f = frame.getBoundingClientRect(), onRight = pn.dataset.side === 'right';
      g.style.left = ((onRight ? r.left - 21 : r.right + 21) - f.left) + 'px'; g.style.top = Math.min(f.height - 4, Math.max(q.top - f.top + 30, q.bottom - f.top)) + 'px';
      g.classList.toggle('flip', !onRight);
      if (kind) {
        g.classList.remove('yes', 'no'); void g.offsetWidth; g.classList.add(kind); AU.sfx('gavel');   // his gavel comes down
        const b = g.querySelector('.psay'); b.textContent = kind === 'yes' ? 'Yess! 💪' : 'No! ✋'; b.className = 'psay on ' + kind;
        setTimeout(() => { g.classList.remove(kind); b.className = 'psay'; }, FAST ? 100 : 1300);
      }
    }
    /* a what-if: the learner guesses first, then makes it happen ("karke dekho") and watches */
    tryIt(b) {
      return new Promise(res => {
        const op = (b.options || []).find((o, i) => (o.id || String(i)) === this.picks[b.key]);
        const cap = document.createElement('div'); cap.className = 'trycap';   // Navin, 15:46: "iska mechanism kya sabit karta hai samajh nahi aaya"
        cap.innerHTML = `🔮 Tumhara andaaza: <b>“${esc(op ? op.t : '?')}”</b><br>Ab karke dekho: sach mein kya hota hai?`; fx.appendChild(cap);
        const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'tryit'; btn.textContent = b.try || '▶ Ab karke dekho'; fx.appendChild(btn);
        btn.onclick = () => { AU.init(); AU.sfx('stamp'); btn.remove(); cap.remove(); res(); };
      });
    }
    /* a debate's proof: which of the book's own sentences settles it */
    proofPick(proof) {
      const others = shuffle(F.beats.filter(x => x.book && x.book !== proof && LINES[x.book]).map(x => x.book)).filter((v, i, a) => a.indexOf(v) === i).slice(0, 2);
      const ids = shuffle([proof, ...others]);
      return new Promise(res => {
        const d = document.createElement('div'); d.className = 'proof';
        d.innerHTML = `<div class="pt">⚖️ Faisle ka saboot chuno</div>${ids.map(id => `<button type="button" class="pc" data-p="${esc(id)}">“${mark(LINES[id].en)}”</button>`).join('')}`;
        fx.appendChild(d);
        d.querySelectorAll('[data-p]').forEach(bt => bt.onclick = () => {
          AU.init();
          if (bt.dataset.p === proof) { bt.classList.add('ok'); AU.sfx('gavel'); setTimeout(() => { d.remove(); res(); }, FAST ? 60 : 900); }
          else { bt.classList.add('bad'); AU.sfx('bad'); setTimeout(() => bt.classList.remove('bad'), 600); }
        });
      });
    }
    /* a feeling over a face for a moment: 💡 ❗ 😟 ⭐ 🎉 🤔 (Navin, 14 December 2026: "emoji mein bhaav bhi jod paao") */
    emote(who, ch) {
      const a = who && this.v.anchorOf(who); if (!a) return;
      const e = document.createElement('div'); e.className = 'emo'; e.textContent = ch; fx.appendChild(e);
      tween(FAST ? 200 : 1300, t => { e.style.transform = `translate(${a.x + 22}px, ${a.y - 18 - 34 * t}px) scale(${t < .2 ? .4 + 3 * t : 1})`; e.style.opacity = t > .7 ? (1 - t) / .3 : 1; }, ease.lin).then(() => e.remove());
    }
    boxTitle(b, plain) {   // a basket's or a scale's own title, in every round; in a round without names only when it names nothing it needs (job kh5: round 3's scale said "Taraazu", not "Bill for one CO₂")
      const t = b.title || '';
      if (!t) return plain;
      if (this.names) return t;
      const low = t.toLowerCase();
      return (b.need || []).some(k => { const n = String(((F.things || {})[k] || {}).label || k).toLowerCase(); return n && low.includes(n); }) ? plain : t;
    }
    trayW() { return Math.max(70, Math.min(96, frame.clientHeight * .2)); }
    panelW() { return Math.min(frame.clientWidth * .42, Math.max(250, frame.clientWidth * .34), 380); }
    wrongLine(map, item, target) { map = map || {}; return map[`${item}@${target}`] || map[item] || map[`@${target}`] || map['*'] || (LINES.again ? 'again' : null); }

    /* --- question kinds, from the form --- */
    dragAsk(b) {
      let trayList = b.tray ? shuffle(b.tray) : null;
      const side = this.sideFor(b.focus, b.cam), right = b.right || [], pair = F.world.pair;
      const [demoItem, demoTarget] = right[0] || [];
      const ok = (i, t) => right.some(([ri, rt]) => (ri === '*' || ri === i) && rt === t);
      return this.ask(Object.assign({mode: 'drag', wantExtra: {items: (b.items || []).map(x => x === 'pair' && pair ? pair.id : x)}}, b, {demoItem, demoTarget,
        show: async () => { this.panel(null); this.tray(trayList, side); await this.frameFor(b.cam, trayList ? side : null, trayList ? this.trayW() : 0); this.tray(trayList, side); },
        check: async ans => {
          if (ok(ans.item, ans.target)) { this.tray(null); this.bubble(null); return {ok: true}; }
          const line = this.wrongLine(b.wrong, ans.item, ans.target);
          const act = pair && ans.item === pair.id ? () => this.v.act('bonk', {to: ans.target}) : () => this.v.act('reject', {item: ans.item, to: ans.target});
          return {ok: false, line, act};
        },
        demoRun: async () => { if (!demoItem) return; this.v.glow(demoItem === 'sun' || (pair && demoItem === pair.id) ? [demoItem] : [], [demoTarget]); await this.ghostMove(this.srcPx(demoItem), this.tgtPx(demoTarget), this.v.ghost(demoItem)); this.v.glow([], []); },
        vary: () => { if (trayList) { trayList = shuffle(trayList); this.tray(trayList, side); } }
      }));
    }
    chooseAsk(b, style = null) {
      const side = b.side || this.sideFor(b.focus, b.cam), multi = b.ask === 'multi', predict = b.ask === 'predict';
      const opts = b.options.map((o, i) => Object.assign({id: o.id || String(i)}, o));
      const spec = Object.assign({mode: 'choose', panel: true}, b, {multi, predict, side, order: shuffle(opts), sel: new Set(), style});
      const wrongs = opts.filter(o => !o.ok), right = opts.find(o => o.ok);
      if (style === 'debate') {            // the right option and one wrong one, each said by a character (not the asker)
        const asker = (LINES[b.q] || {}).who, others = Object.keys(WHO).filter(k => k !== asker && !this.isPair(k));
        spec.wi = 0; spec.voices = [others[0] || asker, others[1] || others[0] || asker];
        spec.shown = [right.id, wrongs[0].id]; spec.order = shuffle(opts);
      }
      if (style === 'sachjhooth') { spec.marks = {}; spec.shown = multi ? [...opts.filter(o => o.ok).map(o => o.id), ...wrongs.map(o => o.id)].slice(0, 6) : [right.id, ...wrongs.slice(0, 2).map(o => o.id)]; }
      spec.show = async () => { this.tray(null); this.bubble(null); await this.frameFor(b.cam, side, this.panelW()); this.panel(spec); };
      spec.check = async ans => {
        if (predict) { if (ans.opt == null) return {soft: true}; this.markOpt(ans.opt, 'on'); await wait(400); this.panel(null); return {ok: true}; }
        if (multi) {
          if (ans.sjBad != null) { const o = opts.find(x => x.id === ans.sjBad); return {ok: false, line: (o && !o.ok && o.x) || (LINES.again ? 'again' : null)}; }
          if (!ans.check) return {soft: true};
          const want = new Set(opts.filter(x => x.ok).map(x => x.id));
          const extra = [...spec.sel].find(x => !want.has(x)), missing = [...want].find(x => !spec.sel.has(x));
          if (!extra && !missing) { this.panel(null); return {ok: true}; }
          const xo = extra && opts.find(x => x.id === extra);
          spec.sel = new Set([...spec.sel].filter(x => want.has(x))); this.panelText();
          return {ok: false, line: (xo && xo.x) || null};
        }
        const op = opts.find(x => x.id === ans.opt);
        if (op && op.ok) {
          this.markOpt(ans.opt, 'ok');
          if (style === 'debate') { AU.sfx('gavel'); if (b.proof && LINES[b.proof]) await this.proofPick(b.proof); }
          await wait(450); this.panel(null); return {ok: true};
        }
        this.markOpt(ans.opt, 'bad');
        return {ok: false, line: (op && op.x) || (LINES.again ? 'again' : null)};
      };
      spec.demoRun = async () => { spec.reveal = new Set(opts.filter(x => x.ok).map(x => x.id)); this.panelText(); await wait(2200); };
      spec.vary = () => {
        spec.order = shuffle(opts); spec.sel = new Set(); spec.reveal = null;
        if (style === 'debate' && wrongs.length > 1) { spec.wi = (spec.wi + 1) % wrongs.length; spec.shown = [right.id, wrongs[spec.wi].id]; }
        if (style === 'sachjhooth') { spec.marks = {}; spec.fixed = {}; spec.fixing = null; }
        this.panelText();
      };
      return this.ask(spec).then(async a => {
        this.panel(null);
        // the one who argued wrong owns it, in its own reason (Navin: "the learner ko boring bhi na feel ho ... concept mind mein")
        if (style === 'debate' && !spec.wrongs) { const lo = opts.find(o => o.id === spec.shown.find(x => x !== right.id)); if (lo && lo.x && LINES[lo.x]) await this.say(lo.x).catch(() => { }); }
        return a;
      });
    }
    markOpt(id, kind) { const b = fx.querySelector(`.panel [data-o="${CSS.escape(id)}"]`); if (b) b.classList.add(kind); }
    padAsk(b) {
      const gate = b.ask === 'gate', pads = b.pads.map(p => Object.assign({}, p, {label: this.names ? p.label : ''}));
      const okPath = b.show || null;
      return this.ask(Object.assign({mode: 'pads', wantExtra: {kind: gate ? 'gate' : 'arrow'}}, b, {
        show: async () => { this.panel(null); this.tray(null); await this.frameFor(b.cam, null, 0); this.spots(pads); },
        check: async ans => {
          if (gate) {
            if (ans.gate === b.right) return {ok: true};
            const g0 = pads.find(q => q.id === ans.gate), from = b.from ? this.v.pt(b.from) : null;
            return {ok: false, line: (b.wrong || {})[ans.gate] || (LINES.again ? 'again' : null), act: async () => { this.v.padMark(ans.gate, 'bad'); const rm = this.v.path([from || [g0.x, g0.y - 120], [g0.x, g0.y]], 'bad'); await wait(1200); rm(); }};
          }
          if (ans.from === b.right[0] && ans.to === b.right[1]) return {ok: true};
          const a = pads.find(q => q.id === ans.from), z = pads.find(q => q.id === ans.to);
          return {ok: false, line: this.wrongLine(b.wrong, ans.from, ans.to), act: async () => { const rm = this.v.path([[a.x, a.y], [z.x, z.y]], 'bad'); await wait(1100); rm(); }};
        },
        demoRun: async () => {
          if (gate) { this.v.padMark(b.right, 'ok'); const rm = this.v.path(okPath || [[0, 0]], 'demo'); await wait(1600); rm(); this.v.padMark(b.right, null); return; }
          const a = pads.find(q => q.id === b.right[0]), z = pads.find(q => q.id === b.right[1]);
          const rm = this.v.path([[a.x, a.y], [z.x, z.y]], 'demo'); await wait(1600); rm();
        },
        vary: () => { this.spots(pads); }
      })).then(async a => {
        if (gate && okPath) { this.v.pads([pads.find(q => q.id === b.right)]); this.v.padMark(b.right, 'ok'); const rm = this.v.path(okPath, 'ok'); await wait(1300); rm(); }
        else if (!gate) {
          const a1 = pads.find(q => q.id === b.right[0]), z = pads.find(q => q.id === b.right[1]); const rm = this.v.path([[a1.x, a1.y], [z.x, z.y]], 'ok');
          // the one who travels rides the way the learner drew (Navin, 14 December 2026)
          const tk = b.token || (F.thing_faces || {})[this.whoOf(b.q)];
          if (tk && (F.things || {})[tk]) { const g = document.createElement('div'); g.className = 'ghost'; g.innerHTML = this.v.ghost(tk); fx.appendChild(g); const A = this.v.px(a1.x, a1.y), Z = this.v.px(z.x, z.y); AU.sfx('whoosh');
            await tween(FAST ? 60 : 900, t => { g.style.transform = `translate(${A.x + (Z.x - A.x) * t}px, ${A.y + (Z.y - A.y) * t - 30 * Math.sin(Math.PI * t)}px)`; }, ease.inOut); g.remove(); }
          else await wait(700);
          rm();
        }
        this.spots(null); return a;
      });
    }
    // bring what a product needs to a place; decoys are sent back with their own reason, a missing part is named
    async basketAsk(b) {
      const side = this.sideFor(b.at, b.cam), have = new Set(), need = b.need || [], decoys = b.decoys || {}, missing = b.missing || {};
      let list = shuffle(b.tray);
      const draw = () => {
        let box = fx.querySelector('.basket');
        if (!box) { box = document.createElement('div'); box.className = 'basket'; fx.appendChild(box); }
        box.dataset.side = side; box.style.setProperty('--tw', this.trayW() + 'px');
        box.innerHTML = `<div class="bt">${esc(this.boxTitle(b, 'Tokri'))}</div><div class="bi">${(b.have || []).map(h => `<span class="chip e">${esc(h)}</span>`).join('')}${[...have].map(k => `<span class="chip">${esc((F.things[k] || {}).label || k)}</span>`).join('')}</div><button class="btn mk" type="button">${esc(b.button || 'Make')}</button>`;
        box.querySelector('.mk').onclick = () => this.give({make: true});
        this.tray(list.filter(k => !have.has(k)), side);
      };
      const spec = Object.assign({}, b, {mode: 'drag', wantExtra: {items: []}, demoTarget: b.at,
        show: async () => { this.panel(null); await this.frameFor(b.cam, side, this.trayW()); draw(); },
        check: async ans => {
          if (ans.make) {
            const miss = need.find(k => !have.has(k));
            if (!miss) { fx.querySelector('.basket')?.remove(); this.tray(null); this.bubble(null); return {ok: true}; }
            return {ok: false, line: missing[miss] || b.hint};
          }
          const atOk = ans.target === b.at || (b.at_also || []).includes(ans.target);
          if (!atOk) return {ok: false, line: b.hint, act: () => this.v.act('reject', {item: ans.item, to: ans.target})};
          if (decoys[ans.item]) return {ok: false, line: decoys[ans.item], act: () => this.v.act('reject', {item: ans.item, to: b.at})};
          have.add(ans.item); AU.sfx('pop'); draw();
          return {soft: true};
        },
        demoRun: async () => { for (const k of need) if (!have.has(k)) { await this.ghostMove(this.srcPx(k), this.tgtPx(b.at), this.v.ghost(k)); have.add(k); draw(); } },
        vary: () => { list = shuffle(list); draw(); }
      });
      try { return await this.ask(spec); } finally { fx.querySelector('.basket')?.remove(); this.tray(null); }
    }

    /* --- a round: the form's beats in order --- */
    async round(n) {
      this.stopAll(); const g = this.gen;
      screen.innerHTML = ''; this.hideAll(); this.inCh = false;
      this.s = {round: n, made: {}}; this.res[n] = {}; this.mistakes = []; this.picks = {}; this.eqSeen = {};
      try {
        await this.v.act('reset', {counts: F.counts || {}, mirror: !!this.R.mirror});
        this.drawHud();
        this.v.labels(this.names);
        this.twist(this.R.twist);
        this.levelsInit(n); this.mapAt = 0;
        AU.music(true);
        await wait(300);
        for (const id of this.R.intro || []) await this.say(id, {mood: 'sleep'});
        await this.beats(F.beats, n);
        this.live(g);
        await this.levelMap(true); this.live(g);
        this.roundEnd(n);
      } catch (e) { if (e.message !== 'stale') { console.error(e); throw e; } }
    }
    async beats(list, n) {
      for (const b of list) {
        this.live(this.gen);
        if (b.rounds && !b.rounds.includes(n)) continue;
        if (b.book && !b.rounds && !this.R.book) continue;
        if (b.say) await this.say(b.say, {mood: b.mood, face: b.face});
        else if (b.book) await this.book(b.book);
        else if (b.eq) { this.bookCard(b.eq); await this.say(b.eq, {keep: true, noBubble: true}); await wait(FAST ? 100 : 1600); this.bookCard(null); }
        else if (b.ask) {
          const k = b.ask, style = (b.as_by_round || {})[String(n)] || b.as;
          this.teach(style || (k === 'arrow' ? 'arrow' : null)); this.direct(style || k);
          if (style === 'debate' || style === 'sachjhooth') { await this.chooseAsk(b, style); continue; }
          const mech = style && MECH && MECH[style];
          const a = mech ? await mech(this, b) : k === 'drag' ? await this.dragAsk(b) : k === 'arrow' || k === 'gate' ? await this.padAsk(b) : k === 'basket' ? await this.basketAsk(b) : await this.chooseAsk(b);
          if (!this.inCh && this.levels && !this.halfMap && this.levels.length >= 6 && this.level >= Math.ceil(this.levels.length / 2)) { this.halfMap = true; await this.levelMap(false); this.mapAt = this.level; }
          if (k === 'predict') { this.picks[b.key] = a.opt; const op = b.options.find((o, i) => (o.id || String(i)) === a.opt); this.res[n][b.key].how = op && op.ok ? 'self' : 'missed'; await this.tryIt(b); }
        }
        else if (b.judge) {
          const op = (F.beats.find(x => x.key === b.judge) || {options: []}).options.find((o, i) => (o.id || String(i)) === this.picks[b.judge]);
          const chip = document.createElement('div'); chip.className = 'verdict ' + (op && op.ok ? 'ok' : 'no');
          chip.textContent = op && op.ok ? '✅ Tumhara andaaza sahi nikla!' : '❌ Andaaza galat nikla: dekha, asal mein kya hua?'; fx.appendChild(chip); AU.sfx(op && op.ok ? 'win' : 'bad');
          await this.say(op && op.ok ? b.ok : b.no); setTimeout(() => chip.remove(), FAST ? 50 : 1200);
        }
        else if (b.do) for (const a of b.do) await this.doAct(a);
        else if (b.cam) await this.frameFor(b.cam, null, 0);
        else if (b.face) this.v.face(b.face[0], b.face[1]);
        else if (b.target) { await this.frameFor('all', null, 0); AU.sfx('win'); await this.say(b.target); }
      }
    }
    async doAct(a) {
      const name = Object.keys(a)[0], arg = a[name];
      if (name === 'cam') return this.frameFor(arg, null, 0);
      AU.sfx(ACT_SOUND[name]);
      if (arg && arg.cam) await this.frameFor(arg.cam, null, 0);
      const done = arg && arg.eq ? await this.react(arg.eq, arg.at) : null;
      const p = this.v.act(name, arg); const t = setInterval(() => this.drawHud(), 250);
      const shown = done ? done() : null;
      try { await p; await shown; } finally { clearInterval(t); }
      if (ACT_AFTER[name]) AU.sfx(ACT_AFTER[name]);
      if (arg && arg.out && arg.out.label) this.s.made[arg.out.key || arg.out.label] = 1;
      if (arg && arg.wake_face) this.v.face(arg.wake_face, 'awake');
      this.drawHud(); this.live(this.gen);
    }
    roundEnd(n) {
      AU.sfx('win'); this.hideAll(); this.twist(null);
      const r = this.res[n] || {}, rows = Object.entries(r);
      const pts = rows.reduce((a, [, x]) => a + (x.how === 'self' ? 2 : x.how === 'hint' ? 1 : 0) * (x.why ? 2 : 1), 0);
      const max = rows.reduce((a, [, x]) => a + 2 * (x.why ? 2 : 1), 0);
      const own = rows.filter(([, x]) => x.how === 'self').length;
      const weak = rows.filter(([, x]) => x.how !== 'self').map(([, x]) => x.label);
      const old = store.get('weak', []);
      store.set('weak', weak.length ? [...new Set([...weak, ...old])].slice(0, 6) : old.filter(w => !rows.some(([, x]) => x.label === w)));
      const icon = h => h === 'self' ? '<b class="k s">★ khud</b>' : h === 'hint' ? '<b class="k h">💡 hint</b>' : h === 'missed' ? '<b class="k m">✗ andaaza</b>' : '<b class="k d">👀 dekh kar</b>';
      const ns = F.rounds.map(r => r.n), i = ns.indexOf(n), next = ns[i + 1];
      const goals = (F.goals || []).map(g => '1 ' + g.label).join(' + ');
      screen.innerHTML = `<div class="card end"><div class="kicker">${esc(this.R.title || 'Round ' + n)} poora${goals ? ' · game target: ' + esc(goals) : ''}</div>
        <div class="eh"><h2>${own === rows.length ? 'Sab khud se!' : `${own} / ${rows.length} khud se`}</h2>
        <div class="score"><span>${pts}</span> / ${max} ank <small>khud = 2, hint = 1, dekh kar = 0; "kyon" wale double</small></div></div>
        ${this.R.twist === 'ghadi' ? `<div class="miss">⏱ Samay par: ${rows.filter(([, x]) => x.inTime).length} / ${rows.length}</div>` : ''}
        <div class="steps">${rows.map(([, x]) => `<div>${icon(x.how)}<span>${esc(x.label)}${x.why ? ' <em>kyon</em>' : ''}</span></div>`).join('')}</div>
        <div class="row"><button class="btn" id="nx">${next ? esc((F.rounds[i + 1] || {}).title || 'Round ' + next) : 'Aakhri challenge'}</button><button class="btn alt" id="ag">Phir se</button><button class="btn alt" id="mn">Menu</button></div></div>`;
      screen.querySelector('#nx').onclick = () => next ? this.round(next) : this.challenge();
      screen.querySelector('#ag').onclick = () => this.round(n);
      screen.querySelector('#mn').onclick = () => this.title();
    }

    /* --- the final challenge: no help; mistakes come back first next time --- */
    async challenge() {
      this.stopAll(); const g = this.gen;
      fx.querySelector('.lmap')?.remove(); this.levels = null;
      screen.innerHTML = ''; this.hideAll(); this.inCh = true; this.s = {round: 0, made: {}};
      await this.v.act('reset', {counts: F.challenge_counts || F.counts || {}, mirror: false}); this.v.labels(false); this.drawHud();
      const Q = Object.fromEntries((F.challenge || []).map(q => [q.key, q]));
      const last = store.get('miss', []).filter(k => Q[k]);
      const order = [...last, ...Object.keys(Q).filter(k => !last.includes(k))];
      // a question the learner got wrong in the rounds comes back once more (Navin, 14 December 2026: "revise learn and
      // completely put the concept in his mind")
      for (const k of [...this.missedQ].slice(-3)) { const q = this.againItem(k); if (q) { Q[q.key] = q; order.push(q.key); } }
      const got = {}, missNow = [];
      const style = F.challenge_style || 'plain', n = Object.keys(Q).length;
      this.boss = style === 'boss' ? {hp: n, max: n, hearts: 3} : null;
      this.tez = style === 'tez' ? {start: performance.now(), ms: n * 9000, fast: 0} : null;
      try {
        AU.music(true);
        if (LINES.c_intro) await this.say('c_intro');
        if (last.length && LINES.c_last) await this.say('c_last');
        for (const k of order) {
          this.live(g);
          const q = Q[k];
          if (q.line && LINES[q.line]) await this.say(q.line, {keep: true}).catch(() => { });
          const q0 = performance.now();
          const ok = q.t === 'order' ? await this.chOrder(q) : await this.chPick(q);
          this.live(g);
          got[k] = ok; if (!ok) missNow.push(k);
          if (this.tez && ok && performance.now() - q0 < 9000) this.tez.fast++;
          if (this.boss) { if (ok) this.boss.hp--; else this.boss.hearts = Math.max(0, this.boss.hearts - 1); }
          screen.innerHTML = '';
          if (q.after && LINES[q.after]) await this.book(q.after);
        }
        store.set('miss', missNow.filter(k => !k.startsWith('again:')));
        for (const k of Object.keys(got)) if (k.startsWith('again:') && got[k]) this.missedQ.delete(k.slice(6));
        store.set('missq', [...this.missedQ]);
        const pts = Object.entries(got).reduce((a, [k, ok]) => a + (ok ? 2 * (Q[k].why ? 2 : 1) : 0), 0), max = Object.keys(Q).reduce((a, k) => a + 2 * (Q[k].why ? 2 : 1), 0);
        if (LINES.c_done) await this.say('c_done').catch(() => { });
        const won = this.boss ? (this.boss.hp <= 0 ? '<div class="miss good">💥 Bhool-bhoot haar gaya!</div>' : `<div class="miss">Bhool-bhoot ke ${this.boss.hp} hisse bache: agli baar!</div>`) : '';
        const fast = this.tez ? `<div class="miss">⚡ Tez jawab: ${this.tez.fast} / ${n}</div>` : '';
        this.boss = null; this.tez = null;
        screen.innerHTML = `<div class="card end"><div class="kicker">Aakhri challenge · bina madad</div><h2>${pts} / ${max} ank</h2>${won}${fast}
          <div class="steps">${Object.entries(got).map(([k, ok]) => `<div>${ok ? '<b class="k s">★ sahi</b>' : '<b class="k d">✗ galat</b>'}<span>${esc(Q[k].label)}${Q[k].why ? ' <em>kyon</em>' : ''}</span></div>`).join('')}</div>
          ${missNow.length ? `<div class="miss"><b>Agli baar yeh pehle poochhe jaayenge:</b> ${missNow.map(k => esc(Q[k].label)).join(' · ')}</div>` : '<div class="miss good">Sab sahi! Agli baar poora challenge naye kram mein.</div>'}
          <div class="row"><button class="btn" id="ag">Phir challenge</button><button class="btn alt" id="mn">Menu</button></div></div>`;
        screen.querySelector('#ag').onclick = () => this.challenge();
        screen.querySelector('#mn').onclick = () => { this.inCh = false; this.title(); };
      } catch (e) { if (e.message !== 'stale') { console.error(e); throw e; } }
    }
    againItem(key) {
      const b = F.beats.find(x => x.key === key); if (!b || !LINES[b.q]) return null;
      const label = th => ((F.things || {})[th] || {}).label || th;
      let o = null;
      if (b.ask === 'choose' && !b.right) { const r = b.options.find(x => x.ok), w = shuffle(b.options.filter(x => !x.ok)).slice(0, 2); if (r && w.length) o = [r.t, ...w.map(x => x.t)]; }
      else if ((b.ask === 'drag' || b.ask === 'choose') && b.right && b.tray) { const r = b.right[0][0], w = shuffle(b.tray.filter(x => x !== r)).slice(0, 2); if (w.length) o = [label(r), ...w.map(label)]; }
      if (!o) return null;
      return {key: 'again:' + key, t: 'pick', p: LINES[b.q].en, o, a: 0, label: (b.label || key) + ' (dobara)', kind: '🔁 pehle galti hui thi'};
    }
    chCard(html) {
      this.bubble(null);
      const B = this.boss, T = this.tez;
      const head = B ? `<div class="boss"><span class="bf">👾</span><span class="bn">Bhool-bhoot</span><span class="hp"><i style="width:${(100 * B.hp / B.max).toFixed(0)}%"></i></span><span class="hearts">${'❤'.repeat(B.hearts)}${'♡'.repeat(3 - B.hearts)}</span></div>`
        : T ? `<div class="tez"><span>⚡ Tez round</span><span class="tb"><i></i></span></div>` : '';
      screen.innerHTML = `<div class="card chq${B ? ' bossy' : ''}">${head}${html}</div>`;
      if (T) { const bar = screen.querySelector('.tez .tb i'); const step = () => { if (!this.tez || !bar.isConnected) return; bar.style.width = (100 * Math.max(0, 1 - (performance.now() - T.start) / T.ms)).toFixed(1) + '%'; requestAnimationFrame(step); }; step(); }
      return screen.querySelector('.card');
    }
    chHit(ok) {   // the boss takes a hit, or laughs
      const c = screen.querySelector('.card.chq'); if (!c || !this.boss) return;
      const bf = c.querySelector('.boss .bf'); if (!bf) return;
      bf.classList.remove('hit', 'laugh'); void bf.offsetWidth; bf.classList.add(ok ? 'hit' : 'laugh');
      const hp = c.querySelector('.boss .hp i'); if (hp && ok) hp.style.width = (100 * Math.max(0, this.boss.hp - 1) / this.boss.max).toFixed(0) + '%';
      AU.sfx(ok ? 'zap' : 'bad');
    }
    chOrder(q) {
      return new Promise((res, rej) => {
        const g = this.gen, seq = [], items = shuffle(q.items), domino = q.as === 'domino', factory = q.as === 'factory'; let wrong = false;
        // domino (khel_jod): the tiles stand in a row; a complete row falls tile by tile, a wrong tile stops the fall
        const topple = upto => screen.querySelectorAll('.seq .slot').forEach((el, i) => { if (i < upto) setTimeout(() => { el.classList.add('fall'); AU.sfx('tap'); if (i === upto - 1 && upto === q.items.length) AU.sfx('good'); }, 250 + i * 260); });
        const draw = () => {
          // factory (khel_jod): each step goes onto the line at its own station and is stamped; the line rolls on
          const c = this.chCard(`<div class="kicker">Challenge · ${domino ? 'domino' : factory ? 'factory line' : 'kram'}</div><p class="q">${esc(q.p || 'Put these in order.')}</p>
            <div class="seq${domino ? ' domino' : ''}${factory ? ' factory' : ''}">${q.items.map((_, i) => `<span class="slot${seq[i] ? ' on' : ''}${seq[i] && seq[i] !== q.items[i] ? ' bad' : ''}${factory && i === seq.length ? ' next' : ''}">${factory ? `<b class="st">⚙️ ${i + 1}</b>` : ''}${seq[i] ? esc(seq[i]) : factory ? '' : i + 1}</span>`).join(factory ? '' : '<i>→</i>')}</div>
            <div class="opts grid">${items.map(t => `<button class="opt" data-t="${esc(t)}" ${seq.includes(t) ? 'disabled' : ''}>${esc(t)}</button>`).join('')}</div>`);
          c.querySelectorAll('[data-t]').forEach(b => b.onclick = () => {
            if (g !== this.gen) return rej(new Error('stale'));
            const t = b.dataset.t, i = seq.length;
            AU.init(); AU.sfx('tap');
            if (t !== q.items[i]) { wrong = true; AU.sfx('bad'); seq.push(...q.items.slice(i)); draw(); if (domino) topple(i); this.chHit(false); setTimeout(() => res(false), 2200); return; }
            seq.push(t); draw(); if (factory) AU.sfx('stamp');
            if (seq.length === q.items.length) { if (domino) topple(seq.length); else AU.sfx('good'); this.chHit(true); setTimeout(() => res(!wrong), domino ? 600 + seq.length * 260 : 900); }
          });
        };
        draw();
      });
    }
    chPick(q) {
      return new Promise((res, rej) => {
        const g = this.gen, opts = shuffle(q.o.map((t, i) => ({t, ok: i === q.a})));
        const c = this.chCard(`<div class="kicker">Challenge · ${esc(q.kind || (q.t === 'blank' ? 'book ki line' : q.why ? 'what if' : 'sawaal'))}</div>
          ${q.t === 'blank' ? `<blockquote>${esc(q.p).replace('____', '<span class="blank">____</span>')}</blockquote>` : `<p class="q">${esc(q.p)}</p>`}
          <div class="opts">${opts.map((o, i) => `<button class="opt" data-i="${i}">${esc(o.t)}</button>`).join('')}</div>`);
        c.querySelectorAll('[data-i]').forEach(b => b.onclick = () => {
          if (g !== this.gen) return rej(new Error('stale'));
          const o = opts[+b.dataset.i]; AU.init();
          c.querySelectorAll('[data-i]').forEach(x => { x.disabled = true; if (opts[+x.dataset.i].ok) x.classList.add('ok'); });
          if (!o.ok) b.classList.add('bad');
          if (q.t === 'blank') { const bl = c.querySelector('.blank'); if (bl) { bl.textContent = q.o[q.a]; bl.classList.add('ok'); } }
          AU.sfx(o.ok ? 'good' : 'bad'); this.chHit(o.ok);
          setTimeout(() => res(o.ok), o.ok ? 1100 : 2200);
        });
      });
    }
  }
  return {start, AU, store, wait, tween, ease, get run() { return run; }, get view() { return view; }, get form() { return F; }};
})();
