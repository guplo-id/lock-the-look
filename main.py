"""One reusable AI video formula: same character, same voice, every shot."""

import os

ENTRY = (
    "LOCK THE CHARACTER, LOCK THE LOOK. 1) Reference sheet first: front, "
    "side, back, 6 expressions, outfit, palette hex codes, proportions; "
    "write identity anchors (face shape, hair, outfit, 3 signature colours) "
    "and paste them verbatim into every prompt. 2) Shot template: "
    "[anchors] + [action] + [camera: wide/medium/close, movement] + "
    "[lighting] + [style tag] + negative: 'different face, outfit change, "
    "extra fingers, text, watermark'. 3) Continuity: same seed, reference "
    "image or LoRA/adapter on every shot; same wardrobe and props; end each "
    "clip on the pose the next clip starts from. 4) Voice: one voice profile "
    "(age, pitch, accent, pace), generate all dialogue in one session, "
    "lip-sync after picture lock. 5) Finish: one colour grade, loudness "
    "-14 LUFS, captions burned from the script, export 1080x1920."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
