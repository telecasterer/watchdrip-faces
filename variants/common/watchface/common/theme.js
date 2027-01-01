// The colour theme, the chart style, whether the seconds dot is on, when the
// radar sweep ends, whether there has ever been insulin on board or a reservoir level, when the
// pump last had insulin on board, and the figure
// chosen on a face with a choice of them, remembered across reloads and restarts.
import {readFileSync, writeFileSync} from "../../shared/fs";

const FILE = "face_style.json";

const FIGURES = ["tir", "iob", "reservoir"];

export const style = {theme: 0, graph: 0, iob: false, pumpIob: 0, reservoir: false, figure: "tir", seconds: true, sweepUntil: 0};

export function loadStyle(themeCount, chartStyles) {
    style.iob = false;
    style.pumpIob = 0;
    style.reservoir = false;
    style.figure = "tir";
    style.seconds = true;
    style.sweepUntil = 0;
    try {
        const saved = JSON.parse(readFileSync(FILE));
        if (saved.theme >= 0 && saved.theme < themeCount) style.theme = saved.theme;
        if (saved.graph >= 0 && saved.graph < chartStyles) style.graph = saved.graph;
        style.iob = saved.iob === true;
        style.pumpIob = Number(saved.pumpIob) || 0;
        style.reservoir = saved.reservoir === true;
        if (FIGURES.includes(saved.figure)) style.figure = saved.figure;
        style.seconds = saved.seconds !== false;
        style.sweepUntil = Number(saved.sweepUntil) || 0;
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
