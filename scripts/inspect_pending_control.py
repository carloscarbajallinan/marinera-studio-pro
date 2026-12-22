import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:I867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

print(f"Total rows in Control_Total_Fotos: {len(ctrl_data)}")
headers = ctrl_data[0]
print("Headers:", headers)

pending = []
for idx, r in enumerate(ctrl_data[1:], start=2):
    c_id = r[0] if len(r)>0 else ""
    c_cat = r[1] if len(r)>1 else ""
    c_name = r[2] if len(r)>2 else ""
    c_orig_id = r[3] if len(r)>3 else ""
    c_orig_link = r[4] if len(r)>4 else ""
    c_estado = r[5] if len(r)>5 else ""
    
    if c_estado != "COMPLETADO":
        pending.append((idx, c_id, c_cat, c_name, c_orig_id, c_estado))

print(f"Pending rows in Control_Total_Fotos: {len(pending)}")
print("\nFirst 20 pending rows:")
for p in pending[:20]:
    print(f"Row {p[0]} | ID: {p[1]} | Cat: {p[2]} | Name: {p[3]} | Estado: {p[5]}")
