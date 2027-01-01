# Chronograph, Glass, Aura, Curves, Dial, Radar, Skeleton and Winter: WatchDrip+ watchfaces for Amazfit watches

Eight watchfaces for round and rectangular Amazfit watches (Zepp OS), showing data from WatchDrip+. On the watch they are
listed as PR Chrono, PR Glass, PR Aura, PR Curves, PR Dial, PR Radar, PR Skeleton and PR Winter.

![The eight faces](docs/faces.png)

*Drawn on a computer from the watchface code, with made-up readings in mg/dL.
mmol/L works too. Radar and Skeleton are shown with their seconds switched on.*

![The eight faces on a rectangular screen](docs/faces-square.png)

*The same faces on a rectangular watch.*

![The faces cycling through their colour themes, Winter through its five skies, and then all through the chart styles](docs/faces-themes.gif)

*The same faces stepping through the six colour themes, then the three chart styles. Tapping the left half of the chart changes the theme, and the right half the chart style. Radar's beam and Skeleton's pointer move on with the seconds. Winter has no colour to tap: its sky follows the time of day, so the picture steps through night, dawn, day, golden hour and evening. Its whole chart changes the chart style.*

The first five show the time and date, weather, glucose with trend arrow, change and reading age, a glucose
chart, time in range, watch and phone battery, steps and heart rate. Radar and Skeleton leave out weather, steps and heart rate. Winter
is a lighter, seasonal face with the main readings only (see below).

| Face | Look | Seconds |
|---|---|---|
| Chronograph (`chrono`) | Outer tick marks, battery arcs at the sides, three round dials | Dot on the ticks |
| Glass (`glass`) | Panels for glucose and chart, battery arcs at the top | Dot round the edge |
| Aura (`aura`) | Large glucose, wide chart, outer ring for time in range | Dot on the ring |
| Curves (`curves`) | Softly shaded panels divided by curves, widest chart layout | Dot round the edge |
| Dial (`dial`) | Shaded central dial with chart, time along the bottom | Dot round the edge |
| Radar (`radar`) | A radar screen: glucose in a target ring, change and age in a side panel, the chart as dots across the rings | Sweeping beam and figures, on request for two minutes |
| Skeleton (`skeleton`) | A mechanical watch with its gears on show: hands on their own dial, glucose under smoked glass, the chart in a window | Pointer on the rim, on request for two minutes |
| Winter (`winter`) | Skiing and winter holidays: a sky that follows the time of day, a skier as the trend arrow, the chart as a snowy slope with a string of lights | None |

**Radar.** The beam points to the seconds, which also show in figures at its centre. It is off until you tap the outer ring, and goes off again by itself after two
minutes to save battery, carrying on meanwhile if the screen goes off. The high and low limits are
written at the right-hand end of their lines on the chart.

**Skeleton.** The hands have a dial of their own, so they never cross a reading. On the gauge the pale needle is the
watch's battery and the blue arrow the phone's, from empty at the left to full at the right. The seconds pointer works like
Radar's beam: tap the outer ring to start or stop it. Two of its six themes turn the metal bronze.

**Winter.** It shows the time and date, weather, glucose with change and reading age, the chart, and both batteries: a campfire for the watch and a mug of cocoa for the phone, each filling with the charge. It leaves out steps, heart rate, time in range and insulin on board. The skier shows the trend: level, climbing (more effort when rising fast), skiing down, a low tuck with more speed lines for a fast fall, and sleeping when there is no reading. The lights along the ridge are dark blue in range, orange above the high limit and red below the low limit. The sky changes on the hour: night from 21:00, dawn from 05:00, day from 08:00, golden hour from 16:00 and evening from 19:00 (fixed times, not real sunrise and sunset). It has no colour theme or seconds to tap.

**These faces are not a medical device.** Readings can be late, missing or wrong. Do not make treatment
decisions from the watch: check your CGM app or meter. They come with no warranty.

**Which watches.** Made and tried on the Amazfit Active 3 Premium. Each face has a round design and, from version 2.4.0, a rectangular one.

| Screen | Watches |
|---|---|
| Round, 466×466 | Active 3 Premium, Active 2 (round), Cheetah 2 Pro, GTR 4, T-Rex 3 Pro 44mm, T-Rex Dual Solar |
| Round, 480×480 | Active Max, Balance, Balance 2, Balance 3, Balance Ultra, Cheetah Pro, Cheetah 2 Ultra, GTR 3 Pro, T-Rex 3, T-Rex 3 Pro 48mm, T-Rex Ultra 2 |
| Rectangular, 390×450 | Active, Active 2 (square), Bip 6, Cheetah (square), GTS 3, GTS 4 |
| Rectangular, 432×514 | Bip Max |

