from PIL import Image
from pathlib import Path

p = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\#0044EE turquesa con cinta blanca\59c902a0-0559-4ef6-b20b-7ea58c2a6215.JPG")
if p.exists():
    im = Image.open(p)
    print("Original 59c902a0 size:", im.size, im.format, im.mode)
else:
    print("Not found!")
