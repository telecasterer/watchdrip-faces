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

## Confirm a 480×480 watch

- [ ] Nobody has confirmed a face on one yet. When someone does, change the notes that say so in `README.md`,
      `docs/index.html` and the watchdrip.org descriptions.
