import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_11")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 558,
        "ctrl_id": "557",
        "orig_id": "1_H9vCVd1KqDWCEn3In1TSpLO8dAuTgqo",
        "orig_name": "1",
        "jpg_name": "557_Traje_Bruselas_M34_Celeste_Rosado_orig.jpg",
        "pro_name": "557_Traje_Bruselas_M34_Celeste_Rosado_PRO_v2.jpg",
        "pro_folder_id": "1wbfYjwq0lJK8iEAYYHbPAfyPB6Rz31On",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga 3/4 celeste con rosado"
    },
    {
        "ctrl_row": 563,
        "ctrl_id": "562",
        "orig_id": "1js0azLeuhtf-g--Hi_EV-NACZonsRwXk",
        "orig_name": "1",
        "jpg_name": "562_Traje_Bruselas_M34_Rojo_orig.jpg",
        "pro_name": "562_Traje_Bruselas_M34_Rojo_PRO_v2.jpg",
        "pro_folder_id": "1xgNPt9CAjVZG30Eeq5bNaR05ZeM7Ngvr",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga 3/4 rojo"
    },
    {
        "ctrl_row": 568,
        "ctrl_id": "567",
        "orig_id": "1mTmjnSl_Wo1FlSlOIx2oMvyId0JOEjbT",
        "orig_name": "1",
        "jpg_name": "567_Traje_Bruselas_MLarga_Azul_Marino_Beige_orig.jpg",
        "pro_name": "567_Traje_Bruselas_MLarga_Azul_Marino_Beige_PRO_v2.jpg",
        "pro_folder_id": "1HOj1DoXanMbY67b1rzaHMnsfg0FOx7oC",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga azul marino con beige"
    },
    {
        "ctrl_row": 571,
        "ctrl_id": "570",
        "orig_id": "1iwvFCJQvZ3ord3CTl2BLG7XQDSMUhhhC",
        "orig_name": "1",
        "jpg_name": "570_Traje_Bruselas_MLarga_Barnie_Encaje_orig.jpg",
        "pro_name": "570_Traje_Bruselas_MLarga_Barnie_Encaje_PRO_v2.jpg",
        "pro_folder_id": "1WGKCuMfjqMFyqY7JSiS3N2dwV_jOEosi",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga barnie con encaje"
    },
    {
        "ctrl_row": 577,
        "ctrl_id": "576",
        "orig_id": "19MMEI5ajBDPiZp6nMxgbRQOfBGMCvmFy",
        "orig_name": "1",
        "jpg_name": "576_Traje_Bruselas_MLarga_Celeste_Encaje_orig.jpg",
        "pro_name": "576_Traje_Bruselas_MLarga_Celeste_Encaje_PRO_v2.jpg",
        "pro_folder_id": "1g2iyGpT5-SnEUmhpB1fRVqdlMoRGoK5D",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga celeste con encaje"
    }
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 11:")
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
