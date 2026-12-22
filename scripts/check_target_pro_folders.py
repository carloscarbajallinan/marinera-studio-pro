import json

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

cats = [
    "Fotos catalogo / Para ella / Accesorios / Juego de Collar y Aretes para Marinera",
    "Fotos catalogo / Para ella / Accesorios / Tocados / Tocado con Peineta para Marinera",
    "Fotos catalogo / Para ella / Accesorios / Tocados / Tocado Látex con Pedrería para Marinera",
    "Fotos catalogo / Para ella / Accesorios / Tocados / Tocado LÃ¡tex con PedrerÃ\xada para Marinera"
]

for c in cats:
    print(f"Cat: {c} -> {pro_map.get(c)}")
