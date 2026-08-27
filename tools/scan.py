"""Scan every extracted file for known Amiga compression magics and for a 4-byte size prefix."""
import os, sys, struct, math, collections

MAGIC = [b'RNC\x01', b'RNC\x02', b'IMP!', b'ATN!', b'PP20', b'PP11', b'XPKF',
         b'CrM!', b'CrM2', b'LZX', b'RJP', b'SQSH', b'\x00\x00\x03\xf3']

def ent(b):
    if not b: return 0.0
    c = collections.Counter(b); n = len(b)
    return -sum(v/n * math.log2(v/n) for v in c.values())

for root, dirs, files in os.walk(sys.argv[1]):
    dirs.sort(); files.sort()
    for f in files:
        p = os.path.join(root, f)
        d = open(p, 'rb').read()
        hits = [m.decode('latin-1', 'replace') for m in MAGIC if m in d[:64]]
        pre = struct.unpack_from('>I', d)[0] if len(d) >= 4 else -1
        tag = 'size+4' if pre == len(d) - 4 else ('size' if pre == len(d) else '')
        rel = os.path.relpath(p, sys.argv[1]).replace(chr(92), '/')
        print('%-28s %8d  ent=%.3f  pre=%-10d %-8s %s'
              % (rel, len(d), ent(d), pre, tag, ','.join(hits)))
