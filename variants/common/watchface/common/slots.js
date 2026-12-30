// Tap areas whose action the wearer can choose on the watch's own edit screen,
// opened by holding a finger on the face. The watch remembers the choices.
//
// Everything here is in version 1.0 of the watchface API. The choices are our own
// numbered ones: the names of the built-in ones differ between versions.

// slots are {id, rect, start, shift}: start is the name of the choice a slot begins with, and
// shift moves its name sideways, clear of the round edge.
// choices are {name, id, title, action}; an action of null does nothing when tapped.
// Returns the chosen areas as {rect, action}, for createZones.
export function createSlots(slots, choices) {
    return slots.map((slot) => {
        const [x, y, w, h] = slot.rect;
        const start = choices.find((choice) => choice.name === slot.start);
        let chosen = start;
        try {
            const group = hmUI.createWidget(hmUI.widget.WATCHFACE_EDIT_GROUP, {
                edit_id: slot.id, x: px(x), y: px(y), w: px(w), h: px(h),
                select_image: `images/edit/${slot.id}/on.png`, un_select_image: `images/edit/${slot.id}/off.png`,
                default_type: start.id, count: choices.length,
                optional_types: choices.map(({id, name, title}) => ({
                    type: id, preview: `images/edit/${slot.id}/${name}.png`,
                    title_sc: title, title_tc: title, title_en: title,
                })),
                tips_BG: "images/edit/tip.png", tips_x: px(Math.round((w - 88) / 2) + slot.shift), tips_y: px(h - 30),
                tips_width: px(88), tips_margin: 0,
            });
            const type = Number(group.getProperty(hmUI.prop.CURRENT_TYPE));
            chosen = choices.find((choice) => choice.id === type) || start;
        } catch (e) {
            console.log("no edit screen on this watch: " + e);
        }
        // "Nothing" still takes the tap, or the outer edge beneath would switch the seconds.
        return {rect: slot.rect, action: chosen.action || {run: "nothing"}};
    });
}
