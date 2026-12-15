# mini-lock-character

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/irawananis3-pixel/mini-lock-character/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/irawananis3-pixel/mini-lock-character/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A reusable AI-video formula for the make.fun bounty "Lock the
Character, Lock the Look": freeze identity anchors from a reference
sheet, paste them verbatim into every shot template, hold seed /
reference / LoRA and wardrobe continuity, lock one voice with
lip-sync, then finish with deflicker, interpolation and upscale QC.

## Entry

```
LOCK THE LOOK
1 SHEET: original hero front/3-4/profile,6 expressions,3 poses,palette hex,proportions(4 heads). Freeze ANCHORS verbatim per shot:[name,age,face,eyes,hair,skin,outfit+colors,prop]. Change action/scene;no synonyms.
2 SHOT:"[ANCHORS],[action+emotion],[place/time],[wide/med/close+lens+move],[light],[style/palette],seed=N,ref=sheet" Neg:"new face/hair/outfit,extra fingers,morph,text,watermark,flicker"
3 CONTINUITY: same seed/ref/LoRA(.7-.9),wardrobe/prop/bg plate;1 variable/shot;start from last good frame;match eyeline,screen/light direction;cut on action,0.5s handles.
4 SOUND: lock 1 voice(pitch/pace/accent);TTS/record first,-16LUFS,timing=dialogue;lip-sync phonemes in close-up,blink/breathe in pauses;ambience-30dB,music-22dB ducked,SFX on hits.
5 QC: reject face/hand drift;deflicker,interpolate pans24>48fps,upscale2x last,grain3%;export1080x1920 H.264 CRF18 AAC192k.
FIX: drift>ref up/motion down;swap>anchors+neg;flicker>lock seed/light;lips>shorten/resync;bg>reuse plate.
```

## Run

```sh
python3 main.py
```

This writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`) as UTF-8 with no trailing newline.

## License

MIT
