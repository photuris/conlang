"""Draw the five hue words against English colour names, in OKLCH."""

from pathlib import Path

LIGHT, CHROMA = 0.72, 0.15
# English focal hues in OKLCH degrees, taken from the sRGB primaries.
RED, YELLOW, GREEN, BLUE, PURPLE = 29, 110, 142, 264, 305
WORDS = [
    ("para", "ember", RED, YELLOW),
    ("falya", "leaf", YELLOW, GREEN),
    ("talsa", "sea", GREEN, BLUE),
    ("nala", "dusk", BLUE, PURPLE),
    ("larma", "rose", PURPLE, RED + 360),
]
SEAMS = ["yellow", "green", "blue", "purple", "red"]
WIDTH, LEFT = 840, 20


def main() -> None:
    scale = WIDTH / 360
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 190" '
        'font-family="system-ui, sans-serif" font-size="15">',
        '<rect width="880" height="190" fill="#fff"/>',
    ]
    for step in range(360):
        hue = (RED + step) % 360
        x = LEFT + step * scale
        parts.append(
            f'<rect x="{x:.1f}" y="70" width="{scale + 0.6:.1f}" height="50"'
            f' fill="oklch({LIGHT} {CHROMA} {hue})"/>'
        )
    for (word, sense, start, end), seam in zip(WORDS, SEAMS, strict=True):
        middle = LEFT + ((start + end) / 2 - RED) * scale
        edge = LEFT + (end - RED) * scale
        parts.append(
            f'<text x="{middle:.0f}" y="38" text-anchor="middle" fill="#111"'
            f' font-weight="600">{word}</text>'
            f'<text x="{middle:.0f}" y="57" text-anchor="middle" fill="#555"'
            f' font-size="13">{sense}</text>'
        )
        parts.append(
            f'<path d="M{edge:.0f} 66V130" stroke="#111" stroke-width="2"/>'
            f'<text x="{min(edge, 855):.0f}" y="148" text-anchor="middle"'
            f' fill="#111">{seam}</text>'
        )
    parts.append(
        '<text x="440" y="178" text-anchor="middle" fill="#555"'
        ' font-size="13">Above: the five hue words. Below: the English'
        " colours, which fall on the seams.</text></svg>"
    )
    target = Path(__file__).parents[1] / "assets" / "colour-wheel.svg"
    target.write_text("\n".join(parts) + "\n")


if __name__ == "__main__":
    main()
