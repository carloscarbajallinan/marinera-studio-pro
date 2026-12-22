import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A40:L48', '--json']
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
data = json.loads(res.stdout)
print("=== ROWS 40-48 ===")
for idx, r in enumerate(data, start=40):
    print(f"Row {idx}: {r[:7]}")

cmd2 = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A205:L215', '--json']
res2 = subprocess.run(cmd2, capture_output=True, text=True, shell=True)
data2 = json.loads(res2.stdout)
print("\n=== ROWS 205-215 ===")
for idx, r in enumerate(data2, start=205):
    print(f"Row {idx}: {r[:7]}")
