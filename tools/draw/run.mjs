// Runs a face with stand-in Zepp OS widgets and prints what it put on screen.
// Usage: node run.mjs <assembled face folder> <face name> [theme number]
// With AOD=1 in the environment it runs the always-on display instead; GRAPH=0, 1 or 2 sets the chart style.
// SECOND=0 to 59 turns Radar's beam and Skeleton's seconds pointer to that second; SECOND=off hides them.
// SCREEN=480 lays it out for a screen of that width; SCREEN=390 draws the face's rectangular
// layout, 390x450, and SCREEN=432 the one for the Bip Max, 432x514.
// TAP=233,394 taps the face there once it is drawn, in the layout's pixels; TAP="233,394 233,394" does it twice.
// CHOOSE="103=100012 104=100008" sets slots, by id, to choices, as on the edit screen.
// IOB=2.4 and RESERVOIR=92 send that much insulin on board and in the pump; without them none is sent, as in the usual pictures.
import {register} from 'node:module';
import fs from 'node:fs';
register('./hooks.mjs', import.meta.url);
const [root, name, theme = '0'] = process.argv.slice(2);
const deep = (n) => new Proxy({}, {get: (t, k) => k in t ? t[k] : `${n}.${String(k)}`});
const SCREEN = +(process.env.SCREEN || 466), SQUARE = {390: {height: 450, entry: 'square'}, 432: {height: 514, entry: 'tall'}}[SCREEN], DESIGN = SQUARE ? 390 : 466;
const CHOSEN = Object.fromEntries((process.env.CHOOSE || '').split(' ').filter(Boolean).map((v) => v.split('=').map(Number)));
let widgets = [], screen, face;
const make = (type, props) => { const w = {type, props: {...props}, visible: true, events: {},
  setProperty(k, v) { if (k === 'prop.VISIBLE') this.visible = v; else if (k === 'prop.MORE') Object.assign(this.props, v); else this.props[k.slice(5).toLowerCase()] = v; },
  addEventListener(e, fn) { this.events[e] = fn; },
  getProperty() { return CHOSEN[this.props.edit_id] || this.props.default_type; } }; widgets.push(w); return w; };
globalThis.hmUI = {createWidget: make, deleteWidget(w) { const i = widgets.indexOf(w); if (i < 0) throw new Error('deleted twice'); widgets.splice(i, 1); }, widget: deep('widget'), prop: deep('prop'), data_type: deep('data'), event: deep('event'), align: deep('align'), show_level: {ONLY_NORMAL: 1, ONAL_AOD: 2, ONLY_EDIT: 4}};
globalThis.hmSetting = {getScreenType: () => screen, screen_type: {WATCHFACE: 1, AOD: 2}, getDeviceInfo: () => ({width: SCREEN, height: SQUARE ? SQUARE.height : SCREEN}), getSystemInfo: () => ({osVersion: 5})};
// The Winter face has a sky for each part of the day; its theme number stands for an hour here.
const hour = name === 'winter' ? [2, 6, 12, 17, 20][+theme] : 12;
globalThis.hmSensor = {id: {TIME: 1}, createSensor: () => ({day: 20, month: 12, week: 7, hour, second: +(process.env.SECOND || 8), utc: 1000})};
globalThis.hmApp = {startApp() {}};
// These start with dots on their charts, and are drawn with their seconds pointers switched on.
const SWEEPS = ['radar', 'skeleton'];
const saved = {theme: +theme, graph: +(process.env.GRAPH ?? (SWEEPS.includes(name) ? 2 : 0)), iob: false, ...(SWEEPS.includes(name) && process.env.SECOND !== 'off' ? {sweepUntil: 121000} : {})};
const files = {'face_style.json': Buffer.from(Uint16Array.from(JSON.stringify(saved), (c) => c.charCodeAt(0)).buffer)}, fds = [];
globalThis.hmFS = {O_CREAT: 1, O_RDWR: 2, O_TRUNC: 4, O_RDONLY: 0, SEEK_SET: 0, open: (p) => fds.push(p) - 1, close() {}, seek() {},
  write: (fd, b) => { files[fds[fd]] = Buffer.from(b); }, read: (fd, b) => new Uint8Array(b).set(files[fds[fd]]),
  stat: (p) => files[p] ? [{size: files[p].length}, 0] : [null, 1], stat_asset: () => [null, 1], remove() {}};
globalThis.DeviceRuntimeCore = {HmLogger: {getLogger: () => ({log() {}})}};
globalThis.px = (v) => SCREEN === DESIGN ? v : Math.round(v * SCREEN / DESIGN); globalThis.Page = () => {}; globalThis.WatchFace = (o) => { face = o; };
const {getGlobal} = await import(`${root}/shared/global.js`);
const reading = {isHasData: () => true, isLow: false, isHigh: false, getBGVal: () => String(globalThis.__bg ?? 112), delta: '-4', tir: '88', trend: process.env.TREND || 'FortyFiveDown', time: 1};
const data = {getPump: () => ({...(process.env.IOB && {iob: process.env.IOB}), ...(process.env.RESERVOIR && {reservoir: process.env.RESERVOIR})}), getTreatment: () => ({}), getBg: () => reading,
  getStatus: () => ({bat: 73}), getTimeAgo: () => '1 min', isBgStale: () => false};
await import(`${root}/watchface/${name}/${SQUARE ? SQUARE.entry : 'index'}.js`);
screen = process.env.AOD ? 2 : 1;
face.build();
const wd = getGlobal().watchdrip;
const later = [];
getGlobal().setTimeout = (f) => later.push(f);
getGlobal().clearTimeout = () => {};
wd.value(data);
wd.times(data);
if (screen === 1) wd.drawGraph();
// the reading follows the last point of the chart
if (process.env.TREND) reading.delta = {Flat: '0', FortyFiveUp: '+4', SingleUp: '+7', DoubleUp: '+11', FortyFiveDown: '-4', SingleDown: '-7', DoubleDown: '-12', None: '--'}[process.env.TREND || 'FortyFiveDown'];
reading.isLow = globalThis.__bg < 70; reading.isHigh = globalThis.__bg > 180;
wd.value(data);
later.splice(0).forEach((f) => f());
for (const tap of (process.env.TAP || '').split(' ').filter(Boolean)) {
  const [x, y] = tap.split(',').map((v) => px(+v));  // the widget on top gets it, if it listens for taps
  widgets.filter((w) => (w.events['event.CLICK_UP'] || w.type === 'widget.IMG_CLICK') && x >= w.props.x && x < w.props.x + w.props.w && y >= w.props.y && y < w.props.y + w.props.h)
    .pop()?.events['event.CLICK_UP']?.();
  later.splice(0).forEach((f) => f());
}
const shown = widgets.filter((w) => w.visible && w.props.show_level !== 4).map((w) => ({...w.props, data: w.props.type, type: w.type.slice(7)}));
process.stdout.write(JSON.stringify(shown), () => process.exit(0));
