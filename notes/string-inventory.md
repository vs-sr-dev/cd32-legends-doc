# String inventory

Printable-ASCII runs of five characters or more, by file and offset, as
`tools/strs.py` prints them.  The five level executables are listed after being
unpacked, so their offsets are into the 1.1-1.5 MB blob, not into the file on
the disc.  The story text of the front end and the in-level dialogue are large
enough to have their own pages -- see [dialogue.md](dialogue.md) -- and are
summarised rather than repeated here.

## `/Legends` -- the front end

Offsets are into the file; the code hunk starts at `0x24`, so subtract that for
a hunk offset.

### The loader's file table, `0x19F0`-`0x1C86`

A single run of 57 NUL-terminated names, six volume names first and then every
file the front end can ask for, in the order the code indexes them.  **Every one
of the 51 filenames exists on the disc**, and three of them are spelled with
capitals the disc does not use -- `FontWhit.Pak` for `fontwhit.pak` and so on,
which AmigaDOS does not care about.

```
Legends_Disk1:
Legends_Disk2:
Legends_Disk3:
Legends_Disk4:
Legends_Disk5:
Legends_Disk6:
FontWhit.Pak
FontYell.Pak
FontBlue.Pak
Legends.Pak
TitleScr.Pak
TitleScr.Pal
KrisLogo.Pak
KrisLogo.Pal
FontMask.Pak
StarBack.Pak
StarBack.Pal
Story1.Pak
Story1.Pal
Story2.Pak
Story2.Pal
Story3.Pak
Story3.Pal
Story4.Pak
Story4.Pal
Story5.Pak
Story5.Pal
WorldMap.Pak
WorldMap.Pal
Warp.Pak
Warp.Pal
Arrow.Pak
MainDude.Pak
MainDude.Pal
Programs.Pak
Programs.Pal
Artists.Pak
Artists.Pal
Tester.Pak
Tester.Pal
EndSeq1.Pak
EndSeq1.Pal
EndSeq2.Pak
EndSeq2.Pal
Explode.Pak
Explode.Pal
Select.Pak
Select.Pal
English.Pak
German.Pak
French.Pak
Level1/
Level2/
Level3/
Level4/
Level5/
Title.Mod
```

### Everything else in the front end

