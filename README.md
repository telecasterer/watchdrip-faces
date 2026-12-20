# Chronograph, Glass and Aura: WatchDrip+ watchfaces for the Amazfit Active 3 Premium

Three watchfaces for the 466×466 round Active 3 Premium (Zepp OS), showing data from WatchDrip+.

![Chronograph, Glass and Aura](docs/faces.png)

*Drawn on a computer from the watchface code, with made-up readings.*

All three show the time and date, weather, glucose with trend arrow, change and reading age, a glucose
chart, time in range, watch and phone battery, steps and heart rate.

| Face | Look | Seconds |
|---|---|---|
| Chronograph (`chrono`) | Outer tick marks, battery arcs at the sides, three round dials | Dot on the ticks |
| Glass (`glass`) | Panels for glucose and chart, battery arcs at the top | Dot round the edge |
| Aura (`aura`) | Large glucose, wide chart, outer ring for time in range | Dot on the ring |

## Using them

**Taps**

| Tap | Opens or does |
|---|---|
| Hours | Alarm |
| Minutes | Countdown timer |
| Date | Calendar |
| Weather | Weather |
| Glucose | Cycling workout |
| Change and age | Sunrise and sunset |
| Trend arrow | Music |
| Steps | Steps |
| Heart rate | Heart rate |
| Watch battery | Battery |
| Chart | Next chart style: filled, line, dots |
| Time in range (the dial on Chronograph, the ring on Glass, the "TIR" text on Aura) | Next colour theme |

There are six colour themes (teal is the default). The theme and chart style are remembered.

**Chart.** Readings above the high limit are orange and below the low limit red, using the limits
WatchDrip+ sends. The scale starts at 2 mmol/L (36 mg/dL) and its top follows the readings, between
11 and 16 mmol/L; higher readings sit at the top edge.

**Always-on display.** Time, glucose, change, age and arrow, where they are on the full face, in grey
(high and low glucose values keep their colours).

## Installing

You need WatchDrip+ and WatchDrip+ Service working on the phone and watch, Node.js and the Zepp CLI
(`zeus`, logged in), with Developer Mode on in the Zepp app. Changing the artwork also needs Python with Pillow.

    tools/build-variant.sh aura            # build (or chrono, glass)
    tools/build-variant.sh aura preview    # QR code to scan with the Zepp app

Each face is a separate app, so they can be installed side by side.

## Changing them

- Positions, sizes, colour themes and tap zones: `variants/common/make_art.py`. Then run
  `python3 variants/common/make_art.py` to redraw the images and layouts (needs the Ubuntu font).
- Face behaviour: `variants/common/watchface/common/face.js`; chart: `chart.js` beside it.
- `layout.js`, `app.json` and the images under `variants/{chrono,glass,aura}/` are generated: do not edit them.

## Credits

The layouts, artwork and chart of Chronograph, Glass and Aura are new. They are built on others' work:

- [nimrod100 (miguelavh)](https://github.com/miguelavh/WD-Color-Watchface): this repository is a fork
  of WD-Color-Watchface. The WatchDrip+ data handling, phone-side service and weather icons are theirs.
- Joselekis: the choice of tap actions and tap-to-change colours follow the "Jlx Colors BG" face on
  watchdrip.org. No code or artwork of theirs is used.

Personal use only: ask the original authors before sharing any of this.

## Other faces in this repository

These two keep nimrod100's layouts.

- **Ice TIR** (`tools/build-variant.sh ice-tir`): after nimrod100's WD-Garmin-TIR, with the time and
  chart swapped, larger figures, six colour themes and tap zones. Artwork: `variants/ice-tir/make_art.py`.
- **WD-Color, Active 3 Premium build** (`zeus build -t gtr-4`): nimrod100's WD-Color with tap zones,
  muted accent colours and graph styles. See `watchface/gtr-4/zones.js` and `theme.js`; redraw tinted
  digits with `python3 tools/make_theme_images.py`, icon colours with `tools/mute_icons.py`.

## Upstream: WD-Color-Watchface

<p align="center">
 
 <img src="https://github.com/miguelavh/WD-Color-Watchface/blob/12e731de76b5d3ffc78d5dccba59b6c6e0fdd9fc/assets/gtr-3/images/preview.gif" alt="Watchface preview"/>
</p>


This repository contains a watchface which is designed to work together with watch Companion APP and Android phone Watchdrip application (see the latest version on Patreon page). 

The watchface can display a dynamic data from the Android phone Watchdrip application by using the ZeppOS fetch API.

This version features 7 editable data widgets. You can change the data displayed in edit mode on the watch. Long-tap the watchface and tap the blue pencil below the watchface.
