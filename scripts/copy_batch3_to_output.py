import os
import shutil
from pathlib import Path
from PIL import Image

brain_dir = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\46947e94-0a8c-4404-b436-63d0c8865ed4")
dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
dest_dir.mkdir(parents=True, exist_ok=True)

targets = [
    ("faja", "3_1_faja_de_hilo_marinera_PRO_v2.jpg"),
    ("leche", "3_1_Manto_de_leche_PRO_v2.jpg"),
    ("tocado", "3_1_Tocado_Latex_Pedreria_PRO_v2.jpg"),
    ("collar", "4_1_collar_filigrana_PRO_v2.jpg"),
    ("pava", "4_1_Manto_Pava_Bordado_PRO_v2.jpg")
]

brain_files = list(brain_dir.glob("*.jpg"))
print(f"Total jpgs en brain: {len(brain_files)}")

copied_count = 0
for kw, target_name in targets:
    matched = None
    for f in brain_files:
        if kw in f.name.lower():
            matched = f
            break
    if matched:
        dst = dest_dir / target_name
        shutil.copy2(matched, dst)
        im = Image.open(dst)
        sz = dst.stat().st_size / 1024
        print(f"[COPIADO] {target_name} <- {matched.name} ({im.size[0]}x{im.size[1]} | {sz:.1f} KB)")
        copied_count += 1
    else:
        print(f"[ESPERANDO] {target_name} ({kw})")

print(f"\nEstado: {copied_count} de 5 copiados.")
