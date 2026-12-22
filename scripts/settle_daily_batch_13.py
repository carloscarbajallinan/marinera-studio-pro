"""
Script de asentamiento y subida para el Lote Diario 13 de Marinera Power (28 de Noviembre 2026).
Cumple con las Fases 1, 2, 3 y 4 del Definition of Done (DoD) del Brand Book y Marinera Power Orchestrator.
"""

import os
import shutil
import subprocess
import json
import re
import time
from datetime import datetime
from pathlib import Path
from PIL import Image

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

DAILY_BATCH_13 = [
    {
        "id_reg": 76,
        "row_reg": 77,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga transparencia rojo con dorado",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga larga transparencia rojo con dorado_Pro",
        "orig_name": "1",
        "orig_id": "1MORUybPGYxou3AfRiLaiLw7aJztc8Cd9",
        "orig_link": "https://drive.google.com/file/d/1MORUybPGYxou3AfRiLaiLw7aJztc8Cd9/view",
        "pro_name": "605_Traje_Bruselas_MLarga_Transparencia_Rojo_Dorado_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\605_Traje_Bruselas_MLarga_Transparencia_Rojo_Dorado_PRO_v2.jpg",
        "drive_folder_id": "1Kc6Tw_wL95XXvZd3CayQFGgbls_Ukqsx",
        "obs": "Sujeto intacto maniquí crema con remate plano de madera, vestido rojo satinado escote corazón con encaje floral rojo 3D, mangas largas transparentes de encaje rojo, pretina con aplique floral crema/dorado, alforzas horizontales y guarda floral dorada sobre doble plisado rojo y filo dorado en fondo #E5E1DE",
        "control_row": 606,
        "source_brain_file": "605_traje_bruselas_mlarga_transparencia_rojo_dorado_pro_v2_fix_1795892891814.jpg",
    },
    {
        "id_reg": 77,
        "row_reg": 78,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga turquesa con encaje",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga larga turquesa con encaje_Pro",
        "orig_name": "1",
        "orig_id": "1TxXeyk3JvedXImoRFDxlByC_bFEgerFm",
        "orig_link": "https://drive.google.com/file/d/1TxXeyk3JvedXImoRFDxlByC_bFEgerFm/view",
        "pro_name": "610_Traje_Bruselas_MLarga_Turquesa_Encaje_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\610_Traje_Bruselas_MLarga_Turquesa_Encaje_PRO_v2.jpg",
        "drive_folder_id": "15-doJqEhJPZeZpdKevPHUydL7sGhizk5",
        "obs": "Sujeto intacto maniquí negro con remate y base circular de madera, vestido azul intenso satinado escote corazón con encaje floral en hombros, mangas con puños largos transparentes de encaje, pretina lisa y blonda ancha de encaje sobre plisado inferior en fondo #E5E1DE",
        "control_row": 611,
        "source_brain_file": "610_traje_bruselas_mlarga_turquesa_encaje_pro_v2_1795892851758.jpg",
    },
    {
        "id_reg": 78,
        "row_reg": 79,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Shantung Manga 3/4 naranja",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Shantung Manga 3/4 naranja_Pro",
        "orig_name": "1",
        "orig_id": "1Fs_oh8EjSfPZ_XD5WmDKcg3DcyntMzWD",
        "orig_link": "https://drive.google.com/file/d/1Fs_oh8EjSfPZ_XD5WmDKcg3DcyntMzWD/view",
        "pro_name": "615_Traje_Bordado_Shantung_M34_Naranja_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\615_Traje_Bordado_Shantung_M34_Naranja_PRO_v2.jpg",
        "drive_folder_id": "1i4_c3_aBGBMuDHMUl3iZWMKYlp19HBAt",
        "obs": "Sujeto intacto maniquí crema con remate alto de madera, blusa marfil shantung manga 3/4 con bordados florales naranja/ocre/oliva y escote ondeado, pretina y falda naranja quemado shantung con alforzas, bordados florales y plisado con filo crema en fondo #E5E1DE",
        "control_row": 616,
        "source_brain_file": "615_traje_bordado_shantung_m34_naranja_pro_v2_1795892819398.jpg",
    },
    {
        "id_reg": 79,
        "row_reg": 80,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Shantung Manga Larga perla",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Shantung Manga Larga perla_Pro",
        "orig_name": "1",
        "orig_id": "1827dwp-8z1mPr1bslXaxwQcvRZpPjPyj",
        "orig_link": "https://drive.google.com/file/d/1827dwp-8z1mPr1bslXaxwQcvRZpPjPyj/view",
        "pro_name": "619_Traje_Bordado_Shantung_MLarga_Perla_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\619_Traje_Bordado_Shantung_MLarga_Perla_PRO_v2.jpg",
        "drive_folder_id": "1nN2GgY-06-GjxBznQ1UXnjxEkhPmgljH",
        "obs": "Sujeto y encuadre original con falda desplegada hasta el borde izquierdo y corte superior del remate intactos, vestido shantung perla/marfil manga larga con bordados florales multicolores, trenzado naranja/blanco sobre amplio plisado y puntadas naranjas en el bajo sobre fondo #E5E1DE",
        "control_row": 620,
        "source_brain_file": "619_traje_bordado_shantung_mlarga_perla_pro_v2_1795892824703.jpg",
    },
    {
        "id_reg": 80,
        "row_reg": 81,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Shantung Manga Larga perla semicalado",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Shantung Manga Larga perla semicalado_Pro",
        "orig_name": "1",
        "orig_id": "1BBIZeoV941GXF-bCIOI62wha-Mu0gGrB",
        "orig_link": "https://drive.google.com/file/d/1BBIZeoV941GXF-bCIOI62wha-Mu0gGrB/view",
        "pro_name": "623_Traje_Bordado_Shantung_MLarga_Perla_Semicalado_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\623_Traje_Bordado_Shantung_MLarga_Perla_Semicalado_PRO_v2.jpg",
        "drive_folder_id": "1QHJ6XSK1rVZ17S8q8ecWHY1G7tAgsVd2",
        "obs": "Sujeto intacto maniquí crema con tapa plana y base circular de madera, vestido shantung perla/marfil manga larga con trabajo semicalado floral y de hojas sobre forro marfil, pretina lisa, filo ondeado rojo, plisado perla y borde inferior plisado rojo oscuro sobre fondo #E5E1DE",
        "control_row": 624,
        "source_brain_file": "623_traje_bordado_shantung_mlarga_perla_semicalado_pro_v2_fixed_1795892858421.jpg",
    },
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 13):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\58c63fee-b3a5-4e7d-ac74-61a5c80c902e")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_13:
        target_path = dest_dir / item["pro_name"]
        source_file = base_brain / item["source_brain_file"]

        if source_file.exists():
            shutil.copy2(source_file, target_path)
            print(f"[COPIADO] {item['pro_name']} <- {source_file.name}")

        if target_path.exists() and target_path.stat().st_size > 0:
            sz = target_path.stat().st_size / 1024
            im = Image.open(target_path)
            print(f"[OK] {item['pro_name']} -> {im.size[0]}x{im.size[1]} | {sz:.1f} KB")
        else:
            print(f"[ERROR] Archivo no encontrado: {item['pro_name']}")
            all_ok = False

    return all_ok


