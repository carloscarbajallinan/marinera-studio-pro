import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

cmd_reg = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A1:N50', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
reg_data = json.loads(res_reg.stdout)

print(f"Total registros: {len(reg_data)-1}")
for r in reg_data[1:]:
    print(f"ID: {r[0]:2s} | Orig: {r[3]:35s} | Pro: {r[5]:35s} | Cat: {r[2][:30]}")
