// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 60,
        "w": 47,
        "colon": 22,
        "themed": true
    },
    "date": [
        178,
        137,
        180,
        28
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        268,
        119
    ],
    "temperature": [
        336,
        137,
        70
    ],
    "bg": {
        "x": 243,
        "y": 164,
        "height": 66
    },
    "arrow": [
        372,
        197
    ],
    "arrowSize": 44,
    "delta": [
        104,
        178,
        92,
        34
    ],
    "age": [
        104,
        214,
        110,
        28
    ],
    "ageAccent": true,
    "chart": {
        "x": 50,
        "y": 254,
        "w": 366,
        "h": 84,
        "clip": 232
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "badge": [
        188,
        349
    ],
    "watchArc": [
        233,
        233,
        225,
        286,
        324,
        7
    ],
    "phoneArc": [
        233,
        233,
        225,
        74,
        36,
        7
    ],
    "tirArc": [
        233,
        394,
        38,
        0,
        360,
        6
    ],
    "stepRing": null,
    "heartRing": null,
    "steps": [
        133,
        375,
        90
    ],
    "heart": [
        378,
        375,
        56
    ],
    "watchText": [
        184,
        40,
        76
    ],
    "phoneText": [
        314,
        40,
        76,
        28
    ],
    "tirText": [
        233,
        385,
        72,
        27
    ],
    "tirPrefix": "",
    "tirAccent": false,
    "secondHand": 226,
    "zones": [
        {
            "rect": [
                130,
                0,
                206,
                50
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                336,
                0,
                130,
                110
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                406,
                110,
                60,
                246
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                336,
                356,
                130,
                110
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                130,
                416,
                206,
                50
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                0,
                356,
                130,
                110
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                0,
                110,
                60,
                246
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                0,
                0,
                130,
                110
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                50,
                246,
                183,
                100
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                233,
                246,
                183,
                100
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                184,
                346,
                98,
                88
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
                110,
                56,
                123,
                98
            ],
            "start": "alarm",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                233,
                56,
                123,
                98
            ],
            "start": "weather",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                50,
                154,
                366,
                92
            ],
            "start": "timer",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                60,
                346,
                124,
                88
            ],
            "start": "steps",
            "shift": 18
        },
        {
            "id": 105,
            "rect": [
                282,
                346,
                124,
                88
            ],
            "start": "heart",
            "shift": -18
        }
    ],
    "smallHeight": 24,
    "pctHeight": 23,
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
    "themes": [
        {
            "accent": 10479835,
            "mid": 2536616,
            "ring": 10479835,
            "line": 8444878,
            "backdrop": 398873
        },
        {
            "accent": 12376565,
            "mid": 5934280,
            "ring": 12376565,
            "line": 10733033,
            "backdrop": 528412
        },
        {
            "accent": 15528178,
            "mid": 9872042,
            "ring": 15528178,
            "line": 14081248,
            "backdrop": 987412
        },
        {
            "accent": 13229240,
            "mid": 8039032,
            "ring": 13229240,
            "line": 11915176,
            "backdrop": 726030
        },
        {
            "accent": 15910076,
            "mid": 13137012,
            "ring": 15910076,
            "line": 15184042,
            "backdrop": 1510159
        },
        {
            "accent": 15779984,
            "mid": 13536836,
            "ring": 15779984,
            "line": 15186301,
            "backdrop": 1379846
        }
    ]
};
