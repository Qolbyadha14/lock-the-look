# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![Rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/qolbyadha14/lock-the-look/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![Reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/qolbyadha14/lock-the-look/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

One reusable AI video formula that keeps an original animated
character (Pip, a 3-head chibi courier) recognisable in every
shot, with one locked voice, clean sound and a polished finish.
Written by a deterministic stdlib-only Python program (no
network, no random, no clock, no model call).

## Entry (v1, 993 of 1000 characters)

```text
PIP,original 3-head chibi:round face,huge amber eyes,mole on left cheek,teal chin bob+1 cowlick,mustard raincoat,red scarf,navy shorts,brass key;palette locked
1 REF SHEET:front/side/back/3-4,6 expressions,3 poses,flat light,grey bg.Anchors verbatim every prompt.
2 SHOT TEMPLATE:'[anchors],[action+emotion],[place+props],[camera wide/medium/close],[soft key,warm rim],flat cel 2D,16:9' NEGATIVE:'extra fingers,changed hair/eyes/outfit,text,flicker'
3 CONTINUITY:seed 424242+ref images 0.8-1.0;LoRA/adapter:20-30 ref crops,0.7.Lock wardrobe/props/bg per scene.Keyframes,4-6s clips,last=next first frame,cut on action,hold eyeline.
4 SOUND:voice preset(bright alto,+5%,150wpm),never re-roll.Lines<=12 words,0.3s pauses;voice first,lip-sync A/E/O/M.Ambience-28,music-18 ducked-6dB,SFX on action.
5 FINISH:mole/scarf/key missing=regen.Deflicker,interpolate 24fps,upscale 2x 1920x1080,H.264 CRF16,-14 LUFS.
FIX:drift>ref weight up,shorter clip;hands>wider shot;voice>preset+seed;flicker>motion 0.4
```

Identity anchors + reference sheet first, then a slot template
with negative prompt, seed/reference/LoRA continuity, a fixed
voice preset with lip-sync timing, and numbered finish/QC and
troubleshooting defaults — dense and checkable, no guessing.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `/output` (or `$MAKEFUN_OUTPUT_DIR`) and
prints the formula.

## Bounty

[Lock the Character, Lock the Look](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976) on [make.fun](https://make.fun).
