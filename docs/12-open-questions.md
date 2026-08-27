# Open questions

Everything unresolved, with the measurement behind it.

## 1. What was on `Legends_Disk4:`?

Six floppy volumes are assigned by the boot script and copied by the
installer. Disk 1 is the front end, disks 2, 3, 5 and 6 are named by levels 3,
4, 1 and 2/5, and **disk 4 is named by nothing else on the disc**. Two levels
share disk 6.

Nothing on the disc is orphaned -- all 51 filenames in the front end's table
exist, and the only file no string anywhere names is the five-byte `/Boot.Id`
-- so the answer is not here. It would be in the floppy release.

**Measured:** `tools/strs.py` over `/Legends`, the five unpacked level blobs,
`/InstallHD` and both boot scripts; grep for `Legends_Disk[1-6]:`.

## 2. What is the room-code scheme?

Each level executable carries a string of codes of one letter and two digits
(`B01`, `S27`, `I01`), grouped by `xEND`, and the group count and code count
match the sprite banks exactly -- 34 groups, 34 banks, every group half the
size of its bank's offset table. So the codes name **objects**.

But the numbers are **always odd**. Across all five levels there are 172
distinct codes and the numbers used are exactly `01, 03, 05, ... 45` -- 23
values, no even number anywhere. Since every code claims **two** consecutive
slots in the bank's offset table, the obvious reading is that the number is
the slot index and the codes are named after the first of their pair. That
would make the letter a family or type and the number a position, but the
numbering restarts at `01` for every letter, so the letter cannot simply be a
higher digit.

`I01` is in all 34 groups; level 5 uses 27 distinct codes across 66 slots
while level 1 uses 126 across 182. What the letter means is not settled.

**Measured:** [notes/sprite-manifests.md](../notes/sprite-manifests.md), all
607 pairs.

## 3. Where are the palettes in levels 3 and 4?

On levels 1, 2 and 5 the 1,024 bytes immediately after the palette-name list
are 512 big-endian words with a zero high nibble in all 512 cases -- sixteen
palettes of thirty-two `$0RGB` entries, which matches the five-bitplane sprite
pairs. On levels 3 and 4 the same offset gives a mixed high-nibble histogram,
so the data at that address is something else. Both of those levels have
**fifteen** names rather than sixteen, so the name list may simply end
differently.

**Measured:** high-nibble histogram over the 512 words after the name list,
per level.

## 4. What are the ratio-1 sprite pairs?

607 sprite pairs, and in 606 of them the first entry's length is 4 or 5 times
the second's -- an image and its one-plane mask. Six pairs have a ratio of 1
and one has a ratio of 3:

```
L1 sprites6  B19   224 / 224
L1 sprites7  B19   224 / 224
L1 sprites8  E05   24,576 / 8,192   (ratio 3)
L2 sprites2  S23   288 / 288
L2 sprites3  S23   288 / 288
L2 sprites5  S23   288 / 288
L3 sprites3  S07   224 / 224
```

Two codes account for five of the six, and both appear in several banks, so
`B19` and `S23` are one particular kind of thing rather than seven accidents.

## 5. What geometry do the sprites use?

The banks give lengths and the pairs give plane counts, but nothing on the
disc gives a width or a height. A 5-plane object of 3,840 bytes with a 768-byte
mask could be 64 x 96, or 32 x 192, or several other things. There is no
header, no width table and no name in the bank.

The answer is presumably a table in the level executable indexed the same way
as the manifest; it has not been located.

## 6. Why is the volume descriptor stamped before nine of its files?

The PVD says `1992-03-06 18:12:02`. Nine files are stamped `20:31:39` to
`20:32:26` **the same day**. ISOCD writes the descriptor date from the clock
at mastering time and the file dates from the source file system, and an image
cannot be cut before the files that go into it exist.

Either the clock moved backwards between the two readings, or the file dates
were carried in from a different machine than the one that ran ISOCD. The disc
does not distinguish them.

**Measured:** `tools/pvd.py` and `tools/isofs.py`; every one of the 118
records reads `1992-03-06`.

## 7. Which cruncher wrote the `.Pak` files?

The decruncher in `/Legends` is the Bytekiller token set, transcribed in
[05-compression.md](05-compression.md). Bytekiller has many descendants and
several tools emit compatible streams. The container -- a four-byte offset in
front, `[checksum][unpacked size]` behind -- is the identifying part, and it
does not match any of the packers this series has met so far.

The checksum is present in every file and read by nothing, so its algorithm
cannot be recovered from the disc: no code on it verifies one. The values are
in [notes/file-inventory.md](../notes/file-inventory.md) if anyone wants to
try candidates against them.

## 8. What does the front end use `RAMD` for?

The resource table at hunk offset 0 is scanned for the tags `RAMC`, `RAMP`,
`RAMF` and `RAMD`. `RAMC` is written explicitly by the level-loading path with
the chip heap's base and size. The other three appear only as immediates in
the lookup routines; nothing on the disc writes them.

## 9. Is there a PC release, and does it match?

The credits screen names `PETER HARRAP (PC)`, `THE PC ARTIST MARK EDWARDS`,
an `additional pc artist`, and two musicians marked `(PC & AMIGA)`. So a PC
version was built alongside this one.

The highest-value step on the [platform
checklist](https://github.com/vs-sr-dev/cd32-platformnotes-doc) is to find the
other release of the same game and diff it. Here there are potentially **two**
others: the six-floppy A1200 release this disc is a copy of, and a PC build
with its own artist. Either would settle questions 1, 2 and 5.

## 10. Do the 28 audio tracks map to anything?

The game plays by absolute position out of the disc's own table of contents,
so there is no track-number table in the executable to read. Twenty-seven
tracks between 68 and 259 seconds and one of 24 seconds, for five levels and a
front end, is more music than the obvious mapping needs.

## 11. Levels 1 and 2 have no IFF samples. What do they have instead?

Three of the five level executables carry complete `FORM ... 8SVX` wrappers
with `NAME` and `ANNO` chunks intact. Levels 1 and 2 -- the two largest -- have
none at all. Their sound effects exist (the strings and the code are there);
they were simply linked in without the IFF header, and finding them means
recognising raw 8-bit PCM in a 1.5 MB blob.
