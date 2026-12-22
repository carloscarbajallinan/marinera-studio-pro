"""
Prepara y descarga los 5 originales del Lote Diario 26 (IDs 826, 827, 828, 829, 831)
desde Google Drive hacia inputs/lote_26/, normalizando EXIF y RGB a JPEG.
"""

import subprocess
import time
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

STAGING_DIR = Path("inputs/lote_26")
STAGING_DIR.mkdir(parents=True, exist_ok=True)

CAT_SHANTUNG_2C = (
    "Fotos catalogo / Para ella / Falda / Falda Profesional / "
    "Falda Profesional Recogida / Falda shantung / Falda Shantung de Dos Colores"
)
PRO_FOLDER_SHANTUNG_2C = "103aB3T9cVVww3jJZiZmbGI4e0dV0x_Fk"

CAT_TAFETA_CE = (
    "Fotos catalogo / Para ella / Falda / Falda Profesional / "
    "Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Color Entero"
)
PRO_FOLDER_TAFETA_CE = "1Mqxev1vGQDfcaNDoy6yKDtX_mBRjGyQO"

TARGETS = [
    {
        "ctrl_row": 827,
        "ctrl_id": "826",
        "orig_id": "1DYpASPqUX_ZWwPT2JJeYF9qinj5P1P46",
        "orig_name": "6",
        "jpg_name": "826_Falda_Shantung_Dos_Colores_6_orig.jpg",
        "pro_name": "826_Falda_Shantung_Dos_Colores_6_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_SHANTUNG_2C,
        "cat": CAT_SHANTUNG_2C,
    },
    {
        "ctrl_row": 828,
        "ctrl_id": "827",
        "orig_id": "11USmUmb7WUx42IqhmGmG1DFIufO1O6Ac",
        "orig_name": "7",
        "jpg_name": "827_Falda_Shantung_Dos_Colores_7_orig.jpg",
        "pro_name": "827_Falda_Shantung_Dos_Colores_7_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_SHANTUNG_2C,
        "cat": CAT_SHANTUNG_2C,
    },
    {
        "ctrl_row": 829,
        "ctrl_id": "828",
        "orig_id": "1McZPGeINqlIaBM9k1rsIub_TCu38c89F",
        "orig_name": "8",
        "jpg_name": "828_Falda_Shantung_Dos_Colores_8_orig.jpg",
        "pro_name": "828_Falda_Shantung_Dos_Colores_8_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_SHANTUNG_2C,
        "cat": CAT_SHANTUNG_2C,
    },
    {
        "ctrl_row": 830,
        "ctrl_id": "829",
        "orig_id": "1A9ZScbyv57TqSGPxThOjnbSrc2cFSD24",
        "orig_name": "9",
        "jpg_name": "829_Falda_Shantung_Dos_Colores_9_orig.jpg",
        "pro_name": "829_Falda_Shantung_Dos_Colores_9_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_SHANTUNG_2C,
        "cat": CAT_SHANTUNG_2C,
    },
    {
        "ctrl_row": 832,
        "ctrl_id": "831",
        "orig_id": "17lFYzTTpjAAKadfn58SWq9RZs6fD1YSj",
        "orig_name": "10",
        "jpg_name": "831_Falda_Tafeta_Licrada_Color_Entero_10_orig.jpg",
        "pro_name": "831_Falda_Tafeta_Licrada_Color_Entero_10_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_TAFETA_CE,
        "cat": CAT_TAFETA_CE,
    },
]


def run_with_retry(cmd: list[str], max_attempts: int = 5, wait_s: int = 12) -> subprocess.CompletedProcess:
    for attempt in range(1, max_attempts + 1):
        res = subprocess.run(cmd, capture_output=True, text=True, shell=False)
        if res.returncode == 0:
            return res
        err = (res.stdout + "\n" + res.stderr).strip()
        print(f"  [RETRY {attempt}/{max_attempts}] {' '.join(cmd[:4])}: {err[:220]}")
        if attempt < max_attempts:
            time.sleep(wait_s)
    return res


def main() -> None:
    print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 26:")
    for fid in (PRO_FOLDER_SHANTUNG_2C, PRO_FOLDER_TAFETA_CE):
        res = run_with_retry(["gdrive", "readonly", "ls", fid, "--json"])
        if res.returncode == 0:
            print(f"[FOLDER OK] {fid} -> {len(res.stdout.splitlines())} lines")
        else:
            print(f"[WARN] Folder check failed for {fid}: {res.stderr[:200]}")

    for t in TARGETS:
        raw_path = STAGING_DIR / f"{t['ctrl_id']}_raw"
        jpg_path = STAGING_DIR / t["jpg_name"]
        if not raw_path.exists() or raw_path.stat().st_size == 0:
            for attempt in range(1, 6):
                res = subprocess.run(
                    ["gdrive", "readonly", "download", t["orig_id"], "--out", str(raw_path)],
                    capture_output=True,
                    text=True,
                    shell=False,
                )
                if raw_path.exists() and raw_path.stat().st_size > 0:
                    break
                print(f"  [RETRY {attempt}/5] download {t['ctrl_id']}: {res.stdout} {res.stderr[:200]}")
                time.sleep(12)

        if not raw_path.exists() or raw_path.stat().st_size == 0:
            print(f"[ERROR] No se pudo descargar {t['ctrl_id']}")
            continue

        if not jpg_path.exists() or jpg_path.stat().st_size == 0:
            im = Image.open(raw_path)
            exif = im.info.get("exif")
            icc = im.info.get("icc_profile")
            im = ImageOps.exif_transpose(im).convert("RGB")
            save_kwargs = {"quality": 95}
            if exif:
                save_kwargs["exif"] = exif
            if icc:
                save_kwargs["icc_profile"] = icc
            im.save(jpg_path, "JPEG", **save_kwargs)
        else:
            im = Image.open(jpg_path)

        print(f"[OK] {t['jpg_name']} | {im.size[0]}x{im.size[1]} | {jpg_path.stat().st_size / 1024:.1f} KB")
        time.sleep(1.5)


if __name__ == "__main__":
    main()
