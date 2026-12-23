"""Length of the same twelve messages in English and Nulsa.

Usage: uv run --with tiktoken python experiments/compression.py
"""

import re
import subprocess
from pathlib import Path

import tiktoken

from conlang.words import VOWELS

HERE = Path(__file__).parent / "relay"
ENGLISH_VOWEL = re.compile(r"[aeiouæɑɒɔəɚɛɜɪʊʌɐᵻ][ːɪʊə]?")  # noqa: RUF001
PAIRS = (
    ("A", "messages.md", "v1/msg-sonnet.txt"),
    ("B", "b/messages.md", "b/msg-sonnet.txt"),
)


def numbered(path: Path) -> list[str]:
    return re.findall(r"^\d+\. (.+)$", path.read_text(), re.M)


def english_syllables(text: str) -> int:
    spoken = subprocess.run(
        ["espeak-ng", "-q", "--ipa", "-v", "en-us", text],
        capture_output=True,
        text=True,
        check=True,
    ).stdout

    return len(ENGLISH_VOWEL.findall(re.sub(r"[ˈˌ]", "", spoken)))


def main() -> None:
    encoder = tiktoken.get_encoding("o200k_base")
    print("| Set | Language | Words | Syllables | Letters | Tokens |")
    print("| --- | --- | --- | --- | --- | --- |")
    for name, english, nulsa in PAIRS:
        for label, path in (("English", english), ("Nulsa", nulsa)):
            lines = numbered(HERE / path)
            if len(lines) != 12:
                raise ValueError(f"{path}: expected 12 messages")
            text = " ".join(lines)
            syllables = (
                sum(english_syllables(x) for x in lines)
                if label == "English"
                else sum(c in VOWELS for c in text.lower())
            )
            letters = sum(c.isalpha() for c in text)
            tokens = len(encoder.encode(text))
            print(
                f"| {name} | {label} | {len(text.split())} | {syllables}"
                f" | {letters} | {tokens} |"
            )


if __name__ == "__main__":
    main()
