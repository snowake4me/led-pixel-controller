# Prints a Glediator patch: which Art-Net universe and channels carry each pixel of the grid.
# Pixels go out row by row, top row first, 170 pixels (510 channels) per universe.
# The grid size and pixels_per_universe must match artnet/src/artnet-server_fc.py.
#
#   python gled_patch_generator.py > patch.gled
#
# The presets carry their own copy of the patch. After changing anything here, run
# update_preset_patch.py to rewrite them. Runs under Python 2 and 3.

x_size = 14
y_size = 25
pixel_count = x_size * y_size
pixels_per_universe = 170
universe_count = -(-pixel_count // pixels_per_universe)   # 350 pixels: 3 universes
artnet_host = '172.20.0.3'


def patch_lines():
    lines = ['Patch_Matrix_Size_X=%d' % x_size,
             'Patch_Matrix_Size_Y=%d' % y_size,
             'Patch_Num_Unis=%d' % universe_count]
    ip = str(artnet_host).split('.')
    for uni_id in range(universe_count):
        for i in range(4):
            lines.append('Patch_Uni_ID_%d_IP%d=%s' % (uni_id, i + 1, ip[i]))
        lines.append('Patch_Uni_ID_%d_Net_Nr=0' % uni_id)
        lines.append('Patch_Uni_ID_%d_Sub_Net_Nr=0' % uni_id)
        lines.append('Patch_Uni_ID_%d_Uni_Nr=%d' % (uni_id, uni_id + 1))
        lines.append('Patch_Uni_ID_%d_Num_Ch=%d' % (uni_id, pixels_per_universe * 3))
    n = 0
    for y in range(y_size):
        for x in range(x_size):
            uni_id = n // pixels_per_universe
            ch = (n % pixels_per_universe) * 3
            lines.append('Patch_Pixel_X_%d_Y_%d_Ch_R=%d' % (x, y, ch))
            lines.append('Patch_Pixel_X_%d_Y_%d_Ch_G=%d' % (x, y, ch + 1))
            lines.append('Patch_Pixel_X_%d_Y_%d_Ch_B=%d' % (x, y, ch + 2))
            lines.append('Patch_Pixel_X_%d_Y_%d_Uni_ID=%d' % (x, y, uni_id))
            n += 1
    return lines


if __name__ == '__main__':
    print('#GLEDIATOR Patch File')
    for line in patch_lines():
        print(line)
