# How the faces work

For anyone changing the code. The [README](README.md) says how to build and install, and [DESIGN.md](DESIGN.md)
what a face should look like.

## From the phone to the screen

The faces have no connection of their own to a glucose app. WatchDrip+ on the phone collects the readings, and the
face gets them from it as one piece of JSON, in one of two ways:

| Zepp OS on the watch | Code | How the data arrives |
|---|---|---|
| 3 or later | `utils/watchdrip/watchdripV3.js` | Reads `info.json`, which WatchDrip+ Service (app 25977) keeps on the watch. Without the service, it starts the WatchDrip+ watch app (28962) and reads that app's file |
| Before 3 | `utils/watchdrip/watchdrip.js` | Asks the phone over Bluetooth, as the WatchDrip+ app, and saves the answer in a file |

`build()` in `variants/common/watchface/common/face.js` chooses between them. From there both work the same way:

1. `WatchdripData.setData()` (`utils/watchdrip/watchdrip-data.js`) copies the JSON into small objects: `bg`, `status`,
   `treatment`, `pump`, `graph` and `external`.
2. When there is a new reading, the face's `values()` puts it on the screen, and the chart is drawn. On Zepp OS 3 or later a message
   that changes what is shown counts as new, even if its reading has the same time. With no reading at all, `values()` runs once, to say so.
3. When only the age has changed, `times()` updates that. It also greys a reading over 13 minutes old.

The face looks for changes once a second while the screen is on, and every 5 seconds on the
always-on display. Before Zepp OS 3, a phone that has only an old reading, or does not answer, is asked again after
10 seconds, or 30 on the always-on display.

The parts of the JSON the faces use:

| Field | What it is |
|---|---|
| `bg.val`, `bg.delta` | The value and its change, as text in the wearer's unit |
| `bg.trend` | `Flat`, `FortyFiveUp`, `SingleUp`, `DoubleUp` and the same with `Down`. Anything else, such as the `NONE` that AAPS sends, shows no arrow |
| `bg.isHigh`, `bg.isLow` | Whether the phone counts the value as high or low, which sets its colour |
| `bg.time`, `bg.isStale` | When it was read, in milliseconds, and whether the phone calls it old |
| `bg.tir` | Time in range, per cent |
| `status.bat`, `status.isMgdl`, `status.now` | Phone battery, the unit, and the phone's clock |
| `pump.reservoir` | Units left in the pump. A negative number is taken as not known |
| `pump.iob`, `treatment.predictIOB` | Insulin on board: the first is used if there is one. Its zero counts only if the pump has sent another figure in the last day, as WatchDrip+ can send a zero where there is no pump. AAPS sends many decimals, so it is rounded |
| `graph.lines` | The chart's lines, each with a `name` and `points` of `[time, value]`: `inRange`, `high`, `low`, `lineHigh`, `lineLow`, `treatment`, `predict` |
| `graph.start`, `graph.end`, `graph.fuzzer` | The chart's first and last times. Chart times are divided by `fuzzer` milliseconds |

`pump.bat` is sent by some apps too, and no face shows it.

The chart is our own (`chart.js`). It takes the place of the original in `utils/watchdrip/graph/`, and so has the same
calls.

## Which file does what

In `variants/common/watchface/common/`:

| File | What it does |
|---|---|
| `face.js` | Builds the face from its layout and keeps it up to date |
| `chart.js` | Draws the glucose chart from rectangles |
| `zones.js`, `slots.js` | The tap areas, and the choices on the watch's edit screen |
| `theme.js` | Remembers the colours, chart style and other settings |
| `border.js` | Aura's time in range round the edge of a rectangular screen |
| `lettering.js` | Text drawn with pictures, for fonts the watch lacks |
| `hands.js`, `sweep.js` | Skeleton's hands and gauge; the moving seconds on Radar and Skeleton |

## Layout options

`face.js` holds no positions. Each face passes it a `LAYOUT`, written to `variants/<face>/watchface/<face>/layout.js`
by `make_art.py`, or by `make_radar.py`, `make_skeleton.py` or `make_winter.py`. Change it there. Most options may be
left out, or be `None`, and that part is then not drawn.

The usual shapes, in pixels of a 466×466 screen:

- **text**: `[centre x, centre y, width, size]`. On faces with `letters`, a fifth item, `"left"` or `"right"`, lines
  it up on that side instead.
- **arc**: `[centre x, centre y, radius, start, end, width]`, with 0 degrees at 12 o'clock.
- **figure**: `[centre x, centre y, width]`, for numbers the watch fills in itself.
- **place**: `[left, top]` of a picture.

**On every face**

