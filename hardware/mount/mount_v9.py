"""Mount v9: deck-rail mount for the tree and its mast.

Build:  uv run --python 3.12 --with build123d hardware/mount/mount_v9.py
Output: hardware/exports/mount-v9.step and mount-v9.stl

Changes from v8 (see tasks/TASK-2026-12-08-mount-v9.md). The v8 print in ABS cracked between
layers at both ends of the block when the printer door was opened on a hot part. Each crack
starts at a sharp corner of a strap tunnel: at the tunnel floor at one end and at the tunnel roof
at the other. The floor sat 2 above the line where the flare meets the block, and the straps
clamp only what is below the floor.
- The strap tunnels have rounded corners and a rounded mouth all the way round.
- The tunnels are 6 higher, so their floor is well clear of the flare line.
- The straps therefore clamp across the flare line and the lower block. The block from the
  tunnel floor up, including a crack at roof level like v8's, still relies on layer bond alone.
- The tether holes move up with the tunnels.

Axes: X along the rail, Y across the rail, Z up. Z = 0 is the top of the rail
cap. X = 0 is the middle of the part, which sits over the post.

Print upside down (block top on the bed), in ASA. In that orientation every
overhang is 45 degrees or a short bridge, so no supports are needed.
"""

import math
import sys
from pathlib import Path

