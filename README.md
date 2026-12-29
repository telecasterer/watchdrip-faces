# Chronograph, Glass, Aura, Curves, Dial and Winter: WatchDrip+ watchfaces for 466×466 round Amazfit watches

Six watchfaces for 466×466 round Amazfit watches (Zepp OS), showing data from WatchDrip+. On the watch they are
listed as PR Chrono, PR Glass, PR Aura, PR Curves, PR Dial and PR Winter.

![The six faces](docs/faces.png)

*Drawn on a computer from the watchface code, with made-up readings in mg/dL.
mmol/L works too.*

![The faces cycling through their colour themes, and Winter through its five skies](docs/faces-themes.gif)

*The same faces stepping through the six colour themes. Tapping the time in range changes the theme. Winter has no colour to tap: its sky follows the time of day, so the picture steps through night, dawn, day, golden hour and evening.*

The first five show the time and date, weather, glucose with trend arrow, change and reading age, a glucose
chart, time in range, watch and phone battery, steps and heart rate. Winter is a lighter, seasonal face with the main readings only (see below).

| Face | Look | Seconds |
|---|---|---|
| Chronograph (`chrono`) | Outer tick marks, battery arcs at the sides, three round dials | Dot on the ticks |
| Glass (`glass`) | Panels for glucose and chart, battery arcs at the top | Dot round the edge |
| Aura (`aura`) | Large glucose, wide chart, outer ring for time in range | Dot on the ring |
| Curves (`curves`) | Softly shaded panels divided by curves, widest chart layout | Dot round the edge |
| Dial (`dial`) | Shaded central dial with chart, time along the bottom | Dot round the edge |
| Winter (`winter`) | Skiing and winter holidays: a sky that follows the time of day, a skier as the trend arrow, the chart as a snowy slope with a string of lights | None |

**Winter.** It shows the time and date, glucose with change and reading age, the chart, and both batteries: a campfire for the watch and a mug of cocoa for the phone, each filling with the charge. It leaves out weather, steps, heart rate, time in range and insulin on board. The skier shows the trend: level, climbing (more effort when rising fast), skiing down, a low tuck with more speed lines for a fast fall, and sleeping when there is no reading. The lights along the ridge are dark blue in range, orange above the high limit and red below the low limit. The sky changes on the hour: night from 21:00, dawn from 05:00, day from 08:00, golden hour from 16:00 and evening from 19:00 (fixed times, not real sunrise and sunset). Taps on the time, date, glucose, trend arrow (the skier), chart and batteries work as in the table below, except that Winter has no steps, heart rate, weather, sunrise or colour-theme taps.

**These faces are not a medical device.** Readings can be late, missing or wrong. Do not make treatment
decisions from the watch: check your CGM app or meter. They come with no warranty.

**Which watches.** Made and tried on the Amazfit Active 3 Premium. They should also work on the other 466×466 round models (GTR 4, the round Active 2, T-Rex 3 Pro 44mm and Cheetah 2 Pro), but nobody has tried them there yet.

To install without building, use the codes on the
[web page](https://telecasterer.github.io/watchdrip-faces/).

## Using them

**Taps**

| Tap | Opens or does |
|---|---|
| Hours | Alarm |
| Minutes | Countdown timer |
| Date | Calendar |
| Weather | Weather |
| Glucose | Cycling workout |
| Change and age (on Dial, the change only) | Sunrise and sunset |
| Trend arrow | Music |
| Steps | Steps |
| Heart rate | Heart rate |
| Watch battery | Battery |
| Chart | Next chart style: filled, line, dots |
| Time in range (the ring on Chronograph, Glass and Curves; the "TIR" text on Aura and Dial) | Next colour theme |

There are six colour themes (teal is the default). The theme and chart style are remembered.

**Chart.** Readings above the high limit are orange and below the low limit red, using the limits
WatchDrip+ sends. The scale starts at 36 mg/dL (2 mmol/L) and its top follows the readings, between
198 and 288 mg/dL (11 and 16 mmol/L); higher readings sit at the top edge. The label at the top left gives the hours covered,
and each tick along the bottom is an hour back from the latest reading.

**Insulin on board.** When WatchDrip+ sends an IOB value (the pump's, else the phone app's prediction),
it appears at the left end of the chart, which narrows to make room. Without one the chart is full width. WatchDrip+ can send a zero when there is
no insulin data, so zeros are shown only after the face has had a value above zero.

**Old readings.** A reading over 13 minutes old turns grey, its age turns red and IOB is hidden. One too
old to have an age is marked "old".

**Always-on display.** Time, glucose, change, age and arrow, where they are on the full face, in grey
(high and low glucose values keep their colours, and old readings are darker).

## Installing

You need WatchDrip+ and WatchDrip+ Service working on the phone and watch, Node.js and the Zepp CLI
(`zeus`, logged in), with Developer Mode on in the Zepp app. Service 2.2.1 or newer is recommended, as the
faces can then restart it if it stops. Changing the artwork also needs Python with Pillow and the
Ubuntu font.

    tools/build-variant.sh aura            # build (or chrono, glass, curves, dial, winter)
    tools/build-variant.sh aura preview    # QR code to scan with the Zepp app

To make fresh codes for every face, or for some, when the old ones have expired:

    tools/preview.sh               # all of them
    tools/preview.sh glass aura    # just these

Each preview also saves its QR code as `qr/<face>.png` (needs Python with Pillow), valid for a week.
Those pictures link to your own upload, so they are kept out of git.

Each face is a separate app, so they can be installed side by side.

**The web page.** `tools/draw-faces.sh` redraws its pictures and `tools/release.py` rebuilds its packages
(`docs/packages/`), install links (`docs/install/`) and QR codes (`docs/codes/`), set not to expire, with a
separate pair for the GTR 4. Previews leave the GTR 4 out. If you fork this, change `SITE` in the script.
GitHub Pages serves the page from the `docs` folder of `main`. The codes are `watchface://` links, so that the
Zepp app shows each face's picture. The expiry method is that of
[zeppos-release-action](https://github.com/nailujx86/zeppos-release-action).

## Changing them

- Positions, sizes, colour themes and tap zones: `variants/common/make_art.py`. Then run
  `python3 variants/common/make_art.py` to redraw the images and layouts (needs the Ubuntu font).
- Then `tools/draw-faces.sh` redraws the thumbnails and the picture above from the watchface code
  (needs Node.js, not `zeus`).
- Face behaviour: `variants/common/watchface/common/face.js`; chart: `chart.js` beside it.
- `layout.js`, `app.json` and the images under `variants/{chrono,glass,aura,curves,dial,winter}/` are generated: do not edit them.

## Credits and permissions

The layouts, artwork and chart of these faces are new. They are built on others' work, with thanks to:

- **[nimrod100 (miguelavh)](https://github.com/miguelavh)**: the WatchDrip+ data handling, phone-side
  service, shared code and weather icons come from
  [WD-Color-Watchface](https://github.com/miguelavh/WD-Color-Watchface), of which this is a fork.
- **Joselekis**: the choice of tap actions and tap-to-change colours follow the "Jlx Colors BG" face on
  watchdrip.org. No code or artwork of theirs is used.
- **WatchDrip+** (bigdigital) provides the data the faces show.
- The digits and labels in the artwork are drawn with the Ubuntu font.

Thank you all: these faces would not exist without your work and ideas.

WD-Color-Watchface has no licence file, so its code and icons remain its author's, and no licence to
reuse this repository is given here.
