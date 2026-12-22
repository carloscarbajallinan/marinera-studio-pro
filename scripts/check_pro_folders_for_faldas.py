import json

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

faldas_cat = [
    "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Coral con cinta blanca",
    "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Lila con cinta morada",
    "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Morada con cinta blanca",
    "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rosada con cinta blanca",
    "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Turquesa con cinta blanca"
]

print("MAPEO DE CARPETAS PRO:")
for cat in faldas_cat:
    info = pro_map.get(cat)
    if info:
        print(f"Cat: {cat}\n  -> Folder ID: {info['folderId']}\n  -> Path: {info['proPath']}")
    else:
        print(f"Cat: {cat} -> NOT FOUND in pro_map!")
