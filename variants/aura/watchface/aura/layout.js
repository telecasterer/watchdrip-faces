// Written by ../../../common/make_art.py: change the layout there.
export const LAYOUT = {
    "time": {
        "y": 58,
        "w": 47,
        "colon": 22,
        "themed": true
    },
    "date": [
        180,
        143,
        170,
        26
    ],
    "dateAccent": false,
    "longDate": false,
    "weather": [
        258,
        125
    ],
    "temperature": [
        328,
        143,
        72
    ],
    "bg": {
        "x": 224,
        "y": 162,
        "height": 84
    },
    "arrow": [
        385,
        196
    ],
    "arrowSize": 64,
    "delta": [
        78,
        183,
        92,
        37
    ],
    "age": [
        78,
        221,
        96,
        26
    ],
    "ageAccent": false,
    "chart": {
        "x": 42,
        "y": 251,
        "w": 378,
        "h": 94,
        "clip": 212
    },
    "iob": {
        "x": 88,
        "y": 297,
        "chartX": 134,
        "chartW": 286
    },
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
    "stepRing": null,
    "heartRing": null,
    "steps": [
        167,
        370,
        96
    ],
    "heart": [
        338,
        370,
        64
    ],
    "watchText": [
        190,
        405,
        84
    ],
    "phoneText": [
        307,
        405,
        84,
        25
    ],
    "tirText": [
        233,
        35,
        180,
        25
    ],
    "tirPrefix": "TIR ",
    "tirAccent": true,
    "secondHand": 225,
    "zones": [
        {
            "rect": [
                170,
                14,
                126,
                46
            ],
            "action": {
                "run": "nextTheme"
            }
        },
        {
            "rect": [
                130,
                62,
                96,
                64
            ],
            "action": {
                "type": "ALARM_CLOCK"
            }
        },
        {
            "rect": [
                240,
                62,
                96,
                64
            ],
            "action": {
                "type": "COUNT_DOWN"
            }
        },
        {
            "rect": [
                100,
                130,
                134,
                30
            ],
            "action": {
                "screen": "ScheduleCalScreen"
            }
        },
        {
            "rect": [
                252,
                128,
                96,
                32
            ],
            "action": {
                "type": "WEATHER_CURRENT"
            }
        },
        {
            "rect": [
                38,
                162,
                72,
                78
            ],
            "action": {
                "type": "SUN_CURRENT"
            }
        },
        {
            "rect": [
                116,
                162,
                218,
                80
            ],
            "action": {
                "type": "OUTDOOR_CYCLING"
            }
        },
        {
            "rect": [
                350,
                160,
                72,
                74
            ],
            "action": {
                "screen": "LocalMusicScreen"
            }
        },
        {
            "rect": [
                60,
                244,
                346,
                106
            ],
            "action": {
                "run": "nextChartStyle"
            }
        },
        {
            "rect": [
                84,
                354,
                130,
                32
            ],
            "action": {
                "type": "STEP"
            }
        },
        {
            "rect": [
                280,
                354,
                108,
                32
            ],
            "action": {
                "type": "HEART"
            }
        },
        {
            "rect": [
                136,
                389,
                196,
                36
            ],
            "action": {
                "type": "BATTERY"
            }
        }
    ],
    "smallHeight": 23,
    "pctHeight": 21,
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
