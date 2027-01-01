// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 34,
        "w": 47,
        "colon": 22,
        "themed": false
    },
    "date": [
        178,
        118,
        180,
        28
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        268,
        100
    ],
    "temperature": [
        334,
        118,
        70
    ],
    "bg": {
        "x": 242,
        "y": 169,
        "height": 66
    },
    "arrow": [
        374,
        208
    ],
    "arrowSize": 48,
    "delta": [
        100,
        184,
        90,
        36
    ],
    "age": [
        99,
        220,
        110,
        28
    ],
    "ageAccent": false,
    "chart": {
        "x": 62,
        "y": 246,
        "w": 342,
        "h": 64,
        "clip": 230
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "badge": [
        185,
        344
    ],
    "watchArc": null,
    "phoneArc": null,
    "tirArc": [
        233,
        392,
        44,
        0,
        360,
        4
    ],
    "spots": {
        "steps": {
            "icon": [
                78,
                366
            ],
            "text": [
                134,
                368,
                90
            ],
            "alone": [
                124,
                368
            ]
        },
        "heart": {
            "icon": [
                339,
                366
            ],
            "text": [
                378,
                368,
                56
            ],
            "alone": [
                343,
                368
            ],
            "wide": [
                [
                    295,
                    366
                ],
                [
                    356,
                    368,
                    90
                ]
            ]
        }
    },
    "watchText": [
        149,
        409,
        72
    ],
    "phoneText": [
        340,
        409,
        72,
        25
    ],
    "tirText": [
        233,
        384,
        80,
        28
    ],
    "tirPrefix": "",
    "tirAccent": false,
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
                58,
                244,
                175,
                88
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                233,
                244,
                175,
                88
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
                113,
                36,
                120,
                104
            ],
            "start": "calendar",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                233,
                36,
                120,
                104
            ],
            "start": "weather",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                58,
                144,
                350,
                100
            ],
            "start": "alarm",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                68,
                334,
                114,
                88
            ],
            "start": "steps",
            "shift": 12
        },
        {
            "id": 105,
            "rect": [
                284,
                334,
                114,
                88
            ],
            "start": "heart",
            "shift": -12
        }
    ],
    "smallHeight": 24,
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
