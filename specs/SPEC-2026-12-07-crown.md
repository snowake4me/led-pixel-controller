# SPEC: Crown

Date: 2026-12-07. Status: proposal from a design discussion with Billy in Claude chat, for Claude Code to
build from. Millimeters unless noted. Inputs: `hardware/measurements.md`, `hardware/params.py`,
`specs/SPEC-2026-12-06-tree-frame.md`.

## Changes to the frame spec

The frame spec proposes a crown that "clamps on the mast top, with an arm that brings its center back
54.4 over the trunk axis" and has "7 fold hooks". Billy changed both on 2026-12-07:

- **Centered on the mast. No arm.** The crown is a symmetric part with the mast socket in its middle.
- **14 open notches in 7 pairs, not 7 hooks.** Each fold is laid over the crown from above and each leg
  drops into its own notch from the outside. Nothing is threaded through the crown.

## Why centered is acceptable

With the mast 54.4 from the trunk axis, the crown about 1,850 above the ring, the ring 900 across and a
crown radius of 60:

| Effect | Size |
| --- | --- |
| Lean of the cone of strings | about 1.7 degrees |
| Straight-line reach, crown notch to ring, mast side | about 1,880 |
| Same, side opposite the mast | about 1,905 |
| Wire from the fold to the last pixel (`PIXEL_PITCH` x 24.5) | about 1,867 |

Every leg ends 15 to 40 short of the ring, which the elastics at the ring take up. Rows stay level to
within a few millimeters because every string starts at the same height.

Gains: string tension is balanced around the mast, so there is no bending load on the crown or mast top;
the part does not need to be keyed against rotation for alignment; it is simpler to model and print.

Cost: near the top the tree is not in the middle of the cone, so upper branches may touch the strings on
the side away from the mast.

If exact symmetry is wanted later, shift the ring 54.4 toward the mast using the spoke threads. No new
parts.

## Requirements

1. **Notches.** 14, evenly spaced (25.71 degrees), open to the rim so a wire drops in from above.
   Make the count a parameter (`2 x number of strings`) so an 8-string, 16-notch crown is a rebuild.
2. **Self-centering fold.** Notch width is greater than the cable and less than the 12 bullet body. The
   top pixel of each leg (pixels 25 and 26 of a string) then stops just below its notch, the fold cannot
   slide, and both top pixels sit at the same height.
3. **Saddle.** The rim between the two notches of a pair is rounded generously. It is the one place the
   cable bends sharply while carrying two columns.
4. **Pairing is visible.** Mark which two notches form a pair (a rib, a number, or unequal gaps), so a
   fold is not laid across two notches that belong to different strings.
5. **Cap.** One piece that goes on after all seven folds are laid in and stops them lifting out. Tool-free
   or one screw. Leave a center hole or stud on top for a possible star.
6. **Mast socket.** For 3/4 in Schedule 40 PVC, `MAST_OD` 26.67. The mount's socket was modeled at 27.27
   and printed at 27.0, and the pipe "fit with some play"; use the same modeled bore unless a tighter fit
   is wanted. Add a retaining screw so the crown cannot lift off or spin in wind.
7. **Drainage.** No pocket that holds water.
8. **Print.** Flat on the bed, no supports, ASA.

## Sizing

The span between pixels 25 and 26 is one pitch, 76.2 center to center. It has to cover the crossing
between the two notches of a pair plus a drop on each side. The crossing is the chord between notches,
`2 x r x sin(12.86 degrees)`, about `0.445 x r`.

| Crown radius at the notches | Crossing | Drop to each top pixel center (76.2 pitch, straight-line) |
| --- | --- | --- |
| 40 | 18 | 29 |
| 60 | 27 | 25 |
| 80 | 36 | 20 |

Start at 60. The drop is measured to the pixel's center; the body takes up part of it, so the real
clearance below the notch is smaller by about half a body length. Pick the radius once the two
measurements below are in.

## Measure first

Add to `hardware/measurements.md`:

- Bullet body length, end to end where the wires enter and leave.
- Cable width and thickness between pixels (sets the notch width).
- Tree height as measured (the frame spec's crown height of about 1,930 above the rail rests on the
  6 ft label).
- Mast pipe outside diameter by caliper.

