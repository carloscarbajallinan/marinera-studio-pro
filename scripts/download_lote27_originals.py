"""
Prepara y descarga los 5 originales del Lote Diario 27 (IDs 832, 833, 834, 835, 836)
desde Google Drive hacia inputs/lote_27/, normalizando EXIF y RGB a JPEG.
"""

import subprocess
import time
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

STAGING_DIR = Path("inputs/lote_27")
STAGING_DIR.mkdir(parents=True, exist_ok=True)

CAT_TAFETA_CE = (
    "Fotos catalogo / Para ella / Falda / Falda Profesional / "
    "Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Color Entero"
)
PRO_FOLDER_TAFETA_CE = "1Mqxev1vGQDfcaNDoy6yKDtX_mBRjGyQO"

TARGETS = [
    {
        "ctrl_row": 833,
        "ctrl_id": "832",
        "orig_id": "1I4Le5W9PUeuNtmBRcDG5IP1msE3JBqVG",
        "orig_name": "11",
        "jpg_name": "832_Falda_Tafeta_Licrada_Color_Entero_11_orig.jpg",
        "pro_name": "832_Falda_Tafeta_Licrada_Color_Entero_11_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_TAFETA_CE,
        "cat": CAT_TAFETA_CE,
    },
    {
        "ctrl_row": 834,
        "ctrl_id": "833",
        "orig_id": "1oJ9EIjVS3ekrNrBkBO0THM0M3OsjKn04",
        "orig_name": "12",
        "jpg_name": "833_Falda_Tafeta_Licrada_Color_Entero_12_orig.jpg",
        "pro_name": "833_Falda_Tafeta_Licrada_Color_Entero_12_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_TAFETA_CE,
        "cat": CAT_TAFETA_CE,
    },
    {
        "ctrl_row": 835,
        "ctrl_id": "834",
        "orig_id": "14dmqRoro9-qbsgrfke5nGvUBnVUyggHH",
        "orig_name": "13",
        "jpg_name": "834_Falda_Tafeta_Licrada_Color_Entero_13_orig.jpg",
        "pro_name": "834_Falda_Tafeta_Licrada_Color_Entero_13_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_TAFETA_CE,
        "cat": CAT_TAFETA_CE,
    },
    {
        "ctrl_row": 836,
        "ctrl_id": "835",
        "orig_id": "16luaVAX8PGN6kiPnQJwJzfeL-EsqSign",
        "orig_name": "14",
        "jpg_name": "835_Falda_Tafeta_Licrada_Color_Entero_14_orig.jpg",
        "pro_name": "835_Falda_Tafeta_Licrada_Color_Entero_14_PRO_v2.jpg",
        "pro_folder_id": PRO_FOLDER_TAFETA_CE,
        "cat": CAT_TAFETA_CE,
    },
    {
        "ctrl_row": 837,
        "ctrl_id": "836",
        "orig_id": "14XcC4zKHkhBQSOQRerxgpK9V6xpMFIta",
        "orig_name": "15",
        "jpg_name": "836_Falda_Tafeta_Licrada_Color_Entero_15_orig.jpg",
        "pro_name": "836_Falda_Tafeta_Licrada_Color_Entero_15_PRO_v2.jpg",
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
    print("VERIFICANDO CARPETA PRO Y DESCARGANDO ORIGINALES PARA LOTE 27:")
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
