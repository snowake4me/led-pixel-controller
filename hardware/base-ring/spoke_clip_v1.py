"""Spoke clip v1: joins the base ring (PEX) to the end of a threaded-rod spoke. Six needed.

Build:  uv run --python 3.12 --with build123d hardware/base-ring/spoke_clip_v1.py
Output: hardware/exports/spoke-clip-v1.step and .stl, plus spoke-clip-v1-assembly.step, which
        adds a piece of rod, a nut and a piece of PEX in place for looking at in Fusion.

How it works
- The rod does not touch the PEX. It threads into a 5/16 in nut that sits in a pocket in the clip,
  and its cut end stays buried in the clip's nose. Nothing sticks out.
- Spin the clip along the rod to set how far out the ring sits (one turn = 1.4 mm). A second nut
  run up against the clip's inner face locks it.
- The PEX snaps sideways into the jaw on top, from the outside of the ring. The strings pull the
  ring inward and upward, which pushes the PEX into the closed back and top of the jaw, never
  toward its mouth.
- One M3 screw down through the top of the jaw pins the tube in place.

Axes: X along the rod, pointing away from the tree. Y along the PEX. Z up. Origin on the rod axis,
directly below the PEX center line.

Print standing on one side face (Y vertical), in ASA. The jaw is then a clean round profile, the
rod hole is horizontal and the nut pocket's roof is an 8 mm bridge. No supports.
"""

import sys
from pathlib import Path

from build123d import Box, Compound, Cylinder, Pos, RegularPolygon, Rot, export_step, export_stl, extrude

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import params as P  # noqa: E402

# ---------------- Design parameters ----------------
PEX_OD = 16.05               # 1/2 in PEX-B, measured 2026-12-07: 15.75 to 16.35 (slightly oval)
PEX_FIT = 0.5                # jaw bore over the tube, on diameter. Holes printed 0.3 to 0.4 small on the mount
JAW_WALL = 3.5
JAW_MOUTH = 14.0             # opening the tube snaps through; smaller grips harder. Confirmed on the ABS test clip 2026-12-09
WIDTH = 26.0                 # along the PEX
BODY_H = 20.0                # the rod block, top to bottom
INNER_LEN = 22.0             # rod block, from the PEX center line toward the tree
NOSE_LEN = 34.0              # rod block, from the PEX center line outward: hides the rod end
ROD_HOLE_D = P.SPOKE_ROD_D + 0.6
NUT_SLOT = (P.SPOKE_NUT_T + 0.7, P.SPOKE_NUT_AF + 0.4)   # (along the rod, across it): as in the mount
NUT_X = -10.0                # nut pocket center, toward the tree from the PEX center line
PEX_LIFT = 1.5               # plastic between the rod block's top and the tube
PIN_PILOT_D = 2.6            # M3 threads itself into this

# ---------------- Derived ----------------
BORE_R = (PEX_OD + PEX_FIT) / 2
JAW_R = BORE_R + JAW_WALL
PEX_Z = BODY_H / 2 + PEX_LIFT + BORE_R       # PEX center above the rod axis
# The rod must reach the nut and stop inside the nose. Measured from the PEX center line:
ROD_END_MIN = NUT_X + NUT_SLOT[0] / 2 + 2.0  # at least this far (through the nut)
ROD_END_MAX = NOSE_LEN - 2.0                 # at most this far (still hidden)


def y_cyl(r, length):
    return Rot(90, 0, 0) * Cylinder(r, length)


