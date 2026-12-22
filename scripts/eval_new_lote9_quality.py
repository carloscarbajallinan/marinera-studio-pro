from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\df7f7c40-d83c-490e-abce-c0b72293117d")
target_hex = np.array([229, 225, 222])  # #E5E1DE

files = [
    "493_falda_prof_bobo_blonda_pro_v2_1795380071252.jpg",
    "495_falda_prof_bobo_transparencia_3d_pro_v2_1795380101381.jpg",
    "498_falda_prof_bobo_recogido_pro_v2_exactscale_1795380099586.jpg",
    "504_falda_prof_superior_trenzado_pro_v2_1795380079741.jpg",
    "513_falda_prof_tableada_piel_angel_pro_v2_1795380074251.jpg",
]

print("=" * 65)
print("EVALUACIÓN DE CALIDAD DE LAS 5 IMÁGENES GENERADAS (LOTE 9):")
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
