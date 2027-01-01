# To do

## Add the missing watches (2.3.1)

These watches are in Zepp's device list but not in the packages, so the install codes may not work on them. They have
the same two screen sizes as the others, so no new pictures are needed.

| Watch | Screen | Processor | Device numbers |
|---|---|---|---|
| T-Rex Dual Solar | 466×466 | ZPS | 11403520, 11403521 |
| Active 2 (round), model A2552 | 466×466 | ZPS | 10617091 |
| Balance 3 Ti | 480×480 | ZPS | 11145472, 11145473, 11145475 |
| Cheetah Pro Kelvin Kiptum | 480×480 | NXP | 8126727 |
| "GTR 4 new" | 480×480 | NXP | 9437441 |

- [ ] Add them to `WATCHES` and `WATCHES_480` in `variants/common/make_art.py`, raise the version and run the generators.
- [ ] Add the two NXP ones to `OLDER` in `tools/build-variant.sh`, so that previews go to the right watches.
- [ ] Add them to the menu, the list of watches and the code headings in `docs/index.html`, and to the list in `README.md`.
      Keep "GTR 4 new" apart from GTR 4: its screen is 480×480, so it needs a different code.
- [ ] Name these in the menu too. They are already supported: Active 2 Premium, Balance 2 XT, GTR 4 Limited Edition and
      GTR 3 Pro Limited Edition.
- [ ] Check that every number is in the built packages. zeus leaves out any that Zepp's list does not have, as it does
      with 9961728 and 9961729 (Cheetah 2 Ultra).
- [ ] Run `tools/release.py`, then update the listings on watchdrip.org.
- [ ] Say in the release notes that this version has the fix for the GTS 3 crash, which came when the chart style was
      tapped or the seconds were turned back on (`buildZones()` in `face.js`).

## Confirm a 480×480 watch

- [ ] Nobody has confirmed a face on one yet. When someone does, change the notes that say so in `README.md`,
      `docs/index.html` and the watchdrip.org descriptions.

## Support rectangular watches

Each face gets a rectangular design of its own that looks good and uses the whole screen where that helps, such as with a
bigger chart. The round design is not to be squeezed or cropped to fit. 390×450 comes first, as it has the most watches,
then the Bip Max.

| Screen | Watches |
|---|---|
| 390×450 | GTS 3, GTS 4, Active, Active 2 (square), Bip 6, Cheetah (square) |
| 432×514 | Bip Max (11206915) |

A Bip Max user and a Bip 6 user have installed the round faces, and the glucose, date and chart can be read. In Zepp's
simulator the round Glass 2.3.0 runs on both sizes, but its pictures run off the right edge and no longer line up with
the figures. On the Bip Max it also leaves a black strip at the foot.

- [ ] Check the chart and the taps on a real GTR 3 Pro. In the simulator the face's timers never run there, so the chart
      stays empty and this could not be tested.
- [ ] Make the edit screen's pictures for each size too. A Bip Max user reports that the shortcuts cannot be chosen. In the
      simulator they can, on the Bip Max and the Bip 6, but the icons are missing and the screen is nearly black, so it looks
      disabled. The frames scale to the screen and the pictures do not. The round Active 2 shows it properly.
- [ ] Check the seconds dot on a real GTS 3. In the simulator, once switched off and on again it stays at the top.
- [x] Design every face for 390×450 and agree the looks.
- [x] Build all eight for 390×450.
- [ ] Ask the Bip 6 user whether the right edge of the watch is black. They say Glass looks great, but in the picture they
      sent, the face is 380 pixels wide with a black strip of 10 beside it. That may only be how the picture was taken.
- [x] Build all eight for 432×514.
- [ ] Check the edit screen on a real Bip Max. In the simulator the watch's face chooser is only 390 pixels wide, so the right
      edge is cut off, whatever the face does. Every shortcut can still be chosen.
- [x] Show what is chosen for the steps and heart rate areas on the face, not only open it. A Bip 6 user expected that.
- [ ] At the next release, say so in `README.md` and `docs/index.html`, which still have "only what a tap opens", with the new
      choices: calories, distance, stress, blood oxygen and PAI. Battery and weather are no longer offered for those two areas.
      Draw all the pictures again.
- [ ] Try the Battery shortcut, still offered for the other areas, on a real watch. In the simulator it opens nothing.
- [ ] Add the 390×450 watches to the web page. They need three more codes for each face, as they have three kinds of
      processor: Active 2 (square) and Bip 6; GTS 3, GTS 4 and Cheetah (square); Active. The Bip Max needs one more.
- [ ] Check that watchdrip.org takes the bigger files: 10 to 12 MB, but 18 for Radar and 28 for Skeleton.
- [ ] Check on a real GTS 3 that the shortcuts can be chosen. In the simulator its face chooser does not respond at all.
- [ ] Test on a real watch of each size. The GTS 3 has the oldest Zepp OS of these (1.0), so check that one too.
