import json
from pathlib import Path

# Load from Registro_Imagenes_Creadas directly
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd_reg = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A1:N50', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
reg_data = json.loads(res_reg.stdout)

reg_orig_names = set()
for r in reg_data[1:]:
    if len(r) > 3 and r[3]:
        reg_orig_names.add(r[3].strip().lower())

base_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
unregistered = []
for f in sorted(base_dir.iterdir()):
    if not f.is_file():
        continue
    name_l = f.name.strip().lower()
    if name_l in reg_orig_names:
        continue
    # skip junk/screenshots
    if any(k in name_l for k in ["gemini_generated", "captura", "screenshot", "anuncio", "comentarios", "ejemplo", "ejercicio", "unnamed", "mermaid"]):
        continue
    unregistered.append(f)

print(f"Total REALES no registrados en 'fotos creadas': {len(unregistered)}")
for idx, u in enumerate(unregistered):
    sz = u.stat().st_size / 1024
    print(f"{idx+1:02d}. {u.name} ({sz:.1f} KB)")
