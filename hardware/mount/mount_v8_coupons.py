"""Small test prints cut from Mount v8, to check fits and bridges before the full print.

Build:  uv run --python 3.12 --with build123d hardware/mount/mount_v8_coupons.py
Output: hardware/exports/mount-v8-coupon-*.stl

Print them the same way up as the full part: top face on the bed (lips pointing up).
"""

from pathlib import Path

from build123d import Box, Pos, export_stl

import mount_v8 as M

part = M.build()
out = Path(__file__).resolve().parents[1] / "exports"


def crop(x0, x1, y0, y1, z0, z1):
    box = Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)
    return part & box


# 1. Socket fit: the top 15 of the block around both sockets. Checks that the
#    collar and the pipe slide in after ASA shrinkage.
fit = crop(M.HEX_X - M.HEX_R - 5, M.MAST_X + M.MAST_BORE / 2 + 5,
           -M.HEX_AF / 2 - 6, M.HEX_AF / 2 + 6,
           M.BLOCK_TOP - 15, M.BLOCK_TOP)

# 2. Strap end: one end of the block from just under the strap tunnel to the top.
#    Checks the tunnel bridge, the tether hole and the cable-tie slots.
end = crop(M.LENGTH / 2 - (M.END_WALL + M.STRAP_SLOT_W + M.INNER_WALL), M.LENGTH / 2,
           -M.BLOCK_W / 2, M.BLOCK_W / 2,
           M.TUNNEL_Z - 4, M.BLOCK_TOP)

# 3. Rail fit: one end of the plate and both lips, with a strap window in each lip.
#    Checks the gap over the rail, the lip depth, and that a tight strap wraps the
#    rail's bottom corners and bears on its underside.
rail = crop(M.LENGTH / 2 - (M.END_WALL + M.STRAP_SLOT_W + M.INNER_WALL), M.LENGTH / 2,
            -M.WIDTH / 2, M.WIDTH / 2,
            M.LIP_BOTTOM, M.PLATE_T)

for name, shape in (("socket-fit", fit), ("strap-end", end), ("rail-fit", rail)):
    export_stl(shape, str(out / f"mount-v8-coupon-{name}.stl"), tolerance=0.05, angular_tolerance=0.2)
    bb = shape.bounding_box()
    print(f"{name:11s} {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}  "
          f"vol {shape.volume / 1000:.0f} cm3  solids={len(shape.solids())}")
