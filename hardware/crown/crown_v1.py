"""Crown v1: carries the seven string folds at the top of the mast.

Build:  uv run --python 3.12 --with build123d hardware/crown/crown_v1.py
Output: hardware/exports/crown-v1.step, crown-v1.stl, crown-v1-cap.stl and crown-v1-assembly.step

Decision record: specs/SPEC-2026-12-07-crown.md. Centered on the mast, no arm.

A flat plate with a ring of posts on top and a sleeve for the mast in the middle. The gaps between
posts are the notches: two per string. A fold is laid in from above: the ribbon comes up the outside,
in through one notch, behind one post (the saddle), and out through the next notch. The bullets cannot
follow it through, so pixels 25 and 26 hang just below the plate at the same height.

Posts alternate. A post WITH a screw hole separates two strings. A post WITHOUT a hole is a saddle:
one fold wraps behind it. The cap is a flat ring that screws to the holed posts and stops folds
lifting out.

The sleeve is closed on top, so the crown drops onto the end of the mast like a cap and the pipe
length sets its height. The strings are meant to stay in the crown for good: fit the cap once, then
each year lift the crown on and off the mast with all seven strings attached. Two optional screws
through the sleeve stop it lifting or turning.

Axes: Z up, Z = 0 the underside of the plate. Print both parts as modeled (plate on the bed), in ASA,
no supports.
"""

import math
import sys
from pathlib import Path

