import subprocess
import json
import sys
sys.stdout.reconfigure(encoding='utf-8')

cmd = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Drive_V2!A1:N867', '--json']
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
data = json.loads(res.stdout)
headers = data[0]

target_ids = {'38', '44', '158', '165', '206'}
for idx, r in enumerate(data[1:], start=2):
    c_id = str(r[0]) if len(r)>0 else ''
    if c_id in target_ids:
        print(f"Row {idx} in Control_Total_Drive_V2: ID={c_id} | Name={r[4]} | Estado={r[7]} | ProID={r[10] if len(r)>10 else ''}")
