import json
import subprocess

cmd_ctrl = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A1:L220', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
data_ctrl = json.loads(res_ctrl.stdout)

target_categories = [
    "Escapulario para Mujer",
    "Juego de Collar y Aretes",
    "Manto de Leche",
    "Manto de Pava",
    "Tocado Látex con Pedrería",
    "Tocado L"
]

print(f"{'Row':<5} | {'ID':<4} | {'Name':<5} | {'Estado':<18} | {'OrigID':<34} | {'Cat':<40} | {'ProName'}")
print("-" * 120)
for idx, r in enumerate(data_ctrl[1:], start=2):
    cat = r[1] if len(r)>1 else ""
    if any(tc.lower() in cat.lower() for tc in target_categories):
        c_id = r[0] if len(r)>0 else ""
        name = r[2] if len(r)>2 else ""
        orig_id = r[3] if len(r)>3 else ""
        estado = r[5] if len(r)>5 else ""
        pro_name = r[7] if len(r)>7 else ""
        print(f"{idx:<5} | {c_id:<4} | {name:<5} | {estado:<18} | {orig_id:<34} | {cat[-38:]:<40} | {pro_name}")
