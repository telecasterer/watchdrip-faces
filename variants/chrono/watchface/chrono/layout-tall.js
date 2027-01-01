// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 44,
        "w": 45,
        "colon": 22,
        "themed": true,
        "x": 195
    },
    "date": [
        142,
        121,
        176,
        27
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        228,
        105
    ],
    "temperature": [
        292,
        121,
        66
    ],
    "bg": {
        "x": 203,
        "y": 144,
        "height": 61
    },
    "arrow": [
        317,
        175
    ],
    "arrowSize": 36,
    "delta": [
        77,
        158,
        80,
        31
    ],
    "age": [
        78,
        190,
        98,
        24
    ],
    "ageAccent": false,
    "chart": {
        "x": 74,
        "y": 219,
        "w": 238,
        "h": 100
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "badge": [
        149,
        337
    ],
    "watchBar": {
        "at": [
            21,
            113
        ],
        "frames": 25
    },
    "phoneBar": [
        363,
        113
    ],
    "plainPercent": true,
    "tirArc": [
        195,
        383,
        43,
        0,
        360,
        5
    ],
    "spots": {
        "steps": {
            "icon": [
                84,
                361
            ],
            "text": [
                84,
                390,
                80
            ],
            "alone": [
                84,
                378
            ],
            "ring": [
                84,
                378,
                43,
                0,
                360,
                5
            ]
        },
        "heart": {
            "icon": [
                306,
                361
            ],
            "text": [
                306,
                390,
                80
            ],
            "alone": [
                306,
                378
            ],
            "ring": [
                306,
                378,
                43,
                0,
                360,
                5
            ]
        }
    },
    "watchText": [
        50,
        265,
        46
    ],
    "phoneText": [
        340,
        265,
        46,
        23
    ],
    "tirText": [
        195,
        376,
        80,
        27
    ],
    "tirPrefix": "",
    "tirAccent": false,
    "secondHand": 49,
    "secondCentre": [
        195,
        383
    ],
    "zones": [
        {
            "rect": [
                0,
                0,
                390,
                45
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                364,
                45,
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
                419,
                390,
                45
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                0,
                45,
                26,
                374
            ],
            "action": {
                "run": "toggleSeconds"
            }
        },
        {
            "rect": [
                46,
                215,
                149,
                112
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                195,
                215,
                149,
                112
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                144,
                331,
                102,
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
                46,
                45,
                298,
                88
            ],
            "start": "timer",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                46,
                133,
                298,
                82
            ],
            "start": "cycling",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                36,
                331,
                106,
                96
            ],
            "start": "steps",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                248,
                331,
                106,
                96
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
