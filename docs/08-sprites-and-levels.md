# Sprite banks and level data

Thirty-four `sprites`N`.pak` files, five to eight per level, 1.02 MB on the
disc and 3.48 MB unpacked. They are the largest class of file on the disc
after the level code itself.

## The container

An unpacked bank begins with a table of 32-bit offsets, and the first entry is
also the table's length:

```
Level1/sprites2.pak  ->  64,422 bytes
  00000000  000001e8  <- 488 bytes of table = 26 entries, and the first object
  00000004  00002c28
  00000008  000037c8
  ...
```

Every table is monotonic and every last entry is inside the file. There is no
count, no name, no geometry and no type field -- just offsets.

## What the entries are

They come in **pairs**, and the pairing is exact. Across all 34 banks there
are 607 pairs, and in every single one the length of the first entry is an
integer multiple of the length of the second:

| Ratio | Pairs |
|---:|---:|
| 5 | 552 |
| 4 | 48 |
| 1 | 6 |
| 3 | 1 |

That is a blitter object and its mask: the first entry is the image at *N*
bitplanes, the second is a one-plane mask of the same width and height, and
the ratio **is** the plane count. So the game's objects are drawn at
**five bitplanes -- 32 colours -- with a handful at four**, on a disc whose
front-end artwork is eight planes and 256 colours.

The eight exceptions are worth naming, because a ratio of 1 means an "image"
the same size as its "mask":

| Level | Bank | Object | Image | Mask | Ratio |
|---|---|---|---:|---:|---:|
| 1 | sprites6 | `B19` | 224 | 224 | 1 |
| 1 | sprites7 | `B19` | 224 | 224 | 1 |
| 1 | sprites8 | `E05` | 24,576 | 8,192 | **3** |
| 2 | sprites2 | `S23` | 288 | 288 | 1 |
| 2 | sprites3 | `S23` | 288 | 288 | 1 |
| 2 | sprites5 | `S23` | 288 | 288 | 1 |
| 3 | sprites3 | `S07` | 224 | 224 | 1 |

Two object codes account for five of the six ratio-1 pairs, and both appear in
more than one bank, so whatever `B19` and `S23` are, they are not ordinary
blitter objects.

## The manifests

The offsets have no names in the bank -- but the **level executable does**.
Each one carries a single compiled string of object codes:

```
xB01xB03xB05xB07xB13xB15xB17xC01xC03xC05xC07xC09xD01xD03xD07xE03xE05x...xENDx
B21xE05xF07xF09xI01xI03xO03xS23xS25xT01xS27xENDxB19xG11xI01xM03xM07x...xEND
```

A code is a letter and two digits; `x` separates codes; `xEND` ends a bank.
The number of banks in the string is the number of `sprites`N`.pak` files in
the directory, on all five levels, and **the number of codes in each group is
exactly half the number of offsets in the matching bank** -- 34 banks, 34
matches, no exceptions.

| Level | Banks | Codes | Distinct codes | Letters used |
|---|---:|---:|---:|---|
| 1 | 8 | 182 | 126 | A-I, K, M-U, W, Z |
| 2 | 8 | 162 | 110 | B-P, R-T, W |
| 3 | 5 | 82 | 58 | A-F, H, I, K-M, P, R-T, W |
| 4 | 7 | 115 | 81 | A-N, P, R-T, Y, Z |
| 5 | 6 | 66 | 27 | B, E-I, L, M, N, O, P, R, S, T |

Every manifest, in full, is in
[notes/sprite-manifests.md](../notes/sprite-manifests.md).

`I01` appears in every group of every level -- 34 groups out of 34 -- so
whatever it is, every bank needs it. `E05`, `S05`, `C01` and `T01` are close
behind. These are the shared objects the engine expects to find in any bank it
has loaded.

## The three identical banks of level 4

