// Ice TIR: a one-line time above a large glucose chart, after the layout of
// nimrod100's WD-Garmin-TIR face. Artwork is made by ../../make_art.py.
import {Watchdrip} from "../../utils/watchdrip/watchdrip";
import {WatchdripV3} from "../../utils/watchdrip/watchdripV3";
import {getGlobal} from "../../shared/global";
import {PointStyle} from "../../utils/watchdrip/graph/pointStyle";
import {createZones} from "../gtr-4/zones";
import {GRAPH_STYLES, style, loadStyle, saveStyle, applyGraphStyle, createThemeCopies, showThemeCopy} from "../gtr-4/theme";
import {ZONES} from "./zones";

const screenType = hmSetting.getScreenType();
const IMG = "images/";
const WHITE = 0xffffff, DIM = 0x8a8a8a;
// Text colour of each theme, in the order of THEMES in ../../make_art.py.
const THEMES = [0x9fe0d4, 0xbcd9f5, 0xeef0f2, 0xc9dcb8, 0xf2c4bc, 0xf0c890];
const GAUGE_STEPS = 24, RING_STEPS = 18;
// Chart range in mmol/L, as fractions of the 18 mmol/L the graph code uses.
const CHART_LOW = 2 / 18, CHART_HIGH = 16 / 18;
const CHART = {x: 125, y: 200, w: 216, h: 188};
const BACKDROP = {x: 122, y: 214, w: 222, h: 160, radius: 16};

const themeDir = (i = style.theme) => `t${i}/`;
const digits = (folder) => Array.from({length: 10}, (_, i) => `${IMG}${folder}/${i}.png`);
const show = (widget, visible) => widget.setProperty(hmUI.prop.VISIBLE, visible);
const setText = (widget, text) => widget.setProperty(hmUI.prop.TEXT, String(text));
const setSrc = (widget, src) => widget.setProperty(hmUI.prop.SRC, src);
const level = (percent) => {
    const value = parseInt(percent, 10);
    return isNaN(value) ? 0 : Math.round(Math.min(100, Math.max(0, value)) / 100 * GAUGE_STEPS);
};

let watchdrip, globalNS;
let values, noData, deltaText, ageText, arrow, background, tirRing, tirText, phoneGauge, phoneText;
let tirLevel = 0, themeSets = [];
let graphBackgrounds = [], graphLineStyles = null;

function text(x, y, w, h, size, color, show_level = hmUI.show_level.ONLY_NORMAL) {
    return hmUI.createWidget(hmUI.widget.TEXT, {
        x: px(x), y: px(y), w: px(w), h: px(h), color, text_size: px(size), text: "",
        align_h: hmUI.align.CENTER_H, align_v: hmUI.align.CENTER_V, show_level,
    });
}

function image(x, y, src, show_level = hmUI.show_level.ONLY_NORMAL) {
    return hmUI.createWidget(hmUI.widget.IMG, {x: px(x), y: px(y), src, show_level});
}

// Glucose value in three colours: in range, low, high.
function glucose(y, folders, show_level) {
    return folders.map((folder) => {
        const widget = hmUI.createWidget(hmUI.widget.TEXT_IMG, {
            x: px(128), y: px(y), w: px(210), h_space: 1, align_h: hmUI.align.CENTER_H,
            font_array: digits(folder), dot_image: `${IMG}${folder}/dot.png`, show_level,
        });
        show(widget, false);
        return widget;
    });
}

const clockProps = (y, hourFolder, minuteFolder, show_level) => ({
    hour_startX: px(121), hour_startY: px(y), hour_zero: 1, hour_space: 0, hour_array: digits(hourFolder),
    minute_startX: px(245), minute_startY: px(y), minute_zero: 1, minute_space: 0,
    minute_array: digits(minuteFolder), minute_follow: 0, show_level,
});

const colon = (y, show_level) => image(223, y + 2, `${IMG}colon/colon.png`, show_level);

function themed(type, makeProps) {
    themeSets.push(createThemeCopies(type, THEMES.length, makeProps));
}

