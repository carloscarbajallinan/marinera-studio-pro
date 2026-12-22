import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:L867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

hashes = [
    "1841c6d0", "34a63e97", "59c902a0", "781c5a14", "d72049af",
    "7309F0C2", "91EF7862", "F710F5E4", "IMG_0716", "IMG_0930",
    "IMG_0935", "IMG_0936", "IMG_0940", "IMG_0947", "IMG_0962",
    "IMG_0965", "IMG_0971", "IMG_0977"
]

print("BÚSQUEDA DE HASHES/CÓDIGOS EN CONTROL_TOTAL_FOTOS:")
for h in hashes:
    found = []
    for idx, r in enumerate(ctrl_data[1:], start=2):
        name = r[2] if len(r)>2 else ""
        orig_id = r[3] if len(r)>3 else ""
        cat = r[1] if len(r)>1 else ""
        estado = r[5] if len(r)>5 else ""
        pro_name = r[6] if len(r)>6 else ""
        if h.lower() in name.lower() or h.lower() in pro_name.lower():
            found.append((idx, r[0], name, estado, cat, orig_id))
    print(f"\nHash: '{h}' -> {len(found)} coincidencias:")
    for f in found:
        print(f"  Row {f[0]}: ID={f[1]} | Name='{f[2]}' | Estado='{f[3]}' | Cat='{f[4]}'")
