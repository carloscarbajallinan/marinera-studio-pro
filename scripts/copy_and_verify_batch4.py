import shutil
from pathlib import Path
from PIL import Image

brain_dir = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\9751f4d4-b6b3-42ff-beb3-8586b2918e44")
output_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
output_dir.mkdir(parents=True, exist_ok=True)

mappings = [
    ("3_2_manto_de_leche", "3_2_Manto_de_leche_PRO_v2.jpg"),
    ("4_1_tocado_latex_pedreria", "4_1_Tocado_Latex_Pedreria_PRO_v2.jpg"),
    ("4_2_collar_filigrana", "4_2_collar_filigrana_PRO_v2.jpg"),
    ("5_1_manto_de_leche", "5_1_MANTO_DE_LECHE_PRO_v2.jpg"),
    ("5_1_tocado_latex_pedreria", "5_1_Tocado_Latex_Pedreria_PRO_v2.jpg")
]

brain_files = list(brain_dir.glob("*.jpg"))
print(f"Total jpgs in brain dir: {len(brain_files)}")

for prefix, target_name in mappings:
    matches = [f for f in brain_files if prefix in f.name.lower()]
    if not matches:
        print(f"[ERROR] No matches for prefix: {prefix}")
        continue
    # Pick the latest match if multiple
    selected = max(matches, key=lambda x: x.stat().st_mtime)
    dest_path = output_dir / target_name
    shutil.copy2(selected, dest_path)
    im = Image.open(dest_path)
    sz_kb = dest_path.stat().st_size / 1024
    print(f"[OK] {target_name} <- {selected.name} | Res: {im.size} | Mode: {im.mode} | Weight: {sz_kb:.1f} KB")
