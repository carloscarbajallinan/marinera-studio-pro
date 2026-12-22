import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:J867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

targets = [
    "5.2 Tocado latex con pedreria.jpg",
    "3.1.jpg",
    "3.2.jpg",
    "4.1.jpg",
    "5.1.jpg",
    "6.1.jpg",
    "6.2.jpg",
    "6.jpg",
    "91EF7862-A370-4F4F-B3B2-6D17F5EAB9A1_1_201_a.heic",
    "IMG_1500.JPG",
    "IMG_1501.JPG",
    "IMG_3325.HEIC",
    "IMG_3531.jpeg",
    "EB0152EB-47F4-4C31-946A-54BB669675F1_4_5005_c.jpeg",
    "F7B1A869-3F5A-4A88-9403-316A7A2930FC_4_5005_c.jpeg"
]

print("BÚSQUEDA DIRECTA EN CONTROL_TOTAL_FOTOS:")
for t in targets:
    t_base = t.split(".")[0].lower()
    for idx, r in enumerate(ctrl_data[1:], start=2):
        name = r[2] if len(r)>2 else ""
        cat = r[1] if len(r)>1 else ""
        orig_id = r[3] if len(r)>3 else ""
        estado = r[5] if len(r)>5 else ""
        
        # Check if t or t_base matches
        if t.lower() == name.lower() or t_base == name.lower() or (len(t_base) > 4 and t_base in name.lower()):
            clean_cat = cat.strip()
            pro_info = pro_map.get(clean_cat)
            print(f"Match: '{t}' -> Row {idx}: Name='{name}' | Estado='{estado}' | Cat='{cat}' | ProFolder={pro_info['folderId'] if pro_info else 'NONE'}")
