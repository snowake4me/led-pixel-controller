# SPEC: Tree frame (mast, crown, base ring) and what it asks of the mount

Date: 2026-12-06. Status: option D chosen by Billy on 2026-12-06. Spokes: 5/16 in zinc threaded rod from Home Depot (the hub accepts 5/16 in or M8).

## Decided by Billy (2026-12-06)

- **Hybrid stringing.** Strings still lie partly on the branches. The frame gives each string a fixed
  top point (a crown on the mast, which may sit a few inches above the tree's apex) and a bottom ring
  that holds the 14 columns at even spacing.
- **The ring is held by real hardware**, not hung from the strings.
- **Target the 2026 season.** Minimum win: mount, mast and crown. Next: the base ring. Deferred to
  after the season: pixel-holder strips (spacing and aim).
- **Design the whole frame before finalizing the mount.** No attachment points added on a guess.

## The question

How is the base ring held, and what does that require of Mount v8?

## What others do

Small pixel trees built like mega trees nearly all use the same layout: a center pole in a base hub,
straight spokes radiating from the hub, and a ring around the spoke ends. Strings run from a topper
with hooks or bolts down to the ring, where a short elastic or bungee keeps them taut.

- A commercial 3D-printed kit uses six 15 in spokes for a 6 ft tree (9 in for 4 ft, 21 in for 8 ft).
- A MakerWorld design uses a radial base hub, eight 445 mm conduit spokes and a 3/4 in PEX ring closed
  with printed couplers.
- Toppers are a disc on the pole with one hook, peg or bolt per string.

Those all sit on the ground with the hub staked down. Ours sits on a 139 mm rail, so the hub has to be
carried by the mount, the trunk or the mast. See Sources.

## Assembly order (corrected 2026-12-06)

An earlier draft claimed a hub at the trunk had to be a separate piece fitted after the tree. Billy
pointed out that is only true of a hub that hugs the 20 trunk. A hub whose center opening is larger
than the collar (62 across flats, 72 across corners) can be part of the mount: hub and ring go on
first, the tree drops through, then the lights are strung. That is option D below.

## Options

### A. Split hub clamped around trunk and mast, radial spokes, PEX ring

A two-piece printed hub closes around the bottom trunk section (20 over its tinsel wrap) and the mast (26.67) and is drawn
together with M6 bolts. Spokes plug into radial sockets in the hub. A PEX ring clips to the spoke ends.

- Gripping two parallel tubes stops the hub from rotating. Both tubes are already pinned in the mount.
- The hub can sit at whatever height the ring needs to be, anywhere the trunk is clear of branches.
- It is the proven hub-and-spoke layout, lifted off the ground.
- The mount needs nothing new. Its job stays: hold the trunk and mast, and stay on the rail.
- Cost: one more printed assembly, and the loads pass through the trunk and mast before the mount.

### D. Hub built into the top of the mount, radial spokes, ring (recommended)

The top of the mount block becomes the hub: a wider tier around the hex and mast openings, with six
spoke sockets radiating from the trunk axis. The sockets start outside the hex socket, so they do not
pass through the middle. The mast sits on one side, so the six spokes are placed around it.

- Assembly is hub and ring first, then the tree, then the lights.
- One printed part. Loads go straight into the mount and the straps, not through the trunk.
- Nothing clamps onto the trunk, which is wrapped in tinsel and would be a poor clamping surface.
- The wider tier is at the top of the block, which is the face on the bed when printed upside down.
- Cost: the ring height is fixed at the top of the mount, about 90 above the rail. Strings that end
  higher reach the ring through their elastics, which is how ground-based trees do it.
- Cost: the spoke choice (PVC or threaded rod) changes the mount, so it must be decided first.

### B. Spokes anchored in the mount

Rods pass through the mount block (for example through the two tether holes) and stick out both sides.

- Fewest parts, and the load goes straight into the mount.
- The sockets fill the middle of the block, so spokes cannot be radial. They would be two parallel
  rods across the rail, with nothing supporting the ring along the rail.
- The ring height is fixed at about 60 above the rail, wherever the strings actually end.
- Needs mount changes (rod size, nut pockets), which is the coupling Billy wants to avoid guessing at.

### C. Ring hung from the crown and steadied with cords

- Least hardware. Rejected by Billy's decision that the ring is held by hardware; it also swings.

## Recommendation

Option D. It is the integrated design, it gives the assembly order Billy described, and it avoids
clamping on the wrapped trunk. Option A remains the fallback if the ring turns out to need a height
well above the mount.

Proposed parts, all sizes to be confirmed by the measurements below:

| Part | Proposal |
| --- | --- |
| Mast | 3/4 in Schedule 40 PVC (on hand), cut to tree height plus 100 to 150 |
| Crown | Printed. Superseded 2026-12-07 by `specs/SPEC-2026-12-07-crown.md`: centered on the mast with no arm, 14 open notches in 7 pairs. (Was: an arm bringing its center back 54.4 over the trunk axis, 7 fold hooks) |
| Trunk clips | Printed, 2 or 3, one size per trunk section |
| Hub | Part of the mount: a wider top tier with six radial spoke sockets |
| Spokes | 6, about 400 long for a 900 ring. Chosen: 5/16 in zinc threaded rod (slim, roughly 40% of the stiffness of 3/4 in PVC by calculation). PVC was the alternative (stiffest, free, bulky) |
| Ring | 1/2 in or 3/4 in PEX closed with a printed coupler, or a hula hoop if one is the right diameter. 14 tie-off points, one elastic per string end |

## What this means for Mount v8

D was chosen and the mount model is revised (2026-12-06): the top 26 of the block is a hub tier with
six spoke anchors for 5/16 in rod (M8 also fits), 78 above the rail top. Sockets, lips, strap path, cross-bolts and drains are
unchanged. Hardware for the spokes: three 5/16 in-18 x 3 ft threaded rods (cut in half), at least 12
5/16 in-18 nuts for the anchors plus more for the ring clips, and 6 washers.

## Needed to size it

- **Wire length between pixels.** Each string is 25 pixels per leg, so this sets the leg length and
  therefore how far below the crown the ring can sit. If the legs are shorter than crown-to-mount, the
  ring has to sit higher up the trunk. This is the main reason the ring height must stay adjustable.
- **Base diameter** (widest branch spread), which sets the ring diameter and spoke length.
- **Tree height** as measured, and the **trunk section diameters** and where the trunk is clear of
  branch hinges (for the hub and the clips).

## Sizing check with the measurements so far (2026-12-06)

Pixel pitch is about 76 (3 in), so each 25-pixel leg carries about 1,870 of wire from the crown fold
to its last pixel. With the ring 78 above the rail and 900 across, and the crown about 1,930 above the
rail (6 ft claimed tree height plus about 100), the straight line from crown to ring is about 1,890.
So the last pixel of each leg lands roughly at the ring, or a little above it once the wire drapes
over branches. The fixed ring height works. This rests on the claimed tree height, which has not been
measured.

## Sizing check with the measured height (2026-12-07)

The tree measures 1,727 (68 in) from the bottom of the socket to the tip, not the 1,829 claimed. In
Mount v8 the collar seats about 20 above the rail, so the tip is about 1,747 above the rail. For the
last pixel of a 1,870 leg to land on the ring (78 above the rail, 450 radius), the crown fold has to
be about 1,890 above the rail, which is about 145 (5.75 in) above the tip. The fixed ring height
still works. Cut the mast long (about 1,980, 78 in) and trim it once a leg has been measured from
pixel 1 to pixel 25 and hung.

## Decisions on 2026-12-07

- **All 7 strings go on the tree** (14 columns). In past seasons only 5 were on the tree and 2 ran
  along the rail as garland, because the tree could not carry more. The repo's grid already assumes
  14 columns. Garland, if wanted, becomes an 8th string on the free FadeCandy output.
- **Spoke-to-ring joint:** printed clip with a captive 5/16 in nut; the rod end stays buried in the
  clip, so six 18 in rods need no trimming. First draft: `hardware/base-ring/spoke_clip_v1.py`.
  Test clip printed in ABS and checked 2026-12-09: snaps on, will not fall off, and has a
  little play that lets the ring be shifted by hand. Billy prefers that to a tight clamp, so the
  14.0 jaw mouth and 0.5 bore fit stay as they are.
  Rod and captive nut checked the same day: thread in cleanly. The M3 screw through the jaw
  top is optional and left out for now, since it would take away that play; use it only if the
  ring creeps in the clips.
  The other five clips printed 2026-12-09. The brown ABS spool ran out partway, so they finished
  in grey ABS of the same brand. Two-tone, with no visible defect at the color change.
- **Ring sleeve:** printed in grey ABS and checked 2026-12-09. Both PEX ends seat snugly against
  the middle stop. Fit it thin wall toward the tree (the bore curves with the ring), flat side down.
  The four M3 screws are optional, like the clip's; left out for now.
- **Overview of the whole frame:** `docs/images/frame-overview.png`, from `hardware/frame_overview.py`.
- **Ring size (decided):** the 10 ft PEX stick uncut, about 970 across. No PEX cut, three rod cuts
  in total. The ring closes with a printed sleeve, `hardware/base-ring/ring_sleeve_v1.py`.
- **Spoke nuts:** push-in TPU plugs keep the nuts in their pockets when the rods are out, six for
  the mount hub and six for the clips (`hardware/mount/nut_plug_v1.py`). Glue was ruled out: a nut
  set crooked would block the rod for good. 2026-12-09: the v1 test plug (black 95A TPU) would not
  go in. The pocket printed true (7.65 x 13.4 against 7.6 x 13.4) and the plug measured 8.0 x 13.5;
  solid rubber cannot squeeze into a smaller hole. `nut_plug_v2.py` makes the body a slip fit
  (7.3 x 13.1) and grips with thin ribs (8.0 x 13.8 over the ribs). Packed as
  `hardware/exports/nut-plugs-v2.3mf`, same three plates. Printed with 2 walls and 20% gyroid (the
  donor process had 100% zig-zag), so the body can give a little too. The v2 test plug fits:
  it slides in by hand, holds firm and comes out with a fingernail under the flange.

## As built (2026-12-12)

The frame went up on the rail on 2026-12-12 with all seven strings lit. What the build changed or settled:

- **Hanging pitch.** Both ribbons leave the back of each bullet, so a hanging string zigzags with a V at
  every pixel. The effective pitch is about 70, not the 76 to 78 measured along the wire, and a 25-pixel
  leg hangs about 66 in, not 74. The crown height worked out from wire length (79 in) was a foot too high.
- **Crown height.** Set by eye on a hose clamp, not calculated: 71 in from the pipe bottom to the crown
  bottom left the bottom pixels 1/2 to 1 1/2 in above the ring, which is too close. Raised twice by about
  2 in each time, so roughly 75 in. Not measured after the last move, and not yet drilled or bolted.
- **Crown.** The 66 size (`crown-v2-66`), with a printed cap (`hardware/crown/crown_cap_v1.py`) clamped on
  top to stop strings jumping hooks. The ring of pixels just under the crown is crowded.
- **Mast.** 96 in of 3/4 in PVC (24 in cut from a 10 ft stick). About 2 ft stands above the crown for a
  topper. The mast is floppy at that length and fights the trunk; printed spacers
  (`hardware/mast/trunk_spacer_v1.py`, one per trunk section: 21.65, 19.5 and 10.6 over the wrap) tie the
  two together at the mount's spacing of 54.4. The top trunk section sits on a plastic peg and adds no
  stiffness; there the mast steadies the tree.
- **Ties.** Each leg ends in a printed tab (`hardware/base-ring/tie_tab_v3.py`: 12.2 hole, 1.4 plate at the
  hole, sunk 17 recess for the fins) on its bottom pixel, tied to the ring with a loop of elastic cord
  through a cord lock. The loop goes through the tab slot, the lock passes through the loop, goes around
  the PEX and tucks between the strands. Tension is set by sliding the lock.
- **Tie spacing.** 14 marks, 360 / 14 degrees apart (217.7 along the tube), made with a printed jig
  (`hardware/base-ring/tie_spacing_jig_v1.py`) that bridges over the clips and the sleeve. With the sleeve
  one spacing from a clip, no mark lands on any of the six clips.
- **Hanging order.** Strings 0 to 6 left to right as seen from outside (counter-clockwise from above),
  input leg on the left, string 0 and the seam at the back, away from the house.
- **Assembly order that worked.** Sort and clip the strings with the mast down (three 2 in loom clips per
  string, the bottom one numbered). Seat the mount backwards, tie the half facing the deck, then unstrap,
  lift, turn half a turn, reseat and tie the other half. No leaning over the rail.
- **String 6 is shorter** than the others on both legs, so its ties are longer and its rows sit slightly
  high. It is at the back.

Open: bolt the mast and trunk into the mount, bolt the crown and cap (M4 x 45 to 50) once the height is
final, and replace the 3-pin JST connectors with xConnect pigtails.

## Not analyzed

No strength or wind analysis has been done. Spoke stiffness figures are hand calculations.

## Sources

- https://mattosdesigns.com/products/3d-printed-seed-pixel-tree-kit-easy-setup-storage-assembly
- https://makerworld.com/en/models/3535560
- https://makerworld.com/en/models/1994159
- https://stlfinder.com/model/mini-tree-topper-and-base-Xh0w9sSS/6236878
- https://sequences.lightorama.com/products/megatreeframe
- https://thechristmaslightemporium.com/products/24-peg-hook-head-screw-on-with-star-mount-adaptor-for
