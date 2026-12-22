import json
import subprocess
from pathlib import Path

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

cmd_ctrl = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A1:L867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
data_ctrl = json.loads(res_ctrl.stdout)

# Targets for Batch 4:
# 1. "3.2 Manto de leche.jpg" -> "Manto de Leche" (Row 160 or similar)
# 2. "4.1 Tocado Látex con Pedrería.jpg" -> "Tocado Látex con Pedrería" (Row 208 or similar)
# 3. "4.2 collar.jpg" -> "Collar" (Row 46 or similar)
# 4. "4.3 collar.jpg" or "5.1 MANTO DE LECHE.jpg" or "5.1 Tocado latex con pedreria.jpg"
# 5. "5.2 Tocado latex con pedreria.jpg" or "4.4 collar.jpg"

targets = [
    ("3.2 Manto de leche.jpg", "Manto de Leche", "2"),
    ("4.1 Tocado Látex con Pedrería.jpg", "Tocado Látex con Pedrería", "2"),
    ("4.2 collar.jpg", "Juego de Collar y Aretes", "2"),
    ("5.1 MANTO DE LECHE.jpg", "Manto de Leche", "3"),
    ("5.1 Tocado latex con pedreria.jpg", "Tocado Látex con Pedrería", "3")
]

src_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")

print("VERIFICANDO ARCHIVOS LOCALES:")
for fname, cat_kw, item_num in targets:
    p = src_dir / fname
    if not p.exists():
        # try ascii/latin variation
        for f in src_dir.iterdir():
            if fname.lower().replace("á", "a") in f.name.lower().replace("á", "a"):
                p = f
                break
    print(f"File: {fname} -> Exists: {p.exists()} (Path: {p})")

print("\nBUSCANDO FILAS EN CONTROL_TOTAL_FOTOS:")
for fname, cat_kw, item_num in targets:
    print(f"\n--- Para {fname} (Cat: {cat_kw}, Item: {item_num}) ---")
    found = False
    for idx, r in enumerate(data_ctrl[1:], start=2):
        c_id = r[0] if len(r)>0 else ""
        c_cat = r[1] if len(r)>1 else ""
        c_name = r[2] if len(r)>2 else ""
        c_orig_id = r[3] if len(r)>3 else ""
        c_orig_link = r[4] if len(r)>4 else ""
        c_estado = r[5] if len(r)>5 else ""

        if cat_kw.lower() in c_cat.lower() and c_estado != "COMPLETADO":
            # Match item number if possible, or first available pending in category
            print(f"  Posible match en Fila {idx}: ID={c_id} | Cat={c_cat} | Name={c_name} | Estado={c_estado} | OrigID={c_orig_id}")
            # check pro folder
            pro_info = None
            for k, v in pro_map.items():
                if k.lower() in c_cat.lower() or c_cat.lower() in k.lower():
                    pro_info = v
                    break
            print(f"  ProFolder: {pro_info}")
            found = True
            break
