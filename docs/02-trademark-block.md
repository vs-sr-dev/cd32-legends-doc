# The trademark block

Follow the pointer; do not compute the position. `tools/tmblock.py` reads the
`'TM'` tag out of the primary volume descriptor's application-use area, takes
the length and the LBA that follow it, and dumps exactly that many bytes.

```
application-use area: 00 46 53 00 00 54 4d 00 14 00 00 08 00 00 00 00 15 00 00 00
'TM' tag at +5, length 2048 bytes (1.0 sectors), LBA 21
SHA-1 c5ffcef2a5e33d2df606185823cd95d1c174d65f
non-zero bytes 1640 of 2048
```

Field by field, from offset 883:

```
883:  00
884:  46 53 00 00      "FS"                    -- ISOCD's own record
888:  54 4D 00 14      "TM", 0x0014 = 20       -- a constant, not an LBA
892:  00 00 08 00      0x0800 = 2,048          -- the block's length
896:  00 00 00 15      21                      -- the block's LBA
```

The `FS` record in front of the `TM` one is ISOCD's; a parser that reads fixed
offsets instead of finding the tag lands on the wrong longwords, because the
CDTV masters omit `FS`.

## What is there

The whole 2,048 bytes are the Commodore trademark sector, and its SHA-1 is
**`c5ffcef2a5e33d2df606185823cd95d1c174d65f`**.

That hash is not new. It is byte for byte the block on **Dragonstone**,
**Marvin's Marvellous Adventure** and **Prey (CD32)**. Legends is the
**fourth** CD32-era disc to carry the identical sector: four studios, four
publishers, four engines, and thirty-eight months between Prey's master
(1993-11-29) and this one.

The first ~1,100 bytes are an ASCII-art Commodore copyright banner:

```
*************************************************
*                                               *
* Copyright (c) 1993 - Commodore Electronics Ltd. *
*              All rights reserved.             *
```

and at offset `0x44C`, 876 bytes of unlinked AmigaDOS object file: compilation
unit **`exec`**, 268 bytes of 68000 code defining `AddPort`, `GetMsg`,
`PutMsg`, `FindPort`, `ReplyMsg` and `WaitPort`, `HUNK_SYMBOL` intact, local
labels `REMHEAD.033` and `ENABLE.031/032/034` -- Commodore's own Exec assembler
macros expanded by line number. The full anatomy is in the [platform
notes](https://github.com/vs-sr-dev/cd32-platformnotes-doc); it is the same
876 bytes here as everywhere else.

## What it means for the format

The [platform notes](https://github.com/vs-sr-dev/cd32-platformnotes-doc)
already established the mechanism: Commodore shipped the block to developers
**as a file**, Prey's CD32 master still carries it as `/CD32.TM`, and ISOCD
copies whatever file it is handed into the reserved area. Speris then showed
that a CD32 disc can just as easily be handed the *CDTV* file instead, and end
up with 22,152 bytes of `cdtv.device` in the reserved area of a CD32 game.

Legends does not change that. What it does is move the count: of the five
CD32-era discs examined so far, **four carry the Commodore banner and one
carries the CDTV driver**. One anomaly in five, not one in four.

**Nothing on this disc reads the block.** No file names it, no code seeks to
sector 21, and the directory does not cover it. It is there because the
*Amiga CD32 Developer Notes* say the console will not boot without it.
