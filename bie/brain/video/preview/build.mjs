// Bundles the preview harness with esbuild; "remotion" resolves to the small compatible shim.
//   node build.mjs <dist>             core blocks only (bundle.js + index.html), as before
//   node build.mjs <dist> --engine    also the showing engine (engine.js + engine.html, Phase 1: ../engine/engine.mjs,
//                                     plain SVG, no React; the same window API, so stills, MP4 and audit work unchanged)
//   node build.mjs <dist> --engine3d  also the engine with its 3D layer (engine3d.js + engine3d.html: ../engine/engine3d.mjs,
//                                     three.js from NODE_PATH), only for show-specs with a 3D model (render.py needs_3d)
//   node build.mjs <dist> --toolbox   also the toolbox bundle (toolbox.js + toolbox.css + toolbox.html, Task 046a):
//                                     the core blocks plus three.js, KaTeX, D3, 3Dmol.js, Mol*, matter.js, cannon-es
//                                     blocks; "@remotion/three" resolves to three-lite.tsx (ThreeCanvas shim).
// Packages come from NODE_PATH (the CI lane installs them pinned, as of tools/npm_before.txt).
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const out = process.argv[2] && !process.argv[2].startsWith("--") ? process.argv[2] : join(here, "dist");
const toolbox = process.argv.includes("--toolbox");
const engine = process.argv.includes("--engine");
const engine3d = process.argv.includes("--engine3d");
const bridge = process.argv.includes("--bridge");
const nodePath = process.env.NODE_PATH || execFileSync("npm", ["root", "-g"]).toString().trim();
const candidates = [process.env.ESBUILD, join(nodePath, "esbuild/bin/esbuild"), "/opt/npm-tools/node_modules/esbuild/bin/esbuild"].filter(Boolean);
const esbuild = candidates.find((c) => existsSync(c)) || "esbuild";
mkdirSync(out, { recursive: true });
const common = ["--bundle", "--format=iife", "--jsx=automatic", "--minify", `--alias:remotion=${join(here, "remotion-lite.tsx")}`,
  "--define:process.env.NODE_ENV=\"production\"", "--define:global=globalThis"];
const env = { ...process.env, NODE_PATH: nodePath };
execFileSync(esbuild, [join(here, "main.tsx"), ...common, `--outfile=${join(out, "bundle.js")}`], { stdio: "inherit", env });
const page = (script, css) => `<!doctype html><html><head><meta charset="utf-8">${css ? `<link rel="stylesheet" href="${css}">` : ""}
<style>html,body{margin:0;padding:0;background:#06121c;width:1920px;height:1080px;overflow:hidden}#root{position:relative;width:1920px;height:1080px}</style>
</head><body><div id="root"></div><script src="${script}"></script></body></html>`;
writeFileSync(join(out, "index.html"), page("bundle.js"));
if (toolbox) {
  execFileSync(esbuild, [join(here, "main-toolbox.tsx"), ...common, `--alias:@remotion/three=${join(here, "three-lite.tsx")}`,
    "--loader:.woff2=dataurl", "--loader:.woff=dataurl", "--loader:.ttf=dataurl", "--log-level=error",
    `--outfile=${join(out, "toolbox.js")}`], { stdio: "inherit", env });
  writeFileSync(join(out, "toolbox.html"), page("toolbox.js", existsSync(join(out, "toolbox.css")) ? "toolbox.css" : ""));
}
if (bridge) {
  // the film bridge (Raasta 2a): KaTeX's CSS with its fonts as data first, then one script that carries that CSS, so a
  // film page stays one offline file (bie/brain/film_bridge.py commits it into the almaari)
  // only the woff2 fonts go in (every browser that plays the film reads woff2); woff and ttf are left out
  execFileSync(esbuild, [join(here, "bridge-css.css"), "--bundle", "--minify", "--loader:.woff2=dataurl", "--loader:.woff=empty",
    "--loader:.ttf=empty", "--log-level=error", `--outfile=${join(out, "bridge.css")}`], { stdio: "inherit", env });
  const { readFileSync } = await import("node:fs");
  writeFileSync(join(here, "bridge-css.gen.ts"), "export default " + JSON.stringify(readFileSync(join(out, "bridge.css"), "utf8")) + ";\n");
  execFileSync(esbuild, [join(here, "main-bridge.tsx"), ...common, "--loader:.css=empty", "--log-level=error",
    `--outfile=${join(out, "bridge.js")}`], { stdio: "inherit", env });
}
if (engine) {
  execFileSync(esbuild, [join(here, "../engine/engine.mjs"), "--bundle", "--format=iife", "--minify", "--log-level=error",
    `--outfile=${join(out, "engine.js")}`], { stdio: "inherit", env });
  writeFileSync(join(out, "engine.html"), `<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0"><div id="root"></div><script src="engine.js"></script></body></html>`);
}
if (engine3d) {
  execFileSync(esbuild, [join(here, "../engine/engine3d.mjs"), "--bundle", "--format=iife", "--minify", "--log-level=error",
    `--outfile=${join(out, "engine3d.js")}`], { stdio: "inherit", env });
  writeFileSync(join(out, "engine3d.html"), `<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0"><div id="root"></div><script src="engine3d.js"></script></body></html>`);
}
console.log("built " + out + (toolbox ? " (with toolbox)" : "") + (bridge ? " (with the film bridge)" : "") + (engine ? " (with engine)" : "") + (engine3d ? " (with 3D)" : ""));
