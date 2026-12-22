from PIL import Image
from pathlib import Path

base = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")

faldas_files = [
    "d72049af  PRO.jpg",
    "d72049af PRO2.jpg",
    "34a63e97 PRO.jpg",
    "1841c6d0 PRO.jpg",
    "781c5a14 PRO.jpg",
    "781c5a14 PRO2.jpg",
    "59c902a0 PRO.jpg"
]

print("DETALLES DE IMÁGENES DE FALDAS:")
for name in faldas_files:
    p = base / name
    if p.exists():
        im = Image.open(p)
        sz_kb = p.stat().st_size / 1024
        print(f"File: '{name}' | Format: {im.format} | Size: {im.size} | Mode: {im.mode} | Weight: {sz_kb:.1f} KB")
    else:
        print(f"File: '{name}' | NOT FOUND")
