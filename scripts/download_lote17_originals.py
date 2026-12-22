import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_17")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 753,
        "ctrl_id": "752",
        "orig_id": "1FKrL_lYWd7dBVF4ehkcVJeNe8Dxtfy1q",
        "orig_name": "1",
        "jpg_name": "752_Traje_Morrope_Lambayeque_Verde_orig.jpg",
        "pro_name": "752_Traje_Morrope_Lambayeque_Verde_PRO_v2.jpg",
        "pro_folder_id": "19CuuYaaL61J73NGDYPxsUhXJqFyn1uS1",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje Morrope / Traje Mórrope de Lambayeque Verde",
    },
    {
        "ctrl_row": 760,
        "ctrl_id": "759",
        "orig_id": "1djULJhg7VWC5ELntAJ8Hpclh31ojWzNU",
        "orig_name": "1",
        "jpg_name": "759_Traje_Piurano_Terciopelo_orig.jpg",
        "pro_name": "759_Traje_Piurano_Terciopelo_PRO_v2.jpg",
        "pro_folder_id": "1y7Y8q0bPwDy1xSSEnOxOM7fYe9MMOkDQ",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje piurano / Traje Piurano Tradicional de Terciopelo",
    },
    {
        "ctrl_row": 771,
        "ctrl_id": "770",
        "orig_id": "1jokzoNCk4oq0xp2dwgQSjd1XrsEGNlB4",
        "orig_name": "1",
        "jpg_name": "770_Traje_Piurano_Doble_Pasacintas_orig.jpg",
        "pro_name": "770_Traje_Piurano_Doble_Pasacintas_PRO_v2.jpg",
        "pro_folder_id": "1-sRnUIh4MhH7JP1RfioMXe-ywC70YAk1",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje piurano / Traje Piurano Tradicional Doble Pasacintas",
    },
    {
        "ctrl_row": 781,
        "ctrl_id": "780",
        "orig_id": "1XHEdO_J84x5XlvHZF8ZwXDBponF8guy-",
        "orig_name": "1",
        "jpg_name": "780_Blusa_Cola_Encaje_M34_Dos_Bobos_orig.jpg",
        "pro_name": "780_Blusa_Cola_Encaje_M34_Dos_Bobos_PRO_v2.jpg",
        "pro_folder_id": "1nQDLmltPqDqEVCrbrtrYQlBHRNphnZ9B",
        "cat": "Fotos catalogo / Para ella / Blusa / Elegante / Blusa con cola / Blusa con cola encaje / Manga 3/4 con dos bobos",
    },
    {
        "ctrl_row": 784,
        "ctrl_id": "783",
        "orig_id": "1XFIbANDgvXWXfwsA4v2PjMYYO7230Ah5",
        "orig_name": "1",
        "jpg_name": "783_Blusa_Cola_Encaje_MLarga_Transparencia_orig.jpg",
        "pro_name": "783_Blusa_Cola_Encaje_MLarga_Transparencia_PRO_v2.jpg",
        "pro_folder_id": "1eQXxXdGZ89vrjKTZtMuZmpnZq6bHASV6",
        "cat": "Fotos catalogo / Para ella / Blusa / Elegante / Blusa con cola / Blusa con cola encaje / Manga larga con transparencia",
    },
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 17:")
for t in targets:
    chk = subprocess.run(["gdrive", "readonly", "ls", t["pro_folder_id"], "--json"], capture_output=True, text=True, shell=True)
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
