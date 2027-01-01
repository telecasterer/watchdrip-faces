// Written by ../../../common/make_winter.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 64,
        "w": 49,
        "colon": 23,
        "themed": false,
        "x": 170
    },
    "date": [
        142,
        41,
        178,
        28
    ],
    "dateAccent": true,
    "longDate": false,
    "weather": [
        230,
        25
    ],
    "temperature": [
        298,
        41,
        66
    ],
    "bg": {
        "x": 108,
        "y": 144,
        "height": 62
    },
    "arrow": [
        288,
        207
    ],
    "arrowSize": 160,
    "delta": [
        62,
        227,
        76,
        31
    ],
    "age": [
        150,
        228,
        104,
        27
    ],
    "ageAccent": true,
    "chart": {
        "x": 0,
        "y": 263,
        "w": 374,
        "h": 86,
        "screen": 390,
        "label": 14
    },
    "watchArc": null,
    "phoneArc": null,
    "tirArc": null,
    "watchText": [
        170,
        417,
        66
    ],
    "phoneText": [
        324,
        417,
        66,
        25
    ],
    "phoneInk": true,
    "tirText": null,
    "tirPrefix": "",
    "tirAccent": false,
    "secondHand": null,
    "sky": [
        [
            5,
            1
        ],
        [
            8,
            2
        ],
        [
            16,
            3
        ],
        [
            19,
            4
        ],
        [
            21,
            0
        ]
    ],
    "lights": true,
    "limits": false,
    "batteryArt": {
        "watch": [
            50,
            361
        ],
        "phone": [
            212,
            373
        ],
        "frames": 10
    },
    "zones": [
        {
            "rect": [
                0,
                255,
                390,
                98
            ],
            "action": {
                "run": "nextChartStyle"
            }
        }
    ],
    "slots": [
        {
            "id": 101,
            "rect": [
                20,
                56,
                150,
                85
            ],
            "start": "alarm",
            "shift": 0
        },
        {
            "id": 102,
            "rect": [
                170,
                56,
                150,
                85
            ],
            "start": "timer",
            "shift": 0
        },
        {
            "id": 103,
            "rect": [
                214,
                147,
                152,
                104
            ],
            "start": "weather",
            "shift": 0
        },
        {
            "id": 104,
            "rect": [
                40,
                357,
                310,
                92
            ],
            "start": "battery",
            "shift": 0
        }
    ],
    "smallHeight": 23,
    "pctHeight": 21,
    "themes": [
        {
            "accent": 13423862,
            "mid": 3686008,
            "ring": 13423862,
            "line": 4677018,
            "backdrop": 0,
            "snow": 12898540,
            "ink": 3030648,
            "tag": 16777215
        },
        {
            "accent": 16770274,
            "mid": 15508630,
            "ring": 16770274,
            "line": 5918850,
            "backdrop": 0,
            "snow": 16443116,
            "ink": 5122128,
            "tag": 5122128
        },
        {
            "accent": 15529727,
            "mid": 11588340,
            "ring": 15529727,
            "line": 3823508,
            "backdrop": 0,
            "snow": 16186111,
            "ink": 1586286,
            "tag": 1586286
        },
        {
            "accent": 16771286,
            "mid": 16167036,
            "ring": 16771286,
            "line": 5851237,
            "backdrop": 0,
            "snow": 16772830,
            "ink": 4987936,
            "tag": 4987936
        },
        {
            "accent": 14866168,
            "mid": 9853566,
            "ring": 14866168,
            "line": 5262472,
            "backdrop": 0,
            "snow": 14735088,
            "ink": 3940954,
            "tag": 16777215
        }
    ],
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
    "size": [
        390,
        464
    ]
};
