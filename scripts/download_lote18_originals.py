import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_18")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 788,
        "ctrl_id": "787",
        "orig_id": "1vNOUuQ8nwY6OqmHuw2oov3XiTfyk5l8q",
        "orig_name": "1",
        "jpg_name": "787_Blusa_Piurana_Pasacintas_Turquesa_Fucsia_orig.jpg",
        "pro_name": "787_Blusa_Piurana_Pasacintas_Turquesa_Fucsia_PRO_v2.jpg",
        "pro_folder_id": "18wsEH75n9g1dGLx6x6uaZzyjsYvs38hM",
        "cat": "Fotos catalogo / Para ella / Blusa / Tradicional / Blusa bordada / Blusa Piurana bordada con pasacintas / Blusa piurana bordada con pasacintas turquesa con fucsia",
    },
    {
        "ctrl_row": 792,
        "ctrl_id": "791",
        "orig_id": "1yMztALWYfMn4hN6mWniiLV7sqv6IL-tN",
        "orig_name": "1",
        "jpg_name": "791_Blusa_Piurana_Pasacintas_Uva_Lila_orig.jpg",
        "pro_name": "791_Blusa_Piurana_Pasacintas_Uva_Lila_PRO_v2.jpg",
        "pro_folder_id": "1fj4r5-D9Mdm86U9VkFRapzMmzgmzp0Zy",
        "cat": "Fotos catalogo / Para ella / Blusa / Tradicional / Blusa bordada / Blusa Piurana bordada con pasacintas / Blusa piurana bordada con pasacintas uva con lila",
    },
    {
        "ctrl_row": 796,
        "ctrl_id": "795",
        "orig_id": "1bQ8CSUtL0VmDebJ4vFkTavOCVlJTJQgl",
        "orig_name": "1f8f47ea-7187-45d6-b6ed-383bed8ee945.JPG",
        "jpg_name": "795_Falda_Razo_Azul_Electrico_Color_orig.jpg",
        "pro_name": "795_Falda_Razo_Azul_Electrico_Color_PRO_v2.jpg",
        "pro_folder_id": "1dSTjIUNxlhR_e8iJ521WIBKCmXZ4Fhl4",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Azul Eléctrico con cinta blanca / Para sacar el color",
    },
    {
        "ctrl_row": 798,
        "ctrl_id": "797",
        "orig_id": "1FlPaFq75Ak-ohsWIgOgLNoz-5gt0zrTf",
        "orig_name": "7a315567-541e-4841-ab62-4f08c6347a55.jpg",
        "jpg_name": "797_Falda_Razo_Coral_Color_orig.jpg",
        "pro_name": "797_Falda_Razo_Coral_Color_PRO_v2.jpg",
        "pro_folder_id": "11yYWt6FChmVGrjUFEQTLpu6aOWYGvIa5",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Coral con cinta blanca / Para sacar el color",
    },
    {
        "ctrl_row": 800,
        "ctrl_id": "799",
        "orig_id": "1FBUzbMWM6pP1YIut9OaIW__sKxyrmtH3",
        "orig_name": "EBA60401-86BD-4AED-9A7C-6B8A4250B499_1_201_a.heic",
        "jpg_name": "799_Falda_Razo_Fucsia_Color_orig.jpg",
        "pro_name": "799_Falda_Razo_Fucsia_Color_PRO_v2.jpg",
        "pro_folder_id": "1bdqy2xZ2gAy6d_SlOLLc46GrFz0aG9ud",
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Fucsia con cinta blanca / Para sacar el color",
    },
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 18:")
for t in targets:
    chk = subprocess.run(["gdrive", "readonly", "ls", t["pro_folder_id"], "--json"], capture_output=True, text=True, shell=True)
    if chk.returncode != 0:
        print(f"[WARN] Folder check failed for {t['ctrl_id']} ({t['pro_folder_id']}): {chk.stderr}")
    else:
        print(f"[FOLDER OK] {t['ctrl_id']} -> {t['pro_folder_id']} | items: {chk.stdout.strip()}")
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
