// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 41,
        "w": 51,
        "colon": 24,
        "themed": true
    },
    "date": [
        174,
        129,
        180,
        29
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        265,
        112
    ],
    "temperature": [
        332,
        129,
        72
    ],
    "bg": {
        "x": 239,
        "y": 159,
        "height": 66
    },
    "arrow": [
        358,
        192
    ],
    "arrowSize": 40,
    "delta": [
        102,
        175,
        90,
        32
    ],
    "age": [
        104,
        210,
        110,
        28
    ],
    "ageAccent": false,
    "chart": {
        "x": 94,
        "y": 238,
        "w": 272,
        "h": 79,
        "clip": 212
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "badge": [
        185,
        338
    ],
    "watchArc": [
        233,
        233,
        214,
        238,
        302,
        7
    ],
    "phoneArc": [
        233,
        233,
        214,
        122,
        58,
        7
    ],
    "tirArc": [
        233,
        386,
        45,
        0,
        360,
        5
    ],
    "spots": {
        "steps": {
            "icon": [
                126,
                351
            ],
            "text": [
                126,
                380,
                84
            ],
            "alone": [
                126,
                367
            ],
            "ring": [
                126,
                367,
                44,
                0,
                360,
                5
            ]
        },
        "heart": {
            "icon": [
                340,
                351
            ],
            "text": [
                340,
                380,
                84
            ],
            "alone": [
                340,
                367
            ],
            "ring": [
                340,
                367,
                44,
                0,
                360,
                5
            ]
        }
    },
    "watchText": [
        57,
        272,
        76
    ],
    "phoneText": [
        411,
        272,
        76,
        25
    ],
    "tirText": [
        233,
        379,
        90,
        30
    ],
    "tirPrefix": "",
    "tirAccent": false,
    "secondHand": 234,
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
                84,
                232,
                149,
                92
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                233,
                232,
                149,
                92
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                184,
                338,
                98,
                96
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
                113,
                40,
                240,
                100
            ],
            "start": "timer",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                84,
                140,
                298,
                92
            ],
            "start": "cycling",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                84,
                324,
                100,
                90
            ],
            "start": "steps",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                282,
                324,
                100,
                90
            ],
            "start": "heart",
            "shift": 0
        }
    ],
    "smallHeight": 21,
    "pctHeight": 21,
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
            "backdrop": 332308
        },
        {
            "accent": 12376565,
            "mid": 5934280,
            "ring": 12376565,
            "line": 10733033,
            "backdrop": 396566
        },
        {
            "accent": 15528178,
            "mid": 9872042,
            "ring": 15528178,
            "line": 14081248,
            "backdrop": 789776
        },
        {
            "accent": 13229240,
            "mid": 8039032,
            "ring": 13229240,
            "line": 11915176,
            "backdrop": 593931
        },
        {
            "accent": 15910076,
            "mid": 13137012,
            "ring": 15910076,
            "line": 15184042,
            "backdrop": 1247500
        },
        {
            "accent": 15779984,
            "mid": 13536836,
            "ring": 15779984,
            "line": 15186301,
            "backdrop": 1182726
        }
    ]
};
