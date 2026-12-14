/* BIE khel (game) art: everything the game draws that is not the picture itself.
   Molecules come from BIE's molecule kit (bie/brain/molecule_kit.json), the same parts and CPK colours as the films;
   big molecules are pills in their kit colour so a phone can read them; characters get faces (asleep, awake, talking,
   glad, sad) like the films' feelings (part 6, step 3). Map units: the picture is 1600 x 900. */
window.KhelArt = function (KIT) {
  const E = KIT.elements || {};
  const atomGrad = Object.keys(E).map(k => `<radialGradient id="ka-${k}" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="${E[k][0]}"/><stop offset=".6" stop-color="${E[k][1]}"/><stop offset="1" stop-color="${E[k][2]}"/></radialGradient>`).join('');
  const N = E.N || ['#c2d6ff', '#3c70e0', '#132f6c'];
  const defs = `<defs>${atomGrad}
    <radialGradient id="kgPair" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="${N[0]}"/><stop offset=".55" stop-color="${N[1]}"/><stop offset="1" stop-color="${N[2]}"/></radialGradient>
    <radialGradient id="kgSun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff7c2"/><stop offset=".55" stop-color="#ffd43b"/><stop offset="1" stop-color="#f59f00"/></radialGradient>
    <radialGradient id="kgGlow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6b0" stop-opacity=".95"/><stop offset="1" stop-color="#ffd43b" stop-opacity="0"/></radialGradient>
    <radialGradient id="kgHole" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#1b0b2e" stop-opacity=".9"/><stop offset=".6" stop-color="#5f3dc4" stop-opacity=".55"/><stop offset="1" stop-color="#9775fa" stop-opacity="0"/></radialGradient>
    <linearGradient id="kgBeam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff3a8" stop-opacity=".95"/><stop offset="1" stop-color="#ffd43b" stop-opacity=".55"/></linearGradient>
  </defs>`;
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
  const MOL = 52;   // map units per kit unit
  function molecule(name, scale = 1) {
    const spec = (KIT.molecules || {})[name]; if (!spec) return '';
    let out = '';
    for (const q of spec.parts) {
      const k = q[0];
      if (k === 'b') out += `<line x1="${q[1]}" y1="${q[2]}" x2="${q[3]}" y2="${q[4]}" stroke="#dfe7ea" stroke-width=".16" stroke-linecap="round" opacity=".92"/>`;
      else if (k === 'a') out += `<circle cx="${q[2]}" cy="${q[3]}" r="${q[4]}" fill="url(#ka-${q[1]})" stroke="rgba(0,0,0,.25)" stroke-width=".02"/>`;
      else if (k === 'g') out += `<circle cx="${q[1]}" cy="${q[2]}" r="${q[3]}" fill="${(E[q[4]] || ['#fff'])[0]}" opacity=".45"/>`;
      else if (k === 'o') out += `<circle cx="${q[1]}" cy="${q[2]}" r="${q[3]}" fill="none" stroke="#bfe6ff" stroke-width=".07" stroke-dasharray=".18 .12"/>`;
      else if (k === 't') out += `<text x="${q[2]}" y="${q[3] + .2}" text-anchor="middle" font-size="${q[5] || .62}" font-weight="900" font-family="Nunito,sans-serif" fill="${q[4] || '#1a1206'}">${esc(q[1])}</text>`;
    }
    return `<g transform="scale(${MOL * scale})">${out}</g>`;
  }
  const atoms = name => ((KIT.molecules || {})[name] || {parts: []}).parts.filter(q => q[0] === 'a').length;
  const lbl = (t, y = 50, c = '#3b2f1a') => `<text y="${y}" text-anchor="middle" font-size="19" font-weight="900" fill="${c}" font-family="Nunito" paint-order="stroke" stroke="#fff6dc" stroke-width="5">${esc(t)}</text>`;
  const pill = (txt, fill, w) => { w = w || 34 + String(txt).length * 13; return `<rect x="${-w / 2}" y="-21" width="${w}" height="42" rx="21" fill="${fill}" stroke="#fff" stroke-width="3"/><ellipse cx="${-w / 2 + 22}" cy="-9" rx="12" ry="5" fill="#fff" opacity=".35"/><text y="8" text-anchor="middle" font-size="21" font-weight="900" fill="#fff" font-family="Nunito,sans-serif">${esc(txt)}</text>`; };
  // one H⁺ is a bead: the kit's proton, big enough to read on a phone
  const bead = () => molecule('H+', .82);
  const patch = () => `<rect x="-46" y="-26" width="92" height="52" rx="16" fill="#e9f3ef" stroke="#1f7a72" stroke-width="3"/>${[-30, -15, 0, 15, 30].map(x => `<circle cx="${x}" cy="-14" r="7" fill="#2b9c8f"/><circle cx="${x}" cy="14" r="7" fill="#2b9c8f"/><path d="M${x} -7 v14" stroke="#e9c46a" stroke-width="3"/>`).join('')}`;
  const sun = () => `<g class="rays">${Array.from({length: 12}, (_, i) => `<path d="M0 -62 L7 -84 L-7 -84Z" fill="#ffc21a" transform="rotate(${i * 30})"/>`).join('')}</g><circle r="56" fill="url(#kgGlow)" opacity=".8"/><circle r="44" fill="url(#kgSun)" stroke="#f08c00" stroke-width="3"/><ellipse cx="-14" cy="-16" rx="13" ry="8" fill="#fff" opacity=".6"/>`;
  // a thing the child brings: small molecules drawn from the kit, big ones as pills in their colour
  function thing(spec, bare) {
    spec = spec || {};
    if (spec.art === 'patch') return patch();
    if (spec.what === 'H+') return bead();
    if (!spec.pill && spec.what && atoms(spec.what) && atoms(spec.what) <= 3) return molecule(spec.what, 1.2) + (bare ? '' : lbl(spec.label || spec.what, 52));
    return pill(spec.label || spec.what || '?', spec.pill || '#5f6b7a');
  }
  /* faces: the film's feelings on a protein or a molecule */
  const eyesOpen = `<ellipse cx="-15" cy="0" rx="10" ry="12.5" fill="#fffef8" stroke="#1d1a16" stroke-width="3"/><ellipse cx="15" cy="0" rx="10" ry="12.5" fill="#fffef8" stroke="#1d1a16" stroke-width="3"/><circle cx="-13.5" cy="2" r="5.4" fill="#1d1a16"/><circle cx="16.5" cy="2" r="5.4" fill="#1d1a16"/><circle cx="-11.6" cy="-.6" r="1.9" fill="#fff"/><circle cx="18.4" cy="-.6" r="1.9" fill="#fff"/>`;
  const zz = c => `<g class="zz"><text x="30" y="-16" font-size="18" font-weight="900" fill="${c}" font-family="Nunito" paint-order="stroke" stroke="#fff" stroke-width="4">z</text><text x="42" y="-32" font-size="13" font-weight="900" fill="${c}" font-family="Nunito" paint-order="stroke" stroke="#fff" stroke-width="3">z</text></g>`;
  const FACE = {
    sleep: {e: `<path d="M-25 1 q10 8 20 0 M5 1 q10 8 20 0" stroke="#1d1a16" stroke-width="3.6" fill="none" stroke-linecap="round"/>`, m: `<path d="M-5 20 q5 3 10 0" stroke="#1d1a16" stroke-width="3" fill="none" stroke-linecap="round"/>`, x: zz('#20403b')},
    awake: {e: eyesOpen, m: `<path d="M-10 19 q10 9 20 0" stroke="#1d1a16" stroke-width="3.6" fill="none" stroke-linecap="round"/>`},
    talk: {e: eyesOpen, m: `<ellipse class="mo" cx="0" cy="22" rx="9" ry="6" fill="#5c1f24" stroke="#1d1a16" stroke-width="3"/>`},
    happy: {e: `<path d="M-25 3 q10 -12 20 0 M5 3 q10 -12 20 0" stroke="#1d1a16" stroke-width="3.8" fill="none" stroke-linecap="round"/>`, m: `<path d="M-12 15 q12 16 24 0 z" fill="#5c1f24" stroke="#1d1a16" stroke-width="3" stroke-linejoin="round"/>`},
    sad: {e: eyesOpen + `<path d="M-27 -12 l13 -6 M27 -12 l-13 -6" stroke="#1d1a16" stroke-width="3.4" stroke-linecap="round"/>`, m: `<path d="M-9 25 q9 -8 18 0" stroke="#1d1a16" stroke-width="3.6" fill="none" stroke-linecap="round"/>`},
    // more feelings for the games (Navin, 14 December 2026: "emoji mein bhaav bhi jod paao to")
    surprised: {e: eyesOpen + `<path d="M-26 -19 q10 -7 20 0 M6 -19 q10 -7 20 0" stroke="#1d1a16" stroke-width="3.2" fill="none" stroke-linecap="round"/>`, m: `<ellipse cx="0" cy="23" rx="7" ry="9" fill="#5c1f24" stroke="#1d1a16" stroke-width="3"/>`},
    worried: {e: eyesOpen + `<path d="M-26 -13 l13 -7 M26 -13 l-13 -7" stroke="#1d1a16" stroke-width="3.2" stroke-linecap="round"/>`, m: `<path d="M-12 23 q4 -5 8 0 q4 5 8 0 q3 -4 6 0" stroke="#1d1a16" stroke-width="3.2" fill="none" stroke-linecap="round"/>`},
    proud: {e: `<path d="M-25 2 q10 -10 20 0 M5 2 q10 -10 20 0" stroke="#1d1a16" stroke-width="3.8" fill="none" stroke-linecap="round"/>`, m: `<path d="M-13 15 q13 13 26 0" stroke="#1d1a16" stroke-width="3.8" fill="none" stroke-linecap="round"/><path d="M15 14 l5 -3" stroke="#1d1a16" stroke-width="3" stroke-linecap="round"/>`},
    excited: {e: eyesOpen + `<path d="M-15 -22 l0 -6 M15 -22 l0 -6 M-24 -20 l-4 -4 M24 -20 l4 -4" stroke="#f08c00" stroke-width="3" stroke-linecap="round"/>`, m: `<path d="M-16 13 q16 22 32 0 z" fill="#5c1f24" stroke="#1d1a16" stroke-width="3" stroke-linejoin="round"/><path d="M-8 21 q8 5 16 0" stroke="#ff8787" stroke-width="3" fill="none"/>`},
    thinking: {e: `<ellipse cx="-15" cy="0" rx="10" ry="12.5" fill="#fffef8" stroke="#1d1a16" stroke-width="3"/><ellipse cx="15" cy="0" rx="10" ry="12.5" fill="#fffef8" stroke="#1d1a16" stroke-width="3"/><circle cx="-18" cy="-5" r="5" fill="#1d1a16"/><circle cx="12" cy="-5" r="5" fill="#1d1a16"/><path d="M6 -19 q10 -6 20 2" stroke="#1d1a16" stroke-width="3" fill="none" stroke-linecap="round"/>`, m: `<path d="M-6 22 l14 -3" stroke="#1d1a16" stroke-width="3.6" stroke-linecap="round"/>`}
  };
  // the travelling pair (two electrons, the film's e⁻ colours) with their own small faces
  const pairFace = m => {
    const eye = {
      sleep: '<path d="M-14 -4 q6 6 12 0 M4 -4 q6 6 12 0" stroke="#0b1f4d" stroke-width="3.5" fill="none" stroke-linecap="round"/>',
      startle: '<circle cx="-9" cy="-6" r="8" fill="#fff"/><circle cx="10" cy="-6" r="8" fill="#fff"/><circle cx="-9" cy="-5" r="3.5" fill="#0b1f4d"/><circle cx="10" cy="-5" r="3.5" fill="#0b1f4d"/>',
      joy: '<path d="M-15 -3 q6 -9 12 0 M3 -3 q6 -9 12 0" stroke="#0b1f4d" stroke-width="3.8" fill="none" stroke-linecap="round"/>',
      tired: '<path d="M-15 -5 h11 M4 -5 h11" stroke="#0b1f4d" stroke-width="3.5" stroke-linecap="round"/>',
      worried: '<circle cx="-8" cy="-5" r="6" fill="#fff"/><circle cx="9" cy="-5" r="6" fill="#fff"/><circle cx="-8" cy="-4" r="3" fill="#0b1f4d"/><circle cx="9" cy="-4" r="3" fill="#0b1f4d"/><path d="M-15 -15 l9 -4 M16 -15 l-9 -4" stroke="#0b1f4d" stroke-width="3" stroke-linecap="round"/>'
    }[m] || '';
    const mouth = {
      sleep: '<ellipse cx="1" cy="10" rx="4" ry="2.5" fill="#0b1f4d"/>', startle: '<ellipse cx="1" cy="11" rx="5" ry="6" fill="#0b1f4d"/>',
      joy: '<path d="M-11 5 q12 16 24 0 z" fill="#0b1f4d"/><path d="M-4 11 q5 5 10 0" fill="#ff8fa3"/>',
      tired: '<path d="M-7 11 h15" stroke="#0b1f4d" stroke-width="3.5" stroke-linecap="round"/><path d="M22 -16 q5 8 0 12 q-5 -4 0 -12z" fill="#a5d8ff"/>',
      worried: '<ellipse cx="1" cy="12" rx="5" ry="4" fill="#0b1f4d"/>'
    }[m] || '';
    return eye + mouth;
  };
  function pair(m, mark) {
    const one = (x, y, s, lead) => `<g transform="translate(${x} ${y}) scale(${s})"><circle r="30" fill="url(#kgPair)" stroke="${N[2]}" stroke-width="2"/><ellipse cx="-10" cy="-15" rx="10" ry="6" fill="#fff" opacity=".55"/>${pairFace(m)}${lead && m === 'sleep' ? zz('#1c3f8f').replace('x="30"', 'x="-46"').replace('x="42"', 'x="-60"') : ''}${lead && m === 'startle' ? '<text x="26" y="-26" font-size="30" font-weight="900" fill="#e03131" font-family="Nunito">!</text>' : ''}</g>`;
    return one(22, 9, .8, false) + one(-18, 0, 1, true) + `<text x="2" y="-36" text-anchor="middle" font-size="18" font-weight="900" fill="${N[2]}" font-family="Nunito" paint-order="stroke" stroke="#fff" stroke-width="5">${esc(mark || '2e⁻')}</text>`;
  }
  const chip = (txt, x, y) => { const w = 18 + String(txt).length * 13.2; return `<g transform="translate(${x} ${y})"><rect x="${-w / 2}" y="-19" width="${w}" height="38" rx="12" fill="#1d2a2b" fill-opacity=".86" stroke="#f3ead8" stroke-opacity=".5"/><text y="7" text-anchor="middle" font-size="21" font-weight="800" fill="#fff8e7" font-family="Nunito,sans-serif">${esc(txt)}</text></g>`; };
  const crack = (x, y) => `<g transform="translate(${x - 28} ${y - 44})"><path d="M0 0 l18 18 -14 10 22 16 -12 12 20 26" stroke="#3b0d0d" stroke-width="9" fill="none" stroke-linejoin="round"/><path d="M0 0 l18 18 -14 10 22 16 -12 12 20 26" stroke="#ff6b6b" stroke-width="3" fill="none" stroke-linejoin="round"/></g><circle cx="${x}" cy="${y}" r="54" fill="none" stroke="#ff6b6b" stroke-width="4" stroke-dasharray="8 8"/>`;
  const hole = (x, y) => `<circle cx="${x}" cy="${y}" r="34" fill="url(#kgHole)"/><circle cx="${x}" cy="${y}" r="20" fill="none" stroke="#b197fc" stroke-width="3" stroke-dasharray="6 5"/>`;
  // drawn as a small molecule (or a bead or a patch), else as a pill
  const small = s => !!s && (s.art === 'patch' || s.what === 'H+' || (!s.pill && !!s.what && atoms(s.what) > 0 && atoms(s.what) <= 3));
  return {defs, esc, molecule, bead, pill, patch, sun, thing, small, FACE, pair, chip, crack, hole, lbl};
};
