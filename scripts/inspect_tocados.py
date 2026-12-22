import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A190:L204', '--json']
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
data = json.loads(res.stdout)
for idx, r in enumerate(data, start=190):
    print(f"Row {idx}: {r[:7]}")
