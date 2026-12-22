from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\68aa1c4b-7022-4781-a4f8-18aa3e09f9f8")
target_hex = np.array([229, 225, 222])  # #E5E1DE

files = [
    "800_falda_razo_lila_cinta_morada_pro_v2_1797012357388.jpg",
    "801_falda_razo_morada_cinta_blanca_pro_v2_1797012317967.jpg",
    "802_falda_razo_rojo_cinta_blanca_pro_v2_1797012336155.jpg",
    "806_falda_razo_rosada_cinta_blanca_pro_v2_1797012326235.jpg",
    "811_falda_razo_turquesa_cinta_blanca_pro_v2_1797012317536.jpg",
]

print("=" * 65)
print("EVALUACIÓN DETERMINÍSTICA DE CALIDAD (LOTE 21):")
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
