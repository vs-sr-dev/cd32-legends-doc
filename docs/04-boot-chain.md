# The boot chain

Five files, 3,614 bytes between them, and one of them is never run.

## `s/StartUp-Sequence` -- the one the CD32 executes

253 bytes:

```
C:ShutDown

C:SetPatch QUIET

C:Assign >NIL: Legends_Disk1: CD0:
C:Assign >NIL: Legends_Disk2: CD0:
C:Assign >NIL: Legends_Disk3: CD0:
C:Assign >NIL: Legends_Disk4: CD0:
C:Assign >NIL: Legends_Disk5: CD0:
C:Assign >NIL: Legends_Disk6: CD0:

SYS:Legends
```

Six `assign` lines pointing six floppy volume names at the CD, and then the
game. This is the same manoeuvre [Speris](
https://github.com/vs-sr-dev/cd32-thesperislegacy-doc) uses -- there it was
four disks and seven lines -- and it means the port did not have to touch a
single path inside the game. Every file the code opens is still addressed by
the floppy it used to live on.

**`Legends_Disk4:` is assigned here and named by nothing else on the disc.**
See [11-leftovers.md](11-leftovers.md).

## `/StartUp-Sequence` -- the one that is not

41 bytes, in the **root**, where the CD32 never looks:

```
Execute AssignInfo
Legends_Disk1:Legends
```

and the `AssignInfo` it executes, 210 bytes, is not a CD script at all:

```
Assign Legends_Disk1: Work:Legends
Assign Legends_Disk2: Work:Legends
Assign Legends_Disk3: Work:Legends
Assign Legends_Disk4: Work:Legends
Assign Legends_Disk5: Work:Legends
Assign Legends_Disk6: Work:Legends
```

`Work:Legends` is a hard-disk path. These two files are the **boot pair of the
A1200 hard-disk installation** -- the installer copies them onto a floppy it
formats for you -- and they shipped on the CD because the whole build
directory did. Nothing on the CD32 reads either of them.

## `c/ShutDown` -- 100 bytes that end the boot animation

The smallest program on the disc, and the most CD32-specific thing in the boot
chain. One code hunk of 44 bytes, one relocation:

```
    lea     freeanim_name(pc),a1     ; 43F9 xxxxxxxx  (the one relocation)
    movea.l 4.w,a6
    jsr     -552(a6)                 ; OpenLibrary
    movea.l d0,a1
    movea.l 4.w,a6
    jsr     -414(a6)                 ; CloseLibrary
    rts
freeanim_name:
    dc.b    'freeanim.library',0
```

`freeanim.library` is the CD32 ROM library that runs the boot animation. Opening
it and closing it again is what Commodore tells a CD32 title to do to end the
animation and get its memory back, and this is that and nothing more, without even
a look at whether the open succeeded. It is what `c/FreeAnim` does on Dragonstone
under another name. `freeanim.library` is not on the disc, because on a CD32 it is
in ROM.

*Until December 2026 this page read −414 as `RemLibrary` and had the program take the
library out of the system. −414 is `CloseLibrary`; `RemLibrary` is −402.*

## `c/SetPatch` and `c/Assign`

| File | Version | Size | SHA-1 |
|---|---|---:|---|
| `c/Assign` | `$VER: assign 37.4 (25.4.91)` | 3,220 | `b5b7edb67f578019d46af425a16458ec0cdb1c2e` |
| `c/SetPatch` | `$VER: setpatch 39.6 (8.9.92)` | 7,364 | `4d4aae988310b07726329e436b2250c0f769ddff` |

`c/SetPatch` is **byte-identical to Marvin's Marvellous Adventure's**, same
7,364 bytes, same hash -- two different studios, two different publishers, two
years apart, one file. Commodore's SetPatch 39.6 circulated as a single blob
in the same way the trademark block did.

`c/Assign` is version **37.4, from April 1991** -- Workbench 2.04 -- on a 1996
CD32 disc whose SetPatch is from Workbench 3.0. Whoever assembled `c/`
took the two commands from whatever was to hand.

`c/SetPatch` also carries `This disk requires Kickstart version 2.0 or
greater.` -- a message that can only fire on a machine that is not a CD32.

## What is not in `c/`

`c/Execute` is **not on the disc**, and two files ask for it: the root
`StartUp-Sequence` opens with `Execute AssignInfo`, and the installer's script
has `Copy C:Execute DF0:c`. Neither runs on a CD32 -- the console never reads
the root `StartUp-Sequence` and never runs the installer -- so nothing here is
broken. But the copy of `Execute` those two files expect to find in `C:` is
one the CD32 build does not ship, which is a small piece of evidence that the
root pair came along for the ride rather than being written for this disc.

## `/Boot.Id`

Five bytes: `V1.0` and a newline. Nothing on the disc reads it.
