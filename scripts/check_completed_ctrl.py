import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:L867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

# Find rows completed in Control_Total_Fotos
completed = []
for idx, r in enumerate(ctrl_data[1:], start=2):
    estado = r[5] if len(r)>5 else ""
    if estado == "COMPLETADO":
        completed.append((idx, r[0], r[1], r[2], r[6] if len(r)>6 else "", r[7] if len(r)>7 else ""))

print(f"Total COMPLETADOS en Control_Total_Fotos: {len(completed)}")
for c in completed:
    print(f"Row {c[0]}: ID={c[1]} | Cat={c[2]} | Orig={c[3]} | Pro={c[4]}")
