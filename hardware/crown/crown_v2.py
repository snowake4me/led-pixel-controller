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
R0 = SADDLE_R - SADDLE_GAP / 2               # inner edge of the gap
R1 = SADDLE_R + SADDLE_GAP / 2               # outer edge of the gap
R_TIP = R1 + TIP_T                           # overall radius
ROOT = SLEEVE_R - 1.0                        # hooks start just inside the sleeve wall
HOOK_DROP = HOOK_DEPTH + (R_TIP - ROOT)      # saddle top down to where the 45 degree underside meets the sleeve
SADDLE_Z = SLEEVE_BELOW + HOOK_DROP          # saddle top
TOP = SADDLE_Z + TIP_H
PITCH = 360.0 / HOOKS
# Room for the two top bullets of each string beside their hook, at the saddle radius.
ROOM = 2 * math.pi * SADDLE_R / HOOKS - HOOK_T - 2 * P.PIXEL_BASE_D


def hook():
    """One hook in the XZ plane, pointing along +X, saddle top at SADDLE_Z."""
    z = SADDLE_Z
    floor = z - HOOK_T / 2                    # flat under the rounded saddle
    profile = Polygon(
        (ROOT, z + TIP_H), (R0, z + TIP_H), (R0, floor), (R1, floor), (R1, z + TIP_H),
        (R_TIP, z + TIP_H), (R_TIP, z - HOOK_DEPTH), (ROOT, z - HOOK_DROP),
        align=None)
    body = extrude(Plane.XZ * profile, amount=HOOK_T / 2, both=True)
    # Rounded saddle: a radial cylinder as thick as the hook.
    body += Pos(SADDLE_R, 0, floor) * Rot(0, 90, 0) * Cylinder(HOOK_T / 2, SADDLE_GAP + 2)
    return body


def build():
    body = Pos(0, 0, TOP / 2) * Cylinder(SLEEVE_R, TOP)
    one = hook()
    for k in range(HOOKS):
        body += Rot(0, 0, k * PITCH) * one
    body -= Pos(0, 0, TOP / 2) * Cylinder(MAST_BORE / 2, TOP + 2)
    # Two M4 screws into the pipe, opposite each other, between hooks where a driver can reach.
    body -= Pos(0, 0, SLEEVE_BELOW / 2) * Rot(0, 0, 90) * Rot(0, 90, 0) * Cylinder(
        MAST_SCREW_D / 2, 2 * SLEEVE_R + 2)
    return body


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    part = build()
    export_step(part, str(out / "crown-v2.step"))
    export_stl(part, str(out / "crown-v2.stl"), tolerance=0.05, angular_tolerance=0.2)
    bb = part.bounding_box()
    print(f"crown: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  vol {part.volume / 1000:.0f} cm3  "
          f"valid {part.is_valid}  solids {len(part.solids())}")
    print(f"hooks {HOOKS}  overall {2 * R_TIP:.0f} across  saddle top {SADDLE_Z:.1f} above the sleeve bottom")
    print(f"spare room beside each hook for its two bullets: {ROOM:.1f}")
    drop = (P.PIXEL_PITCH - math.pi * HOOK_T / 2) / 2
    print(f"each top pixel hangs about {drop:.0f} below the saddle")