Glass has been tried on a Bip 6. The others have only been tested in a simulator, or not yet. Some Cheetah 2 Ultra watches may not be
offered the faces, as the Zepp CLI leaves out two of that watch's four model numbers. Versions before 2.3.0 are misaligned on a 480×480 screen.
[CHANGELOG.md](CHANGELOG.md) lists what is new.

To install without building, use the codes on the
[web page](https://telecasterer.github.io/watchdrip-faces/).

## Using them

**Taps.** Each face starts with the taps that suit it:

| Face | Taps to start with |
|---|---|
| Chronograph | Time: timer. Glucose row: cycling workout. Steps and heart rate: their own screens. The middle circle: time in range, insulin on board or reservoir |
| Glass | Hours: alarm. Minutes: weather. Glucose row: timer. Steps and heart rate: their own screens. The circle: time in range, insulin on board or reservoir |
| Aura | Hours: alarm. Minutes: timer. Steps and heart rate: their own screens. The text at the top: time in range, insulin on board or reservoir |
| Curves | Hours: calendar. Minutes: weather. Glucose row: alarm. Steps and heart rate: their own screens. The circle: time in range, insulin on board or reservoir |
| Dial | Hours: alarm. Minutes: timer. Steps and heart rate: their own screens. The text below the chart: time in range, insulin on board or reservoir |
| Radar | Time: timer. Glucose: cycling workout. Centre of the rings: compass. Side panel: barometer. Time in range: changes to the reservoir and back |
| Skeleton | Clock: timer. Gauge: battery. Glucose: compass. Gears below the clock: cycling workout |
| Winter | Hours: alarm. Minutes: timer. Skier: weather. Campfire and watch battery: battery |

These are the same on every face, apart from Winter:

| Tap | Does |
|---|---|
| Chart, left half | Next colour theme |
| Chart, right half | Next chart style |
| Outer edge, where nothing else is | Seconds on or off |

On Winter the whole chart changes the chart style, and there is no colour theme or seconds to tap.

**Changing the taps and figures.** You can change the outlined areas:

![The edit screen of each face, with outlined areas showing what each one opens to start with](docs/edit-zones.png)

*Drawn on a computer, in the same order as the faces above.*

1. Hold a finger on the face until the watch's edit screen opens.
2. Tap an outlined area to select it, then tap it again until it shows what you want.
3. Press a button on the right of the watch to save.

On Chronograph, Glass, Aura, Curves and Dial, the steps and heart rate areas show what you choose, and a tap opens it. They can have steps,
heart rate, calories, distance, stress, blood oxygen or PAI, each with its figure, or an icon for music, timer, alarm, calendar, compass,
barometer, cycling or sunrise. They can also be left empty.

All the other areas change only what a tap opens, not what the face shows: compass, barometer, cycling, timer, alarm, calendar, weather, music,
sunrise, steps, heart rate, battery or nothing.

The watch remembers your choices. The chart and outer edge taps stay as they are. Not every watch has every app or sensor.

The chart styles are filled, line and dots.

There are six colour themes (teal is the default, or green on Skeleton). The theme, the chart style and whether
the seconds dot is on are remembered. Turning the dot off may save a little battery.

**Missing figures.** Steps, heart rate, temperature and the like show `--` when the watch has no figure to give.

**Chart.** Readings above the high limit are orange and below the low limit red, using the limits
WatchDrip+ sends. Thin lines mark the limits, except on Winter. The scale fits the limits and
the readings, up to 396 mg/dL (22 mmol/L), so that the line uses the full height of the chart. On Winter it is steadier, to
suit the landscape: it starts at 36 mg/dL (2 mmol/L) and its top is between 198 and 288 mg/dL (11 and 16 mmol/L). Higher
readings sit at the top edge. The label at the top left gives the hours covered, and each tick along the bottom is an hour
back from the latest reading. Radar has no label or ticks, and Skeleton has the ticks but no label.

The glucose value turns orange or red when WatchDrip+ marks the reading as high or low. Some apps that feed WatchDrip+ use
different limits for that than for the chart (GlucoDataHandler uses its alarm limits for the value and its target range for
the chart), so the two can differ.

**Insulin on board and reservoir.** Tap the time in range (TIR) on Chronograph, Glass, Aura, Curves or Dial to change it to insulin
on board (IOB), then to the units left in the pump's reservoir (RES), and back. The face remembers the choice. Any that the phone has
never sent is passed over, and `--` means that there is no value just now. The ring on Aura and Dial always shows time in range.
Radar has IOB in its side panel, so its tap goes between time in range and reservoir. Skeleton has IOB above the chart (where the date
shortens to its number) and no reservoir, and Winter shows none of these. IOB is the pump's figure, else the phone app's prediction.
WatchDrip+ can send a zero when there is no insulin data, so zeros are shown only after the face has had a value above zero, and a
zero from the pump takes the place of the prediction only if the pump has sent another figure in the last day.
This tap is not one that can be changed on the edit screen.

**Old readings.** A reading over 13 minutes old turns grey, its age turns red and IOB is hidden. One too
old to have an age is marked "old".

**Always-on display.** Time, glucose, change, age and arrow, where they are on the full face, in grey
(high and low glucose values keep their colours, and old readings are darker).

## Installing

You need WatchDrip+ and WatchDrip+ Service working on the phone and watch, Node.js and the Zepp CLI
(`zeus`, logged in), with Developer Mode on in the Zepp app. Service 2.2.1 or newer is recommended, as the
faces can then restart it if it stops. Changing the artwork also needs Python with Pillow and the
Ubuntu font.

    tools/build-variant.sh aura            # build (or chrono, glass, curves, dial, radar, skeleton, winter)
    tools/build-variant.sh aura preview    # QR code to scan with the Zepp app
    tools/build-variant.sh aura preview 480    # the same for a 480×480 watch (DEVELOPING.md lists the others)

To make fresh codes for every face, or for some, when the old ones have expired:

    tools/preview.sh               # all of them
    tools/preview.sh glass aura    # just these

Each preview also saves its QR code as `qr/<face>.png` (needs Python with Pillow), valid for a week.
Those pictures link to your own upload, so they are kept out of git.

Each face is a separate app, so they can be installed side by side.

**The web page.** `tools/draw-faces.sh` redraws its pictures and `tools/release.py` rebuilds its packages
(`docs/packages/`), install links (`docs/install/`) and QR codes (`docs/codes/`), set not to expire, with a
set for each kind of screen and processor, eight in all, as each code here holds one build. The menu on the page shows only the codes for the watch chosen, so a new watch needs adding to the menu in `docs/index.html`. Previews leave the GTR 4 out. If you fork this, change `SITE` in the script.
GitHub Pages serves the page from the `docs` folder of `main`. The codes are `watchface://` links, so that the
Zepp app shows each face's picture. The expiry method is that of
[zeppos-release-action](https://github.com/nailujx86/zeppos-release-action).

**The watchdrip.org listings.** `tools/draw-listing-pictures.sh` draws a still picture for each, with the round and rectangular designs and
the colours to choose from. DEVELOPING.md says how to update a listing.

## Changing them

[DEVELOPING.md](DEVELOPING.md) explains how the data reaches the screen, every layout option, and the screen sizes.

- Positions, sizes, colour themes and tap zones: `variants/common/make_art.py`. Then run
  `python3 variants/common/make_art.py` to redraw the images and layouts (needs the Ubuntu font).
- Radar, Skeleton and Winter have scripts of their own beside it, `make_radar.py`, `make_skeleton.py` and `make_winter.py`.
  After changing `make_art.py`, run it first and then all three. Skeleton's dial and hands are pictures, in `variants/common/art/skeleton/`.
- `python3 tools/check_faces.py` checks the faces against [DESIGN.md](DESIGN.md), our guide to sizes, taps and contrast.
- Then `tools/draw-faces.sh` redraws the thumbnails and the picture above from the watchface code
  (needs Node.js, not `zeus`).
- Face behaviour: `variants/common/watchface/common/face.js`; chart: `chart.js` beside it.
- `layout.js`, `app.json` and the images under `variants/{chrono,glass,aura,curves,dial,radar,skeleton,winter}/` are generated: do not edit them.

## Credits and permissions

The layouts, artwork and chart of these faces are new. They are built on others' work, with thanks to:

- **[nimrod100 (miguelavh)](https://github.com/miguelavh)**: the WatchDrip+ data handling, phone-side
  service, shared code and weather icons come from
  [WD-Color-Watchface](https://github.com/miguelavh/WD-Color-Watchface), of which this is a fork.
- **Joselekis**: the choice of tap actions and tap-to-change colours follow the "Jlx Colors BG" face on
  watchdrip.org. No code or artwork of theirs is used.
- **WatchDrip+** (bigdigital) provides the data the faces show.
- The digits and labels in the artwork are drawn with the Ubuntu font, and on Radar and Skeleton with
  [Rajdhani](variants/common/fonts/rajdhani/) by the Indian Type Foundry (SIL Open Font License).
- Skeleton's dial and hands were made with Google's Nano Banana image generator, to our design.

Thank you all: these faces would not exist without your work and ideas.

WD-Color-Watchface has no licence file, so its code and icons remain its author's, and no licence to
reuse this repository is given here.
