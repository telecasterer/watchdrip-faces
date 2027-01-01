// A filled glucose chart drawn from rectangles. It takes the place of the
// graph object made by watchdrip.createGraph, so it offers the same calls.

import {getGlobal} from "../../shared/global";

// Every shape costs time when the screen wakes, so there are as few as look good.
const BANDS = 2;
const COLUMN = 10;    // spacing of the shaded columns
const DOT_STEP = 4;   // spacing of the dots that make the line
const LIGHT_STEP = 9; // spacing of the lights, on a face whose line is a string of lights
const HOUR_MS = 3600000;
// zeus works out px() of a plain number when it builds, from its own list of watches, and gets it wrong for one it does
// not know, such as the Bip Max. So fixed sizes have names, and px() of a name is worked out on the watch.
const MIDDLE = 233, TAG = {w: 64, h: 30, text: 22};
const HIGH_LINE = 0xba8e4e, LOW_LINE = 0xc45a68;  // the limits: bright enough to see, dimmer than the readings

function blend(a, b, t) {
    const mix = (shift) => {
        const x = (a >> shift) & 0xff;
        return Math.round(x + (((b >> shift) & 0xff) - x) * t) << shift;
    };
    return mix(16) | mix(8) | mix(0);
}

export class Chart {
    // box: {x, y, w, h, clip}, in the layout's own pixels; the chart is drawn in the screen's.
    // clip is a radius about the screen centre below which the chart may not reach; a rectangular face has none, and gives
    // the width of its screen if it has snow. label is where the hours label starts, if not at x. look() gives the current
    // {line, backdrop, style, msPerUnit}; onDrawn runs after the widgets are made.
    // look() may also give snow, which fills the chart and keeps the scale steady so that it suits the
    // landscape (otherwise the scale fits the limits and the readings), and plain, which
    // leaves out the hours label, the hour ticks and the white dot on the latest reading. hours
    // set to false leaves out only the label.
    constructor(box, look, onDrawn) {
        this.place(box);
        this.look = look;
        this.onDrawn = onDrawn;
        this.visibility = true;
        this.widgets = [];
        this.shapes = [];  // what each widget shows
        this.next = [];    // what the drawing in progress wants to show
        this.span = "";    // how long the chart covers, for its label
        this.tag = null;
        this.pending = null;
        this.lines = null;
        this.viewport = null;
    }

    place(box) {
        this.box = {};
        Object.keys(box).forEach((key) => {
            this.box[key] = Math.round(px(box[key]));
        });
    }

    setViewport(viewport) {
        this.viewport = viewport;
    }

    setLines(lines) {
        this.lines = lines;
    }

    // Stops a drawing that has not happened yet.
    cancel() {
        if (this.pending !== null) getGlobal().clearTimeout(this.pending);
        this.pending = null;
    }

    clear() {
        this.cancel();
        if (this.tag) hmUI.deleteWidget(this.tag);
        this.tag = null;
        this.widgets.forEach((widget) => hmUI.deleteWidget(widget));
        this.widgets = [];
        this.shapes = [];
    }

    rect(x, y, w, h, color, radius = 0) {
        this.next.push({
            x: Math.round(x), y: Math.round(y), w: Math.round(w), h: Math.max(1, Math.round(h)),
            color, radius,
        });
    }

    tagBox() {
        return {x: this.box.label || this.box.x + 2, y: this.box.y - 4, w: px(TAG.w), h: px(TAG.h)};
    }