def upload_images_to_drive():
    print("\n" + "=" * 65)
    print("SUBIENDO IMÁGENES A GOOGLE DRIVE '_Pro':")
    print("=" * 65)
    for item in DAILY_BATCH_13:
        if item.get("pro_id"):
            print(f"[SKIP] Ya subido: {item['pro_name']} -> ID: {item['pro_id']}")
            continue
        full_p = os.path.join(os.getcwd(), item["local_path"])
        print(f"\nSubiendo {item['pro_name']} a carpeta Drive {item['drive_folder_id']}...")
        cmd = ["gdrive", "mutate", "upload", full_p, "--parent", item["drive_folder_id"]]
        for attempt in range(3):
            res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
            m = re.search(r"ID:\s*([a-zA-Z0-9_-]+)", res.stdout)
            if m:
                file_id = m.group(1)
                item["pro_id"] = file_id
                item["pro_link"] = f"https://drive.google.com/file/d/{file_id}/view"
                print(f"  -> Subido con éxito! ID: {file_id}")
                print(f"  -> Link: {item['pro_link']}")
                break
            else:
                print(f"  -> Intento {attempt + 1} fallido: {res.stdout} {res.stderr}")
                if attempt < 2:
                    time.sleep(5)
                else:
                    raise RuntimeError(f"Fallo de subida: {item['pro_name']}")


