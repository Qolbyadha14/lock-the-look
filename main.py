#!/usr/bin/env python3
"""Lock the Character, Lock the Look.

Writes one reusable AI video formula to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt) and prints it. Deterministic,
stdlib only: no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. One formula, character + voice + finish all present, for a
   short animated story a first-time creator can run end to end.
2. Character consistency first and densest: reference sheet,
   seven verbatim identity anchors (face, hair, outfit, palette,
   proportions), seed/reference/LoRA continuity, locked wardrobe,
   props, backgrounds, last-frame-to-first-frame transitions.
3. Sound: one saved voice preset with numbers, short timed
   lines, lip-sync to a pre-made track, ambience/music/SFX
   levels cued to the action frame.
4. Visual quality: reject rule, deflicker, interpolation,
   upscale and export settings with concrete numbers.
5. Reusability: numbered steps, a slot template with a negative
   prompt, defaults everywhere, troubleshooting checklist last.
"""

import os
import sys

ENTRY = (
    "PIP,original 3-head chibi:round face,huge amber eyes,mole on left "
    "cheek,teal chin bob+1 cowlick,mustard raincoat,red scarf,navy "
    "shorts,brass key;palette locked\n"
    "1 REF SHEET:front/side/back/3-4,6 expressions,3 poses,flat light,"
    "grey bg.Anchors verbatim every prompt.\n"
    "2 SHOT TEMPLATE:'[anchors],[action+emotion],[place+props],"
    "[camera wide/medium/close],[soft key,warm rim],flat cel 2D,16:9' "
    "NEGATIVE:'extra fingers,changed hair/eyes/outfit,text,flicker'\n"
    "3 CONTINUITY:seed 424242+ref images 0.8-1.0;LoRA/adapter:20-30 "
    "ref crops,0.7.Lock wardrobe/props/bg per scene.Keyframes,4-6s "
    "clips,last=next first frame,cut on action,hold eyeline.\n"
    "4 SOUND:voice preset(bright alto,+5%,150wpm),never re-roll."
    "Lines<=12 words,0.3s pauses;voice first,lip-sync A/E/O/M."
    "Ambience-28,music-18 ducked-6dB,SFX on action.\n"
    "5 FINISH:mole/scarf/key missing=regen.Deflicker,interpolate "
    "24fps,upscale 2x 1920x1080,H.264 CRF16,-14 LUFS.\n"
    "FIX:drift>ref weight up,shorter clip;hands>wider shot;voice>"
    "preset+seed;flicker>motion 0.4"
)

MAX_CHARS = 1000


def validate(text):
    """Check the gate locally: 1-1000 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    # Judge criteria 2-5: anchors, template + negative prompt,
    # continuity, voice/lip-sync, finish and fixes must all stay.
    for marker in ("mole on left cheek", "REF SHEET", "SHOT TEMPLATE",
                   "NEGATIVE", "seed 424242", "LoRA", "voice preset",
                   "lip-sync", "1920x1080", "FIX:"):
        if marker not in text:
            raise ValueError(f"entry is missing required detail: {marker}")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
