from PIL import Image
from pathlib import Path

for p in sorted(Path("inputs/lote_6").glob("*.JPG")):
    im = Image.open(p)
    print(f"{p.name:45s} | {im.size} | {im.format} | {p.stat().st_size/1024:.1f} KB")
