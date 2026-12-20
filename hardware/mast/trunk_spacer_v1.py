"""Trunk spacer v1: holds the mast and the tree trunk parallel, the same distance apart as in the mount.

Build:  uv run --python 3.12 --with build123d hardware/mast/trunk_spacer_v1.py
Output: hardware/exports/trunk-spacer-v1-s<section>.step/.stl, one per entry in TRUNKS

A strut with a round saddle on each end: one fits the mast, the other the trunk. A zip tie through
the slot behind each saddle goes around that tube, so the spacer is tied to both and can neither
slide down nor let the tubes close up or spread. The mount holds the two tubes MAST_OFFSET apart at
the bottom; the spacer keeps that distance further up, so neither tube is bent toward the other.

The trunk is three sections that step down in diameter going up, so each height needs its own
trunk saddle. Diameters were measured over the tinsel wrap on 2026-12-12, near the middle of each
section. The section number is sunk into the top face.

Axes: X from the mast axis toward the trunk axis, Z along the tubes. Print as modeled (tube axis
up), no supports: the tie slots are 3 wide bridges.
"""

import sys
from pathlib import Path

from build123d import Box, Cylinder, Polygon, Pos, Text, export_step, export_stl, extrude

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mount"))
import params as P  # noqa: E402
import mount_v8 as MOUNT  # noqa: E402

# section number (1 = bottom): trunk diameter over the tinsel wrap, measured 2026-12-12
TRUNKS = {
    1: 21.65,
    2: 19.5,
    3: 10.6,
}
LABEL_H = 9.0                        # digit height
LABEL_DEPTH = 0.6

CENTERS = MOUNT.MAST_OFFSET          # mast axis to trunk axis, 54.4
FIT = 0.6                            # saddle bore over the tube, on diameter (round holes print 0.3 to 0.4 small)
HEIGHT = 14.0                        # along the tubes. Was 20; shortened 2026-12-12 to fit between branch rows
MAST_WIDTH = 22.0                    # across the strut at the mast saddle
TRUNK_WRAP = 0.8                     # strut width at the trunk saddle, as a fraction of the trunk diameter
TIE_SLOT = (3.0, 8.0)                # (along the strut, along the tubes): takes zip ties up to 7.6 wide
SLOT_WALL = 4.0                      # plastic between a saddle and its tie slot


def build(trunk_d, label):
    rm = (P.MAST_OD + FIT) / 2
    rt = (trunk_d + FIT) / 2
    wt = trunk_d * TRUNK_WRAP
    x0, x1 = rm * 0.45, CENTERS - rt * 0.45          # the strut ends inside both saddles; the bores trim it
    plan = Polygon((x0, -MAST_WIDTH / 2), (x1, -wt / 2), (x1, wt / 2), (x0, MAST_WIDTH / 2), align=None)
    part = extrude(plan, HEIGHT / 2, both=True)
    part -= Cylinder(rm, HEIGHT + 1)
    part -= Pos(CENTERS, 0, 0) * Cylinder(rt, HEIGHT + 1)
    sx, sz = TIE_SLOT
    for x in (rm + SLOT_WALL + sx / 2, CENTERS - rt - SLOT_WALL - sx / 2):
        part -= Pos(x, 0, 0) * Box(sx, MAST_WIDTH + 2, sz)
    solid_mid = (CENTERS - rt - SLOT_WALL - sx) - (rm + SLOT_WALL + sx)
    assert solid_mid >= 6, f"trunk {trunk_d}: only {solid_mid:.1f} of strut left between the tie slots"
    mid_x = ((rm + SLOT_WALL + sx) + (CENTERS - rt - SLOT_WALL - sx)) / 2
    digit = extrude(Text(str(label), font_size=LABEL_H), LABEL_DEPTH)
    part -= Pos(mid_x, 0, HEIGHT / 2 - LABEL_DEPTH) * digit
    return Pos(0, 0, HEIGHT / 2) * part


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    for name, d in TRUNKS.items():
        part = build(d, name)
        bb = part.bounding_box()
        gap = CENTERS - P.MAST_OD / 2 - d / 2
        print(f"section {name}: trunk {d}  gap between tubes {gap:.1f}  {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  "
              f"vol {part.volume / 1000:.1f} cm3  valid {part.is_valid}  solids {len(part.solids())}")
        export_step(part, str(out / f"trunk-spacer-v1-s{name}.step"))
        export_stl(part, str(out / f"trunk-spacer-v1-s{name}.stl"), tolerance=0.02, angular_tolerance=0.05)
