"""
Script de asentamiento y subida para el Lote Diario 11 de Marinera Power (26 de Noviembre 2026).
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

DAILY_BATCH_11 = [
    {
        "id_reg": 66,
        "row_reg": 67,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga 3/4 celeste con rosado",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga 3/4 celeste con rosado_Pro",
        "orig_name": "1",
        "orig_id": "1_H9vCVd1KqDWCEn3In1TSpLO8dAuTgqo",
        "orig_link": "https://drive.google.com/file/d/1_H9vCVd1KqDWCEn3In1TSpLO8dAuTgqo/view",
        "pro_name": "557_Traje_Bruselas_M34_Celeste_Rosado_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\557_Traje_Bruselas_M34_Celeste_Rosado_PRO_v2.jpg",
        "drive_folder_id": "1wbfYjwq0lJK8iEAYYHbPAfyPB6Rz31On",
        "obs": "Sujeto intacto maniquí blanco/crema con traje celeste satinado manga 3/4, encaje Bruselas floral rosado en hombros, cintura y falda, alforzas y doble vuelo plisado con filo fucsia sobre fondo #E5E1DE",
        "control_row": 558,
        "source_brain_file": "557_traje_bruselas_m34_celeste_rosado_pro_v2_1795716264989.jpg",
    },
    {
        "id_reg": 67,
        "row_reg": 68,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga 3/4 rojo",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga 3/4 rojo_Pro",
        "orig_name": "1",
        "orig_id": "1js0azLeuhtf-g--Hi_EV-NACZonsRwXk",
        "orig_link": "https://drive.google.com/file/d/1js0azLeuhtf-g--Hi_EV-NACZonsRwXk/view",
        "pro_name": "562_Traje_Bruselas_M34_Rojo_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\562_Traje_Bruselas_M34_Rojo_PRO_v2.jpg",
        "drive_folder_id": "1xgNPt9CAjVZG30Eeq5bNaR05ZeM7Ngvr",
        "obs": "Sujeto intacto maniquí con traje rojo satinado manga 3/4, encaje Bruselas dorado/champán en hombro, cuerpo, mangas y falda, pretina champán con encaje y doble vuelo plisado sobre fondo #E5E1DE",
        "control_row": 563,
        "source_brain_file": "562_traje_bruselas_m34_rojo_pro_v2_1795716293254.jpg",
    },
    {
        "id_reg": 68,
        "row_reg": 69,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga azul marino con beige",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga larga azul marino con beige_Pro",
        "orig_name": "1",
        "orig_id": "1mTmjnSl_Wo1FlSlOIx2oMvyId0JOEjbT",
        "orig_link": "https://drive.google.com/file/d/1mTmjnSl_Wo1FlSlOIx2oMvyId0JOEjbT/view",
        "pro_name": "567_Traje_Bruselas_MLarga_Azul_Marino_Beige_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\567_Traje_Bruselas_MLarga_Azul_Marino_Beige_PRO_v2.jpg",
        "drive_folder_id": "1HOj1DoXanMbY67b1rzaHMnsfg0FOx7oC",
        "obs": "Sujeto y encuadre superior cortado intactos de maniquí con traje azul marino satinado manga larga, encaje Bruselas beige/dorado en hombro, puños y falda, pretina beige y doble vuelo plisado sobre fondo #E5E1DE",
        "control_row": 568,
        "source_brain_file": "567_traje_bruselas_mlarga_azul_marino_beige_pro_v2_1795716273909.jpg",
    },
    {
        "id_reg": 69,
        "row_reg": 70,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga barnie con encaje",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga larga barnie con encaje_Pro",
        "orig_name": "1",
        "orig_id": "1iwvFCJQvZ3ord3CTl2BLG7XQDSMUhhhC",
        "orig_link": "https://drive.google.com/file/d/1iwvFCJQvZ3ord3CTl2BLG7XQDSMUhhhC/view",
        "pro_name": "570_Traje_Bruselas_MLarga_Barnie_Encaje_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\570_Traje_Bruselas_MLarga_Barnie_Encaje_PRO_v2.jpg",
        "drive_folder_id": "1WGKCuMfjqMFyqY7JSiS3N2dwV_jOEosi",
        "obs": "Sujeto intacto maniquí crema con remate y base de madera, vestido color barnie/morado magenta satinado manga larga transparente con encaje floral morado en escote, mangas y falda plisada sobre fondo #E5E1DE",
        "control_row": 571,
        "source_brain_file": "570_traje_bruselas_mlarga_barnie_encaje_pro_v2_1795716327756.jpg",
    },
    {
        "id_reg": 70,
        "row_reg": 71,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga celeste con encaje",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga larga celeste con encaje_Pro",
        "orig_name": "1",
        "orig_id": "19MMEI5ajBDPiZp6nMxgbRQOfBGMCvmFy",
        "orig_link": "https://drive.google.com/file/d/19MMEI5ajBDPiZp6nMxgbRQOfBGMCvmFy/view",
        "pro_name": "576_Traje_Bruselas_MLarga_Celeste_Encaje_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\576_Traje_Bruselas_MLarga_Celeste_Encaje_PRO_v2.jpg",
        "drive_folder_id": "1g2iyGpT5-SnEUmhpB1fRVqdlMoRGoK5D",
        "obs": "Sujeto intacto maniquí negro con remate y base circular de madera, traje celeste claro satinado manga larga transparente con encaje floral celeste en escote, mangas y falda con doble vuelo plisado sobre fondo #E5E1DE",
        "control_row": 577,
        "source_brain_file": "576_traje_bruselas_mlarga_celeste_encaje_pro_v2_1795716296385.jpg",
    },
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 11):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\57c3539d-ab59-47e6-bd21-eff53fac7357")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_11:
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
    for item in DAILY_BATCH_11:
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
                print(f"  -> Intento {attempt+1} fallido: {res.stdout} {res.stderr}")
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
    for item in DAILY_BATCH_11:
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

    start_r = DAILY_BATCH_11[0]["row_reg"]
    end_r = DAILY_BATCH_11[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_11.json")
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
    for item in DAILY_BATCH_11:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_11.json")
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
        print("\n=== LOTE DIARIO 11 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
