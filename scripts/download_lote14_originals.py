import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_14")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 629,
        "ctrl_id": "628",
        "orig_id": "1OOYkFH3jr0ed9JwpXmqoz16PCAldX9Zx",
        "orig_name": "1",
        "jpg_name": "628_Traje_Bordado_Tafeta_M34_Cola_Bordada_orig.jpg",
        "pro_name": "628_Traje_Bordado_Tafeta_M34_Cola_Bordada_PRO_v2.jpg",
        "pro_folder_id": "1rkQDuztZBD-NTuV5ykDQ4_yp1jIl5kix",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga 3/4 con cola bordada",
    },
    {
        "ctrl_row": 636,
        "ctrl_id": "635",
        "orig_id": "1nbe_rW0qcYkA_5QFkyATjhn2sl6Fdaqe",
        "orig_name": "1",
        "jpg_name": "635_Traje_Bordado_Tafeta_M34_Flores_Celeste_orig.jpg",
        "pro_name": "635_Traje_Bordado_Tafeta_M34_Flores_Celeste_PRO_v2.jpg",
        "pro_folder_id": "15VvX6DL2KS2UN6eGxcq4zmbD2T114b6K",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga 3/4 Flores Celeste",
    },
    {
        "ctrl_row": 644,
        "ctrl_id": "643",
        "orig_id": "1TnlUwsZfsGT_29BCroBzYsHJcxV7QM85",
        "orig_name": "1",
        "jpg_name": "643_Traje_Bordado_Tafeta_M34_Flores_Rosadas_orig.jpg",
        "pro_name": "643_Traje_Bordado_Tafeta_M34_Flores_Rosadas_PRO_v2.jpg",
        "pro_folder_id": "1bnmjk6eaFav0RUiPAYPvdJ3nfMK4QvbL",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga 3/4 Flores Rosadas",
    },
    {
        "ctrl_row": 650,
        "ctrl_id": "649",
        "orig_id": "1VIv4x2jIUI2-Cv4Ay4NLMiHqPiKA_p1O",
        "orig_name": "1",
        "jpg_name": "649_Traje_Bordado_Tafeta_MLarga_Escote_Fucsia_orig.jpg",
        "pro_name": "649_Traje_Bordado_Tafeta_MLarga_Escote_Fucsia_PRO_v2.jpg",
        "pro_folder_id": "1xU74OJyd-LDWUs_O_x0vq55YLikN_1KJ",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga Larga Escote Fucsia",
    },
    {
        "ctrl_row": 656,
        "ctrl_id": "655",
        "orig_id": "1rBz1KxUCt-yFvugOg0zwks-mvFm7vzRC",
        "orig_name": "1",
        "jpg_name": "655_Traje_Bordado_Tafeta_MLarga_Escote_Monocromatico_orig.jpg",
        "pro_name": "655_Traje_Bordado_Tafeta_MLarga_Escote_Monocromatico_PRO_v2.jpg",
        "pro_folder_id": "1WV-k8e8KkEaPwDndewTiTZMyvQcu5cdb",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga Larga Escote Monocromático",
    },
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 14:")
for t in targets:
    chk = subprocess.run(["gdrive", "readonly", "ls", t["pro_folder_id"], "--json"], capture_output=True, text=True, shell=True)
    if chk.returncode != 0:
        print(f"[WARN] Folder check failed for {t['ctrl_id']} ({t['pro_folder_id']}): {chk.stderr}")
    else:
        items = chk.stdout.strip()
        print(f"[FOLDER OK] {t['ctrl_id']} -> {t['pro_folder_id']} | existing items: {items}")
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
