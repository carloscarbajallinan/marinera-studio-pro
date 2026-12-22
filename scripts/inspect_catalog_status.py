import subprocess
import json
from collections import Counter

def check():
    cmd = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Drive_V2!A1:Z1000', '--json']
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    if res.returncode != 0:
        print("Error running gsheets:", res.stderr)
        return
    data = json.loads(res.stdout)
    headers = data[0]
    print("Total rows:", len(data) - 1)
    print("Headers:", headers)
    
    estado_idx = headers.index('Estado') if 'Estado' in headers else -1
    print(f"Estado column index: {estado_idx}")
    
    counts = Counter()
    for r in data[1:]:
        val = r[estado_idx] if (estado_idx >= 0 and len(r) > estado_idx) else 'EMPTY'
        counts[val] += 1
    print("\nResumen por Estado:")
    for k, v in counts.most_common():
        print(f"  {k}: {v}")

if __name__ == "__main__":
    check()
