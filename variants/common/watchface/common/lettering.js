// Text drawn with pictures of letters, for a font the watch does not have.
//
// fonts[name] is {folder, height, middle, widths}: the letters' pictures are all the
// same size with the letter at the left, inside a margin of pad for any glow, and
// widths says how far each one reaches.
// All the widgets are made at the start: any made later would cover the tap zones.

// use is [font name, most characters]. spec is [x, y, width, size, align]: y is the middle of a figure, and x the centre
// or the left or right end, as align says. fallback() makes a line of ordinary
// text, used if there is ever a character without a picture.
export function createLettering(fonts, [fontName, most], spec, show_level, fallback) {
    const [x, , , , align] = spec;
    let y = spec[1], font = fonts[fontName], plain = null;
    const cells = Array.from({length: most}, () => {
        const cell = hmUI.createWidget(hmUI.widget.IMG, {
            x: px(0), y: px(0), w: px(font.width), h: px(font.height), src: `images/${font.folder}/48.png`, show_level,
        });
        cell.setProperty(hmUI.prop.VISIBLE, false);
        return cell;
    });

    function draw(text) {
        const letters = Array.from(text);
        const drawable = letters.length <= most && letters.every((c) => c in font.widths);
        if (!drawable && !plain) plain = fallback();
        if (plain) plain.set(drawable ? "" : text);
        const shown = drawable ? letters : [];
        const total = shown.reduce((sum, c) => sum + font.widths[c], 0);
        let at = align === "left" ? x : align === "right" ? x - total : x - total / 2;
        shown.forEach((c, i) => {
            cells[i].setProperty(hmUI.prop.MORE, {
                x: px(Math.round(at - font.pad)), y: px(Math.round(y - font.middle)), w: px(font.width), h: px(font.height),
                src: `images/${font.folder}/${c.charCodeAt(0)}.png`,
            });
            cells[i].setProperty(hmUI.prop.VISIBLE, true);
            at += font.widths[c];
        });
        cells.slice(shown.length).forEach((cell) => cell.setProperty(hmUI.prop.VISIBLE, false));
    }

    return {
        text: "",
        set(text) {
            const next = String(text ?? "");
            if (next === this.text) return;
            this.text = next;
            draw(next);
        },
        repaint() {
            draw(this.text);
        },
        font(name) {
            font = fonts[name];
        },
        move(to) {
            if (to === y) return;
            y = to;
            draw(this.text);
        },
    };
}
