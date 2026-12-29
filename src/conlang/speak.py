"""Turn a sentence into phonemes and let espeak-ng say it."""

import re
import subprocess
from collections.abc import Sequence
from pathlib import Path

from conlang.words import VOWELS, Word, read

# ponytail: an Italian espeak voice, a recorded human when one exists
VOICE = "it"
PHONEMES = {"x": "S", "y": "j", "r": "r", "h": "h"}


def stresses(words: Sequence[Word], *, sung: bool = False) -> list[int | None]:
    """The position of the stressed letter in each word of one sentence."""
    beats = [w.kind in ("word", "name") for w in words]
    if not any(beats):
        beats = [w.kind == "pronoun" and w.ending == "a" for w in words]
    if not any(beats):
        last = max(i for i, w in enumerate(words) if w.kind == "pronoun")
        beats[last] = True
    found: list[int | None] = []
    for word, beat in zip(words, beats, strict=True):
        vowels = [i for i, c in enumerate(word.text.lower()) if c in VOWELS]
        if beat and not vowels:
            raise ValueError(f"no vowel to stress in {word.text!r}")
        # ponytail: a name's own stress is unknown here, so guess its last
        # vowel. Take a supplied pronunciation if names start to matter.
        early = sung and word.kind == "word"
        found.append(vowels[-2 if early else -1] if beat else None)

    return found


def phonemes(words: list[Word], *, sung: bool = False) -> str:
    return " ".join(
        "".join(
            ("'" if i == stressed else "") + PHONEMES.get(c, c)
            for i, c in enumerate(word.text.lower())
        )
        for word, stressed in zip(
            words, stresses(words, sung=sung), strict=True
        )
    )


def say(text: str, target: Path, *, sung: bool = False) -> None:
    """Write the spoken text to a WAV file."""
    sentences = [read(s) for s in re.split(r"[.?!]\s*", text)]
    parts = [f"[[{phonemes(s, sung=sung)}]]" for s in sentences if s]
    subprocess.run(
        ["espeak-ng", "-v", VOICE, "-s", "125", "-w", str(target)],
        input=". ".join(parts),
        text=True,
        check=True,
    )
