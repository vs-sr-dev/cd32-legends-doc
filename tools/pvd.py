"""Dump the ISO 9660 volume descriptors of a MODE1/2048 track, field by field."""
import struct, sys, hashlib

FIELDS = [
    ('type',                 0,   1),
    ('id',                   1,   5),
    ('version',              6,   1),
    ('unused1',              7,   1),
    ('system_id',            8,  32),
    ('volume_id',           40,  32),
    ('unused2',             72,   8),
    ('vol_space_size_le',   80,   4),
    ('vol_space_size_be',   84,   4),
    ('unused3',             88,  32),
    ('vol_set_size',       120,   4),
    ('vol_seq_number',     124,   4),
    ('logical_block_size', 128,   4),
    ('path_table_size',    132,   8),
    ('l_path_table',       140,   4),
    ('l_path_table_opt',   144,   4),
    ('m_path_table',       148,   4),
    ('m_path_table_opt',   152,   4),
    ('root_dir_record',    156,  34),
    ('volume_set_id',      190, 128),
    ('publisher_id',       318, 128),
    ('data_preparer_id',   446, 128),
    ('application_id',     574, 128),
    ('copyright_file',     702,  37),
    ('abstract_file',      739,  37),
    ('bibliographic_file', 776,  37),
    ('creation_date',      813,  17),
    ('modification_date',  830,  17),
    ('expiration_date',    847,  17),
    ('effective_date',     864,  17),
    ('file_structure_ver', 881,   1),
    ('unused4',            882,   1),
    ('application_use',    883, 512),
    ('reserved',          1395, 653),
]

def show(sec, lba):
    print('=== sector %d  type=%d id=%r' % (lba, sec[0], sec[1:6]))
    for name, off, ln in FIELDS:
        raw = sec[off:off+ln]
        if name in ('l_path_table','l_path_table_opt','m_path_table','m_path_table_opt'):
            v = struct.unpack('<I' if name[0]=='l' else '>I', raw)[0]
            print('  %-18s @%4d %d' % (name, off, v))
        elif name.endswith('_le') or name in ('vol_set_size','vol_seq_number','logical_block_size'):
            print('  %-18s @%4d %d' % (name, off, struct.unpack('<H' if ln==4 else '<I', raw[:2] if ln==4 else raw)[0]))
        elif raw.strip(b'\x00 ') == b'':
            print('  %-18s @%4d <%s x %d>' % (name, off, 'NUL' if raw[:1]==b'\x00' else 'SPC', ln))
        else:
            print('  %-18s @%4d %r' % (name, off, raw))

data = open(sys.argv[1],'rb').read()
for lba in range(16, 24):
    sec = data[lba*2048:(lba+1)*2048]
    if sec[1:6] == b'CD001':
        show(sec, lba)
    else:
        print('=== sector %d  not a volume descriptor  sha1=%s  nonzero=%d'
              % (lba, hashlib.sha1(sec).hexdigest(), sum(1 for b in sec if b)))
