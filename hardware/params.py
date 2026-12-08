"""Shared dimensions for the tree retrofit parts. Millimeters throughout.

Measured values come from hardware/measurements.md. Change them there first,
then here, then rebuild the parts.
"""

# --- Rail and post (measured 2026-12-06) ---
RAIL_WIDTH_MAX = 139.5      # widest of 138.0, 138.19, 139.51
RAIL_THICKNESS = 38.15
POST_WIDTH = 38.65          # along the rail
POST_DEPTH = 139.5          # across the rail

# --- Tree (measured 2026-12-06) ---
COLLAR_AF_MAX = 60.9        # hex collar across flats: 60.6, 60.85, 60.9
COLLAR_HEIGHT = 70.0
TRUNK_DIAMETER = 20.0       # bottom section over the tinsel wrap; bare tube is 19.5
BASE_DIAMETER = 900.0       # widest branch spread, about 36 in by tape (approximate)

# --- Mast: 3/4 in Schedule 40 PVC (read off the pipe 2026-12-06; nominal sizes) ---
MAST_OD = 26.67
MAST_ID = 20.93

# --- Hardware choices ---
STRAP_WIDTH = 25.0          # 1 in cam buckle lashing straps (confirmed 2026-12-06)
BOLT_DIAMETER = 6.0         # M6 x 100 socket-head cap screws (final, 2026-12-06)
BOLT_NUT_AF = 10.0          # M6 hex nut across flats
BOLT_NUT_T = 6.0            # M6 nyloc nut thickness

# --- Base ring spokes: 5/16"-18 zinc threaded rod, 3 ft lengths cut in half (2026-12-06) ---
# Sized so M8 rod and nuts fit the same holes and pockets: 5/16 in rod is 7.94 and its nut is
# 12.7 across flats and up to 6.9 thick; M8 is 8.0, 13.0 and 6.5.
SPOKE_ROD_D = 8.0
SPOKE_NUT_AF = 13.0
SPOKE_NUT_T = 6.9

# --- Pixels (measured 2026-12-06, by tape, approximate) ---
PIXEL_PITCH = 76.2          # 3 in, center to center along the wire
PIXELS_PER_LEG = 25         # 50 per string, folded at the crown
PIXEL_BASE_D = 11.45        # bullet diameter at the wire end
PIXEL_RIBBON_W = 6.44        # one 3-conductor ribbon, width
PIXEL_RIBBON_T = 1.6         # one ribbon, thickness
STRINGS = 7
