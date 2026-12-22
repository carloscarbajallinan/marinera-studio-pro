from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\48ac5f16-f7f6-47e0-ad27-d549fd3d3618")
target_hex = (229, 225, 222) # #E5E1DE

files = [
    "d72049af_falda_razo_coral_cinta_blanca_pro_v2_1794680420969.jpg",
    "34a63e97_falda_razo_lila_cinta_morada_pro_v2_1794680416469.jpg",
    "1841c6d0_falda_razo_morada_cinta_blanca_pro_v2_1794680411675.jpg",
    "781c5a14_falda_razo_rosada_cinta_blanca_pro_v2_1794680416342.jpg",
    "59c902a0_falda_razo_turquesa_cinta_blanca_pro_v2_1794680413230.jpg"
]

print("=" * 65)
print("EVALUACIÓN DE CALIDAD DE LAS 5 IMÁGENES GENERADAS (LOTE 6):")
print("=" * 65)

for name in files:
    p = base / name
    im = Image.open(p).convert("RGB")
    arr = np.array(im)
    h, w, _ = arr.shape
    tl = arr[0:20, 0:20].mean(axis=(0,1))
    tr = arr[0:20, w-20:w].mean(axis=(0,1))
    bl = arr[h-20:h, 0:20].mean(axis=(0,1))
    br = arr[h-20:h, w-20:w].mean(axis=(0,1))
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
