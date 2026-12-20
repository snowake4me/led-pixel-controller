# Measurements

Field measurements for the retrofit parts. Millimeters unless noted. `TBD` means not yet measured.
Source list: "Needed before design starts" in `docs/runbook.md`.

## Rail and post (Mount v8)

| Item | Value | Date measured | Notes |
| --- | --- | --- | --- |
| Rail cap width at the mount position | 138 | 2026-12-06 | |
| Rail cap width, other points near the post | 138.19, 139.51 | 2026-12-06 | Range 138.0 to 139.5; lips must clear 139.5 |
| Rail cap thickness | 38.16, 38.12 | 2026-12-06 | Nominal 2x6 (38 x 140) |
| Rail cap top profile | Flat, possibly slightly rounded | 2026-12-06 | |
| Under the cap beside the post | Nothing | 2026-12-06 | Straps have a clear path either side of the post |
| Post width (along the rail) | 38.65, 38.5 | 2026-12-06 | Straps pass either side of it |
| Post depth (across the rail) | 139.5 | 2026-12-06 | Same as the rail width |
| Spoke nut pocket, as printed (v8 test piece, ABS) | 7.65 x 13.4 | 2026-12-09 | Modeled 7.6 x 13.4: open rectangular pockets print true, unlike round holes (0.3 to 0.4 small) |
| Nut plug v1, as printed (95A TPU) | 8.0 x 13.5 (7.94 to 8.1, 13.45 to 13.64) | 2026-12-09 | Modeled 7.9 x 13.7. Would not go into the pocket |
| Nut plug v2 fit (95A TPU, 2 walls, 20% gyroid) | Ribs 0.2 grip per side | 2026-12-09 | Slides in by hand, holds firm, comes out with a fingernail under the flange. Nut has a little play, held down. Keep RIB_GRIP 0.2 |

## Tree

| Item | Value | Date measured | Notes |
| --- | --- | --- | --- |
| Tree height | 68 in (1727) | 2026-12-07 | Bottom of the socket (plate top of the v7 mount) to the tip of the top upright stem, all 3 sections assembled, branches not spread. Sold as 6 ft (1829). The top stem is flimsy and must carry no load |
| Base diameter (widest branch spread) | about 36 in (914), tip to tip | 2026-12-06 | Tape across the bottom section's branches; Billy calls it an inch or two optimistic, so 865 to 915 |
| Trunk diameter at the mount | 19.5 bare tube; 20 over the tinsel wrap | 2026-12-06 | Bottom section. The wrap adds only about 0.5 |
| Trunk diameter at the top | TBD | | Smaller than the bottom. The trunk is 3 sections (confirmed 2026-12-07) that step down in diameter going up; 20 applies to the bottom section only. Measure each section |
| Hex collar across flats | 60.6, 60.85, 60.9 | 2026-12-06 | v7 socket is modeled at 62.0 (confirmed in the STEP) |
| Hex collar height | 70 | 2026-12-06 | v7 socket is 60 deep, so 10 stands proud |
| v7 socket across flats, as printed | TBD | | At the mouth and as deep as calipers reach |

### v7 fit check, 2026-12-06

- Very snug. Hard to start, went about half way down, then moved in small jumps.
- On extraction the tree's central tube pulled out of the collar before the collar left the socket. The collar-to-tube joint is a friction fit and is weaker than a tight socket.
- The modeled clearance is 1.1 to 1.4 on the flats, which should slide freely. The printed socket is therefore smaller than modeled, or no longer straight.
- The mount sat in a storage bin in the back yard through summer 2026, including very hot days. Heat distortion is suspected, not confirmed.
- Standing water has been found in the socket at teardown in past seasons.

## Pixels and cabling

| Item | Value | Date measured | Notes |
| --- | --- | --- | --- |
| Wire length between pixels (Alitove) | about 3 in (76) | 2026-12-06 | Center to center, by tape, hard to measure exactly. 25 pixels per leg gives about 1,870 of wire from the crown fold to the last pixel. A direct measurement from pixel 1 to pixel 25 would confirm it |
| Bullet body length | 33.05 | 2026-12-07 | |
| Bullet diameter at the wire end | 11.45 | 2026-12-07 | Must not pass through a crown notch |
| Wire between pixels | Two flat 3-conductor ribbons leave the back of each bullet | 2026-12-07 | One ribbon: about 6.44 wide, 1.6 thick. Both stacked: 3.28 thick |
| Pixel spacing by caliper | about 78.4 | 2026-12-07 | Center to center between two LEDs. Billy trusts the 3 in tape reading more. Either value works for the crown: the bullets hang 13 to 14 below its plate |
| CAT6 bundle diameter at the base | TBD | | 7 cables, one per string (corrected 2026-12-07; no far-end power injection); sizes the cable clamp |

## Electrical and software

| Item | Value | Date checked | Notes |
| --- | --- | --- | --- |
| Power supply model and rating | Mean Well LRS-100-5: 5 V, 18 A, 90 W | 2026-12-12 | From the September 2020 order record, not read off the unit. Bought with the first five Alitove strings (5 V, 12 mm, 50 per string, IP68); strings 6 and 7 came from a 10-pack ordered 2020-12-11 (same Alitove listing family, 500 pixels), which fits string 6 hanging shorter. The other eight strings of that pack have not been located |
| xLights tree model settings | TBD | | Strings, nodes per string, strands, start corner |

## Mount hardware on hand

| Item | Value | Notes |
| --- | --- | --- |
| Mast pipe | 3/4 in Schedule 40 PVC | Read off the pipe 2026-12-06. Nominal size: 26.67 outside diameter, 20.93 inside, 2.87 wall; not calipered. Several 10 ft sections on hand. The mast seats in the mount, so its outside diameter is a Mount v8 input |
| Ring spokes | 5/16"-18 zinc-plated threaded rod, three 3 ft lengths cut in half | Home Depot, Everbilt model 2302, $4.70 each (seen 2026-12-06, ordered for store pickup 2026-12-07). Six spokes of about 457. Needs 24 5/16"-18 hex nuts. Nut measured 2026-12-07: 12.5 across flats (12.45 to 12.55); the pockets stay sized for 13.0 so M8 also fits, and the test piece held the nut square. The hub also accepts M8 |
| Ring tube | 1/2 in white PEX-B, one 10 ft stick | Home Depot, Apollo model APPW1012, $4.73 (seen 2026-12-07, ordered for store pickup 2026-12-07). Outside diameter measured 2026-12-07: 15.75 to 16.35 depending on orientation (slightly oval), 16.05 used. The stick is used uncut: ring about 970 across, one joint |
| Print material | ASA | Decided 2026-12-06, for UV resistance |
| Straps | 1 in x 5 ft cam buckle lashing straps, 4-pack | Ordered 2026-12-06. Two used on the mount, two spare. Carbon steel buckles. Slots and tunnels are 28 wide |
| Cross-bolts | M6 x 100 socket-head cap screws, 304 stainless | Final, 2026-12-06. Ordered with M6 nyloc nuts and 12 mm washers, arriving 2026-12-08. Two needed. Driven with a 5 mm hex key. A switch to 1/4 in was considered and dropped the same day |

## Reference files

| File | Status |
| --- | --- |
| `docs/runbook.md` | In repo |
| `hardware/reference/TreeMount-v7.step` | In repo |
| `hardware/reference/TreeMount-v7.f3d` | In repo |
| Photo of the mount on the rail | `docs/images/mount-on-rail.jpg` |
