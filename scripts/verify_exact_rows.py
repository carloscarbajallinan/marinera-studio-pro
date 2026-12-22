import json
import subprocess

cmd_ctrl = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A1:J867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
data_ctrl = json.loads(res_ctrl.stdout)

# Check for our 5 items in Control_Total_Fotos
searches = [
    ("Faja de Hilo", "3"),
    ("Manto de Leche", "3"),
    ("Tocado L", "3"),
    ("Juego de Collar", "4"),
    ("Manto de Pava", "4")
]

for cat_part, name_part in searches:
    print(f"\n--- Checking {cat_part} / {name_part} ---")
    for idx, r in enumerate(data_ctrl[1:], start=2):
        c_id = r[0] if len(r)>0 else ""
        c_cat = r[1] if len(r)>1 else ""
        c_name = r[2] if len(r)>2 else ""
        c_orig_id = r[3] if len(r)>3 else ""
        c_orig_link = r[4] if len(r)>4 else ""
        c_estado = r[5] if len(r)>5 else ""
        if cat_part.lower() in c_cat.lower() and (name_part == c_name or name_part in c_name):
            print(f"  Row {idx}: ID={c_id} | Cat={c_cat} | Name={c_name} | OrigID={c_orig_id} | Estado={c_estado}")
