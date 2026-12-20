// Accent themes and graph styles, remembered across face reloads and restarts.
import {readFileSync, writeFileSync} from "../../shared/fs";
import {Colors} from "../../utils/config/constants";

let file = "face_style_muted.json";

// The first theme is the original look. The others use tinted copies of the
// bitmap digits, made by tools/make_theme_images.py.
export const THEMES = [
    {dir: "images/", text: Colors.defaultTransparent},
    {dir: "images/theme/blue/", text: 0x8fb4d6},
    {dir: "images/theme/orange/", text: 0xd8a878},
    {dir: "images/theme/yellow/", text: 0xd2c384},
    {dir: "images/theme/green/", text: 0x93bf9f},
];

// bg: graph background, or null for none. low/high: limit line colours as hex
// text.
export const GRAPH_STYLES = [
    {bg: null, low: "c4606a", high: "d6a862"},
    {bg: 0x1c1c1e, low: "c4606a", high: "d6a862"},
    {bg: 0x0a1f3a, low: "d08a8a", high: "d2c384"},
    {bg: 0x102a18, low: "c4606a", high: "e0ddd6"},
];

export const style = {theme: 0, graph: 0};

// themeCount: how many colour themes the face has.
export function loadStyle(themeCount = THEMES.length, fileName = file) {
    file = fileName;
    try {
        const saved = JSON.parse(readFileSync(file));
        if (saved.theme >= 0 && saved.theme < themeCount) style.theme = saved.theme;
        if (GRAPH_STYLES[saved.graph]) style.graph = saved.graph;
    } catch (e) {
        // Nothing saved yet: keep the defaults.
    }
}

export function saveStyle() {
    try {
        writeFileSync(file, JSON.stringify(style));
    } catch (e) {
        console.log("style not saved " + e);
    }
}

// Show the chosen graph background and set the limit line colours, which take
// effect at the next draw.
export function applyGraphStyle(backgrounds, lineStyles) {
    const chosen = GRAPH_STYLES[style.graph];
    backgrounds.forEach((widget, i) => {
        if (widget) widget.setProperty(hmUI.prop.VISIBLE, i === style.graph);
    });
    if (lineStyles && lineStyles.lineLow) {
        lineStyles.lineLow.color = chosen.low;
        lineStyles.lineHigh.color = chosen.high;
    }
}

// One widget per colour theme with only the chosen one showing, for artwork
// that cannot be swapped once a widget exists. makeProps(i) gives theme i.
export function createThemeCopies(type, count, makeProps) {
    return Array.from({length: count}, (_, i) => {
        const widget = hmUI.createWidget(type, makeProps(i));
        widget.setProperty(hmUI.prop.VISIBLE, i === style.theme);
        return widget;
    });
}

export function showThemeCopy(copies) {
    copies.forEach((widget, i) => widget.setProperty(hmUI.prop.VISIBLE, i === style.theme));
}