The block from `0x1DBA` to `0x3B76` is the five story screens in English,
German and French, seventeen paragraphs each; it is reproduced in
[dialogue.md](dialogue.md#the-story-screens).  What is left:

| Offset | String |
|---|---|
| `0x001CA1` | `ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890?!.:;,()&'%+-= ` |
| `0x001D8A` | `Please Insert : ` |
| `0x001D9C` | `Bitte einlegen: ` |
| `0x001DAE` | `Inserez : ` |
| `0x003B76` | `Press ` |
| `0x003B81` | ` To Start` |
| `0x003B8C` | `Drucke ` |
| `0x003B98` | ` zum Starten` |
| `0x003BA6` | `Appuyez sur le ` |
| `0x003BB6` | `Rouge` |
| `0x003BBC` | ` pour commencer` |
| `0x003BCC` | `or Press ` |
| `0x003BDB` | ` To Enter Password` |
| `0x003BEF` | `oder ` |
| `0x003BFA` | ` zur Kennworteingabe.` |
| `0x003C1A` | ` pour entrer un mot de passe` |
| `0x003C38` | `Please Choose Your Path` |
| `0x003C52` | `Bitte wahle Deinen Pfad.` |
| `0x003C6D` | `Choisissez votre chemin` |
| `0x003C86` | `Initialising Level, Please Wait...` |
| `0x003CAB` | `Initialisiere Level, bitte warten...` |
| `0x003CD2` | `Initialisation, veuillez patienter...` |
| `0x003CF9` | `Password: ` |
| `0x003D11` | `Kennwort: ` |
| `0x003D29` | `Mot de passe : ` |
| `0x003D44` | `AAAAAAAA` |
| `0x003D4E` | `AAAAAAAA` |
| `0x003D58` | `AAAAAAAA` |
| `0x003D62` | `Invalid Password` |
| `0x003D75` | `Ungultiges Kennwort` |
| `0x003D8B` | `Mot de passe incorrect` |
| `0x003DA3` | `Congratulations` |
| `0x003DB5` | `Gluckwunsch` |
| `0x003DC3` | `Felicitations` |
| `0x003DD2` | `Your password is` |
| `0x003DE5` | `Dein Kennwort lautet` |
| `0x003DFC` | `Votre mot de passe est` |
| `0x003E14` | `Travelling through time portal...` |
| `0x003E38` | `Wir durchschreiten das Zeitportal...` |
| `0x003E5F` | `Franchir le portail temporel...` |
| `0x003E80` | `About to enter` |
| `0x003E91` | `Ziel ist` |
| `0x003E9C` | `Pret a entrer` |
| `0x003EAB` | `1400AD America` |
| `0x003EBC` | `1400 - Amerika` |
| `0x003ECD` | `Amerique, 1 400 Apres JC` |
| `0x003EE7` | `500AD England` |
| `0x003EF7` | `500 - England` |
| `0x003F07` | `Angleterre, 500 Apres JC` |
| `0x003F21` | `2000BC Egypt` |
| `0x003F30` | `2000 v. Chr. - Agypten` |
| `0x003F49` | `Egypte, 2 000 Avant JC` |
| `0x003F61` | `400BC China` |
| `0x003F6F` | `400 v. Chr. - China` |
| `0x003F85` | `Chine, 400 Avant JC` |
| `0x003F9A` | `2025AD Alien Spacecraft` |
| `0x003FB4` | `2025 - Alien-Raumschiff` |
| `0x003FCE` | `Vaisseau spatial ET 2025 Apres JC` |
| `0x003FF0` | `Hyper drive engaged...` |
| `0x004008` | `Hyperantrieb aktiviert...` |
| `0x004023` | `Hyper drive active...` |
| `0x004039` | `Escape velocity achieved!` |
| `0x004054` | `Fluchtgeschwindigkeit erreicht!` |
| `0x004075` | `Vitesse de fuite atteinte!` |
| `0x004090` | `The Earth is saved from evil` |
| `0x0040AE` | `Die Erde ist gerettet` |
| `0x0040C5` | `La terre est liberee des forces du mal` |
| `0x0040ED` | `And it only took you...` |
| `0x00411B` | `Et cela ne vous a pris que...` |
| `0x004186` | `dos.library` |
| `0x004192` | `intuition.library` |
| `0x0041A4` | `graphics.library` |
| `0x0041B5` | `ciaa.resource` |
| `0x0041C3` | `ciab.resource` |
| `0x0041D1` | `Legends A1200 V1.00` |
| `0x004615` | `cd.device` |
| `0x004A4C` | `TIRDQ` |
| `0x004D4A` | `TIRDQ` |
| `0x00524F` | `2NuBy` |
| `0x0053AD` | `oNuJ9` |
| `0x005769` | `rNuBy` |
| `0x00650A` | `TIRDQ` |
| `0x006F18` | `NuNua` |
| `0x006FF8` | `RAMCRAMFRAMPr` |
| `0x007160` | `NuTHQ` |
| `0x007182` | ` <RAMCa` |
| `0x0071B0` | `RAMCg(/` |
| `0x0071B8` | `"<RAMPaPf` |
| `0x0071C4` | `"<RAMFaDf` |
| `0x0071D0` | `"<RAMCa8X` |
| `0x0071E8` | `"<RAMD`` |
| `0x007212` | `RAMCf"/` |
| `0x007220` | `"<RAMDa` |
| `0x00722C` | `"<RAMC`` |
| `0x0072A2` | `"<RAMPa` |
| `0x0072B0` | `"<RAMFa` |
| `0x0072BE` | `"<RAMCa` |
| `0x007F42` | `RAMC ` |
| `0x008B32` | `HAJAf*3` |

## `/InstallHD` -- the A1200 hard-disk installer

| Offset | String |
|---|---|
| `0x000050` | `Select Destination Directory` |
| `0x00006D` | `asl.library` |
| `0x000079` | `intuition.library` |
| `0x00008B` | `dos.library` |
| `0x00011C` | `Legends/AssignInfo` |
| `0x00012F` | `CON:20/20/600/220/Legends A1200 Install` |
| `0x000157` | `MakeDir Legends` |
| `0x000167` | `SYS:System/Format DRIVE DF0: NAME BootDisk` |
| `0x000192` | `Install DF0:` |
| `0x00019F` | `MakeDir DF0:s` |
| `0x0001AD` | `MakeDir DF0:c` |
| `0x0001BB` | `Copy C:Execute DF0:c` |
| `0x0001D0` | `Copy C:Assign DF0:c` |
| `0x0001E4` | `Copy Legends/AssignInfo DF0:` |
| `0x000201` | `Copy Legends/StartUp-Sequence DF0:s` |
| `0x000225` | `Copy Legends_Disk1:#? ALL Legends` |
| `0x000247` | `Copy Legends_Disk2:#? ALL Legends` |
| `0x000269` | `Copy Legends_Disk3:#? ALL Legends` |
| `0x00028B` | `Copy Legends_Disk4:#? ALL Legends` |
| `0x0002AD` | `Copy Legends_Disk5:#? ALL Legends` |
| `0x0002CF` | `Copy Legends_Disk6:#? ALL Legends` |
| `0x0002F1` | `Assign Legends_Disk1: ` |
| `0x000308` | `Assign Legends_Disk2: ` |
| `0x00031F` | `Assign Legends_Disk3: ` |
| `0x000336` | `Assign Legends_Disk4: ` |
| `0x00034D` | `Assign Legends_Disk5: ` |
| `0x000364` | `Assign Legends_Disk6: ` |
| `0x00037B` | `Legends` |
| `0x000384` | `Legends` |
| `0x00038D` | `Legends` |
| `0x000396` | `Legends` |
| `0x00039F` | `Legends` |
| `0x0003A8` | `Legends` |
| `0x00047A` | `        \|  IMPORTANT! : PLEASE WRITE PROTECT ALL DISKS NOW  \| \|` |
| `0x00053F` | `   Please note that for successful installation this program requires` |
| `0x000586` | `        4.7 MB of hard disk space free and a blank 3 1/2" disk.` |
| `0x0005C9` | `   You must select a drive or directory else installation will fail.` |
| `0x00060F` | ` Press Return to continue. To quit select Cancel after pressing Return.` |
| `0x0006A3` | ` \|                                     \|-. \| PLEASE REMOVE LEGENDS \|-.` |
| `0x000733` | ` \|                                     \| \| \| DISK(S) FROM DRIVE(S) \| \|` |
| `0x00080D` | ` Please insert a write-enabled blank disk into the internal disk drive.` |
| `0x000856` | `           WARNING : All data on the disk will be destroyed.` |
| `0x000894` | `   Failure to create a Boot Disk will render the HD game inoperative.` |
| `0x0008DE` | `         About to create boot disk ... Press Return to continue.` |
| `0x000921` | `           Formatting and preparing boot disk ... Please wait.` |
| `0x0009A4` | `        \|             BOOT DISK CREATION COMPLETE           \|-.` |
| `0x000A26` | `        \|         PRESS RETURN TO RETURN TO WORKBENCH       \| \|` |
| `0x000AEA` | `Directory not found` |
| `0x000B00` | ` Installing to ` |

## `/c/` and the boot scripts

```
c/Assign     0x0784  N]Nudos.library
c/Assign     0x07F3  $VER: assign 37.4 (25.4.91)
c/SetPatch   0x071E  N]Nudos.library
c/SetPatch   0x0775  Copyright 
c/SetPatch   0x0808  This disk requires Kickstart version 2.0 or greater.
c/SetPatch   0x0845  $VER: setpatch 39.6 (8.9.92)
c/SetPatch   0x0885  exec.library
c/SetPatch   0x09C2  68040.library
c/SetPatch   0x0A21  graphics.library
c/SetPatch   0x0CE9  intuition.library
c/SetPatch   0x0DEA  graphics.library
c/SetPatch   0x0DFB  intuition.library
c/SetPatch   0x0EC7  dos.library
c/SetPatch   0x0F5C  dos.library
c/SetPatch   0x102F  graphics.library
c/SetPatch   0x11AA  intuition.library
c/SetPatch   0x11BC  exec.library
c/SetPatch   0x128A  intuition.library
c/SetPatch   0x1305  graphics.library
c/SetPatch   0x14B3  exec.library
c/SetPatch   0x152F  dos.library
c/SetPatch   0x16E2  exec.library
c/SetPatch   0x1856  graphics.library
c/ShutDown   0x0037  bNufreeanim.library

--- /StartUp-Sequence (41 bytes) ---
Execute AssignInfo
Legends_Disk1:Legends

--- /s/StartUp-Sequence (253 bytes) ---
C:ShutDown

C:SetPatch QUIET

C:Assign >NIL: Legends_Disk1: CD0:
C:Assign >NIL: Legends_Disk2: CD0:
C:Assign >NIL: Legends_Disk3: CD0:
C:Assign >NIL: Legends_Disk4: CD0:
C:Assign >NIL: Legends_Disk5: CD0:
C:Assign >NIL: Legends_Disk6: CD0:

SYS:Legends

--- /AssignInfo (210 bytes) ---
Assign Legends_Disk1: Work:Legends
Assign Legends_Disk2: Work:Legends
Assign Legends_Disk3: Work:Legends
Assign Legends_Disk4: Work:Legends
Assign Legends_Disk5: Work:Legends
Assign Legends_Disk6: Work:Legends

--- /Boot.Id (5 bytes) ---
V1.0
```

## The level executables

Offsets are into the unpacked blob.  The five are near-identical builds of one
program, so only the strings that differ between them, and the ones that say
something, are listed.

| Level | Offset | String |
|---|---|---|
| 1 | `0x0C9742` | `Legends_Disk1:Comp.Pak` |
| 1 | `0x0C9759` | `Legends_Disk1:Comp.Pal` |
| 1 | `0x0C9770` | `Legends_Disk1:Fail.Pak` |
| 1 | `0x0C9787` | `Legends_Disk1:Fail.Pal` |
| 1 | `0x0C979E` | ` ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:.,!-?<>()'abcdefgh/ijklmnopqrstuvw+` |
| 1 | `0x0CD55E` | `cd.device` |
| 1 | `0x0CD5B4` | `Legends 1200/CD32 Version 0.99` |
| 1 | `0x0CD5D3` | `intuition.library` |
| 1 | `0x0CD5E5` | `graphics.library` |
| 1 | `0x0CD5F6` | `trackdisk.device` |
| 1 | `0x0CD607` | `dos.library` |
| 1 | `0x0CD613` | `arp.library` |
| 1 | `0x0CD61F` | `ciaa.resource` |
| 1 | `0x0CD62D` | `ciab.resource` |
| 1 | `0x0CD63B` | `Legends_Disk5:` |
| 1 | `0x0D0220` | `QWERTYUIOP[]` |
| 1 | `0x0D022D` | `123ASDFGHJKL;'` |
| 1 | `0x0D121E` | `NuLEVEL1/SPRITESx.PAK` |
| 1 | `0x0E7666` | `MAIN PAL    ` |
| 1 | `0x0E7673` | `QAGWAAZ PAL ` |
| 1 | `0x0E7680` | `GAHONGA PAL ` |
| 1 | `0x0E768D` | `CAVE GRN PAL` |
| 1 | `0x0E769A` | `GUARDIAN PAL` |
| 1 | `0x0E76A7` | `VOLCANO PAL ` |
| 1 | `0x0E76B4` | `TEPEE PAL   ` |
| 1 | `0x0E76C1` | `DARKCAVE PAL` |
| 1 | `0x0E76CE` | `BEAR PAL    ` |
| 1 | `0x0E76DB` | `NEST PAL    ` |
| 1 | `0x0E76E8` | `HOPPER PAL  ` |
| 1 | `0x0E76F5` | `DARK FOR PAL` |
| 1 | `0x0E7702` | `EMPTY PAL   ` |
| 1 | `0x0E7729` | `INVENT PAL  ` |
| 2 | `0x0C89A9` | `Legends_Disk1:Comp.Pak` |
| 2 | `0x0C89C0` | `Legends_Disk1:Comp.Pal` |
| 2 | `0x0C89D7` | `Legends_Disk1:Fail.Pak` |
| 2 | `0x0C89EE` | `Legends_Disk1:Fail.Pal` |
| 2 | `0x0C8A06` | ` ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:.,!-?<>()'abcdefgh/ijklmnopqrstuvw+` |
| 2 | `0x0CB8DA` | `cd.device` |
| 2 | `0x0CB8E4` | `Legends 1200/CD32 Version 0.99` |
| 2 | `0x0CB903` | `intuition.library` |
| 2 | `0x0CB915` | `graphics.library` |
| 2 | `0x0CB926` | `trackdisk.device` |
| 2 | `0x0CB937` | `dos.library` |
| 2 | `0x0CB943` | `arp.library` |
| 2 | `0x0CB94F` | `ciaa.resource` |
| 2 | `0x0CB95D` | `ciab.resource` |
| 2 | `0x0CB96B` | `Legends_Disk6:` |
| 2 | `0x0CB9EB` | `DiskDirectory` |
| 2 | `0x0CE460` | `QWERTYUIOP[]` |
| 2 | `0x0CE46D` | `123ASDFGHJKL;'` |
| 2 | `0x0CF558` | `NuLEVEL2/SPRITESx.PAK` |
| 2 | `0x0E3A98` | `MAIN PAL    ` |
| 2 | `0x0E3AA5` | `NIGHT PAL   ` |
| 2 | `0x0E3AB2` | `MINECART PAL` |
| 2 | `0x0E3ABF` | `UNDERWAT PAL` |
| 2 | `0x0E3ACC` | `CAS KEEP PAL` |
| 2 | `0x0E3AD9` | `INSIDE H PAL` |
| 2 | `0x0E3AE6` | `MONESTRY PAL` |
| 2 | `0x0E3AF3` | `WATRMONY PAL` |
| 2 | `0x0E3B00` | `DUNGEON PAL ` |
| 2 | `0x0E3B0D` | `INTERIOR PAL` |
| 2 | `0x0E3B1A` | `EMPTY PAL   ` |
| 2 | `0x0E3B5B` | `INVENT PAL  ` |
| 3 | `0x0A8472` | `bullet.ss` |
| 3 | `0x0A8492` | `Protracker 3.10` |
| 3 | `0x0A97F8` | `RAYgun.ss` |
| 3 | `0x0AAB28` | `Bounce.SS` |
| 3 | `0x0ABD1C` | `Legends_Disk1:Comp.Pak` |
| 3 | `0x0ABD33` | `Legends_Disk1:Comp.Pal` |
| 3 | `0x0ABD4A` | `Legends_Disk1:Fail.Pak` |
| 3 | `0x0ABD61` | `Legends_Disk1:Fail.Pal` |
| 3 | `0x0ABD78` | ` ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:.,!-?<>()'abcdefgh/ijklmnopqrstuvw+` |
| 3 | `0x0AEC4C` | `cd.device` |
| 3 | `0x0AEC56` | `Legends 1200/CD32 Version 0.99` |
| 3 | `0x0AEC75` | `intuition.library` |
| 3 | `0x0AEC87` | `graphics.library` |
| 3 | `0x0AEC98` | `trackdisk.device` |
| 3 | `0x0AECA9` | `dos.library` |
| 3 | `0x0AECB5` | `arp.library` |
| 3 | `0x0AECC1` | `ciaa.resource` |
| 3 | `0x0AECCF` | `ciab.resource` |
| 3 | `0x0AECDD` | `Legends_Disk2:` |
| 3 | `0x0AED5D` | `DiskDirectory` |
| 3 | `0x0B1384` | `QWERTYUIOP[]` |
| 3 | `0x0B1391` | `123ASDFGHJKL;'` |
| 3 | `0x0B2466` | `NuLEVEL3/SPRITESx.PAK` |
| 3 | `0x0C203A` | `MAIN PAL    ` |
| 3 | `0x0C2047` | `PYRAMID PAL ` |
| 3 | `0x0C2054` | `MUMMY W PAL ` |
| 3 | `0x0C2061` | `MUMMY R PAL ` |
| 3 | `0x0C206E` | `MUMMY Y PAL ` |
| 3 | `0x0C207B` | `MUMMY P PAL ` |
| 3 | `0x0C2088` | `INVADERS PAL` |
| 3 | `0x0C2095` | `SHOP PAL    ` |
| 3 | `0x0C20A2` | `EMPTY PAL   ` |
| 4 | `0x0A13B6` | `Bounce.SS` |
| 4 | `0x0A13D6` | `Protracker 3.10` |
| 4 | `0x0A1C1A` | `COPTER.SS` |
| 4 | `0x0A27AC` | `widdle.ss` |
| 4 | `0x0A4258` | `Legends_Disk1:Comp.Pak` |
| 4 | `0x0A426F` | `Legends_Disk1:Comp.Pal` |
| 4 | `0x0A4286` | `Legends_Disk1:Fail.Pak` |
| 4 | `0x0A429D` | `Legends_Disk1:Fail.Pal` |
| 4 | `0x0A42B4` | ` ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:.,!-?<>()'abcdefgh/ijklmnopqrstuvw+` |
| 4 | `0x0A71A8` | `cd.device` |
| 4 | `0x0A71B2` | `Legends 1200/CD32 Version 0.99` |
| 4 | `0x0A71D1` | `intuition.library` |
| 4 | `0x0A71E3` | `graphics.library` |
| 4 | `0x0A71F4` | `trackdisk.device` |
| 4 | `0x0A7205` | `dos.library` |
| 4 | `0x0A7211` | `arp.library` |
| 4 | `0x0A721D` | `ciaa.resource` |
| 4 | `0x0A722B` | `ciab.resource` |
| 4 | `0x0A7239` | `Legends_Disk3:` |
| 4 | `0x0A72B9` | `DiskDirectory` |
| 4 | `0x0A9AA0` | `QWERTYUIOP[]` |
| 4 | `0x0A9AAD` | `123ASDFGHJKL;'` |
| 4 | `0x0AAA9E` | `NuLEVEL4/SPRITESx.PAK` |
| 4 | `0x0ADE6A` | `>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]` |
| 4 | `0x0BBBCE` | `MAIN PAL    ` |
| 4 | `0x0BBBDB` | `INSIDE PAL  ` |
| 4 | `0x0BBBE8` | `SLEDGE PAL  ` |
| 4 | `0x0BBBF5` | `INSIDE B PAL` |
| 4 | `0x0BBC02` | `INSIDE C PAL` |
| 4 | `0x0BBC0F` | `HUNCHBAK PAL` |
| 4 | `0x0BBC1C` | `BIKER PAL   ` |
| 4 | `0x0BBC29` | `ICE PAL     ` |
| 4 | `0x0BBC36` | `FIRE PAL    ` |
| 4 | `0x0BBC43` | `B AND W PAL ` |
| 4 | `0x0BBC50` | `HOME PAL    ` |
| 4 | `0x0BBC5D` | `EMPTY PAL   ` |
| 5 | `0x09F850` | `RAYgun.ss` |
| 5 | `0x09F870` | `Protracker 3.10` |
| 5 | `0x0A0B80` | `alidead.ss` |
| 5 | `0x0A388E` | `Legends_Disk1:Comp.Pak` |
| 5 | `0x0A38A5` | `Legends_Disk1:Comp.Pal` |
| 5 | `0x0A38BC` | `Legends_Disk1:Fail.Pak` |
| 5 | `0x0A38D3` | `Legends_Disk1:Fail.Pal` |
| 5 | `0x0A38EA` | ` ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:.,!-?<>()'abcdefgh/ijklmnopqrstuvw+` |
| 5 | `0x0A67BA` | `cd.device` |
| 5 | `0x0A67C4` | `Legends 1200/CD32 Version 0.99` |
| 5 | `0x0A67E3` | `intuition.library` |
| 5 | `0x0A67F5` | `graphics.library` |
| 5 | `0x0A6806` | `trackdisk.device` |
| 5 | `0x0A6817` | `dos.library` |
| 5 | `0x0A6823` | `arp.library` |
| 5 | `0x0A682F` | `ciaa.resource` |
| 5 | `0x0A683D` | `ciab.resource` |
| 5 | `0x0A684B` | `Legends_Disk6:` |
| 5 | `0x0A68CB` | `DiskDirectory` |
| 5 | `0x0A8CA0` | `QWERTYUIOP[]` |
| 5 | `0x0A8CAD` | `123ASDFGHJKL;'` |
| 5 | `0x0A9D78` | `NuLEVEL5/SPRITESx.PAK` |
| 5 | `0x0B6EE8` | `LANDING PAL ` |
| 5 | `0x0B6EF5` | `GENERAL PAL ` |
| 5 | `0x0B6F02` | `ENGINE PAL  ` |
| 5 | `0x0B6F0F` | `ROOMS PAL   ` |
| 5 | `0x0B6F1C` | `BAR GYM PAL ` |
| 5 | `0x0B6F29` | `GUARDIAN PAL` |
| 5 | `0x0B6F36` | `SEWERS PAL  ` |
| 5 | `0x0B6F43` | `MEDICAL PAL ` |
| 5 | `0x0B6F50` | `SLEEPING PAL` |
| 5 | `0x0B6F5D` | `ALT GEN PAL ` |
| 5 | `0x0B6F6A` | `BADDIE PAL  ` |
| 5 | `0x0B6F77` | `EMPTY PAL   ` |
| 5 | `0x0B6FAB` | `INVENT PAL  ` |
