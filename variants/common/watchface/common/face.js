// The shared face behind the Chronograph, Glass and Aura designs. Each passes
// in its LAYOUT, generated from its layout.json by ../../make_art.py.
import {Watchdrip} from "../../utils/watchdrip/watchdrip";
import {WatchdripV3} from "../../utils/watchdrip/watchdripV3";
import {getGlobal} from "../../shared/global";
import {PointStyle} from "../../utils/watchdrip/graph/pointStyle";
import {createZones} from "../gtr-4/zones";
import {style, loadStyle, saveStyle, createThemeCopies, showThemeCopy} from "../gtr-4/theme";
import {Chart} from "./chart";

const IMG = "images/";
const CHART_STYLES = 3;  // filled, line only, dots
const WHITE = 0xf6fafa, GREY = 0x8ca0a4, DIM = 0x8a8a8a, WARN = 0xf06c7a, PHONE = 0x82b9fa;
const DAYS = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"];
const LONG_DAYS = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"];
const MONTHS = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST",
    "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"];

export function startFace(L) {
    let screenType;
    const themes = L.themes;
    const NORMAL = hmUI.show_level.ONLY_NORMAL, AOD = hmUI.show_level.ONAL_AOD;
    const dir = (i = style.theme) => `t${i}/`;
    const theme = () => themes[style.theme];
    const digits = (folder) => Array.from({length: 10}, (_, i) => `${IMG}${folder}/${i}.png`);
    const setSrc = (widget, src) => widget.setProperty(hmUI.prop.SRC, src);

    let watchdrip, chart, timeSensor;
    let background, values, noData, arrow, tirRings, zoneWidgets = [];
    let themeSets = [], labels = [], trend = "None", today = "";

    function image(x, y, src, show_level = NORMAL) {
        return hmUI.createWidget(hmUI.widget.IMG, {x: px(x), y: px(y), src, show_level});
    }

    // A line of system text centred on (x, y) that remembers its style, so
    // that its colour can follow the theme. colour is a number or a function.
    function label(spec, colour, show_level = NORMAL) {
        const [x, y, w, size] = spec;
        const box = {x: px(x - w / 2), y: px(y - size * 0.75), w: px(w), h: px(size * 1.5)};
        const tint = typeof colour === "function" ? colour : () => colour;
        const widget = hmUI.createWidget(hmUI.widget.TEXT, {
            ...box, text_size: px(size), color: tint(), text: "",
            align_h: hmUI.align.CENTER_H, align_v: hmUI.align.CENTER_V, show_level,
        });
        const entry = {
            text: "",
            set(text) {
                this.text = String(text);
                widget.setProperty(hmUI.prop.TEXT, this.text);
            },
            repaint() {
                widget.setProperty(hmUI.prop.MORE, {...box, color: tint(), text: this.text});
            },
        };
        labels.push(entry);
        return entry;
    }

    const themed = (type, makeProps) => themeSets.push(createThemeCopies(type, themes.length, makeProps));

    function clock(y, font, show_level) {
        const {w, colon} = L.time;
        const left = Math.round(233 - (4 * w + colon) / 2);
        const props = (folder) => ({
            hour_startX: px(left), hour_startY: px(y), hour_zero: 1, hour_space: 0, hour_array: digits(folder),
            minute_startX: px(left + 2 * w + colon), minute_startY: px(y), minute_zero: 1, minute_space: 0,
            minute_array: digits(folder), minute_follow: 0, show_level,
        });
        const colonX = left + 2 * w;
        if (show_level === NORMAL && L.time.themed) {
            themed(hmUI.widget.IMG, (i) => ({x: px(colonX), y: px(y), src: `${IMG}${dir(i)}colon.png`, show_level}));
        } else {
            image(colonX, y, `${IMG}${font()}colon.png`, show_level);
        }
        return props;
    }

    // Glucose value in three colours: in range, low, high.
    function glucose(y, folders, show_level) {
        return folders.map((folder) => {
            const widget = hmUI.createWidget(hmUI.widget.TEXT_IMG, {
                x: px(L.bg.x - 130), y: px(y), w: px(260), h_space: 0, align_h: hmUI.align.CENTER_H,
                font_array: digits(folder), dot_image: `${IMG}${folder}/dot.png`, show_level,
            });
            widget.setProperty(hmUI.prop.VISIBLE, false);
            return widget;
        });
    }

    // Steps, heart rate and temperature: figures the watch keeps up to date.
    function figure(spec, type, extra = {}) {
        const [x, y, w] = spec;
        hmUI.createWidget(hmUI.widget.TEXT_IMG, {
            x: px(x - w / 2), y: px(y - L.smallHeight / 2), w: px(w), h_space: 0, align_h: hmUI.align.CENTER_H,
            font_array: digits("small"), type, show_level: NORMAL, ...extra,
        });
    }

    function ring(spec, extra) {
        const [cx, cy, radius, start, end, width] = spec;
        return {center_x: px(cx), center_y: px(cy), radius: px(radius), start_angle: start, end_angle: end,
            line_width: width, show_level: NORMAL, ...extra};
    }

    function buildZones() {
        zoneWidgets.forEach((widget) => hmUI.deleteWidget(widget));
        zoneWidgets = createZones(L.zones, {nextTheme, nextChartStyle});
    }

    function normalView() {
        background = image(0, 0, `${IMG}${dir()}background.png`);

        if (L.watchArc) {
            themed(hmUI.widget.ARC_PROGRESS, (i) => ring(L.watchArc, {color: themes[i].accent, type: hmUI.data_type.BATTERY}));
        }
        const phoneRing = L.phoneArc &&
            hmUI.createWidget(hmUI.widget.ARC_PROGRESS, ring(L.phoneArc, {color: PHONE, level: 0}));
        tirRings = createThemeCopies(hmUI.widget.ARC_PROGRESS, themes.length,
            (i) => ring(L.tirArc, {color: themes[i].accent, level: 0}));
        themeSets.push(tirRings);
        if (L.stepRing) {
            themed(hmUI.widget.ARC_PROGRESS, (i) => ring(L.stepRing, {color: themes[i].mid, type: hmUI.data_type.STEP}));
            hmUI.createWidget(hmUI.widget.ARC_PROGRESS, ring(L.heartRing, {color: WARN, type: hmUI.data_type.HEART}));
        }

        const clockProps = clock(L.time.y, () => L.time.themed ? dir() : "white/", NORMAL);
        if (L.time.themed) themed(hmUI.widget.IMG_TIME, (i) => clockProps(`${dir(i)}time`));
        else hmUI.createWidget(hmUI.widget.IMG_TIME, clockProps("white/time"));

        const date = label(L.date, () => L.dateAccent ? theme().accent : GREY);
        const showDate = () => {
            const key = `${timeSensor.day}-${timeSensor.month}`;
            if (key === today) return;
            today = key;
            const month = MONTHS[timeSensor.month - 1];
            date.set(L.longDate
                ? `${LONG_DAYS[timeSensor.week - 1]} ${timeSensor.day} ${month}`
                : `${DAYS[timeSensor.week - 1]} ${timeSensor.day} ${month.slice(0, 3)}`);
        };
        showDate();

        const [wx, wy] = L.weather;
        hmUI.createWidget(hmUI.widget.IMG_LEVEL, {
            x: px(wx), y: px(wy), image_array: Array.from({length: 29}, (_, i) => `${IMG}weather/${i}.png`),
            image_length: 29, type: hmUI.data_type.WEATHER, show_level: NORMAL,
        });
        const degree = `${IMG}small/degree.png`;
        figure(L.temperature, hmUI.data_type.WEATHER_CURRENT, {
            negative_image: `${IMG}small/minus.png`, unit_sc: degree, unit_tc: degree, unit_en: degree,
        });

        values = glucose(L.bg.y, ["bg", "bg_low", "bg_high"], NORMAL);
        noData = label([L.bg.x, L.bg.y + L.bg.height / 2, 220, 40], WHITE);
        arrow = image(L.arrow[0] - L.arrowSize / 2, L.arrow[1] - L.arrowSize / 2, `${IMG}${dir()}arrow/None.png`);
        const delta = label(L.delta, WHITE);
        let stale = false;
        const age = label(L.age, () => stale ? WARN : L.ageAccent ? theme().accent : GREY);

        figure(L.steps, hmUI.data_type.STEP);
        figure(L.heart, hmUI.data_type.HEART);
        themed(hmUI.widget.TEXT_IMG, (i) => {
            const percent = `${IMG}${dir(i)}pct/percent.png`;
            const [x, y, w] = L.watchText;
            return {
                x: px(x - w / 2), y: px(y - L.pctHeight / 2), w: px(w), h_space: 0, align_h: hmUI.align.CENTER_H,
                font_array: digits(`${dir(i)}pct`), unit_sc: percent, unit_tc: percent, unit_en: percent,
                type: hmUI.data_type.BATTERY, show_level: NORMAL,
            };
        });
        const phone = label(L.phoneText, PHONE);
        const tir = label(L.tirText, () => L.tirAccent ? theme().accent : WHITE);
        tir.set(`${L.tirPrefix}--`);

        if (L.secondHand) {
            hmUI.createWidget(hmUI.widget.TIME_POINTER, {
                second_centerX: px(233), second_centerY: px(233), second_posX: 6, second_posY: L.secondHand,
                second_path: `${IMG}second.png`, show_level: NORMAL,
            });
        }

        return {
            values(data, shown) {
                const bg = data.getBg();
                delta.set(bg.delta);
                noData.set(shown < 0 ? "No data" : "");
                if (bg.tir !== null && bg.tir !== undefined) {
                    const percent = parseInt(bg.tir, 10) || 0;
                    tir.set(`${L.tirPrefix}${percent}%`);
                    tirRings.forEach((widget) => widget.setProperty(hmUI.prop.LEVEL, percent));
                }
                const battery = data.getStatus().bat;
                if (shown >= 0 && battery !== null && battery !== undefined) {
                    phone.set(`${parseInt(battery, 10)}%`);
                    if (phoneRing) phoneRing.setProperty(hmUI.prop.LEVEL, parseInt(battery, 10) || 0);
                }
            },
            times(data) {
                showDate();
                const text = data.getTimeAgo(data.getBg().time);
                const old = !!data.isBgStale();
                if (old !== stale) {
                    stale = old;
                    age.text = String(text);
                    age.repaint();
                } else if (text !== age.text) {
                    age.set(text);
                }
            },
        };
    }

    function aodView() {
        const clockProps = clock(L.time.y, () => "aod/", AOD);
        hmUI.createWidget(hmUI.widget.IMG_TIME, clockProps("aod/time"));
        values = glucose(L.bg.y, ["bg_aod", "bg_low", "bg_high"], AOD);
        arrow = image(L.arrow[0] - L.arrowSize / 2, L.arrow[1] - L.arrowSize / 2, `${IMG}aod/arrow/None.png`, AOD);
        const delta = label(L.delta, DIM, AOD);
        const age = label(L.age, DIM, AOD);
        return {
            values(data) {
                delta.set(data.getBg().delta);
            },
            times(data) {
                age.set(data.getTimeAgo(data.getBg().time));
            },
        };
    }

    function showArrow() {
        const folder = screenType === hmSetting.screen_type.AOD ? "aod/" : dir();
        setSrc(arrow, `${IMG}${folder}arrow/${trend}.png`);
    }

    function nextTheme() {
        style.theme = (style.theme + 1) % themes.length;
        setSrc(background, `${IMG}${dir()}background.png`);
        themeSets.forEach(showThemeCopy);
        labels.forEach((entry) => entry.repaint());
        showArrow();
        if (chart) chart.draw();
        saveStyle();
    }

    function nextChartStyle() {
        style.graph = (style.graph + 1) % CHART_STYLES;
        if (chart) chart.draw();
        saveStyle();
    }

    WatchFace({
        build() {
            themeSets = [];
            labels = [];
            zoneWidgets = [];
            today = "";
            chart = null;
            screenType = hmSetting.getScreenType();
            loadStyle(themes.length, "face_style.json");
            if (style.graph >= CHART_STYLES) style.graph = 0;
            timeSensor = hmSensor.createSensor(hmSensor.id.TIME);
            const aod = screenType === hmSetting.screen_type.AOD;
            const view = aod ? aodView() : normalView();

            let version3 = false;
            try {
                version3 = Number(hmSetting.getSystemInfo().osVersion) >= 3;
            } catch (e) {
                // Older firmware without getSystemInfo.
            }
            const global = getGlobal();
            watchdrip = global.watchdrip = version3 ? new WatchdripV3() : new Watchdrip();
            watchdrip.prepare();
            watchdrip.setUpdateValueWidgetCallback((data) => {
                if (!data) return;
                const bg = data.getBg();
                const shown = bg.isHasData() ? (bg.isLow ? 1 : bg.isHigh ? 2 : 0) : -1;
                values.forEach((widget, i) => {
                    if (i === shown) widget.setProperty(hmUI.prop.TEXT, String(bg.getBGVal()));
                    widget.setProperty(hmUI.prop.VISIBLE, i === shown);
                });
                trend = bg.trend || "None";
                showArrow();
                view.values(data, shown);
            });
            watchdrip.setUpdateTimesWidgetCallback((data) => {
                if (data) view.times(data);
            });
            watchdrip.setOnUpdateStartCallback(() => {});
            watchdrip.setOnUpdateFinishCallback(() => {});

            if (screenType === hmSetting.screen_type.WATCHFACE) {
                const lineStyles = {};
                ["inRange", "high", "low", "predict", "treatment", "lineLow", "lineHigh"].forEach((name) => {
                    lineStyles[name] = new PointStyle(1, 1, 0, "", "ffffff");
                });
                const box = L.chart;
                watchdrip.createGraph(box.x, box.y, box.w, box.h, lineStyles);
                // The chart covers the tap zones when it draws, so they are
                // made again on top of it.
                chart = watchdrip.graph = new Chart(box,
                    () => ({line: theme().line, backdrop: theme().backdrop, style: style.graph}), buildZones);
                buildZones();
            }
            watchdrip.start();
        },

        onDestroy() {
            if (watchdrip) watchdrip.destroy();
            watchdrip = null;
        },
    });
}
