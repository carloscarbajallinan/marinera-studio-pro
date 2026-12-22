import subprocess
import json

cmd_ctrl = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A1:J100', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
data_ctrl = json.loads(res_ctrl.stdout)

pendientes = []
for idx, r in enumerate(data_ctrl[1:], start=2):
    estado = r[5] if len(r) > 5 else ""
    if estado == "PENDIENTE":
        pendientes.append((idx, r))

print(f"Total pendientes en primeras 100 filas: {len(pendientes)}")
for idx, r in pendientes[:10]:
    print(f"Row {idx}: ID={r[0]} | Cat={r[1]} | Name={r[2]} | OrigDriveID={r[3]} | OrigLink={r[4]}")
