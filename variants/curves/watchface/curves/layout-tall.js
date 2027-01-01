// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 36,
        "w": 47,
        "colon": 22,
        "themed": false,
        "x": 195
    },
    "date": [
        142,
        119,
        176,
        27
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        228,
        103
    ],
    "temperature": [
        292,
        119,
        66
    ],
    "bg": {
        "x": 204,
        "y": 164,
        "height": 64
    },
    "arrow": [
        330,
        196
    ],
    "arrowSize": 46,
    "delta": [
        70,
        180,
        88,
        33
    ],
    "age": [
        70,
        212,
        104,
        25
    ],
    "ageAccent": false,
    "chart": {
        "x": 28,
        "y": 236,
        "w": 332,
        "h": 84
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "badge": [
        148,
        349
    ],
    "watchArc": null,
    "phoneArc": null,
    "tirArc": [
        195,
        396,
        42,
        0,
        360,
        4
    ],
    "spots": {
        "steps": {
            "icon": [
                38,
                391
            ],
            "text": [
                88,
                391,
                78
            ],
            "alone": [
                78,
                391
            ]
        },
        "heart": {
            "icon": [
                276,
                391
            ],
            "text": [
                316,
                391,
                54
            ],
            "alone": [
                304,
                391
            ],
            "wide": [
                [
                    263,
                    391
                ],
                [
                    316,
                    391,
                    78
                ]
            ]
        }
    },
    "watchText": [
        101,
        423,
        64
    ],
    "phoneText": [
        310,
        423,
        60,
        23
    ],
    "tirText": [
        195,
        388,
        76,
        26
    ],
    "tirPrefix": "",
    "tirAccent": false,
    "secondHand": 48,
    "secondCentre": [
        195,
        396
    ],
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
                374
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
                44,
                26,
                374
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                14,
                230,
                181,
                98
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                195,
                230,
                181,
                98
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                146,
                344,
                98,
                104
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
                155,
                96
            ],
            "start": "calendar",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                195,
                44,
                155,
                96
            ],
            "start": "weather",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                14,
                142,
                362,
                88
            ],
            "start": "alarm",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                14,
                352,
                130,
                88
            ],
            "start": "steps",
            "shift": 0
        },
        {
            "id": 105,
            "rect": [
                246,
                352,
                130,
                88
            ],
            "start": "heart",
            "shift": 0
        }
    ],
    "size": [
        390,
        464
    ],
    "smallHeight": 21,
    "pctHeight": 19,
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
