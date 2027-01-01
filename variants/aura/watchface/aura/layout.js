// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 58,
        "w": 47,
        "colon": 22,
        "themed": true
    },
    "date": [
        172,
        143,
        184,
        29
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        264,
        125
    ],
    "temperature": [
        334,
        143,
        72
    ],
    "bg": {
        "x": 238,
        "y": 164,
        "height": 84
    },
    "arrow": [
        388,
        200
    ],
    "arrowSize": 64,
    "delta": [
        80,
        184,
        92,
        34
    ],
    "age": [
        80,
        222,
        112,
        29
    ],
    "ageAccent": false,
    "chart": {
        "x": 42,
        "y": 251,
        "w": 378,
        "h": 94,
        "clip": 212
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "watchArc": null,
    "phoneArc": null,
    "tirArc": [
        233,
        233,
        225,
        0,
        360,
        9
    ],
    "spots": {
        "steps": {
            "icon": [
                108,
                370
            ],
            "text": [
                165,
                370,
                100
            ],
            "alone": [
                156,
                370
            ]
        },
        "heart": {
            "icon": [
                295,
                370
            ],
            "text": [
                338,
                370,
                64
            ],
            "alone": [
                318,
                370
            ],
            "wide": [
                [
                    268,
                    370
                ],
                [
                    328,
                    370,
                    100
                ]
            ]
        }
    },
    "watchText": [
        184,
        406,
        84
    ],
    "phoneText": [
        317,
        406,
        84,
        28
    ],
    "tirText": [
        233,
        36,
        180,
        28
    ],
    "tirPrefix": "TIR ",
    "tirAccent": true,
    "secondHand": 225,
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
                52,
                250,
                181,
                94
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                233,
                250,
                181,
                94
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                143,
                0,
                180,
                68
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
                68,
                120,
                88
            ],
            "start": "alarm",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                233,
                68,
                120,
                88
            ],
            "start": "timer",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                96,
                344,
                137,
                90
            ],
            "start": "steps",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                233,
                344,
                137,
                90
            ],
            "start": "heart",
            "shift": 0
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
            "ring": 1736309,
            "line": 8444878,
            "backdrop": 332308
        },
        {
            "accent": 12376565,
            "mid": 5934280,
            "ring": 4153996,
            "line": 10733033,
            "backdrop": 396566
        },
        {
            "accent": 15528178,
            "mid": 9872042,
            "ring": 6910327,
            "line": 14081248,
            "backdrop": 789776
        },
        {
            "accent": 13229240,
            "mid": 8039032,
            "ring": 5601108,
            "line": 11915176,
            "backdrop": 593931
        },
        {
            "accent": 15910076,
            "mid": 13137012,
            "ring": 9195857,
            "line": 15184042,
            "backdrop": 1247500
        },
        {
            "accent": 15779984,
            "mid": 13536836,
            "ring": 9462575,
            "line": 15186301,
            "backdrop": 1182726
        }
    ]
};