function normalView() {
    themeSets = [];
    tirLevel = 0;
    background = image(0, 0, `${IMG}${themeDir()}background.png`);

    graphBackgrounds = GRAPH_STYLES.map((graphStyle, i) => {
        if (graphStyle.bg === null) return null;
        const widget = hmUI.createWidget(hmUI.widget.FILL_RECT,
            {...BACKDROP, color: graphStyle.bg, show_level: hmUI.show_level.ONLY_NORMAL});
        show(widget, i === style.graph);
        return widget;
    });

    // Watch battery: gauge along the top with its figure.
    themed(hmUI.widget.IMG_LEVEL, (i) => ({
        x: px(50), y: px(0), image_length: GAUGE_STEPS + 1,
        image_array: Array.from({length: GAUGE_STEPS + 1}, (_, n) => `${IMG}${themeDir(i)}watch/${n}.png`),
        type: hmUI.data_type.BATTERY, show_level: hmUI.show_level.ONLY_NORMAL,
    }));
    themed(hmUI.widget.TEXT_IMG, (i) => {
        const percent = `${IMG}${themeDir(i)}pct/percent.png`;
        return {
            x: px(163), y: px(28), w: px(140), h_space: 0, align_h: hmUI.align.CENTER_H,
            font_array: digits(`${themeDir(i)}pct`), unit_sc: percent, unit_tc: percent, unit_en: percent,
            type: hmUI.data_type.BATTERY, show_level: hmUI.show_level.ONLY_NORMAL,
        };
    });

    phoneGauge = image(50, 371, `${IMG}phone/0.png`);
    phoneText = text(183, 418, 100, 30, 24, 0x6ea5e6);

    colon(60, hmUI.show_level.ONLY_NORMAL);
    themed(hmUI.widget.IMG_TIME, (i) => clockProps(60, "hour", `${themeDir(i)}minute`, hmUI.show_level.ONLY_NORMAL));

    values = glucose(132, ["bg", "bg_low", "bg_high"], hmUI.show_level.ONLY_NORMAL);
    noData = text(128, 134, 210, 50, 40, WHITE);

    deltaText = text(30, 94, 100, 36, 34, WHITE);
    ageText = text(20, 130, 108, 36, 32, WHITE);
    arrow = image(372, 106, "watchdrip/arrows/None.png");

    // Left dial: time in range.
    tirRing = image(6, 177, `${IMG}${themeDir()}tir/0.png`);
    tirText = text(12, 205, 100, 40, 34, THEMES[style.theme]);
    setText(tirText, "--");

    // Right dial: date, with a marker going round it each minute.
    themed(hmUI.widget.IMG_DATE, (i) => {
        const font = digits(`${themeDir(i)}small`);
        return {
            day_startX: px(382), day_startY: px(202), day_zero: 1, day_space: 0,
            day_en_array: font, day_sc_array: font, day_tc_array: font,
            month_startX: px(382), month_startY: px(235), month_zero: 1, month_space: 0,
            month_en_array: font, month_sc_array: font, month_tc_array: font,
            show_level: hmUI.show_level.ONLY_NORMAL,
        };
    });
    hmUI.createWidget(hmUI.widget.TIME_POINTER, {
        second_centerX: px(404), second_centerY: px(233), second_posX: 6, second_posY: 53,
        second_path: `${IMG}second.png`, show_level: hmUI.show_level.ONLY_NORMAL,
    });

    [[hmUI.data_type.STEP, 17], [hmUI.data_type.HEART, 339]].forEach(([type, x]) => {
        themed(hmUI.widget.TEXT_IMG, (i) => ({
            x: px(x), y: px(306), w: px(110), h_space: 0, align_h: hmUI.align.CENTER_H,
            font_array: digits(`${themeDir(i)}small`), type, show_level: hmUI.show_level.ONLY_NORMAL,
        }));
    });

    createZones(ZONES, {nextGraphStyle, nextTheme});
}

function aodView() {
    colon(120, hmUI.show_level.ONAL_AOD);
    hmUI.createWidget(hmUI.widget.IMG_TIME,
        clockProps(120, "hour_aod", `${themeDir()}minute_aod`, hmUI.show_level.ONAL_AOD));
    values = glucose(200, ["bg_aod", "bg_low", "bg_high"], hmUI.show_level.ONAL_AOD);
    deltaText = text(90, 270, 140, 44, 36, DIM, hmUI.show_level.ONAL_AOD);
    ageText = text(236, 270, 140, 44, 36, DIM, hmUI.show_level.ONAL_AOD);
    arrow = image(205, 330, "watchdrip/arrowsAOD/None.png", hmUI.show_level.ONAL_AOD);
}

// The ring and its figure in the chosen colour.
function showTir() {
    setSrc(tirRing, `${IMG}${themeDir()}tir/${tirLevel}.png`);
    tirText.setProperty(hmUI.prop.MORE,
        {x: px(12), y: px(205), w: px(100), h: px(40), color: THEMES[style.theme]});
}

function nextTheme() {
    style.theme = (style.theme + 1) % THEMES.length;
    setSrc(background, `${IMG}${themeDir()}background.png`);
    themeSets.forEach(showThemeCopy);
    showTir();
    saveStyle();
}

