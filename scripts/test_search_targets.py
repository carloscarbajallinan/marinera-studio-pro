import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:J867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

target_names = [
    "5.2 Tocado latex con pedreria.jpg",
    "2.1 MANTO DE LECHE.jpg",
    "2.2 MANTO DE LECHE.jpg",
    "5.1 MANTO DE LECHE.jpg",
    "2.1 Pardos de hilo.jpg",
    "2.2 Pardos de hilo.jpg",
    "3.1 Faja de Hilo para Marinera.jpg",
    "3.1 faja de hilo marinera.jpg",
    "1.1 aretes para marinera.jpg",
    "2.1 aretes marinera.jpg",
    "2.1 aretes para marinera.jpg",
    "2 Manto de Pava bordado.jpg",
    "4.1 Manto de Pava bordado.jpg",
    "1.1 Accesorios  Escapulario para Mujer de Marinera.jpg"
]

for t in target_names:
    found = []
    t_clean = t.replace(".jpg", "").lower().strip()
    for idx, r in enumerate(ctrl_data[1:], start=2):
        c_name = r[2] if len(r)>2 else ""
        c_cat = r[1] if len(r)>1 else ""
        c_estado = r[5] if len(r)>5 else ""
        c_orig_id = r[3] if len(r)>3 else ""
        
        # Check if t_clean is in c_name or vice versa
        c_clean = c_name.replace(".jpg", "").replace(".jpeg", "").replace(".png", "").lower().strip()
        if t_clean in c_clean or c_clean in t_clean or any(word in c_name.lower() for word in t.lower().split() if len(word) > 4):
            found.append((idx, r[0], c_name, c_cat, c_estado, c_orig_id))
    print(f"\n--- Buscando '{t}' ---")
    if not found:
        print("  NO SE ENCONTRÓ NINGUNA COINCIDENCIA.")
    else:
        for f in found[:5]:
            print(f"  Row {f[0]}: ID={f[1]} | Name='{f[2]}' | Cat='{f[3]}' | Estado='{f[4]}' | OrigID='{f[5]}'")
