// Checks how readings reach a face: the two connectors in utils/watchdrip/, and the insulin figure in face.js.
// Usage: node tools/check_data.mjs    (needs only Node.js; the watch, its clock and its files are stand-ins)
import {register} from 'node:module';
import {test, beforeEach} from 'node:test';
import assert from 'node:assert/strict';

register('data:text/javascript,' + encodeURIComponent(`
export const resolve = (spec, ctx, next) => {
    // The faces' shared code is written for where tools/build-variant.sh puts it, two folders nearer the top.
    if (spec.startsWith('../../') && ctx.parentURL.includes('/variants/common/watchface/')) spec = '../../' + spec;
    return next(spec.startsWith('.') && !/[.]m?js$/.test(spec) ? spec + '.js' : spec, ctx);
};
export const load = (url, ctx, next) => next(url, url.startsWith('file:') && url.endsWith('.js') ? {...ctx, format: 'module'} : ctx);
`), import.meta.url);

const SERVICE = 25977, MINUTE = 60000;
let now, files, screen, connected, ticks, delegate, fds;

beforeEach(() => {
    now = 1_700_000_000_000;
    files = {};
    fds = [];
    ticks = [];
    screen = 1;
    connected = true;
});

globalThis.self = globalThis;
console.log = () => {};  // the connectors say a good deal as they go
globalThis.Page = () => {};
globalThis.WatchFace = () => {};
globalThis.setInterval = (run) => ticks.push(run);
globalThis.clearInterval = () => {};
globalThis.DeviceRuntimeCore = {HmLogger: {getLogger: () => ({log() {}})}, Buffer};
globalThis.hmSetting = {getScreenType: () => screen, screen_type: {WATCHFACE: 1, AOD: 2}, getDeviceInfo: () => ({deviceName: 'test'})};
globalThis.hmSensor = {id: {TIME: 1}, createSensor: () => ({get utc() { return now; }})};
globalThis.hmUI = {createWidget: (type, props) => { delegate = props; }, widget: {}};
globalThis.hmApp = {startApp() {}};
globalThis.hmBle = {connectStatus: () => connected, createConnect() {}, disConnect() {}, send() {}};
const named = (name, options) => `${options?.appid ?? ''}:${name}`;
globalThis.hmFS = {
    O_RDONLY: 0, O_WRONLY: 1, O_RDWR: 2, O_CREAT: 4, O_TRUNC: 8, SEEK_SET: 0,
    stat: (name, options) => {
        const file = files[named(name, options)];
        return file ? [{size: file.data.length, mtime: file.mtime}, 0] : [null, 2];
    },
    stat_asset: (name) => hmFS.stat(name),
    open: (name, flags, options) => fds.push(named(name, options)) - 1,
    open_asset: (name) => fds.push(named(name)) - 1,
    read(fd, buffer, offset, length) {
        if (!files[fds[fd]]) throw new Error('no such file');
        new Uint8Array(buffer).set(files[fds[fd]].data.subarray(0, length));
    },
    write(fd, buffer) { files[fds[fd]] = {data: Buffer.from(buffer.slice(0)), mtime: now}; },
    remove(name) { delete files[named(name)]; },
    seek() {}, close() {}, mkdir() {},
    SysProGetInt64: () => 1, SysProGetChars: () => '{}', SysProSetInt64() {}, SysProSetBool() {}, SysProSetChars() {},
};

const {WatchdripV3} = await import('../utils/watchdrip/watchdripV3.js');
const {Watchdrip} = await import('../utils/watchdrip/watchdrip.js');
const {insulinOnBoard} = await import('../variants/common/watchface/common/face.js');
const {style} = await import('../variants/common/watchface/common/theme.js');

const message = (val, time, iob = '') => ({
    bg: {val, time, delta: '0', trend: 'Flat'}, status: {now, bat: 70}, pump: {iob}, graph: {start: 1, end: 2, lines: []}});

// Starts a connector as a face does, and lists what it is given to show.
function start(watchdrip) {
    const shown = [];
    globalThis.watchdrip = watchdrip;
    watchdrip.prepare();
    watchdrip.setUpdateValueWidgetCallback((data) => shown.push(`${data.getBg().val}/${data.getPump().iob}`));
    watchdrip.setUpdateTimesWidgetCallback(() => shown.push('age'));
    watchdrip.start();
    if (screen === 1) delegate.resume_call();
    return shown;
}

async function wait(ms) {
    const step = screen === 1 ? 1000 : 5000;
    for (const end = now + ms; now < end;) {
        now += step;
        ticks.at(-1)();
        await new Promise(setImmediate);
    }
}

function serviceSends(reading) {
    const put = (name, text) => { files[named(name, {appid: SERVICE})] = {data: Buffer.from(text), mtime: now}; };
    put('info.json', JSON.stringify(reading));
    put('serviceControl.status', '1');
    put('serviceStarted.status', String(reading.bg.time));
}

