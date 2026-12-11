"""Tie tab v1: a small plate the bottom pixel of each leg pushes into, with a slot for the bungee.

Build:  uv run --python 3.12 --with build123d hardware/base-ring/tie_tab_v1.py
Output: hardware/exports/tie-tab-v1-a.step/.stl, -b and -c (three hole sizes for the fit test)

The pixel goes in lens first from the back, the way a bullet pixel mounts in a sign panel, so the
pull from the bungee goes through the pixel body and not through the ribbon. A ball bungee's loop
passes through the slot, goes around the PEX ring and hooks back over its own ball. 14 needed, one
per leg, once the fit test picks a hole size.

The seat diameter of the pixel has not been measured, so v1 is a fit test: three tabs that differ
only in the hole. Round holes print 0.3 to 0.4 small (hardware/measurements.md). Each tab carries
one, two or three notches on its left edge so they can be told apart.

Axes: X across the tab, Y up when hanging, Z through the thickness. Print flat, no supports.
"""

from pathlib import Path

from build123d import Box, Cylinder, Pos, export_step, export_stl

WIDTH = 24.0
LENGTH = 44.0
THICK = 3.0
HOLE_Y = 10.0                # hole center above the tab center; leaves 5.6 of wall above the largest hole
HOLES = {"a": 12.2, "b": 12.5, "c": 12.8}   # modeled; expect about 11.85, 12.15, 12.45 printed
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
    tab -= Pos(0, HOLE_Y, 0) * Cylinder(HOLES[key] / 2, THICK + 1)
    tab -= Pos(0, SLOT_Y, 0) * stadium(SLOT_W, SLOT_H, THICK + 1)
    for i in range("abc".index(key) + 1):
        tab -= Pos(-WIDTH / 2, -2.0 - 3.0 * i, 0) * Cylinder(MARK_R, THICK + 1)
    return Pos(0, 0, THICK / 2) * tab


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    for key in HOLES:
        part = build(key)
        export_step(part, str(out / f"tie-tab-v1-{key}.step"))
        export_stl(part, str(out / f"tie-tab-v1-{key}.stl"), tolerance=0.02, angular_tolerance=0.1)
        bb = part.bounding_box()
        print(f"tab {key}: hole {HOLES[key]}  {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  "
              f"vol {part.volume / 1000:.2f} cm3  valid {part.is_valid}  solids {len(part.solids())}")
