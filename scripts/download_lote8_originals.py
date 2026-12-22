import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_8")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 449,
        "ctrl_id": "448",
        "orig_id": "18z6VK2jXM4sS2k12cQHHrD0pQaMZ-h2B",
        "orig_name": "1",
        "jpg_name": "448_Falda_Razo_Vino_cinta_perla_orig.jpg",
        "pro_name": "448_Falda_Razo_Vino_cinta_perla_PRO_v2.jpg",
        "pro_folder_id": "1kSrBvxcaXLEqWRfnV_w0tCvCFpYr-5bM",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Vino con cinta perla"
    },
    {
        "ctrl_row": 454,
        "ctrl_id": "453",
        "orig_id": "1CdnPdLXhU2EcWPOhaG_bRtpz-0hCFcCA",
        "orig_name": "1",
        "jpg_name": "453_Falda_Razo_Vino_Entero_orig.jpg",
        "pro_name": "453_Falda_Razo_Vino_Entero_PRO_v2.jpg",
        "pro_folder_id": "1i7Bia3te3sZ8aVZgBrsTOY3l6bZCV7W4",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Vino Entero"
    },
    {
        "ctrl_row": 459,
        "ctrl_id": "458",
        "orig_id": "1oPJrqpg-xw4AFIKuOrhMsoZCFut3NU5D",
        "orig_name": "1",
        "jpg_name": "458_Falda_Prof_Bruselas_orig.jpg",
        "pro_name": "458_Falda_Prof_Bruselas_PRO_v2.jpg",
        "pro_folder_id": "1BGUgEuzC3npQsdPDIRzmBts4hFtvSve9",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle de Aplicación de Bruselas"
    },
    {
        "ctrl_row": 479,
        "ctrl_id": "478",
        "orig_id": "1T5FBFxBib_F3MQptFgPZ75YBS6YEoS5a",
        "orig_name": "1",
        "jpg_name": "478_Falda_Prof_Vipiur_orig.jpg",
        "pro_name": "478_Falda_Prof_Vipiur_PRO_v2.jpg",
        "pro_folder_id": "1szH4ES3tPsI6Kpo8IlJXiUJVRwqBMH5y",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle de Aplicación de Vipiur"
    },
    {
        "ctrl_row": 487,
        "ctrl_id": "486",
        "orig_id": "1a9nX_ClkuCdtKdAWIoP_AZrh2J-dTOaw",
        "orig_name": "1",
        "jpg_name": "486_Falda_Prof_Bobo_Bordado_orig.jpg",
        "pro_name": "486_Falda_Prof_Bobo_Bordado_PRO_v2.jpg",
        "pro_folder_id": "1vwtKmzJEiwxnuWzaN5guUAOax5NBdx3f",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle en bobo bordado"
    }
]

print("DESCARGANDO Y CONVIRTIENDO ORIGINALES DE DRIVE PARA LOTE 8:")
for t in targets:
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
