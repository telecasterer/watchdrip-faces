// A ring for time in range that follows the edge of a rectangular screen, clockwise from the middle of the top.
// The watch has no such widget, so it is five bars and four corner arcs, each filled as far as the level reaches.
import {createThemeCopies} from "./theme";

// border is {inset, width, corner}: how far the middle of the line is from the edge, its width, and the
// radius of the screen's corners. size is the screen's [width, height]. colours has one for each theme.
// Returns level(percent), repaint() for the bars, and the sets of theme copies for the arcs.
export function createBorder({inset, width, corner}, size, colours, chosen) {
    const show_level = hmUI.show_level.ONLY_NORMAL;
    const [w, h] = size, radius = corner - inset, half = width / 2;
    const across = w / 2 - corner, down = h - 2 * corner, turn = Math.PI * radius / 2;
    // bar(a, b) is a bar filled from a to b pixels along it: [x, y, w, h]. lap is how far a bar runs on under the
    // arcs beside it, whose ends are round and would leave notches. There is none at the middle of the top.
    const lap = half + 1;
    const parts = [
        {length: across, before: 0, after: lap, bar: (a, b) => [w / 2 + a, inset - half, b - a, width]},
        {length: turn, centre: [w - corner, corner], from: 0},
        {length: down, before: lap, after: lap, bar: (a, b) => [w - inset - half, corner + a, width, b - a]},
        {length: turn, centre: [w - corner, h - corner], from: 90},
        {length: 2 * across, before: lap, after: lap, bar: (a, b) => [w - corner - b, h - inset - half, b - a, width]},
        {length: turn, centre: [corner, h - corner], from: 180},
        {length: down, before: lap, after: lap, bar: (a, b) => [inset - half, h - corner - b, width, b - a]},
        {length: turn, centre: [corner, corner], from: 270},
        {length: across, before: lap, after: 0, bar: (a, b) => [corner + a, inset - half, b - a, width]},
    ];
    const box = ([x, y, wide, high]) => ({x: px(x), y: px(y), w: px(wide), h: px(high)});
    parts.forEach((part) => {
        if (part.bar) {
            part.filled = 0;
            part.widget = hmUI.createWidget(hmUI.widget.FILL_RECT, {...box(part.bar(0, 1)), color: colours[chosen()], show_level});
            part.widget.setProperty(hmUI.prop.VISIBLE, false);
        } else {
            part.copies = createThemeCopies(hmUI.widget.ARC_PROGRESS, colours.length, (i) => ({
                center_x: px(part.centre[0]), center_y: px(part.centre[1]), radius: px(radius),
                start_angle: part.from, end_angle: part.from + 90, line_width: px(width), color: colours[i], level: 0, show_level,
            }));
        }
    });
    const total = parts.reduce((sum, {length}) => sum + length, 0);

    function paint(part) {
        if (part.filled) part.widget.setProperty(hmUI.prop.MORE, {...box(part.bar(-part.before, part.filled + (part.filled >= Math.round(part.length) ? part.after : 0))), color: colours[chosen()]});
        part.widget.setProperty(hmUI.prop.VISIBLE, part.filled > 0);
    }

    return {
        arcs: parts.filter((part) => part.copies).map((part) => part.copies),
        level(percent) {
            let left = total * Math.min(100, Math.max(0, percent)) / 100;
            parts.forEach((part) => {
                const filled = Math.min(part.length, left);
                left -= filled;
                if (part.bar) {
                    part.filled = Math.round(filled);
                    paint(part);
                } else {
                    part.copies.forEach((widget) => widget.setProperty(hmUI.prop.LEVEL, Math.round(filled / part.length * 100)));
                }
            });
        },
        repaint() {
            parts.forEach((part) => part.bar && paint(part));
        },
    };
}
