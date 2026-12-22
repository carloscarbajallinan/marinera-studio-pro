import subprocess
import json

cmd = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Drive_V2!A1:N12', '--json']
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
data = json.loads(res.stdout)
headers = data[0]
for r in data[1:11]:
    c_id = r[0] if len(r)>0 else ""
    c_cat = r[1] if len(r)>1 else ""
    c_name = r[4] if len(r)>4 else ""
    c_estado = r[7] if len(r)>7 else ""
    c_pro_id = r[10] if len(r)>10 else ""
    print(f"ID={c_id} | Cat={c_cat} | Name={c_name} | Estado={c_estado} | ProID={c_pro_id}")
