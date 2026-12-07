# FadeCandy tree: runbook and retrofit brief

Written 2026-12-06 (updated the same day after the repo merge and mount review) from the `snowake4me/led-pixel-controller` repo, Billy's balena forum threads, and a design discussion. Items marked **(check)** have not been confirmed on the hardware.

## What it is

A fake tree on the front deck railing carrying addressable pixels, viewed in the round: from the living room, the deck, the stairs, the street, and the hill.

| Item | Value |
|---|---|
| Pixels | Alitove 5V WS2811 bullets, 50 per string |
| Strings | 7 (350 pixels) |
| Grid | 14 columns x 25 rows, 360 degrees, about 25.7 degrees between columns |
| Stringing today | Each string starts at the peak, runs down one column and back up the next |
| Controller | FadeCandy board, 8 outputs (64 pixels max each), outputs 0-6 in use, output 7 free |
| Computer | Raspberry Pi 3 (armv7hf) in the balena fleet `fadecandy`, online and operational on 2026-12-06 |
| Power | Mean Well 5V supply **(check model and rating)**, inline fuse added Dec 2022 |
| Cabling | CAT6 extensions with JST SM connectors, one per string (7 total), carrying data and power to the first pixel. No power injection at the far end; each feed powers 50 pixels |
| Mount | Custom 3D-printed deck-rail mount, TreeMount v7 (Fusion 360), replaces the tree's three legs. Details below. |

## Repo

- Local clone: `~/code/led/led-pixel-controller` on the MacBook.
- **`master` is now the seven-string build.** On 2026-12-06 upstream's last commits were merged into `output-channel` and `master` was fast-forwarded to it (commit `b74990b`). Before that date `master` was stock upstream (5 strings).
- **`retrofit`** is the working branch for the mount, frame parts, this runbook, and the flip.
- The device runs release **0.1.4**, built from `output-channel` before the merge. The repo is at 0.1.5, which has not been pushed to balena. Pushing will also change the hostname to `led-pixel-controller.local`.
- `balena.yml` sets timer on at 16:20, off at 00:00, preset `rainbowrain`, time zone America/Los_Angeles. These may only apply when a fleet is first created; the live values are the fleet variables in the dashboard **(check)**.
- `fcserver/server.json`: one map line per string, OPC channel 1, 50 pixels on each FadeCandy output.
- `artnet/src/artnet-server_fc.py`: Art-Net to OPC bridge. Holds `gridarray` (which pixel is at each row and column), grid size, and the universe split.
- `glediator/presets/*.gled`: Glediator scenes, each with an embedded pixel patch. These are still patched 10 wide.
- `glediator/scripts/gled_patch_generator.py`: generates that patch.
- `snowake4me/fpp` is an unmodified fork of upstream Falcon Player. It holds no tree config.

## Control path 1: xLights (the one in use)

xLights on the Mac sends OPC straight to the FadeCandy server on the Pi. Glediator and the Art-Net bridge are not involved.

1. `server.json` must use OPC channel **1** on every map line. xLights cannot send on channel 0.
2. xLights: Controllers tab, Add Ethernet, protocol **OPC**.
3. IP address of the Pi, **with no port**. Adding `:7890` breaks it.
4. Message Data Size = pixels x 3 = **1050** for 350 pixels.
5. Verify with Tools, Test.

The tree layout (columns, rows, start corner) lives in the xLights model **(check current model settings)**.

## Control path 2: Glediator (original, out of the box)

Glediator (reached over VNC) sends Art-Net to the bridge, the bridge maps the grid to pixels and sends OPC to the FadeCandy server.

- After the channel change, the bridge needs `client.put_pixels(self.pixels, 1)`. This is already in the repo.
- Presets are chosen with the `PATTERN_PRESET` device variable. `start.sh` copies the preset over Glediator's working file on every start, so patch changes made by hand over VNC do not survive a restart.
- Timer: `ENABLE_TIMER`, `TIMER_ON`, `TIMER_OFF` in cron format. Times are UTC unless `TZ` is set.
- The timer starts Glediator output on the same OPC channel xLights uses. Turn the timer off, or stop Glediator output, while running xLights shows.

## Each-winter startup checklist

1. Inspect every JST connector on the CAT6 extensions for corrosion or water before applying power. A shorted extension killed two power supplies in the 2022 season.
2. Confirm the fuse is fitted.
3. Power up. Open `http://<pi-ip>:7890` and use the test pattern dropdown. If pixels light, hardware and the FadeCandy server are fine.
4. Check the release in the balena dashboard before pushing anything. Do not update balenaOS or rebuild mid-season: the images date from 2020 and the bridge is Python 2, so a rebuild may fail.
5. In xLights, check the controller entry against the settings above, then Tools, Test.

## Existing mount (TreeMount v7)

Measured from `TreeMount.step`, in millimetres.

