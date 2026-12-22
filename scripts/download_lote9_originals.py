import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_9")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 494,
        "ctrl_id": "493",
        "orig_id": "1GwLqs929_bzsRO8vjUpJwdbFKeU5cFQ8",
        "orig_name": "1",
        "jpg_name": "493_Falda_Prof_Bobo_Blonda_orig.jpg",
        "pro_name": "493_Falda_Prof_Bobo_Blonda_PRO_v2.jpg",
        "pro_folder_id": "1JL1LSeYGT4LMbVhj17GkKoJKVSsJip3S",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle en bobo de blonda"
    },
    {
        "ctrl_row": 496,
        "ctrl_id": "495",
        "orig_id": "182f7dLi45eF9zLXBVVMj4t1mJq84ph2R",
        "orig_name": "1",
        "jpg_name": "495_Falda_Prof_Bobo_Transparencia_3D_orig.jpg",
        "pro_name": "495_Falda_Prof_Bobo_Transparencia_3D_PRO_v2.jpg",
        "pro_folder_id": "1dZylMy06PS3S_sMCVhH8wY5pV53lG3R4",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle en bobo de transparencia en 3D"
    },
    {
        "ctrl_row": 499,
        "ctrl_id": "498",
        "orig_id": "1v91Epe23Wu34jJSFKwzPTrAM5uFpXloF",
        "orig_name": "1",
        "jpg_name": "498_Falda_Prof_Bobo_Recogido_orig.jpg",
        "pro_name": "498_Falda_Prof_Bobo_Recogido_PRO_v2.jpg",
        "pro_folder_id": "1js69QPD4OjhbMpVa-5RTdWL-Ypn3SZqn",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle en bobo recogido"
    },
    {
        "ctrl_row": 505,
        "ctrl_id": "504",
        "orig_id": "180gX04PtvX3IHurv2YuO6G0PYYpX564N",
        "orig_name": "1",
        "jpg_name": "504_Falda_Prof_Superior_Trenzado_orig.jpg",
        "pro_name": "504_Falda_Prof_Superior_Trenzado_PRO_v2.jpg",
        "pro_folder_id": "1W4jon6wkMSVDpK5jj3bLNp5yFCvjpa6y",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle Superior Trenzado"
    },
    {
        "ctrl_row": 513,
        "ctrl_id": "512",
        "orig_id": "1zzaLt2hu8aXhzy1D8SsY58g71ccpDHes",
        "orig_name": "foto portada coleccion",
        "jpg_name": "512_Falda_Tafeta_Licrada_orig.jpg",
        "pro_name": "512_Falda_Tafeta_Licrada_PRO_v2.jpg",
        "pro_folder_id": "1Fh6AqoiIrkD2K9ZoxdtJdaXPRcxwTI0-",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda Tafeta Licrada"
    },
    {
        "ctrl_row": 514,
        "ctrl_id": "513",
        "orig_id": "1hZnQ2JwRzLXMHQfsy_XpewoPayXNJ_mW",
        "orig_name": "1",
        "jpg_name": "513_Falda_Prof_Tableada_Piel_Angel_orig.jpg",
        "pro_name": "513_Falda_Prof_Tableada_Piel_Angel_PRO_v2.jpg",
        "pro_folder_id": "1lYOqWTM5x0rU5Ku8aSPMmorRsZQmMML1",
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Tableada / Falda Profesional Tableada Piel de angel"
    }
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 9:")
for t in targets:
    # Verify folder exists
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
