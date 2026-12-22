from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\41781b41-8e07-4b02-b413-fa8804909e91")
target_hex = np.array([229, 225, 222])  # #E5E1DE

files = [
    "519_falda_prof_tableada_shantung_pro_v2_1795642569873.jpg",
    "522_falda_prof_tableada_tafeta_licrada_pro_v2_1795642580659.jpg",
    "536_traje_bruselas_m34_azul_electrico_dorado_pro_v2_1795642570950.jpg",
    "547_traje_bruselas_m34_azul_marino_beach_pro_v2_1795642563629.jpg",
    "553_traje_bruselas_m34_blanco_pro_v2_1795642568366.jpg",
]

print("=" * 65)
print("EVALUACIÓN DE CALIDAD DE LAS 5 IMÁGENES GENERADAS (LOTE 10):")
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
