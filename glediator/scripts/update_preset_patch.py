# Rewrites the patch and matrix size inside every preset in glediator/presets so they match
# gled_patch_generator.py. Scenes and everything else in each preset are left alone.
#
#   python3 glediator/scripts/update_preset_patch.py
#
# Run on the Mac after changing the grid size, then commit the presets. Not used in the container.

import glob
import os

import gled_patch_generator as gen

here = os.path.dirname(os.path.abspath(__file__))
drop = ('Patch_', 'MO_Output_Matrix_Size_X', 'MO_Output_Matrix_Size_Y')
new = gen.patch_lines() + ['MO_Output_Matrix_Size_X=%d' % gen.x_size,
                           'MO_Output_Matrix_Size_Y=%d' % gen.y_size]

for path in sorted(glob.glob(os.path.join(here, '..', 'presets', '*.gled'))):
    with open(path) as f:
        lines = f.read().split('\n')
    kept = [l for l in lines if not l.startswith(drop)]
    while kept and kept[-1] == '':
        kept.pop()
    with open(path, 'w') as f:
        f.write('\n'.join(kept + new) + '\n')
    print('%s: %d lines kept, %d patch lines written' % (os.path.basename(path), len(kept), len(new)))
