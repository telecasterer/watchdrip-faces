// Written by ../../../common/make_radar.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 78,
        "w": 43,
        "colon": 18,
        "themed": false,
        "x": 195
    },
    "date": [
        195,
        53,
        190,
        27
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": null,
    "temperature": null,
    "bg": {
        "x": 114,
        "y": 189,
        "height": 50
    },
    "wordSize": 36,
    "noDataSize": 24,
    "arrow": [
        114,
        259
    ],
    "arrowSize": 30,
    "moodArrows": true,
    "delta": [
        264,
        207,
        90,
        36,
        "left"
    ],
    "age": [
        264,
        243,
        98,
        25,
        "left"
    ],
    "ageAccent": false,
    "panel": {
        "x": 264,
        "two": [
            207,
            243
        ],
        "three": [
            193,
            224,
            255
        ]
    },
    "chart": {
        "x": 58,
        "y": 317,
        "w": 240,
        "h": 97
    },
    "plainChart": true,
    "chartStyle": 2,
    "scaleText": [
        {
            "spec": [
                304,
                347,
                40,
                19,
                "left"
            ]
        },
        {
            "spec": [
                304,
                407,
                40,
                19,
                "left"
            ]
        }
    ],
    "watchArc": null,
    "phoneArc": null,
    "tirArc": null,
    "watchText": [
        62,
        119,
        60
    ],
    "phoneText": [
        330,
        119,
        54,
        24
    ],
    "tirText": [
        311,
        158,
        100,
        24
    ],
    "tirPrefix": "TIR ",
    "tirAccent": false,
    "figures": [
        "tir",
        "reservoir"
    ],
    "secondHand": null,
    "beam": {
        "w": 270,
        "h": 268,
        "x": 254,
        "y": 258,
        "centre": [
            216,
            223
        ]
    },
    "front": [
        0,
        0
    ],
    "secondsHub": [
        216,
        223,
        27
    ],
    "letters": {
        "date": [
            "soft",
            10
        ],
        "age": [
            "soft",
            9
        ],
        "phone": [
            "soft",
            4
        ],
        "tir": [
            "soft",
            8
        ],
        "delta": [
            "white",
            6
        ],
        "iob": [
            "cyan",
            10
        ],
        "scale": [
            "scale",
            4
        ],
        "aodDelta": [
            "aodWhite",
            6
        ],
        "aodAge": [
            "aodSoft",
            9
        ],
        "bg": [
            "bg",
            5
        ],
        "seconds": [
            "seconds",
            2
        ]
    },
    "zones": [
        {
            "rect": [
                0,
                0,
                390,
                44
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                364,
                44,
                26,
                376
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                0,
                420,
                390,
                44
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                0,
                44,
                26,
                376
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                40,
                307,
                155,
                113
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                195,
                307,
                155,
                113
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                256,
                138,
                108,
                67
            ],
            "action": {
                "run": "nextFigure"
            }
        }
    ],
    "slots": [
        {
            "id": 101,
            "rect": [
                40,
                44,
                310,
                94
            ],
            "start": "timer",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                28,
                140,
                152,
                165
            ],
            "start": "cycling",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                182,
                140,
                72,
                165
            ],
            "start": "compass",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                256,
                207,
                108,
                98
            ],
            "start": "barometer",
            "shift": 0
        }
    ],
    "choices": [
        {
            "name": "compass",
            "id": 100001,
            "title": "Compass",
            "action": {
                "screen": "CompassScreen"
            }
        },
        {
            "name": "barometer",
            "id": 100002,
            "title": "Barometer",
            "action": {
                "type": "ALTIMETER"
            }
        },
        {
            "name": "cycling",
            "id": 100003,
            "title": "Cycling",
            "action": {
                "type": "OUTDOOR_CYCLING"
            }
        },
        {
            "name": "timer",
            "id": 100004,
            "title": "Timer",
            "action": {
                "type": "COUNT_DOWN"
            }
        },
        {
            "name": "alarm",
            "id": 100005,
            "title": "Alarm",
            "action": {
                "type": "ALARM_CLOCK"
            }
        },
        {
            "name": "calendar",
            "id": 100006,
            "title": "Calendar",
            "action": {
                "screen": "ScheduleCalScreen"
            }
        },
        {
            "name": "weather",
            "id": 100007,
            "title": "Weather",
            "action": {
                "type": "WEATHER_CURRENT"
            }
        },
        {
            "name": "music",
            "id": 100008,
            "title": "Music",
            "action": {
                "screen": "LocalMusicScreen"
            }
        },
        {
            "name": "sunrise",
            "id": 100009,
            "title": "Sunrise",
            "action": {
                "type": "SUN_CURRENT"
            }
        },
        {
            "name": "steps",
            "id": 100010,
            "title": "Steps",
            "action": {
                "type": "STEP"
            }
        },
        {
            "name": "heart",
            "id": 100011,
            "title": "Heart",
            "action": {
                "type": "HEART"
            }
        },
        {
            "name": "battery",
            "id": 100012,
            "title": "Battery",
            "action": {
                "type": "BATTERY"
            }
        },
        {
            "name": "nothing",
            "id": 100013,
            "title": "Nothing",
            "action": null
        }
    ],
    "fonts": {
        "soft": {
            "folder": "letters/soft",
            "width": 26,
            "height": 38,
            "pad": 0,
            "middle": 17.7,
            "widths": {
                "A": 15.9,
                "B": 16.0,
                "C": 15.7,
                "D": 16.1,
                "E": 13.9,
                "F": 13.2,
                "G": 15.7,
                "H": 16.6,
                "I": 7.3,
                "J": 14.9,
                "K": 15.9,
                "L": 13.1,
                "M": 20.7,
                "N": 16.9,
                "O": 16.0,
                "P": 15.3,
                "Q": 16.4,
                "R": 15.7,
                "S": 15.9,
                "T": 12.6,
                "U": 16.2,
                "V": 14.9,
                "W": 23.3,
                "X": 15.3,
                "Y": 14.7,
                "Z": 14.7,
                "a": 14.8,
                "b": 15.0,
                "c": 11.7,
                "d": 15.0,
                "e": 14.3,
                "f": 9.7,
                "g": 14.9,
                "h": 15.0,
                "i": 6.8,
                "j": 6.8,
                "k": 13.2,
                "l": 6.8,
                "m": 22.8,
                "n": 15.0,
                "o": 14.6,
                "p": 15.0,
                "q": 14.8,
                "r": 9.7,
                "s": 12.6,
                "t": 10.2,
                "u": 15.0,
                "v": 13.0,
                "w": 20.0,
                "x": 12.8,
                "y": 13.5,
                "z": 12.5,
                "0": 15.3,
                "1": 9.5,
                "2": 14.1,
                "3": 14.6,
                "4": 15.5,
                "5": 14.4,
                "6": 14.9,
                "7": 11.9,
                "8": 15.5,
                "9": 14.9,
                "%": 21.2,
                "+": 15.9,
                "-": 9.0,
                ".": 5.8,
                ",": 5.8,
                ":": 5.8,
                "/": 11.7,
                " ": 6.9
            }
        },
        "warn": {
            "folder": "letters/warn",
            "width": 26,
            "height": 38,
            "pad": 0,
            "middle": 17.7,
            "widths": {
                "A": 15.9,
                "B": 16.0,
                "C": 15.7,
                "D": 16.1,
                "E": 13.9,
                "F": 13.2,
                "G": 15.7,
                "H": 16.6,
                "I": 7.3,
                "J": 14.9,
                "K": 15.9,
                "L": 13.1,
                "M": 20.7,
                "N": 16.9,
                "O": 16.0,
                "P": 15.3,
                "Q": 16.4,
                "R": 15.7,
                "S": 15.9,
                "T": 12.6,
                "U": 16.2,
                "V": 14.9,
                "W": 23.3,
                "X": 15.3,
                "Y": 14.7,
                "Z": 14.7,
                "a": 14.8,
                "b": 15.0,
                "c": 11.7,
                "d": 15.0,
                "e": 14.3,
                "f": 9.7,
                "g": 14.9,
                "h": 15.0,
                "i": 6.8,
                "j": 6.8,
                "k": 13.2,
                "l": 6.8,
                "m": 22.8,
                "n": 15.0,
                "o": 14.6,
                "p": 15.0,
                "q": 14.8,
                "r": 9.7,
                "s": 12.6,
                "t": 10.2,
                "u": 15.0,
                "v": 13.0,
                "w": 20.0,
                "x": 12.8,
                "y": 13.5,
                "z": 12.5,
                "0": 15.3,
                "1": 9.5,
                "2": 14.1,
                "3": 14.6,
                "4": 15.5,
                "5": 14.4,
                "6": 14.9,
                "7": 11.9,
                "8": 15.5,
                "9": 14.9,
                "%": 21.2,
                "+": 15.9,
                "-": 9.0,
                ".": 5.8,
                ",": 5.8,
                ":": 5.8,
                "/": 11.7,
                " ": 6.9
            }
        },
        "cyan": {
            "folder": "letters/cyan",
            "width": 17,
            "height": 35,
            "pad": 0,
            "middle": 16.5,
            "widths": {
                "I": 6.8,
                "O": 14.9,
                "B": 14.9,
                "0": 14.3,
                "1": 8.8,
                "2": 13.2,
                "3": 13.6,
                "4": 14.4,
                "5": 13.4,
                "6": 13.9,
                "7": 11.1,
                "8": 14.4,
                "9": 13.9,
                ".": 5.4,
                ",": 5.4,
                "-": 8.4,
                "u": 14.0,
                " ": 6.4
            }
        },
        "white": {
            "folder": "letters/white",
            "width": 23,
            "height": 49,
            "pad": 0,
            "middle": 23.3,
            "widths": {
                "0": 20.1,
                "1": 12.4,
                "2": 18.5,
                "3": 19.2,
                "4": 20.3,
                "5": 18.9,
                "6": 19.6,
                "7": 15.7,
                "8": 20.3,
                "9": 19.6,
                "+": 20.9,
                "-": 11.9,
                ".": 7.6,
                ",": 7.6,
                "?": 17.8,
                "/": 15.4,
                " ": 9.0
            }
        },
        "seconds": {
            "folder": "letters/seconds",
            "width": 23,
            "height": 49,
            "pad": 0,
            "middle": 23.3,
            "widths": {
                "0": 20.4,
                "1": 12.7,
                "2": 18.7,
                "3": 19.3,
                "4": 20.6,
                "5": 19.2,
                "6": 19.9,
                "7": 16.4,
                "8": 20.6,
                "9": 19.9
            }
        },
        "scale": {
            "folder": "letters/scale",
            "width": 15,
            "height": 31,
            "pad": 0,
            "middle": 14.5,
            "widths": {
                "0": 12.7,
                "1": 7.8,
                "2": 11.7,
                "3": 12.1,
                "4": 12.8,
                "5": 11.9,
                "6": 12.4,
                "7": 9.9,
                "8": 12.8,
                "9": 12.4,
                ".": 4.8
            }
        },
        "aodSoft": {
            "folder": "letters/aodSoft",
            "width": 23,
            "height": 34,
            "pad": 0,
            "middle": 15.8,
            "widths": {
                "A": 14.2,
                "B": 14.4,
                "C": 14.0,
                "D": 14.4,
                "E": 12.5,
                "F": 11.8,
                "G": 14.1,
                "H": 14.9,
                "I": 6.6,
                "J": 13.3,
                "K": 14.2,
                "L": 11.7,
                "M": 18.6,
                "N": 15.2,
                "O": 14.4,
                "P": 13.7,
                "Q": 14.7,
                "R": 14.1,
                "S": 14.2,
                "T": 11.3,
                "U": 14.5,
                "V": 13.3,
                "W": 20.9,
                "X": 13.7,
                "Y": 13.2,
                "Z": 13.2,
                "a": 13.3,
                "b": 13.5,
                "c": 10.5,
                "d": 13.5,
                "e": 12.8,
                "f": 8.7,
                "g": 13.4,
                "h": 13.4,
                "i": 6.1,
                "j": 6.1,
                "k": 11.9,
                "l": 6.1,
                "m": 20.5,
                "n": 13.4,
                "o": 13.1,
                "p": 13.5,
                "q": 13.3,
                "r": 8.7,
                "s": 11.3,
                "t": 9.1,
                "u": 13.4,
                "v": 11.6,
                "w": 18.0,
                "x": 11.5,
                "y": 12.1,
                "z": 11.2,
                "0": 13.7,
                "1": 8.5,
                "2": 12.7,
                "3": 13.1,
                "4": 13.9,
                "5": 12.9,
                "6": 13.4,
                "7": 10.7,
                "8": 13.9,
                "9": 13.4,
                "%": 19.0,
                "+": 14.3,
                "-": 8.1,
                ".": 5.2,
                ",": 5.2,
                ":": 5.2,
                "/": 10.5,
                " ": 6.2
            }
        },
        "aodWhite": {
            "folder": "letters/aodWhite",
            "width": 23,
            "height": 49,
            "pad": 0,
            "middle": 23.3,
            "widths": {
                "0": 20.1,
                "1": 12.4,
                "2": 18.5,
                "3": 19.2,
                "4": 20.3,
                "5": 18.9,
                "6": 19.6,
                "7": 15.7,
                "8": 20.3,
                "9": 19.6,
                "+": 20.9,
                "-": 11.9,
                ".": 7.6,
                ",": 7.6,
                "?": 17.8,
                "/": 15.4,
                " ": 9.0
            }
        },
        "bg": {
            "folder": "letters/bg",
            "width": 60,
            "height": 110,
            "pad": 10,
            "middle": 52.7,
            "widths": {
                "0": 37.5,
                "1": 23.4,
                "2": 34.5,
                "3": 35.6,
                "4": 37.9,
                "5": 35.4,
                "6": 36.8,
                "7": 30.2,
                "8": 37.9,
                "9": 36.8,
                ".": 14.3
            }
        },
        "bg_low": {
            "folder": "letters/bg_low",
            "width": 60,
            "height": 110,
            "pad": 10,
            "middle": 52.7,
            "widths": {
                "0": 37.5,
                "1": 23.4,
                "2": 34.5,
                "3": 35.6,
                "4": 37.9,
                "5": 35.4,
                "6": 36.8,
                "7": 30.2,
                "8": 37.9,
                "9": 36.8,
                ".": 14.3
            }
        },
        "bg_high": {
            "folder": "letters/bg_high",
            "width": 60,
            "height": 110,
            "pad": 10,
            "middle": 52.7,
            "widths": {
                "0": 37.5,
                "1": 23.4,
                "2": 34.5,
                "3": 35.6,
                "4": 37.9,
                "5": 35.4,
                "6": 36.8,
                "7": 30.2,
                "8": 37.9,
                "9": 36.8,
                ".": 14.3
            }
        },
        "bg_old": {
            "folder": "letters/bg_old",
            "width": 40,
            "height": 90,
            "pad": 0,
            "middle": 42.7,
            "widths": {
                "0": 37.5,
                "1": 23.4,
                "2": 34.5,
                "3": 35.6,
                "4": 37.9,
                "5": 35.4,
                "6": 36.8,
                "7": 30.2,
                "8": 37.9,
                "9": 36.8,
                ".": 14.3
            }
        },
        "bg_aod": {
            "folder": "letters/bg_aod",
            "width": 40,
            "height": 90,
            "pad": 0,
            "middle": 42.7,
            "widths": {
                "0": 37.5,
                "1": 23.4,
                "2": 34.5,
                "3": 35.6,
                "4": 37.9,
                "5": 35.4,
                "6": 36.8,
                "7": 30.2,
                "8": 37.9,
                "9": 36.8,
                ".": 14.3
            }
        },
        "bg_aod_old": {
            "folder": "letters/bg_aod_old",
            "width": 40,
            "height": 90,
            "pad": 0,
            "middle": 42.7,
            "widths": {
                "0": 37.5,
                "1": 23.4,
                "2": 34.5,
                "3": 35.6,
                "4": 37.9,
                "5": 35.4,
                "6": 36.8,
                "7": 30.2,
                "8": 37.9,
                "9": 36.8,
                ".": 14.3
            }
        }
    },
    "smallHeight": 20,
    "pctHeight": 21,
    "themes": [
        {
            "accent": 6082244,
            "mid": 2662550,
            "ring": 6082244,
            "line": 3465860,
            "backdrop": 200214
        },
        {
            "accent": 6066382,
            "mid": 2645664,
            "ring": 6066382,
            "line": 3465860,
            "backdrop": 262934
        },
        {
            "accent": 12635853,
            "mid": 9609375,
            "ring": 12635853,
            "line": 3465860,
            "backdrop": 1316118
        },
        {
            "accent": 7982722,
            "mid": 4628560,
            "ring": 7982722,
            "line": 3465860,
            "backdrop": 529937
        },
        {
            "accent": 13531531,
            "mid": 10503770,
            "ring": 13531531,
            "line": 3465860,
            "backdrop": 1444872
        },
        {
            "accent": 13542765,
            "mid": 10516026,
            "ring": 13542765,
            "line": 3465860,
            "backdrop": 1381894
        }
    ],
    "size": [
        390,
        464
    ]
};
