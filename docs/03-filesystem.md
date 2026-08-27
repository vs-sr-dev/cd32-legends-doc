# The file system

A single ISO 9660 volume, no Joliet, no Rock Ridge, no extended attributes,
8.3 names with `;1` version suffixes. `tools/pvd.py` dumps the descriptors,
`tools/isofs.py` walks the tree.

## The volume descriptors

Sectors 16, 17 and 18: a primary volume descriptor, a **byte-identical
duplicate**, and the terminator. The duplicate is the one habit that has held
on every Amiga CD disc examined so far, including the non-ISOCD CDTV master.

| Field | Value |
|---|---|
| System identifier | `CDTV` |
| Volume identifier | `Legends CD32` |
| Volume space size | **2,252** sectors |
| Logical block size | 2,048 |
| Path table size | 100 bytes |
| L path table / M path table | 20 / 19 |
| Root directory | LBA 22, 4,096 bytes |
| Publisher | `Krisalis Software Ltd.` |
| Data preparer | `Richard Teather (Programmer) - ISOCD 1.04 by Pantaray, Inc. USA -` |
| Application identifier | `Legends` |
| Creation date | `1992030618120200`, GMT offset 0 |
| File structure version | 1 |

The system identifier says `CDTV` on a disc whose volume identifier says
`CD32`, which is normal: every disc on this format says `CDTV` there, because
the CD32 file system is the CDTV one.

**The preparer field names a person and the tool.** `Richard Teather
(Programmer)` is the same Richard Teather the credits screen calls the Amiga
programmer, photograph and all -- see [11-leftovers.md](11-leftovers.md). Of
the five discs examined, three name a person here (Dragonstone `Sajjad
Majid`, Marvin `Stewart..`, Legends `Richard Teather`), one names a company
(Prey `Almathera`) and one leaves the name blank (Speris).

The application identifier holds the **title** (`Legends`), joining
Dragonstone (`DragonStone`) against Marvin (`Platformer`, the genre) and Prey
(`Game`, the medium). Four discs, three different ideas of what the field is
for.

## The tree

```
/                        111 files, 7 directories
  Arrow.Pak  Artists.Pak  Artists.Pal  AssignInfo  Boot.Id
  Comp.Pak   Comp.Pal     Disk.info    EndSeq1.*   EndSeq2.*
  Explode.*  Fail.*       FontMask.Pak fontblue.pak fontwhit.pak fontyell.pak
  InstallHD  InstallHD.info            KrisLogo.*  Legends
  MainDude.* Programs.*   Select.*     StarBack.*  StartUp-Sequence
  Story1..5.Pak/.Pal      Tester.*     Title.Mod   TitleScr.*
  Warp.*     WorldMap.*
  c/         Assign  SetPatch  ShutDown
  s/         StartUp-Sequence
  Level1/    English.Pak French.Pak German.Pak Legends.Pak sprites1..8.pak
  Level2/    ...                                            sprites1..8.pak
  Level3/    ...                                            sprites1..5.pak
  Level4/    ...                                            sprites1..7.pak
  Level5/    ...                                            sprites1..6.pak
```

Two files are named `StartUp-Sequence`, one in the root and one in `s/`, and
they are different files with different jobs. See
[04-boot-chain.md](04-boot-chain.md).

`Disk.info` and `InstallHD.info` are Workbench icons, so the disc is meant to
be opened on a desktop as well as booted -- which on a console is only useful
if the disc is also expected to go into an A1200.

The full inventory with LBAs, sizes, timestamps and hashes is in
[notes/file-inventory.md](../notes/file-inventory.md).

## The date

**Every one of the 118 directory records reads 1992-03-06**, GMT offset 0, and
so does the volume descriptor. There is no spread of epochs to sort out and no
outlier to chase: one date, one time zone, everywhere.

It is also impossible. The CD32 was announced in July 1993 and this is a 1996
release, so the build machine's clock was reading four years early. That is a
different failure from the ones already catalogued on this format:
Dragonstone's clock had never been set at all and reported the AmigaDOS 1978
epoch, and Prey CD32 inherited 1,213 stamps from a real 1992 CDTV master. Here
the date is specific, self-consistent, and wrong.

What survives is the **time**, and it is worth the minute it costs to sort by:

| Sitting | Entries | Contents |
|---|---:|---|
| 18:09:10 - 18:15:20 | 103 | the front end, the artwork, the fonts, the text, the sprite banks |
| 18:20:53 - 18:20:57 | 2 | `c/Assign`, `c/SetPatch` |
| 18:22:34 - 18:23:15 | 4 | `c/`, `c/ShutDown`, `s/`, `s/StartUp-Sequence` |
| 20:31:39 - 20:32:26 | 9 | the five `LevelN/Legends.Pak` and four level directories |

The first sitting builds the disc; the second copies two commands off a
Workbench disk; the third writes the boot chain; and then, two hours later, the
five level executables are re-crunched and copied in **47 seconds flat**, in
level order, six to eight seconds apart:

```
20:31:39  /Level1/Legends.Pak
20:31:47  /Level2/
20:31:55  /Level2/Legends.Pak
20:32:00  /Level3/
20:32:06  /Level3/Legends.Pak
20:32:11  /Level4/
20:32:16  /Level4/Legends.Pak
20:32:22  /Level5/
20:32:26  /Level5/Legends.Pak
```

`/Level1` is the oldest entry on the disc (18:09:10) and `/Level2` to
`/Level5` are stamped inside that last batch, so those four directories were
created as their contents arrived. The tree was built around level 1 and the
other four levels turned up together at the end.

**And the volume descriptor is stamped 18:12:02**, in the middle of the first
sitting and *before* nine files it indexes. ISOCD writes that field from the
clock when it cuts the image, and the image cannot have been cut before the
files went into it. Either the clock moved between the two readings or the
file dates were carried in from elsewhere; the disc does not say which.
