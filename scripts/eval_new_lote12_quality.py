from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\cb1e2d76-10a5-4d2d-a0f5-16093f1f5a11")
target_hex = np.array([229, 225, 222])  # #E5E1DE

files = [
    "581_traje_bruselas_mlarga_cuellocerrado_rojo_dorado_pro_v2_flat_1795802659190.jpg",
    "586_traje_bruselas_mlarga_fucsia_dorado_pro_v2_1795802643966.jpg",
    "591_traje_bruselas_mlarga_fucsia_encaje_pro_v2_1795802657759.jpg",
    "596_traje_bruselas_mlarga_morado_encaje_pro_v2_1795802657914.jpg",
    "601_traje_bruselas_mlarga_rosado_encaje_pro_v2_1795802714015.jpg",
]

print("=" * 65)
print("EVALUACIÓN DE CALIDAD DE LAS 5 IMÁGENES GENERADAS (LOTE 12):")
print("=" * 65)

for name in files:
    p = base / name
    im = Image.open(p).convert("RGB")
    arr = np.array(im)
    h, w, _ = arr.shape
    tl = arr[0:20, 0:20].mean(axis=(0, 1))
    tr = arr[0:20, w-20:w].mean(axis=(0, 1))
    bl = arr[h-20:h, 0:20].mean(axis=(0, 1))
    br = arr[h-20:h, w-20:w].mean(axis=(0, 1))
    d_tl = np.linalg.norm(tl - target_hex)
    d_tr = np.linalg.norm(tr - target_hex)
    d_bl = np.linalg.norm(bl - target_hex)
    d_br = np.linalg.norm(br - target_hex)
    avg_d = (d_tl + d_tr + d_bl + d_br) / 4.0
    print(f"File: '{name}' ({w}x{h}, {p.stat().st_size/1024:.1f} KB)")
    print(f"  TL: {tl.astype(int)} (dist: {d_tl:.1f}) | TR: {tr.astype(int)} (dist: {d_tr:.1f})")
    print(f"  BL: {bl.astype(int)} (dist: {d_bl:.1f}) | BR: {br.astype(int)} (dist: {d_br:.1f})")
    print(f"  Avg distance to #E5E1DE: {avg_d:.2f}")
    print("-" * 50)
