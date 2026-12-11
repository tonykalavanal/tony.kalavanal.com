"""Make the Homebase community QR code shown on the homepage.

It is the same code as the back of the business card: it opens Tony's
Homebase community directly, with the invite code EB4V shown in the middle.

Run after changing HOMEBASE_COMMUNITY_URL in pelicanconf.py:
    python scripts/make_qr.py
"""

from pathlib import Path
import sys

import segno

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from pelicanconf import HOMEBASE_COMMUNITY_URL  # noqa: E402

INK = "#3B2A22"
CODE = "EB4V"
OUT = ROOT / "content" / "images" / "homebase-qr.svg"


def build_svg():
    """The QR picture as SVG text (no file is written)."""
    # Error level H: the code still scans with the middle covered by the label.
    qr = segno.make(HOMEBASE_COMMUNITY_URL, error="h")
    border = 2
    size = qr.symbol_size(border=border)[0]
    rows = []
    for y, row in enumerate(qr.matrix_iter(border=border)):
        for x, dark in enumerate(row):
            if dark:
                rows.append(f"M{x} {y}h1v1h-1z")
    # Label in the middle: about 26% wide, well inside what level H can lose.
    lw, lh = round(size * 0.30), round(size * 0.14)
    lx, ly = (size - lw) / 2, (size - lh) / 2
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" '
        f'shape-rendering="crispEdges" role="img" aria-label="QR code to join Tony\'s Homebase community, invite code {CODE}">'
        f'<rect width="{size}" height="{size}" fill="#fff"/>'
        f'<path fill="{INK}" d="{"".join(rows)}"/>'
        f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="1.2" fill="#fff" stroke="{INK}" stroke-width="0.6" shape-rendering="geometricPrecision"/>'
        f'<text x="{size / 2}" y="{size / 2}" dominant-baseline="central" text-anchor="middle" '
        f'font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" font-weight="700" '
        f'font-size="{lh * 0.62:.2f}" fill="{INK}" shape-rendering="geometricPrecision">{CODE}</text>'
        "</svg>\n"
    )
    return svg


def main():
    OUT.write_text(build_svg(), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
