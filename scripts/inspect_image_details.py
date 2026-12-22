from PIL import Image
from pathlib import Path

base = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
test_files = [
    "5.2 Tocado latex con pedreria.jpg",
    "3.1.jpg",
    "3.2.jpg",
    "4.1.jpg",
    "4.1 en 2a3.jpg",
    "4.1 en 3a4.jpg",
    "5.1.jpg",
    "6.1.jpg",
    "6.2.jpg",
    "6.jpg",
    "IMG_1500.JPG",
    "IMG_1501.JPG",
    "20240105_110757.jpg"
]

for name in test_files:
    p = base / name
    if p.exists():
        im = Image.open(p)
        print(f"{name:35s} | Format: {im.format:5s} | Size: {im.size} | Mode: {im.mode}")
    else:
        print(f"{name:35s} | NOT FOUND")
