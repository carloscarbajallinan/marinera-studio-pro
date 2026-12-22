from PIL import Image
from pathlib import Path
import numpy as np

base = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
target_hex = (229, 225, 222) # #E5E1DE

files = [
    "d72049af  PRO.jpg",
    "d72049af PRO2.jpg",
    "34a63e97 PRO.jpg",
    "1841c6d0 PRO.jpg",
    "781c5a14 PRO.jpg",
    "781c5a14 PRO2.jpg",
    "59c902a0 PRO.jpg"
]

def check_image(name):
    p = base / name
    im = Image.open(p).convert("RGB")
    arr = np.array(im)
    h, w, _ = arr.shape
    
    # 4 corners (top-left, top-right, bottom-left, bottom-right sample 20x20)
    tl = arr[0:20, 0:20].mean(axis=(0,1))
    tr = arr[0:20, w-20:w].mean(axis=(0,1))
    bl = arr[h-20:h, 0:20].mean(axis=(0,1))
    br = arr[h-20:h, w-20:w].mean(axis=(0,1))
    
    # distance to target
    d_tl = np.linalg.norm(tl - target_hex)
    d_tr = np.linalg.norm(tr - target_hex)
    d_bl = np.linalg.norm(bl - target_hex)
    d_br = np.linalg.norm(br - target_hex)
    avg_d = (d_tl + d_tr + d_bl + d_br) / 4.0
    
    print(f"File: '{name}' ({w}x{h}, {p.stat().st_size/1024:.1f} KB)")
    print(f"  TL: {tl.astype(int)} (dist: {d_tl:.1f}) | TR: {tr.astype(int)} (dist: {d_tr:.1f})")
    print(f"  BL: {bl.astype(int)} (dist: {d_bl:.1f}) | BR: {br.astype(int)} (dist: {d_br:.1f})")
    print(f"  Avg distance to #E5E1DE: {avg_d:.2f}")
    return avg_d

for f in files:
    check_image(f)
    print("-" * 50)
