"""
Prepara y descarga los 5 originales del Lote Diario 28 (IDs 837, 838, 840, 841, 842)
desde Google Drive hacia inputs/lote_28/, normalizando EXIF y RGB a JPEG.
"""

import subprocess
import time
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

STAGING_DIR = Path("inputs/lote_28")
STAGING_DIR.mkdir(parents=True, exist_ok=True)

CAT_TAFETA_CE = (
    "Fotos catalogo / Para ella / Falda / Falda Profesional / "
    "Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Color Entero"
)
PRO_FOLDER_TAFETA_CE = "1Mqxev1vGQDfcaNDoy6yKDtX_mBRjGyQO"

TARGETS = [
    {
        "ctrl_row": 838,
        "ctrl_id": "837",
        "orig_id": "14nbyzaIRRk4R_-moWohjySI6yERjyXyS",
        "orig_name": "16",
        "jpg_name": "837_Falda_Tafeta_Licrada_Color_Entero_16_orig.jpg",
        "pro_name": "837_Falda_Tafeta_Licrada_Color_Entero_16_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_TAFETA_CE,
        "cat": CAT_TAFETA_CE,
    },
    {
        "ctrl_row": 839,
        "ctrl_id": "838",
        "orig_id": "1JhHMjXIVieBh06fUUmr48NeKiyFxsouZ",
        "orig_name": "17",
        "jpg_name": "838_Falda_Tafeta_Licrada_Color_Entero_17_orig.jpg",
        "pro_name": "838_Falda_Tafeta_Licrada_Color_Entero_17_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_TAFETA_CE,
        "cat": CAT_TAFETA_CE,
    },
    {
        "ctrl_row": 841,
        "ctrl_id": "840",
        "orig_id": "11uxzt1wztt-8bKynbftEwbVxT8Edf5aE",
        "orig_name": "3",
        "jpg_name": "840_Falda_Tafeta_Licrada_Color_Entero_3_orig.jpg",
        "pro_name": "840_Falda_Tafeta_Licrada_Color_Entero_3_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_TAFETA_CE,
        "cat": CAT_TAFETA_CE,
    },
    {
        "ctrl_row": 842,
        "ctrl_id": "841",
        "orig_id": "1Lhg874aFdw-v1W6zekfBoHDIW57v3Y2u",
        "orig_name": "4",
        "jpg_name": "841_Falda_Tafeta_Licrada_Color_Entero_4_orig.jpg",
        "pro_name": "841_Falda_Tafeta_Licrada_Color_Entero_4_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_TAFETA_CE,
        "cat": CAT_TAFETA_CE,
    },
    {
        "ctrl_row": 843,
        "ctrl_id": "842",
        "orig_id": "156mwpS3h8n_6FTiZG8UsTuZ_zuDN1UYr",
        "orig_name": "5",
        "jpg_name": "842_Falda_Tafeta_Licrada_Color_Entero_5_orig.jpg",
        "pro_name": "842_Falda_Tafeta_Licrada_Color_Entero_5_PRO_v2.jpg",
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
    print("VERIFICANDO CARPETA PRO Y DESCARGANDO ORIGINALES PARA LOTE 28:")
    res = run_with_retry(["gdrive", "readonly", "ls", PRO_FOLDER_TAFETA_CE, "--json"])
    if res.returncode == 0:
        print(f"[FOLDER OK] {PRO_FOLDER_TAFETA_CE} -> {len(res.stdout.splitlines())} lines")
    else:
        print(f"[WARN] Folder check failed for {PRO_FOLDER_TAFETA_CE}: {res.stderr[:200]}")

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
