# Sprite bank manifests

Every level executable carries one compiled string listing the contents of its
sprite banks: object codes of one letter and two digits, separated by `x`, with
`xEND` between banks.  There is no count and no index -- the separators are the
whole structure.

**The manifest and the bank agree exactly.** Each `sprites`N`.pak` begins with
a table of 32-bit offsets whose length is `4 x` the entry count; on all 34
banks that count is **twice** the number of codes in the matching manifest
group, so every named object occupies two slots.  The check below is the
verification, not an illustration: it is run over all five levels.

| Level | Bank | Codes in manifest | Offsets in bank | 2 x codes | Match |
|---|---|---:|---:|---:|---|
| 1 | sprites1 | 61 | 122 | 122 | yes |
| 1 | sprites2 | 13 | 26 | 26 | yes |
| 1 | sprites3 | 11 | 22 | 22 | yes |
| 1 | sprites4 | 26 | 52 | 52 | yes |
| 1 | sprites5 | 24 | 48 | 48 | yes |
| 1 | sprites6 | 34 | 68 | 68 | yes |
| 1 | sprites7 | 7 | 14 | 14 | yes |
| 1 | sprites8 | 6 | 12 | 12 | yes |
| 2 | sprites1 | 58 | 116 | 116 | yes |
| 2 | sprites2 | 11 | 22 | 22 | yes |
| 2 | sprites3 | 9 | 18 | 18 | yes |
| 2 | sprites4 | 16 | 32 | 32 | yes |
| 2 | sprites5 | 34 | 68 | 68 | yes |
| 2 | sprites6 | 12 | 24 | 24 | yes |
| 2 | sprites7 | 11 | 22 | 22 | yes |
| 2 | sprites8 | 11 | 22 | 22 | yes |
| 3 | sprites1 | 20 | 40 | 40 | yes |
| 3 | sprites2 | 28 | 56 | 56 | yes |
| 3 | sprites3 | 13 | 26 | 26 | yes |
| 3 | sprites4 | 15 | 30 | 30 | yes |
| 3 | sprites5 | 6 | 12 | 12 | yes |
| 4 | sprites1 | 28 | 56 | 56 | yes |
| 4 | sprites2 | 40 | 80 | 80 | yes |
| 4 | sprites3 | 3 | 6 | 6 | yes |
| 4 | sprites4 | 11 | 22 | 22 | yes |
| 4 | sprites5 | 11 | 22 | 22 | yes |
| 4 | sprites6 | 11 | 22 | 22 | yes |
| 4 | sprites7 | 11 | 22 | 22 | yes |
| 5 | sprites1 | 10 | 20 | 20 | yes |
| 5 | sprites2 | 13 | 26 | 26 | yes |
| 5 | sprites3 | 6 | 12 | 12 | yes |
| 5 | sprites4 | 15 | 30 | 30 | yes |
| 5 | sprites5 | 6 | 12 | 12 | yes |
| 5 | sprites6 | 16 | 32 | 32 | yes |

All 34 rows match.

## The manifests

**Level 1, sprites1** (61 objects)

```
B11 B13 B15 B21 B23 B25 B27 B33 B37 B39 C03 C05 C09 C13 C15 C19 D03 D05 D13 E07 F03 F09 F13 F23 G03 G07 H01 I01 M01 M05 M11 M13 M15 N01 O01 O05 P01 P03 P09 R03 R05 R07 R09 R15 S05 S09 S31 S33 S35 S37 S17 S19 T11 T13 T15 U01 U03 W01 W03 S45 R17
```

**Level 1, sprites2** (13 objects)

```
B01 B03 C03 C09 E07 F01 F03 G03 I01 Q01 S05 S39 T01
```

**Level 1, sprites3** (11 objects)

```
B05 C03 C09 E07 F09 F21 G01 G03 G11 I01 S05
```

**Level 1, sprites4** (26 objects)

```
B07 B09 B41 B43 C01 C03 C07 C09 D01 D05 E03 E07 F05 F07 I01 O03 R01 R13 S01 S05 S15 T03 T05 T07 T09 S45
```

**Level 1, sprites5** (24 objects)

```
A01 B29 C03 C07 C09 C11 E07 F03 F13 F17 F19 D05 I01 I03 M07 O01 R13 S05 S07 S23 T17 W03 Z01 R19
```

**Level 1, sprites6** (34 objects)

```
B19 B25 B29 B31 B35 C03 C09 C17 D07 D09 D11 E07 F11 F19 G03 G09 I01 I03 K01 M03 M09 P05 P07 Q03 R13 S05 S11 S13 S21 S25 S27 S29 S41 O01
```

**Level 1, sprites7** (7 objects)

```
B17 B19 B35 C09 E07 I01 S05
```

**Level 1, sprites8** (6 objects)

```
C03 C09 E05 E07 I01 S05
```

**Level 2, sprites1** (58 objects)

