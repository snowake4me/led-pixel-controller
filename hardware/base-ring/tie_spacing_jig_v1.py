"""
Tie spacing jig v1: marks the 14 tie points around the base ring.

A curved bridge with a saddle foot at each end. The feet sit on the PEX; the two END FACES are
exactly one tie spacing apart (360 / 14 degrees of the ring). Mark the tube along both end faces,
then slide the jig until its trailing face is on the last mark and mark the leading face again.

The bridge rides above the tube so the jig can straddle a spoke clip or the ring sleeve.
Modeled as printed: bridge flat on the bed, feet pointing up. No supports.

Run:  uv run --python 3.12 --with build123d hardware/base-ring/tie_spacing_jig_v1.py
"""

import math
import sys
from pathlib import Path

from build123d import Box, Cylinder, Polygon, Pos, Rot, export_step, export_stl, extrude

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import params as P  # noqa: E402
import spoke_clip_v1 as CLIP  # noqa: E402
import ring_sleeve_v1 as SLEEVE  # noqa: E402

# ---------------- Design parameters ----------------
TIE_POINTS = 2 * P.STRINGS           # 14 legs
RING_R = SLEEVE.RING_D / 2           # ring center line
WIDTH = 25.0                         # across the tube
BRIDGE_T = 3.0
CLEAR = 8.0                          # bridge underside above the tube top: clips stand 3.75 above it, the sleeve 4.9
FOOT_LEN = 16.0                      # along the tube. Short, so a foot never lands on a clip (nearest is 23 away)
SLOT_W = CLIP.PEX_OD + 0.8           # the tube is oval, 15.75 to 16.35
PRONG = 10.0                         # how far the prongs reach down the sides of the tube
NOTCH = 3.0                          # center marks on both edges of the bridge

STEP_DEG = 360.0 / TIE_POINTS
HEIGHT = BRIDGE_T + CLEAR + PRONG


def wedge(a0, a1, height):
    """A pie slice between two angles (degrees, measured from +Y, clockwise positive), z from 0."""
    r = RING_R + WIDTH
    pts = [(0, 0)] + [(r * 1.2 * math.sin(math.radians(a)), r * 1.2 * math.cos(math.radians(a)))
                      for a in (a0, (a0 + a1) / 2, a1)]
    return extrude(Polygon(*pts, align=None), height, both=True)


def band(r_in, r_out, height):
    return Pos(0, 0, height / 2) * (Cylinder(r_out, height) - Cylinder(r_in, height))


def build():
    half = STEP_DEG / 2
    foot_deg = math.degrees(FOOT_LEN / RING_R)
    full = band(RING_R - WIDTH / 2, RING_R + WIDTH / 2, HEIGHT)
    part = band(RING_R - WIDTH / 2, RING_R + WIDTH / 2, BRIDGE_T) & wedge(-half, half, BRIDGE_T)
    for a0, a1 in ((-half, -half + foot_deg), (half - foot_deg, half)):
        part += full & wedge(a0, a1, HEIGHT)
    slot = Pos(0, 0, BRIDGE_T + CLEAR) * band(RING_R - SLOT_W / 2, RING_R + SLOT_W / 2, PRONG)
    part -= slot
    for r in (RING_R - WIDTH / 2, RING_R + WIDTH / 2):      # center notches, both edges
        part -= Pos(0, r, BRIDGE_T / 2) * Rot(0, 0, 45) * Box(NOTCH * 1.414, NOTCH * 1.414, BRIDGE_T)
    return Pos(0, -RING_R, 0) * part


if __name__ == "__main__":
    part = build()
    bb = part.bounding_box()
    chord = 2 * RING_R * math.sin(math.radians(STEP_DEG / 2))
    print(f"step {STEP_DEG:.3f} deg  arc {RING_R * math.radians(STEP_DEG):.1f}  chord {chord:.1f}")
    print(f"size {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  volume {part.volume / 1000:.1f} cm3  "
          f"valid {part.is_valid}  solids {len(part.solids())}")
    out = Path(__file__).resolve().parents[1] / "exports"
    export_step(part, str(out / "tie-spacing-jig-v1.step"))
    export_stl(part, str(out / "tie-spacing-jig-v1.stl"), tolerance=0.02, angular_tolerance=0.05)
