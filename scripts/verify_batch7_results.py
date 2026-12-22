import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

print("=" * 65)
print("1. VERIFICACIÓN EN REGISTRO_IMAGENES_CREADAS (Filas 47-51):")
print("=" * 65)
cmd_reg = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A47:O51', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
data_reg = json.loads(res_reg.stdout)

for idx, r in enumerate(data_reg, start=47):
    id_val = r[0] if len(r) > 0 else ""
    fecha = r[1] if len(r) > 1 else ""
    cat = r[2] if len(r) > 2 else ""
    orig_name = r[3] if len(r) > 3 else ""
    pro_name = r[5] if len(r) > 5 else ""
    pro_id = r[6] if len(r) > 6 else ""
    estado = r[11] if len(r) > 11 else ""
    print(f"Fila {idx}: ID={id_val} | Fecha={fecha} | ProName={pro_name} | ProID={pro_id} | Estado={estado}")

print("\n" + "=" * 65)
print("2. VERIFICACIÓN EN CONTROL_TOTAL_FOTOS (Filas 403, 409, 428, 433, 441):")
print("=" * 65)

for r_idx in [403, 409, 428, 433, 441]:
    cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, f'Control_Total_Fotos!A{r_idx}:L{r_idx}', '--json']
    res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
    data_ctrl = json.loads(res_ctrl.stdout)
    if data_ctrl:
        r = data_ctrl[0]
        c_id = r[0] if len(r) > 0 else ""
        c_name = r[2] if len(r) > 2 else ""
        c_estado = r[5] if len(r) > 5 else ""
        c_pro_name = r[6] if len(r) > 6 else ""
        c_pro_id = r[7] if len(r) > 7 else ""
        c_pro_link = r[8] if len(r) > 8 else ""
        print(f"Fila {r_idx}: ID={c_id} | OrigName={c_name} | Estado={c_estado} | ProName={c_pro_name} | ProID={c_pro_id}")
