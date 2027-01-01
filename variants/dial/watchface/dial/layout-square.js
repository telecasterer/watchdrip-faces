// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 386,
        "w": 38,
        "colon": 18,
        "themed": false,
        "x": 195
    },
    "date": [
        142,
        39,
        176,
        27
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        228,
        23
    ],
    "temperature": [
        290,
        39,
        60
    ],
    "bg": {
        "x": 195,
        "y": 89,
        "height": 68
    },
    "arrow": [
        195,
        290
    ],
    "arrowSize": 44,
    "delta": [
        120,
        290,
        88,
        34
    ],
    "age": [
        271,
        290,
        104,
        26
    ],
    "ageAccent": false,
    "chart": {
        "x": 80,
        "y": 170,
        "w": 230,
        "h": 90
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "watchArc": null,
    "phoneArc": null,
    "tirArc": [
        195,
        222,
        144,
        232,
        128,
        4
    ],
    "spots": {
        "steps": {
            "icon": [
                42,
                318
            ],
            "text": [
                42,
                342,
                72
            ],
            "alone": [
                42,
                330
            ]
        },
        "heart": {
            "icon": [
                348,
                318
            ],
            "text": [
                348,
                342,
                72
            ],
            "alone": [
                348,
                330
            ]
        }
    },
    "watchText": [
        40,
        122,
        60
    ],
    "phoneText": [
        350,
        122,
        62,
        22
    ],
    "tirText": [
        195,
        338,
        160,
        27
    ],
    "tirPrefix": "TIR ",
    "tirAccent": true,
    "secondHand": 161,
    "secondCentre": [
        195,
        222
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
                366
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                0,
                408,
                390,
                42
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
                366
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                66,
                166,
                129,
                98
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                195,
                166,
                129,
                98
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                88,
                266,
                214,
                98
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
                304,
                272,
                82,
                92
            ],
            "start": "heart",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                4,
                272,
                82,
                92
            ],
            "start": "steps",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                40,
                368,
                155,
                78
            ],
            "start": "alarm",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                195,
                368,
                155,
                78
            ],
            "start": "timer",
            "shift": 0
        }
    ],
    "size": [
        390,
        450
    ],
    "smallHeight": 18,
    "pctHeight": 18,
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
