// The hands of a clock dial and the needles of a battery gauge, for a face that has them.
// Both widgets are in version 1.0 of the watchface API. In a layout, a hand is [x, y]: the
// point in its picture that it turns about. The pictures point straight up.

const HANDS = "images/hands/";

// The system turns these itself, with one picture for each hand as Zepp advises.
export function createHands(analog, aod) {
    const [x, y] = analog.centre.map((v) => px(v));
    const show_level = aod ? hmUI.show_level.ONAL_AOD : hmUI.show_level.ONLY_NORMAL;
    const hour = aod ? analog.aodHour : analog.hour, minute = aod ? analog.aodMinute : analog.minute;
    if (aod) {
        const [left, top] = analog.aodDial;
        hmUI.createWidget(hmUI.widget.IMG, {x: px(left), y: px(top), src: "images/aod/clock.png", show_level});
    }
    return hmUI.createWidget(hmUI.widget.TIME_POINTER, {
        hour_centerX: x, hour_centerY: y, hour_posX: px(hour[0]), hour_posY: px(hour[1]),
        hour_path: `${HANDS}${aod ? "aodHour" : "hour"}.png`,
        minute_centerX: x, minute_centerY: y, minute_posX: px(minute[0]), minute_posY: px(minute[1]),
        minute_path: `${HANDS}${aod ? "aodMinute" : "minute"}.png`,
        show_level,
    });
}

// Two needles on one pivot. The watch's battery level moves its own; phone(level) moves the
// other, which is hidden until there is a level to show.
export function createGauge({centre, swing, watch, phone}, size) {
    const [x, y] = centre;
    const show_level = hmUI.show_level.ONLY_NORMAL;
    const phoneProps = (level) => ({
        x: 0, y: 0, w: px(size[0]), h: px(size[1]), pos_x: px(x - phone[0]), pos_y: px(y - phone[1]), center_x: px(x), center_y: px(y),
        angle: (Math.min(100, Math.max(0, level)) / 50 - 1) * swing, src: `${HANDS}phone.png`,
    });
    const needle = hmUI.createWidget(hmUI.widget.IMG, {...phoneProps(0), show_level});
    needle.setProperty(hmUI.prop.VISIBLE, false);
    hmUI.createWidget(hmUI.widget.IMG_POINTER, {
        src: `${HANDS}watch.png`, center_x: px(x), center_y: px(y), x: px(watch[0]), y: px(watch[1]),
        start_angle: -swing, end_angle: swing, type: hmUI.data_type.BATTERY, show_level,
    });
    return {
        phone(level) {
            needle.setProperty(hmUI.prop.MORE, phoneProps(level));
            needle.setProperty(hmUI.prop.VISIBLE, true);
        },
    };
}
