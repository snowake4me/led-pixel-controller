"""Whole-frame overview: every part in place, to scale.

Build:  uv run --python 3.12 --with build123d --with matplotlib hardware/frame_overview.py
Output: docs/images/frame-overview.png   labeled side and top views
        hardware/exports/frame-assembly.step   3D assembly for Fusion

This is a picture of the plan, not a part to print. The mount and crown are the real models. The
rail, trunk, mast, spokes, ring and strings are plain shapes at their planned sizes and positions.
The ring clips and trunk clips are not designed yet and are not shown.

Axes as in the mount: X along the rail, Y across it, Z up from the rail top.
"""

import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon as MplPolygon, Rectangle
from build123d import Box, Compound, Cylinder, Plane, Pos, Torus, Vector, export_step

HERE = Path(__file__).resolve().parent
for sub in ("", "mount", "crown"):
    sys.path.insert(0, str(HERE / sub))
import params as P  # noqa: E402
import mount_v9 as M  # noqa: E402
import crown_v1 as C  # noqa: E402

# ---------------- The plan, in numbers ----------------
TREE_HEIGHT = 1727.0         # bottom of the socket to the tip, measured 2026-12-07
COLLAR_SEAT_Z = M.PLATE_T + M.SOCKET_FLOOR_CHAMFER   # where the collar sits in the mount
TIP_Z = COLLAR_SEAT_Z + TREE_HEIGHT
TRUNK_D = 20.0
RING_D = 970.0               # ring center line, centered on the trunk
RING_TUBE_D = 15.9           # 1/2 in PEX, nominal
RING_Z = M.SPOKE_Z + P.SPOKE_ROD_D / 2 + RING_TUBE_D / 2   # resting on the spokes
SPOKE_LEN = 457.0            # 3 ft rod cut in half
FOLD_Z = 1890.0              # crown plate top: where the folds sit (final value set by hanging)
CROWN_Z = FOLD_Z - C.PLATE_T                # underside of the crown plate
MAST_BOTTOM_Z = M.PLATE_T
MAST_TOP_Z = FOLD_Z + C.SLEEVE_H            # pipe end, up inside the crown
COLUMNS = 2 * P.STRINGS
RAIL_SHOWN = 1200.0
POST_SHOWN = 500.0


def spoke_span(angle):
    """(inner end, outer end) of a spoke, as distance from the trunk axis."""
    inner = M.spoke_seat_radius(angle) - M.SPOKE_GRIP - M.SPOKE_NUT_SLOT[0] - 2.0
    return inner, inner + SPOKE_LEN


def column_ends(k):
    """(top, bottom) points of string column k: crown notch to ring."""
    a = math.radians(k * 360.0 / COLUMNS)
    top = (M.MAST_X + C.RADIUS * math.cos(a), C.RADIUS * math.sin(a), FOLD_Z)
    bottom = (M.HEX_X + RING_D / 2 * math.cos(a), RING_D / 2 * math.sin(a), RING_Z)
    return top, bottom


def rod(p0, p1, d):
    v = Vector(*p1) - Vector(*p0)
    return Plane(origin=p0, z_dir=v.normalized()) * Pos(0, 0, v.length / 2) * Cylinder(d / 2, v.length)


def named(shape, label, color):
    shape.label, shape.color = label, color
    return shape


def assembly():
    parts = [
        named(Pos(0, 0, -P.RAIL_THICKNESS / 2) * Box(RAIL_SHOWN, P.RAIL_WIDTH_MAX, P.RAIL_THICKNESS),
              "deck rail", "SaddleBrown"),
        named(Pos(0, 0, -P.RAIL_THICKNESS - POST_SHOWN / 2) * Box(38.6, P.RAIL_WIDTH_MAX, POST_SHOWN),
              "rail post", "SaddleBrown"),
        named(M.build(), "mount v8", "DarkOliveGreen"),
        named(rod((M.HEX_X, 0, COLLAR_SEAT_Z), (M.HEX_X, 0, TIP_Z), TRUNK_D), "tree trunk", "DarkGreen"),
        named(rod((M.MAST_X, 0, MAST_BOTTOM_Z), (M.MAST_X, 0, MAST_TOP_Z), P.MAST_OD), "mast (PVC)", "White"),
        named(Pos(M.MAST_X, 0, CROWN_Z) * C.build(), "crown", "DarkOliveGreen"),
        named(Pos(M.HEX_X, 0, RING_Z) * Torus(RING_D / 2, RING_TUBE_D / 2), "base ring (PEX)", "White"),
    ]
    for a in M.SPOKE_ANGLES:
        r0, r1 = spoke_span(a)
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        parts.append(named(rod((M.HEX_X + r0 * c, r0 * s, M.SPOKE_Z), (M.HEX_X + r1 * c, r1 * s, M.SPOKE_Z),
                               P.SPOKE_ROD_D), f"spoke {a}", "Silver"))
    for k in range(COLUMNS):
        top, bottom = column_ends(k)
        parts.append(named(rod(top, bottom, 4.0), f"string column {k + 1}", "Red"))
    return Compound(children=parts, label="tree frame")


