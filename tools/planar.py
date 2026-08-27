"""Render a 64,000-byte screen from the disc, testing the two ways it could be
stored: eight interleaved bitplanes and one byte per pixel.

320x200 at 8 planes and 320x200 chunky are the same 64,000 bytes, so the file
size does not decide it; the picture does.
"""
import sys, os
from PIL import Image

W, H, P = 320, 200, 8
BPR = W // 8                                     # 40 bytes per plane row


def pal(path):
    d = open(path, 'rb').read()
    return [tuple(d[i*3:i*3+3]) for i in range(256)]


def chunky(d):
    return bytearray(d[:W*H])


def interleaved(d):
    """One row = eight plane-rows in a row, plane 0 first (Amiga's usual)."""
    px = bytearray(W*H)
    for y in range(H):
        base = y * BPR * P
        for p in range(P):
            row = base + p*BPR
            for xb in range(BPR):
                b = d[row+xb]
                if not b:
                    continue
                o = y*W + xb*8
                for k in range(8):
                    if b & (0x80 >> k):
                        px[o+k] |= 1 << p
    return px


def separated(d):
    """All of plane 0, then all of plane 1, ..."""
    px = bytearray(W*H)
    for p in range(P):
        base = p * BPR * H
        for y in range(H):
            row = base + y*BPR
            for xb in range(BPR):
                b = d[row+xb]
                if not b:
                    continue
                o = y*W + xb*8
                for k in range(8):
                    if b & (0x80 >> k):
                        px[o+k] |= 1 << p
    return px


MODES = dict(chunky=chunky, inter=interleaved, sep=separated)

if __name__ == '__main__':
    src, palfile, mode, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    d = open(src, 'rb').read()
    im = Image.frombytes('P', (W, H), bytes(MODES[mode](d)))
    flat = []
    for r, g, b in pal(palfile):
        flat += [r, g, b]
    im.putpalette(flat)
    im.convert('RGB').save(out)
    print(out)
