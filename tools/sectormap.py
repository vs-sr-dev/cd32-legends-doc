"""Build a sector map of the data track from the directory, and list what no
file claims.  On this format that is where the trademark block turns up, so the
map is built against the *declared* volume size, not the image size."""
import sys, struct, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isofs import Iso

iso = Iso(sys.argv[1])
au  = iso.pvd[883:883+512]
i   = au.index(b'TM')
tm_len, tm_lba = struct.unpack_from('>I', au, i+4)[0], struct.unpack_from('>I', au, i+8)[0]

claimed = set(range(0, 19))                                   # system area + descriptors
claimed |= {19, 20}                                           # M and L path tables
claimed |= set(range(tm_lba, tm_lba + (tm_len + 2047)//2048)) # trademark block
rl, rs = struct.unpack_from('<I', iso.pvd, 158)[0], struct.unpack_from('<I', iso.pvd, 166)[0]
claimed |= set(range(rl, rl + (rs + 2047)//2048))             # root directory
nf = nd = 0
for e in iso.walk():
    claimed |= set(range(e.lba, e.lba + max(1, (e.size + 2047)//2048)))
    nf += not e.is_dir; nd += e.is_dir

print('image      %6d sectors (%d bytes)' % (iso.nsec, len(iso.data)))
print('declared   %6d sectors' % iso.vol_size)
print('files %d, directories %d' % (nf, nd))
free = [s for s in range(iso.vol_size) if s not in claimed]
print('claimed %d, unclaimed %d' % (len(claimed & set(range(iso.vol_size))), len(free)))
runs, s, p = [], None, None
for x in free + [None]:
    if s is None: s = p = x; continue
    if x == p + 1:  p = x; continue
    runs.append((s, p)); s = p = x
for a, b in runs:
    blk = iso.data[a*2048:(b+1)*2048]
    print('  unclaimed %d-%d (%d sectors), %d non-zero bytes'
          % (a, b, b-a+1, sum(1 for c in blk if c)))
tail = iso.data[iso.vol_size*2048:]
print('beyond the declared volume: %d sectors, %d non-zero bytes'
      % (iso.nsec - iso.vol_size, sum(1 for c in tail if c)))
