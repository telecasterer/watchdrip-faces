// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 40,
        "w": 47,
        "colon": 22,
        "themed": true,
        "x": 195
    },
    "date": [
        141,
        121,
        180,
        28
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        230,
        104
    ],
    "temperature": [
        296,
        121,
        70
    ],
    "bg": {
        "x": 205,
        "y": 156,
        "height": 64
    },
    "arrow": [
        334,
        188
    ],
    "arrowSize": 44,
    "delta": [
        64,
        172,
        92,
        32
    ],
    "age": [
        69,
        205,
        104,
        26
    ],
    "ageAccent": true,
    "chart": {
        "x": 26,
        "y": 245,
        "w": 330,
        "h": 114
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "badge": [
        154,
        370
    ],
    "watchArc": [
        96,
        96,
        87,
        278,
        352,
        7
    ],
    "phoneArc": [
        294,
        96,
        87,
        82,
        8,
        7
    ],
    "tirArc": [
        195,
        411,
        36,
        0,
        360,
        6
    ],
    "spots": {
        "steps": {
            "icon": [
                42,
                411
            ],
            "text": [
                97,
                411,
                90
            ],
            "alone": [
                83,
                411
            ]
        },
        "heart": {
            "icon": [
                286,
                411
            ],
            "text": [
                329,
                411,
                56
            ],
            "alone": [
                307,
                411
            ],
            "wide": [
                [
                    267,
                    411
                ],
                [
                    322,
                    411,
                    90
                ]
            ]
        }
    },
    "watchText": [
        56,
        73,
        64
    ],
    "phoneText": [
        334,
        73,
        64,
        24
    ],
    "tirText": [
        195,
        403,
        66,
        24
    ],
    "tirPrefix": "",
    "tirAccent": false,
    "secondHand": 42,
    "secondCentre": [
        195,
        411
    ],
    "zones": [
        {
            "rect": [
                0,
                0,
                390,
                42
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                364,
                42,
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
                418,
                390,
                46
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                0,
                42,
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
                0,
                390,
                50
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                12,
                235,
                183,
                134
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                195,
                235,
                183,
                134
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                147,
                370,
                96,
                86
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
                50,
                155,
                96
            ],
            "start": "alarm",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                195,
                50,
                155,
                96
            ],
            "start": "weather",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                12,
                147,
                366,
                88
            ],
            "start": "timer",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                13,
                372,
                132,
                80
            ],
            "start": "steps",
            "shift": 9
        },
        {
            "id": 105,
            "rect": [
                245,
                372,
                132,
                80
            ],
            "start": "heart",
            "shift": -9
        }
    ],
    "size": [
        390,
        464
    ],
    "smallHeight": 23,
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