`Level4/sprites5.pak`, `sprites6.pak` and `sprites7.pak` unpack to **51,892
bytes each**, and their offset tables are byte-identical. Their contents
differ in 2.4 % and 3.0 % of bytes, which is what a recolour looks like.

The manifests say what changed, and the answer is one object in eleven:

```
sprites5   E01 E05 F03 G01 G03 G05 G07 I01 M01 R03 T07
sprites6   E01 E05 F03 G01 G03 G05 G07 I01 M01 R05 T07
sprites7   E01 E05 F03 G01 G03 G05 G07 I01 M01 R07 T07
```

`R03`, `R05`, `R07`. Three banks shipped in full so that one object could be
three different things.

## The loading template

Every level executable carries the string

```
LEVEL4/SPRITESx.PAK
```

in capitals, with a literal `x` where the digit goes, immediately after an
`rts`. The banks are addressed by substituting a digit into a template rather
than by a table of names -- which is why the manifest can be a single string
with separators and no index.

## The named palettes

Each level executable also carries a table of palette *names*: variable-length
7-bit ASCII, each terminated by `0xFF`, fifteen or sixteen of them.

| Level | Setting | Names |
|---|---|---|
| 1 | 1400AD America | `MAIN`, `QAGWAAZ`, `GAHONGA`, `CAVE GRN`, `GUARDIAN`, `VOLCANO`, `TEPEE`, `DARKCAVE`, `BEAR`, `NEST`, `HOPPER`, `DARK FOR`, `EMPTY` x3, `INVENT` |
| 2 | 500AD England | `MAIN`, `NIGHT`, `MINECART`, `UNDERWAT`, `CAS KEEP`, `INSIDE H`, `MONESTRY`, `WATRMONY`, `DUNGEON`, `INTERIOR`, `EMPTY` x5, `INVENT` |
| 3 | 2000BC Egypt | `MAIN`, `PYRAMID`, `MUMMY W`, `MUMMY R`, `MUMMY Y`, `MUMMY P`, `INVADERS`, `SHOP`, `EMPTY` x7 |
| 4 | 400BC China | `MAIN`, `INSIDE`, `SLEDGE`, `INSIDE B`, `INSIDE C`, `HUNCHBAK`, `BIKER`, `ICE`, `FIRE`, `B AND W`, `HOME`, `EMPTY` x4 |
| 5 | 2025AD Alien Spacecraft | `LANDING`, `GENERAL`, `ENGINE`, `ROOMS`, `BAR GYM`, `GUARDIAN`, `SEWERS`, `MEDICAL`, `SLEEPING`, `ALT GEN`, `BADDIE`, `EMPTY` x4, `INVENT` |

These are the level designer's own names, kept in the shipped binary. Three
of the five levels have `EMPTY` in the last slots -- a fixed-size table with
the unused rows still labelled -- and `MONESTRY`, `WATRMONY` and `HUNCHBAK`
are eight-character truncations, so the field is eight characters plus
` PAL`.

`QAGWAAZ` and `GAHONGA` are the two rock-throwing giants of Iroquois legend,
in the level set in 1400AD America, which is as good a sign as any that the
names were written by whoever was doing the research.

On levels 1, 2 and 5 the 1,024 bytes immediately after the name list are
**512 big-endian words whose high nibble is zero in all 512 cases** -- sixteen
palettes of thirty-two `$0RGB` colour words each. Thirty-two colours is five
bitplanes, which is what the sprite pairs said. On levels 3 and 4 the same
offset does not hold and the block has not been located; see
[12-open-questions.md](12-open-questions.md).

## The room codes

The letter-and-number codes are not only sprite identifiers. Level 5's
manifest is 66 codes over six banks with only **27 distinct** values, and the
groups nest -- `E01 H01 I01 T01 E03 N01` is a subset of four of the other
five. Levels 1 and 2, by contrast, have 126 and 110 distinct codes over 182
and 162 slots. Whatever the scheme is, level 5 reuses far more of it than the
others, which fits a level built out of corridors on a spaceship.
