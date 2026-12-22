import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_19")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 814,
        "ctrl_id": "813",
        "orig_id": "1AqGrP_f-c2TG4Zi7XyZzLj0eC0vtXzLJ",
        "orig_name": "2",
        "jpg_name": "813_Falda_Shantung_Color_Entero_2_orig.jpg",
        "pro_name": "813_Falda_Shantung_Color_Entero_2_PRO_v2.jpg",
        "pro_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
    },
    {
        "ctrl_row": 823,
        "ctrl_id": "822",
        "orig_id": "1ZPu0c3ADH3HGTX5Is2z3nrc4JYHB2T_Z",
        "orig_name": "2",
        "jpg_name": "822_Falda_Shantung_Dos_Colores_2_orig.jpg",
        "pro_name": "822_Falda_Shantung_Dos_Colores_2_PRO_v2.jpg",
        "pro_folder_id": "103aB3T9cVVww3jJZiZmbGI4e0dV0x_Fk",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Dos Colores",
    },
    {
        "ctrl_row": 831,
        "ctrl_id": "830",
        "orig_id": "1WB62mdwmyuwXoICEEZnOQWMcyqfW29f_",
        "orig_name": "1",
        "jpg_name": "830_Falda_Tafeta_Licrada_Color_Entero_1_orig.jpg",
        "pro_name": "830_Falda_Tafeta_Licrada_Color_Entero_1_PRO_v2.jpg",
        "pro_folder_id": "1Mqxev1vGQDfcaNDoy6yKDtX_mBRjGyQO",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Color Entero",
    },
    {
        "ctrl_row": 840,
        "ctrl_id": "839",
        "orig_id": "18LtGA6Wz56hXwIoA7ZnGbR2FaFotFfhk",
        "orig_name": "2",
        "jpg_name": "839_Falda_Tafeta_Licrada_Color_Entero_2_orig.jpg",
        "pro_name": "839_Falda_Tafeta_Licrada_Color_Entero_2_PRO_v2.jpg",
        "pro_folder_id": "1Mqxev1vGQDfcaNDoy6yKDtX_mBRjGyQO",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Color Entero",
    },
    {
        "ctrl_row": 857,
        "ctrl_id": "856",
        "orig_id": "1CvhtgH1Z5XV-HLA-QTB3PG7iiqGNFqRo",
        "orig_name": "2",
        "jpg_name": "856_Falda_Tafeta_Licrada_Dos_Colores_2_orig.jpg",
        "pro_name": "856_Falda_Tafeta_Licrada_Dos_Colores_2_PRO_v2.jpg",
        "pro_folder_id": "1xQiCE7tOMCNNWotBv1p87O13Ao98wW_z",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Dos Colores",
    },
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 19:")
for t in targets:
    chk = subprocess.run(["gdrive", "readonly", "ls", t["pro_folder_id"], "--json"], capture_output=True, text=True, shell=True)
    if chk.returncode != 0:
        print(f"[WARN] Folder check failed for {t['ctrl_id']} ({t['pro_folder_id']}): {chk.stderr}")
    else:
        print(f"[FOLDER OK] {t['ctrl_id']} -> {t['pro_folder_id']} | items: {chk.stdout.strip()}")
    raw_path = staging_dir / f"{t['ctrl_id']}_raw"
    jpg_path = staging_dir / t["jpg_name"]
    if not raw_path.exists() or raw_path.stat().st_size == 0:
        cmd = ["gdrive", "readonly", "download", t["orig_id"], "--out", str(raw_path)]
        res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        if not raw_path.exists() or raw_path.stat().st_size == 0:
            print(f"[ERROR] No se pudo descargar {t['ctrl_id']}: {res.stdout} {res.stderr}")
            continue
    im = Image.open(raw_path)
    im = ImageOps.exif_transpose(im).convert("RGB")
    im.save(jpg_path, "JPEG", quality=95)
    print(f"[OK] {t['jpg_name']} | {im.size[0]}x{im.size[1]} | {jpg_path.stat().st_size / 1024:.1f} KB")