    // Making widgets is slow. When only colours differ from what is on screen,
    // as after a theme change, the widgets there are recoloured.
    show() {
        const next = this.next, old = this.shapes;
        const same = next.length === old.length && next.every((s, i) =>
            s.x === old[i].x && s.y === old[i].y && s.w === old[i].w && s.h === old[i].h);
        if (same) {
            next.forEach((s, i) => {
                if (s.color !== old[i].color) this.widgets[i].setProperty(hmUI.prop.MORE, s);
            });
        } else {
            this.clear();
            this.widgets = next.map((s) => hmUI.createWidget(hmUI.widget.FILL_RECT,
                {...s, show_level: hmUI.show_level.ONLY_NORMAL}));
            if (!this.untagged) this.tag = hmUI.createWidget(hmUI.widget.TEXT, {
                ...this.tagBox(), text_size: px(TAG.text), color: this.tagColour, text: this.span,
                align_h: hmUI.align.LEFT, align_v: hmUI.align.CENTER_V, show_level: hmUI.show_level.ONLY_NORMAL,
            });
            this.onDrawn();
        }
        if (same && this.tag) this.tag.setProperty(hmUI.prop.MORE, {...this.tagBox(), color: this.tagColour, text: this.span});
        this.shapes = next;
    }

    dot(x, y, size, color) {
        this.rect(x - size / 2, y - size / 2, size, size, color, Math.floor(size / 2));
    }

    // The first drawing waits a moment, so that the face appears without it.
    draw() {
        const later = getGlobal().setTimeout;
        if (this.widgets.length || !later) {
            this.cancel();
            this.render();
        } else if (this.pending === null) {
            this.pending = later(() => {
                this.pending = null;
                this.render();
            }, 100);
        }
    }

