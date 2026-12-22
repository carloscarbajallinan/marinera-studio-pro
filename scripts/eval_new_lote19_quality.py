from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\a0299fad-56ea-4cad-8f4a-f078bee893e7")
target_hex = np.array([229, 225, 222])  # #E5E1DE

files = [
    "813_falda_shantung_color_entero_2_pro_v2_1796407662394.jpg",
    "822_falda_shantung_dos_colores_2_pro_v2_jpg_1796407657565.jpg",
    "830_falda_tafeta_licrada_color_entero_1_pro_v2_jpg_1796407677123.jpg",
    "839_falda_tafeta_licrada_color_entero_2_pro_v2_1796407661926.jpg",
    "856_falda_tafeta_licrada_dos_colores_2_pro_v2_jpg_1796407659493.jpg",
]

print("=" * 65)
print("EVALUACIÓN DETERMINÍSTICA DE CALIDAD (LOTE 19):")
print("=" * 65)

for name in files:
    p = base / name
    im = Image.open(p).convert("RGB")
    arr = np.array(im)
    h, w, _ = arr.shape
    tl = arr[0:20, 0:20].mean(axis=(0, 1))
    tr = arr[0:20, w - 20:w].mean(axis=(0, 1))
    bl = arr[h - 20:h, 0:20].mean(axis=(0, 1))
    br = arr[h - 20:h, w - 20:w].mean(axis=(0, 1))
    d_tl = np.linalg.norm(tl - target_hex)
    d_tr = np.linalg.norm(tr - target_hex)
    d_bl = np.linalg.norm(bl - target_hex)
    d_br = np.linalg.norm(br - target_hex)
    avg_d = (d_tl + d_tr + d_bl + d_br) / 4.0
    print(f"File: '{name}' ({w}x{h}, {p.stat().st_size / 1024:.1f} KB)")
    print(f"  TL: {tl.astype(int)} (dist: {d_tl:.1f}) | TR: {tr.astype(int)} (dist: {d_tr:.1f})")
    print(f"  BL: {bl.astype(int)} (dist: {d_bl:.1f}) | BR: {br.astype(int)} (dist: {d_br:.1f})")
    print(f"  Avg distance to #E5E1DE: {avg_d:.2f}")
    print("-" * 50)