from build123d import (
    Axis, Box, Compound, Cone, Cylinder, Pos, Rot, export_step, export_stl, fillet,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import params as P  # noqa: E402

# ---------------- Design parameters ----------------
NOTCHES = 2 * P.STRINGS      # 14; an 8-string crown is a rebuild with STRINGS = 8
RADIUS = 60.0                # plate and post ring, outside
PLATE_T = 6.0
POST_W = 8.0                 # post thickness, radially
POST_H = 12.0                # above the plate
NOTCH_W = 8.0                # wider than a ribbon (6.44), narrower than a bullet's wire end (11.45)
WIRE_R = 3.0                 # rounding wherever the ribbon turns a corner

MAST_BORE = P.MAST_OD + 0.6  # same fit as the mount socket
SLEEVE_WALL = 6.0
SLEEVE_H = 40.0              # above the plate; the pipe is held over PLATE_T + SLEEVE_H
ROOF_TIP_R = 5.0             # flat on top of the sleeve's cone roof
MAST_SCREW_D = 4.4           # clearance for M4, through the sleeve wall, two opposite
MAST_SCREW_Z = PLATE_T + 26.0

CAP_T = 3.0
CAP_SCREW_PILOT = 2.6        # M3 threads itself into this
CAP_SCREW_CLEAR = 3.4
CAP_CLEAR = 1.5              # cap bore to sleeve, per side

assert P.PIXEL_RIBBON_W < NOTCH_W < P.PIXEL_BASE_D

# ---------------- Derived ----------------
PITCH = 360.0 / NOTCHES
SLEEVE_R = MAST_BORE / 2 + SLEEVE_WALL
SCREW_R = RADIUS - POST_W / 2
TOP = PLATE_T + POST_H
# Notch k is centered at k * PITCH. Post k sits between notch k and notch k + 1.
# Even posts are saddles (notches 0+1, 2+3, ... are the pairs); odd posts carry the cap screws.


def post_angle(k):
    return (k + 0.5) * PITCH


def fold_path():
    """Ribbon length used between the two bullets of a fold, bullet backs level with the plate
    underside: up the rim, in through a notch, behind the saddle, out, and down."""
    inner = RADIUS - POST_W
    chord = 2 * inner * math.sin(math.radians(PITCH / 2))
    return 2 * PLATE_T + 2 * POST_W + chord


def build():
    # Plate, with its top rim rounded: inside each notch this is where the ribbon turns down to
    # the bullet.
    plate = Cylinder(RADIUS, PLATE_T).move(Pos(0, 0, PLATE_T / 2))
    plate = fillet(plate.edges().filter_by_position(Axis.Z, PLATE_T - 0.01, PLATE_T + 0.01), WIRE_R)

    # Ring of posts: a wall with the notches cut out of it, down to the plate so water runs out.
    # Every vertical post edge is rounded: the ribbon wraps the inner corners of each saddle.
    wall = Cylinder(RADIUS, TOP) - Cylinder(RADIUS - POST_W, TOP + 2)
    for k in range(NOTCHES):
        wall -= Rot(0, 0, k * PITCH) * Pos(RADIUS - POST_W / 2, 0, 0) * Box(POST_W + 4, NOTCH_W, TOP + 2)
    vert = [e for e in wall.edges().filter_by(Axis.Z) if abs(e.length - TOP) < 0.01]
    assert len(vert) == 4 * NOTCHES, len(vert)
    wall = fillet(vert, WIRE_R)
    body = plate + Pos(0, 0, TOP / 2) * wall

    # Sleeve for the mast, closed on top by a 45 degree cone roof (prints without supports, sheds
    # rain). The pipe end stops where the roof begins, so the crown drops onto the mast like a cap
    # and the pipe length sets its height.
    top_z = PLATE_T + SLEEVE_H
    body += Pos(0, 0, PLATE_T + SLEEVE_H / 2) * Cylinder(SLEEVE_R, SLEEVE_H)
    roof_h = SLEEVE_R - ROOF_TIP_R
    body += Pos(0, 0, top_z + roof_h / 2) * Cone(SLEEVE_R, ROOF_TIP_R, roof_h)
    body -= Pos(0, 0, top_z / 2 - 0.5) * Cylinder(MAST_BORE / 2, top_z + 1)
    inner_h = MAST_BORE / 2 - 1.0
    body -= Pos(0, 0, top_z + inner_h / 2) * Cone(MAST_BORE / 2, 1.0, inner_h)

    # Two screws through the sleeve into the pipe, on the line through two saddle posts so a
    # driver reaches them over the posts.
    body -= Pos(0, 0, MAST_SCREW_Z) * Rot(0, 0, post_angle(0)) * Rot(0, 90, 0) * Cylinder(
        MAST_SCREW_D / 2, 2 * SLEEVE_R + 2)

    # Cap-screw pilot holes, right through each separator post and the plate.
    for k in range(1, NOTCHES, 2):
        body -= Rot(0, 0, post_angle(k)) * Pos(SCREW_R, 0, TOP / 2) * Cylinder(CAP_SCREW_PILOT / 2, TOP + 2)
    return body


def build_cap():
    cap = Cylinder(RADIUS, CAP_T) - Cylinder(SLEEVE_R + CAP_CLEAR, CAP_T + 2)
    for k in range(1, NOTCHES, 2):
        cap -= Rot(0, 0, post_angle(k)) * Pos(SCREW_R, 0, 0) * Cylinder(CAP_SCREW_CLEAR / 2, CAP_T + 2)
    return cap.move(Pos(0, 0, CAP_T / 2))


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    part, cap = build(), build_cap()
    export_step(part, str(out / "crown-v1.step"))
    export_stl(part, str(out / "crown-v1.stl"), tolerance=0.05, angular_tolerance=0.2)
    export_stl(cap, str(out / "crown-v1-cap.stl"), tolerance=0.05, angular_tolerance=0.2)
    # Both parts in place, for looking at in Fusion.
    export_step(Compound([part, Pos(0, 0, TOP) * cap]), str(out / "crown-v1-assembly.step"))
    for name, s in (("crown", part), ("cap", cap)):
        bb = s.bounding_box()
        print(f"{name}: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  "
              f"vol {s.volume / 1000:.0f} cm3  valid {s.is_valid}  solids {len(s.solids())}")
    post_w = 2 * (RADIUS - POST_W / 2) * math.sin(math.radians(PITCH / 2)) - NOTCH_W
    print(f"notches {NOTCHES}  pitch {PITCH:.2f} deg  post width about {post_w:.1f}")
    print(f"fold path {fold_path():.0f}; with {P.PIXEL_PITCH:.0f} of ribbon each bullet hangs "
          f"about {(P.PIXEL_PITCH - fold_path()) / 2:.0f} below the plate")
