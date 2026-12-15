import os
from pathlib import Path

ENTRY = """LOCK THE LOOK
1 SHEET: original hero front/3-4/profile,6 expressions,3 poses,palette hex,proportions(4 heads). Freeze ANCHORS verbatim per shot:[name,age,face,eyes,hair,skin,outfit+colors,prop]. Change action/scene;no synonyms.
2 SHOT:"[ANCHORS],[action+emotion],[place/time],[wide/med/close+lens+move],[light],[style/palette],seed=N,ref=sheet" Neg:"new face/hair/outfit,extra fingers,morph,text,watermark,flicker"
3 CONTINUITY: same seed/ref/LoRA(.7-.9),wardrobe/prop/bg plate;1 variable/shot;start from last good frame;match eyeline,screen/light direction;cut on action,0.5s handles.
4 SOUND: lock 1 voice(pitch/pace/accent);TTS/record first,-16LUFS,timing=dialogue;lip-sync phonemes in close-up,blink/breathe in pauses;ambience-30dB,music-22dB ducked,SFX on hits.
5 QC: reject face/hand drift;deflicker,interpolate pans24>48fps,upscale2x last,grain3%;export1080x1920 H.264 CRF18 AAC192k.
FIX: drift>ref up/motion down;swap>anchors+neg;flicker>lock seed/light;lips>shorten/resync;bg>reuse plate."""


def main() -> None:
    # The formula is judged as written: keep it byte-for-byte stable.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
