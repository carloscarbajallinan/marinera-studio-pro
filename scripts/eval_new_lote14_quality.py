from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\20797c52-3895-45f3-9d68-14b2b21cc3bc")
target_hex = np.array([229, 225, 222])  # #E5E1DE

files = [
    "628_traje_bordado_tafeta_m34_cola_bordada_pro_v2_fix1_1795997497661.jpg",
    "635_traje_bordado_tafeta_m34_flores_celeste_pro_v2_1795997430718.jpg",
    "643_traje_bordado_tafeta_m34_flores_rosadas_pro_v2_1795997458844.jpg",
    "649_traje_bordado_tafeta_mlarga_escote_fucsia_pro_v2_1795997455964.jpg",
    "655_traje_bordado_tafeta_mlarga_escote_monocromatico_pro_v2_1795997470411.jpg",
]

print("=" * 65)
print("EVALUACIÓN DE CALIDAD DE LAS 5 IMÁGENES GENERADAS (LOTE 14):")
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
