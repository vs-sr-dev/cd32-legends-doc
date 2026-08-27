# Leftovers

## The six floppies, reconstructed four times over

Legends was a **six-disk Amiga A1200 game**, and the CD32 disc says so four
separate ways. None of the four was designed to survive; all four did.

**1. The boot script assigns all six volumes to the CD.**

```
C:Assign >NIL: Legends_Disk1: CD0:
C:Assign >NIL: Legends_Disk2: CD0:
   ... through Disk6:
```

**2. Every level executable names exactly one floppy.**

| Level | Setting | Names |
|---|---|---|
| 1 | 1400AD America | `Legends_Disk5:` |
| 2 | 500AD England | `Legends_Disk6:` |
| 3 | 2000BC Egypt | `Legends_Disk2:` |
| 4 | 400BC China | `Legends_Disk3:` |
| 5 | 2025AD Alien Spacecraft | `Legends_Disk6:` |

plus `Legends_Disk1:Comp.Pak`, `Legends_Disk1:Comp.Pal`,
`Legends_Disk1:Fail.Pak` and `Legends_Disk1:Fail.Pal` in all five, as full
hard-coded paths -- so disk 1 held the front end and the shared screens.

**3. Every level's text file still asks for that floppy by number.**

| Level | Records |
|---|---|
| 1 | `INSERT LEGENDS DISK 5` / `XXXXXXXXXXXXXXXXXXXXX` / `INSERT LEGENDS DISK 1` |
| 2 | `INSERT LEGENDS DISK 6` / `XXXXXXXXXXXXXXXXXXXXX` / `INSERT LEGENDS DISK 1` |
| 3 | `INSERT LEGENDS DISK 2` / `XXXXXXXXXXXXXXXXXXXXX` / `INSERT LEGENDS DISK 1` |
| 4 | `INSERT LEGENDS DISK 3` / `XXXXXXXXXXXXXXXXXXXXX` / `INSERT LEGENDS DISK 1` |
| 5 | `INSERT LEGENDS DISK 6` / `XXXXXXXXXXXXXXXXXXXXX` / `INSERT LEGENDS DISK 1` |

Two independent witnesses -- the volume name compiled into the code and the
prompt compiled into the data -- and they agree on every level. Between them
sits a record of twenty-one `X`s, in all three languages, on all five levels:
a placeholder that shipped 15 times.

**4. The front end still prompts in three languages.**

```
Please Insert :
Bitte einlegen:
Inserez :
```

### And disk 4 is missing

Six volumes are assigned. Disk 1 is the front end. Disks 2, 3, 5 and 6 are
claimed by levels. **`Legends_Disk4:` is named by the boot script and by the
installer and by nothing else on the disc** -- no level executable, no text
file, no path.

Two levels share disk 6. Whatever was on disk 4 either moved onto another disk
before release, or belonged to something that did not ship. The disc does not
say which, and there is nothing to point at it: **every one of the 51
filenames in the front end's table exists on the disc**, and the files the
front end does not name are all accounted for by a level (`Comp.*`, `Fail.*`,
`sprites`N`.pak`), by the boot chain (`c/*`, `AssignInfo`, `Legends`) or by
the installer. No orphaned artwork, no unreferenced level, no dead path.

## `/InstallHD` -- the floppy release's installer, shipped on a CD

4,644 bytes, three hunks, and a code hunk of **eight bytes** that jumps into
the data hunk. Its script is intact:

```
CON:20/20/600/220/Legends A1200 Install
MakeDir Legends
SYS:System/Format DRIVE DF0: NAME BootDisk
Install DF0:
MakeDir DF0:s
MakeDir DF0:c
Copy C:Execute DF0:c
Copy C:Assign DF0:c
Copy Legends/AssignInfo DF0:
Copy Legends/StartUp-Sequence DF0:s
Copy Legends_Disk1:#? ALL Legends
Copy Legends_Disk2:#? ALL Legends
Copy Legends_Disk3:#? ALL Legends
Copy Legends_Disk4:#? ALL Legends
Copy Legends_Disk5:#? ALL Legends
Copy Legends_Disk6:#? ALL Legends
Assign Legends_Disk1: <destination>
   ... through Disk6:
```

