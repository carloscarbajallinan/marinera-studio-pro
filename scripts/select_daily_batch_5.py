import json
import subprocess
from pathlib import Path

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

# 1. Load pro folder mappings
with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

# 2. Read all already registered in Registro_Imagenes_Creadas
cmd_reg = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A1:N100', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
reg_data = json.loads(res_reg.stdout)
already_registered = set()
for r in reg_data[1:]:
    if len(r) > 3 and r[3]:
        already_registered.add(r[3].strip())
    if len(r) > 5 and r[5]:
        already_registered.add(r[5].strip())

print(f"Total ya registrados en Registro_Imagenes_Creadas: {len(already_registered)}")

# 3. Read Control_Total_Fotos
cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:J867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

# 4. Check local files in "fotos creadas"
local_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
local_files = [f for f in local_dir.iterdir() if f.is_file()]
print(f"Total archivos en 'fotos creadas': {len(local_files)}")

# 5. Search for candidates
candidates = []
for f in local_files:
    fname = f.name
    if fname in already_registered:
        continue
    # skip screenshots / junk
    if any(x in fname.lower() for x in ["captura", "screenshot", "gemini_generated", "anuncio", "comentarios", "ejemplo", "ejercicio", "unnamed"]):
        continue

    # Try matching against Control_Total_Fotos
    for idx, r in enumerate(ctrl_data[1:], start=2):
        c_id = r[0] if len(r)>0 else ""
        c_cat = r[1] if len(r)>1 else ""
        c_name = r[2] if len(r)>2 else ""
        c_orig_id = r[3] if len(r)>3 else ""
        c_orig_link = r[4] if len(r)>4 else ""
        c_estado = r[5] if len(r)>5 else ""

        if c_estado == "COMPLETADO":
            continue

        # Match logic
        clean_cat = c_cat.strip()
        pro_info = pro_map.get(clean_cat)
        if not pro_info:
            continue

        # Match by name keywords
        # Check if file corresponds to this category or name
        match = False
        if fname.lower() == c_name.lower():
            match = True
        elif any(w in fname.lower() and w in c_cat.lower() for w in ["escapulario", "manto de leche", "tocado", "manto de pava", "collar", "faja", "aretes", "filigrana", "pardo"]):
            match = True

        if match:
            candidates.append({
                "fname": fname,
                "local_path": str(f),
                "cat": c_cat,
                "ctrl_row": idx,
                "ctrl_id": c_id,
                "orig_name_ctrl": c_name,
                "orig_id": c_orig_id,
                "orig_link": c_orig_link,
                "pro_folder_id": pro_info["folderId"],
                "pro_path": pro_info["proPath"]
            })
            break

print(f"\nTotal candidatos pre-seleccionados: {len(candidates)}")
seen = set()
unique = []
for c in candidates:
    if c["fname"] not in seen:
        seen.add(c["fname"])
        unique.append(c)

print(f"Total candidatos únicos: {len(unique)}")
for u in unique[:15]:
    print(f"- {u['fname']} | Cat: {u['cat']} | CtrlRow: {u['ctrl_row']} | ProFolderID: {u['pro_folder_id']}")