    render() {
        this.next = [];
        const {viewport, lines, box} = this;
        if (!viewport || !lines) return;
        const {line, backdrop, style, msPerUnit, snow, lights, limits, plain, hours: labelled, tag} = this.look();
        this.tagColour = tag === undefined ? 0x8ca0a4 : tag;
        this.untagged = plain || labelled === false;
        const full = viewport.top;  // 18 mmol/L in the reading's own unit
        let low = full * 2 / 18;
        const limit = (name, fallback) => lines[name] && lines[name].points.length ? lines[name].points[0][1] : full * fallback / 18;
        const upper = limit("lineHigh", 10), lower = limit("lineLow", 3.9);
        const span = viewport.right - viewport.left;
        const X = (t) => box.x + (t - viewport.left) / span * box.w;
        const Y = (v) => box.y + box.h - (Math.min(high, Math.max(low, v)) - low) / (high - low) * box.h;
        let high = full;
        const colour = (v) => v > upper ? 0xf0b864 : v < lower ? 0xf06c7a : line;
        const centre = px(MIDDLE);
        const floor = (x) => {
            if (!box.clip) return box.y + box.h;
            const dx = Math.min(box.clip, Math.abs(x - centre));
            return Math.min(box.y + box.h, centre + Math.sqrt(box.clip * box.clip - dx * dx));
        };

        const points = [];
        ["inRange", "high", "low"].forEach((name) => {
            if (lines[name]) lines[name].points.forEach((p) => points.push(p));
        });
        points.sort((a, b) => a[0] - b[0]);
        const shown = points.filter((p) => p[0] >= viewport.left && p[0] <= viewport.right);

        const peak = shown.reduce((top, p) => Math.max(top, p[1]), upper);
        const margin = full * 0.6 / 18;
        if (snow === undefined) {
            // From just under the lowest of the readings and limits to just over the highest, but never
            // so close that small changes look large.
            low = Math.max(0, shown.reduce((least, p) => Math.min(least, p[1]), lower) - margin);
            high = Math.min(full * 22 / 18, Math.max(peak + margin, low + full * 6 / 18));
        } else {
            high = Math.min(full * 16 / 18, Math.max(full * 11 / 18, peak + margin));
        }

        // A break in the readings much longer than usual is left empty.
        const gaps = shown.slice(1).map((p, i) => p[0] - shown[i][0]).sort((a, b) => a - b);
        const usual = gaps.length ? gaps[Math.floor(gaps.length / 2)] : 0;
        const runs = [];
        shown.forEach((p, i) => {
            if (i === 0 || p[0] - shown[i - 1][0] > usual * 2.5) runs.push([]);
            runs[runs.length - 1].push(p);
        });

        const along = (run, x, k) => {
            while (k < run.length - 2 && X(run[k + 1][0]) < x) k++;
            const a = run[k], b = run[Math.min(k + 1, run.length - 1)];
            const ax = X(a[0]), bx = X(b[0]);
            const t = bx > ax ? Math.min(1, Math.max(0, (x - ax) / (bx - ax))) : 0;
            return [a[1] + (b[1] - a[1]) * t, k];
        };

        if (style === 0) {
            // Snow carries on to both edges of the screen and across breaks in the readings, so that it
            // never ends in a cliff. The lights along it show only real readings.
            const snowy = snow !== undefined;
            (snowy && shown.length ? [shown] : runs).forEach((run) => {
                let k = 0;
                const from = snowy ? 0 : X(run[0][0]), to = snowy ? this.box.screen || 2 * centre : X(run[run.length - 1][0]);
                for (let x = from; x < to; x += COLUMN) {
                    let v;
                    [v, k] = along(run, x + 4, k);
                    const top = Y(v), height = (snowy ? box.y + box.h : floor(x + 4)) - top;
                    if (snowy) {
                        // Snow: one solid column under the line, with no gaps.
                        if (height > 2) this.rect(x, top, COLUMN + 1, height, snow);
                        continue;
                    }
                    for (let i = 0; i < BANDS; i++) {
                        if (height > 4) {
                            this.rect(x, top + height * i / BANDS, COLUMN - 1, height / BANDS + 1,
                                blend(backdrop, colour(v), 0.38 * (1 - i / BANDS)));
                        }
                    }
                }
            });
        }

        // each limit and its height on the screen, in the layout's pixels
        this.limits = [[upper, Y(upper) * MIDDLE / centre], [lower, Y(lower) * MIDDLE / centre]];
        if (limits !== false) {
            this.rect(box.x, Y(upper), box.w, 1, HIGH_LINE);
            this.rect(box.x, Y(lower), box.w, 1, LOW_LINE);
        }

        // A tick for each hour back from the latest reading, and the total.
        this.span = "";
        const hour = msPerUnit > 0 ? HOUR_MS / msPerUnit : 0;
        if (hour && shown.length > 1 && !plain) {
            const first = shown[0][0], last = shown[shown.length - 1][0];
            const hours = (last - first) / hour;
            if (hours >= 0.75 && hours <= 48) {
                this.span = `${Math.round(hours)} h`;
                const every = hours > 8 ? 3 : 1;
                for (let h = every; last - h * hour >= viewport.left; h += every) {
                    const x = X(last - h * hour);
                    this.rect(x, floor(x) - 9, 2, 9, 0x7c9094);
                }
            }
        }

        runs.forEach((run) => {
            if (style === 2) {
                run.forEach((p) => this.dot(X(p[0]), Y(p[1]), plain ? 6 : 7, colour(p[1])));
                return;
            }
            let k = 0;
            const step = lights ? LIGHT_STEP : DOT_STEP;
            for (let x = X(run[0][0]); x <= X(run[run.length - 1][0]); x += step) {
                let v;
                [v, k] = along(run, x, k);
                this.dot(x, Y(v), lights ? 8 : 6, colour(v));
            }
        });

        if (lines.predict) {
            lines.predict.points.forEach((p) => {
                if (p[0] <= viewport.right) this.dot(X(p[0]), Y(p[1]), 4, 0x8a9a9e);
            });
        }
        if (lines.treatment) {
            lines.treatment.points.forEach((p) => {
                if (p[0] >= viewport.left && p[0] <= viewport.right) this.dot(X(p[0]), Y(p[1]), 10, 0xffffff);
            });
        }
        if (shown.length && !plain) {
            const last = shown[shown.length - 1];
            this.dot(X(last[0]), Y(last[1]), 13, 0xffffff);
        }
        this.show();
    }
}