and so is its user interface, in ASCII art:

```
   .---------------------------------------------------.
   |  L E G E N D S   A 1 2 0 0   H D   I N S T A L L  |-.
   |                                                   | |
   |  IMPORTANT! : PLEASE WRITE PROTECT ALL DISKS NOW  | |
   `---------------------------------------------------' |
     `---------------------------------------------------'

  Please note that for successful installation this program requires
       4.7 MB of hard disk space free and a blank 3 1/2" disk.

   .-------------------------------------.
   |   B O O T   D I S K   C R E A T O R  |-.
   |                                     | |
   `-------------------------------------' |
     `-------------------------------------'

  Please insert a write-enabled blank disk into the internal disk drive.
            WARNING : All data on the disk will be destroyed.
  Failure to create a Boot Disk will render the HD game inoperative.
```

**4.7 MB of hard disk space, and a blank floppy.** The CD32 disc's data track
holds 4,351,859 bytes of files -- 4.15 MiB, and 4.7 MB once an AmigaDOS file
system's block and header overhead is added. The installer is quoting the size
of the thing that is on this disc.

It also formats a disk in `DF0:` and copies `C:Execute` -- neither of which a
CD32 can do. The installer is dead code on this disc and it went on anyway,
with the two boot files it installs (`/StartUp-Sequence` and `/AssignInfo`,
both pointing at `Work:Legends`) sitting in the root beside it.

## Two version numbers, and neither says CD32 alone

The front end, once, at hunk `0x41AD`:

```
Legends A1200 V1.00
```

Every one of the five level executables:

```
Legends 1200/CD32 Version 0.99
```

The program that draws the CD32's front end calls itself **A1200**. The five
programs that are the actual game call themselves **0.99** on a pressed,
published disc.

## Floppy-era names in a CD build

The level executables open or name:

```
trackdisk.device      the floppy driver
arp.library           the AmigaDOS Replacement Project library, late 1980s
DiskDirectory
QWERTYUIOP / ASDFGHJKL
```

`trackdisk.device` on a disc with no floppy; `arp.library` -- a third-party
AmigaDOS extension from before Workbench 2.0 -- on a 1996 AGA title; and a
keyboard layout on a console that shipped with a joypad.

`c/Assign` is **version 37.4, dated 25 April 1991**, next to a `c/SetPatch`
from September 1992, on a disc mastered in 1996.

And `c/SetPatch` carries:

```
This disk requires Kickstart version 2.0 or greater.
```

a message that cannot fire on a CD32, which has 3.1.

## The developers, photographed

Three of the 64,000-byte screens are digitised **photographs of the team**,
pressed onto the disc.

`Programs.Pak` -- "THE PROGRAMMERS", two men in front of a stone wall:

```
PETER HARRAP (PC)        RICHARD TEATHER (AMIGA)
```

`Artists.Pak` -- "THE GRAPHIC ARTISTS", three men beside a monitor:

```
MARK POTENTE     MARK EDWARDS     PHIL HACKNEY
```

`MainDude.Pak` -- "THE MAIN AMIGA TEAM", three portraits:

```
GRAPHICS  Mark Potente      CODE  Richard Teather     GRAPHICS  Phil Hackney
                    ADDITIONAL GRAPHICS  Mark Edwards
```

`Tester.Pak` -- the rest, with one more photograph:

```
THE MUSICIANS
  MATT FURNISS (PC & AMIGA)
  ALAN HACKNEY (PC & AMIGA)
  JOHN AVERY (CD ROM & CD32)
THE PC ARTIST
  MARK EDWARDS
additional pc artist
  DARREN HEBDEN
THE TESTER
  STEVE SUMNER
```

**`Richard Teather` is also in the volume descriptor.** The ISO's data-preparer
field reads `Richard Teather (Programmer) - ISOCD 1.04 by Pantaray, Inc. USA -`,
so the man in the photograph on the credits screen is the man who ran the
mastering tool. The credit and the file system agree.

