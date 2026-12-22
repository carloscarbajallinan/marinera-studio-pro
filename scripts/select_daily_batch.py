import json
import subprocess
from pathlib import Path

# Load pro folder mappings
with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

# Load already registered in Registro_Imagenes_Creadas
cmd_reg = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Registro_Imagenes_Creadas!A1:N100', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
reg_data = json.loads(res_reg.stdout)
already_registered = set()
for r in reg_data[1:]:
    if len(r) > 3 and r[3]:
        already_registered.add(r[3].strip())
    if len(r) > 5 and r[5]:
        already_registered.add(r[5].strip())

print(f"Ya registrados ({len(already_registered)}):", list(already_registered)[:10])

# Load Control_Total_Fotos
cmd_ctrl = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A1:J867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

# Check all files in "fotos creadas"
local_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
local_files = [f for f in local_dir.iterdir() if f.is_file()]

# We want 5 clean candidates:
# Let's inspect items with clear names like Mantos, Tocados, Collares, Fajas, Aretes
candidates = []
for f in local_files:
    fname = f.name
    if fname in already_registered:
        continue
    # skip screenshots or error files or generated images from colab
    if any(x in fname.lower() for x in ["captura", "screenshot", "gemini_generated", "anuncio", "comentarios", "ejemplo", "ejercicio", "unnamed"]):
        continue

    # Let's see if we can match category and folder
    # Find in Control_Total_Fotos
    matched_row = None
    matched_cat = None
    matched_orig_id = None
    
    # Try direct or substring matching against Control_Total_Fotos
    for idx, r in enumerate(ctrl_data[1:], start=2):
        c_id = r[0] if len(r)>0 else ""
        c_cat = r[1] if len(r)>1 else ""
        c_name = r[2] if len(r)>2 else ""
        c_orig_id = r[3] if len(r)>3 else ""
        c_orig_link = r[4] if len(r)>4 else ""
        c_estado = r[5] if len(r)>5 else ""

        # Check match
        # E.g. fname "3.1 Manto de leche.jpg" -> "Manto de Leche" in cat
        # E.g. fname "4.1 collar.jpg" -> "Juego de Collar" in cat
        # E.g. fname "3.1 Tocado Látex con Pedrería para Marinera.jpg" -> "Tocado Látex con Pedrería" in cat
        # E.g. fname "4.1 Manto de Pava bordado.jpg" -> "Manto de Pava" in cat
        if any(w in fname.lower() and w in c_cat.lower() for w in ["manto de leche", "tocado l", "manto de pava", "collar", "faja"]):
            # Check pro_map for this cat
            pro_info = pro_map.get(c_cat)
            if pro_info:
                matched_row = idx
                matched_cat = c_cat
                matched_orig_id = c_orig_id
                candidates.append({
                    "fname": fname,
                    "local_path": str(f),
                    "cat": c_cat,
                    "ctrl_row": idx,
                    "ctrl_id": c_id,
                    "orig_id": c_orig_id,
                    "orig_link": c_orig_link,
                    "pro_folder_id": pro_info["folderId"],
                    "pro_path": pro_info["proPath"]
                })
                break

print(f"\nCandidatos identificados ({len(candidates)}):")
seen_files = set()
unique_candidates = []
for c in candidates:
    if c["fname"] not in seen_files:
        seen_files.add(c["fname"])
        unique_candidates.append(c)
        print(f"- {c['fname']} | Cat: {c['cat']} | ProFolderID: {c['pro_folder_id']} | CtrlRow: {c['ctrl_row']}")

