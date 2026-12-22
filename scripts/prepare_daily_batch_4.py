import json
import subprocess
from pathlib import Path

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

# 1. Check last rows in Registro_Imagenes_Creadas
print("=" * 60)
print("1. VERIFICANDO REGISTRO_IMAGENES_CREADAS:")
print("=" * 60)

cmd_reg = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A1:N50', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
if res_reg.returncode != 0:
    print("Error leyendo Registro_Imagenes_Creadas:", res_reg.stderr)
    exit(1)

reg_data = json.loads(res_reg.stdout)
print(f"Total filas existentes en Registro_Imagenes_Creadas: {len(reg_data)}")

already_registered_orig = set()
already_registered_pro = set()
last_id = 0

for idx, r in enumerate(reg_data[1:], start=2):
    if len(r) > 0 and r[0] and str(r[0]).isdigit():
        last_id = max(last_id, int(r[0]))
    if len(r) > 3 and r[3]:
        already_registered_orig.add(r[3].strip())
    if len(r) > 5 and r[5]:
        already_registered_pro.add(r[5].strip())

print(f"Último ID registrado: {last_id}")
print(f"Total originales ya registrados: {len(already_registered_orig)}")

# 2. Check Control_Total_Fotos
print("\n" + "=" * 60)
print("2. CARGANDO CONTROL_TOTAL_FOTOS Y MAPA PRO:")
print("=" * 60)

cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:J867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)
print(f"Total filas en Control_Total_Fotos: {len(ctrl_data)}")

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

# 3. List candidates from "fotos creadas"
local_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
local_files = [f for f in local_dir.iterdir() if f.is_file()]
print(f"Total archivos en fotos creadas: {len(local_files)}")

# Find next candidate items:
# We look for files in fotos creadas that match Control_Total_Fotos rows with Estado != "COMPLETADO"
# and not already registered.
candidates = []
for f in sorted(local_files, key=lambda x: x.name):
    fname = f.name
    if fname in already_registered_orig:
        continue
    # skip invalid/temp files
    if any(x in fname.lower() for x in ["captura", "screenshot", "gemini_generated", "anuncio", "comentarios", "ejemplo", "ejercicio", "unnamed"]):
        continue

    # Look in Control_Total_Fotos
    for idx, r in enumerate(ctrl_data[1:], start=2):
        c_id = r[0] if len(r)>0 else ""
        c_cat = r[1] if len(r)>1 else ""
        c_name = r[2] if len(r)>2 else ""
        c_orig_id = r[3] if len(r)>3 else ""
        c_orig_link = r[4] if len(r)>4 else ""
        c_estado = r[5] if len(r)>5 else ""

        if c_estado == "COMPLETADO":
            continue

        # match by file name or by key pattern
        direct_match = (fname.lower() == c_name.lower())
        fuzzy_match = False
        
        # Check if fname contains main identifiers
        # E.g. "4.1 Tocado Látex con Pedrería.jpg" matching cat "Tocado Látex con Pedrería"
        if not direct_match:
            for kw in ["escapulario", "aretes", "collar", "pardo", "faja", "manto", "tocado", "peineta", "panuelo", "camison", "falda"]:
                if kw in fname.lower() and kw in c_cat.lower():
                    # check if row already has completed status
                    if c_estado != "COMPLETADO":
                        fuzzy_match = True
                        break

        if direct_match or (fuzzy_match and fname.split()[0] in c_name):
            pro_info = pro_map.get(c_cat)
            if pro_info:
                candidates.append({
                    "fname": fname,
                    "local_path": str(f),
                    "cat": c_cat,
                    "ctrl_row": idx,
                    "ctrl_id": c_id,
                    "ctrl_name": c_name,
                    "orig_id": c_orig_id,
                    "orig_link": c_orig_link,
                    "pro_folder_id": pro_info["folderId"],
                    "pro_path": pro_info["proPath"],
                    "direct": direct_match
                })
                break

print(f"\nCandidatos potenciales encontrados: {len(candidates)}")
seen = set()
unique_candidates = []
for c in candidates:
    if c["fname"] not in seen and c["ctrl_row"] not in [x["ctrl_row"] for x in unique_candidates]:
        seen.add(c["fname"])
        unique_candidates.append(c)

print("\nPrimeros 10 candidatos únicos:")
for idx, c in enumerate(unique_candidates[:10], start=1):
    print(f"{idx}. {c['fname']} -> Row {c['ctrl_row']}: {c['cat']} (Drive Orig: {c['orig_id']})")
