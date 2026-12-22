from pathlib import Path
from PIL import Image

src_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")

files_to_check = [
    "3.2 Manto de leche.jpg",
    "4.1 Tocado Látex con Pedrería.jpg",
    "4.2 collar.jpg",
    "4.3 collar.jpg",
    "4.4 collar.jpg",
    "5.1 MANTO DE LECHE.jpg",
    "5.1 Tocado latex con pedreria.jpg",
    "5.2 Tocado latex con pedreria.jpg"
]

for fname in files_to_check:
    p = src_dir / fname
    if not p.exists():
        # search ascii match
        for f in src_dir.iterdir():
            if fname.lower().replace("á", "a") in f.name.lower().replace("á", "a"):
                p = f
                break
    if p.exists():
        im = Image.open(p)
        print(f"[FOUND] {p.name}: {im.size} | Mode: {im.mode} | {p.stat().st_size/1024:.1f} KB")
    else:
        print(f"[NOT FOUND] {fname}")
