"""Tie tab v3: hole-size fit test at the final 1.4 plate thickness.

Build:  uv run --python 3.12 --with build123d hardware/base-ring/tie_tab_v3.py
Output: hardware/exports/tie-tab-v3-a.step/.stl, -b and -c

v2 result on the tree (2026-12-12): the 1.4 plate at the hole is right, but the 12.5 hole (prints
about 12.15) is too big. Daylight shows all the way around the pixel, so the fins have nothing to
catch on and some pixels are working out of their tabs. The 12.5 size was picked on the v1 test,
where the plate was 3.0 thick and the hole had to pass the body, not sit in the groove.

v3 is the same tab with three smaller holes, marked with one, two or three notches on the left
edge. Everything else comes from v2.

v3 result (2026-12-12): the 12.2 hole (three notches) is right. The 11.9 hole would not pass the
pixel at all. The final part ("final" below) is 12.2 with no notches: 14 needed, one per leg.

Ideas for the next revision (Billy, 2026-12-12), not done:
- A V-shaped or narrower cord slot, so the cord centers itself and pulls down the middle of the
  tab and not off to one side.
- A visible mark that changes with each revision. The v2 and v3 finals look identical, and they
  had to be kept apart by hand.
"""

from pathlib import Path

from build123d import Cylinder, Pos, export_step, export_stl

import tie_tab_v2 as V2

WEB = 1.4
HOLES = {"a": 11.6, "b": 11.9, "c": 12.2, "final": 12.2}    # modeled; expect about 11.25, 11.55, 11.85 printed


def build(key):
    V2.WEBS["v3"] = WEB
    V2.HOLE_D = HOLES[key]
    tab = V2.build("v3")
    for i in range("abc".index(key) + 1 if key in "abc" else 0):
        tab -= Pos(-V2.WIDTH / 2, -2.0 - 3.0 * i, V2.THICK / 2) * Cylinder(V2.MARK_R, V2.THICK + 1)
    return tab


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "exports"
    for key in HOLES:
        part = build(key)
        export_step(part, str(out / f"tie-tab-v3-{key}.step"))
        export_stl(part, str(out / f"tie-tab-v3-{key}.stl"), tolerance=0.02, angular_tolerance=0.1)
        bb = part.bounding_box()
        print(f"tab {key}: hole {HOLES[key]}  {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  "
              f"vol {part.volume / 1000:.2f} cm3  valid {part.is_valid}  solids {len(part.solids())}")