## Mast length

Not decided here. The crown-to-ring distance is limited by the strings: about 1,867 of wire per leg
against a straight-line reach of 1,880 to 1,905 at the heights above. Raising the crown further only
lengthens the gap the elastics must cover.

## Status after review in Claude Code (2026-12-07)

- Tree height is now measured: 1,727 (68 in) from the bottom of the socket to the tip, so the tip is
  about 1,747 above the rail in Mount v8. The 1,930 crown height above no longer applies.
- Crown height is set by hanging, not by calculation: leave the mast long (about 1,980), lay one
  string over the crown, slide the crown until the last pixels sit at the ring, then mark and trim.
  Replaced 2026-12-09: the mast top is far out of reach once it stands, so nothing is adjusted up
  there, and a whole string cannot be laid out straight to measure. The height is calculated from
  the caliper pixel pitch (78.4): top pixel about 32 below the saddle and 8 out from it, 24 pitches
  (1,882) down to the bottom pixel, then the bottom tie (b, bottom pixel to ring) out to the ring
  at radius 485. Bolt hole up from the pipe bottom = 1,916 + b (b = 25 gives 1,941). Drill, then
  cut the pipe at least 150 above the hole, all before the first raise. If the first raise shows
  it off, drill a second hole with the crown turned 90 degrees.
- The cable count is 7, one per string. Billy corrected the two-per-string description on 2026-12-06.
- The mount is printing with 5 walls.
- Still needed before modeling: bullet body length, cable width and thickness, pipe outside diameter.

## Crown v1 as modeled (2026-12-07)

`hardware/crown/crown_v1.py`. Plate 120 across with 14 posts; the gaps between posts are the notches
(8 wide). Sleeve closed on top with a cone roof, so the crown drops onto the mast end like a cap and
the pipe length sets the height. Flat ring cap on three M3 screws; two optional M4 screws into the
pipe. Billy asked for ease of yearly setup over adjustability: the strings stay in the crown for
good and the crown goes on and off the mast with them attached. A sliding sleeve and a separate
closed cap were tried the same day and dropped.

## Crown v2 (2026-12-07): open hooks, strings come off

Billy stores each string as its own wound bundle, so strings do not stay in the crown. That rules
out v1. `hardware/crown/crown_v2.py`: seven open hooks on a sleeve that is open at both ends, 90
across and 59 tall. The ribbon between pixels 25 and 26 lies over a rounded saddle in an 8 gap
(wider than the ribbon, narrower than a bullet) and each string lifts off by hand; no cap. The crown
slides up the mast to take up slack and is pinned with two M4 screws, and the pipe can stand proud
for a topper. About 90 is the practical floor: 14 bullets of 11.45 hang around the crown and each
pair has 1.4 to spare beside its hook.

Accepted by Billy on 2026-12-07 as drawn, including the 10 tip height. Sliced with no supports and
no warnings; packed as `hardware/exports/crown-v2.3mf`. Further decisions the same day:

- **Pinning:** find the crown height once by hanging a string, drill the pipe straight through
  there, and use one M4 through-bolt and nut in the sleeve's cross hole. Later years reuse the hole.
- **Hoisting:** the hooks are open on top, so tie the hanging legs to the mast just below the crown
  with a hook-and-loop tie before raising it.
- **Pixel facing is a next-year item.** Both ribbons leave the back of each bullet, so a pixel
  faces wherever the ribbon twists. Strips (bought, or printed about a bed diagonal long) would fix
  that and would change how the hooks hold the string.

## Notes carried from the same discussion

- Before cutting each threaded rod, run a nut past the cut line on both sides; backing them off
  re-forms the cut threads. Chamfer the cut ends.
- Lips are vertical walls in either print orientation, so a sideways load is across the layers. Use
  5 to 6 walls on the mount.
- `hardware/measurements.md` lists the photo of the mount on the rail as "Not in repo"; it is at
  `docs/images/mount-on-rail.jpg`.
- `hardware/measurements.md` says the CAT6 bundle is 14 cables; `tasks/TASK-2026-12-06-mount-v8.md`
  says 7. Billy described two cables per string (data and power, plus injection), which is 14.
  Confirm, since it sizes the cable clamp.
