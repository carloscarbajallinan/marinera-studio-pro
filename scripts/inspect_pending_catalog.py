import json
import subprocess
from pathlib import Path

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

# 1. Load pro folder map
with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

# 2. Read Control_Total_Fotos
cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:I867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

# 3. Read already registered in Registro_Imagenes_Creadas
cmd_reg = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A1:N100', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
reg_data = json.loads(res_reg.stdout)
already_registered = set()
for r in reg_data[1:]:
    if len(r) > 3 and r[3]:
        already_registered.add(r[3].strip())
    if len(r) > 5 and r[5]:
        already_registered.add(r[5].strip())

# Check pending rows in Control_Total_Fotos
pending_ctrl = []
for idx, r in enumerate(ctrl_data[1:], start=2):
    c_id = r[0] if len(r)>0 else ""
    c_cat = r[1] if len(r)>1 else ""
    c_name = r[2] if len(r)>2 else ""
    c_orig_id = r[3] if len(r)>3 else ""
    c_orig_link = r[4] if len(r)>4 else ""
    c_estado = r[5] if len(r)>5 else ""

    if c_estado != "COMPLETADO" and c_orig_id:
        pending_ctrl.append({
            "row": idx,
            "id": c_id,
            "cat": c_cat,
            "orig_name": c_name,
            "orig_id": c_orig_id,
            "orig_link": c_orig_link,
            "estado": c_estado
        })

print(f"Total filas pendientes en Control_Total_Fotos con orig_id: {len(pending_ctrl)}")

# Check local files in Pictures\Marinera Power
base_pics = Path(r"C:\Users\LENOVO\Pictures\Marinera Power")
all_local = []
for p in base_pics.rglob("*"):
    if p.is_file():
        all_local.append(p)

print(f"Total archivos en Pictures/Marinera Power: {len(all_local)}")

# Group pending rows by category
from collections import Counter
cat_counts = Counter(p["cat"] for p in pending_ctrl)
print("\nTop categorías pendientes en Control_Total_Fotos:")
for cat, cnt in cat_counts.most_common(15):
    print(f" - {cat}: {cnt} pendientes")

# Check matches between local files and pending_ctrl
matches = []
for p_item in pending_ctrl:
    orig_clean = p_item["orig_name"].strip().lower()
    for loc in all_local:
        if loc.name.lower() == orig_clean:
            matches.append((p_item, loc))
            break

print(f"\nCoincidencias exactas por nombre de archivo entre pendientes y local: {len(matches)}")
for p_item, loc in matches[:15]:
    print(f"Row {p_item['row']}: {p_item['orig_name']} -> {loc} (Cat: {p_item['cat']})")
