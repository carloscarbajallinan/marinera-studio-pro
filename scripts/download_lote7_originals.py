import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_7")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 403,
        "ctrl_id": "402",
        "orig_id": "1e2Z6kinley797GCFbaO1x9wpW2-v-aKF",
        "orig_name": "1",
        "jpg_name": "402_Falda_Razo_Azul_Marino_cinta_blanca_orig.jpg",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Azul Marino con cinta blanca"
    },
    {
        "ctrl_row": 409,
        "ctrl_id": "408",
        "orig_id": "1hEBQYPHCc0LUebKRq_06148v4Ac0fBYC",
        "orig_name": "1",
        "jpg_name": "408_Falda_Razo_Azul_Marino_Entero_orig.jpg",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Azul Marino Entero"
    },
    {
        "ctrl_row": 428,
        "ctrl_id": "427",
        "orig_id": "1akVx_Jv256cBOh8-Hmze3sYHKqCyG9dt",
        "orig_name": "1",
        "jpg_name": "427_Falda_Razo_Negro_cinta_blanca_orig.jpg",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Negro con cinta blanca"
    },
    {
        "ctrl_row": 433,
        "ctrl_id": "432",
        "orig_id": "1QhHspUh_a-mCMRce6UeB8HapgFbhQkmc",
        "orig_name": "1",
        "jpg_name": "432_Falda_Razo_Negro_Entero_orig.jpg",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Negro entero"
    },
    {
        "ctrl_row": 441,
        "ctrl_id": "440",
        "orig_id": "1T8IuwHJ1cmnCVPcauIegc4AhlygId3wk",
        "orig_name": "1",
        "jpg_name": "440_Falda_Razo_Verde_Jade_cinta_blanca_orig.jpg",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Verde jade con cinta blanca"
    }
]

print("DESCARGANDO Y CONVIRTIENDO ORIGINALES DE DRIVE PARA LOTE 7:")
for t in targets:
    raw_path = staging_dir / f"{t['ctrl_id']}_raw.heic"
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
