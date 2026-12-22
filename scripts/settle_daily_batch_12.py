"""
Script de asentamiento y subida para el Lote Diario 12 de Marinera Power (27 de Noviembre 2026).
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

DAILY_BATCH_12 = [
    {
        "id_reg": 71,
        "row_reg": 72,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga cuello cerrado rojo con dorado",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga larga cuello cerrado rojo con dorado_Pro",
        "orig_name": "1",
        "orig_id": "1OvVi1UclWEV2sESzcfT3qkN9rE_UXqeP",
        "orig_link": "https://drive.google.com/file/d/1OvVi1UclWEV2sESzcfT3qkN9rE_UXqeP/view",
        "pro_name": "581_Traje_Bruselas_MLarga_CuelloCerrado_Rojo_Dorado_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\581_Traje_Bruselas_MLarga_CuelloCerrado_Rojo_Dorado_PRO_v2.jpg",
        "drive_folder_id": "1oUThUyGG68dkQWGFfdV9xr8g_dY_Evm4",
        "obs": "Sujeto intacto maniquí crema con remate de madera, vestido rojo satinado cuello cerrado con encaje floral rojo en canesú y mangas largas transparentes, apliques dorados en pretina y falda con doble plisado rojo y dorado sobre fondo #E5E1DE",
        "control_row": 582,
        "source_brain_file": "581_traje_bruselas_mlarga_cuellocerrado_rojo_dorado_pro_v2_flat_1795802659190.jpg",
    },
    {
        "id_reg": 72,
        "row_reg": 73,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga fucsia con dorado",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga larga fucsia con dorado_Pro",
        "orig_name": "1",
        "orig_id": "1R3gGQdqlaXroCORcvxX-CV6ijGqUxv2d",
        "orig_link": "https://drive.google.com/file/d/1R3gGQdqlaXroCORcvxX-CV6ijGqUxv2d/view",
        "pro_name": "586_Traje_Bruselas_MLarga_Fucsia_Dorado_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\586_Traje_Bruselas_MLarga_Fucsia_Dorado_PRO_v2.jpg",
        "drive_folder_id": "1QWUWvUDPO5X3zchHgxIrxUXLhBRMCOqJ",
        "obs": "Sujeto intacto maniquí crema con vestido fucsia satinado manga larga, apliques de encaje floral crema/dorado en hombro, pecho, pretina, puños y falda plisada sobre fondo #E5E1DE",
        "control_row": 587,
        "source_brain_file": "586_traje_bruselas_mlarga_fucsia_dorado_pro_v2_1795802643966.jpg",
    },
    {
        "id_reg": 73,
        "row_reg": 74,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga fucsia con encaje",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga larga fucsia con encaje_Pro",
        "orig_name": "1",
        "orig_id": "1KDqWFRWaoMDVb4muh5mnY3r2J5-ROziV",
        "orig_link": "https://drive.google.com/file/d/1KDqWFRWaoMDVb4muh5mnY3r2J5-ROziV/view",
        "pro_name": "591_Traje_Bruselas_MLarga_Fucsia_Encaje_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\591_Traje_Bruselas_MLarga_Fucsia_Encaje_PRO_v2.jpg",
        "drive_folder_id": "1wFs_EKXgkmuUv6mIyyFySF8hXZ8QF33s",
        "obs": "Sujeto intacto maniquí negro con remate y base circular de madera, vestido fucsia satinado manga larga transparente con encaje floral fucsia en escote, mangas y falda con blonda y plisado sobre fondo #E5E1DE",
        "control_row": 592,
        "source_brain_file": "591_traje_bruselas_mlarga_fucsia_encaje_pro_v2_1795802657759.jpg",
    },
    {
        "id_reg": 74,
        "row_reg": 75,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga morado con encaje",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga larga morado con encaje_Pro",
        "orig_name": "1",
        "orig_id": "1YoWfbsyO0s3tCWQMTtC46qzXg8WSAnk8",
        "orig_link": "https://drive.google.com/file/d/1YoWfbsyO0s3tCWQMTtC46qzXg8WSAnk8/view",
        "pro_name": "596_Traje_Bruselas_MLarga_Morado_Encaje_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\596_Traje_Bruselas_MLarga_Morado_Encaje_PRO_v2.jpg",
        "drive_folder_id": "12ET_f9IeAsfjx7_SUtkNZ3wTvofor6BF",
        "obs": "Sujeto y encuadre superior cortado intactos de maniquí crema con base circular de madera, vestido morado satinado con apliques de encaje floral morado en hombros, puños transparentes, blonda y plisado sobre fondo #E5E1DE",
        "control_row": 597,
        "source_brain_file": "596_traje_bruselas_mlarga_morado_encaje_pro_v2_1795802657914.jpg",
    },
    {
        "id_reg": 75,
        "row_reg": 76,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Traje Elegante con Encaje bruselas / Traje con Encaje Bruselas Manga larga rosado con encaje",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Traje Elegante con Encaje bruselas_Pro / Traje con Encaje Bruselas Manga larga rosado con encaje_Pro",
        "orig_name": "1",
        "orig_id": "1AxW-befpjlsBfK3GsirMWVAFVsoNiNpz",
        "orig_link": "https://drive.google.com/file/d/1AxW-befpjlsBfK3GsirMWVAFVsoNiNpz/view",
        "pro_name": "601_Traje_Bruselas_MLarga_Rosado_Encaje_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\601_Traje_Bruselas_MLarga_Rosado_Encaje_PRO_v2.jpg",
        "drive_folder_id": "1U0QAwnmP-H54iqtJhXsUQk9vCQLt84es",
        "obs": "Sujeto y vuelo desplegado al borde derecho intactos de maniquí negro con remate y base circular de madera, vestido rosado pastel satinado manga larga transparente con encaje floral, blonda y doble plisado sobre fondo #E5E1DE",
        "control_row": 602,
        "source_brain_file": "601_traje_bruselas_mlarga_rosado_encaje_pro_v2_1795802714015.jpg",
    },
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 12):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\cb1e2d76-10a5-4d2d-a0f5-16093f1f5a11")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_12:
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
    for item in DAILY_BATCH_12:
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
    for item in DAILY_BATCH_12:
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

    start_r = DAILY_BATCH_12[0]["row_reg"]
    end_r = DAILY_BATCH_12[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_12.json")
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
    for item in DAILY_BATCH_12:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_12.json")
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
        print("\n=== LOTE DIARIO 12 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
