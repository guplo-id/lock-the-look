"""One reusable AI video formula: same character, same voice, every shot."""

import os

ENTRY = """LOCK THE CHARACTER, LOCK THE LOOK
1) REFERENCE: front/side/back sheet, 6 expressions, outfit. Anchors verbatim every prompt: face/eyes, hair, proportions (6 heads), outfit, palette hex, prop.
2) SHOT: [anchors]+[action/emotion]+[set]+[camera wide/medium/close, lens, move]+[lighting direction/colour]+[style]. Negative: different face/age, hair/outfit change, extra fingers, morphing, text, watermark.
3) CONTINUITY: same seed+reference/LoRA (0.7-0.9) each shot; lock wardrobe/props/set; storyboard; clip N end frame = N+1 start; match eyeline.
4) SOUND: one voice profile (age/pitch/accent/pace) or clone; all lines one session; time dialogue to beats, lip-sync after picture lock; ambience, music -12dB under voice, SFX; -14 LUFS.
5) QC: upscale 2x, interpolate 24/30fps, deflicker, inpaint hands/face, one LUT, script captions; export 1080x1920 H.264.
FIX: drift->raise ref strength, simplify action; outfit change->repeat anchors, less motion; flicker->lower CFG/motion; voice drift->reclone."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
