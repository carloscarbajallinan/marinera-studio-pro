import os
from pathlib import Path

base = Path(r"C:\Users\LENOVO\Pictures\Marinera Power")
for root, dirs, files in os.walk(base):
    rel = Path(root).relative_to(base)
    print(f"Directory: {rel} ({len(files)} files)")
    for f in files[:8]:
        print(f"   {f}")
