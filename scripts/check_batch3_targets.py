import subprocess
import json
from pathlib import Path

target_candidates = [
    "3.1 Manto de leche.jpg",
    "3.1 Tocado Látex con Pedrería para Marinera.jpg",
    "4.1 Manto de Pava bordado.jpg",
    "4.1 Tocado Látex con Pedrería.jpg",
    "4.1 collar.jpg"
]

src_dir = Path(r"C:\Users\LENOVO\Pictures\Marinera Power\fotos creadas")
for name in target_candidates:
    p = src_dir / name
    if not p.exists():
        # try ascii/latin variation
        for f in src_dir.iterdir():
            if name.lower().replace("á", "a") in f.name.lower().replace("á", "a"):
                p = f
                break
    print(f"File: {name} -> Exists: {p.exists()} ({p.stat().st_size/1024:.1f} KB if p.exists() else 0)")

# Search Drive tree or Control_Total_Fotos for corresponding categories and folder IDs
cmd_ctrl = ['gsheets', 'readonly', 'read', '1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8', 'Control_Total_Fotos!A1:J867', '--json']
res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
data_ctrl = json.loads(res_ctrl.stdout)

# Search drive_origin_tree.json or pro_folder_map_complete.json
with open("scripts/drive_origin_tree.json", "r", encoding="utf-8") as f:
    drive_origin = json.load(f)

print(f"\nTotal origin folders in drive_origin_tree: {len(drive_origin)}")

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

print(f"Total pro folder mappings: {len(pro_map)}")
