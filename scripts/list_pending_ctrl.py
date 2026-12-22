import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:L867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

pending_rows = []
for idx, r in enumerate(ctrl_data[1:], start=2):
    c_id = r[0] if len(r)>0 else ""
    c_cat = r[1] if len(r)>1 else ""
    c_name = r[2] if len(r)>2 else ""
    c_orig_id = r[3] if len(r)>3 else ""
    c_orig_link = r[4] if len(r)>4 else ""
    c_estado = r[5] if len(r)>5 else ""

    if c_estado == "PENDIENTE" and c_orig_id:
        clean_cat = c_cat.strip()
        pro_info = pro_map.get(clean_cat)
        pending_rows.append({
            "row": idx,
            "id": c_id,
            "cat": c_cat,
            "name": c_name,
            "orig_id": c_orig_id,
            "orig_link": c_orig_link,
            "pro_folder_id": pro_info["folderId"] if pro_info else None,
            "pro_path": pro_info["proPath"] if pro_info else None
        })

print(f"Total filas PENDIENTE con orig_id: {len(pending_rows)}")
# Group by category
from collections import defaultdict
grouped = defaultdict(list)
for p in pending_rows:
    grouped[p["cat"]].append(p)

for cat, rows in list(grouped.items())[:10]:
    print(f"\n{cat} ({len(rows)} pendientes):")
    for r in rows[:5]:
        print(f"  Row {r['row']}: ID={r['id']} | Name={r['name']} | OrigID={r['orig_id']} | ProFolderID={r['pro_folder_id']}")
