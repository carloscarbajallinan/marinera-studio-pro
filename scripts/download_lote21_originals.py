import subprocess
import time
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_21")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 801,
        "ctrl_id": "800",
        "orig_id": "1TY6M2MQz7Hxt20oclPtwRJM3fs21rekG",
        "orig_name": "IMG_2062.jpeg",
        "jpg_name": "800_Falda_Razo_Lila_Cinta_Morada_orig.jpg",
        "pro_name": "800_Falda_Razo_Lila_Cinta_Morada_PRO_v2.jpg",
        "pro_folder_id": "1Ms9UB_mJr1qmfDTe1cMLH370VYxVsbcR",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Lila con cinta morada / Para sacar el color",
    },
    {
        "ctrl_row": 802,
        "ctrl_id": "801",
        "orig_id": "1AdcOpHGrWoK8IHKEMv9wY8_RNlXWVLOP",
        "orig_name": "7a6a5b16-527d-46b7-b456-e3bbb23f154e.JPG",
        "jpg_name": "801_Falda_Razo_Morada_Cinta_Blanca_orig.jpg",
        "pro_name": "801_Falda_Razo_Morada_Cinta_Blanca_PRO_v2.jpg",
        "pro_folder_id": "1PXMYtjrOpxmEJT7REUAN5Wx6mgjIM0Jn",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Morada con cinta blanca / Para sacar el color",
    },
    {
        "ctrl_row": 803,
        "ctrl_id": "802",
        "orig_id": "1pZRCYDUp5KnnuvwpPV6SFqfP2JjsQUCn",
        "orig_name": "9e0ebb61-122c-455e-ac7f-6d748ed9e52c.jpg",
        "jpg_name": "802_Falda_Razo_Rojo_Cinta_Blanca_orig.jpg",
        "pro_name": "802_Falda_Razo_Rojo_Cinta_Blanca_PRO_v2.jpg",
        "pro_folder_id": "12L2nNGUqNkBuHdBPm928sWZ3oiHDKIC-",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rojo con cinta blanca / Para sacar el color",
    },
    {
        "ctrl_row": 807,
        "ctrl_id": "806",
        "orig_id": "1rOxm_w92gwOEVQQ8h3gRlgBW6fJ6UNMz",
        "orig_name": "96A4FECF-1659-4761-8269-83127F836B05_1_201_a.jpeg",
        "jpg_name": "806_Falda_Razo_Rosada_Cinta_Blanca_orig.jpg",
        "pro_name": "806_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "pro_folder_id": "1X_438yydZPI4tEL10GcJGyrCnsT6zvP4",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rosada con cinta blanca / Para sacar el color",
    },
    {
        "ctrl_row": 812,
        "ctrl_id": "811",
        "orig_id": "1CbtmNxQcyorxv_Uzq03sPsF8lOcMfLbV",
        "orig_name": "WhatsApp Image 2026-06-25 at 8.16.37 PM.jpeg",
        "jpg_name": "811_Falda_Razo_Turquesa_Cinta_Blanca_orig.jpg",
        "pro_name": "811_Falda_Razo_Turquesa_Cinta_Blanca_PRO_v2.jpg",
        "pro_folder_id": "1DIzH2aAJMT4BZEa1chHQtwMFW6y4_q-n",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Turquesa con cinta blanca / Para sacar el color",
    },
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 21:")
checked_folders = set()
for t in targets:
    if t["pro_folder_id"] not in checked_folders:
        chk = subprocess.run(["gdrive", "readonly", "ls", t["pro_folder_id"], "--json"], capture_output=True, text=True, shell=True)
        if chk.returncode != 0:
            print(f"[WARN] Folder check failed for {t['ctrl_id']} ({t['pro_folder_id']}): {chk.stderr}")
        else:
            print(f"[FOLDER OK] {t['pro_folder_id']} -> items: {chk.stdout.strip()}")
        checked_folders.add(t["pro_folder_id"])
        time.sleep(1.0)

    raw_path = staging_dir / f"{t['ctrl_id']}_raw"
    jpg_path = staging_dir / t["jpg_name"]
    if not raw_path.exists() or raw_path.stat().st_size == 0:
        for attempt in range(3):
            cmd = ["gdrive", "readonly", "download", t["orig_id"], "--out", str(raw_path)]
            res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
            if raw_path.exists() and raw_path.stat().st_size > 0:
                break
            print(f"[RETRY {attempt+1}] download {t['ctrl_id']}: {res.stdout} {res.stderr}")
            time.sleep(3)
    if not raw_path.exists() or raw_path.stat().st_size == 0:
        print(f"[ERROR] No se pudo descargar {t['ctrl_id']}")
        continue

    if not jpg_path.exists() or jpg_path.stat().st_size == 0:
        im = Image.open(raw_path)
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.save(jpg_path, "JPEG", quality=95)
    else:
        im = Image.open(jpg_path)
    print(f"[OK] {t['jpg_name']} | {im.size[0]}x{im.size[1]} | {jpg_path.stat().st_size / 1024:.1f} KB")
    time.sleep(0.5)
