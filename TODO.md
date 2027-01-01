# To do

## Publish 2.4.0

Everything is built: packages, codes, web page, README and `CHANGELOG.md`. It has the missing watches, such as the T-Rex Dual Solar.

- [ ] Push, then check the web page and install a face from it.
- [ ] Update the seven listings on watchdrip.org, with their descriptions and a picture of both shapes. Skeleton is held back.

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
- [ ] Try the Battery shortcut, still offered for the other areas, on a real watch. In the simulator it opens nothing.
- [ ] Check that watchdrip.org takes the bigger files: 10 to 12 MB, but 18 for Radar and 28 for Skeleton.
- [ ] Check on a real GTS 3 that the shortcuts can be chosen. In the simulator its face chooser does not respond at all.
- [ ] Test on a real watch of each size. The GTS 3 has the oldest Zepp OS of these (1.0), so check that one too.
