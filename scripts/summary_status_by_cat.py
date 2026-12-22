import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:L867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
ctrl_data = json.loads(res_ctrl.stdout)

# Check all categories in Control_Total_Fotos and their counts of PENDIENTE, APROBADO_OFICIAL, COMPLETADO, RECHAZADO_QA
from collections import defaultdict
status_by_cat = defaultdict(lambda: defaultdict(int))

for idx, r in enumerate(ctrl_data[1:], start=2):
    cat = r[1] if len(r)>1 else "Unknown"
    estado = r[5] if len(r)>5 else "EMPTY"
    status_by_cat[cat][estado] += 1

print("RESUMEN DE ESTADOS POR CATEGORÍA:")
for cat, stats in sorted(status_by_cat.items()):
    total = sum(stats.values())
    print(f"\n{cat} (Total: {total}):")
    for st, cnt in sorted(stats.items()):
        print(f"  - {st}: {cnt}")
