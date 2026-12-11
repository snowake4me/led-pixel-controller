# TASK: Mount v8

Deck-rail mount for the tree and its mast, replacing TreeMount v7. Source of the
requirements: "Mount v8" under "Parts to design" in `docs/runbook.md`. Inputs:
`hardware/measurements.md`.

## What

One printed part, modeled in `hardware/mount/mount_v8.py` (build123d), with shared
dimensions in `hardware/params.py`. Exports go to `hardware/exports/`.

| Feature | As modeled |
| --- | --- |
| Overall | 181.9 along the rail, 157.5 across, 148.2 tall |
| Hex socket | 62.0 across flats (same as v7), 72 deep, 45 degree funnel floor, 10 drain |
| Mast socket | 27.27 bore for 3/4 in Schedule 40 PVC (26.67 outside diameter), 82 deep, 6 drain, 54.4 from the hex axis along the rail |
| Lips | 8 thick, 141.5 apart (rail is 139.5 at its widest), reaching 18 below the rail underside |
| Straps | Two 25 webbing straps, 70.9 either side of center. Each runs through a tunnel in the block, down the flare, through a window in each lip, and under the rail. Each window runs from 14 above the rail underside to 5 below it, so a tight strap wraps the rail's bottom corners and bears on the rail underside (changed 2026-12-06; the first version had the slots wholly below the rail, where the strap never touched it) |
| Cross-bolts | Two M6 x 100 socket-head cap screws across the rail, 45 above the plate: one through block, collar and trunk; one through block and mast. 14 head recess one side, M6 nut pocket the other |
| Drainage | Channels under the plate from each drain, out through both lips |
| Tether | 10 hole through each end of the block |
| Cable ties | One slot through each of the two block corners at the mast end. At the hex end the hub covers the corners, and a diagonal slot there would skim along the ear face instead of passing through it (tried 2026-12-06); the tether hole and the spokes are the tie points at that end |
| Ring hub | The top 26 of the block widens into a hub (156 across the rail) around the trunk axis. Six spoke anchors for 5/16 in threaded rod (M8 also fits) at 0, 60, 120, 180, 240 and 300 degrees, 78 above the rail top. Each has a captive-nut pocket open to the block top and 26 of plastic clamped between two nuts. See `specs/SPEC-2026-12-06-tree-frame.md` |
| Stress relief | 45 degree flares from block to plate edge, 8 fillet into the block, 2 fillets at the lip roots |

Print upside down (block top on the bed), no supports, in ASA (Billy, 2026-12-06, for UV resistance). Outer brim only.

## Open before printing

- Caliper the pipe's outside diameter (26.67 nominal; the socket allows 0.6 over that).
- Straps confirmed: 1 in (25) cam buckle lashing straps. Bolts: M6 x 100 socket-head cap screws (final).
- Measure an M6 nyloc nut across flats when the hardware arrives (2026-12-08); the pocket assumes 10.
- Measure the v7 socket across flats as printed, to confirm 62.0 is still the right size.
- Hub reviewed and accepted by Billy on 2026-12-06 (8:31 pm build). Spokes are 5/16 in zinc threaded
  rod. Print the three test pieces first; the full print follows once they fit.
- Test pieces printed in brown ABS on 2026-12-07 (socket fit, strap end, rail fit). All flat, brim
  intact. Hex collar, PVC and rail all fit with some play. Measured against design: gap between lips
  141.7 (141.5), hex socket across flats 61.6 (62.0), PVC socket 27.0 (27.3). The rail corner shows
  inside the lip window with the piece seated. No dimension changes. Still to do with a real strap:
  pass it through the tunnel and windows and pull it tight.
- Spoke anchor checked on the test piece on 2026-12-07 with a full 36 in length of 5/16 in rod: the
  nut dropped into the pocket lines up with the hole, the rod threads in until it bottoms out, and
  with the outer nut finger tight the rod is secure and rigid. No change to the anchor.
- Full mount printed in brown ABS, finished 2026-12-08. The door was opened on the hot part in a
  cold basement and it cracked between layers at both ends of the block, from the corners of
  the strap tunnel openings (at the tunnel floor at one end, at the roof at the other). Follow-up design: `tasks/TASK-2026-12-08-mount-v9.md`. Whether the brown part is used
  this season depends on whether the cracks stop at the tunnels (check the tunnels' inner walls).
- 2026-12-09: the cracks were glued with CA and the part was strapped onto the rail over the post
  with the real straps through the tunnels and lip windows. It seats and holds as designed. This
  brown part is the season's mount; watch the glued seams through the season.
- The mast end is the back of the tree and the CAT6 harness (7 cables) arrives there, so the two
  cable-tie slots stay at the mast end. Cables that cross to the hex side are tied along the spokes.
- Billy reviews the model in Fusion (`hardware/exports/mount-v8.step`).
- Not analyzed for strength. Solid volume is 1822 cm3, so weight depends heavily on infill.
  Billy, 2026-12-06: filament cost is not a constraint (up to a full spool is fine), so do not
  trim the part to save plastic.

## Done when

- Printed part seats on the rail over the post with both straps tight, and each strap is in
  contact with the rail underside (the mount does not slide along the rail by hand).
- Collar slides fully into the socket by hand and comes out by hand.
- Mast pipe seats in its socket; both cross-bolts fit.
- Water poured into the socket drains out at the lips.
