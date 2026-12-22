"""
Script de asentamiento y subida para el Lote Diario 10 de Marinera Power (25 de Noviembre 2026).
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

DAILY_BATCH_10 = [
    {
        "id_reg": 61,
        "row_reg": 62,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Tableada / Falda Profesional Tableada Shantung",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Falda Profesional_Pro / Falda Profesional Tableada_Pro / Falda Profesional Tableada Shantung_Pro",
        "orig_name": "1",
        "orig_id": "11Iixt-8g0lYYdFE6-gMMu3qcy3TQZqQY",
        "orig_link": "https://drive.google.com/file/d/11Iixt-8g0lYYdFE6-gMMu3qcy3TQZqQY/view",
        "pro_name": "519_Falda_Prof_Tableada_Shantung_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\519_Falda_Prof_Tableada_Shantung_PRO_v2.jpg",
        "drive_folder_id": "1yhM2FPsCMgbb6WS3veFTmkunqupXcWnh",
        "obs": "Sujeto intacto maniquí con blusa blanca bordada azul marino y falda tableada Shantung azul marino con bobo beige y plisado bicolor sobre fondo #E5E1DE",
        "control_row": 520,
        "source_brain_file": "519_falda_prof_tableada_shantung_pro_v2_1795642671294.jpg",
    },
    {
        "id_reg": 62,
        "row_reg": 63,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Tableada / Falda Profesional Tableada Tafeta Licrada",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Falda Profesional_Pro / Falda Profesional Tableada_Pro / Falda Profesional Tableada Tafeta Licrada_Pro",
        "orig_name": "1",
        "orig_id": "1dsf6m5-FWDG4YOzy6UwbVTbeXDYtDxMk",
        "orig_link": "https://drive.google.com/file/d/1dsf6m5-FWDG4YOzy6UwbVTbeXDYtDxMk/view",
        "pro_name": "522_Falda_Prof_Tableada_Tafeta_Licrada_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\522_Falda_Prof_Tableada_Tafeta_Licrada_PRO_v2.jpg",
        "drive_folder_id": "1I4n83K8xohtRuOHZdyOmCM49vjnVxw-5",
        "obs": "Sujeto y encuadre detalle cortado intactos de falda tableada morada/uva satinada en Tafeta Licrada con alforzas, bobo recogido y doble vuelo plisado sobre fondo #E5E1DE",
        "control_row": 523,
        "source_brain_file": "522_falda_prof_tableada_tafeta_licrada_pro_v2_1795642698592.jpg",
    },
    {
        "id_reg": 63,
        "row_reg": 64,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga 3/4 azul electrico con dorado",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga 3/4 azul electrico con dorado_Pro",
        "orig_name": "1",
        "orig_id": "1h5nS9PMp_JZS-ifp93aEfVp7VOkiWPbG",
        "orig_link": "https://drive.google.com/file/d/1h5nS9PMp_JZS-ifp93aEfVp7VOkiWPbG/view",
        "pro_name": "536_Traje_Bruselas_M34_Azul_Electrico_Dorado_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\536_Traje_Bruselas_M34_Azul_Electrico_Dorado_PRO_v2.jpg",
        "drive_folder_id": "1XefUX6hYRHwH7VzCCGZIH7cnOmop3XR2",
        "obs": "Sujeto intacto maniquí con traje azul eléctrico satinado manga 3/4, encaje Bruselas dorado en hombros y falda con plisado bicolor sobre fondo #E5E1DE",
        "control_row": 537,
        "source_brain_file": "536_traje_bruselas_m34_azul_electrico_dorado_pro_v2_1795642709593.jpg",
    },
    {
        "id_reg": 64,
        "row_reg": 65,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga 3/4 azul marino con beach",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga 3/4 azul marino con beach_Pro",
        "orig_name": "1",
        "orig_id": "1PSE_kvXpCY7KSOOsfTed06HimY0CeuVq",
        "orig_link": "https://drive.google.com/file/d/1PSE_kvXpCY7KSOOsfTed06HimY0CeuVq/view",
        "pro_name": "547_Traje_Bruselas_M34_Azul_Marino_Beach_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\547_Traje_Bruselas_M34_Azul_Marino_Beach_PRO_v2.jpg",
        "drive_folder_id": "1l-TiN3eQpUg6juQLvGvgYNxZ_pGjwUpc",
        "obs": "Sujeto intacto maniquí con traje azul marino satinado manga 3/4, encaje Bruselas dorado/beige en escote, puños y falda plisada sobre fondo #E5E1DE",
        "control_row": 548,
        "source_brain_file": "547_traje_bruselas_m34_azul_marino_beach_pro_v2_flat_1795642712141.jpg",
    },
    {
        "id_reg": 65,
        "row_reg": 66,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga 3/4 blanco",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga 3/4 blanco_Pro",
        "orig_name": "1",
        "orig_id": "1Nv8q9Z5HPeJ_1E4sjgzsuULPCSyqP-Wx",
        "orig_link": "https://drive.google.com/file/d/1Nv8q9Z5HPeJ_1E4sjgzsuULPCSyqP-Wx/view",
        "pro_name": "553_Traje_Bruselas_M34_Blanco_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\553_Traje_Bruselas_M34_Blanco_PRO_v2.jpg",
        "drive_folder_id": "1tTJF45DVKM8WQUvryl4CkNA7kSZFKSqy",
        "obs": "Sujeto intacto maniquí con traje blanco marfil satinado manga 3/4, encaje Bruselas con pedrería, alforzas y doble vuelo plisado sobre fondo #E5E1DE",
        "control_row": 554,
        "source_brain_file": "553_traje_bruselas_m34_blanco_pro_v2_1795642666698.jpg",
    },
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 10):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\d8ca6fce-860c-4963-9d3d-58f65f4775f9")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_10:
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
    for item in DAILY_BATCH_10:
        if item.get("pro_id"):
            print(f"[SKIP] Ya subido: {item['pro_name']} -> ID: {item['pro_id']}")
            continue
        full_p = os.path.join(os.getcwd(), item["local_path"])
        print(f"\nSubiendo {item['pro_name']} a carpeta Drive {item['drive_folder_id']}...")
        cmd = ["gdrive", "mutate", "upload", full_p, "--parent", item["drive_folder_id"]]
        res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        m = re.search(r"ID:\s*([a-zA-Z0-9_-]+)", res.stdout)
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

    rows_to_append = []
    for item in DAILY_BATCH_10:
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

    start_r = DAILY_BATCH_10[0]["row_reg"]
    end_r = DAILY_BATCH_10[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_10.json")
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
    for item in DAILY_BATCH_10:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_10.json")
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
        print("\n=== LOTE DIARIO 10 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
