import subprocess
import json
from pathlib import Path
import re

def find_next_candidates():
    # 1. Local files in "fotos creadas"
    local_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
    local_files = {f.name: f for f in local_dir.iterdir() if f.is_file()}
    print(f"Total archivos locales en 'fotos creadas': {len(local_files)}")

    # 2. Files already registered in Registro_Imagenes_Creadas
    cmd_reg = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Registro_Imagenes_Creadas!A1:N100', '--json']
    res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
    reg_data = json.loads(res_reg.stdout)
    reg_registered = set()
    for r in reg_data[1:]:
        if len(r) > 3 and r[3]:
            reg_registered.add(r[3].strip())
    print(f"Total registrados en Registro_Imagenes_Creadas: {len(reg_data)-1}")

    # 3. Read Control_Total_Fotos
    cmd_ctrl = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A1:J867', '--json']
    res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
    ctrl_data = json.loads(res_ctrl.stdout)
    ctrl_headers = ctrl_data[0]
    print(f"Headers Control_Total_Fotos: {ctrl_headers}")
    
    # Let's find rows in Control_Total_Fotos that are PENDIENTE and have a matching local file
    matches = []
    for idx, r in enumerate(ctrl_data[1:], start=2):
        c_id = r[0] if len(r) > 0 else ""
        c_cat = r[1] if len(r) > 1 else ""
        c_orig_name = r[2] if len(r) > 2 else ""
        c_orig_id = r[3] if len(r) > 3 else ""
        c_orig_link = r[4] if len(r) > 4 else ""
        c_estado = r[5] if len(r) > 5 else ""

        if c_estado == "PENDIENTE":
            # Check if this original name or a close match exists in local_files and is not in reg_registered
            # In Drive/Sheet, c_orig_name might be "1" or "1.1 aretes marinera.jpg" or "1.jpg"
            # Let's search by name
            for fname in local_files:
                if fname in reg_registered:
                    continue
                # Match logic: if fname starts with c_orig_name or contains product name
                # E.g. c_orig_name == fname or (c_orig_name + ".jpg" == fname)
                is_match = False
                if fname.lower() == c_orig_name.lower() or fname.lower() == f"{c_orig_name.lower()}.jpg":
                    is_match = True
                elif c_orig_name.lower() in fname.lower() and len(c_orig_name) > 3:
                    is_match = True

                if is_match:
                    matches.append({
                        "ctrl_row": idx,
                        "ctrl_id": c_id,
                        "cat": c_cat,
                        "orig_name_sheet": c_orig_name,
                        "orig_id_drive": c_orig_id,
                        "orig_link_drive": c_orig_link,
                        "local_filename": fname,
                        "local_path": str(local_files[fname])
                    })
                    break

    print(f"\nCandidatos encontrados que coinciden entre Control_Total_Fotos (PENDIENTE) y archivos locales sin procesar: {len(matches)}")
    for m in matches[:15]:
        print(f"  Fila {m['ctrl_row']}: ID {m['ctrl_id']} | Cat: {m['cat']} | Sheet: {m['orig_name_sheet']} | Local: {m['local_filename']}")

if __name__ == "__main__":
    find_next_candidates()
