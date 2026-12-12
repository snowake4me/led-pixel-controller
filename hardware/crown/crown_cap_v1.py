"""Crown cap v1: a flat disc that closes the open tops of the crown's hooks. One needed.

Build:  uv run --python 3.12 --with build123d hardware/crown/crown_cap_v1.py
Output: hardware/exports/crown-cap-v1-66.step and .stl (fits crown-v2-66)

Why: on 2026-12-10, with the mast lowered and leaned over, a string lifted out of its hook and
came to rest across two hooks. The crown's sleeve top, inner blocks and hook tips all end at the
same height, so a flat disc resting on them shuts every hook at once.

Use: hang the strings, slide the cap down the mast (collar up) until it sits on the crown, then
snug a hose clamp on the pipe directly above the collar. To take a string off, loosen that clamp
and lift the cap. The collar also has a cross hole like the crown's (M4), so the cap can be bolted
through the pipe later in place of the clamp. The cap carries no load; it only stops a slack ribbon from lifting out.

Axes: Z up, Z = 0 the face that sits on the crown. Print as modeled, disc on the bed, no supports.
"""

import sys
from pathlib import Path

from build123d import Cylinder, Pos, Rot, export_step, export_stl

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crown_v2 as CROWN  # noqa: E402

SADDLE_R = CROWN.SIZES["crown-v2-66"]
DISC_T = 3.0
COLLAR_H = 12.0              # keeps the disc square on the pipe and gives the clamp a seat
COLLAR_WALL = 4.0


def build():
    r_tip = CROWN.dims(SADDLE_R)[2]          # the disc reaches the outside of the hook tips
    bore_r = CROWN.MAST_BORE / 2
    cap = Pos(0, 0, DISC_T / 2) * Cylinder(r_tip, DISC_T)
    cap += Pos(0, 0, DISC_T + COLLAR_H / 2) * Cylinder(bore_r + COLLAR_WALL, COLLAR_H)
    cap -= Pos(0, 0, (DISC_T + COLLAR_H) / 2) * Cylinder(bore_r, DISC_T + COLLAR_H + 2)
    # Optional cross hole, the same size as the crown's, for an M4 through-bolt once the crown height
    # is settled. Centered in the collar: 3.8 of plastic above and below it.
    cap -= Pos(0, 0, DISC_T + COLLAR_H / 2) * Rot(0, 90, 0) * Cylinder(
        CROWN.MAST_SCREW_D / 2, 2 * (bore_r + COLLAR_WALL) + 2)
    return cap


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    part = build()
    export_step(part, str(out / "crown-cap-v1-66.step"))
    export_stl(part, str(out / "crown-cap-v1-66.stl"), tolerance=0.03, angular_tolerance=0.1)
    bb = part.bounding_box()
    print(f"cap: {bb.size.X:.1f} across, {bb.size.Z:.1f} tall, bore {CROWN.MAST_BORE:.2f}, "
          f"vol {part.volume / 1000:.1f} cm3, valid {part.is_valid}, solids {len(part.solids())}")