| Feature | Dimension |
|---|---|
| Flange | 160 x 160, 10 thick |
| Block | 100 x 100, 60 tall above the flange |
| Hex socket | 62 across flats, 60 deep, blind (solid 10 floor) |
| Screw holes | 4 x 8 diameter, about 136.4 to 137.0 apart, slightly irregular |

- The hex matches the tree's own hexagonal base collar (60.6 to 60.9 across flats, 70 tall). The fit was reasonable when printed. On 2026-12-06 it was very tight, probably heat distortion from summer storage outdoors (not confirmed). See `hardware/measurements.md`.
- It sits on the deck handrail cap (believed 2x6, **check**) directly over a post, held by zip ties through the holes and around the rail. Installed fresh each season.
- A zip tie failed in heavy wind some years ago and the tree hung from its CAT6 cables.

## Known issues

- **Glediator cannot address 350 pixels as configured.** The patch generator allows 170 pixels per universe and 2 universes (340 total), and the bridge splits universes on whole rows that no longer fit. Fix needs 3 universes, a reworked split, and regenerated presets. Only matters if Glediator presets are used. Not confirmed on hardware.
- **JST SM connectors are not weather rated.** They are the known failure point.
- **Power supply headroom (check).** 350 pixels at full white is about 21 A at 5V by the usual 60 mA per pixel figure.
- **Falcon Player in a container was never finished.** The build stalled on VLC in 2020.

## Retrofit plan

Goal: a 3D-printed frame that fixes column alignment, pixel aim, bunching at the peak, and droop at the base, and adds about a foot of height without a new tree.

### Decided

- Keep the 360 degree layout.
- **Flip the fold.** Hang each string as an inverted V: up one column, over the crown, down the next. Both ends of every string land at the base: the fed end with its CAT6 termination (7 total) and the free end. The peak carries only 7 folds of pixel wire.
- Design work happens in the existing repo with Claude Code. No new repo.
- Keep the CAT6 harness for now.

### Parts to design

- **Crown** at the peak with a slot per fold (7 now, 8 if a string is added).
- **Base ring** with 14 evenly spaced tie-off points and strain relief for the string ends.
- **Center mast** alongside the trunk to carry the crown and set the height.
- **Pixel holders** (strips or clips with 12 mm holes) that fix row spacing and point each bullet radially outward.
- **Mount v8**: new design. Keep the 62 mm hex. Add side lips that hug both faces of the rail, strap slots low on the lips (straps pass either side of the post), a drain hole in the socket floor, fillets at the block and lip corners, a cross-bolt to retain the trunk, a cable clamp with strain relief, and a tether point. Symmetric hole pattern; there are no holes in the rail to match.
- **Connector shelter** at the base so the JSTs are out of the rain, or replacement of the JSTs with weather-resistant connectors.

Make column count, tree height, ring diameters, row pitch, and hole size parameters.

### Phasing for the 2026 season

1. Mount v8 first. It is fully specified apart from rail measurements.
2. Crown, base ring hardware, mast socket, and the flip.
3. Pixel holders later; they are the largest print job.

Buy the long parts and print the joints: conduit or PVC for the mast, a PEX hoop for the base ring. A printed ring would exceed the X1C's 256 mm bed.

### Software change for the flip

- xLights path: change the tree model's start corner from top to bottom.
- Glediator path: reverse the rows of `gridarray` by adding one line after the table:
  `gridarray = [gridarray[0]] + gridarray[:0:-1]`
  Checked on the table logic only, not on hardware.

### Needed before design starts

- Tree height and base diameter.
- Wire length between pixels on the Alitove strings.
- Rail width at several points, rail thickness, and what sits under the rail cap beside the post.
- Trunk diameter at the top and at the mount.
- Power supply model and the current xLights model settings.
- Files to add to the repo: this runbook, `TreeMount.step`, `TreeMount.f3d`, and the photo of the mount on the rail.

## Related: first xLights prop

Planned separately: the 30 inch lollipop spinner from MakerWorld (150 bullet pixels, 20 in the stem and 130 in a spiral head, custom xLights model). Mega tree deferred to the off season.

## Sources

- Repo: https://github.com/snowake4me/led-pixel-controller (branch `output-channel`)
- https://forums.balena.io/t/build-festive-lighting-for-the-holidays-with-balena-christmas-lights-2020/190940 (posts 26, 33, 51, 54, 60, 69, 72)
- https://forums.balena.io/t/fadecandy-raspberry-pi-balena-and-250-led-holiday-lighting-woes/218610
- https://forums.balena.io/t/we-need-your-xmas-balena-projects/350195 (posts 11-13)
- https://forums.balena.io/t/building-container-for-balena/229190
- https://blog.balena.io/control-your-christmas-tree-a-raspberry-pi-powered-rgb-led-matrix-v2/
