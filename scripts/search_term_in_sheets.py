import subprocess
import json

def search_sheet(tab, term):
    cmd = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', f'{tab}!A1:J870', '--json']
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    data = json.loads(res.stdout)
    print(f"\nBuscando '{term}' en {tab}:")
    for idx, r in enumerate(data[1:], start=2):
        row_str = " ".join([str(x) for x in r])
        if term.lower() in row_str.lower():
            print(f"  Fila {idx}: ID={r[0]} | Cat={r[1] if len(r)>1 else ''} | Name={r[2] if len(r)>2 else ''} | State={r[5] if len(r)>5 else ''}")

if __name__ == "__main__":
    search_sheet("Control_Total_Fotos", "Escapulario")
    search_sheet("Control_Total_Drive_V2", "Escapulario")
