"""Tie tab v2: a small plate the bottom pixel of each leg pushes into, with a slot for the cord.

Build:  uv run --python 3.12 --with build123d hardware/base-ring/tie_tab_v2.py
Output: hardware/exports/tie-tab-v2-a.step/.stl, -b and -c (three web thicknesses for the fit test)

The pixel goes in lens first from the back, the way a bullet pixel mounts in a sign panel, so the
pull from the bungee goes through the pixel body and not through the ribbon. A ball bungee's loop
passes through the slot, goes around the PEX ring and hooks back over its own ball. 14 needed, one
per leg, once the fit test picks a hole size.

v1 result (2026-12-10): the 12.5 hole (two notches) fits the pixel body best, but the 3.0 plate is
far thicker than the groove between the pixel's shoulder and its fins, so the fins cannot snap
past it. v2 keeps the 12.5 hole and sinks a round recess into one face, leaving a thin web around
the hole. The groove has not been measured (about 1.5 to 2 by photo), so v2 is a second fit test:
three tabs that differ only in web thickness, marked with one, two or three notches on the left
edge. The fins spring out into the recess; the shoulder sits on the flat face.

v2 result (2026-12-10): the 1.2 web clicks in but wobbles a little; 1.6 is solid but the fins do
not click past it. The final part ("final" below) is 1.4, the one 0.2 layer step between them,
with no notches.

Axes: X across the tab, Y up when hanging, Z through the thickness. Print flat with the
recess facing up, no supports, outer brim (the v1 test came off the bed without one).
"""

from pathlib import Path

from build123d import Box, Cylinder, Pos, export_step, export_stl

WIDTH = 24.0
LENGTH = 44.0
THICK = 3.0
HOLE_Y = 10.0                # hole center above the tab center; leaves 5.6 of wall above the largest hole
HOLE_D = 12.5                # modeled; prints about 12.15. Best of the v1 test (12.2, 12.5, 12.8)
WEBS = {"a": 1.2, "b": 1.6, "c": 2.0, "final": 1.4}   # plate thickness left around the hole
RECESS_D = 17.0              # clears the fins; leaves a 3.5 full-thickness rim at the top of the tab
SLOT_W = 16.0                # bungee slot: takes both strands of 3/16 in cord side by side
SLOT_H = 6.0
SLOT_Y = -14.0               # leaves 5 of material below the slot
MARK_R = 1.0                 # identification notches on the left edge


def stadium(w, h, t):
    """A rounded-end bar, w wide and h long overall, centered on the origin."""
    long_x = w >= h
    r = min(w, h) / 2
    half = max(w, h) / 2 - r
    bar = Box(2 * half, 2 * r, t) if long_x else Box(2 * r, 2 * half, t)
    for s in (-1, 1):
        bar += Pos(s * half if long_x else 0, 0 if long_x else s * half, 0) * Cylinder(r, t)
    return bar


def build(key):
    tab = stadium(WIDTH, LENGTH, THICK)
    tab -= Pos(0, HOLE_Y, 0) * Cylinder(HOLE_D / 2, THICK + 1)
    depth = THICK - WEBS[key]
    tab -= Pos(0, HOLE_Y, THICK / 2 - depth / 2 + 0.5) * Cylinder(RECESS_D / 2, depth + 1)
    tab -= Pos(0, SLOT_Y, 0) * stadium(SLOT_W, SLOT_H, THICK + 1)
    for i in range("abc".index(key) + 1 if key in "abc" else 0):
        tab -= Pos(-WIDTH / 2, -2.0 - 3.0 * i, 0) * Cylinder(MARK_R, THICK + 1)
    return Pos(0, 0, THICK / 2) * tab


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    for key in WEBS:
        part = build(key)
        export_step(part, str(out / f"tie-tab-v2-{key}.step"))
        export_stl(part, str(out / f"tie-tab-v2-{key}.stl"), tolerance=0.02, angular_tolerance=0.1)
        bb = part.bounding_box()
        print(f"tab {key}: web {WEBS[key]}  {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  "
              f"vol {part.volume / 1000:.2f} cm3  valid {part.is_valid}  solids {len(part.solids())}")
