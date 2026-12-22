"""
Script de asentamiento y subida para el Lote Diario 20 de Marinera Power (10 de Diciembre 2026).
Cumple con las Fases 1, 2, 3 y 4 del Definition of Done (DoD) + Quality Gate PromptAuditorAgent.
"""

import json
import os
import re
import shutil
import subprocess
import time
from datetime import datetime
from pathlib import Path
from PIL import Image

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

with open(Path(__file__).with_name("pro_folder_map_complete.json"), encoding="utf-8") as f:
    PRO_MAP = json.load(f)

DAILY_BATCH_20 = [
    {
        "id_reg": 111,
        "row_reg": 112,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
        "orig_name": "3",
        "orig_id": "18Y1w6ZoUkMIUdxPHh682-n1cpwYMCRhq",
        "orig_link": "https://drive.google.com/file/d/18Y1w6ZoUkMIUdxPHh682-n1cpwYMCRhq/view",
        "pro_name": "814_Falda_Shantung_Color_Entero_3_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\814_Falda_Shantung_Color_Entero_3_PRO_v2.jpg",
        "drive_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "obs": "Prompt Auditado LOTE_20_814_20261210 (v2, 100/100): Sujeto intacto maniquí clásico blanco con remate torneado de madera, blusa blanca de encaje floral manga al codo, pretina verde limón con bordado floral fucsia y falda shantung verde limón satinado con alforzas, bobo recogido y vuelo plisado sin jarrón ni alfombra en fondo #E5E1DE",
        "control_row": 815,
        "source_brain_file": "814_falda_shantung_color_entero_3_pro_v2_1796925890297.jpg",
    },
    {
        "id_reg": 112,
        "row_reg": 113,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Dos Colores",
        "orig_name": "3",
        "orig_id": "1985antxlMUTj6Fh0LbTiH_gR8CD8_ZUI",
        "orig_link": "https://drive.google.com/file/d/1985antxlMUTj6Fh0LbTiH_gR8CD8_ZUI/view",
        "pro_name": "823_Falda_Shantung_Dos_Colores_3_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\823_Falda_Shantung_Dos_Colores_3_PRO_v2.jpg",
        "drive_folder_id": "103aB3T9cVVww3jJZiZmbGI4e0dV0x_Fk",
        "obs": "Prompt Auditado LOTE_20_823_20261210 (v2, 100/100): Sujeto intacto maniquí clásico blanco con remate plano de madera, conjunto shantung azul petróleo con encaje en escote y mangas largas de tul bordado, bobo con ribete dorado y doble vuelo plisado con bajo dorado sobre base circular de madera sin mural ni losetas en fondo uniforme #E5E1DE",
        "control_row": 824,
        "source_brain_file": "823_falda_shantung_dos_colores_3_pro_v2_fix_1796926062435.jpg",
    },
    {
        "id_reg": 113,
        "row_reg": 114,
        "cat": "Fotos catalogo / Para ella / Accesorios / Tocados / Kit de marinera / Kit de hilo",
        "orig_name": "1 kit de adulta",
        "orig_id": "1qKmaCv7OsSJANaMumN_AFm_ejA-PqktC",
        "orig_link": "https://drive.google.com/file/d/1qKmaCv7OsSJANaMumN_AFm_ejA-PqktC/view",
        "pro_name": "864_Kit_Marinera_Hilo_1_kit_adulta_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\864_Kit_Marinera_Hilo_1_kit_adulta_PRO_v2.jpg",
        "drive_folder_id": "1idpX2qsWpIkZIitOqNGx5AQFJsSMxAMr",
        "obs": "Prompt Auditado LOTE_20_864_20261210 (v1, 100/100): Toma cenital intacta del kit de marinera de hilo para adulta con madeja trenzada marrón oscuro, tocado floral rojo/blanco sobre tul y aretes dorados escalonados rectos, verticales y simétricos en fondo liso #E5E1DE",
        "control_row": 865,
        "source_brain_file": "864_kit_marinera_hilo_1_kit_adulta_pro_v2_1796925880296.jpg",
    },
    {
        "id_reg": 114,
        "row_reg": 115,
        "cat": "Fotos catalogo / Para ella / Accesorios / Tocados / Kit de marinera / Kit de lana",
        "orig_name": "2 kit de niña",
        "orig_id": "1OIM-aYy22HgXJT51lbLtUcd4aXWhI47j",
        "orig_link": "https://drive.google.com/file/d/1OIM-aYy22HgXJT51lbLtUcd4aXWhI47j/view",
        "pro_name": "865_Kit_Marinera_Lana_2_kit_nina_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\865_Kit_Marinera_Lana_2_kit_nina_PRO_v2.jpg",
        "drive_folder_id": "13Ad5j8dH4BS5wMWiaqYs4IAeLGthSWQp",
        "obs": "Prompt Auditado LOTE_20_865_20261210 (v1, 100/100): Toma cenital intacta del kit de marinera de lana para niña con madeja trenzada canela/caramelo, tocado floral rojo/blanco y aretes dorados pequeños de tres niveles rectos, verticales y simétricos en fondo liso #E5E1DE",
        "control_row": 866,
        "source_brain_file": "865_kit_marinera_lana_2_kit_nina_pro_v2_1796925873875.jpg",
    },
    {
        "id_reg": 115,
        "row_reg": 116,
        "cat": "Fotos catalogo / Para ella / Accesorios / Tocados / Kit de marinera / Kit de lana",
        "orig_name": "1 kit de adulta",
        "orig_id": "1UhwZCjkDCKBXtuBAvUz08tqkDQ2zSr7g",
        "orig_link": "https://drive.google.com/file/d/1UhwZCjkDCKBXtuBAvUz08tqkDQ2zSr7g/view",
        "pro_name": "866_Kit_Marinera_Lana_1_kit_adulta_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\866_Kit_Marinera_Lana_1_kit_adulta_PRO_v2.jpg",
        "drive_folder_id": "13Ad5j8dH4BS5wMWiaqYs4IAeLGthSWQp",
        "obs": "Prompt Auditado LOTE_20_866_20261210 (v1, 100/100): Toma cenital intacta del kit de marinera de lana para adulta con madeja trenzada marrón chocolate oscuro, tocado floral rojo/blanco y aretes dorados grandes de tres niveles rectos, verticales y simétricos en fondo liso #E5E1DE",
        "control_row": 867,
        "source_brain_file": "866_kit_marinera_lana_1_kit_adulta_pro_v2_clean_1796925917176.jpg",
    },
]

for item in DAILY_BATCH_20:
    info = PRO_MAP[item["cat"]]
    item["pro_path"] = info["proPath"]
    assert item["drive_folder_id"] == info["folderId"]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 20):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\b0f19fb9-1233-4757-ac4b-36920a69e9b8")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_20:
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
    for item in DAILY_BATCH_20:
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
    for item in DAILY_BATCH_20:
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
            "Antigravity Image Generator (Prompt Auditado #E5E1DE)",
            "E-Commerce 4K",
            "APROBADO_CATALOGO",
            item["obs"],
            formula_orig,
            formula_pro,
        ]
        rows_to_append.append(row)

    start_r = DAILY_BATCH_20[0]["row_reg"]
    end_r = DAILY_BATCH_20[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_20.json")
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
    for item in DAILY_BATCH_20:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_20.json")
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
        print("\n=== LOTE DIARIO 20 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