function nextGraphStyle() {
    style.graph = (style.graph + 1) % GRAPH_STYLES.length;
    applyGraphStyle(graphBackgrounds, graphLineStyles);
    if (watchdrip && watchdrip.graph) {
        watchdrip.lastGraphDraw = null;
        watchdrip.drawGraph();
    }
    saveStyle();
}

function updateValues(data) {
    if (!data) return;
    const bg = data.getBg();
    const aod = screenType === hmSetting.screen_type.AOD;
    const shown = bg.isHasData() ? (bg.isLow ? 1 : bg.isHigh ? 2 : 0) : -1;
    values.forEach((widget, i) => {
        if (i === shown) setText(widget, bg.getBGVal());
        show(widget, i === shown);
    });
    setText(deltaText, bg.delta);
    setSrc(arrow, aod ? bg.getArrowAODResource() : bg.getArrowResource());
    if (aod) return;

    setText(noData, shown < 0 ? "No data" : "");
    if (bg.tir !== null && bg.tir !== undefined) {
        tirLevel = Math.round(level(bg.tir) * RING_STEPS / GAUGE_STEPS);
        showTir();
        setText(tirText, `${parseInt(bg.tir, 10)}%`);
    }
    const phone = data.getStatus().bat;
    if (shown >= 0 && phone !== null && phone !== undefined) {
        setSrc(phoneGauge, `${IMG}phone/${level(phone)}.png`);
        setText(phoneText, `${phone}%`);
    }
}

function updateTimes(data) {
    if (!data) return;
    setText(ageText, data.getTimeAgo(data.getBg().time));
    // A stale reading keeps its value but shows its age in the warning colour.
    ageText.setProperty(hmUI.prop.MORE, {
        x: ageText.getProperty(hmUI.prop.X), y: ageText.getProperty(hmUI.prop.Y),
        w: ageText.getProperty(hmUI.prop.W), h: ageText.getProperty(hmUI.prop.H),
        color: data.isBgStale() ? 0xe07078 : screenType === hmSetting.screen_type.AOD ? DIM : WHITE,
    });
}

// Keep out-of-range readings on the chart's edge and not off it.
function fitChart(graph) {
    const setViewport = graph.setViewport.bind(graph);
    const setLines = graph.setLines.bind(graph);
    let full = 18;
    graph.setViewport = (viewport) => {
        full = viewport.top;
        viewport.bottom = full * CHART_LOW;
        viewport.top = full * CHART_HIGH;
        setViewport(viewport);
    };
    graph.setLines = (lines) => {
        // Half a dot in from the edge, or the graph code leaves the dot out.
        const margin = full * (CHART_HIGH - CHART_LOW) * 4 / CHART.h;
        const clamp = (v) => Math.min(full * CHART_HIGH - margin, Math.max(full * CHART_LOW + margin, v));
        Object.keys(lines).forEach((name) => {
            lines[name].points = lines[name].points.map((p) => [p[0], clamp(p[1])]);
        });
        setLines(lines);
    };
}

WatchFace({
    build() {
        globalNS = getGlobal();
        loadStyle(THEMES.length, "ice_style.json");
        const aod = screenType === hmSetting.screen_type.AOD;
        if (aod) aodView(); else normalView();

        let version3 = false;
        try {
            version3 = Number(hmSetting.getSystemInfo().osVersion) >= 3;
        } catch (e) {
            // Older firmware without getSystemInfo.
        }
        watchdrip = globalNS.watchdrip = version3 ? new WatchdripV3() : new Watchdrip();
        watchdrip.prepare();
        watchdrip.setUpdateValueWidgetCallback(updateValues);
        watchdrip.setUpdateTimesWidgetCallback(updateTimes);
        watchdrip.setOnUpdateStartCallback(() => {});
        watchdrip.setOnUpdateFinishCallback(() => {});

        if (screenType === hmSetting.screen_type.WATCHFACE) {
            graphLineStyles = {};
            [["high", "d6a862"], ["low", "c4606a"], ["inRange", "6fa8c4"], ["predict", ""]].forEach(([name, color]) => {
                graphLineStyles[name] = new PointStyle(7, 7, 7, "", color);
            });
            graphLineStyles.lineLow = new PointStyle("", 2);
            graphLineStyles.lineHigh = new PointStyle("", 2);
            graphLineStyles.treatment = new PointStyle(12, 12);
            applyGraphStyle(graphBackgrounds, graphLineStyles);
            watchdrip.createGraph(CHART.x, CHART.y, CHART.w, CHART.h, graphLineStyles);
            fitChart(watchdrip.graph);
        }
        watchdrip.start();
    },

    onDestroy() {
        if (watchdrip) watchdrip.destroy();
        watchdrip = null;
    },
});
