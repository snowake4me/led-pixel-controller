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
| Power | Mean Well LRS-100-5 (5 V, 18 A, 90 W, per the 2020 order record), inline fuse added Dec 2022 |
| Cabling | CAT6 extensions with JST SM connectors, one per string (7 total), carrying data and power to the first pixel. No power injection at the far end; each feed powers 50 pixels |
| Mount | Custom 3D-printed deck-rail mount, TreeMount v7 (Fusion 360), replaces the tree's three legs. Details below. |

## Repo

- Local clone: `~/code/led/led-pixel-controller` on the MacBook.
- **`master` is now the seven-string build.** On 2026-12-06 upstream's last commits were merged into `output-channel` and `master` was fast-forwarded to it (commit `b74990b`). Before that date `master` was stock upstream (5 strings). On 2026-12-19 the `retrofit` branch (the 2026 frame, the flip and the 14-column fix) was merged and the default branch was renamed from `master` to `main`. Upstream (`chrisys/led-pixel-controller`) still uses `master`.
- **`retrofit`** is the working branch for the mount, frame parts, this runbook, and the flip.
- The device runs release **0.1.4**, built from `output-channel` before the merge. The repo is at 0.1.5, which has not been pushed to balena. Pushing will also change the hostname to `led-pixel-controller.local`.
- `balena.yml` sets timer on at 16:20, off at 00:00, preset `rainbowrain`, time zone America/Los_Angeles. These may only apply when a fleet is first created; the live values are the fleet variables in the dashboard **(check)**.
- `fcserver/server.json`: one map line per string, OPC channel 1, 50 pixels on each FadeCandy output.
- `artnet/src/artnet-server_fc.py`: Art-Net to OPC bridge. Holds `gridarray` (which pixel is at each row and column), grid size, and the universe split.
- `glediator/presets/*.gled`: Glediator scenes, each with an embedded pixel patch (14 wide, 3 universes since 2026-12-10).
- `glediator/scripts/gled_patch_generator.py`: generates that patch. `update_preset_patch.py` beside it rewrites the patch inside every preset.
- `snowake4me/fpp` is an unmodified fork of upstream Falcon Player. It holds no tree config.

## Control path 1: xLights (the one in use)

xLights on the Mac sends OPC straight to the FadeCandy server on the Pi. Glediator and the Art-Net bridge are not involved.

1. `server.json` must use OPC channel **1** on every map line. xLights cannot send on channel 0.
2. xLights: Controllers tab, Add Ethernet, protocol **OPC**.
3. IP address of the Pi, **with no port**. Adding `:7890` breaks it.
4. Message Data Size = pixels x 3 = **1050** for 350 pixels.
5. Verify with Tools, Test.

The tree layout lives in the xLights model, which is kept in the separate repo `snowake-xlights-shows`
(local `~/code/led/xLights/snowake-xlights-shows`, show folder `show/`). As of 2026-12-12 the model is
`Mod-Tree`: Tree 360, 7 strings, 50 nodes per string, 2 strands per string, start Bottom, direction Left,
start channel 1 on the `FadeCandy` controller. It has to match how the strings are hung: string 0 at the
back, strings 0 to 6 going left to right as seen from outside, each string's input leg on the left.
The direction setting has not yet been checked on the tree.

## Control path 2: Glediator (original, out of the box)

Glediator (reached over VNC) sends Art-Net to the bridge, the bridge maps the grid to pixels and sends OPC to the FadeCandy server.

- After the channel change, the bridge needs `client.put_pixels(self.pixels, 1)`. This is already in the repo.
- Presets are chosen with the `PATTERN_PRESET` device variable. `start.sh` copies the preset over Glediator's working file on every start, so patch changes made by hand over VNC do not survive a restart.
- Timer: `ENABLE_TIMER`, `TIMER_ON`, `TIMER_OFF` in cron format. Times are UTC unless `TZ` is set.
- The timer starts Glediator output on the same OPC channel xLights uses. Turn the timer off, or stop Glediator output, while running xLights shows.

## Deploying to the Pi (balena)

Written 2026-12-10 from balena's CLI reference (v26). The draft push, pin, finalize and track-fleet steps have all been run (2026-12-10 to 2026-12-12) and work as described; the rollback step has not been needed. Tip: add ` 2>&1 | tee /tmp/balena-push.log` to the push so the whole log is kept.

Git and balena are separate. `git push` only updates GitHub. `balena push` sends the working folder (whatever is on disk, committed or not) to balena's cloud builder, which builds the four containers and makes a release for the fleet. `.dockerignore` keeps `docs/` and `hardware/` out of the upload.

**The fleet, from the dashboard on 2026-12-10**

| Item | Value |
|---|---|
| Fleet | `fadecandy` (slug `snowake4me/fadecandy`), armv7hf, created 2020-12-05 |
| Device | `PiCandy`, UUID `30f289f`, balenaOS 2.115.1+rev3, operational |
| Release on the device | 0.1.4 (current and target), built 2021-12-12, commit `45f508c5b3bf90b5964298bf0742c733`. This is the rollback target |
| Release policy | Track latest: a normal (non-draft) push goes to the Pi as soon as it builds |
| Releases kept | 15, back to 0.0.0+rev9 |

