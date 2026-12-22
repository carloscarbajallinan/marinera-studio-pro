import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

staging_dir = Path("inputs/lote_15")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {
        "ctrl_row": 671,
        "ctrl_id": "670",
        "orig_id": "10UUcKAaLBY2w__om_PPQtU2_CajQyfMa",
        "orig_name": "1",
        "jpg_name": "670_Traje_Bordado_Tafeta_MLarga_Escote_Rosado_orig.jpg",
        "pro_name": "670_Traje_Bordado_Tafeta_MLarga_Escote_Rosado_PRO_v2.jpg",
        "pro_folder_id": "1DnYj5SYFpcPdD3-YAAH3POcMrFuCwaK-",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga Larga Escote Rosado",
    },
    {
        "ctrl_row": 675,
        "ctrl_id": "674",
        "orig_id": "1coPxw0Qsnqobq9kC548refwcZ4_ND2Km",
        "orig_name": "1",
        "jpg_name": "674_Traje_Bordado_Tafeta_MLarga_Flores_Laterales_orig.jpg",
        "pro_name": "674_Traje_Bordado_Tafeta_MLarga_Flores_Laterales_PRO_v2.jpg",
        "pro_folder_id": "1EnEKjtu1kZ-HKVH5FEerITXoa1WKhe_5",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga Larga Flores Laterales",
    },
    {
        "ctrl_row": 685,
        "ctrl_id": "684",
        "orig_id": "1fX9NT7hLDqB21laKhnuwbInbV6yCgumw",
        "orig_name": "1",
        "jpg_name": "684_Traje_Bordado_Tafeta_MLarga_Morado_Fucsia_orig.jpg",
        "pro_name": "684_Traje_Bordado_Tafeta_MLarga_Morado_Fucsia_PRO_v2.jpg",
        "pro_folder_id": "1FrHhs2xnXsKpG6ZeCT1eDo612V5N-jNG",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga Larga Morado Fucsia",
    },
    {
        "ctrl_row": 689,
        "ctrl_id": "688",
        "orig_id": "1X8hw5xn9fa-9C7zvAujPOSM_XUhjXtUs",
        "orig_name": "02190BA3-8247-4C3E-A84B-C5E6FD082D5A_1_102_o.jpeg",
        "jpg_name": "688_Traje_Mochero_M34_Sin_Bobos_orig.jpg",
        "pro_name": "688_Traje_Mochero_M34_Sin_Bobos_PRO_v2.jpg",
        "pro_folder_id": "1rwg90vs_GgFI67rkifU0yjyOj4i2oJIR",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga 3/4 sin bobos",
    },
    {
        "ctrl_row": 700,
        "ctrl_id": "699",
        "orig_id": "1E5STV-XkHFSFAZlGD1bHD3uEum7IgtLk",
        "orig_name": "IMG_6405.JPG",
        "jpg_name": "699_Traje_Mochero_MCorta_Falda_1_Bobo_orig.jpg",
        "pro_name": "699_Traje_Mochero_MCorta_Falda_1_Bobo_PRO_v2.jpg",
        "pro_folder_id": "19B6PJT1LpNplWlCCC6m3M2i1JNZN0YZF",
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga corta falda 1 bobos",
    },
]

print("VERIFICANDO CARPETAS PRO Y DESCARGANDO ORIGINALES PARA LOTE 15:")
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
