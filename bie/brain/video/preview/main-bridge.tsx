// The bridge (Raasta 2a, ROADMAP "Agreed on 9 December 2026"): BIE's own toolbox blocks inside a film page.
// The film player (bie/brain/studio_player.html) is plain SVG and HTML; these blocks are React components written for
// Remotion (Task 046a), demo-proven but never joined to the film line. This bundle gives the player one small API,
// window.BIEBlocks.mount(el, name, data, {fps, width, height}) -> {seek(seconds), unmount()}: the block is drawn at its
// own 1920x1080 size inside ``el`` (the player scales the panel) and shows the frame of the time it is told.
// Only blocks whose code needs nothing beyond React, D3 and KaTeX are in it (2D graphs, charts, waves, timelines,
// orbits, maps, beams); three.js, Mol*, 3Dmol.js, matter.js and Mermaid blocks come in later parts.
import React from "react";
import { createRoot } from "react-dom/client";
import { FrameProvider } from "remotion";
import { getBlock } from "../blocks/registry";
import "../blocks/toolbox/maths";
import "../blocks/toolbox/charts";
import "../blocks/toolbox/signals";
import "../blocks/toolbox/timeline";
import "../blocks/toolbox/graphs";
import "../blocks/toolbox/astro";
import "../blocks/toolbox/mechanics";
import "../blocks/toolbox/maps";
import css from "./bridge-css.gen";

export const NAMES = ["function_graph", "equation_steps", "xy_lines", "wave", "signal_trace", "timeline_build",
  "network_graph", "orbits", "sky_dome", "beam_load", "heat_plate", "india_map"];

declare global { interface Window { BIEBlocks: unknown } }

let styled = false;
function style() {
  if (styled || !css) return;
  const s = document.createElement("style");
  s.textContent = css;
  document.head.appendChild(s);
  styled = true;
}

window.BIEBlocks = {
  names: () => NAMES.filter((n) => !!getBlock(n)),
  mount(el: HTMLElement, name: string, data: unknown, opts: { fps?: number; width?: number; height?: number } = {}) {
    const Block = getBlock(name);
    if (!Block) throw new Error("BIE_BLOCK_UNKNOWN:" + name);
    style();
    const fps = opts.fps || 30, width = opts.width || 1920, height = opts.height || 1080;
    const root = createRoot(el);
    let last = -1;
    const draw = (frame: number) => {
      if (frame === last) return;
      last = frame;
      root.render(
        <FrameProvider frame={frame} config={{ fps, width, height, durationInFrames: 1000000 }}>
          <div style={{ position: "relative", width, height }}><Block data={data as never} at={0} width={width} height={height} /></div>
        </FrameProvider>,
      );
    };
    draw(0);
    return { seek: (seconds: number) => draw(Math.max(0, Math.round(seconds * fps))), unmount: () => root.unmount() };
  },
};
