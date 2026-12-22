from pathlib import Path
from datetime import datetime

p = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
for name in ['3.2 Manto de leche.jpg', '4.2 collar.jpg', '5.1 MANTO DE LECHE.jpg', '5.1 Tocado latex con pedreria.jpg', '3.1 faja de hilo marinera.jpg']:
    f = p / name
    if f.exists():
        mtime = datetime.fromtimestamp(f.stat().st_mtime)
        print(f"{name} -> mtime: {mtime}")