const values = (shown) => shown.filter((what) => what !== 'age');

test('Zepp OS 3: a changed message shows even when its reading has the same time', async () => {
    const time = now;
    serviceSends(message('112', time, '2.4'));
    const shown = start(new WatchdripV3());
    await wait(70000);
    serviceSends(message('112', time, '2.1'));
    await wait(5000);
    serviceSends(message('65', time, '2.1'));
    await wait(5000);
    assert.deepEqual(values(shown), ['112/2.4', '112/2.1', '65/2.1']);
});

test('Zepp OS 3: the same message written again draws nothing', async () => {
    const time = now;
    serviceSends(message('112', time));
    const shown = start(new WatchdripV3());
    await wait(70000);
    serviceSends(message('112', time));  // only the phone's clock has moved on
    await wait(5000);
    assert.deepEqual(values(shown), ['112/']);
    assert.ok(shown.filter((what) => what === 'age').length >= 2, 'the age still moves on');
});

for (const [name, Connector] of [['Zepp OS 3', WatchdripV3], ['before Zepp OS 3', Watchdrip]]) {
    test(`${name}: a face with no reading is told so, without the phone`, async () => {
        connected = false;
        const shown = start(new Connector());
        await wait(MINUTE);
        assert.deepEqual(values(shown), ['/']);
    });
}

// Before Zepp OS 3 the phone is asked. answer() gives its reply, or throws.
function phone(answer) {
    const watchdrip = new Watchdrip();
    watchdrip.asked = 0;
    watchdrip.initConnection = function () {
        this.messageBuilder = {disConnect() {}, request: async () => {
            watchdrip.asked++;
            return {result: answer()};
        }};
    };
    return watchdrip;
}

for (const [name, answer] of [
    ['old readings', () => JSON.stringify(message('100', 1_700_000_000_000 - 60 * MINUTE))],
    ['failed requests', () => { throw new Error('timed out'); }],
]) {
    for (const [display, type, most] of [['full screen', 1, 61], ['always-on display', 2, 21]]) {
        test(`before Zepp OS 3: ${name} are asked for with a wait on the ${display}`, async () => {
            screen = type;
            const watchdrip = phone(answer);
            start(watchdrip);
            await wait(10 * MINUTE);
            assert.ok(watchdrip.asked > 10 && watchdrip.asked <= most, `asked ${watchdrip.asked} times in 10 minutes`);
        });
    }
}

test('before Zepp OS 3: a fresh reading is not asked for again until the next is due', async () => {
    const watchdrip = phone(() => JSON.stringify(message('100', now)));
    start(watchdrip);
    await wait(5 * MINUTE);
    assert.equal(watchdrip.asked, 1);
    await wait(MINUTE);
    assert.equal(watchdrip.asked, 2);
});

test('before Zepp OS 3: a damaged reply does not replace the last good reading', async () => {
    let reply = JSON.stringify(message('100', now));
    const watchdrip = phone(() => reply);
    const shown = start(watchdrip);
    await wait(MINUTE);
    for (reply of ['{"bg":{"val":"1', '{}', undefined]) {
        await wait(6 * MINUTE);
        assert.equal(shown.filter((what) => what !== 'age').at(-1), '100/');
        assert.ok(start(new Watchdrip()).includes('100/'), 'the saved file can still be read');
        ticks.pop();
    }
});

test('before Zepp OS 3: a reply after the face has closed does no harm', async () => {
    const watchdrip = phone(() => JSON.stringify(message('100', now)));
    start(watchdrip);
    watchdrip.destroy();
    await new Promise(setImmediate);
});

test('the pump\'s insulin on board comes first, and its zero counts only if there is a pump', () => {
    const at = (time, iob, predictIOB) => insulinOnBoard({getBg: () => ({time}), getPump: () => ({iob}), getTreatment: () => ({predictIOB})});
    Object.assign(style, {iob: false, pumpIob: 0});
    assert.equal(at(now, '0', '0'), '', 'nothing yet');
    assert.equal(at(now, '0', '1.85'), '1.85u', 'no pump');
    assert.equal(at(now, '', '1.85'), '1.85u');
    assert.equal(at(now, '2.4', '1.85'), '2.4u');
    assert.equal(at(now + 60 * MINUTE, '0.0', '1.85'), '0u', 'the pump is at zero');
    assert.equal(at(now + 60 * MINUTE, '-0.3', '1.1'), '-0.3u');
    assert.equal(at(now + 60 * MINUTE, '', '1.1'), '1.1u', 'the pump sent nothing');
    assert.equal(at(now + 48 * 60 * MINUTE, '0', '1.1'), '1.1u', 'the pump has gone');
    assert.equal(at(now + 48 * 60 * MINUTE, '0', '0'), '0u');
});
