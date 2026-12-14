"""Write the locked-character formula entry to /output/entry.txt.

The entry text is the deliverable, so it is kept verbatim and guarded by
checks before anything is written: exact length, the five numbered
sections in order, and no stray leading/trailing whitespace. The write
itself is atomic (temp file + rename) so a partial file can never be
mistaken for the finished entry.
"""

import argparse
import os
import tempfile
from pathlib import Path

EXPECTED_LENGTH = 995
REQUIRED_SECTIONS = ("1 SHEET:", "2 SHOT:", "3 LOCK:", "4 SOUND FIRST:", "5 FINISH:")
DEFAULT_OUTPUT = Path("/output/entry.txt")

ENTRY = """TIMO-LOCK (swap identity). 1 SHEET: Timo,9,round face,amber eyes,black bowl-cut,chipped tooth,teal hoodie #0E7C7B,mustard scarf,3.5-head body. Front/3-4/side/back,6 expressions,mouths,walk; no redesign. 2 SHOT: '[identity verbatim]+[action/emotion]+[CU/MS/WS,lens,move]+[place,time,light]+flat 2D storybook,clean line' NEG 'new face/hair/outfit,extra limbs,morph'. 3 LOCK: same model/seed 4217/aspect; sheet+hero ref .8 every shot; LoRA .7 (24 sheet crops) or adapter. Bible wardrobe/props/background hexes; match eyeline/screen direction; last frame=next first; log all. 4 SOUND FIRST: one clone/TTS preset: bright boy,150wpm,fixed pitch/accent; lines max 12 words/4s,pauses marked; lip-sync to waveform; room tone,music -18dB ducked,SFX on visible action. 5 FINISH: 4 takes,keep on-model; QC 200% face/hands/clothes; upscale 2x,interpolate 24fps,deflicker,denoise,inpaint artifacts; export 1920x1080 H.264,-14 LUFS. FIX drift:ref up/motion down; flicker:shorter shot; sync off:shorten/re-time."""

def validate_entry(text: str) -> None:
    """Fail loudly if the entry text has drifted from the locked version."""
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(f"entry must be {EXPECTED_LENGTH} chars, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    positions = []
    for section in REQUIRED_SECTIONS:
        index = text.find(section)
        if index == -1:
            raise ValueError(f"entry is missing section {section!r}")
        positions.append(index)
    if positions != sorted(positions):
        raise ValueError("entry sections are out of order")


def write_entry(out: Path, text: str = ENTRY) -> Path:
    """Validate, then write atomically so readers never see a partial file."""
    validate_entry(text)
    out.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=out.parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.replace(tmp_name, out)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise
    # Read back and confirm the bytes on disk are exactly the locked entry.
    written = out.read_text(encoding="utf-8")
    if written != text:
        raise IOError(f"verification failed: {out} does not match the entry text")
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"where to write the entry (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args()
    out = write_entry(args.output)
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
