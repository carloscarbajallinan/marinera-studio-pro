from pathlib import Path

src_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
batch_4_sources = [
    "3.2 Manto de leche.jpg",
    "4.1 Tocado Látex con Pedrería.jpg",
    "4.2 collar.jpg",
    "5.1 MANTO DE LECHE.jpg",
    "5.1 Tocado latex con pedreria.jpg"
]

for name in batch_4_sources:
    p = src_dir / name
    if not p.exists():
        for f in src_dir.iterdir():
            if name.lower().replace("á", "a") in f.name.lower().replace("á", "a"):
                p = f
                break
    print(f"Checking {name} -> Exists: {p.exists()} | Exact path: {p}")
