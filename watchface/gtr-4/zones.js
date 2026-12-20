// All tap zones for the 466x466 face, in one place. Tap actions follow the
// interactivity of Joselekis's "Jlx Colors BG" face; the code is our own.
//
// rect is [x, y, w, h]. action is one of:
//   {type: 'NAME'}    system app for hmUI.data_type.NAME (IMG_CLICK)
//   {screen: 'Name'}  native system screen
//   {run: 'name'}     a function supplied by the face
//
// The corner and centre edit widgets keep their own taps (steps, battery,
// heart rate and so on). These zones are created after them, so they win
// where the two overlap.

const calendar = {rect: [110, 374, 246, 40], action: {screen: 'ScheduleCalScreen'}};
const alarm = {type: 'ALARM_CLOCK'};
const countdown = {type: 'COUNT_DOWN'};
const bike = {type: 'OUTDOOR_CYCLING'};
// 'PhoneMusicCtrlScreen' opens phone music control directly instead.
const music = {screen: 'LocalMusicScreen'};
export const colour = {run: 'nextTheme'};

// Shown with the graph, or with no graph: BG value low left, arrow low right.
const bgRow = [
    {rect: [83, 282, 168, 66], action: bike},
    {rect: [253, 280, 128, 46], action: music},
    // On the reading age ("3 mins").
    {rect: [253, 328, 132, 44], action: colour},
];

// One list per layout of the large edit widget.
export const LAYOUT_ZONES = {
    graph: [
        {rect: [105, 104, 126, 76], action: alarm},
        {rect: [237, 104, 126, 76], action: countdown},
        {rect: [83, 182, 300, 96], action: {run: 'nextGraphStyle'}},
        ...bgRow,
        calendar,
    ],
    none: [
        {rect: [156, 108, 156, 80], action: alarm},
        {rect: [156, 190, 156, 80], action: countdown},
        ...bgRow,
        calendar,
    ],
    big: [
        {rect: [105, 286, 126, 76], action: alarm},
        {rect: [237, 286, 126, 76], action: countdown},
        {rect: [83, 122, 222, 90], action: bike},
        {rect: [312, 122, 72, 72], action: music},
        {rect: [210, 222, 132, 58], action: colour},
        calendar,
    ],
};

// Placed relative to the weather widget, only when one is selected.
// y is that widget's top.
export function weatherZones(y) {
    return [
        {rect: [100, y - 4, 132, 60], action: {type: 'WEATHER_CURRENT'}},
        {rect: [234, y - 4, 132, 60], action: {type: 'SUN_CURRENT'}},
    ];
}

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
                hmApp.startApp({url: action.screen, native: true});
            } else {
                functions[action.run]();
            }
        });
        return widget;
    });
}
