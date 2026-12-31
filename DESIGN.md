# Design guide for the faces

What every face should meet before it is shared. `python3 tools/check_faces.py` measures the rules marked
**(checked)**; the rest need an eye, and a watch.

A face is read in a second or two, often while moving, and by someone who may be low. In order: **can it be read,
can it be used, does it look good.** When these conflict, the earlier one wins.

## 1. Taps

**Choose the taps to suit the face.** Do not give every face the same dozen.

- Each face has a purpose, written down in the table below. A tap earns its place if someone using the face for that
  purpose would want it often.
- A tap opens more about what it sits on: steps opens steps, heart rate opens heart rate. If the link would have to
  be explained, look for a better one.
- No tap opens WatchDrip+: the face already shows what it has to say.
- The same thing does the same job on every face that has it, unless the table says why not.
- At most 8 taps, not counting the outer edge **(checked)**. Drop the least useful before making any smaller.

**Make them easy to hit.**

- Aim for 88 px or more both ways; never under 64 **(checked)**. On the Active 3 Premium 88 px is 6.3 mm, Android's
  40dp minimum for watches. Its usual recommendation, 48dp, is 106 px. A 72x80 area proved hard to hit in use.
- The area may be bigger than what is drawn: let it fill the empty space around it.
- Areas never overlap **(checked)**. Keep the ones used most away from each other.
- Where the watch's edit screen allows it, let people change what a tap opens. Choose the starting set with as
  much care: many will never change it. Switches that act on the face itself stay fixed. The watch shows no button
  for leaving its edit screen, so the face says how there. On the Active 3 Premium
  either button on the right saves.
- The outer edge is the easiest target of all. It is kept for one thing: seconds on or off.

**Make them safe and clear.**

- Every switch shows at once that it worked, and the same tap undoes it.
- Choices are remembered. Anything that uses a lot of battery turns itself off.
- A stray tap must never lose anything or hide the glucose.
- A tap for something not every watch has must do no harm where it is missing.

## 2. Reading it

- Glucose is the first thing the eye lands on, then the trend and its age. Time comes next, then the rest.
- Nothing moving or decorative passes behind or over the glucose.
- Colour has one meaning: orange is high, red is low or a warning, grey is old. Themes never use these for
  anything else, and colour is never the only sign: an old reading also shows its age.
- Text is 22 px or more, and drawn figures 15 px tall or more **(checked)**. 22 px is Zepp's minimum. The checker
  cannot see words drawn into a background, such as the "TIR" labels, so check those by eye. When there is room to
  spare, give it to the small text: the big figures are already easy to read.
- Contrast with the background is 4.5 or more, and never under 3, in every theme **(checked)**.
- Test with the longest values: `289`, `+23`, `10.2`, `100%`, `12 mins`, `HIGH`, "No data", with and without
  insulin on board.

## 3. Looks

- One idea per face, carried through: shapes, lettering and lines belong together.
- Draw detail that looks like an instrument (ticks, rings) in full or not at all. Simplified, it looks unfinished.
- Decoration stays dimmer than data.
- Leave space round the main figures. If it is crowded, take something out.
- Pictures that stand side by side stand on the same line, such as Winter's fire and mug.
- Line things up on shared centres and baselines, and keep everything inside the round edge.
- Nothing is shown that means nothing, such as invented status text or a scale that is not true.

## 4. Battery

- Dark backgrounds. Anything that moves every second can be turned off.
- Remove what is switched off; do not just hide it.
- Always-on display: black background, no seconds, 10% of the screen lit at most **(checked)**; this is Zepp's limit.
- A figure the watch cannot give shows `--`, not a blank.
- Say "may save battery" unless it has been measured.

## 5. What each face is for

The taps each face starts with. The wearer can change all but the chart style and colour. Every face also has its
outer edge for the seconds, except Winter. The glucose has nothing of its own to open, so where it is a tap it has
the workout, timer or alarm. The chart
is two taps, side by side on every face: its left half changes the colour and its right half the chart style. Winter's
is one, as its sky sets the colours.

| Face | For | Taps |
|---|---|---|
| Chrono | Training and timing | timer, cycling, steps, heart rate, chart style, colour, TIR/IOB/reservoir |
| Glass | Everyday, a bit of everything | alarm, weather, timer, steps, heart rate, chart style, colour, TIR/IOB/reservoir |
| Aura | Glucose above all | alarm, timer, steps, heart rate, chart style, colour, TIR/IOB/reservoir |
| Curves | Planning the day | calendar, weather, alarm, steps, heart rate, chart style, colour, TIR/IOB/reservoir |
| Dial | Health at a glance | heart rate, steps, alarm, timer, chart style, colour, TIR/IOB/reservoir |
| Winter | Days out in the cold | weather, alarm, timer, battery, chart style |
| Radar | Outdoors | compass, barometer, cycling, timer, chart style, colour, TIR/reservoir |
| Skeleton | A mechanical watch to look at | timer, battery, compass, cycling, chart style, colour |

## 6. Zepp versions

Zepp OS and its API change often, and the watches we support run different versions.

- Faces are built for API 1.0. Before using anything new, find it on the 1.0 pages of Zepp's documentation as well as
  the current ones. If it is only in a later version, give older watches something sensible instead.
- The version of Zepp OS on a watch is not the API version a face is built for.
- Screen names such as `CompassScreen` are not documented and may change. Test each after a watch update.
- Say which watch and which Zepp OS version something was tried on.

## 7. Before sharing a face

1. `python3 tools/check_faces.py <face>` has no MUST lines.
2. Look at it drawn with the longest values, in every theme, with old and missing readings.
3. On the watch: every tap, first try, with the watch on the wrist; seconds on and off; the screen off and on again;
   the always-on display; a day of ordinary wear.
4. Changes to shared code: the other faces still draw as they did.

## Sources

Zepp: [watchface design](https://docs.zepp.com/docs/designs/customization/watchface/),
[specification](https://docs.zepp.com/docs/watchface/specification/).
Android: [watch accessibility](https://developer.android.com/training/wearables/accessibility).
Contrast: [WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
Zepp gives no size for taps, so those come from Android and from use. The limits of 64 px and 8 taps are our own.
