# Art-Net protocol for Fadecandy
#Adapted from https://github.com/chunk100/Glediator-with-Fadecandy

#Fadecandy stuff
import opc, time

#Artnet stuff
from twisted.internet import protocol, endpoints
from twisted.internet.protocol import DatagramProtocol
from twisted.internet import reactor

#Initialise Fadecandy stuff
numLEDs = 350
client = opc.Client('172.20.0.2:7890')
black = (0, 0, 0)
x_size = 14
y_size = 25

# Glediator sends the grid row by row, top row first, 170 pixels (510 channels) per Art-Net
# universe. 350 pixels need 3 universes: 170, 170 and 10. These two values must match
# glediator/scripts/gled_patch_generator.py.
pixels_per_universe = 170
universe_count = 3


gridarray = [ [0],
[1, 0,  49, 50, 99, 100,    149,    150,    199,    200,    249,    250,    299, 300, 349],
[1, 1,  48, 51, 98, 101,    148,    151,    198,    201,    248,    251,    298, 301, 348],
[1, 2,  47, 52, 97, 102,    147,    152,    197,    202,    247,    252,    297, 302, 347],
[1, 3,  46, 53, 96, 103,    146,    153,    196,    203,    246,    253,    296, 303, 346],
[1, 4,  45, 54, 95, 104,    145,    154,    195,    204,    245,    254,    295, 304, 345],
[1, 5,  44, 55, 94, 105,    144,    155,    194,    205,    244,    255,    294, 305, 344],
[1, 6,  43, 56, 93, 106,    143,    156,    193,    206,    243,    256,    293, 306, 343],
[1, 7,  42, 57, 92, 107,    142,    157,    192,    207,    242,    257,    292, 307, 342],
[1, 8,  41, 58, 91, 108,    141,    158,    191,    208,    241,    258,    291, 308, 341],
[1, 9,  40, 59, 90, 109,    140,    159,    190,    209,    240,    259,    290, 309, 340],
[1, 10,	39,	60,	89,	110,	139,	160,	189,	210,	239,    260,    289, 310, 339],
[1, 11,	38,	61,	88,	111,	138,	161,	188,	211,	238,    261,    288, 311, 338],
[1, 12,	37,	62,	87,	112,	137,	162,	187,	212,	237,    262,    287, 312, 337],
[1, 13,	36,	63,	86,	113,	136,	163,	186,	213,	236,    263,    286, 313, 336],
[1, 14,	35,	64,	85,	114,	135,	164,	185,	214,	235,    264,    285, 314, 335],
[1, 15,	34,	65,	84,	115,	134,	165,	184,	215,	234,    265,    284, 315, 334],
[1, 16,	33,	66,	83,	116,	133,	166,	183,	216,	233,    266,    283, 316, 333],
[1, 17,	32,	67,	82,	117,	132,	167,	182,	217,	232,    267,    282, 317, 332],
[1, 18,	31,	68,	81,	118,	131,	168,	181,	218,	231,    268,    281, 318, 331],
[1, 19,	30,	69,	80,	119,	130,	169,	180,	219,	230,    269,    280, 319, 330],
[1, 20,	29,	70,	79,	120,	129,	170,	179,	220,	229,    270,    279, 320, 329],
[1, 21,	28,	71,	78,	121,	128,	171,	178,	221,	228,    271,    278, 321, 328],
[1, 22,	27,	72,	77,	122,	127,	172,	177,	222,	227,    272,    277, 322, 327],
[1, 23,	26,	73,	76,	123,	126,	173,	176,	223,	226,    273,    276, 323, 326],
[1, 24,	25,	74,	75,	124,	125,	174,	175,	224,	225,    274,    275, 324, 325]]

# 2026 retrofit: the strings now hang as an inverted V. Pixel 0 of each string is at the base ring,
# the fold between pixels 24 and 25 is over the crown, and pixel 49 is back at the ring. The table
# above was written for strings that start at the peak, so reverse its rows (row 1 is the top of
# the picture). Remove this line to go back to strings that start at the peak.
gridarray = [gridarray[0]] + gridarray[:0:-1]


class ArtNet(DatagramProtocol):
    def __init__(self):
        self.pixels = [ black ] * numLEDs
        self.received = [False] * (universe_count + 1)

    def write_pixels(self):
        # Send a frame once every universe of it has arrived.
        if all(self.received[1:]):
            client.put_pixels(self.pixels, 1)
            self.received = [False] * (universe_count + 1)

    def datagramReceived(self, data, addr):
        rawbytes = bytearray(data)
        if ((len(rawbytes) > 18) and (rawbytes[0:8] == bytearray(b"Art-Net\x00"))):
            opcode = rawbytes[8] + (rawbytes[9] << 8)
            protocolVersion = (rawbytes[10] << 8) + rawbytes[11]
            if ((opcode == 0x5000) and (protocolVersion >= 14)):
                universe = rawbytes[14] & 0x0F
                rgb_length = (rawbytes[16] << 8) + rawbytes[17]
                end = min(rgb_length + 18, len(rawbytes))

                if 1 <= universe <= universe_count:
                    # n counts pixels across the whole grid, row by row from the top left.
                    n = (universe - 1) * pixels_per_universe
                    idx = 18
                    while (idx + 2 < end) and (n < x_size * y_size):
                        x = n % x_size + 1
                        y = n // x_size + 1
                        self.pixels[gridarray[y][x]] = (rawbytes[idx], rawbytes[idx + 1], rawbytes[idx + 2])
                        idx += 3
                        n += 1

                    self.received[universe] = True
                    self.write_pixels()


reactor.listenUDP(6454, ArtNet())
reactor.run()
