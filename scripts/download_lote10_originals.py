import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_10")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 520,
        "ctrl_id": "519",
        "orig_id": "11Iixt-8g0lYYdFE6-gMMu3qcy3TQZqQY",
        "orig_name": "1",
        "jpg_name": "519_Falda_Prof_Tableada_Shantung_orig.jpg",
        "pro_name": "519_Falda_Prof_Tableada_Shantung_PRO_v2.jpg",
        "pro_folder_id": "1yhM2FPsCMgbb6WS3veFTmkunqupXcWnh",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Tableada / Falda Profesional Tableada Shantung"
    },
    {
        "ctrl_row": 523,
        "ctrl_id": "522",
        "orig_id": "1dsf6m5-FWDG4YOzy6UwbVTbeXDYtDxMk",
        "orig_name": "1",
        "jpg_name": "522_Falda_Prof_Tableada_Tafeta_Licrada_orig.jpg",
        "pro_name": "522_Falda_Prof_Tableada_Tafeta_Licrada_PRO_v2.jpg",
        "pro_folder_id": "1I4n83K8xohtRuOHZdyOmCM49vjnVxw-5",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Tableada / Falda Profesional Tableada Tafeta Licrada"
    },
    {
        "ctrl_row": 537,
        "ctrl_id": "536",
        "orig_id": "1h5nS9PMp_JZS-ifp93aEfVp7VOkiWPbG",
        "orig_name": "1",
        "jpg_name": "536_Traje_Bruselas_M34_Azul_Electrico_Dorado_orig.jpg",
        "pro_name": "536_Traje_Bruselas_M34_Azul_Electrico_Dorado_PRO_v2.jpg",
        "pro_folder_id": "1XefUX6hYRHwH7VzCCGZIH7cnOmop3XR2",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga 3/4 azul electrico con dorado"
    },
    {
        "ctrl_row": 548,
        "ctrl_id": "547",
        "orig_id": "1PSE_kvXpCY7KSOOsfTed06HimY0CeuVq",
        "orig_name": "1",
        "jpg_name": "547_Traje_Bruselas_M34_Azul_Marino_Beach_orig.jpg",
        "pro_name": "547_Traje_Bruselas_M34_Azul_Marino_Beach_PRO_v2.jpg",
        "pro_folder_id": "1l-TiN3eQpUg6juQLvGvgYNxZ_pGjwUpc",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga 3/4 azul marino con beach"
    },
    {
        "ctrl_row": 554,
        "ctrl_id": "553",
        "orig_id": "1Nv8q9Z5HPeJ_1E4sjgzsuULPCSyqP-Wx",
        "orig_name": "1",
        "jpg_name": "553_Traje_Bruselas_M34_Blanco_orig.jpg",
        "pro_name": "553_Traje_Bruselas_M34_Blanco_PRO_v2.jpg",
        "pro_folder_id": "1tTJF45DVKM8WQUvryl4CkNA7kSZFKSqy",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga 3/4 blanco"
    }
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 10:")
for t in targets:
    chk = subprocess.run(["gdrive", "readonly", "info", t["pro_folder_id"], "--json"], capture_output=True, text=True, shell=True)
    if chk.returncode != 0:
        print(f"[WARN] Folder check failed for {t['ctrl_id']} ({t['pro_folder_id']}): {chk.stderr}")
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
