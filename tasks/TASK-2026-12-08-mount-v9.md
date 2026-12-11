# TASK: Mount v9 (strap tunnels reworked after the v8 cracks)

Status: modeled and sliced 2026-12-08. Not printed. Intended for the olive ASA print.

## Why

The v8 mount was printed in brown ABS (about 790 g) and finished on 2026-12-08. The printer door
was opened while the part was still hot, in a cold basement, and it cracked between layers at
both ends of the block, at four corners. Every crack starts at a sharp corner of a strap tunnel
opening and runs out around the block corner onto the end face. They are not all on one layer
(Billy, from the part and photos): at one end the split is at the tunnel floor, at the other it is
at the tunnel roof, 6 higher, and the two corners of one end may not match either.

What the cracks share, and what was weak by design:

- the tunnel had sharp corners, and every crack starts at one;
- the strip of block outboard of each tunnel (the end wall) is only 6 thick;
- the tunnel floor sat 2 above the line where the 45 degree flare meets the block;
- the straps bear on the tunnel floor, so they clamp nothing at or above tunnel level.

## What changed (`hardware/mount/mount_v9.py`)

| Item | v8 | v9 |
|---|---|---|
| Tunnel corners | sharp | 2.5 radius on all four long corners |
| Tunnel mouth | floor edge rounded only | 2.5 radius all the way round, both ends |
| Tunnel floor above the flare line | 2 | 8 (floor at 46.8, roof at 52.8 above the rail top) |
| Strap clamps across the flare line | no | yes |
| Tether hole center | 58.8 | 63.2, with 5.5 of plastic to the tunnel roof and to the spoke hole |

Unchanged: sockets, lips, lip windows, cross-bolts, hub, spoke anchors, cable-tie slots, overall
size (181.9 x 157.5 x 148.2). The nut plugs and the test pieces from v8 still apply.

Not solved: a crack at tunnel-roof level, like the one at one end of v8, is above the strap in v9
as well, so only the rounding acts against it. The end walls are still 6 thick. The block above the tunnel floor (about 45 tall, with the hub) is still held to the
rest by layer bond alone. The tunnels cannot go higher without meeting the spoke that runs out
through each end, and a strap over the top of the block fouls the hub and spokes at the trunk end.

## Print

`hardware/exports/mount-v9.3mf`, same settings as v8 (5 walls, 5 top and bottom layers, 30%
gyroid, 8 outer brim), top-down, no supports. Sliced headless: about 30 h, 986 g as PLA, so
roughly 800 g in ASA. Leave the door shut after the print until the bed and chamber are cold.

Drawing of the change: `docs/images/mount-v9-changes.png`.

## Done when

- Printed in ASA with no cracks after a slow cool.
- A strap passes through the rounded tunnel and windows and pulls tight.

## On hold until after the 2026 season

Billy, 2026-12-09: the brown v8 is this season's mount, and the ASA print waits until after a
season of setup and teardown, which may show other things to change. One idea is already on the
list for that next version (v10): drop the hex collar and take the bare trunk tube in a round
socket. The collar was only an adapter for the tree's old legs, and the tube already pulls out of
it. Notes so far:

- The far end of the block gets shorter (about 25 mm) and the block a little lower.
- Keep the trunk-to-mast spacing: the lowest tier of branch hinge collars, not the 20 mm tube,
  sets how close the mast can be. Today the mast's near surface is about 41 from the trunk axis.
- Rotation is no different: the tube already turns freely in the collar.
- Measure first: bare tube OD at the bottom (twice, 90 degrees apart), bare tube length below the
  lowest branches, how deep the tube sits in the collar, whether the tube end is closed, the
  lowest tier's hinge collars (trunk axis to their outside, branches folded), and the tree's
  height above the mount top.
