import subprocess
import json
from pathlib import Path

def analyze_v2():
    v2_dir = Path("v2_corregidas")
    local_files = list(v2_dir.glob("*.*"))
    print(f"Total archivos en v2_corregidas local: {len(local_files)}")
    for f in local_files:
        print(f"  {f.name} ({f.stat().st_size / 1024:.1f} KB)")

    # Read PENDIENTES_POR_CORRECCION
    cmd = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'PENDIENTES_POR_CORRECCION!A1:J200', '--json']
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    if res.returncode == 0:
        data = json.loads(res.stdout)
        headers = data[0]
        print("\nHeaders de PENDIENTES_POR_CORRECCION:", headers)
        statuses = {}
        for r in data[1:]:
            estado = r[8] if len(r) > 8 else "SIN_ESTADO"
            propuesta = r[9] if len(r) > 9 else ""
            statuses[estado] = statuses.get(estado, 0) + 1
        print("Estados en PENDIENTES_POR_CORRECCION:", statuses)

if __name__ == "__main__":
    analyze_v2()