```
B01 B03 B05 B07 B13 B15 B17 C01 C03 C05 C07 C09 D01 D03 D07 E03 E05 F05 G01 G03 G05 G07 G09 G13 H01 H03 H05 H09 H11 I01 J05 J07 J09 K01 K03 K07 M01 M11 N01 O01 P01 P03 P05 P07 P09 R01 R03 R05 S09 S11 S13 S15 S17 S19 T01 W01 W03 S27
```

**Level 2, sprites2** (11 objects)

```
B21 E05 F07 F09 I01 I03 O03 S23 S25 T01 S27
```

**Level 2, sprites3** (9 objects)

```
B19 G11 I01 M03 M07 M09 R09 S23 T01
```

**Level 2, sprites4** (16 objects)

```
C01 D05 D11 E05 F05 G05 G07 H09 I01 J01 J03 P01 P03 P05 S17 T01
```

**Level 2, sprites5** (34 objects)

```
B11 B23 C01 D09 E01 E05 F01 F03 F05 G15 G17 G19 G21 G23 H07 H09 I01 J11 K05 K09 M05 M09 P11 S17 S21 S23 T01 T03 T05 T07 T09 T11 T13 S27
```

**Level 2, sprites6** (12 objects)

```
C01 E05 F05 H09 I01 N03 S01 S03 S05 S07 S17 T01
```

**Level 2, sprites7** (11 objects)

```
C01 E05 E07 F05 I01 L01 L03 M01 M09 N01 T01
```

**Level 2, sprites8** (11 objects)

```
B09 C01 E05 F05 I01 J07 L05 M13 O01 P09 T01
```

**Level 3, sprites1** (20 objects)

```
B01 C01 E01 H01 H03 H05 I01 M01 M17 P01 R01 S01 S03 S05 S15 S21 T01 T03 W01 W05
```

**Level 3, sprites2** (28 objects)

```
B01 C01 E01 D01 F03 H01 H03 H05 I01 M01 M03 M05 M07 M15 R01 R03 R07 S01 S03 S05 S11 S17 S19 S23 T01 T03 W03 S25
```

**Level 3, sprites3** (13 objects)

```
A01 B01 B03 E01 F01 I01 M09 M11 M13 S07 S09 T01 W07
```

**Level 3, sprites4** (15 objects)

```
B05 B07 E01 I01 I03 I05 I07 I09 I11 I13 I15 I17 L01 P03 W09
```

**Level 3, sprites5** (6 objects)

```
B09 C01 E01 I01 K01 T01
```

**Level 4, sprites1** (28 objects)

```
A01 B01 B13 C01 D03 E05 F07 G13 G21 G23 H15 H17 I01 I03 L03 P03 R01 S05 S07 S13 S17 S21 T03 T07 T09 T11 Y01 Y03
```

**Level 4, sprites2** (40 objects)

```
A01 B05 B11 B07 D01 E05 F01 F05 F09 F11 G09 G11 G15 G17 G19 H01 H15 I01 I05 J01 J03 K01 K03 P01 P05 S01 S03 S09 S11 S13 S15 S19 S23 T01 T05 T07 T09 Y05 Z01 S25
```

**Level 4, sprites3** (3 objects)

```
B03 E05 I01
```

**Level 4, sprites4** (11 objects)

```
B09 E03 E05 H03 H05 H07 H09 H11 H13 I01 N01
```

**Level 4, sprites5** (11 objects)

```
E01 E05 F03 G01 G03 G05 G07 I01 M01 R03 T07
```

**Level 4, sprites6** (11 objects)

```
E01 E05 F03 G01 G03 G05 G07 I01 M01 R05 T07
```

**Level 4, sprites7** (11 objects)

```
E01 E05 F03 G01 G03 G05 G07 I01 M01 R07 T07
```

**Level 5, sprites1** (10 objects)

```
E01 G03 H01 I01 L01 R01 R03 T01 E03 N01
```

**Level 5, sprites2** (13 objects)

```
B01 E01 H01 I01 M01 R01 R03 S01 T01 T03 T05 E03 N01
```

**Level 5, sprites3** (6 objects)

```
E01 H01 I01 T01 E03 N01
```

**Level 5, sprites4** (15 objects)

```
B01 E01 H01 I01 L03 M01 O01 R01 R03 S01 S05 T01 T05 E03 N01
```

**Level 5, sprites5** (6 objects)

```
E01 G01 I01 T01 E03 N01
```

**Level 5, sprites6** (16 objects)

```
B01 B03 E01 H01 H03 H05 H07 I01 P01 S03 T01 T05 T07 T09 E03 N01
```

## The three identical banks of level 4

`Level4/sprites5.pak`, `sprites6.pak` and `sprites7.pak` unpack to **51,892
bytes each**, carry byte-identical offset tables, and differ in 2.4 % and 3.0 %
of their bytes.  Their manifests are identical except for one code:

```
sprites5   E01 E05 F03 G01 G03 G05 G07 I01 M01 R03 T07
sprites6   E01 E05 F03 G01 G03 G05 G07 I01 M01 R05 T07
sprites7   E01 E05 F03 G01 G03 G05 G07 I01 M01 R07 T07
```

One object in eleven, three times over -- and the manifests say which one.
