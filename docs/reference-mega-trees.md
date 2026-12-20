# Reference: other people's printed mega trees

Read on 2026-12-07 for ideas. Summaries in our own words; the models themselves are not copied here.
Check each page's license before reusing any file.

## Heavy-Duty 10-Foot Mega Tree (guyfromcanada)

https://makerworld.com/en/models/3535560-heavy-duty-10-foot-mega-tree-wled-xlights

- Mast and 8 spokes of 3/4 in EMT conduit; spokes 17.5 in (445), pushed into sockets in a printed hub.
- Base ring: one 10 ft stick of 3/4 in PEX-B, uncut, which makes a 38 in ring.
- Ring closed with a printed curved coupler: both ends push in to a solid wall in the middle.
- Spoke ends carry printed mounts with a closed cradle the PEX threads through. A builder's tip in the
  comments: put all the mounts on the PEX first, then flex the ring onto the spokes.
- Strings are 100-pixel loops hung as an inverted V over slots in a top "crown", so one string makes
  two columns and every connection is at the bottom. Same layout as ours.
- Bottom of each string: a 4 in mini ball bungee through a small printed clip on the ring.
- Crown slides on the mast. It is held with a clamp while stringing, pushed up to tension the
  strings, then fixed with one 1/4 in bolt through the mast. A cap slides over the crown to stop
  strings lifting off.
- Print advice: PETG, ABS or ASA, 4 to 5 walls, 15 to 20% gyroid, no supports.

## christmas.megatree.Dad'sHobbies (Arizzle)

https://makerworld.com/en/models/1994159-christmas-megatree-dad-shobbies

- 3/4 in EMT mast, 8 spokes of 1/2 in EMT (718 each for a 5 ft base), bolted with 1/4 in bolts using
  printed drill guides.
- Base ring: 1/2 in PEX-B, held to the spoke-end mounts with zip ties, closed with a bought
  1/2 in brass PEX crimp coupling.
- Top plate with slots (up to 64 strands). Same routine: clamp, string, push up to tension, drill,
  two bolts.
- 4 in ball bungees at the bottom.

## Mega Tree Topper (BeardedGing)

https://makerworld.com/en/models/2024977-mega-tree-topper

- Dome that fits over 1-1/2 in Schedule 40 PVC, fixed with screws around its base.
- 10 open hooks around the outside for the strings; no cap.
- A separate star bolts on top. PETG, 3 walls, 25% infill, 109 g.
- License: MakerWorld Exclusive License.

## Mini mega tree (cowboyjeeper)

Not read as a page; known only from its project file. Two parts: a bottom piece and a 32-pixel
topper, on a 1/2 in rebar stand. License: Standard Digital File License.

## Local copies

Billy downloaded three project files on 2026-12-07 into `hardware/reference/`. They are ignored by
git (see `.gitignore`), because both licenses forbid passing the files on and this repo is public.
Look at them and measure them freely; do not publish them or parts derived from them.

| File | Design | License |
| --- | --- | --- |
| `MegaTree.3mf` | Heavy-Duty 10-Foot Mega Tree: base hub, 8 outriggers, topper, topper cap, PEX coupler, pixel clips (5 plates) | MakerWorld Exclusive |
| `Mega+Tree+Topper.3mf` | Mega Tree Topper: one body | MakerWorld Exclusive |
| `Mini+Mega+Seed+Pixel+Tree.3mf` | Mini mega tree: bottom and 32-pixel topper | Standard Digital File |

The Dad'sHobbies design was not downloaded.

## What we took from these

- Uncut 10 ft stick for the ring (38 in): confirmed by the first build.
- Printed curved sleeve with a center stop to close the ring: `hardware/base-ring/ring_sleeve_v1.py`.
- Ball bungees for the 14 string ends at the ring.
- For the crown, still to be redrawn: slide on the mast and push up to tension, then pin; open hooks
  so each string lifts off on its own; leave the mast top free for a star.
