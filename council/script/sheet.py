"""Draw the brief's test lines with each member's program."""

import importlib.util
import re
import sys
from pathlib import Path

LINES = """or marko we parta.
ir wi ranko palma ye.
ar al parne il karyo sanya.
or rati ux nali palo we parta. or kawontaspi ux ho pila.
kanka kenka kinka konka kunka
parnunkaryunnarpa rakwinmarka talontaya
pala para mana nama masa maxa sasa saxa
or ha. ak ur ha! os xo?
or wo Zhuangzi. or wo Boudica, or wo Quito.""".splitlines()
HERE = Path(__file__).parent


def load(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem.replace("-", "_"), path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def place(svg: str, x: float, y: float, height: float) -> tuple[str, float]:
    box = [float(n) for n in re.search(r'viewBox="([^"]+)"', svg)[1].split()]
    width = box[2] * height / box[3]
    head = re.match(r"\s*(?:<\?xml[^>]*>)?\s*<svg[^>]*>", svg)
    inner = svg[head.end() : svg.rindex("</svg>")]
    return (
        f'<svg x="{x}" y="{y}" width="{width}" height="{height}" '
        f'viewBox="{" ".join(map(str, box))}">{inner}</svg>',
        width,
    )


def main(program: str, out: str, big: float = 84, small: float = 34) -> None:
    draw = load(HERE / program).draw
    y, body, widest = 20.0, "", 0.0
    for size in (big, small):
        for line in LINES:
            part, width = place(draw(line), 20, y, size)
            body += part
            widest = max(widest, width)
            y += size * 1.15
        y += 30
    Path(out).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{widest + 40:.0f}" '
        f'height="{y:.0f}"><rect width="100%" height="100%" fill="#fff"/>'
        f"{body}</svg>"
    )


if __name__ == "__main__":
    main(*sys.argv[1:3])