**One-time setup**

1. Install the current balena CLI: download the macOS `-installer.pkg` from the balena-cli releases page on GitHub and run it. Version 15.0.0 had expired and refused to run; 26.1.1 was installed on 2026-12-10.
2. `balena version`, then `balena login`.
3. `balena fleet list` (expect `fadecandy`) and `balena device list --fleet fadecandy` (expect `PiCandy`, `30f289f`).

**Each deploy**

1. Commit the change on the working branch first, so the release matches a commit.
2. Note the release the device runs now: `balena release list fadecandy`, or the device page in the dashboard. This is the rollback target.
3. From the repo root: `balena push fadecandy --draft`. A draft release is built but no device moves to it. (flag confirmed in CLI 26.1.1)
4. If the build fails, nothing has changed on the Pi. Read the build log and fix.
5. If it builds, move the one device onto it: `balena device pin <uuid> <new release commit>`. Watch the device page until all four services are running, then test (fcserver page on port 7890, then Glediator over VNC).
6. Good: `balena release finalize <new release commit>`, then `balena device track-fleet <uuid>`.
7. Bad: `balena device pin <uuid> <old release commit>`. The Pi downloads the old images again and returns to where it was.

**Why the draft and pin steps**

- The images date from 2020. The Art-Net bridge builds on a Python 2 base image and installs `python-twisted` with apt; either may no longer be available, which fails the build (harmless).
- The fcserver base image (`balenalib/raspberry-pi`) is newer than the one 0.1.4 was built on, and the fcserver program is a 2013-era binary that needs the image's system libraries. If the container crash-loops, pin back.
- A push from this repo also carries everything else that changed since the device's release (0.1.4), including the hostname change to `led-pixel-controller.local`.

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

- **fcserver no longer downloads its program (fixed in the repo 2026-12-10).** The build used to fetch `fcserver-rpi` from `github.com/scanlime/fadecandy`, which now returns 404; `curl -OL` has no failure check, so a push would have built "successfully" with an error page in place of the program and left the tree dark. The working binary was copied off the Pi (release 0.1.4, 172,892 bytes, sha256 `a3efacd6...7a6fb7`) and committed as `fcserver/fcserver-rpi`. The Dockerfile now copies it and checks the checksum. The Pi's `server.json` was compared with the repo's on the same day: identical. Not yet built by balena.
- **First draft push, 2026-12-10: failed, harmlessly.** `artnet` built (its package layer came from cache) and `fcserver` built with the vendored binary (checksum OK). `glediator` and `vnc` failed at package install: Debian 10 is gone from `deb.debian.org` and `archive.raspbian.org`, and Debian 11 security packages return 404 there. Both Dockerfiles now rewrite the apt sources to `archive.debian.org` and `legacy.raspbian.org` (checked by URL: all answer 200) before installing. Second draft push the same day: the apt fix worked and `vnc` built; `glediator` then failed at `pip install` because the newest `toposort` has no `setup.py`. It is now pinned to 1.7, the version running on the Pi. **Third draft push: all four services built.** Draft release `2b8d20969e3082822e8ccdd87157173a` (version 0.1.5-1796957059865, not final). The Pi was pinned to it on 2026-12-10 (all four services running, FadeCandy board attached, Glediator loading the 14 x 25 presets). On 2026-12-12 a test frame sent straight to fcserver lit all seven strings on the assembled tree, and the release was finalized as **0.1.5** and the pin removed, so the Pi tracks the fleet again. Rollback target if ever needed: 0.1.4, commit `45f508c5b3bf90b5964298bf0742c733`.
- **Glediator could not address 350 pixels (fixed in the repo 2026-12-10, not yet on the Pi).** Release 0.1.4 has presets patched 10 wide and a bridge that expects 14, so the two strings added later never worked in Glediator modes (Billy confirmed). The repo now sends 14 x 25 over 3 Art-Net universes (170, 170 and 10 pixels) and the bridge places pixels by counting across the grid. Checked by simulation under Python 3 (all 350 pixels land correctly, flip included); not run under Python 2, in Glediator, or on hardware.
- **JST SM connectors are not weather rated.** They are the known failure point.
- **Power supply headroom: none at full white.** 350 pixels at full white is about 21 A at 5 V by the usual 60 mA per pixel figure, and the supply is rated 18 A. Ordinary effects draw far less, but an all-white, full-brightness frame would overload it. A 50-pixel topper would raise the worst case to about 24 A. Keep the master level down, or add a second supply for anything new.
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

- xLights path: the tree model starts at the bottom (it was top through 2023). Done in the `Mod-Tree` model.
- Glediator path: reverse the rows of `gridarray` by adding one line after the table:
  `gridarray = [gridarray[0]] + gridarray[:0:-1]`
  Added to `artnet/src/artnet-server_fc.py` on 2026-12-10 on the `retrofit` branch. Checked on the table
  logic only. Built into release 0.1.5 (final 2026-12-12) and running on the Pi since 2026-12-10; **confirmed on the
  assembled tree 2026-12-12**: with the scene slowed right down, the rain falls from the crown to the ring,
  and all seven strings light with no dark block.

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
