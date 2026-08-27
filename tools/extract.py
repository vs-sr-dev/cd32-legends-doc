"""Extract every file from the Legends data track into _work/ext/, keeping paths."""
import os, sys
from isofs import Iso

def main(iso_path, out='_work/ext'):
    iso = Iso(iso_path)
    n = 0
    for e in iso.walk():
        p = e.path.split(';')[0].lstrip('/')
        dst = os.path.join(out, p)
        if e.is_dir:
            os.makedirs(dst, exist_ok=True)
            continue
        os.makedirs(os.path.dirname(dst) or '.', exist_ok=True)
        open(dst, 'wb').write(iso.read(e))
        n += 1
    print('%d files -> %s' % (n, out))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else '_work/ext')
