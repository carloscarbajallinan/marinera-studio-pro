import json
import subprocess
from pathlib import Path

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

# Read Registro_Imagenes_Creadas
cmd_reg = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A1:N100', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
reg_data = json.loads(res_reg.stdout)
already_reg_files = set()
for r in reg_data[1:]:
    if len(r) > 3 and r[3]:
        already_reg_files.add(r[3].strip().lower())
    if len(r) > 5 and r[5]:
        already_reg_files.add(r[5].strip().lower())

# Read Control_Total_Fotos
cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:J867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

# Local files
local_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
local_files = [f for f in local_dir.iterdir() if f.is_file()]

print(f"Total filas en Control_Total_Fotos: {len(ctrl_data)-1}")
print(f"Total en fotos creadas: {len(local_files)}")
print(f"Total en Registro_Imagenes_Creadas: {len(reg_data)-1}")

# Compare every file in fotos creadas
matches = []
for f in local_files:
    fname = f.name
    fname_lower = fname.lower()
    if fname_lower in already_reg_files:
        continue
    # skip obvious non-original assets
    if any(k in fname_lower for k in ["gemini_generated", "captura", "screenshot", "anuncio", "comentarios", "ejercicio", "unnamed", "mermaid"]):
        continue

    # Search in Control_Total_Fotos
    for idx, r in enumerate(ctrl_data[1:], start=2):
        c_id = r[0] if len(r)>0 else ""
        c_cat = r[1] if len(r)>1 else ""
        c_name = r[2] if len(r)>2 else ""
        c_orig_id = r[3] if len(r)>3 else ""
        c_orig_link = r[4] if len(r)>4 else ""
        c_estado = r[5] if len(r)>5 else ""
        c_pro_name = r[6] if len(r)>6 else ""

        if c_estado == "COMPLETADO":
            continue

        c_name_lower = c_name.strip().lower()
        clean_cat = c_cat.strip()
        pro_info = pro_map.get(clean_cat)

        matched = False
        # Exact match
        if fname_lower == c_name_lower:
            matched = True
        # Partial match if both contain specific identifiers
        elif len(fname_lower) > 5 and fname_lower in c_name_lower:
            matched = True
        elif len(c_name_lower) > 5 and c_name_lower in fname_lower:
            matched = True

        if matched:
            matches.append({
                "local_file": fname,
                "local_path": str(f),
                "ctrl_row": idx,
                "ctrl_id": c_id,
                "ctrl_name": c_name,
                "cat": c_cat,
                "orig_id": c_orig_id,
                "orig_link": c_orig_link,
                "pro_folder_id": pro_info["folderId"] if pro_info else None,
                "pro_path": pro_info["proPath"] if pro_info else None
            })
            break

print(f"\nCoincidencias encontradas: {len(matches)}")
for m in matches:
    print(f"Local: {m['local_file']} -> CtrlRow {m['ctrl_row']}: {m['ctrl_name']} | Cat: {m['cat']} | ProFolder: {m['pro_folder_id']}")
