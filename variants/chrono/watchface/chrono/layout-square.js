// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 40,
        "w": 45,
        "colon": 22,
        "themed": true,
        "x": 195
    },
    "date": [
        142,
        118,
        176,
        27
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        228,
        102
    ],
    "temperature": [
        292,
        118,
        66
    ],
    "bg": {
        "x": 203,
        "y": 142,
        "height": 61
    },
    "arrow": [
        317,
        172
    ],
    "arrowSize": 36,
    "delta": [
        77,
        155,
        80,
        31
    ],
    "age": [
        78,
        187,
        98,
        24
    ],
    "ageAccent": false,
    "chart": {
        "x": 74,
        "y": 216,
        "w": 238,
        "h": 92
    },
    "figures": [
        "tir",
        "iob",
        "reservoir"
    ],
    "badge": [
        149,
        326
    ],
    "watchBar": {
        "at": [
            21,
            110
        ],
        "frames": 25
    },
    "phoneBar": [
        363,
        110
    ],
    "plainPercent": true,
    "tirArc": [
        195,
        372,
        43,
        0,
        360,
        5
    ],
    "spots": {
        "steps": {
            "icon": [
                84,
                350
            ],
            "text": [
                84,
                379,
                80
            ],
            "alone": [
                84,
                367
            ],
            "ring": [
                84,
                367,
                43,
                0,
                360,
                5
            ]
        },
        "heart": {
            "icon": [
                306,
                350
            ],
            "text": [
                306,
                379,
                80
            ],
            "alone": [
                306,
                367
            ],
            "ring": [
                306,
                367,
                43,
                0,
                360,
                5
            ]
        }
    },
    "watchText": [
        50,
        262,
        46
    ],
    "phoneText": [
        340,
        262,
        46,
        23
    ],
    "tirText": [
        195,
        365,
        80,
        27
    ],
    "tirPrefix": "",
    "tirAccent": false,
    "secondHand": 49,
    "secondCentre": [
        195,
        372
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
                46,
                212,
                149,
                104
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                195,
                212,
                149,
                104
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                144,
                320,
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
                42,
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
                130,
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
                320,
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
                320,
                106,
                96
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
