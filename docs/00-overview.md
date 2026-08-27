# Overview

**Legends**, Krisalis Software, 1996, for the Amiga CD32. A top-down
action-adventure in five time zones, published in this edition by Guildhall
Leisure Services and mastered by the programmer whose name is in the volume
descriptor.

## What is on the disc

| | |
|---|---|
| Tracks | 1 data (`MODE1/2048`) + **28 audio** |
| Data track | 2,404 sectors in the image, **2,252 declared** |
| Audio | **65 minutes 36 seconds**, 295,209 sectors |
| Share of a 333,000-sector CD | **89.4 %** -- of which the game is **0.72 %** |
| Files / directories | 111 / 7 |
| Bytes on disc / unpacked | 4,351,859 / **11,836,224** |
| Compression | one in-house codec, **79 of 111 files**, 35.2 % |
| PVD system id | `CDTV` |
| PVD volume id | `Legends CD32` |
| PVD publisher | `Krisalis Software Ltd.` |
| PVD preparer | `Richard Teather (Programmer) - ISOCD 1.04 by Pantaray, Inc. USA -` |
| Mastering tool | ISOCD 1.04 (Pantaray) |
| Every timestamp | **1992-03-06** |
| `.TM` block | sector 21, 2,048 bytes, the Commodore banner |
| Colour | **256 colours, 8 bitplanes, 24-bit AGA palettes** |
| Languages | 3 (EN / DE / FR) |
| Save system | password, 8 characters |

## The shape of the thing

The data track is a **six-floppy Amiga A1200 game copied onto a CD** and
given a CD-audio soundtrack. That is not an inference from style: the disc
carries the floppy release's hard-disk installer, which formats a boot disk and
copies `Legends_Disk1:` through `Legends_Disk6:`; the boot script assigns all
six volume names to `CD0:`; each level executable still names the floppy it
lived on; and each level's text file still holds the prompt that asks for that
floppy by number. Four independent witnesses to one layout, and they agree.

What CD32 got in exchange is the audio. 28 Red Book tracks, 65 minutes of
them, credited on the disc to **John Avery (CD ROM & CD32)** while the floppy
release's music is credited to two other people. The game itself occupies
0.72 % of the disc -- almost exactly [Speris](
https://github.com/vs-sr-dev/cd32-thesperislegacy-doc)'s 0.74 % -- and the
music fills the rest to 89 %.

## The front end and the levels

There are two programs.

`/Legends` is the front end: 42,004 bytes, one code hunk of 37,848 bytes
**entirely in chip RAM**, 1,020 relocations, and a table of 57 filenames it
can ask for. It draws the logo, the title screen, the five story screens, the
world map, the password entry and the credits, and it opens `cd.device` to
play the soundtrack.

`LevelN/Legends.Pak` is the game: five builds of one program, 1.09 to 1.53 MB
each after unpacking, each one a hunk file whose only code hunk contains a
packed stream. AmigaDOS `LoadSeg`s it purely to get the chip allocation --
the requested size and the unpacked size match to the byte on all five -- and
the front end unpacks it in place and jumps in.

## What the timestamps say

Every one of the 118 directory records reads **1992-03-06**, which no CD32
disc can be: the console was announced in July 1993. The clock was wrong.
What it still records is the shape of the session, in four sittings:

| Sitting | Entries | What |
|---|---:|---|
| 18:09:10 - 18:15:20 | 103 | everything except `c/`, `s/` and the level code |
| 18:20:53 - 18:20:57 | 2 | `c/Assign` and `c/SetPatch`, copied off a Workbench disk |
| 18:22:34 - 18:23:15 | 4 | `c/`, `c/ShutDown`, `s/`, `s/StartUp-Sequence` |
| **20:31:39 - 20:32:26** | 9 | **the five level executables, and four of the five level directories** |

Two hours after the rest of the disc was assembled, the five level blobs were
re-crunched and copied in **47 seconds**, in level order, six to eight seconds
apart. `/Level1` is the earliest entry on the whole disc and `/Level2` to
`/Level5` were created in that last batch, so the tree was built around level 1
and the other four arrived together at the end.

The volume descriptor is stamped **18:12:02**, which is *earlier* than nine of
the files it indexes. Whatever else is true, the two stamps did not come from
the same clock reading.

## Contents

| Doc | |
|---|---|
| [01-disc-image.md](01-disc-image.md) | The cue sheet, 28 audio tracks, the sector map |
| [02-trademark-block.md](02-trademark-block.md) | The `.TM` block, and the fourth disc to carry the same 2,048 bytes |
| [03-filesystem.md](03-filesystem.md) | ISO 9660 field by field, and one impossible date |
| [04-boot-chain.md](04-boot-chain.md) | Two `StartUp-Sequence`s, three commands, and a 100-byte program |
| [05-compression.md](05-compression.md) | The `.Pak` codec: Bytekiller, transcribed from the loader |
| [06-executables.md](06-executables.md) | The front end, the five level overlays, and how much machine they take |
| [07-graphics.md](07-graphics.md) | 320x200 at eight planes, separated, with 24-bit palettes |
| [08-sprites-and-levels.md](08-sprites-and-levels.md) | Sprite banks, their manifests, and the named palettes |
| [09-text.md](09-text.md) | `RDT!`, three languages, and the font that draws its own boxes |
| [10-audio.md](10-audio.md) | 28 CD tracks, one ProTracker module, eight IFF samples |
| [11-leftovers.md](11-leftovers.md) | The archaeology |
| [12-open-questions.md](12-open-questions.md) | What is still unresolved |
