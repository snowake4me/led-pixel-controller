"""Crown v2: seven open hooks on a sleeve that slides on the mast.

Build:  uv run --python 3.12 --with build123d hardware/crown/crown_v2.py
Output: hardware/exports/crown-v2.step and crown-v2.stl

Decision record: specs/SPEC-2026-12-07-crown.md. Replaces crown v1 (plate, posts and cap).

One hook per string. The ribbon between pixels 25 and 26 is laid over the rounded saddle of a hook,
in the gap between the hook's inner block and its upturned tip, and the two legs hang down either
side of the hook. That gap is narrower than a bullet, so a fold cannot pull right over. No cap:
each string lifts off on its own.

The sleeve is open at both ends. Slide the crown down the mast, hang the strings, push the crown up
until they are snug, then drive two M4 screws through the sleeve into the pipe. The pipe can stand
proud above the crown for a star.

Axes: Z up, Z = 0 the bottom of the sleeve. Print as modeled, sleeve standing on the bed, in ASA.
The hooks grow outward at 45 degrees; no supports.
"""

import math
import sys
from pathlib import Path

from build123d import Cylinder, Plane, Polygon, Pos, Rot, export_step, export_stl, extrude

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import params as P  # noqa: E402

# ---------------- Design parameters ----------------
HOOKS = P.STRINGS            # 7
MAST_BORE = P.MAST_OD + 0.6  # same fit as the mount socket
SLEEVE_WALL = 5.0
SADDLE_R = 36.0              # mast axis to the middle of each saddle
SADDLE_GAP = 8.0             # radial gap the ribbon sits in: over a ribbon (6.44), under a bullet (11.45)
HOOK_T = 8.0                 # hook thickness; its top is a full round, so the ribbon bends on a 4 radius
TIP_T = 5.0                  # upturned tip, radially
TIP_H = 10.0                 # tip and inner block, above the saddle top
HOOK_DEPTH = 8.0             # plastic under the saddle at the tip end
SLEEVE_BELOW = 14.0          # plain sleeve below the hooks, for the screws
MAST_SCREW_D = 4.4           # clearance for M4

assert P.PIXEL_RIBBON_W < SADDLE_GAP < P.PIXEL_BASE_D

# ---------------- Derived ----------------
SLEEVE_R = MAST_BORE / 2 + SLEEVE_WALL
ROOT = SLEEVE_R - 1.0                        # hooks start just inside the sleeve wall
PITCH = 360.0 / HOOKS
# Sizes built: name -> saddle radius. Overall width is 2 * (saddle radius + 9).
SIZES = {"crown-v2": SADDLE_R, "crown-v2-76": 29.0, "crown-v2-66": 24.0}


def dims(saddle_r):
    """(inner edge of the gap, outer edge, overall radius, saddle top height, part top height)."""
    r0 = saddle_r - SADDLE_GAP / 2
    r1 = saddle_r + SADDLE_GAP / 2
    r_tip = r1 + TIP_T
    assert r0 >= SLEEVE_R, "saddle gap would cut into the sleeve"
    saddle_z = SLEEVE_BELOW + HOOK_DEPTH + (r_tip - ROOT)   # 45 degree underside down to the sleeve
    return r0, r1, r_tip, saddle_z, saddle_z + TIP_H


def hook(saddle_r):
    """One hook in the XZ plane, pointing along +X."""
    r0, r1, r_tip, z, top = dims(saddle_r)
    floor = z - HOOK_T / 2                    # flat under the rounded saddle
    profile = Polygon(
        (ROOT, top), (r0, top), (r0, floor), (r1, floor), (r1, top),
        (r_tip, top), (r_tip, z - HOOK_DEPTH), (ROOT, SLEEVE_BELOW),
        align=None)
    body = extrude(Plane.XZ * profile, amount=HOOK_T / 2, both=True)
    # Rounded saddle: a radial cylinder as thick as the hook.
    body += Pos(saddle_r, 0, floor) * Rot(0, 90, 0) * Cylinder(HOOK_T / 2, SADDLE_GAP + 2)
    return body


def build(saddle_r=SADDLE_R):
    top = dims(saddle_r)[4]
    body = Pos(0, 0, top / 2) * Cylinder(SLEEVE_R, top)
    one = hook(saddle_r)
    for k in range(HOOKS):
        body += Rot(0, 0, k * PITCH) * one
    body -= Pos(0, 0, top / 2) * Cylinder(MAST_BORE / 2, top + 2)
    # One cross hole for an M4 through-bolt (or two screws), between hooks where a driver can reach.
    body -= Pos(0, 0, SLEEVE_BELOW / 2) * Rot(0, 0, 90) * Rot(0, 90, 0) * Cylinder(
        MAST_SCREW_D / 2, 2 * SLEEVE_R + 2)
    return body


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    for name, saddle_r in SIZES.items():
        part = build(saddle_r)
        r0, r1, r_tip, saddle_z, top = dims(saddle_r)
        export_step(part, str(out / f"{name}.step"))
        export_stl(part, str(out / f"{name}.stl"), tolerance=0.05, angular_tolerance=0.2)
        between = 2 * r_tip * math.sin(math.pi / HOOKS) - HOOK_T
        print(f"{name}: {2 * r_tip:.0f} across, {top:.1f} tall, vol {part.volume / 1000:.0f} cm3, "
              f"between hook tips {between:.0f}, valid {part.is_valid}, solids {len(part.solids())}")
