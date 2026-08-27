"""Unpack every .Pak on the disc into _work/unpak/, keeping the directory tree.

The five LevelN/Legends.Pak are not .Pak streams at the top level: each is a
hunk file whose single CODE hunk *is* one, so they are unwrapped first.
"""
import os, sys, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pak import unpack

SRC, DST = '_work/ext', '_work/unpak'
HUNK_HEADER = bytes([0, 0, 3, 0xF3])

def stream_of(d):
    """Return the .Pak stream inside a file, and how it was wrapped."""
    if len(d) >= 4 and struct.unpack_from('>I', d, 0)[0] == len(d) - 4:
        return d, 'plain'
    if d[:4] == HUNK_HEADER:
        first, last = struct.unpack_from('>II', d, 12)
        o = 20 + 4 * (last - first + 1)               # past the size table
        if struct.unpack_from('>I', d, o)[0] & 0x3FFFFFFF == 0x3E9:   # HUNK_CODE
            n = struct.unpack_from('>I', d, o + 4)[0] * 4
            body = d[o + 8: o + 8 + n]
            if struct.unpack_from('>I', body, 0)[0] == len(body) - 4:
                return body, 'hunk'
    return None, None

def main():
    rows = []
    for root, dirs, files in os.walk(SRC):
        dirs.sort(); files.sort()
        for f in files:
            if not f.lower().endswith('.pak'):
                continue
            p = os.path.join(root, f)
            rel = os.path.relpath(p, SRC).replace(os.sep, '/')
            body, kind = stream_of(open(p, 'rb').read())
            if body is None:
                print('%-28s  not a .Pak stream' % rel); continue
            u, crc, n = unpack(body)
            out = os.path.join(DST, rel + '.bin')
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'wb').write(u)
            rows.append((rel, kind, os.path.getsize(p), n, crc))

    for rel, kind, pk, un, crc in rows:
        print('%-28s %-5s %8d -> %8d  %5.1f%%  crc=%08X'
              % (rel, kind, pk, un, 100.0 * pk / un, crc))
    tp = sum(r[2] for r in rows); tu = sum(r[3] for r in rows)
    print('--- %d files, %d packed -> %d unpacked (%.1f%%)'
          % (len(rows), tp, tu, 100.0 * tp / tu))

if __name__ == '__main__':
    main()
