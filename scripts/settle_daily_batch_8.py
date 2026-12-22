"""
Script de asentamiento y subida para el Lote Diario 8 de Marinera Power (19 de Noviembre 2026).
Cumple con las Fases 1, 2, 3 y 4 del Definition of Done (DoD) del Brand Book y Marinera Power Orchestrator.
"""

import os
import shutil
import subprocess
import json
import re
from datetime import datetime
from pathlib import Path
from PIL import Image

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

DAILY_BATCH_8 = [
    {
        "id_reg": 51,
        "row_reg": 52,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Vino con cinta perla",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Faldas de Ensayo de razo 1 bobo pro / Falda para Ensayo de Razo - Vino con cinta perla_Pro",
        "orig_name": "1",
        "orig_id": "18z6VK2jXM4sS2k12cQHHrD0pQaMZ-h2B",
        "orig_link": "https://drive.google.com/file/d/18z6VK2jXM4sS2k12cQHHrD0pQaMZ-h2B/view",
        "pro_name": "448_Falda_Razo_Vino_cinta_perla_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\448_Falda_Razo_Vino_cinta_perla_PRO_v2.jpg",
        "drive_folder_id": "1kSrBvxcaXLEqWRfnV_w0tCvCFpYr-5bM",
        "obs": "Sujeto intacto maniquí con blusa blanca bordada pavos rojos, faja rayada vino/blanco y falda de raso vino con cinta perla y bobo plisado sobre fondo #E5E1DE",
        "control_row": 449,
        "source_brain_file": "448_falda_razo_vino_cinta_perla_pro_v2_1795114156504.jpg"
    },
    {
        "id_reg": 52,
        "row_reg": 53,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Vino Entero",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Faldas de Ensayo de razo 1 bobo pro / Falda para Ensayo de Razo - Vino Entero_Pro",
        "orig_name": "1",
        "orig_id": "1CdnPdLXhU2EcWPOhaG_bRtpz-0hCFcCA",
        "orig_link": "https://drive.google.com/file/d/1CdnPdLXhU2EcWPOhaG_bRtpz-0hCFcCA/view",
        "pro_name": "453_Falda_Razo_Vino_Entero_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\453_Falda_Razo_Vino_Entero_PRO_v2.jpg",
        "drive_folder_id": "1i7Bia3te3sZ8aVZgBrsTOY3l6bZCV7W4",
        "obs": "Sujeto intacto maniquí con blusa blanca bordada pavos rojos, faja rayada vino/blanco y falda de raso vino entero con bobo plisado sobre fondo #E5E1DE",
        "control_row": 454,
        "source_brain_file": "453_falda_razo_vino_entero_pro_v2_1795114156419.jpg"
    },
    {
        "id_reg": 53,
        "row_reg": 54,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle de Aplicación de Bruselas",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Falda Profesional_Pro / Falda Profesional con Detalles_Pro / Falda Profesional con Detalle de Aplicación de Bruselas_Pro",
        "orig_name": "1",
        "orig_id": "1oPJrqpg-xw4AFIKuOrhMsoZCFut3NU5D",
        "orig_link": "https://drive.google.com/file/d/1oPJrqpg-xw4AFIKuOrhMsoZCFut3NU5D/view",
        "pro_name": "458_Falda_Prof_Bruselas_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\458_Falda_Prof_Bruselas_PRO_v2.jpg",
        "drive_folder_id": "1BGUgEuzC3npQsdPDIRzmBts4hFtvSve9",
        "obs": "Sujeto intacto maniquí con blusa roja mangas translúcidas y falda profesional roja de raso con aplicaciones florales Bruselas crema/dorado y bobo bicolor sobre fondo #E5E1DE",
        "control_row": 459,
        "source_brain_file": "458_falda_prof_bruselas_pro_v2_1795114165941.jpg"
    },
    {
        "id_reg": 54,
        "row_reg": 55,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle de Aplicación de Vipiur",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Falda Profesional_Pro / Falda Profesional con Detalles_Pro / Falda Profesional con Detalle de Aplicación de Vipiur_Pro",
        "orig_name": "1",
        "orig_id": "1T5FBFxBib_F3MQptFgPZ75YBS6YEoS5a",
        "orig_link": "https://drive.google.com/file/d/1T5FBFxBib_F3MQptFgPZ75YBS6YEoS5a/view",
        "pro_name": "478_Falda_Prof_Vipiur_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\478_Falda_Prof_Vipiur_PRO_v2.jpg",
        "drive_folder_id": "1szH4ES3tPsI6Kpo8IlJXiUJVRwqBMH5y",
        "obs": "Sujeto intacto maniquí con blusa fucsia encaje guipur y falda profesional fucsia satinada con volante, encaje guipur festoneado y bobo plisado sobre fondo #E5E1DE",
        "control_row": 479,
        "source_brain_file": "478_falda_prof_vipiur_pro_v2_1795114137539.jpg"
    },
    {
        "id_reg": 55,
        "row_reg": 56,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle en bobo bordado",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Falda Profesional_Pro / Falda Profesional con Detalles_Pro / Falda Profesional con Detalle en bobo bordado_Pro",
        "orig_name": "1",
        "orig_id": "1a9nX_ClkuCdtKdAWIoP_AZrh2J-dTOaw",
        "orig_link": "https://drive.google.com/file/d/1a9nX_ClkuCdtKdAWIoP_AZrh2J-dTOaw/view",
        "pro_name": "486_Falda_Prof_Bobo_Bordado_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\486_Falda_Prof_Bobo_Bordado_PRO_v2.jpg",
        "drive_folder_id": "1vwtKmzJEiwxnuWzaN5guUAOax5NBdx3f",
        "obs": "Sujeto y encuadre detalle intactos de traje verde esmeralda con encaje azul cobalto y falda con bobo plisado bordado bicolor sobre fondo #E5E1DE",
        "control_row": 487,
        "source_brain_file": "486_falda_prof_bobo_bordado_pro_v2_1795114138050.jpg"
    }
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 8):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\0fa9f1a6-543b-458a-b70a-de140870b2f4")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_8:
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
    for item in DAILY_BATCH_8:
        if "pro_id" in item and item.get("pro_id"):
            print(f"[SKIP] Ya subido: {item['pro_name']} -> ID: {item['pro_id']}")
            continue
        full_p = os.path.join(os.getcwd(), item["local_path"])
        print(f"\nSubiendo {item['pro_name']} a carpeta Drive {item['drive_folder_id']}...")
        cmd = ["gdrive", "mutate", "upload", full_p, "--parent", item["drive_folder_id"]]
        res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        m = re.search(r'ID:\s*([a-zA-Z0-9_-]+)', res.stdout)
        if m:
            file_id = m.group(1)
            item["pro_id"] = file_id
            item["pro_link"] = f"https://drive.google.com/file/d/{file_id}/view"
            print(f"  -> Subido con éxito! ID: {file_id}")
            print(f"  -> Link: {item['pro_link']}")
        else:
            print(f"  -> Error al subir {item['pro_name']}")
            print("  Stdout:", res.stdout)
            print("  Stderr:", res.stderr)
            raise RuntimeError(f"Fallo de subida: {item['pro_name']}")


