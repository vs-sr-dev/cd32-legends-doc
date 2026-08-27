# Audio

Three systems on one disc: 65 minutes of Red Book audio, one ProTracker
module, and eight IFF samples linked into the level code.

## The Red Book soundtrack

**28 audio tracks, 3,936.1 seconds, 295,209 sectors** -- 88.6 % of a
333,000-sector CD. Every track is 16-bit stereo at 44.1 kHz. The full table is
in [01-disc-image.md](01-disc-image.md).

This is the CD32 release's whole reason for existing, and the credits screen
says so. The floppy game's music is credited to `MATT FURNISS (PC & AMIGA)`
and `ALAN HACKNEY (PC & AMIGA)`; the CD audio is credited, separately, to
**`JOHN AVERY (CD ROM & CD32)`**. One line of the credit roll marks the whole
difference between the two releases.

Twenty-seven of the tracks run between 68 and 259 seconds. The twenty-eighth,
track 29, is **24 seconds** -- the length of a jingle, at the end of the disc.

### How the game plays it

About 120 bytes in `/Legends`, and nothing anywhere else. At hunk `0x47F6`:

```
OpenDevice("cd.device", unit 0)
IO_COMMAND = 35        ; read the table of contents
IO_DATA    = buffer, IO_LENGTH = 100
DoIO
```

and at hunk `0x812A`, to start a track:

```
AbortIO ; WaitIO                 ; stop whatever is playing
d0 = start of the track          ; from the TOC entry, +2
d1 = end of the track  - d0      ; from the TOC entry, +8
IO_COMMAND = 39
IO_OFFSET  = d0 ; IO_LENGTH = d1
SendIO                           ; asynchronous
```

The game reads the disc's own table of contents and plays by **absolute
position**, not by track number, and it does it asynchronously so the loop
never blocks on the drive. Stopping is `AbortIO` plus `WaitIO`, and the level
loader calls it before it starts reading a level.

That means the soundtrack is addressed entirely through the TOC. There is no
table of track numbers in the executable to read off.

## `/Title.Mod`

111,132 bytes, and despite the extension it is a plain **ProTracker module**:

```
offset    0  'title'                      20-byte song name
offset   20  31 sample slots x 30 bytes
offset  950  song length 19, restart 127
offset  952  128-byte pattern order table
offset 1080  'M.K.'
```

The first sample is `RIFFDISCO1`, 31,418 bytes, volume 64, no loop; then
`BRASS`, `PHASEMAJOR.SS`, `BASSSM`, and so on. The pattern order begins
`00 01 02 02 03 03 04 04 05 05 04 07 05 05` -- pattern 6 is skipped in the
first fourteen positions.

It is the only music file on the disc, and it is the title screen's. The
front end names it in its file table between `Level5/` and the character set,
and nothing else refers to it.

## The samples inside the levels

Eight **IFF 8SVX** files are linked into three of the five level executables,
wrapper and all:

| Level | Offset | Name | Rate | Bytes | Loop |
|---|---|---|---:|---:|---:|
| 3 | `0x0A8442` | `bullet.ss` | 16,726 Hz | 4,894 | - |
| 3 | `0x0A97C8` | `RAYgun.ss` | 16,726 Hz | 4,808 | - |
| 3 | `0x0AAAF8` | `Bounce.SS` | 16,726 Hz | 2,044 | - |
| 4 | `0x0A1386` | `Bounce.SS` | 16,726 Hz | 2,044 | - |
| 4 | `0x0A1BEA` | `COPTER.SS` | 16,726 Hz | 2,858 | 2,856 |
| 4 | `0x0A277C` | `widdle.ss` | 16,726 Hz | 4,266 | 4,266 |
| 5 | `0x09F820` | `RAYgun.ss` | 16,726 Hz | 4,808 | - |
| 5 | `0x0A0B50` | `alidead.ss` | 16,726 Hz | 4,562 | - |

Each is a complete `FORM ... 8SVX` with `VHDR`, `NAME`, `ANNO` and `BODY`.
The `NAME` chunk still holds the filename from the artist's machine -- `.ss`
on all eight, five lower case and three upper -- and the `ANNO` chunk still
holds the name of the tool that wrote them:

```
ANNO  "Protracker 3.10"
```

**ProTracker 3.10's IFF export, linked into a shipped game with its
annotation chunk intact.** Nobody stripped the wrapper; the assembler included
the file as it came off the tracker.

16,726 Hz is the NTSC Amiga's period-214 rate (3,579,545 / 214), which is what
this generation of trackers wrote into `VHDR` as the default playback rate;
all eight samples carry it.

Six of the eight have `repeatHiSamples = 0` and are one-shots. The two that
loop are the two continuous sounds: `COPTER.SS` plays 2 samples once and then
repeats the remaining 2,856, and `widdle.ss` loops its entire 4,266 bytes.

**Levels 1 and 2 contain no IFF wrapper at all.** They are the two largest
levels, the two with the most text and the most sprite banks, and neither has
a single `FORM` in it. Whatever their sound effects are, they were converted
to raw before linking and the other three were not.

Extract them with:

```
python tools/eightsvx.py
```

which writes each one as a WAV, converting 8SVX's signed samples to unsigned.
