from pathlib import Path

base = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
files = sorted([f.name for f in base.iterdir() if f.is_file()])
for idx, f in enumerate(files):
    print(f"{idx+1:03d}: {f}")
