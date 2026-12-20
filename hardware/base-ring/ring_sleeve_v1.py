"""Ring sleeve v1: closes the base ring. The two ends of the PEX meet inside it. One needed.

Build:  uv run --python 3.12 --with build123d hardware/base-ring/ring_sleeve_v1.py
Output: hardware/exports/ring-sleeve-v1.step and .stl

A block with a bore for the tube, curved to the ring's radius so the tube is not forced straight.
Push one PEX end in from each side until it stops against the wall in the middle, then run an
M3 screw down through each of the four pilot holes and on through the tube wall. The screws thread
into the sleeve and act as pins through the tube.

Axes: X along the tube, Y toward the outside of the ring, Z up. Print as modeled, flat base on the
bed, in ASA. The bore is a round horizontal hole; no supports.
"""

import sys
from pathlib import Path

from build123d import Axis, Box, Cylinder, Pos, Rot, Torus, export_step, export_stl, fillet

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import spoke_clip_v1 as CLIP  # noqa: E402  (same tube size and screw pilot)

RING_D = 970.0               # ring center line: a 10 ft stick of PEX, uncut
LENGTH = 80.0                # 40 of grip on each tube end
WALL = 4.5
BORE_FIT = 0.8               # bore over the tube, on diameter: a closed bore has to take the oval (16.35)
STOP_T = 2.0                 # wall between the two tube ends
PIN_X = (12.0, 30.0)         # screw positions, each side of the middle

BORE_R = (CLIP.PEX_OD + BORE_FIT) / 2
SIDE = 2 * (BORE_R + WALL)   # block width and height


def build():
    body = Pos(0, 0, SIDE / 2) * Box(LENGTH, SIDE, SIDE)
    body = fillet(body.edges().filter_by(Axis.X).filter_by_position(Axis.Z, SIDE - 0.01, SIDE + 0.01), 6.0)
    # Bore: a slice of the ring itself, whose center is RING_D / 2 away on the inside (-Y).
    block = body
    body -= Pos(0, -RING_D / 2, SIDE / 2) * Torus(RING_D / 2, BORE_R)
    # Solid wall in the middle: each tube end pushes in until it stops against it.
    body += block & Box(STOP_T, 2 * SIDE, 4 * SIDE)
    for x in (-PIN_X[1], -PIN_X[0], PIN_X[0], PIN_X[1]):
        body -= Pos(x, 0, SIDE * 0.75) * Cylinder(CLIP.PIN_PILOT_D / 2, SIDE / 2 + 2)
    return body


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    part = build()
    export_step(part, str(out / "ring-sleeve-v1.step"))
    export_stl(part, str(out / "ring-sleeve-v1.stl"), tolerance=0.05, angular_tolerance=0.2)
    bb = part.bounding_box()
    print(f"sleeve: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  vol {part.volume / 1000:.1f} cm3  "
          f"valid {part.is_valid}  solids {len(part.solids())}")
