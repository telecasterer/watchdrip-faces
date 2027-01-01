// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 389,
        "w": 39,
        "colon": 18,
        "themed": false
    },
    "date": [
        176,
        52,
        170,
        28
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        264,
        35
    ],
    "temperature": [
        326,
        52,
        60
    ],
    "bg": {
        "x": 233,
        "y": 88,
        "height": 65
    },
    "arrow": [
        233,
        286
    ],
    "arrowSize": 46,
    "delta": [
        156,
        286,
        90,
        38
    ],
    "age": [
        319,
        286,
        110,
        28
    ],
    "ageAccent": false,
    "chart": {
        "x": 110,
        "y": 170,
        "w": 246,
        "h": 74,
        "clip": 200
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "watchArc": [
        233,
        222,
        176,
        286,
        318,
        5
    ],
    "phoneArc": [
        233,
        222,
        176,
        74,
        42,
        5
    ],
    "tirArc": [
        233,
        222,
        150,
        232,
        128,
        4
    ],
    "spots": {
        "steps": {
            "icon": [
                60,
                272
            ],
            "text": [
                61,
                304,
                80
            ],
            "alone": [
                61,
                288
            ]
        },
        "heart": {
            "icon": [
                414,
                271
            ],
            "text": [
                414,
                304,
                56
            ],
            "alone": [
                405,
                288
            ],
            "wide": [
                [
                    406,
                    272
                ],
                [
                    405,
                    304,
                    80
                ]
            ]
        }
    },
    "watchText": [
        48,
        196,
        66
    ],
    "phoneText": [
        418,
        196,
        66,
        24
    ],
    "tirText": [
        233,
        336,
        170,
        29
    ],
    "tirPrefix": "TIR ",
    "tirAccent": true,
    "secondHand": 229,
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
                104,
                166,
                129,
                88
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                233,
                166,
                129,
                88
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                121,
                256,
                224,
                92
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
                352,
                254,
                98,
                88
            ],
            "start": "heart",
            "shift": -5
        },
        {
            "id": 102,
            "rect": [
                16,
                254,
                98,
                88
            ],
            "start": "steps",
            "shift": 5
        },
        {
            "id": 103,
            "rect": [
                121,
                350,
                112,
                98
            ],
            "start": "alarm",
            "shift": 3
        },
        {
            "id": 104,
            "rect": [
                233,
                350,
                112,
                98
            ],
            "start": "timer",
            "shift": -3
        }
    ],
    "smallHeight": 20,
    "pctHeight": 20,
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
    "spotChoices": [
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
            "name": "calories",
            "id": 100014,
            "title": "Calories",
            "action": {
                "type": "CAL"
            }
        },
        {
            "name": "distance",
            "id": 100015,
            "title": "Distance",
            "action": {
                "type": "DISTANCE"
            }
        },
        {
            "name": "stress",
            "id": 100016,
            "title": "Stress",
            "action": {
                "type": "STRESS"
            }
        },
        {
            "name": "spo2",
            "id": 100017,
            "title": "Oxygen",
            "action": {
                "type": "SPO2"
            }
        },
        {
            "name": "pai",
            "id": 100018,
            "title": "PAI",
            "action": {
                "type": "PAI_WEEKLY"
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
            "name": "sunrise",
            "id": 100009,
            "title": "Sunrise",
            "action": {
                "type": "SUN_CURRENT"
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
            "backdrop": 860710
        },
        {
            "accent": 12376565,
            "mid": 5934280,
            "ring": 12376565,
            "line": 10733033,
            "backdrop": 990248
        },
        {
            "accent": 15528178,
            "mid": 9872042,
            "ring": 15528178,
            "line": 14081248,
            "backdrop": 1318178
        },
        {
            "accent": 13229240,
            "mid": 8039032,
            "ring": 13229240,
            "line": 11915176,
            "backdrop": 1187869
        },
        {
            "accent": 15910076,
            "mid": 13137012,
            "ring": 15910076,
            "line": 15184042,
            "backdrop": 1775902
        },
        {
            "accent": 15779984,
            "mid": 13536836,
            "ring": 15779984,
            "line": 15186301,
            "backdrop": 1711128
        }
    ]
};