| Option | What it is |
|---|---|
| `bg` | The glucose value: centre `x`, top `y` and `height` |
| `arrow`, `arrowSize` | Centre of the trend arrow, and its size |
| `delta`, `age` | Text: the change, and the age of the reading |
| `date` | Text |
| `chart` | `x`, `y`, `w`, `h`, and `clip`: how far from the centre of the screen it may reach, so that it stays inside a round edge |
| `themes` | The colours of each theme, as numbers. Winter's are skies |
| `zones` | Fixed tap areas: `rect` and `action`. The actions are listed in `zones.js` |
| `slots`, `choices`, `spotChoices` | Tap areas the wearer can change, and what they can be. The watch remembers the ids: never renumber them, and give a new choice the next free one |
| `smallHeight`, `pctHeight` | Heights of the small figures and battery figures, measured when they are drawn. Skeleton has no `pctHeight` |

**Optional parts**

| Option | What it is | Used by |
|---|---|---|
| `time` | The time in figures: `y`, digit width `w`, `colon` width, and whether it is `themed` | All but Skeleton |
| `weather`, `temperature` | Place of the icon; figure | All but Radar and Skeleton |
| `spots` | The two places that show what their slot is set to, steps and heart rate to start with. See `spot()` in `make_art.py` | Chrono, Glass, Aura, Curves, Dial |
| `stepRing`, `heartRing` | Arcs round them | Chrono |
| `watchText`, `phoneText` | The batteries: a figure and a text | All but Skeleton |
| `watchArc`, `phoneArc` | The batteries as arcs | Chrono, Glass, Dial |
| `batteryArt` | The batteries as pictures, with a number of `frames` | Winter |
| `gauge` | The batteries as two needles | Skeleton |
| `tirText`, `tirPrefix`, `tirArc` | Time in range: text, words before it, and arc | All but Winter; the arc not on Radar or Skeleton |
| `secondHand` | How far the seconds dot is from the centre | Chrono, Glass, Aura, Curves, Dial |
| `beam`, `secondsHub`, `front` | The moving seconds, its figures, and a picture that lies over it | Radar; Skeleton has `beam` only |
| `analog` | Clock hands: the `centre` they turn on, and the point in each picture that sits there | Skeleton |
| `letters`, `fonts` | Which texts are drawn with pictures of letters, as `[font, most characters]`, and those fonts | Radar, Skeleton |
| `scaleText` | The limits written at the ends of their lines | Radar |
| `sky` | `[hour, theme]`: the theme for each part of the day, in place of a colour tap | Winter |

**Insulin on board and reservoir**

| Option | What it is | Used by |
|---|---|---|
| `figures` | What a tap on the place for time in range goes through: `tir`, `iob`, `reservoir`. The face also needs a zone that runs `nextFigure` | Chrono, Glass, Aura, Curves, Dial, Radar |
| `badge` | With that, on a face with a small ring there: the place of `iob.png` or `reservoir.png`, which cover the ring and hold the name. Without it, the name is written before the figure | Chrono, Glass, Curves |
| `panel` | A list with insulin on board, change and age: rows at the heights in `two`, or in `three` while there is a value | Radar |
| `iobLine` | Text beside the date, which shortens to make room | Skeleton |

**Small changes of style**

| Option | What it does | Used by |
|---|---|---|
| `dateAccent`, `ageAccent`, `tirAccent` | Uses the theme's colour for that text | Winter; Glass and Winter; Aura and Dial |
| `phoneInk` | Uses the theme's dark `ink` for the phone battery | Winter |
| `moodArrows` | The arrow has the colour of the value: in range, low, high or old | Radar, Skeleton |
| `themedValue` | With that, a value in range has the theme's colour | Skeleton |
| `dayOnly`, `longDate` | A date without its month, or in full words | Skeleton; none |
| `shortAge` | "min", never "mins" | Skeleton |
| `wordSize`, `noDataSize` | Sizes of "HIGH" and "LOW", and of "No data" | Radar, Skeleton |
| `chartStyle` | The chart style to start with: 0 filled, 1 line, 2 dots | Radar, Skeleton |
| `plainChart` | No hours label, hour ticks or white dot | Radar |
| `lights` | The chart's line is a string of lights | Winter |
| `chartHours`, `limits` | Set to `False` to leave out the hours label, or the limit lines | Skeleton; Winter |

In the `make_*.py` scripts a layout also has settings for drawing the pictures, which are not passed on: `title`,
`appId`, `fonts` (in `make_art.py`, sizes), `timeFaded` and `weatherSize`.

## Sizes of screen

A round layout is always in pixels of a 466×466 screen. For a 480×480 watch, `designWidth` in `app.json` stays 466, and
`px()` turns each position into the watch's own pixels. **Pictures are not scaled by the watch**, so each size has
its own set. Without the right set, everything drifts down and to the right of the background.

- 466×466: target `gtr-4`, pictures in `assets/gtr-4`.
- 480×480: target `gtr-3-pro`, pictures in `assets/gtr-3-pro`. The target's name is only a name: it covers all the
  watches in `WATCHES_480` in `make_art.py`.

