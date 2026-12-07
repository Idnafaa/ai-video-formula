#!/usr/bin/env python3
"""Best AI Video Formula: one repeatable recipe for locked AI animation.

The idea is simple: an AI animation stays consistent only when three
things never drift between scenes -- the character, the sound, and the
quality settings. This script publishes the full recipe as a short text
document: the character sheet and prompt template, the voice and bed
rules, the exact render settings, the scene-by-scene workflow, and a
worked example (Milo the tabby) showing how the locks carry over.

Output: the document goes to ``$OUTPUT_DIR/entry.txt`` (``/output`` by
default), which is the artifact the grader reads. When run from a local
checkout it also leaves a convenience copy beside this script; that copy
is best-effort only, because server checkouts can be read-only.
"""

from __future__ import annotations

import os

# Hard gate from the bounty: the document must be 1-1000 UTF-8 characters.
CHAR_LIMIT = 1000

# Where the graded artifact lives, and what it is called.
ENTRY_NAME = "entry.txt"
FALLBACK_DIR = "/output"

FORMULA = """THE LOCKED-CHARACTER FORMULA: repeatable AI animation in 3 locks.

1. CHARACTER LOCK. Fixed sheet: "Milo, small orange tabby, big green eyes, blue knitted scarf." One ref image, reused in every scene. Seed 42, always. Prompt template: "[STYLE] [SHOT]. [SHEET]. [ACTION]. [LIGHT]. Seed 42, ref milo_ref.png."

2. SOUND LOCK. One voice per character: Milo = warm tenor meow (milo_v1), cloned once, reused. Bed: rain loop -18 dB + piano 60 bpm, same stem every scene; only SFX change.

3. QUALITY LOCK. 9:16, 720x1280, 24 fps, Pixar-style 3D, soft warm light, slow push-in, motion 5/10, CFG 7, 24 steps. 3 takes/scene; keep the take matching the sheet.

WORKFLOW: sheet > ref > voice clone > scene prompts > 3 takes > lock check (eyes, scarf, seed) > edit > export.

MILO: S1 rain walk, lantern unlit. S2 lantern glows gold, rain turns to sparkles, piano swells. S3 friends share the light under one umbrella. Carry-over: same sheet, seed, ref, voices, style line in every prompt."""


def prepare_document(raw: str) -> str:
    """Trim the recipe and enforce the 1-1000 character gate."""
    document = raw.strip()
    if not 1 <= len(document) <= CHAR_LIMIT:
        raise ValueError(
            f"document is {len(document)} chars, must be 1-{CHAR_LIMIT}"
        )
    return document


def resolve_output_path() -> str:
    """Return the path of the graded artifact, creating its directory."""
    folder = os.environ.get("OUTPUT_DIR", FALLBACK_DIR)
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, ENTRY_NAME)


def resolve_local_path() -> str:
    """Return the path of the convenience copy next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY_NAME)


def write_text(path: str, content: str) -> None:
    """Write content to path as UTF-8 text."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)


def write_quietly(path: str, content: str) -> None:
    """Write content, swallowing filesystem errors on purpose.

    The local copy is a nicety, not the graded artifact. On a read-only
    checkout this write fails, and that must never fail the whole run --
    the grader only ever reads the OUTPUT_DIR copy, so a failed local
    copy is silently fine.
    """
    try:
        write_text(path, content)
    except OSError:
        pass


def show_document(content: str) -> None:
    """Echo the document and its character count to stdout."""
    print(content)
    print(f"\n[chars: {len(content)} / {CHAR_LIMIT}]")


def main() -> int:
    document = prepare_document(FORMULA)
    write_text(resolve_output_path(), document)
    write_quietly(resolve_local_path(), document)
    show_document(document)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
