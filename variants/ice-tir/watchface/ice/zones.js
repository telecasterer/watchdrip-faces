// Tap zones for the Ice TIR face; rect and action as in ../gtr-4/zones.js.
export const ZONES = [
    {rect: [150, 0, 166, 56], action: {type: 'BATTERY'}},                 // top gauge
    {rect: [121, 58, 102, 68], action: {type: 'ALARM_CLOCK'}},            // hours
    {rect: [243, 58, 102, 68], action: {type: 'COUNT_DOWN'}},             // minutes
    {rect: [140, 130, 186, 62], action: {type: 'OUTDOOR_CYCLING'}},       // glucose value
    {rect: [125, 196, 216, 196], action: {run: 'nextGraphStyle'}},        // chart
    {rect: [14, 92, 104, 74], action: {type: 'SUN_CURRENT'}},             // delta and age
    {rect: [348, 92, 104, 74], action: {screen: 'LocalMusicScreen'}},     // arrow
    {rect: [8, 180, 108, 108], action: {run: 'nextTheme'}},               // time in range
    {rect: [350, 180, 108, 108], action: {screen: 'ScheduleCalScreen'}},  // date
    {rect: [28, 302, 92, 80], action: {type: 'STEP'}},
    {rect: [346, 302, 92, 80], action: {type: 'HEART'}},
    {rect: [146, 398, 174, 60], action: {type: 'WEATHER_CURRENT'}},       // phone gauge
];
