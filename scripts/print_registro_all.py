import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd_reg = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A1:N35', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
reg_data = json.loads(res_reg.stdout)

print(f"{'Row':<4} | {'ID':<4} | {'Fecha':<20} | {'Nombre Orig':<42} | {'Nombre Pro':<42} | {'Estado'}")
print("-" * 130)
for idx, r in enumerate(reg_data[1:], start=2):
    id_val = r[0] if len(r)>0 else ""
    fecha = r[1] if len(r)>1 else ""
    orig = r[3] if len(r)>3 else ""
    pro = r[5] if len(r)>5 else ""
    est = r[11] if len(r)>11 else (r[9] if len(r)>9 else "")
    print(f"{idx:<4} | {id_val:<4} | {fecha:<20} | {orig:<42} | {pro:<42} | {est}")
