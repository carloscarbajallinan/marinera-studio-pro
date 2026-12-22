import json
import subprocess

cmd_ctrl = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A1:I867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
data_ctrl = json.loads(res_ctrl.stdout)

rechazados = []
pendientes = []
for idx, r in enumerate(data_ctrl[1:], start=2):
    estado = r[5] if len(r)>5 else ""
    cat = r[1] if len(r)>1 else ""
    name = r[2] if len(r)>2 else ""
    orig_id = r[3] if len(r)>3 else ""
    pro_name = r[7] if len(r)>7 else ""
    if estado == "RECHAZADO_QA":
        rechazados.append((idx, r[0], cat, name, orig_id, pro_name))
    elif estado == "PENDIENTE":
        pendientes.append((idx, r[0], cat, name, orig_id, pro_name))

print(f"Total RECHAZADO_QA: {len(rechazados)}")
for r in rechazados:
    print(f"  Row {r[0]} | ID={r[1]} | Cat={r[2]} | Name={r[3]} | OrigID={r[4]} | ProName={r[5]}")

print(f"\nTotal PENDIENTES: {len(pendientes)}")
print("First 15 pendientes:")
for p in pendientes[:15]:
    print(f"  Row {p[0]} | ID={p[1]} | Cat={p[2]} | Name={p[3]} | OrigID={p[4]}")
