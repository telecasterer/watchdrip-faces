// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 60,
        "w": 44,
        "colon": 21,
        "themed": true,
        "x": 195
    },
    "date": [
        142,
        133,
        176,
        27
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        228,
        117
    ],
    "temperature": [
        292,
        133,
        66
    ],
    "bg": {
        "x": 201,
        "y": 160,
        "height": 71
    },
    "arrow": [
        330,
        194
    ],
    "arrowSize": 56,
    "delta": [
        69,
        178,
        84,
        33
    ],
    "age": [
        69,
        212,
        100,
        25
    ],
    "ageAccent": false,
    "chart": {
        "x": 30,
        "y": 246,
        "w": 322,
        "h": 112
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "watchArc": null,
    "phoneArc": null,
    "tirArc": null,
    "tirBorder": {
        "inset": 8,
        "width": 10,
        "corner": 86
    },
    "spots": {
        "steps": {
            "icon": [
                98,
                381
            ],
            "text": [
                150,
                381,
                84
            ],
            "alone": [
                140,
                381
            ]
        },
        "heart": {
            "icon": [
                232,
                381
            ],
            "text": [
                271,
                381,
                56
            ],
            "alone": [
                267,
                381
            ],
            "wide": [
                [
                    224,
                    381
                ],
                [
                    278,
                    381,
                    84
                ]
            ]
        }
    },
    "watchText": [
        157,
        411,
        64
    ],
    "phoneText": [
        259,
        411,
        64,
        23
    ],
    "tirText": [
        195,
        38,
        180,
        26
    ],
    "tirPrefix": "TIR ",
    "tirAccent": true,
    "secondHand": null,
    "secondText": [
        306,
        101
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
                24,
                242,
                171,
                118
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                195,
                242,
                171,
                118
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                85,
                0,
                220,
                66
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
                66,
                155,
                88
            ],
            "start": "alarm",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                195,
                66,
                155,
                88
            ],
            "start": "timer",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                50,
                362,
                145,
                72
            ],
            "start": "steps",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                195,
                362,
                145,
                72
            ],
            "start": "heart",
            "shift": 0
        }
    ],
    "size": [
        390,
        450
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