def drawing(path):
    fig, (ax, tp) = plt.subplots(1, 2, figsize=(17, 13), gridspec_kw={"width_ratios": [1.15, 1]})
    olive, wood, red = "#6b7a3a", "#8b5a2b", "#c0392b"

    # ---- Side view, looking across the rail ----
    ax.add_patch(Rectangle((-RAIL_SHOWN / 2, -P.RAIL_THICKNESS), RAIL_SHOWN, P.RAIL_THICKNESS, fc=wood, ec="k"))
    ax.add_patch(Rectangle((-19.3, -P.RAIL_THICKNESS - POST_SHOWN), 38.6, POST_SHOWN, fc=wood, ec="k"))
    ax.add_patch(MplPolygon([(M.HEX_X - 450, 330), (M.HEX_X + 450, 330), (M.HEX_X + 25, TIP_Z), (M.HEX_X - 25, TIP_Z)],
                            fc="#2e7d32", alpha=0.18, ec="none"))
    ax.add_patch(Rectangle((-M.LENGTH / 2, M.LIP_BOTTOM), M.LENGTH, M.BLOCK_TOP - M.LIP_BOTTOM, fc=olive, ec="k"))
    ax.add_patch(Rectangle((M.HEX_X - TRUNK_D / 2, COLLAR_SEAT_Z), TRUNK_D, TREE_HEIGHT, fc="#1b5e20", ec="none"))
    ax.add_patch(Rectangle((M.MAST_X - P.MAST_OD / 2, MAST_BOTTOM_Z), P.MAST_OD, MAST_TOP_Z - MAST_BOTTOM_Z,
                           fc="white", ec="k", lw=0.8))
    ax.add_patch(Rectangle((M.MAST_X - C.RADIUS, CROWN_Z), 2 * C.RADIUS, C.TOP, fc=olive, ec="k"))
    ax.add_patch(MplPolygon([(M.MAST_X - C.SLEEVE_R, FOLD_Z), (M.MAST_X - C.SLEEVE_R, FOLD_Z + C.SLEEVE_H),
                             (M.MAST_X, FOLD_Z + C.SLEEVE_H + C.SLEEVE_R), (M.MAST_X + C.SLEEVE_R, FOLD_Z + C.SLEEVE_H),
                             (M.MAST_X + C.SLEEVE_R, FOLD_Z)], fc=olive, ec="k"))
    for a in (0, 180):
        r0, r1 = spoke_span(a)
        sgn = 1 if a == 0 else -1
        ax.plot([M.HEX_X + sgn * r0, M.HEX_X + sgn * r1], [M.SPOKE_Z] * 2, color="#777", lw=2.5)
    for sgn in (-1, 1):
        ax.add_patch(Circle((M.HEX_X + sgn * RING_D / 2, RING_Z), RING_TUBE_D / 2 + 4, fc="white", ec="k"))
    for k in range(COLUMNS):
        top, bottom = column_ends(k)
        ax.plot([top[0], bottom[0]], [top[2], bottom[2]], color=red, lw=1.1, alpha=0.75)

    def note(text, xy, xytext):
        ax.annotate(text, xy=xy, xytext=xytext, fontsize=10.5, va="center",
                    arrowprops=dict(arrowstyle="-", color="#444", lw=0.8))

    lx = 620
    note("CROWN (printed)\nsits on the mast end;\nthe 7 folds hang here", (M.MAST_X + C.RADIUS, FOLD_Z), (lx - 250, 2010))
    note(f"Tip of the tree\n{TIP_Z:.0f} above the rail", (M.HEX_X, TIP_Z), (-880, 1800))
    note(f"Crown is about {FOLD_Z - TIP_Z:.0f}\nabove the tip", (M.MAST_X - C.RADIUS, FOLD_Z), (-880, 1960))
    note("MAST: 3/4 in PVC,\nabout 75 in long,\nruns up beside the trunk", (M.MAST_X + P.MAST_OD / 2, 1150), (lx - 250, 1300))
    note("Tree trunk (the tree itself\nstays; branches fill the cone)", (M.HEX_X - TRUNK_D / 2, 900), (-880, 1050))
    note("14 STRING COLUMNS\n7 strings, each folded in half\nover the crown: up one\ncolumn, down the next", (-250, 950), (-880, 600))
    note("BASE RING: 1/2 in PEX hoop,\n900 across. Every column\nties off here", (M.HEX_X + RING_D / 2, RING_Z), (lx - 250, 420))
    note("6 SPOKES: 5/16 in threaded rod,\n18 in each, bolted into the\nmount's hub. They carry the ring", (300, M.SPOKE_Z), (lx - 250, 190))
    note("MOUNT (printed, printing now):\nholds trunk and mast, strapped\nto the rail, hub for the spokes", (-M.LENGTH / 2, 40), (-880, 230))
    note("Deck rail and post", (-400, -20), (-880, -200))
    note("7 CAT6 feeds arrive\nat the mast side", (M.MAST_X + 60, 110), (lx - 250, -150))
    ax.set_xlim(-900, 900); ax.set_ylim(-560, 2120); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("Side view (looking across the rail)", fontsize=14)

    # ---- Top view ----
    tp.add_patch(Rectangle((-RAIL_SHOWN / 2, -P.RAIL_WIDTH_MAX / 2), RAIL_SHOWN, P.RAIL_WIDTH_MAX, fc=wood, ec="k", alpha=0.55))
    tp.add_patch(Rectangle((-M.LENGTH / 2, -M.WIDTH / 2), M.LENGTH, M.WIDTH, fc=olive, ec="k"))
    tp.add_patch(Circle((M.HEX_X, 0), RING_D / 2, fc="none", ec="k", lw=5))
    tp.add_patch(Circle((M.HEX_X, 0), RING_D / 2, fc="none", ec="white", lw=3.4))
    for a in M.SPOKE_ANGLES:
        r0, r1 = spoke_span(a)
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        tp.plot([M.HEX_X + r0 * c, M.HEX_X + r1 * c], [r0 * s, r1 * s], color="#777", lw=2.5)
    for k in range(COLUMNS):
        top, bottom = column_ends(k)
        tp.plot([top[0], bottom[0]], [top[1], bottom[1]], color=red, lw=1.1, alpha=0.75)
        tp.add_patch(Circle(bottom[:2], 9, fc=red, ec="none"))
    tp.add_patch(Circle((M.MAST_X, 0), C.RADIUS, fc=olive, ec="k", alpha=0.9))
    tp.add_patch(Circle((M.MAST_X, 0), P.MAST_OD / 2, fc="white", ec="k"))
    tp.add_patch(Circle((M.HEX_X, 0), TRUNK_D / 2, fc="#1b5e20", ec="k"))

    def tnote(text, xy, xytext):
        tp.annotate(text, xy=xy, xytext=xytext, fontsize=10.5, va="center", ha="center",
                    arrowprops=dict(arrowstyle="-", color="#444", lw=0.8))

    tnote("Trunk", (M.HEX_X, 0), (-150, -230))
    tnote("Mast and crown\n(54 from the trunk,\nalong the rail)", (M.MAST_X + 30, 30), (230, 250))
    tnote("Spoke", (M.HEX_X + 300 * math.cos(math.radians(120)), 300 * math.sin(math.radians(120))), (-330, 150))
    tnote("Base ring", (M.HEX_X + 450 * math.cos(math.radians(200)), 450 * math.sin(math.radians(200))), (-560, -330))
    tnote("Column tie-off\n(14 around the ring)", column_ends(12)[1][:2], (330, -560))
    tnote("Rail", (480, 0), (560, 200))
    tp.set_xlim(-700, 700); tp.set_ylim(-640, 640); tp.set_aspect("equal"); tp.axis("off")
    tp.set_title("Top view (looking down)", fontsize=14)

    fig.suptitle("Pixel tree frame: how the parts go together (to scale, millimeters)", fontsize=16)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(path, dpi=110)


if __name__ == "__main__":
    img = HERE.parent / "docs" / "images" / "frame-overview.png"
    drawing(img)
    export_step(assembly(), str(HERE / "exports" / "frame-assembly.step"))
    print(f"tip {TIP_Z:.0f}  fold {FOLD_Z:.0f}  mast {MAST_TOP_Z - MAST_BOTTOM_Z:.0f} long  ring z {RING_Z:.0f}")
    for a in M.SPOKE_ANGLES:
        r0, r1 = spoke_span(a)
        print(f"spoke {a:3d}: {r0:.0f} to {r1:.0f} from the trunk axis, {r1 - RING_D / 2:.0f} past the ring")
    legs = [math.dist(*column_ends(k)) for k in range(COLUMNS)]
    print(f"column straight-line length {min(legs):.0f} to {max(legs):.0f}; wire per leg about "
          f"{P.PIXEL_PITCH * (P.PIXELS_PER_LEG - 0.5):.0f}")
