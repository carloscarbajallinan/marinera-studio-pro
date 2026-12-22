from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
target_hex = (229, 225, 222) # #E5E1DE

files = [
    "4_3_collar_filigrana_PRO_v2.jpg",
    "4_4_collar_filigrana_PRO_v2.jpg",
    "2_rojo_Tocado_Peineta_PRO_v2.jpg",
    "7_1_fucsia_primaveral_Tocado_Peineta_PRO_v2.jpg",
    "9_1_barnie_primaveral_Tocado_Peineta_PRO_v2.jpg"
]

for name in files:
    p = base / name
    if p.exists():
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
