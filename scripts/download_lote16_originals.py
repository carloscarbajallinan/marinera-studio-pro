import json
import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_16")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 705,
        "ctrl_id": "704",
        "orig_id": "1RFjUgs9FqX2OnkXTOU6nxCsipA8Vt_7K",
        "orig_name": "506022568_683584097998439_5290839247550060621_n.jpg",
        "jpg_name": "704_Traje_Mochero_MCorta_Falda_2_Bobos_orig.jpg",
        "pro_name": "704_Traje_Mochero_MCorta_Falda_2_Bobos_PRO_v2.jpg",
        "pro_folder_id": "1uaATEq3hTstbMA_3x4zCNhqwbjxywYIl",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga corta falda 2 bobos",
    },
    {
        "ctrl_row": 722,
        "ctrl_id": "721",
        "orig_id": "11HcezMCT0CzE3YWNGSbWlRkSp6vSmuZe",
        "orig_name": "1",
        "jpg_name": "721_Traje_Mochero_MLarga_Bobo_Recogido_orig.jpg",
        "pro_name": "721_Traje_Mochero_MLarga_Bobo_Recogido_PRO_v2.jpg",
        "pro_folder_id": "1AuaaZM6gprBX59IXoT7hWh-lTqM0yUmu",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga Larga bobo recogido",
    },
    {
        "ctrl_row": 727,
        "ctrl_id": "726",
        "orig_id": "1waO4KguMeexdWlv12zJSL85s6kf5xfnZ",
        "orig_name": "1",
        "jpg_name": "726_Traje_Mochero_MLarga_Con_Bobos_orig.jpg",
        "pro_name": "726_Traje_Mochero_MLarga_Con_Bobos_PRO_v2.jpg",
        "pro_folder_id": "1TdEuCCk0AJapuE0Dbt358-VabVzw8MHU",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga larga con bobos",
    },
    {
        "ctrl_row": 742,
        "ctrl_id": "741",
        "orig_id": "11pjFJPFrFCYZvix4x7y4VYnxb00Y0o1e",
        "orig_name": "1",
        "jpg_name": "741_Traje_Mochero_MLarga_Sin_Bobos_orig.jpg",
        "pro_name": "741_Traje_Mochero_MLarga_Sin_Bobos_PRO_v2.jpg",
        "pro_folder_id": "1NbamZ01K-MrwyfMEEPYQ7zfkFZjDFPLk",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga larga sin bobos",
    },
    {
        "ctrl_row": 748,
        "ctrl_id": "747",
        "orig_id": "1eFlMz0-XNx8Yv6ibfQ6qZmQcF-dtOlAi",
        "orig_name": "1",
        "jpg_name": "747_Traje_Morrope_Lambayeque_Celeste_orig.jpg",
        "pro_name": "747_Traje_Morrope_Lambayeque_Celeste_PRO_v2.jpg",
        "pro_folder_id": "1kCeYLgeLAkZDdWkgdzbzO5kUTCy7wY4G",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje Morrope / Traje Mórrope de Lambayeque Celeste",
    },
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 16:")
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
