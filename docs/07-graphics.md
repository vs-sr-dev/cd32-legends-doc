# Graphics

**320 x 200, eight bitplanes, plane-separated, with 24-bit palettes.** Every
full-screen image on the disc is exactly 64,000 bytes unpacked, and every
palette is exactly 768.

## The screens

Twenty of the twenty-one artwork files in the root unpack to a multiple of
64,000 bytes. The twenty-first is `Arrow.Pak`, and it is dealt with at the end
of this page.

| File | Unpacked | Frames | Palette |
|---|---:|---:|---|
| `KrisLogo.Pak` | 64,000 | 1 | `KrisLogo.Pal` |
| `TitleScr.Pak` | 64,000 | 1 | `TitleScr.Pal` |
| `StarBack.Pak` | 64,000 | 1 | `StarBack.Pal` |
| `Story1.Pak` .. `Story5.Pak` | 64,000 each | 1 each | one `.Pal` each |
| `WorldMap.Pak` | 64,000 | 1 | `WorldMap.Pal` |
| `Warp.Pak` | 64,000 | 1 | `Warp.Pal` |
| `Select.Pak` | 64,000 | 1 | `Select.Pal` |
| `MainDude.Pak` | 64,000 | 1 | `MainDude.Pal` |
| `Programs.Pak` | 64,000 | 1 | `Programs.Pal` |
| `Artists.Pak` | 64,000 | 1 | `Artists.Pal` |
| `Tester.Pak` | 64,000 | 1 | `Tester.Pal` |
| `Comp.Pak` / `Fail.Pak` | 64,000 each | 1 each | one `.Pal` each |
| `EndSeq1.Pak` / `EndSeq2.Pak` | 64,000 each | 1 each | one `.Pal` each |
| `Explode.Pak` | **448,000** | **7** | `Explode.Pal` |
| `Arrow.Pak` | 141,696 | **9** at 192x82 | uses `WorldMap.Pal` |

`Explode.Pak` is a seven-frame full-screen animation in one file; `Arrow.Pak`
is a nine-frame animation at 192 x 82 -- see below.

## The layout is separated, not interleaved

64,000 bytes is 320 x 200 at eight planes *and* 320 x 200 at one byte per
pixel, so the size does not decide it. Rendering does. `tools/planar.py`
implements all three readings; only one of them produces a picture.

- **chunky** -- noise.
- **interleaved** (one pixel row = eight consecutive plane rows, the Amiga's
  usual arrangement) -- the image comes out as eight horizontal bands.
- **separated** (all of plane 0, then all of plane 1, ...) -- the picture.

So a screen is eight consecutive 8,000-byte planes. That puts Legends with
Prey CD32, which is also separated, and against Dragonstone, Marvin and
Speris, which are interleaved. Interleaved is what you want when the blitter
is drawing a window into a bitmap; separated is what you want when you are
loading a whole screen and pointing the bitplane registers at it, which is
what a game with no scrolling background does.

```
python tools/planar.py _work/unpak/KrisLogo.Pak.bin _work/ext/KrisLogo.Pal sep out.png
```

## The palettes are real 24-bit

Every `.Pal` is **768 bytes: 256 entries of R, G, B**. The question the
platform notes warn about is whether that is genuine 24-bit colour or a 12-bit
ECS palette written into 24-bit containers, and the test is whether the low
nibble of each byte carries information:

| File | Bytes where high nibble = low nibble | Bytes with a non-zero low nibble |
|---|---:|---:|
| `Programs.Pal` | 49 / 768 (6 %) | 561 |
| `Warp.Pal` | 39 / 768 (5 %) | 585 |
| `EndSeq2.Pal` | 44 / 768 (6 %) | 496 |
| `TitleScr.Pal` | 109 / 768 (14 %) | 553 |
| `KrisLogo.Pal` | 533 / 768 (69 %) | 256 |
| `Explode.Pal` | 424 / 768 (55 %) | 243 |

The screens with photographic content are unambiguous: five to fourteen per
cent of their bytes have matching nibbles, which is about what chance gives,
and five to seven hundred bytes carry a non-zero low nibble. These are
**AGA 24-bit palettes**, eight bits per gun, and there is no ECS fallback
anywhere on the disc.

`KrisLogo.Pal` and `Explode.Pal` score high on the duplicate-nibble test for
the ordinary reason: they are mostly greys and mostly black, and grey ramps
have matching nibbles by construction.

Eight planes and 24-bit palettes make this the most AGA-dependent disc in the
series. Speris runs six planes with 24-bit palettes; Marvin's palettes are
all 12-bit; Dragonstone sets `FMODE = 0` and runs the ECS path on AGA silicon.

## The fonts

Four files, and together they are one font in three colours plus its mask:

| File | Unpacked | Per glyph | Glyphs |
|---|---:|---:|---:|
| `fontwhit.pak` | 19,712 | 256 | **77** |
| `fontyell.pak` | 19,712 | 256 | 77 |
| `fontblue.pak` | 19,712 | 256 | 77 |
| `FontMask.Pak` | 2,464 | 32 | 77 |

256 bytes is 16 x 16 at eight planes; 32 bytes is 16 x 16 at one. Inside a
glyph the planes are separated, exactly as in the screens.

Seventy-seven is not a round number, and the front end says why. At hunk
offset `0x1C7D`:

```
ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890?!.:;,()&'%+-=
```

Twenty-six upper case, twenty-six lower case, ten digits, fourteen
punctuation marks and a space: **seventy-seven**, in that order, and the
rendered sheet matches it glyph for glyph. There is no character map, no
header and no width table -- the string in the executable is the font's index.

The level executables carry a second alphabet:

```
ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:.
abcdefgh/ijklmnopqrstuvw
```

The second line is the in-level font's box-drawing set, which is why the
inventory screen's text in [notes/dialogue.md](../notes/dialogue.md) reads
`ioj` / `p/m` / `knl` -- those are the top, middle and bottom rows of a box.

## `Arrow.Pak`

141,696 bytes and no offset table, which puts it in neither the screen family
nor the sprite family. Autocorrelation over every stride from 2 to 768 gives
**24 bytes** as the fundamental period, with 48, 72, 96, 120, 144, 168 and 192
following in order -- the signature of a 24-byte row.

24 bytes is a 192-pixel plane row, and 141,696 divides into **nine frames of
15,744 bytes**, each of which is 192 x 82 at eight separated planes. Rendered
that way it is a nine-frame animation of a large arrow sweeping around the
castle island of the world map, drawn in the same rendered-3D style as
`WorldMap.Pak` and sharing its palette.

## Reproducing

```
python tools/planar.py <unpacked screen> <palette> sep out.png
```

`chunky` and `inter` are also accepted, and are worth running once to see what
the two wrong answers look like.
