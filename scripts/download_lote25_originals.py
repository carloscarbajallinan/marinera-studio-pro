"""
Prepara y descarga los 5 originales del Lote Diario 25 (IDs 819, 820, 821, 824, 825)
desde Google Drive hacia inputs/lote_25/, normalizando EXIF y RGB a JPEG.
"""

import subprocess
import time
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

STAGING_DIR = Path("inputs/lote_25")
STAGING_DIR.mkdir(parents=True, exist_ok=True)

CAT_SHANTUNG_2C = (
    "Fotos catalogo / Para ella / Falda / Falda Profesional / "
    "Falda Profesional Recogida / Falda shantung / Falda Shantung de Dos Colores"
)
PRO_FOLDER_ID = "103aB3T9cVVww3jJZiZmbGI4e0dV0x_Fk"

TARGETS = [
    {
        "ctrl_row": 820,
        "ctrl_id": "819",
        "orig_id": "1tN0MQBx1iDM-QX1sZ28GEZEamFLC6Oy4",
        "orig_name": "10",
        "jpg_name": "819_Falda_Shantung_Dos_Colores_10_orig.jpg",
        "pro_name": "819_Falda_Shantung_Dos_Colores_10_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_ID,
        "cat": CAT_SHANTUNG_2C,
    },
    {
        "ctrl_row": 821,
        "ctrl_id": "820",
        "orig_id": "13y5U3PWUUlV-qitPtZn0Ij4WJaJJIZ-0",
        "orig_name": "11",
        "jpg_name": "820_Falda_Shantung_Dos_Colores_11_orig.jpg",
        "pro_name": "820_Falda_Shantung_Dos_Colores_11_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_ID,
        "cat": CAT_SHANTUNG_2C,
    },
    {
        "ctrl_row": 822,
        "ctrl_id": "821",
        "orig_id": "12UhecpYb3QN0Lf5o02k8ea_oLm3y7SX-",
        "orig_name": "12",
        "jpg_name": "821_Falda_Shantung_Dos_Colores_12_orig.jpg",
        "pro_name": "821_Falda_Shantung_Dos_Colores_12_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_ID,
        "cat": CAT_SHANTUNG_2C,
    },
    {
        "ctrl_row": 825,
        "ctrl_id": "824",
        "orig_id": "1F9HcUFbcQ3tLPyXpCsC0mlw1rC1MR1AB",
        "orig_name": "4",
        "jpg_name": "824_Falda_Shantung_Dos_Colores_4_orig.jpg",
        "pro_name": "824_Falda_Shantung_Dos_Colores_4_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_ID,
        "cat": CAT_SHANTUNG_2C,
    },
    {
        "ctrl_row": 826,
        "ctrl_id": "825",
        "orig_id": "13EPzO3gyQTcW7t9pbRR1QfMtG2vEqpS5",
        "orig_name": "5",
        "jpg_name": "825_Falda_Shantung_Dos_Colores_5_orig.jpg",
        "pro_name": "825_Falda_Shantung_Dos_Colores_5_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_ID,
        "cat": CAT_SHANTUNG_2C,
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
    print("VERIFICANDO CARPETA PRO Y DESCARGANDO ORIGINALES PARA LOTE 25:")
    res = run_with_retry(["gdrive", "readonly", "ls", PRO_FOLDER_ID, "--json"])
    if res.returncode == 0:
        print(f"[FOLDER OK] {PRO_FOLDER_ID} -> {len(res.stdout.splitlines())} lines")
    else:
        print(f"[WARN] Folder check failed for {PRO_FOLDER_ID}: {res.stderr[:200]}")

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
