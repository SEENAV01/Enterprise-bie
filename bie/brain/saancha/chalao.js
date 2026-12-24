// The saancha's engine for pages (film, game, notes, tutor): the twin of agla, chalao and agar in bie/brain/saancha.
// tests/test_saancha.py runs both on every model and every machine blocked, and they must agree.
var SAANCHA = (function () {
  'use strict';
  function thing(k) { return k.split('@')[0]; }
  function endless(m, bina, id) { return !!(m.cheezein[id] || {}).bhandaar && bina.indexOf(id) < 0; }
  // the step that happens next where `here` is what is where, or null
  function agla(m, here, band, bina) {
    band = band || []; bina = bina || [];
    for (var i = 0; i < m.kadam.length; i++) {
      var s = m.kadam[i], take = s.leta || {};
      if (band.indexOf(s.kaun) >= 0 || band.indexOf(s.id) >= 0) continue;
      if (Object.keys(take).every(function (k) { return endless(m, bina, thing(k)) || (here[k] || 0) >= take[k]; })) return s;
    }
    return null;
  }
  function karo(m, here, s, bina) {
    Object.keys(s.leta || {}).forEach(function (k) { if (!endless(m, bina || [], thing(k))) here[k] = (here[k] || 0) - s.leta[k]; });
    Object.keys(s.deta || {}).forEach(function (k) { here[k] = (here[k] || 0) + s.deta[k]; });
    return here;
  }
  function shuru(m, bina, start) {
    var from = start || m.shuru || {}, here = {};
    Object.keys(from).forEach(function (k) { if ((bina || []).indexOf(thing(k)) < 0) here[k] = from[k]; });
    return here;
  }
  function chalao(m, start, band, bina, limit) {
    var here = shuru(m, bina, start), done = [], s;
    while (done.length < (limit || 2000) && (s = agla(m, here, band, bina))) { karo(m, here, s, bina); done.push(s.id); }
    var hai = {};
    Object.keys(here).forEach(function (k) { if (here[k] > 0) hai[k] = here[k]; });
    return {ghatna: done, hai: hai, ruke: m.kadam.map(function (x) { return x.id; }).filter(function (x) { return done.indexOf(x) < 0; })};
  }
  function agar(m, band, bina, start) {
    var whole = chalao(m, start), now = chalao(m, start, band, bina), jama = {}, kam = {};
    Object.keys(now.hai).forEach(function (k) { var d = now.hai[k] - (whole.hai[k] || 0); if (d > 0) jama[k] = d; });
    Object.keys(whole.hai).forEach(function (k) {
      var d = whole.hai[k] - (now.hai[k] || 0); if (d > 0 && (bina || []).indexOf(thing(k)) < 0) kam[k] = d;
    });
    return {ruke: now.ruke.filter(function (x) { return whole.ruke.indexOf(x) < 0; }), jama: jama, kam: kam};
  }
  return {thing: thing, agla: agla, karo: karo, shuru: shuru, chalao: chalao, agar: agar};
})();
if (typeof module !== 'undefined') module.exports = SAANCHA;
