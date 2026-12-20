// A filled glucose chart drawn from rectangles. It takes the place of the
// graph object made by watchdrip.createGraph, so it offers the same calls.

const BANDS = 3;

function blend(a, b, t) {
    const mix = (shift) => {
        const x = (a >> shift) & 0xff;
        return Math.round(x + (((b >> shift) & 0xff) - x) * t) << shift;
    };
    return mix(16) | mix(8) | mix(0);
}

export class Chart {
    // box: {x, y, w, h, clip}. clip is a radius about the screen
    // centre below which the chart may not reach. look() gives the current
    // {line, backdrop, style}; onDrawn runs after each drawing.
    constructor(box, look, onDrawn) {
        this.box = box;
        this.look = look;
        this.onDrawn = onDrawn;
        this.visibility = true;
        this.widgets = [];
        this.shapes = [];  // what each widget shows
        this.next = [];    // what the drawing in progress wants to show
        this.lines = null;
        this.viewport = null;
    }

    setViewport(viewport) {
        this.viewport = viewport;
    }

    setLines(lines) {
        this.lines = lines;
    }

    clear() {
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
            this.onDrawn();
        }
        this.shapes = next;
    }

    dot(x, y, size, color) {
        this.rect(x - size / 2, y - size / 2, size, size, color, Math.floor(size / 2));
    }

    draw() {
        this.next = [];
        const {viewport, lines, box} = this;
        if (!viewport || !lines) return;
        const {line, backdrop, style} = this.look();
        const full = viewport.top;  // 18 mmol/L in the reading's own unit
        const low = full * 2 / 18;
        const limit = (name, fallback) => lines[name] && lines[name].points.length ? lines[name].points[0][1] : full * fallback / 18;
        const upper = limit("lineHigh", 10), lower = limit("lineLow", 3.9);
        const span = viewport.right - viewport.left;
        const X = (t) => box.x + (t - viewport.left) / span * box.w;
        const Y = (v) => box.y + box.h - (Math.min(high, Math.max(low, v)) - low) / (high - low) * box.h;
        let high = full;
        const colour = (v) => v > upper ? 0xf0b864 : v < lower ? 0xf06c7a : line;
        const floor = (x) => {
            const dx = Math.min(box.clip, Math.abs(x - 233));
            return Math.min(box.y + box.h, 233 + Math.sqrt(box.clip * box.clip - dx * dx));
        };

        const points = [];
        ["inRange", "high", "low"].forEach((name) => {
            if (lines[name]) lines[name].points.forEach((p) => points.push(p));
        });
        points.sort((a, b) => a[0] - b[0]);
        const shown = points.filter((p) => p[0] >= viewport.left && p[0] <= viewport.right);

        const peak = shown.reduce((top, p) => Math.max(top, p[1]), upper);
        high = Math.min(full * 16 / 18, Math.max(full * 11 / 18, peak + full * 0.6 / 18));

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
            runs.forEach((run) => {
                let k = 0;
                for (let x = X(run[0][0]); x < X(run[run.length - 1][0]); x += 6) {
                    let v;
                    [v, k] = along(run, x + 2, k);
                    const top = Y(v), height = floor(x + 2) - top;
                    for (let i = 0; i < BANDS; i++) {
                        if (height > 4) {
                            this.rect(x, top + height * i / BANDS, 5, height / BANDS + 1,
                                blend(backdrop, colour(v), 0.42 * (1 - i / BANDS)));
                        }
                    }
                }
            });
        }

        [[upper, 0x8a6c44], [lower, 0x8a4650]].forEach(([v, c]) => {
            for (let x = box.x; x < box.x + box.w - 4; x += 11) this.rect(x, Y(v), 5, 2, c);
        });

        runs.forEach((run) => {
            if (style === 2) {
                run.forEach((p) => this.dot(X(p[0]), Y(p[1]), 7, colour(p[1])));
                return;
            }
            let k = 0;
            for (let x = X(run[0][0]); x <= X(run[run.length - 1][0]); x += 3) {
                let v;
                [v, k] = along(run, x, k);
                this.dot(x, Y(v), 5, colour(v));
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
        if (shown.length) {
            const last = shown[shown.length - 1];
            this.dot(X(last[0]), Y(last[1]), 13, 0xffffff);
        }
        this.show();
    }
}
