import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_12")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 582,
        "ctrl_id": "581",
        "orig_id": "1OvVi1UclWEV2sESzcfT3qkN9rE_UXqeP",
        "orig_name": "1",
        "jpg_name": "581_Traje_Bruselas_MLarga_CuelloCerrado_Rojo_Dorado_orig.jpg",
        "pro_name": "581_Traje_Bruselas_MLarga_CuelloCerrado_Rojo_Dorado_PRO_v2.jpg",
        "pro_folder_id": "1oUThUyGG68dkQWGFfdV9xr8g_dY_Evm4",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga cuello cerrado rojo con dorado",
    },
    {
        "ctrl_row": 587,
        "ctrl_id": "586",
        "orig_id": "1R3gGQdqlaXroCORcvxX-CV6ijGqUxv2d",
        "orig_name": "1",
        "jpg_name": "586_Traje_Bruselas_MLarga_Fucsia_Dorado_orig.jpg",
        "pro_name": "586_Traje_Bruselas_MLarga_Fucsia_Dorado_PRO_v2.jpg",
        "pro_folder_id": "1QWUWvUDPO5X3zchHgxIrxUXLhBRMCOqJ",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga fucsia con dorado",
    },
    {
        "ctrl_row": 592,
        "ctrl_id": "591",
        "orig_id": "1KDqWFRWaoMDVb4muh5mnY3r2J5-ROziV",
        "orig_name": "1",
        "jpg_name": "591_Traje_Bruselas_MLarga_Fucsia_Encaje_orig.jpg",
        "pro_name": "591_Traje_Bruselas_MLarga_Fucsia_Encaje_PRO_v2.jpg",
        "pro_folder_id": "1wFs_EKXgkmuUv6mIyyFySF8hXZ8QF33s",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga fucsia con encaje",
    },
    {
        "ctrl_row": 597,
        "ctrl_id": "596",
        "orig_id": "1YoWfbsyO0s3tCWQMTtC46qzXg8WSAnk8",
        "orig_name": "1",
        "jpg_name": "596_Traje_Bruselas_MLarga_Morado_Encaje_orig.jpg",
        "pro_name": "596_Traje_Bruselas_MLarga_Morado_Encaje_PRO_v2.jpg",
        "pro_folder_id": "12ET_f9IeAsfjx7_SUtkNZ3wTvofor6BF",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga morado con encaje",
    },
    {
        "ctrl_row": 602,
        "ctrl_id": "601",
        "orig_id": "1AxW-befpjlsBfK3GsirMWVAFVsoNiNpz",
        "orig_name": "1",
        "jpg_name": "601_Traje_Bruselas_MLarga_Rosado_Encaje_orig.jpg",
        "pro_name": "601_Traje_Bruselas_MLarga_Rosado_Encaje_PRO_v2.jpg",
        "pro_folder_id": "1U0QAwnmP-H54iqtJhXsUQk9vCQLt84es",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga rosado con encaje",
    },
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 12:")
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
