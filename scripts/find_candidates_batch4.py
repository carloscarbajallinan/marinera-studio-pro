from pathlib import Path
import json
import subprocess

p = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
files = [f.name for f in p.iterdir() if f.is_file()]
print(f"Total files in fotos creadas: {len(files)}")

keywords = ['collar', 'manto', 'tocado', 'aretes', 'escapulario', 'faja', 'peineta', 'panuelo', 'camison', 'falda', 'vestido', 'traje']
matching = []
for f in sorted(files):
    if any(k in f.lower() for k in keywords):
        matching.append(f)

print(f"\nMatching files ({len(matching)}):")
for f in matching:
    print(" -", f)

# Also check already registered in Registro_Imagenes_Creadas
SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd_reg = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A1:N50', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
reg_data = json.loads(res_reg.stdout)

registered_orig = set()
registered_pro = set()
for r in reg_data[1:]:
    if len(r) > 3 and r[3]:
        registered_orig.add(r[3].strip())
    if len(r) > 5 and r[5]:
        registered_pro.add(r[5].strip())

print("\nAlready registered files in Registro_Imagenes_Creadas:")
for o in sorted(registered_orig):
    print(" [REG]", o)

unregistered = [f for f in matching if f not in registered_orig]
print(f"\nUnregistered product files ({len(unregistered)}):")
for f in unregistered:
    print(" [PENDING]", f)
