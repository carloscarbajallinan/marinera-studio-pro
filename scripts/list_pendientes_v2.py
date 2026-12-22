import subprocess
import json

cmd = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'PENDIENTES_POR_CORRECCION!A1:J200', '--json']
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
data = json.loads(res.stdout)
headers = data[0]

pendientes_v2 = []
for idx, r in enumerate(data[1:], start=2):
    estado = r[8] if len(r) > 8 else ""
    if estado == "PENDIENTE GENERAR V2":
        pendientes_v2.append((idx, r))

print(f"Total en 'PENDIENTE GENERAR V2': {len(pendientes_v2)}")
for idx, r in pendientes_v2[:10]:
    c_id = r[1] if len(r)>1 else ""
    cat = r[2] if len(r)>2 else ""
    prod = r[3] if len(r)>3 else ""
    foto = r[4] if len(r)>4 else ""
    motivo = r[6] if len(r)>6 else ""
    pauta = r[7] if len(r)>7 else ""
    print(f"Row {idx}: ID={c_id} | Cat={cat} | Foto={foto} | Motivo={motivo}")
