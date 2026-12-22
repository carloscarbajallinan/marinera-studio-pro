import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_13")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 606,
        "ctrl_id": "605",
        "orig_id": "1MORUybPGYxou3AfRiLaiLw7aJztc8Cd9",
        "orig_name": "1",
        "jpg_name": "605_Traje_Bruselas_MLarga_Transparencia_Rojo_Dorado_orig.jpg",
        "pro_name": "605_Traje_Bruselas_MLarga_Transparencia_Rojo_Dorado_PRO_v2.jpg",
        "pro_folder_id": "1Kc6Tw_wL95XXvZd3CayQFGgbls_Ukqsx",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga transparencia rojo con dorado",
    },
    {
        "ctrl_row": 611,
        "ctrl_id": "610",
        "orig_id": "1TxXeyk3JvedXImoRFDxlByC_bFEgerFm",
        "orig_name": "1",
        "jpg_name": "610_Traje_Bruselas_MLarga_Turquesa_Encaje_orig.jpg",
        "pro_name": "610_Traje_Bruselas_MLarga_Turquesa_Encaje_PRO_v2.jpg",
        "pro_folder_id": "15-doJqEhJPZeZpdKevPHUydL7sGhizk5",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga turquesa con encaje",
    },
    {
        "ctrl_row": 616,
        "ctrl_id": "615",
        "orig_id": "1Fs_oh8EjSfPZ_XD5WmDKcg3DcyntMzWD",
        "orig_name": "1",
        "jpg_name": "615_Traje_Bordado_Shantung_M34_Naranja_orig.jpg",
        "pro_name": "615_Traje_Bordado_Shantung_M34_Naranja_PRO_v2.jpg",
        "pro_folder_id": "1i4_c3_aBGBMuDHMUl3iZWMKYlp19HBAt",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Shantung Manga 3/4 naranja",
    },
    {
        "ctrl_row": 620,
        "ctrl_id": "619",
        "orig_id": "1827dwp-8z1mPr1bslXaxwQcvRZpPjPyj",
        "orig_name": "1",
        "jpg_name": "619_Traje_Bordado_Shantung_MLarga_Perla_orig.jpg",
        "pro_name": "619_Traje_Bordado_Shantung_MLarga_Perla_PRO_v2.jpg",
        "pro_folder_id": "1nN2GgY-06-GjxBznQ1UXnjxEkhPmgljH",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Shantung Manga Larga perla",
    },
    {
        "ctrl_row": 624,
        "ctrl_id": "623",
        "orig_id": "1BBIZeoV941GXF-bCIOI62wha-Mu0gGrB",
        "orig_name": "1",
        "jpg_name": "623_Traje_Bordado_Shantung_MLarga_Perla_Semicalado_orig.jpg",
        "pro_name": "623_Traje_Bordado_Shantung_MLarga_Perla_Semicalado_PRO_v2.jpg",
        "pro_folder_id": "1QHJ6XSK1rVZ17S8q8ecWHY1G7tAgsVd2",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Shantung Manga Larga perla semicalado",
    },
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 13:")
for t in targets:
    chk = subprocess.run(["gdrive", "readonly", "info", t["pro_folder_id"], "--json"], capture_output=True, text=True, shell=True)
    if chk.returncode != 0:
        print(f"[WARN] Folder check failed for {t['ctrl_id']} ({t['pro_folder_id']}): {chk.stderr}")
    else:
        print(f"[FOLDER OK] {t['ctrl_id']} -> {t['pro_folder_id']}")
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
