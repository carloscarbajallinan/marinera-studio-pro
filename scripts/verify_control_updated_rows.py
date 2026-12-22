import subprocess
import json
import sys
sys.stdout.reconfigure(encoding='utf-8')

rows = [39, 45, 159, 166, 207]
for r in rows:
    cmd = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', f'Control_Total_Fotos!A{r}:L{r}', '--json']
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    d = json.loads(res.stdout)
    print(f"Row {r}:", d[0])
