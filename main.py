#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes one repeatable formula document to /output/entry.txt (and entry.txt
next to this script when run locally). The gate requires 1-1000 UTF-8
characters, so the formula is dense: template, workflow, toolchain with
exact settings, and the three locks (character, sound, quality), applied
scene by scene to the Milo example story.
"""

import os

FORMULA = """THE LOCKED-CHARACTER FORMULA - repeatable AI animation in 3 locks.

1. CHARACTER LOCK. Character sheet (one paragraph, never changed): "Milo, small orange tabby, big green eyes, blue knitted scarf, round face, short tail." Reference image: generate once, reuse as image-to-video reference in every scene. Seed: fixed seed 42 on every generation; never randomize. Prompt template: "[STYLE] [SHOT]. [CHARACTER SHEET]. [ACTION]. [LIGHT]. Seed 42, ref milo_ref.png."

2. SOUND LOCK. One voice per character: Milo = warm tenor meow, voice ID milo_v1, cloned once, reused everywhere. Sound bed: soft rain loop at -18 dB + gentle piano 60 bpm. Same music stem in all scenes; only the SFX change.

3. QUALITY LOCK. 9:16, 720x1280, 24 fps, Pixar-style 3D, soft warm light, slow push-in 0.5x, motion strength 5/10, CFG 7, 24 steps. Render 3 takes per scene; keep the one that matches the sheet.

WORKFLOW: sheet -> ref image -> voice clone -> scene prompts (same template) -> 3 takes -> lock check (eyes, scarf, seed) -> edit -> export.

MILO EXAMPLE. S1: rain walk, lantern unlit, rain SFX. S2: lantern glows gold, rain turns to sparkles, piano swells. S3: friends under one umbrella, shared light, all voices kept. Carry-over: same sheet, seed 42, ref image, voice IDs and style line in every prompt."""

MAX_CHARS = 1000


def main():
    text = FORMULA.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1-1000"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
              "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / 1000]")


if __name__ == "__main__":
    main()
