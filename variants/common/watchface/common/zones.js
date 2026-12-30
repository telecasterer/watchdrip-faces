// Makes the tap zones listed in a face's layout. The tap actions follow those of
// Joselekis's "Jlx Colors BG" face; the code is our own.
//
// rect is [x, y, w, h]. action is one of:
//   {type: 'NAME'}    system app for hmUI.data_type.NAME (IMG_CLICK)
//   {screen: 'Name'}  native system screen
//   {run: 'name'}     a function supplied by the face

// Returns the widgets made, for a face that has to make them again.
export function createZones(zones, functions) {
    return zones.map(({rect, action}) => {
        const [x, y, w, h] = rect;
        const box = {x: px(x), y: px(y), w: px(w), h: px(h), show_level: hmUI.show_level.ONLY_NORMAL};
        if (action.type) {
            return hmUI.createWidget(hmUI.widget.IMG_CLICK, {...box, type: hmUI.data_type[action.type]});
        }
        const widget = hmUI.createWidget(hmUI.widget.IMG, box);
        widget.addEventListener(hmUI.event.CLICK_UP, () => {
            if (action.screen) {
                try {
                    hmApp.startApp({url: action.screen, native: true});
                } catch (e) {
                    console.log("this watch cannot open " + action.screen);  // no compass, for one
                }
            } else {
                functions[action.run]();
            }
        });
        return widget;
    });
}
