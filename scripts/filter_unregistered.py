import json
from pathlib import Path

# Already registered original filenames
registered_origs = {
    "3", "4", "5", "6", "1", "2",
    "2.1 aretes marinera.jpg",
    "2.1 aretes para marinera.jpg",
    "2.1 manto de leche.jpg",
    "2.2 manto de leche.jpg",
    "2.1 pardos de hilo.jpg",
    "1.1 accesorios  escapulario para mujer de marinera.jpg",
    "1.1 aretes para marinera.jpg",
    "2 manto de pava bordado.jpg",
    "2.2 pardos de hilo.jpg",
    "3.1 faja de hilo para marinera.jpg",
    "3.1 faja de hilo marinera.jpg",
    "3.1 manto de leche.jpg",
    "3.1 tocado látex con pedrería para marinera.jpg",
    "3.1 tocado latex con pedreria para marinera.jpg",
    "4.1 collar.jpg",
    "4.1 manto de pava bordado.jpg",
    "3.2 manto de leche.jpg",
    "4.1 tocado látex con pedrería.jpg",
    "4.1 tocado latex con pedreria.jpg",
    "4.2 collar.jpg",
    "5.1 manto de leche.jpg",
    "5.1 tocado latex con pedreria.jpg",
    "4.3 collar.jpg",
    "4.4 collar.jpg",
    "2 rojo.jpg",
    "7.1 fucsia primaveral.jpg",
    "9.1 barnie primaveral.jpg"
}

base_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
unregistered = []
for f in sorted(base_dir.iterdir()):
    if not f.is_file():
        continue
    name_l = f.name.lower().replace("á", "a")
    is_reg = False
    for r in registered_origs:
        r_l = r.lower().replace("á", "a")
        if r_l == name_l or r_l in name_l:
            is_reg = True
            break
    if not is_reg:
        unregistered.append(f)

print(f"Total no registrados en 'fotos creadas': {len(unregistered)}")
for idx, u in enumerate(unregistered):
    sz = u.stat().st_size / 1024
    print(f"{idx+1:02d}. {u.name} ({sz:.1f} KB)")
