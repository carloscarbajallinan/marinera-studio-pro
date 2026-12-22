import json
import subprocess
from collections import Counter

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

print("=" * 65)
print("1. VERIFICACIÓN EN REGISTRO_IMAGENES_CREADAS (Filas 52-56):")
print("=" * 65)
cmd_reg = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Registro_Imagenes_Creadas!A52:O56', '--value-render-option', 'FORMULA', '--json']
res_reg = subprocess.run(cmd_reg, capture_output=True, text=True, shell=True)
data_reg = json.loads(res_reg.stdout)

for idx, r in enumerate(data_reg, start=52):
    id_val = r[0] if len(r) > 0 else ""
    fecha = r[1] if len(r) > 1 else ""
    pro_name = r[5] if len(r) > 5 else ""
    pro_id = r[6] if len(r) > 6 else ""
    pro_link = r[7] if len(r) > 7 else ""
    estado = r[11] if len(r) > 11 else ""
    v_orig = r[13] if len(r) > 13 else ""
    v_pro = r[14] if len(r) > 14 else ""
    print(f"Fila {idx}: ID={id_val} | Fecha={fecha} | ProName={pro_name} | ProID={pro_id} | Estado={estado}")
    print(f"   Link={pro_link} | VistaOrig={v_orig[:35]}... | VistaPro={v_pro[:35]}...")

print("\n" + "=" * 65)
print("2. VERIFICACIÓN EN CONTROL_TOTAL_FOTOS (Filas 449, 454, 459, 479, 487):")
print("=" * 65)

for r_idx in [449, 454, 459, 479, 487]:
    cmd_ctrl = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, f'Control_Total_Fotos!A{r_idx}:M{r_idx}', '--value-render-option', 'FORMULA', '--json']
    res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
    data_ctrl = json.loads(res_ctrl.stdout)
    if data_ctrl:
        r = data_ctrl[0]
        c_id = r[0] if len(r) > 0 else ""
        c_estado = r[5] if len(r) > 5 else ""
        c_pro_name = r[7] if len(r) > 7 else ""
        c_pro_id = r[8] if len(r) > 8 else ""
        c_pro_link = r[9] if len(r) > 9 else ""
        c_v_orig = r[11] if len(r) > 11 else ""
        c_v_pro = r[12] if len(r) > 12 else ""
        print(f"Fila {r_idx}: ID={c_id} | Estado={c_estado} | ProName={c_pro_name} | ProID={c_pro_id}")
        print(f"   Link={c_pro_link} | VistaOrig={c_v_orig[:35]}... | VistaPro={c_v_pro[:35]}...")

print("\n" + "=" * 65)
print("3. AVANCE ACUMULADO DEL CATÁLOGO (Control_Total_Fotos):")
print("=" * 65)
cmd_all = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:F1000', '--json']
res_all = subprocess.run(cmd_all, capture_output=True, text=True, shell=True)
all_data = json.loads(res_all.stdout)
counts = Counter(r[5] if len(r) > 5 else "EMPTY" for r in all_data[1:])
total = len(all_data) - 1
done = counts.get("COMPLETADO", 0) + counts.get("APROBADO_OFICIAL", 0)
print(f"Total registros: {total}")
print(f"Desglose: {dict(counts)}")
print(f"Total procesadas aprobadas/completadas: {done}/{total} ({done/total*100:.2f}%)")
