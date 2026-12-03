// BIE: formulas and chemical equations (TeX with mhchem) to self-contained SVG, at build time.
// stdin: JSON list of TeX strings; stdout: JSON {tex: svg}. MathJax 3.2.2, Apache-2.0.
const {mathjax} = require('mathjax-full/js/mathjax.js');
const {TeX} = require('mathjax-full/js/input/tex.js');
const {SVG} = require('mathjax-full/js/output/svg.js');
const {liteAdaptor} = require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler} = require('mathjax-full/js/handlers/html.js');
const {AllPackages} = require('mathjax-full/js/input/tex/AllPackages.js');
const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const doc = mathjax.document('', {InputJax: new TeX({packages: AllPackages}), OutputJax: new SVG({fontCache: 'none'})});
let input = '';
process.stdin.on('data', c => input += c);
process.stdin.on('end', () => {
  const out = {};
  for (const tex of JSON.parse(input)) {
    try { out[tex] = adaptor.innerHTML(doc.convert(tex, {display: false})); }
    catch (e) { out[tex] = {error: String(e && e.message || e)}; }
  }
  process.stdout.write(JSON.stringify(out));
});
