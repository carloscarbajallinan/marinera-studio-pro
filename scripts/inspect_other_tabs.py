import subprocess
import json
from collections import Counter

def check_tab(tab_name):
    cmd = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', f'{tab_name}!A1:Z1000', '--json']
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    if res.returncode != 0:
        print(f"Error reading {tab_name}:", res.stderr)
        return
    data = json.loads(res.stdout)
    if not data:
        print(f"Tab {tab_name} is empty")
        return
    headers = data[0]
    print(f"\n--- TAB: {tab_name} ---")
    print("Total rows:", len(data) - 1)
    print("Headers:", headers[:10])

if __name__ == "__main__":
    check_tab("ENTREGA_OFICIAL_CLIENTE")
    check_tab("PENDIENTES_POR_CORRECCION")
    check_tab("Registro_Pruebas_Sandbox")
