"""
Prepara y descarga los 5 originales del Lote Diario 24 (IDs 809, 810, 815, 816, 817)
desde Google Drive hacia inputs/lote_24/, normalizando EXIF y RGB a JPEG.
"""

import subprocess
import time
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

STAGING_DIR = Path("inputs/lote_24")
STAGING_DIR.mkdir(parents=True, exist_ok=True)

TARGETS = [
    {
        "ctrl_row": 810,
        "ctrl_id": "809",
        "orig_id": "1E56b8iD5nOyIGxHlvUlEzcu1XctKmnXK",
        "orig_name": "f5fbdee5-7561-4cc3-a48e-05d48bd3046e.jpg",
        "jpg_name": "809_Falda_Razo_Rosada_Cinta_Blanca_orig.jpg",
        "pro_name": "809_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "pro_folder_id": "1X_438yydZPI4tEL10GcJGyrCnsT6zvP4",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rosada con cinta blanca / Para sacar el color",
    },
    {
        "ctrl_row": 811,
        "ctrl_id": "810",
        "orig_id": "1JFUHesJtXxlLPH2ybz05_uVnXT-3fbxf",
        "orig_name": "WhatsApp Image 2026-06-25 at 8.15.08 PM.jpeg",
        "jpg_name": "810_Falda_Razo_Rosada_Cinta_Blanca_orig.jpg",
        "pro_name": "810_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "pro_folder_id": "1X_438yydZPI4tEL10GcJGyrCnsT6zvP4",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rosada con cinta blanca / Para sacar el color",
    },
    {
        "ctrl_row": 816,
        "ctrl_id": "815",
        "orig_id": "1uRQCyIpoZWb3tXyln1TAMFZOpvZtuL5i",
        "orig_name": "4",
        "jpg_name": "815_Falda_Shantung_Color_Entero_4_orig.jpg",
        "pro_name": "815_Falda_Shantung_Color_Entero_4_PRO_v2.jpg",
        "pro_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
    },
    {
        "ctrl_row": 817,
        "ctrl_id": "816",
        "orig_id": "1xT6y5zDaHsSno1XA_lsfCjSJPdABqv7l",
        "orig_name": "5",
        "jpg_name": "816_Falda_Shantung_Color_Entero_5_orig.jpg",
        "pro_name": "816_Falda_Shantung_Color_Entero_5_PRO_v2.jpg",
        "pro_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
    },
    {
        "ctrl_row": 818,
        "ctrl_id": "817",
        "orig_id": "1RjJ38pGnvG22HcJVBAZtAfSIsCn-TeLP",
        "orig_name": "6",
        "jpg_name": "817_Falda_Shantung_Color_Entero_6_orig.jpg",
        "pro_name": "817_Falda_Shantung_Color_Entero_6_PRO_v2.jpg",
        "pro_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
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
    print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 24:")
    checked = set()
    for t in TARGETS:
        fid = t["pro_folder_id"]
        if fid not in checked:
            res = run_with_retry(["gdrive", "readonly", "ls", fid, "--json"])
            if res.returncode == 0:
                print(f"[FOLDER OK] {fid} -> {len(res.stdout.splitlines())} lines")
            else:
                print(f"[WARN] Folder check failed for {fid}: {res.stderr[:200]}")
            checked.add(fid)
            time.sleep(1.0)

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
        time.sleep(1.0)


if __name__ == "__main__":
    main()
