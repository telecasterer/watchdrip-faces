// A radar beam that points to the seconds. It is hidden until switched on, and goes
// off by itself after two minutes by the clock, so that it cannot be left running.
// The time it ends is saved, so it carries on after the screen has been off or on
// the always-on display.
import {getGlobal} from "../../shared/global";
import {style, saveStyle} from "./theme";

const LASTS_MS = 120000;

// beam is {w, h, x, y}: the picture's size, and the point in it that sits on the
// centre of the screen. src() is the current picture. onSecond(n) hears each second the beam
// shows, and null when it goes off.
export function createSweep(beam, src, timeSensor, onSecond) {
    let ticking = null;
    const props = () => ({
        x: 0, y: 0, w: px(466), h: px(466), pos_x: px(233 - beam.x), pos_y: px(233 - beam.y),
        center_x: px(233), center_y: px(233), angle: (Number(timeSensor.second) || 0) * 6, src: src(),
    });
    const widget = hmUI.createWidget(hmUI.widget.IMG, {...props(), show_level: hmUI.show_level.ONLY_NORMAL});
    widget.setProperty(hmUI.prop.VISIBLE, false);

    // An end further off than the sweep ever lasts means that the clock was changed.
    function isOn() {
        const left = style.sweepUntil - timeSensor.utc;
        return left > 0 && left <= LASTS_MS;
    }

    // Stops the ticking only: for when nobody can see it, or the face is closing.
    function pause() {
        if (ticking !== null) getGlobal().clearInterval(ticking);
        ticking = null;
    }

    function tick() {
        if (isOn()) {
            widget.setProperty(hmUI.prop.MORE, props());
            onSecond(Number(timeSensor.second) || 0);
        } else {
            pause();
            widget.setProperty(hmUI.prop.VISIBLE, false);
            onSecond(null);
        }
    }

    // Shows what the time says: the beam while there is some left, else nothing.
    function resume() {
        pause();
        const on = isOn();
        if (on) {
            widget.setProperty(hmUI.prop.MORE, props());
            if (getGlobal().setInterval) ticking = getGlobal().setInterval(tick, 1000);
        }
        widget.setProperty(hmUI.prop.VISIBLE, on);
        onSecond(on ? Number(timeSensor.second) || 0 : null);
    }

    return {
        pause,
        resume,
        toggle() {
            style.sweepUntil = isOn() ? 0 : timeSensor.utc + LASTS_MS;
            saveStyle();
            resume();
        },
        repaint() {
            if (isOn()) widget.setProperty(hmUI.prop.MORE, props());
        },
    };
}
