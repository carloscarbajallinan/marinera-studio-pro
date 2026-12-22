import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:L60', '--json']
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
data = json.loads(res.stdout)

print("Header:", data[0])
for idx, r in enumerate(data[1:30], start=2):
    print(f"Row {idx:02d}: {r[:7]}")
