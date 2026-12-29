"""Make the pages for the reading test: random legal words, four hands.

Run from the repository root with an empty folder for the pages:
uv run --with svgelements --with numpy --with scipy python \
    experiments/script/pages.py /some/empty/folder 2

The number is the round. It picks the words and says where the key goes.
"""

import json
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter1d
from svgelements import Move
from svgelements import Path as Curve

from conlang.script import trace
from conlang.words import CODAS, MEDIALS, ONSETS, PRONOUNS, VOWELS

HERE = Path(__file__).parent
FONTS = HERE.parents[1] / "assets" / "font"
PAGES = {
    "print-20": ("normal", 20),
    "slanted-20": ("italic", 20),
    "print-16": ("normal", 16),
    "hurried": ("", 0),
}


def words(pick: random.Random) -> list[str]:
    def vowel() -> str:
        return pick.choices(VOWELS, (3, 2, 2, 2, 2))[0]

    def root() -> str:
        return pick.choice(ONSETS) + vowel() + pick.choice(MEDIALS) + vowel()

    made = [root() for _ in range(14)]
    made += [f"{root()}n{root()}" for _ in range(4)]
    made += [vowel() + pick.choice(CODAS) for _ in range(3)]
    made += [pick.choice(PRONOUNS) + vowel() for _ in range(3)]
    pick.shuffle(made)

    return made


def hurried(word: str, rng: np.random.Generator) -> tuple[str, float]:
    """The word as a fast pen might leave it: corners cut, lines unsteady."""
    traced, width = trace(word)
    strokes: list[list[tuple[float, float]]] = []
    for _, path in traced:
        for sub in Curve(path).as_subpaths():
            points = [
                (at.x, at.y)
                for part in Curve(sub)
                if not isinstance(part, Move)
                for at in (part.point(k / 12) for k in range(13))
            ]
            if not points:
                continue
            joined = next(
                (
                    s
                    for s in strokes
                    if np.hypot(*np.subtract(s[-1], points[0])) < 0.5
                ),
                None,
            )
            if joined:
                joined += points
            else:
                strokes.append(points)

    out = []
    for stroke in strokes:
        line = np.array(stroke)
        steps = np.r_[0, np.cumsum(np.hypot(*np.diff(line, axis=0).T))]
        even = np.arange(0, max(steps[-1], 1), 1.5)
        line = np.c_[
            np.interp(even, steps, line[:, 0]),
            np.interp(even, steps, line[:, 1]),
        ]
        line = gaussian_filter1d(line, 2.6, axis=0, mode="nearest")
        wander = gaussian_filter1d(
            rng.normal(size=line.shape), 14, axis=0, mode="nearest"
        )
        line += wander * 14
        line[:, 0] -= line[:, 1] * 0.2
        out.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in line))

    return "".join(out), width


def page(name: str, rows: list[list[str]], rng: np.random.Generator) -> str:
    style, size = PAGES[name]
    body = ""
    for i, row in enumerate(rows, 1):
        if size:
            shown = f'<span class="n">{" ".join(row)}</span>'
        else:
            shown = ""
            for word in row:
                path, width = hurried(word, rng)
                shown += (
                    f'<svg width="{(width + 24) * 0.42:.0f}" height="70" '
                    f'viewBox="-12 -83 {width + 24:.0f} 166"><path d="{path}" '
                    'fill="none" stroke="#111" stroke-width="7" '
                    'stroke-linecap="round" stroke-linejoin="round"/></svg>'
                )
        body += f"<p><b>{i}</b>{shown}</p>"

    return (
        '<!doctype html><meta charset="utf-8"><style>@font-face{'
        f'font-family:N;src:url("{FONTS}/Nulsa-Regular.woff2")}}@font-face{{'
        "font-family:N;font-style:italic;"
        f'src:url("{FONTS}/Nulsa-Italic.woff2")}}'
        "body{margin:16px;width:560px;background:#fff;color:#111}"
        "p{margin:0 0 18px;display:flex;align-items:center;gap:16px}"
        "b{font:12px sans-serif;color:#999;width:16px}"
        f".n{{font:{style or 'normal'} {size}px/1.4 N;word-spacing:.5em}}"
        f"</style>{body}"
    )


def main(out: Path, turn: int) -> None:
    pick = random.Random(2025 + turn)
    rng = np.random.default_rng(2025 + turn)
    key = {}
    for name in PAGES:
        chosen = words(pick)
        rows = [chosen[i : i + 4] for i in range(0, len(chosen), 4)]
        key[name] = rows
        html = out / f"{name}.html"
        html.write_text(page(name, rows, rng))
        subprocess.run(
            [
                "chromium",
                "--headless",
                "--allow-file-access-from-files",
                "--force-device-scale-factor=3",
                "--window-size=600,460"
                if name != "hurried"
                else "--window-size=600,560",
                f"--screenshot={out / name}.png",
                f"file://{html}",
            ],
            check=True,
            capture_output=True,
        )
        html.unlink()
    (HERE / f"round-{turn}" / "key.json").write_text(
        json.dumps(key, indent=1) + "\n"
    )


if __name__ == "__main__":
    main(Path(sys.argv[1]), int(sys.argv[2]))
