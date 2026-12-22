from pathlib import Path
from PIL import Image

src_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")

interesting = [
    "4.3 collar.jpg",
    "4.4 collar.jpg",
    "5.2 Tocado latex con pedreria.jpg",
    "2 rojo.jpg",
    "7.1 fucsia primaveral.jpg",
    "9.1 barnie primaveral.jpg",
    "4.1 en 2a3.jpg",
    "4.1 en 3a4.jpg",
    "IMG_1500.JPG",
    "IMG_1501.JPG",
    "EB0152EB-47F4-4C31-946A-54BB669675F1_4_5005_c.jpeg",
    "F7B1A869-3F5A-4A88-9403-316A7A2930FC_4_5005_c.jpeg"
]

for name in interesting:
    p = src_dir / name
    if p.exists():
        im = Image.open(p)
        print(f"{name:45s} -> size: {im.size[0]}x{im.size[1]} | format: {im.format} | mode: {im.mode}")
    else:
        print(f"{name:45s} -> NOT FOUND")
