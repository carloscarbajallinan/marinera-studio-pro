import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

print("--- REGISTRO_IMAGENES_CREADAS ---")
cmd = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A1:O50', '--json']
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
if res.returncode == 0 and res.stdout.strip():
    data = json.loads(res.stdout)
    print(f"Total rows in read range: {len(data)}")
    for i, r in enumerate(data):
        if r and any(r):
            print(f"Row {i+1}: ID={r[0] if len(r)>0 else ''} | Fecha={r[1] if len(r)>1 else ''} | Orig={r[3] if len(r)>3 else ''} | Pro={r[5] if len(r)>5 else ''}")
else:
    print("Error reading Registro_Imagenes_Creadas:", res.stderr)

print("\n--- RESUMEN EN CONTROL_TOTAL_FOTOS ---")
cmd2 = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!F1:F100', '--json']
res2 = subprocess.run(cmd2, capture_output=True, text=True, shell=True)
if res2.returncode == 0 and res2.stdout.strip():
    data2 = json.loads(res2.stdout)
    completados = [i+1 for i, r in enumerate(data2) if r and r[0] == 'COMPLETADO']
    print(f"Completados en las primeras 100 filas: {len(completados)} filas ({completados})")
