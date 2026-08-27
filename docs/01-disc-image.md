# The disc image

## The cue sheet

```
CATALOG 5012323060062
FILE "... (Track 01 of 29)[!].iso" BINARY
  TRACK 01 MODE1/2048
    INDEX 01 00:00:00
FILE "... (Track 02 of 29)[!].wav" WAVE
  TRACK 02 AUDIO
    PREGAP 00:02:00
    INDEX 01 00:00:00
FILE "... (Track 03 of 29)[!].wav" WAVE
  TRACK 03 AUDIO
    INDEX 00 00:00:00
    INDEX 01 00:02:00
   ... and so on to track 29
```

**One data track and twenty-eight audio tracks.** Track 2 takes its two-second
pregap as a `PREGAP` directive, so those 150 sectors are not in any file;
tracks 3 to 29 carry theirs inside the file as `INDEX 00`/`INDEX 01`. The
`CATALOG` is a real thirteen-digit UPC, unlike [Speris](
https://github.com/vs-sr-dev/cd32-thesperislegacy-doc)'s thirteen zeros.

## The audio

| Track | Bytes | Seconds |
|---:|---:|---:|
| 02 | 45,706,416 | 259.11 |
| 03 | 28,593,264 | 162.09 |
| 04 | 16,673,328 | 94.52 |
| 05 | 22,948,464 | 130.09 |
| 06 | 28,647,360 | 162.40 |
| 07 | 23,557,632 | 133.55 |
| 08 | 22,706,208 | 128.72 |
| 09 | 28,743,792 | 162.95 |
| 10 | 11,999,904 | 68.03 |
| 11 | 44,147,040 | 250.27 |
| 12 | 24,940,608 | 141.39 |
| 13 | 15,250,368 | 86.45 |
| 14 | 27,283,200 | 154.67 |
| 15 | 24,942,960 | 141.40 |
| 16 | 26,394,144 | 149.63 |
| 17 | 24,867,696 | 140.97 |
| 18 | 31,074,624 | 176.16 |
| 19 | 20,119,008 | 114.05 |
| 20 | 20,206,032 | 114.55 |
| 21 | 28,724,976 | 162.84 |
| 22 | 16,384,032 | 92.88 |
| 23 | 23,719,920 | 134.47 |
| 24 | 35,536,368 | 201.45 |
| 25 | 23,908,080 | 135.53 |
| 26 | 25,149,936 | 142.57 |
| 27 | 16,783,872 | 95.15 |
| 28 | 31,086,384 | 176.23 |
| 29 | 4,235,952 | **24.01** |

**28 tracks, 3,936.1 seconds, 295,209 sectors.** All 16-bit stereo 44.1 kHz,
as Red Book requires. The last track is 24 seconds and every other track is
between 68 and 259; a 24-second track at the end of a soundtrack is the shape
of a jingle, not a song.

## The arithmetic of the disc

| | Sectors | Share of 333,000 |
|---|---:|---:|
| Data track (image) | 2,404 | 0.72 % |
| Track 2 pregap | 150 | 0.05 % |
| Audio tracks | 295,209 | **88.6 %** |
| **Total** | **297,763** | **89.4 %** |

That is the fullest disc in this series by a wide margin -- [Marvin](
https://github.com/vs-sr-dev/cd32-marvinsmarvellousadventure-doc) was 60.7 %
and everything else under 20 % -- and the *game* on it is the second smallest.
Legends spends 0.72 % of a CD on itself and 88.6 % on music.

## The sector map

Built from the directory against the **declared** volume size, not the image
size, by `tools/sectormap.py`:

```
image      2404 sectors (4,923,392 bytes)
declared   2252 sectors
files 111, directories 7
claimed 2220, unclaimed 32
  unclaimed 2220-2251 (32 sectors), 0 non-zero bytes
beyond the declared volume: 152 sectors, 0 non-zero bytes
```

**Thirty-two zero sectors at the end of the declared volume**, which is now the
fourth CD32 disc cut with ISOCD 1.04 to show exactly 32 -- Marvin, Prey CD32
and Speris are the others. Nothing else in the volume is unclaimed: the
trademark block at sector 21 is accounted for by following the pointer, and
sector 23 -- which a naive map reports as orphaned -- is the second half of the
4,096-byte root directory.

**Beyond the declared volume the image runs 152 sectors further, all zero.**
The declared size is 2,252 and the image is 2,404. That number is not
arbitrary: Marvin declares 6,681 in a 6,833-sector image and Speris declares
2,303 in a 2,455-sector image, so **three ISOCD 1.04 discs overrun by exactly
152 sectors**. Dragonstone overruns by 106 and Prey CD32 not at all, so it is
not a property of the tool alone -- but 152 has now turned up three times.