from build123d import (
    Axis, Box, Cylinder, Plane, Polygon, Pos, RegularPolygon, Rot,
    export_step, export_stl, extrude, fillet, loft,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import params as P  # noqa: E402

# ---------------- Design parameters ----------------
HEX_AF = 62.0               # socket across flats, unchanged from v7
SOCKET_DEPTH = P.COLLAR_HEIGHT + 2.0   # straight hex depth
SOCKET_FLOOR_CHAMFER = 10.0  # 45 degree funnel below the hex, toward the drain
DRAIN_D = 10.0
MAST_BORE = P.MAST_OD + 0.6
MAST_DRAIN_D = 6.0

PLATE_T = 10.0              # plate on top of the rail (also the socket floor)
RAIL_CLEAR = 1.0            # gap per side between rail and lip (allows for ASA shrinkage)
LIP_T = 8.0
LIP_BELOW_RAIL = 18.0       # how far the lips reach below the rail underside
BLOCK_W = 100.0             # block width across the rail

STRAP_SLOT_W = P.STRAP_WIDTH + 3.0
STRAP_SLOT_H = 6.0
STRAP_EXIT_R = 2.5          # rounding of the tunnel mouth, all the way round, and of the lip windows
TUNNEL_CORNER_R = 2.5       # rounding of the four long corners of each tunnel
TUNNEL_LIFT = 8.0           # tunnel floor above the line where the flare meets the block (v8: 2)
TETHER_ABOVE = 10.5         # tether hole center above the tunnel roof
# Lip windows for the strap. Each starts well above the rail underside and ends below it, so a
# tight strap runs diagonally down through the lip, wraps the rail's bottom corner and bears on
# the rail underside. A slot wholly below the rail would only squeeze the mount against itself.
LIP_SLOT_ABOVE = 14.0       # window top, above the rail underside
LIP_SLOT_BELOW = 5.0        # window bottom, below the rail underside
END_WALL = 6.0              # block end to strap tunnel
INNER_WALL = 5.0            # strap tunnel to socket, and hex to mast

BOLT_CLEAR_D = P.BOLT_DIAMETER + 0.6
BOLT_HEAD_CBORE_D = 14.0    # socket head (10) plus a standard 12 washer
BOLT_CBORE_DEPTH = 6.0
NUT_TRAP_DEPTH = P.BOLT_NUT_T
NUT_TRAP_AF = P.BOLT_NUT_AF + 0.4

TETHER_D = 10.0
TIE_SLOT = (4.0, 8.0)       # cable-tie slot through a block corner (thick, tall)
TIE_LEG = 14.0              # how far in from the corner the slot emerges
WEEP_W, WEEP_H = 8.0, 3.0   # drain channel under the plate, out through the lips

# Hub for the base ring: a wider tier at the top of the block with six spoke
# anchors radiating from the trunk axis. Each spoke is a 5/16 in or M8 threaded rod held
# by a captive nut in a pocket and a second nut tightened against the outside.
SPOKE_ANGLES = (0, 60, 120, 180, 240, 300)   # degrees from +X (the mast side)
SPOKE_HOLE_D = P.SPOKE_ROD_D + 0.6
SPOKE_NUT_SLOT = (P.SPOKE_NUT_T + 0.7, P.SPOKE_NUT_AF + 0.4)   # (along the rod, across it)
SPOKE_GRIP = 26.0           # plastic clamped between the two nuts
HUB_T = 26.0                # hub tier thickness, down from the block top
HUB_HALF_W = 78.0           # hub tier half-width across the rail

# ---------------- Derived ----------------
GAP = P.RAIL_WIDTH_MAX + 2 * RAIL_CLEAR         # between the lips
WIDTH = GAP + 2 * LIP_T                         # overall, across the rail
LIP_BOTTOM = -(P.RAIL_THICKNESS + LIP_BELOW_RAIL)
FLARE_H = (WIDTH - BLOCK_W) / 2                 # 45 degree flare, block to plate edge
BLOCK_TOP = PLATE_T + SOCKET_FLOOR_CHAMFER + SOCKET_DEPTH
HEX_R = HEX_AF / 2 / 0.8660254                  # center to corner
MAST_OFFSET = HEX_R + INNER_WALL + MAST_BORE / 2  # hex axis to mast axis, along the rail

end_zone = END_WALL + STRAP_SLOT_W + INNER_WALL
left = HEX_R + end_zone                         # hex axis to the -X end
right = MAST_OFFSET + MAST_BORE / 2 + end_zone  # hex axis to the +X end
LENGTH = left + right
HEX_X = -LENGTH / 2 + left
MAST_X = HEX_X + MAST_OFFSET
STRAP_X = (-LENGTH / 2 + END_WALL + STRAP_SLOT_W / 2,
           LENGTH / 2 - END_WALL - STRAP_SLOT_W / 2)

TUNNEL_Z = PLATE_T + FLARE_H + TUNNEL_LIFT      # strap tunnel floor
BOLT_Z = PLATE_T + SOCKET_FLOOR_CHAMFER + P.COLLAR_HEIGHT / 2
TETHER_Z = TUNNEL_Z + STRAP_SLOT_H + TETHER_ABOVE
LIP_SLOT_TOP = -(P.RAIL_THICKNESS - LIP_SLOT_ABOVE)
LIP_SLOT_BOTTOM = -(P.RAIL_THICKNESS + LIP_SLOT_BELOW)
TIE_Z = BLOCK_TOP - 10.0
SPOKE_Z = BLOCK_TOP - HUB_T / 2 - 1.0             # spoke axis height above the rail top
# Trunk axis to the angled spoke seats, set so the hub's angled faces start exactly at the
# block's two corners at the hex end, with no step.
HUB_APOTHEM = (LENGTH / 2 + HEX_X) * 0.5 + (BLOCK_W / 2) * 0.8660254


def hexagon(af):
    """Hexagon with flats facing +/-Y and corners on +/-X."""
    return RegularPolygon(af / 2, 6, major_radius=False)


def spoke_seat_radius(angle):
    """Distance from the trunk axis to the face the outer spoke nut tightens against."""
    if angle == 0:
        return LENGTH / 2 - HEX_X       # the block's end face on the mast side
    if angle == 180:
        return LENGTH / 2 + HEX_X       # the block's other end face
    return HUB_APOTHEM


def build():
    # One cross-section, extruded along the rail: block, flares, plate, lips.
    hw, hg, hb = WIDTH / 2, GAP / 2, BLOCK_W / 2
    half = [(hg, 0), (hg, LIP_BOTTOM), (hw, LIP_BOTTOM), (hw, PLATE_T),
            (hb, PLATE_T + FLARE_H), (hb, BLOCK_TOP)]
    pts = half + [(-y, z) for y, z in reversed(half)]
    profile = Polygon(*pts, align=None)

    def at(y, z):
        return [v for v in profile.vertices()
                if abs(abs(v.X) - y) < 1e-6 and abs(v.Y - z) < 1e-6]

    profile = fillet(at(hg, 0), 2.0)                      # lip roots
    profile = fillet(at(hg, LIP_BOTTOM) + at(hw, LIP_BOTTOM), 2.0)
    profile = fillet(at(hb, PLATE_T + FLARE_H), 8.0)      # flare into block
    body = extrude(Plane.YZ * profile, amount=LENGTH)
    body = Pos(-LENGTH / 2, 0, 0) * body

    # Hub tier: a hexagon around the trunk axis with flats square to the spokes,
    # trimmed to the block end and to the part's width.
    hub = Pos(HEX_X, 0, BLOCK_TOP - HUB_T) * extrude(
        Rot(0, 0, 30) * RegularPolygon(HUB_APOTHEM, 6, major_radius=False), amount=HUB_T)
    keep_x0 = -LENGTH / 2
    keep = Pos((keep_x0 + LENGTH) / 2, 0, BLOCK_TOP - HUB_T / 2) * Box(
        LENGTH - keep_x0, 2 * HUB_HALF_W, HUB_T)
    body += hub & keep

    # Hex socket with a funnel floor and a drain through the plate.
    seat_z = PLATE_T + SOCKET_FLOOR_CHAMFER
    body -= Pos(HEX_X, 0, seat_z) * extrude(hexagon(HEX_AF), amount=SOCKET_DEPTH + 1)
    body -= Pos(HEX_X, 0, 0) * loft([
        Pos(0, 0, PLATE_T) * hexagon(HEX_AF - 2 * SOCKET_FLOOR_CHAMFER),
        Pos(0, 0, seat_z) * hexagon(HEX_AF),
    ])
    body -= Pos(HEX_X, 0, PLATE_T / 2) * Cylinder(DRAIN_D / 2, PLATE_T + 2)

    # Mast socket, same depth, with its own drain.
    mast_depth = BLOCK_TOP - PLATE_T
    body -= Pos(MAST_X, 0, PLATE_T + mast_depth / 2 + 0.5) * Cylinder(MAST_BORE / 2, mast_depth + 1)
    body -= Pos(MAST_X, 0, PLATE_T / 2) * Cylinder(MAST_DRAIN_D / 2, PLATE_T + 2)

    # Drain channels under the plate, out through both lips.
    for x in (HEX_X, MAST_X):
        body -= Pos(x, 0, WEEP_H / 2 - 0.01) * Box(WEEP_W, WIDTH + 2, WEEP_H)

    # Cross-bolts across the rail: one through collar and trunk, one through the mast.
    for x in (HEX_X, MAST_X):
        body -= Pos(x, 0, BOLT_Z) * Rot(90, 0, 0) * Cylinder(BOLT_CLEAR_D / 2, BLOCK_W + 2)
        body -= Pos(x, hb - BOLT_CBORE_DEPTH / 2 + 0.5, BOLT_Z) * Rot(90, 0, 0) * Cylinder(
            BOLT_HEAD_CBORE_D / 2, BOLT_CBORE_DEPTH + 1)
        nut = extrude(RegularPolygon(NUT_TRAP_AF / 2, 6, major_radius=False),
                      amount=NUT_TRAP_DEPTH + 1)
        body -= Pos(x, -hb + NUT_TRAP_DEPTH, BOLT_Z) * Rot(90, 0, 0) * nut

    for x in STRAP_X:
        # Strap tunnel through the block, above the flare.
        body -= Pos(x, 0, TUNNEL_Z + STRAP_SLOT_H / 2) * Box(STRAP_SLOT_W, BLOCK_W + 2, STRAP_SLOT_H)
        # Strap windows through both lips, spanning the rail underside.
        body -= Pos(x, 0, (LIP_SLOT_TOP + LIP_SLOT_BOTTOM) / 2) * Box(
            STRAP_SLOT_W, WIDTH + 2, LIP_SLOT_TOP - LIP_SLOT_BOTTOM)
        # Tether hole, above the tunnel and below the spoke that runs out through this end.
        body -= Pos(x, 0, TETHER_Z) * Rot(90, 0, 0) * Cylinder(TETHER_D / 2, BLOCK_W + 2)

    # Round the four long corners of each tunnel, then the whole mouth at both ends. A sharp
    # corner here started the v8 cracks.
    z0, z1 = TUNNEL_Z, TUNNEL_Z + STRAP_SLOT_H
    longs = [e for e in body.edges().filter_by(Axis.Y)
             if abs(e.length - BLOCK_W) < 0.01
             and min(abs(e.center().Z - z0), abs(e.center().Z - z1)) < 0.01
             and any(abs(abs(e.center().X - x) - STRAP_SLOT_W / 2) < 0.01 for x in STRAP_X)]
    assert len(longs) == 8, len(longs)
    body = fillet(longs, TUNNEL_CORNER_R)

    def on_mouth(e):
        c = e.center()
        return (abs(abs(c.Y) - hb) < 0.01
                and all(abs(abs(v.Y) - hb) < 0.01 for v in e.vertices())
                and z0 - 0.01 < c.Z < z1 + 0.01
                and any(abs(c.X - x) < STRAP_SLOT_W / 2 + 0.01 for x in STRAP_X))
    mouths = [e for e in body.edges() if on_mouth(e)]
    assert len(mouths) == 32, len(mouths)          # 4 mouths x (4 straights + 4 arcs)
    body = fillet(mouths, STRAP_EXIT_R)
    # Same rounding on the outer top edge of each lip window, where the strap turns inward.
    turns = [e for e in body.edges().filter_by(Axis.X)
             if abs(e.center().Z - LIP_SLOT_TOP) < 0.01
             and abs(abs(e.center().Y) - hw) < 0.01
             and abs(e.length - STRAP_SLOT_W) < 0.01]
    assert len(turns) == 4, len(turns)
    body = fillet(turns, STRAP_EXIT_R)

    # Spoke anchors.
    for a in SPOKE_ANGLES:
        seat_r = spoke_seat_radius(a)
        slot_r = seat_r - SPOKE_GRIP - SPOKE_NUT_SLOT[0] / 2
        turn = Pos(HEX_X, 0, 0) * Rot(0, 0, a)
        hole_len = SPOKE_GRIP + SPOKE_NUT_SLOT[0] + 2.0 + 1.0
        body -= turn * Pos(seat_r + 1.0 - hole_len / 2, 0, SPOKE_Z) * Rot(0, 90, 0) * Cylinder(
            SPOKE_HOLE_D / 2, hole_len)
        slot_bottom = SPOKE_Z - P.SPOKE_NUT_AF / 2 / 0.8660254 - 0.3
        slot_h = BLOCK_TOP + 1.0 - slot_bottom
        body -= turn * Pos(slot_r, 0, slot_bottom + slot_h / 2) * Box(
            SPOKE_NUT_SLOT[0], SPOKE_NUT_SLOT[1], slot_h)

    # Cable-tie slots diagonally through the two block corners at the mast end. At the hex end
    # the hub ears cover the corners. A diagonal slot there would run almost parallel to the ear
    # face (about 15 degrees off it) and tear out along the surface, so there are none; the
    # tether hole and the spokes are the tie points at that end.
    for sy in (-1, 1):
        cx = LENGTH / 2 - TIE_LEG / 2
        cy = sy * (hb - TIE_LEG / 2)
        body -= Pos(cx, cy, TIE_Z) * Rot(0, 0, -45 * sy) * Box(TIE_LEG * 2, TIE_SLOT[0], TIE_SLOT[1])

    return body


if __name__ == "__main__":
    part = build()
    out = Path(__file__).resolve().parents[1] / "exports"
    export_step(part, str(out / "mount-v9.step"))
    export_stl(part, str(out / "mount-v9.stl"), tolerance=0.05, angular_tolerance=0.2)
    bb = part.bounding_box()
    print(f"size  {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}")
    print(f"z     {bb.min.Z:.1f} to {bb.max.Z:.1f}")
    print(f"vol   {part.volume / 1000:.0f} cm3   valid={part.is_valid}  solids={len(part.solids())}")
    print(f"hex x {HEX_X:.1f}  mast x {MAST_X:.1f}  straps x {STRAP_X[0]:.1f}, {STRAP_X[1]:.1f}")
    print(f"gap {GAP:.1f}  width {WIDTH:.1f}  block top {BLOCK_TOP:.1f}  bolt z {BOLT_Z:.1f}")
    print(f"tunnel floor {TUNNEL_Z:.1f} roof {TUNNEL_Z + STRAP_SLOT_H:.1f}  flare line {PLATE_T + FLARE_H:.1f}  "
          f"tether {TETHER_Z:.1f}  spoke hole bottom {SPOKE_Z - SPOKE_HOLE_D / 2:.1f}")
    print(f"spoke z {SPOKE_Z:.1f}  seats " + ", ".join(
        f"{a}:{spoke_seat_radius(a):.1f}" for a in SPOKE_ANGLES))
