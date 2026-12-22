import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:L867', '--json']
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
data = json.loads(res.stdout)

header = data[0]
rows = data[1:]

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

print(f"Total rows in Control_Total_Fotos: {len(rows)}")

pending_by_cat = {}
for idx, r in enumerate(rows, start=2):
    c_id = r[0] if len(r)>0 else ""
    c_cat = r[1] if len(r)>1 else ""
    c_name = r[2] if len(r)>2 else ""
    c_orig_id = r[3] if len(r)>3 else ""
    c_orig_link = r[4] if len(r)>4 else ""
    c_estado = r[5] if len(r)>5 else ""

    if c_estado == "PENDIENTE" or c_estado == "":
        clean_cat = c_cat.strip()
        has_pro = clean_cat in pro_map
        if clean_cat not in pending_by_cat:
            pending_by_cat[clean_cat] = []
        pending_by_cat[clean_cat].append({
            "row": idx,
            "id": c_id,
            "name": c_name,
            "orig_id": c_orig_id,
            "orig_link": c_orig_link,
            "has_pro": has_pro,
            "pro_folder_id": pro_map[clean_cat]["folderId"] if has_pro else None
        })

print(f"Total categorias con pendientes: {len(pending_by_cat)}")
for cat, items in list(pending_by_cat.items())[:20]:
    print(f"\nCategoria: {cat} (Pendientes: {len(items)}, TieneCarpetaPro: {items[0]['has_pro']})")
    for it in items[:4]:
        print(f"   Fila {it['row']}: ID={it['id']} | Name={it['name']} | DriveID={it['orig_id']}")
