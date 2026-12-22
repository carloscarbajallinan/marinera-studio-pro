from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\b0f19fb9-1233-4757-ac4b-36920a69e9b8")
target_hex = np.array([229, 225, 222])  # #E5E1DE

files = [
    "814_falda_shantung_color_entero_3_pro_v2_1796925890297.jpg",
    "823_falda_shantung_dos_colores_3_pro_v2_fix_1796926062435.jpg",
    "864_kit_marinera_hilo_1_kit_adulta_pro_v2_1796925880296.jpg",
    "865_kit_marinera_lana_2_kit_nina_pro_v2_1796925873875.jpg",
    "866_kit_marinera_lana_1_kit_adulta_pro_v2_clean_1796925917176.jpg",
]

print("=" * 65)
print("EVALUACIÓN DETERMINÍSTICA DE CALIDAD (LOTE 20):")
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