def register_in_google_sheets():
    print("\n" + "=" * 65)
    print("REGISTRANDO EN GOOGLE SHEETS:")
    print("=" * 65)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    rows_to_append = []
    for item in DAILY_BATCH_13:
        formula_orig = f'=IMAGE("https://lh3.googleusercontent.com/d/{item["orig_id"]}")'
        formula_pro = f'=IMAGE("https://lh3.googleusercontent.com/d/{item["pro_id"]}")'
        row = [
            str(item["id_reg"]),
            now_str,
            item["cat"],
            item["orig_name"],
            item["orig_link"],
            item["pro_name"],
            item["pro_id"],
            item["pro_link"],
            item["local_path"],
            "Antigravity Image Generator (Prompt Oficial #E5E1DE)",
            "E-Commerce 4K",
            "APROBADO_CATALOGO",
            item["obs"],
            formula_orig,
            formula_pro,
        ]
        rows_to_append.append(row)

    start_r = DAILY_BATCH_13[0]["row_reg"]
    end_r = DAILY_BATCH_13[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_13.json")
    with open(batch_json_path, "w", encoding="utf-8") as f:
        json.dump(batch_ops, f, ensure_ascii=False, indent=2)

    print(f"Escribiendo filas {start_r}-{end_r} en Registro_Imagenes_Creadas...")
    cmd = ["gsheets", "mutate", "batch", SPREADSHEET_ID, "-f", batch_json_path]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    print("Respuesta Registro_Imagenes_Creadas:", res.stdout)
    if res.returncode != 0:
        print("Error:", res.stderr)
        raise RuntimeError("Fallo al escribir Registro_Imagenes_Creadas")

    control_ops = []
    for item in DAILY_BATCH_13:
        c_row = item["control_row"]
        print(f"Vinculando fila {c_row} en Control_Total_Fotos para {item['pro_name']}...")
        orig_formula = f'=IMAGE("https://lh3.googleusercontent.com/d/{item["orig_id"]}")'
        pro_formula = f'=IMAGE("https://lh3.googleusercontent.com/d/{item["pro_id"]}")'
        control_ops.append({
            "op": "write",
            "range": f"Control_Total_Fotos!F{c_row}:M{c_row}",
            "data": [[
                "COMPLETADO",
                item["pro_path"],
                item["pro_name"],
                item["pro_id"],
                item["pro_link"],
                item["obs"],
                orig_formula,
                pro_formula,
            ]],
        })

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_13.json")
    with open(control_json_path, "w", encoding="utf-8") as f:
        json.dump(control_ops, f, ensure_ascii=False, indent=2)

    print(f"Actualizando {len(control_ops)} filas en Control_Total_Fotos...")
    cmd_ctrl = ["gsheets", "mutate", "batch", SPREADSHEET_ID, "-f", control_json_path]
    res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
    print("Respuesta Control_Total_Fotos:", res_ctrl.stdout)
    if res_ctrl.returncode != 0:
        print("Error:", res_ctrl.stderr)
        raise RuntimeError("Fallo al escribir Control_Total_Fotos")


if __name__ == "__main__":
    if collect_images_from_subagents():
        upload_images_to_drive()
        register_in_google_sheets()
        print("\n=== LOTE DIARIO 13 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
