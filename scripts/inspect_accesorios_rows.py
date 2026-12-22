import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:L220', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

for idx, r in enumerate(ctrl_data[1:], start=2):
    cat = r[1] if len(r)>1 else ""
    name = r[2] if len(r)>2 else ""
    orig_id = r[3] if len(r)>3 else ""
    estado = r[5] if len(r)>5 else ""
    
    # print all rows in Accesorios
    if "Accesorios" in cat:
        print(f"Row {idx:03d}: Estado={estado:10s} | OrigID={orig_id:33s} | Name={name:25s} | Cat={cat}")
