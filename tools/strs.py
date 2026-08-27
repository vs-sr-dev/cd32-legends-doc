"""Print printable-ASCII runs from a binary, with file offsets."""
import sys, re
def runs(data, n=4):
    for m in re.finditer(rb'[\x20-\x7e]{%d,}' % n, data):
        yield m.start(), m.group().decode('latin-1')
if __name__ == '__main__':
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    for off, s in runs(open(sys.argv[1], 'rb').read(), n):
        print('%08X  %s' % (off, s))
