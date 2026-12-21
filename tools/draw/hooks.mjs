// Stands in for WatchDrip+ with made-up readings, so a face can run under Node.
export async function resolve(spec, ctx, next) {
  if (/\/watchdrip(V3)?$/.test(spec)) return {url: 'stub:wd' + (spec.endsWith('V3') ? '3' : ''), shortCircuit: true};
  if (spec.startsWith('.') && !spec.endsWith('.js')) spec += '.js';
  return next(spec, ctx);
}
export async function load(url, ctx, next) {
  if (url.startsWith('stub:')) {
    const n = url.endsWith('3') ? 'WatchdripV3' : 'Watchdrip';
    return {format: 'module', shortCircuit: true, source: `export class ${n} {
  prepare() {} start() {} destroy() {}
  setUpdateValueWidgetCallback(f) { this.value = f; } setUpdateTimesWidgetCallback(f) { this.times = f; }
  setOnUpdateStartCallback() {} setOnUpdateFinishCallback() {}
  createGraph() { this.graph = {}; }
  drawGraph() {
    if (!this.graph?.draw) return;
    this.watchdripData = {getGraph: () => ({fuzzer: 30000})};
    const t0 = 1000000, step = 10;
    this.graph.setViewport({left: t0, right: t0 + 35 * step, bottom: 0, top: 324});
    const lines = {inRange: {points: []}, high: {points: []}, low: {points: []}};
    for (let n = 0; n < 36; n++) {
      const u = n / 35;
      const at = (x) => 7.3 + 0.9 * Math.sin(x * 10) + 4.1 * Math.exp(-(((x - 0.34) / 0.1) ** 2)) - 3.7 * Math.exp(-(((x - 0.68) / 0.065) ** 2));
      // the last fifth of the chart follows the trend being drawn: mmol/L change over it
      const rise = {Flat: 0, FortyFiveUp: 1.4, SingleUp: 2.4, DoubleUp: 3.4, FortyFiveDown: -1.2, SingleDown: -2.2, DoubleDown: -5.2, None: 0}[process.env.TREND || 'FortyFiveDown'];
      const v = !process.env.TREND ? at(u) - 0.6 * Math.exp(-(((u - 1) / 0.1) ** 2)) : u <= 0.8 ? at(u) : at(0.8) + rise * ((u - 0.8) / 0.2) ** 1.4;
      globalThis.__bg = Math.round(v * 18);
      lines[v > 10 ? 'high' : v < 3.9 ? 'low' : 'inRange'].points.push([t0 + n * step, Math.round(v * 18)]);
    }
    lines.lineHigh = {points: [[t0, 180]]}; lines.lineLow = {points: [[t0, 70]]};
    this.graph.setLines(lines); this.graph.draw();
  }
}`};
  }
  if (url.startsWith('file:') && url.endsWith('.js')) return next(url, {...ctx, format: 'module'});
  return next(url, ctx);
}
