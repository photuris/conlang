"""Record the poem, one file per line. Needs espeak-ng and ffmpeg.

Usage: uv run python site/audio.py
"""

import re
import subprocess
import tempfile
from pathlib import Path

from conlang.speak import say

SITE = Path(__file__).parent
ROOM = "aecho=0.8:0.6:45|90:0.22|0.12,loudnorm=I=-18,apad=pad_dur=0.15"


def main() -> None:
    page = (SITE / "src" / "index.html").read_text()
    lines = re.findall(r'class="line">\{\{(.+?)\}\}', page)
    for voice in ("spoken", "sung"):
        for i, line in enumerate(lines, 1):
            target = SITE / "src" / "audio" / f"ranko-{voice}-{i}.mp3"
            with tempfile.NamedTemporaryFile(suffix=".wav") as raw:
                say(line, Path(raw.name), sung=voice == "sung")
                command = f"ffmpeg -loglevel error -y -i {raw.name}".split()
                sound = ["-af", ROOM, "-ac", "1", "-b:a", "56k"]
                subprocess.run([*command, *sound, str(target)], check=True)


if __name__ == "__main__":
    main()
