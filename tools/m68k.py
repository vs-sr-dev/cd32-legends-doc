"""Disassemble a hunk executable's code, printing hunk-relative addresses.

Usage: m68k.py FILE START [LEN] [FILEBASE]
START and LEN are hunk-relative; FILEBASE (default 0x24 -- one CODE hunk after
a bare header) is where hunk offset 0 sits in the file.  Undecodable words are
printed as dc.w rather than stopping the run, which matters in code interleaved
with data, and this executable interleaves a lot of it.
"""
import sys
from capstone import Cs, CS_ARCH_M68K, CS_MODE_M68K_000, CS_MODE_BIG_ENDIAN

path  = sys.argv[1]
start = int(sys.argv[2], 0)
n     = int(sys.argv[3], 0) if len(sys.argv) > 3 else 256
base  = int(sys.argv[4], 0) if len(sys.argv) > 4 else 0x24
d = open(path, 'rb').read()[base + start: base + start + n]
md = Cs(CS_ARCH_M68K, CS_MODE_BIG_ENDIAN | CS_MODE_M68K_000)
md.skipdata = True
md.skipdata_setup = ('dc.w', None, None)
for i in md.disasm(d, start):
    print('%06X  %-20s %-9s %s' % (i.address, i.bytes.hex(), i.mnemonic, i.op_str))
