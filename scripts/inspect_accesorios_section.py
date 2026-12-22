import subprocess
import json

cmd = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A800:J867', '--json']
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
data = json.loads(res.stdout)
for idx, r in enumerate(data, start=800):
    c_id = r[0] if len(r) > 0 else ""
    c_cat = r[1] if len(r) > 1 else ""
    c_orig_name = r[2] if len(r) > 2 else ""
    c_orig_id = r[3] if len(r) > 3 else ""
    c_estado = r[5] if len(r) > 5 else ""
    pro_name = r[7] if len(r) > 7 else ""
    print(f"Row {idx}: ID={c_id} | Cat={c_cat[-40:]} | Name={c_orig_name} | State={c_estado} | PRO={pro_name}")
