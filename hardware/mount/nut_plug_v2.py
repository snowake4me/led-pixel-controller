"""Nut plug v2: a push-in TPU plug that keeps a spoke nut in its pocket.

Build:  uv run --python 3.12 --with build123d hardware/mount/nut_plug_v2.py
Output: hardware/exports/nut-plug-v2-mount.stl and nut-plug-v2-clip.stl (and .step)

The spoke nuts sit corner-up in open pockets: six in the mount hub (open to the block top) and one
in each spoke clip (open to the clip bottom). With the rod out, nothing holds a nut in. A plug fills
the pocket mouth. Its inner end is a V that matches the nut's corner, so the nut stays on the rod
axis; in the clip, where the pocket opens downward, the plug is what the nut rests on. A thin flange
covers the pocket mouth and gives a pick something to catch.

Two lengths, because the mount has more pocket above the nut than the clip has below it.

Axes: X along the rod, Y across it, Z into the pocket, Z = 0 the pocket mouth.
Print in TPU, flange on the bed, no supports, 2 walls and 20% gyroid so the body can give.

Changed from v1 (2026-12-09): the v1 test plug in 95A TPU would not go into the pocket of the
v8 test piece. Measured: pocket 7.65 x 13.4 (it printed true), plug 8.0 x 13.5. A solid rubber
plug barely changes volume, so even 0.1 to 0.35 of oversize jams it. v2 makes the body a slip fit
and grips with thin ribs down its sides, which can deform where the solid body could not.
"""

import sys
from pathlib import Path

from build123d import Box, Pos, RegularPolygon, Rot, export_step, export_stl, extrude

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "base-ring"))
import params as P  # noqa: E402
import mount_v8 as M  # noqa: E402
import spoke_clip_v1 as CLIP  # noqa: E402

# ---------------- Design parameters ----------------
BODY_GAP = 0.15      # body smaller than the pocket, per side: a slip fit
RIB_W = 0.8          # two lines of a 0.4 nozzle
RIB_GRIP = 0.2       # how far a rib reaches past the pocket wall, per side
RIB_END = 0.4        # ribs stop this short of the inner end and the mouth, as a lead-in
NUT_GAP = 0.4        # between the V and the nut's corner
FLANGE_T = 1.2
FLANGE_LIP = 2.0     # flange past the pocket, all round

NUT_CORNER_R = P.SPOKE_NUT_AF / 2 / 0.8660254        # axis to a corner

# Pocket mouth to the nut's nearest corner.
FREE_MOUNT = M.BLOCK_TOP - (M.SPOKE_Z + NUT_CORNER_R)
FREE_CLIP = CLIP.BODY_H / 2 - NUT_CORNER_R


def build(slot, free):
    """slot = (along the rod, across it); free = pocket mouth to the nut's corner."""
    sx, sy = slot[0] - 2 * BODY_GAP, slot[1] - 2 * BODY_GAP
    v_af = sy + 0.2                                  # the V is a hex a little wider than the plug
    v_r = v_af / 2 / 0.8660254
    tip = free - NUT_GAP                             # plug depth at the middle
    depth = tip + v_r / 2                            # plug depth at the pocket walls
    body = Pos(0, 0, depth / 2) * Box(sx, sy, depth)
    hexagon = extrude(Rot(0, 0, 30) * RegularPolygon(v_af / 2, 6, major_radius=False), amount=sx + 2)
    body -= Pos(-(sx + 2) / 2, 0, tip + v_r) * Rot(0, 90, 0) * hexagon
    # Ribs, running into the pocket. Two on each long face (the faces square to the rod), one on
    # each short face. The V's sides slope at 30 degrees, so the body is deeper away from the
    # middle; each rib runs as deep as the body is where it sits, less a lead-in.
    proud = BODY_GAP + RIB_GRIP
    def run(y_inner):                                # body depth at |y| = y_inner, less the lead-in
        return tip + abs(y_inner) * 0.57735 - RIB_END
    z0 = RIB_END
    for y in (-sy / 4, sy / 4):
        z1 = run(abs(y) - RIB_W / 2)
        for sgn in (-1, 1):
            body += Pos(sgn * (sx / 2 + proud / 2), y, (z0 + z1) / 2) * Box(proud, RIB_W, z1 - z0)
    z1 = run(sy / 2)
    for sgn in (-1, 1):
        body += Pos(0, sgn * (sy / 2 + proud / 2), (z0 + z1) / 2) * Box(RIB_W, proud, z1 - z0)
    body += Pos(0, 0, -FLANGE_T / 2) * Box(
        slot[0] + 2 * FLANGE_LIP, slot[1] + 2 * FLANGE_LIP, FLANGE_T)
    return body, tip, depth


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    for name, slot, free in (("mount", M.SPOKE_NUT_SLOT, FREE_MOUNT), ("clip", CLIP.NUT_SLOT, FREE_CLIP)):
        part, tip, depth = build(slot, free)
        export_step(part, str(out / f"nut-plug-v2-{name}.step"))
        export_stl(part, str(out / f"nut-plug-v2-{name}.stl"), tolerance=0.03, angular_tolerance=0.2)
        bb = part.bounding_box()
        print(f"{name}: body {slot[0] - 2 * BODY_GAP:.2f} x {slot[1] - 2 * BODY_GAP:.2f}, over the ribs "
              f"{slot[0] + 2 * RIB_GRIP:.2f} x {slot[1] + 2 * RIB_GRIP:.2f}, pocket {slot[0]:.2f} x {slot[1]:.2f}")
        print(f"{name}: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  free above nut {free:.1f}  "
              f"plug depth {tip:.1f} middle, {depth:.1f} at the walls  valid {part.is_valid}  "
              f"solids {len(part.solids())}")