def build():
    body = Pos((NOSE_LEN - INNER_LEN) / 2, 0, 0) * Box(INNER_LEN + NOSE_LEN, WIDTH, BODY_H)

    # Jaw: a ring of plastic around the tube, joined to the rod block underneath.
    body += Pos(0, 0, PEX_Z) * y_cyl(JAW_R, WIDTH)
    foot_top = PEX_Z - JAW_MOUTH / 2             # also the top of the fixed lower lip
    body += Pos((BORE_R - JAW_R) / 2, 0, (BODY_H / 2 + foot_top) / 2) * Box(
        JAW_R + BORE_R, WIDTH, foot_top - BODY_H / 2)
    body -= Pos(0, 0, PEX_Z) * y_cyl(BORE_R, WIDTH + 2)
    # Mouth, facing away from the tree.
    body -= Pos(JAW_R, 0, PEX_Z) * Box(2 * JAW_R, WIDTH + 2, JAW_MOUTH)

    # Pilot hole down through the top of the jaw: one M3 screw into the tube stops the ring
    # sliding round in the clips or lifting out of the mouth.
    body -= Pos(0, 0, PEX_Z + BORE_R + JAW_WALL / 2) * Cylinder(PIN_PILOT_D / 2, JAW_WALL + 2)

    # Rod hole, right through, so water drains and the rod end can be seen.
    body -= Pos((NOSE_LEN - INNER_LEN) / 2, 0, 0) * Rot(0, 90, 0) * Cylinder(
        ROD_HOLE_D / 2, INNER_LEN + NOSE_LEN + 2)

    # Nut pocket, open at the bottom: the nut drops in corner-up and cannot turn.
    slot_top = P.SPOKE_NUT_AF / 2 / 0.8660254 + 0.3
    slot_h = slot_top + BODY_H / 2 + 1.0
    body -= Pos(NUT_X, 0, slot_top - slot_h / 2) * Box(NUT_SLOT[0], NUT_SLOT[1], slot_h)
    return body


def assembly(clip):
    """The clip with a piece of rod, the captive nut, a lock nut and a piece of PEX."""
    def nut(x):
        n = extrude(RegularPolygon(P.SPOKE_NUT_AF / 2, 6, major_radius=False), amount=P.SPOKE_NUT_T)
        n -= Pos(0, 0, P.SPOKE_NUT_T / 2) * Cylinder(P.SPOKE_ROD_D / 2, P.SPOKE_NUT_T + 2)
        return Pos(x - P.SPOKE_NUT_T / 2, 0, 0) * Rot(0, 90, 0) * Rot(0, 0, 30) * n

    rod_end = 15.0
    rod = Pos((rod_end - 90) / 2, 0, 0) * Rot(0, 90, 0) * Cylinder(P.SPOKE_ROD_D / 2, rod_end + 90)
    pex = Pos(0, 0, PEX_Z) * (y_cyl(PEX_OD / 2, 160) - y_cyl(PEX_OD / 2 - 1.8, 162))
    parts = [(clip, "spoke clip", "DarkOliveGreen"), (rod, "spoke (5/16 rod)", "Silver"),
             (nut(NUT_X), "captive nut", "Gray"), (nut(-INNER_LEN - P.SPOKE_NUT_T / 2), "lock nut", "Gray"),
             (pex, "PEX ring", "White")]
    for shape, label, color in parts:
        shape.label, shape.color = label, color
    return Compound(children=[p[0] for p in parts], label="spoke clip assembly"), parts


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    clip = build()
    export_step(clip, str(out / "spoke-clip-v1.step"))
    export_stl(clip, str(out / "spoke-clip-v1.stl"), tolerance=0.05, angular_tolerance=0.2)
    asm, parts = assembly(clip)
    export_step(asm, str(out / "spoke-clip-v1-assembly.step"))
    if len(sys.argv) > 1:                      # optional: dump each part as STL for a picture
        for shape, label, _ in parts:
            export_stl(shape, str(Path(sys.argv[1]) / f"{label.split()[0]}-{parts.index((shape, label, _))}.stl"),
                       tolerance=0.05, angular_tolerance=0.2)
    bb = clip.bounding_box()
    print(f"clip: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  vol {clip.volume / 1000:.1f} cm3  "
          f"valid {clip.is_valid}  solids {len(clip.solids())}")
    print(f"PEX center {PEX_Z:.1f} above the rod axis; jaw mouth {JAW_MOUTH} for a {PEX_OD} tube")
    print(f"rod end must land {ROD_END_MIN:.0f} to {ROD_END_MAX:.0f} past the PEX center line")
