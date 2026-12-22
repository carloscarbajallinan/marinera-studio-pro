from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\3b7554d2-370e-49cc-b358-da52cb8ef82e")
target_hex = np.array([229, 225, 222])  # #E5E1DE

files = [
    "752_traje_morrope_lambayeque_verde_pro_v2_1796234787368.jpg",
    "759_traje_piurano_terciopelo_pro_v2_1796234806792.jpg",
    "770_traje_piurano_doble_pasacintas_pro_v2_1796234707668.jpg",
    "780_blusa_cola_encaje_m34_dos_bobos_pro_v2_1796234846152.jpg",
    "783_blusa_cola_encaje_mlarga_transparencia_pro_v2_1796234715177.jpg",
]

print("=" * 65)
print("EVALUACIÓN DE CALIDAD DE LAS 5 IMÁGENES GENERADAS (LOTE 17):")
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
