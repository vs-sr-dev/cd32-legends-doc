# Text

Three languages -- English, German, French -- and they live in two different
places by two different mechanisms.

## The story, compiled into the front end

The five story screens are **not** in a file. They are 7,612 bytes of 7-bit
ASCII inside `/Legends`, from hunk offset `0x1D96` to `0x3B52`, laid out as
**ten groups of three**: English, German, French, in that order, every time.

```
0x1D96          A short time in the future,
                in a galaxy very close by...
0x1DDF        In nicht allzu ferner Zukunft
                in einer nahen Galaxis...
0x1E28       Dans un futur pas tres lointain,
               dans une galaxie tres proche...
```

There is no index and no length field: each string is NUL-terminated, lines
inside a string are separated by `0x0D`, and the code walks them in order.
Lines are pre-broken and pre-centred with leading spaces, so the font needs no
measuring and no word wrap. The story runs from
"Our story begins in the year 2025AD" to "The fight was on!" and it is
reproduced in full in [notes/dialogue.md](../notes/dialogue.md).

**The German and French are 7-bit.** `AuBerirdische` for *Außerirdische*,
`Sudpol` for *Südpol*, `Agypten` for *Ägypten*, `zerstoren` for *zerstören*,
`apres JC` for *après JC*. Every accent and every eszett is dropped rather
than transliterated, which is what happens when the font has 77 glyphs and
none of them is accented -- see [07-graphics.md](07-graphics.md).

The rest of the front end's text sits after it: the menu prompts, the
password screen, the five destination names, and the completion messages.

| English | German | French |
|---|---|---|
| `1400AD America` | `1400 - Amerika` | `Amerique, 1 400 Apres JC` |
| `500AD England` | `500 - England` | `Angleterre, 500 Apres JC` |
| `2000BC Egypt` | `2000 v. Chr. - Agypten` | `Egypte, 2 000 Avant JC` |
| `400BC China` | `400 v. Chr. - China` | `Chine, 400 Avant JC` |
| `2025AD Alien Spacecraft` | `2025 - Alien-Raumschiff` | `Vaisseau spatial ET 2025 Apres JC` |

Five destinations, in the order the levels are numbered.

## The in-level text: `RDT!`

Fifteen files, three per level, and each one begins with the four bytes
`RDT!`. After that there is no header at all:

```
RDT!     WELCOME TO     \nTHE BIG GREEN FOREST\xFF\xFE
         WELCOME TO      \nTHE STRANGE CROP CIRCLE\xFF\xFE
```

`0x0A` between lines, `0xFF 0xFE` between records, and that is the entire
format. No count, no index, no offset table, no key. `tools/rdt.py` reads it
in twenty lines.

The three languages of a level always hold the **same number of records**, so
the record index is the identifier:

| Level | English | French | German |
|---|---:|---:|---:|
| 1 | 115 records, 395 lines | 115 / 434 | 115 / 409 |
| 2 | 121 records, 401 lines | 121 / 452 | 121 / 418 |
| 3 | 57 records, 156 lines | 57 / 157 | 57 / 150 |
| 4 | 80 records, 247 lines | 80 / 265 | 80 / 253 |
| 5 | 27 records, 73 lines | 27 / 56 | 27 / 54 |

French is consistently the longest and English the shortest, which is normal.
What is not normal is that the counts are identical to the record: someone
kept the three files in step by hand, for 400 records, in a format with no
mechanism to check that they are.

Everything the game says is upper case, padded with spaces to centre it, and
30 columns wide -- the same fixed-column, pre-centred discipline as the story
screens.

## The box-drawing alphabet

The inventory screen's records look like this:

```
   INVENTORY       WEAPONS
 ioj ioj ioj ioj  ioj ioj ioj
 p/m p/m p/m p/m  p/m p/m p/m
 knl knl knl knl  knl knl knl
```

`i o j` / `p / m` / `k n l` are the top, middle and bottom rows of a box, and
`iooooooooooooj` is a wide one. The level executables carry the alphabet that
explains it:

```
ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:.
abcdefgh/ijklmnopqrstuvw
```

Two alphabets, one font: the upper-case row is text and the lower-case row is
a box-drawing set, so the level's message system can draw its own frames
using nothing but the text renderer.

## Passwords

The front end holds the password machinery: `Password: `, `Invalid Password`,
`Your password is`, and three eight-character fields pre-filled with
`AAAAAAAA`, one per language. There is no `nonvolatile.library` call anywhere
on the disc, so the CD32's own save mechanism is not used -- a game ported
from floppy keeps the floppy game's password system.

Alongside them, in the level executables:

```
QWERTYUIOP
ASDFGHJKL
```

A keyboard layout, on a console that shipped with a joypad. Legends is now the
second disc in this series to carry one, after Dragonstone's full UK
rawkey-to-ASCII table.