Every face has both of these. `make_art.py` draws the two sets for its faces. Radar, Skeleton and Winter draw only the 466 set, and
`enlarge()` in `make_art.py` makes the other from it, which is very slightly softer. To see a face at 480, assemble it with
`tools/build-variant.sh <face> assemble`, then call `render.draw("<face>", screen=480)` in `tools/draw/render.py`.

### Rectangular watches

Every face also has a rectangular design, in pixels of a 390×450 screen. It is a layout of its own, not the round one cropped,
and uses the same shared code. It is in `SQUARE_LAYOUTS` in `make_art.py`, or `SQUARE` in the scripts of Radar, Skeleton and Winter.

- target `gts-4`, pictures in `assets/gts-4`, for the watches in `WATCHES_390`. `square_background()` draws the backgrounds, and
  `build_square()` in the three other scripts;
- `square.js` and `layout-square.js`, beside the round face's `index.js` and `layout.js`;
- `chart` has no `clip`, and `time` has an `x`, its middle;
- `size` is the screen's, which the moving seconds and the needles need, and `chart.screen` is its width, for Winter's snow;
- the seconds dot goes round `secondCentre`, as it cannot follow the edge. Aura has `secondText`, small figures, instead, and
  Skeleton a thin hand on its clock. A tap near the edge of the screen switches them;
- Chrono's batteries are straight bars, `watchBar` and `phoneBar`, with `plainPercent` to leave out the % sign;
- Aura's ring for time in range follows the edge: `tirBorder`, drawn by `border.js`.

Battery icons and figures belong beside their gauge, where the face has one.

A spot offers figures first (`SPOT_FIGURES`, in both `make_art.py` and `face.js`), then apps, which are shown as an icon alone. Do
not offer what has a fixed place on the face, such as the watch's battery or the weather. Do offer what another spot shows, as the
wearer may want to move it. Check a new figure in the simulator: that the watch has one to give, and that a tap opens its app.

The Bip Max, 432×514, uses the same designs. It is drawn 390 wide and 464 high, 14 more than the others, in target `bip-max`,
with `tall.js` and `layout-tall.js`. Nothing is laid out twice: `SPREAD` (`TALL` in `make_art.py` for the faces there) says at which
heights the extra goes in, and `fit_square()` and `lower()` move everything below. So give any new height in a rectangular
background to `lower()`. `SQUARES` lists both screens.

In the watch's code, never write `px()` round a plain number. zeus works those out as it builds, and leaves them unscaled for a
watch it does not know, such as the Bip Max. Give the number a name, or take it from the layout.

To see it, assemble the face and call `render.draw("glass", screen=390)`. `tools/check_faces.py` checks both designs.

In the shared code, put every position and size through `px()`. The exception is `chart.js`, which changes its box
to the watch's pixels at the start and works in those.

One `.zab` holds every size, each built for the kinds of processor its watches have, and the watch gets the one that suits it. A preview code
holds only one, so there are seven to choose from:

    tools/build-variant.sh glass preview              # 466x466
    tools/build-variant.sh glass preview 480          # 480x480
    tools/build-variant.sh glass preview 480-older    # Balance, Cheetah Pro and GTR 3 Pro
    tools/build-variant.sh glass preview 390          # Active 2 (square) and Bip 6
    tools/build-variant.sh glass preview 390-older    # GTS 3, GTS 4 and Cheetah (square)
    tools/build-variant.sh glass preview 390-active   # Active
    tools/build-variant.sh glass preview 432          # Bip Max

The GTR 4 is in the `.zab` but has no preview code.

## Checking a change without a watch

`node tools/check_data.mjs` checks how readings reach a face, with stand-ins for the watch, its files and the phone. Run it after a change
to `utils/watchdrip/` or to the insulin figure. The drawings below use made-up readings in place of that code, so they do not test it.

`tools/draw/run.mjs` runs a face with stand-ins for the watch, and `render.py` draws what it shows. The settings at
the top of `run.mjs` choose the screen, chart style, always-on display, insulin on board, taps and so on. After a change to shared
code, the other faces should still draw as they did.

## Updating a listing on watchdrip.org

1. Make the files: `zeus build` each face, then `zeus prune --ip` to take out what the site does not need. Draw the pictures with
   `tools/draw-listing-pictures.sh <folder>`.
2. On the listing's own edit page, remove the old `.zab` under "Watchface Zab file", choose **Add File** there and upload the new one.
   A `.zab` uploaded through the media library instead cannot be read by the site: the version, watches and install code vanish from
   the page.
3. Set the picture as the featured image. Pictures may be uploaded either way.
4. Update, then look at the public page: it should show the new version, the watches and a code. Try one listing before the rest.

Use stills, not GIFs. The home page shows every face at once, and moving pictures were too much together.
