"""Build the committed PNG from the original artwork using Pillow."""

from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "entry.png"
LIMIT = 1024 * 1024

with Image.open(ROOT / "art-source.png") as source:
    art = source.convert("RGB")
    side = min(art.size)
    left = (art.width - side) // 2
    top = (art.height - side) // 2
    art = art.crop((left, top, left + side, top + side))
    art = art.resize((1024, 1024), Image.Resampling.LANCZOS)
    art.save(OUTPUT, format="PNG", optimize=True, compress_level=9)
    if OUTPUT.stat().st_size > 700_000:
        # Preserve full color when it meets the gate; use a rich palette otherwise.
        if OUTPUT.stat().st_size > LIMIT:
            art.quantize(colors=256, method=Image.Quantize.MEDIANCUT).save(
                OUTPUT, format="PNG", optimize=True, compress_level=9
            )
    if OUTPUT.stat().st_size > LIMIT:
        art = art.resize((896, 896), Image.Resampling.LANCZOS)
        art.save(OUTPUT, format="PNG", optimize=True, compress_level=9)
        if OUTPUT.stat().st_size > LIMIT:
            art.quantize(colors=256).save(
                OUTPUT, format="PNG", optimize=True, compress_level=9
            )

with Image.open(OUTPUT) as result:
    result.verify()
with Image.open(OUTPUT) as result:
    assert result.format == "PNG"
    assert max(result.size) <= 1024
    assert OUTPUT.stat().st_size <= LIMIT
    print(f"entry.png: {result.width}x{result.height}, {OUTPUT.stat().st_size} bytes")
