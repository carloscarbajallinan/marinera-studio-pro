import json
import subprocess

cmd_ctrl = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A1:I220', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
data_ctrl = json.loads(res_ctrl.stdout)

def print_range(start_row, end_row):
    print(f"\n--- Filas {start_row} a {end_row} ---")
    for r_idx in range(start_row, end_row + 1):
        if r_idx <= len(data_ctrl):
            r = data_ctrl[r_idx - 1]
            print(f"Fila {r_idx}: ID={r[0] if len(r)>0 else ''} | Cat={r[1] if len(r)>1 else ''} | Name={r[2] if len(r)>2 else ''} | OrigID={r[3] if len(r)>3 else ''} | Estado={r[5] if len(r)>5 else ''} | ProName={r[7] if len(r)>7 else ''}")

print_range(38, 48)
print_range(155, 170)
print_range(205, 215)
