import subprocess
import time
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_20")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 815,
        "ctrl_id": "814",
        "orig_id": "18Y1w6ZoUkMIUdxPHh682-n1cpwYMCRhq",
        "orig_name": "3",
        "jpg_name": "814_Falda_Shantung_Color_Entero_3_orig.jpg",
        "pro_name": "814_Falda_Shantung_Color_Entero_3_PRO_v2.jpg",
        "pro_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
    },
    {
        "ctrl_row": 824,
        "ctrl_id": "823",
        "orig_id": "1985antxlMUTj6Fh0LbTiH_gR8CD8_ZUI",
        "orig_name": "3",
        "jpg_name": "823_Falda_Shantung_Dos_Colores_3_orig.jpg",
        "pro_name": "823_Falda_Shantung_Dos_Colores_3_PRO_v2.jpg",
        "pro_folder_id": "103aB3T9cVVww3jJZiZmbGI4e0dV0x_Fk",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Dos Colores",
    },
    {
        "ctrl_row": 865,
        "ctrl_id": "864",
        "orig_id": "1qKmaCv7OsSJANaMumN_AFm_ejA-PqktC",
        "orig_name": "1 kit de adulta",
        "jpg_name": "864_Kit_Marinera_Hilo_1_kit_adulta_orig.jpg",
        "pro_name": "864_Kit_Marinera_Hilo_1_kit_adulta_PRO_v2.jpg",
        "pro_folder_id": "1idpX2qsWpIkZIitOqNGx5AQFJsSMxAMr",
        "cat": "Fotos catalogo / Para ella / Accesorios / Tocados / Kit de marinera / Kit de hilo",
    },
    {
        "ctrl_row": 866,
        "ctrl_id": "865",
        "orig_id": "1OIM-aYy22HgXJT51lbLtUcd4aXWhI47j",
        "orig_name": "2 kit de niña",
        "jpg_name": "865_Kit_Marinera_Lana_2_kit_nina_orig.jpg",
        "pro_name": "865_Kit_Marinera_Lana_2_kit_nina_PRO_v2.jpg",
        "pro_folder_id": "13Ad5j8dH4BS5wMWiaqYs4IAeLGthSWQp",
        "cat": "Fotos catalogo / Para ella / Accesorios / Tocados / Kit de marinera / Kit de lana",
    },
    {
        "ctrl_row": 867,
        "ctrl_id": "866",
        "orig_id": "1UhwZCjkDCKBXtuBAvUz08tqkDQ2zSr7g",
        "orig_name": "1 kit de adulta",
        "jpg_name": "866_Kit_Marinera_Lana_1_kit_adulta_orig.jpg",
        "pro_name": "866_Kit_Marinera_Lana_1_kit_adulta_PRO_v2.jpg",
        "pro_folder_id": "13Ad5j8dH4BS5wMWiaqYs4IAeLGthSWQp",
        "cat": "Fotos catalogo / Para ella / Accesorios / Tocados / Kit de marinera / Kit de lana",
    },
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 20:")
checked_folders = set()
for t in targets:
    if t["pro_folder_id"] not in checked_folders:
        chk = subprocess.run(["gdrive", "readonly", "ls", t["pro_folder_id"], "--json"], capture_output=True, text=True, shell=True)
        if chk.returncode != 0:
            print(f"[WARN] Folder check failed for {t['ctrl_id']} ({t['pro_folder_id']}): {chk.stderr}")
        else:
            print(f"[FOLDER OK] {t['pro_folder_id']} -> items: {chk.stdout.strip()}")
        checked_folders.add(t["pro_folder_id"])
        time.sleep(1.5)

    raw_path = staging_dir / f"{t['ctrl_id']}_raw"
    jpg_path = staging_dir / t["jpg_name"]
    if not raw_path.exists() or raw_path.stat().st_size == 0:
        for attempt in range(3):
            cmd = ["gdrive", "readonly", "download", t["orig_id"], "--out", str(raw_path)]
            res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
            if raw_path.exists() and raw_path.stat().st_size > 0:
                break
            print(f"[RETRY {attempt+1}] download {t['ctrl_id']}: {res.stdout} {res.stderr}")
            time.sleep(4)
    if not raw_path.exists() or raw_path.stat().st_size == 0:
        print(f"[ERROR] No se pudo descargar {t['ctrl_id']}")
        continue

    if not jpg_path.exists() or jpg_path.stat().st_size == 0:
        im = Image.open(raw_path)
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.save(jpg_path, "JPEG", quality=95)
    else:
        im = Image.open(jpg_path)
    print(f"[OK] {t['jpg_name']} | {im.size[0]}x{im.size[1]} | {jpg_path.stat().st_size / 1024:.1f} KB")
    time.sleep(1)
