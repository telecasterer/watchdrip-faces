// The colour theme and chart style, remembered across reloads and restarts.
import {readFileSync, writeFileSync} from "../../shared/fs";

const FILE = "face_style.json";

export const style = {theme: 0, graph: 0};

export function loadStyle(themeCount, chartStyles) {
    try {
        const saved = JSON.parse(readFileSync(FILE));
        if (saved.theme >= 0 && saved.theme < themeCount) style.theme = saved.theme;
        if (saved.graph >= 0 && saved.graph < chartStyles) style.graph = saved.graph;
    } catch (e) {
        // Nothing saved yet: keep the defaults.
    }
}

export function saveStyle() {
    try {
        writeFileSync(FILE, JSON.stringify(style));
    } catch (e) {
        console.log("style not saved " + e);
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
