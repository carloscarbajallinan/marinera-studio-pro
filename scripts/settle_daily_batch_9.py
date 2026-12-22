"""
Script de asentamiento y subida para el Lote Diario 9 de Marinera Power (22 de Noviembre 2026).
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

DAILY_BATCH_9 = [
    {
        "id_reg": 56,
        "row_reg": 57,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle en bobo de blonda",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Falda Profesional_Pro / Falda Profesional con Detalles_Pro / Falda Profesional con Detalle en bobo de blonda_Pro",
        "orig_name": "1",
        "orig_id": "1GwLqs929_bzsRO8vjUpJwdbFKeU5cFQ8",
        "orig_link": "https://drive.google.com/file/d/1GwLqs929_bzsRO8vjUpJwdbFKeU5cFQ8/view",
        "pro_name": "493_Falda_Prof_Bobo_Blonda_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\493_Falda_Prof_Bobo_Blonda_PRO_v2.jpg",
        "drive_folder_id": "1JL1LSeYGT4LMbVhj17GkKoJKVSsJip3S",
        "obs": "Sujeto intacto maniquí con vestido negro satinado, aplicaciones florales marfil, alforzas, bobo recogido y blonda negra sobre fondo #E5E1DE",
        "control_row": 494,
        "source_brain_file": "493_falda_prof_bobo_blonda_pro_v2_1795379986199.jpg"
    },
    {
        "id_reg": 57,
        "row_reg": 58,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle en bobo de transparencia en 3D",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Falda Profesional_Pro / Falda Profesional con Detalles_Pro / Falda Profesional con Detalle en bobo de transparencia en 3D_Pro",
        "orig_name": "1",
        "orig_id": "182f7dLi45eF9zLXBVVMj4t1mJq84ph2R",
        "orig_link": "https://drive.google.com/file/d/182f7dLi45eF9zLXBVVMj4t1mJq84ph2R/view",
        "pro_name": "495_Falda_Prof_Bobo_Transparencia_3D_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\495_Falda_Prof_Bobo_Transparencia_3D_PRO_v2.jpg",
        "drive_folder_id": "1dZylMy06PS3S_sMCVhH8wY5pV53lG3R4",
        "obs": "Sujeto y encuadre detalle intactos de falda marfil con flores 3D, encaje floral translúcido y vuelos plisados con base de madera sobre fondo #E5E1DE",
        "control_row": 496,
        "source_brain_file": "495_falda_prof_bobo_transparencia_3d_pro_v2_1795380021780.jpg"
    },
    {
        "id_reg": 58,
        "row_reg": 59,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle en bobo recogido",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Falda Profesional_Pro / Falda Profesional con Detalles_Pro / Falda Profesional con Detalle en bobo recogido_Pro",
        "orig_name": "1",
        "orig_id": "1v91Epe23Wu34jJSFKwzPTrAM5uFpXloF",
        "orig_link": "https://drive.google.com/file/d/1v91Epe23Wu34jJSFKwzPTrAM5uFpXloF/view",
        "pro_name": "498_Falda_Prof_Bobo_Recogido_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\498_Falda_Prof_Bobo_Recogido_PRO_v2.jpg",
        "drive_folder_id": "1js69QPD4OjhbMpVa-5RTdWL-Ypn3SZqn",
        "obs": "Sujeto intacto maniquí con blusa blanca de broderie y falda turquesa satinada con alforzas y bobo recogido sobre fondo #E5E1DE",
        "control_row": 499,
        "source_brain_file": "498_falda_prof_bobo_recogido_pro_v2_1795379987363.jpg"
    },
    {
        "id_reg": 59,
        "row_reg": 60,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional con Detalles / Falda Profesional con Detalle Superior Trenzado",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Falda Profesional_Pro / Falda Profesional con Detalles_Pro / Falda Profesional con Detalle Superior Trenzado_Pro",
        "orig_name": "1",
        "orig_id": "180gX04PtvX3IHurv2YuO6G0PYYpX564N",
        "orig_link": "https://drive.google.com/file/d/180gX04PtvX3IHurv2YuO6G0PYYpX564N/view",
        "pro_name": "504_Falda_Prof_Superior_Trenzado_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\504_Falda_Prof_Superior_Trenzado_PRO_v2.jpg",
        "drive_folder_id": "1W4jon6wkMSVDpK5jj3bLNp5yFCvjpa6y",
        "obs": "Sujeto y encuadre detalle intactos de falda púrpura satinada plisada con detalle superior trenzado fucsia sobre fondo #E5E1DE",
        "control_row": 505,
        "source_brain_file": "504_falda_prof_superior_trenzado_pro_v2_attempt2_1795380028307.jpg"
    },
    {
        "id_reg": 60,
        "row_reg": 61,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Tableada / Falda Profesional Tableada Piel de angel",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Falda_Pro / Falda Profesional_Pro / Falda Profesional Tableada_Pro / Falda Profesional Tableada Piel de angel_Pro",
        "orig_name": "1",
        "orig_id": "1hZnQ2JwRzLXMHQfsy_XpewoPayXNJ_mW",
        "orig_link": "https://drive.google.com/file/d/1hZnQ2JwRzLXMHQfsy_XpewoPayXNJ_mW/view",
        "pro_name": "513_Falda_Prof_Tableada_Piel_Angel_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\513_Falda_Prof_Tableada_Piel_Angel_PRO_v2.jpg",
        "drive_folder_id": "1lYOqWTM5x0rU5Ku8aSPMmorRsZQmMML1",
        "obs": "Sujeto intacto maniquí con blusa blanca bordada corazón verde/celeste, faja rayada y falda tableada Piel de Ángel marfil sobre fondo #E5E1DE",
        "control_row": 514,
        "source_brain_file": "513_falda_prof_tableada_piel_angel_pro_v2_1795379987929.jpg"
    }
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 9):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\5ec6036f-ffb3-4363-9857-ef7b977c891d")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_9:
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
    for item in DAILY_BATCH_9:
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

    rows_to_append = []
    for item in DAILY_BATCH_9:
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

    start_r = DAILY_BATCH_9[0]["row_reg"]
    end_r = DAILY_BATCH_9[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_9.json")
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
    for item in DAILY_BATCH_9:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_9.json")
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
        print("\n=== LOTE DIARIO 9 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
