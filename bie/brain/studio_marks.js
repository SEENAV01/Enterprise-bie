// BIE's small letters on screen (Navin's films, notes and games; 16 December 2026). The book reader writes a symbol's
// small letter after "_" (A_y, v_av, n_f) and a raised one after "^" (x^2, 10^{-3}); a group in braces holds more. Every
// player shows them as small letters below or above the line instead of the marks: a child should see A with a small y
// below it, never "A_y". The same rule is in bie/brain/studio_marks.py (the voice says "A y"; tests keep the two alike).
//
// The book's ∆_f H (the enthalpy of formation) is ∆ with a small f, then H.
// What stays as written: a run of underscores (a blank to fill, "____"), words joined by "_" (more than three letters
// before it or a word of more than four after it: file_name, cause_effect), and any line holding a backtick (code).
var BIEMarks = (function () {
  'use strict';
  // a symbol of at most three letters or digits (A, v, ΔH, mV, 10), perhaps with a raised or lowered digit or sign of its
  // own (v², 2p¹), or a ∆ or closing bracket; then _ or ^; then a group in braces or a word of at most four letters or
  // three digits (a raised one may start with a sign: 10^-3). A raised digit after the word belongs to the line (n_f²:
  // n, a small f, squared); a word joined on by "_" is no small letter.
  var MARK = /(?:(?<![\p{L}\p{Nd}_])([\p{L}\p{Nd}]{1,3}[⁰¹²³⁴-⁹⁺⁻₀-₉₊₋]{0,2})|([)∆]))(?:_|\^([+\-−]?))(?:\{([^{}\n]{1,12})\}|(\p{L}{1,4}|\p{Nd}{1,3})(?![\p{L}\p{Nd}_]))/gu;
  var SVG = 'http://www.w3.org/2000/svg';
  var SHIFT = {sub: 0.3, sup: -0.42}, SMALL = 0.7;   // in the line's own type size: how far down/up, and how small
  var styled = false;

  function parts(text) {
    var s = text == null ? '' : String(text), out = [], at = 0, m;
    if (s.indexOf('`') >= 0) return [{k: 't', s: s}];
    MARK.lastIndex = 0;
    while ((m = MARK.exec(s))) {
      var raised = m[3] != null, group = (m[3] || '') + (m[4] != null ? m[4] : m[5]);
      var before = s.slice(at, m.index) + (m[1] || m[2]);
      if (out.length && out[out.length - 1].k === 't') out[out.length - 1].s += before;
      else if (before) out.push({k: 't', s: before});
      out.push({k: raised ? 'sup' : 'sub', s: group.replace(/^-/, '−')});
      at = m.index + m[0].length;
    }
    if (at < s.length || !out.length) out.push({k: 't', s: s.slice(at)});
    return out;   // written pieces never stand next to each other (the Python twin's parts() gives the same list)
  }

  function marked(text) {
    var p = parts(text);
    return p.length > 1 || p[0].k !== 't';
  }

  function plain(text) {
    // the words without the marks, as a reader would say them: A_y -> "A y", x^2 -> "x 2"
    return parts(text).map(function (p) { return p.k === 't' ? p.s : ' ' + p.s; }).join('');
  }

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c];
    });
  }

  function style() {
    if (styled || typeof document === 'undefined' || !document.head) return;
    styled = true;
    var st = document.createElement('style');   // top is in the small letter's own size: SHIFT is in the line's
    st.textContent = 'sub.bm,sup.bm{font-size:' + SMALL + 'em;line-height:0;position:relative;vertical-align:baseline}' +
      'sub.bm{top:' + (SHIFT.sub / SMALL).toFixed(3) + 'em}sup.bm{top:' + (SHIFT.sup / SMALL).toFixed(3) + 'em}';
    document.head.appendChild(st);
  }

  // escaped HTML with <sub>/<sup> for the marks: for pages that build their HTML as strings
  function html(text) {
    var p = parts(text);
    if (p.length > 1 || p[0].k !== 't') style();
    return p.map(function (q) { return q.k === 't' ? esc(q.s) : '<' + q.k + ' class="bm">' + esc(q.s) + '</' + q.k + '>'; }).join('');
  }

  // the nodes for a marked text: text and <sub>/<sup> in HTML; in SVG, <tspan>s that move the baseline (and, when more
  // follows in the same line, one that brings it back)
  function nodes(p, svg, more) {
    var out = [];
    if (svg) {
      var now = 0;                                       // the baseline's shift so far, in the line's type size
      p.forEach(function (q) {
        var t = document.createElementNS(SVG, 'tspan'), size = q.k === 't' ? 1 : SMALL, to = SHIFT[q.k] || 0;
        if (size !== 1) t.style.fontSize = size + 'em';
        if (to !== now) t.setAttribute('dy', ((to - now) / size).toFixed(3) + 'em');
        now = to;
        t.textContent = q.s;
        out.push(t);
      });
      if (more && now) {
        var back = document.createElementNS(SVG, 'tspan');
        back.setAttribute('dy', (-now).toFixed(3) + 'em');
        back.textContent = '​';
        out.push(back);
      }
      return out;
    }
    style();
    p.forEach(function (q) {
      if (q.k === 't') { out.push(document.createTextNode(q.s)); return; }
      var e = document.createElement(q.k);
      e.className = 'bm';
      e.textContent = q.s;
      out.push(e);
    });
    return out;
  }

  // fill an HTML element or an SVG <text>/<tspan> with the text; without marks this is exactly el.textContent = text
  function fill(el, text) {
    var s = text == null ? '' : String(text), p = parts(s);
    el._raw = s;
    if (p.length === 1 && p[0].k === 't') { el.textContent = s; return el; }
    el.textContent = '';
    nodes(p, el.namespaceURI === SVG, false).forEach(function (n) { el.appendChild(n); });
    return el;
  }

  // the text an element was filled with (for pages that compare what is shown with what was asked)
  function raw(el) {
    return el && el._raw != null ? el._raw : (el ? el.textContent : '');
  }

  // for pages that write their HTML as strings in many places (the khel game): every text node put under ``root``, now
  // or later, has its marks drawn; attributes, scripts, styles and form fields are left alone
  var SKIP = {SCRIPT: 1, STYLE: 1, TEXTAREA: 1, INPUT: 1, OPTION: 1, SUB: 1, SUP: 1, TITLE: 1};
  function mend(node) {
    var s = node.data, parent = node.parentNode;
    if (!parent || (s.indexOf('_') < 0 && s.indexOf('^') < 0) || SKIP[parent.nodeName.toUpperCase()] || parent.isContentEditable) return;
    if (parent.classList && parent.classList.contains('bm-keep')) return;
    var p = parts(s);
    if (p.length === 1 && p[0].k === 't') return;
    nodes(p, parent.namespaceURI === SVG, !!node.nextSibling).forEach(function (n) { parent.insertBefore(n, node); });
    parent.removeChild(node);
  }
  function walk(root) {
    if (!root) return;
    if (root.nodeType === 3) { mend(root); return; }
    if (root.nodeType !== 1 && root.nodeType !== 11) return;
    var list = [], it = document.createTreeWalker(root, 4), n;
    while ((n = it.nextNode())) list.push(n);
    list.forEach(mend);
  }
  function watch(root) {
    if (!root || typeof MutationObserver === 'undefined') return null;
    walk(root);
    var seen = new MutationObserver(function (changes) {
      changes.forEach(function (c) {
        if (c.type === 'characterData') mend(c.target);
        else c.addedNodes.forEach(walk);
      });
    });
    seen.observe(root, {childList: true, subtree: true, characterData: true});
    return seen;
  }

  return {parts: parts, marked: marked, plain: plain, html: html, fill: fill, raw: raw, watch: watch};
})();
if (typeof module !== 'undefined' && module.exports) module.exports = BIEMarks;