def register_in_google_sheets():
    print("\n" + "=" * 65)
    print("REGISTRANDO EN GOOGLE SHEETS:")
    print("=" * 65)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 1. Pestaña Registro_Imagenes_Creadas (filas 52 a 56)
    rows_to_append = []
    for item in DAILY_BATCH_8:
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
            formula_pro
        ]
        rows_to_append.append(row)

    start_r = DAILY_BATCH_8[0]["row_reg"]
    end_r = DAILY_BATCH_8[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_8.json")
    with open(batch_json_path, "w", encoding="utf-8") as f:
        json.dump(batch_ops, f, ensure_ascii=False, indent=2)

    print(f"Escribiendo filas {start_r}-{end_r} en Registro_Imagenes_Creadas...")
    cmd = ["gsheets", "mutate", "batch", SPREADSHEET_ID, "-f", batch_json_path]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    print("Respuesta Registro_Imagenes_Creadas:", res.stdout)
    if res.returncode != 0:
        print("Error:", res.stderr)
        raise RuntimeError("Fallo al escribir Registro_Imagenes_Creadas")

    # 2. Pestaña Control_Total_Fotos (F: Estado, G: Carpeta_Ruta_PRO, H: Nombre_Foto_PRO, I: ID_Foto_PRO, J: Link_Drive_PRO, K: Observaciones_Feedback, L: Vista_Original, M: Vista_PRO)
    control_ops = []
    for item in DAILY_BATCH_8:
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
                pro_formula
            ]]
        })

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_8.json")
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
        print("\n=== LOTE DIARIO 8 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
