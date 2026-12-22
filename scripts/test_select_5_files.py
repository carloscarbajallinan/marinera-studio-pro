from pathlib import Path
from PIL import Image

src_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
all_files = list(src_dir.iterdir())

def find_file(prefix, kw):
    for f in all_files:
        if f.name.startswith(prefix) and kw.lower() in f.name.lower():
            return f
    return None

targets = [
    ("3.1", "faja"),
    ("3.1", "leche"),
    ("3.1", "tocado"),
    ("4.1", "collar"),
    ("4.1", "pava")
]

selected_files = []
for pfx, kw in targets:
    f = find_file(pfx, kw)
    if f:
        im = Image.open(f)
        print(f"[FOUND] {f.name} -> Size: {im.size}, Mode: {im.mode}, Weight: {f.stat().st_size/1024:.1f} KB")
        selected_files.append(f)
    else:
        print(f"[NOT FOUND] {pfx} / {kw}")

print(f"\nTotal seleccionados: {len(selected_files)} de 5")