And the credits describe a **two-platform project**: every music and art credit
is marked `(PC & AMIGA)` or `(PC)`, there is a separate `THE PC ARTIST` and an
`additional pc artist`, and one line -- John Avery's -- is marked
`(CD ROM & CD32)`. The CD32 release is the third branch of a project whose
other two were an Amiga floppy game and a PC game.

## Krisalis, twice over

Three of the names here turn up again on
[Ultra CD-i Soccer](https://github.com/vs-sr-dev/cdi-ultracdisoccer-doc),
Krisalis's 1997 Philips CD-i title, one console and one year away:

| Name | Legends (CD32, 1996) | Ultra CD-i Soccer (CD-i, 1997) |
|---|---|---|
| **Pete Harrap** | `PETER HARRAP (PC)`, programmer | `Arcade Engine` |
| **Phil Hackney** | graphics | `Artwork` |
| **John Avery** | `(CD ROM & CD32)` music | `Intro Music and Sound Effects` |

The same small studio in Rotherham, the same people, two consoles that could
hardly be less alike, and both discs credit them by name in the shipped data.

## Placeholders that shipped

`SIGN MESSAGE 1` through `SIGN MESSAGE 8`, verbatim, in the text files:

| Level | English | French | German |
|---|---:|---:|---:|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 3 | **8** | 0 | 0 |
| 4 | 1 | 0 | **1** |
| 5 | **8** | 0 | 0 |

**Eighteen placeholder records shipped**, and the pattern in them is the more
interesting half. Levels 1 and 2 -- the two biggest, with 115 and 121 records
-- had every sign written. Levels 3 and 5 did not, and where the English file
still says `SIGN MESSAGE 4`, the French and German files at the same index are
**empty strings**. The translators were handed a file with placeholders in it
and left those slots blank rather than translating "SIGN MESSAGE 4"; nobody
went back and did the same to the English.

Level 4 is the one that got most of the way: seven of its eight signs were
written, `SIGN MESSAGE 8` survives in English, and the German file kept one
too.

Add the fifteen `XXXXXXXXXXXXXXXXXXXXX` records -- five levels times three
languages, every one of them -- and the disc ships **33 placeholder
strings**.

## The checksum nobody checks

Every one of the 79 packed files carries a 32-bit checksum in its last twelve
bytes. The decruncher steps over it with `subq.w #4,a0` and never reads it.
The cruncher computed it, the container reserves space for it, and the loader
does not care. See [05-compression.md](05-compression.md).

## Named palettes for rooms nobody sees named

The level executables carry the level designer's own palette names -- and
their unused slots:

```
Level 1   MAIN, QAGWAAZ, GAHONGA, CAVE GRN, GUARDIAN, VOLCANO, TEPEE,
          DARKCAVE, BEAR, NEST, HOPPER, DARK FOR, EMPTY, EMPTY, EMPTY, INVENT
Level 2   ... INTERIOR, EMPTY x5, INVENT
Level 3   ... SHOP, EMPTY x7
```

Fifteen or sixteen fixed slots per level, with the spares still labelled
`EMPTY PAL`. Level 3 shipped with **seven** of its fifteen palette slots
empty.

`QAGWAAZ` and `GAHONGA` are the two rock-throwing giants of Iroquois legend,
spelled the way an encyclopaedia of the period spells them, in the level set
in 1400AD America.

## Three copies of one sprite bank

`Level4/sprites5.pak`, `sprites6.pak` and `sprites7.pak` are 51,892 bytes
each and 97 % identical. Their manifests differ by one code out of eleven --
`R03`, `R05`, `R07` -- so 100 KB of disc holds three copies of ten identical
objects so that one object can be three colours. See
[08-sprites-and-levels.md](08-sprites-and-levels.md).

## `/Boot.Id`

Five bytes -- `V1.0` and a newline -- referenced by nothing.

## And a whole console's worth of ROM removed in 100 bytes

`c/ShutDown` opens `freeanim.library` in order to call `RemLibrary` on it, and
does nothing else. It is the first program in this series to open the CD32's
boot-animation library specifically to delete it. See
[04-boot-chain.md](04-boot-chain.md).
