import json
import subprocess

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

# pro_map might be a dict or list. Let's see its structure
print("pro_map type:", type(pro_map))
if isinstance(pro_map, dict):
    print("pro_map sample keys:", list(pro_map.keys())[:5])
    for k in list(pro_map.keys())[:5]:
        print(f"  {k} -> {pro_map[k]}")
elif isinstance(pro_map, list):
    print("pro_map sample items:", pro_map[:3])

cmd_ctrl = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A1:J867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
data_ctrl = json.loads(res_ctrl.stdout)

# Search for Manto de leche, Tocado Latex con Pedreria, Manto de Pava, Collar
terms = ["Manto de leche", "Tocado L", "Manto de Pava", "Collar"]
for t in terms:
    print(f"\n--- Search in Control_Total_Fotos for '{t}' ---")
    for idx, r in enumerate(data_ctrl[1:], start=2):
        row_str = " ".join([str(x) for x in r])
        if t.lower() in row_str.lower():
            print(f"  Row {idx}: ID={r[0]} | Cat={r[1]} | Name={r[2]} | OrigID={r[3]} | State={r[5]} | ProID={r[7] if len(r)>7 else ''}")
