"""
Script de asentamiento y subida para el Lote Diario 25 de Marinera Power (18 de Diciembre 2026).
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
GSHEETS_BIN = r"C:\Users\LENOVO\.gemini\antigravity\plugin_bin\gsheets\gsheets.exe"

with open(Path(__file__).with_name("pro_folder_map_complete.json"), encoding="utf-8") as f:
    PRO_MAP = json.load(f)

CAT_SHANTUNG_2C = (
    "Fotos catalogo / Para ella / Falda / Falda Profesional / "
    "Falda Profesional Recogida / Falda shantung / Falda Shantung de Dos Colores"
)
PRO_FOLDER_ID = "103aB3T9cVVww3jJZiZmbGI4e0dV0x_Fk"

DAILY_BATCH_25 = [
    {
        "id_reg": 136,
        "row_reg": 137,
        "cat": CAT_SHANTUNG_2C,
        "orig_name": "10",
        "orig_id": "1tN0MQBx1iDM-QX1sZ28GEZEamFLC6Oy4",
        "orig_link": "https://drive.google.com/file/d/1tN0MQBx1iDM-QX1sZ28GEZEamFLC6Oy4/view",
        "pro_name": "819_Falda_Shantung_Dos_Colores_10_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\819_Falda_Shantung_Dos_Colores_10_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_ID,
        "obs": "Prompt Auditado LOTE_25_819_20261218 (v1, 100/100): Maniquí clásico con blusa blanca bordada morado/rosado, faja rayada y falda de shantung morado con doble bobo morado/rosado claro intactos en fondo liso #E5E1DE",
        "control_row": 820,
        "source_brain_file": "819_falda_shantung_dos_colores_10_pro_v2_1797617155441.jpg",
    },
    {
        "id_reg": 137,
        "row_reg": 138,
        "cat": CAT_SHANTUNG_2C,
        "orig_name": "11",
        "orig_id": "13y5U3PWUUlV-qitPtZn0Ij4WJaJJIZ-0",
        "orig_link": "https://drive.google.com/file/d/13y5U3PWUUlV-qitPtZn0Ij4WJaJJIZ-0/view",
        "pro_name": "820_Falda_Shantung_Dos_Colores_11_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\820_Falda_Shantung_Dos_Colores_11_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_ID,
        "obs": "Prompt Auditado LOTE_25_820_20261218 (v1, 100/100): Maniquí clásico con blusa blanca de encaje floral y falda de shantung fucsia con escarola lila y doble bobo fucsia/lila intactos en corte exacto sobre fondo liso #E5E1DE",
        "control_row": 821,
        "source_brain_file": "820_falda_shantung_dos_colores_11_pro_v2_attempt2_1797617185036.jpg",
    },
    {
        "id_reg": 138,
        "row_reg": 139,
        "cat": CAT_SHANTUNG_2C,
        "orig_name": "12",
        "orig_id": "12UhecpYb3QN0Lf5o02k8ea_oLm3y7SX-",
        "orig_link": "https://drive.google.com/file/d/12UhecpYb3QN0Lf5o02k8ea_oLm3y7SX-/view",
        "pro_name": "821_Falda_Shantung_Dos_Colores_12_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\821_Falda_Shantung_Dos_Colores_12_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_ID,
        "obs": "Prompt Auditado LOTE_25_821_20261218 (v1, 100/100): Ambos maniquíes y conjuntos completos (guinda con dorado oliva y amarillo oro con blanco) intactos sin paredes, zócalo ni alfombra peluda sobre fondo liso #E5E1DE",
        "control_row": 822,
        "source_brain_file": "821_falda_shantung_dos_colores_12_pro_v2_1797617161903.jpg",
    },
    {
        "id_reg": 139,
        "row_reg": 140,
        "cat": CAT_SHANTUNG_2C,
        "orig_name": "4",
        "orig_id": "1F9HcUFbcQ3tLPyXpCsC0mlw1rC1MR1AB",
        "orig_link": "https://drive.google.com/file/d/1F9HcUFbcQ3tLPyXpCsC0mlw1rC1MR1AB/view",
        "pro_name": "824_Falda_Shantung_Dos_Colores_4_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\824_Falda_Shantung_Dos_Colores_4_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_ID,
        "obs": "Prompt Auditado LOTE_25_824_20261218 (v1, 100/100): Maniquí con blusa blanca calada y falda de shantung guinda extendida con dorado oliva intactos sin alfombra, zócalo ni tela amarilla residual sobre fondo liso #E5E1DE",
        "control_row": 825,
        "source_brain_file": "824_falda_shantung_dos_colores_4_pro_v2_1797617160906.jpg",
    },
    {
        "id_reg": 140,
        "row_reg": 141,
        "cat": CAT_SHANTUNG_2C,
        "orig_name": "5",
        "orig_id": "13EPzO3gyQTcW7t9pbRR1QfMtG2vEqpS5",
        "orig_link": "https://drive.google.com/file/d/13EPzO3gyQTcW7t9pbRR1QfMtG2vEqpS5/view",
        "pro_name": "825_Falda_Shantung_Dos_Colores_5_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\825_Falda_Shantung_Dos_Colores_5_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_ID,
        "obs": "Prompt Auditado LOTE_25_825_20261218 (v1, 100/100): Toma cintura abajo de falda shantung guinda con dorado oliva y mangas de encaje intactas sin pared, alfombra ni falda amarilla vecina sobre fondo liso #E5E1DE",
        "control_row": 826,
        "source_brain_file": "825_falda_shantung_dos_colores_5_pro_v2_1797617165358.jpg",
    },
]

for item in DAILY_BATCH_25:
    info = PRO_MAP[item["cat"]]
    item["pro_path"] = info["proPath"]
    assert item["drive_folder_id"] == info["folderId"]


def collect_images_from_subagents() -> bool:
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 25):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\3967a701-ae70-4bb7-b5d4-c3853c05e3fc")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_25:
        target_path = dest_dir / item["pro_name"]
        source_file = base_brain / item["source_brain_file"]

        if source_file.exists():
            shutil.copy2(source_file, target_path)
            print(f"[COPIADO] {item['pro_name']} <- {source_file.name}")

        if target_path.exists() and target_path.stat().st_size > 10240:
            sz = target_path.stat().st_size / 1024
            with Image.open(target_path) as im_chk:
                im_chk.verify()
            with Image.open(target_path) as im:
                print(f"[OK] {item['pro_name']} -> {im.size[0]}x{im.size[1]} | {sz:.1f} KB (verify=PASS)")
        else:
            print(f"[ERROR] Archivo no encontrado o <=10KB: {item['pro_name']}")
            all_ok = False

    return all_ok


def upload_images_to_drive() -> None:
    print("\n" + "=" * 65)
    print("SUBIENDO IMÁGENES A GOOGLE DRIVE '_Pro':")
    print("=" * 65)
    for item in DAILY_BATCH_25:
        if item.get("pro_id"):
            print(f"[SKIP] Ya subido: {item['pro_name']} -> ID: {item['pro_id']}")
            continue
        full_p = os.path.join(os.getcwd(), item["local_path"])
        print(f"\nSubiendo {item['pro_name']} a carpeta Drive {item['drive_folder_id']}...")
        cmd = ["gdrive", "mutate", "upload", full_p, "--parent", item["drive_folder_id"]]
        for attempt in range(5):
            res = subprocess.run(cmd, capture_output=True, text=True, shell=False)
            m = re.search(r"ID:\s*([a-zA-Z0-9_-]+)", res.stdout)
            if res.returncode == 0 and m:
                file_id = m.group(1)
                item["pro_id"] = file_id
                item["pro_link"] = f"https://drive.google.com/file/d/{file_id}/view"
                print(f"  -> Subido con éxito! ID: {file_id}")
                print(f"  -> Link: {item['pro_link']}")
                break
            else:
                print(f"  -> Intento {attempt + 1} fallido: {res.stdout} {res.stderr[:220]}")
                if attempt < 4:
                    time.sleep(10)
                else:
                    raise RuntimeError(f"Fallo de subida: {item['pro_name']}")
        time.sleep(1.5)


def register_in_google_sheets() -> None:
    print("\n" + "=" * 65)
    print("REGISTRANDO EN GOOGLE SHEETS:")
    print("=" * 65)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    rows_to_append = []
    for item in DAILY_BATCH_25:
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

    start_r = DAILY_BATCH_25[0]["row_reg"]
    end_r = DAILY_BATCH_25[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_25.json")
    with open(batch_json_path, "w", encoding="utf-8") as f:
        json.dump(batch_ops, f, ensure_ascii=False, indent=2)

    print(f"Escribiendo filas {start_r}-{end_r} en Registro_Imagenes_Creadas...")
    cmd = [GSHEETS_BIN, "mutate", "batch", SPREADSHEET_ID, "-f", batch_json_path]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=False)
    print("Respuesta Registro_Imagenes_Creadas:", res.stdout)
    if res.returncode != 0:
        print("Error:", res.stderr)
        raise RuntimeError("Fallo al escribir Registro_Imagenes_Creadas")

    control_ops = []
    for item in DAILY_BATCH_25:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_25.json")
    with open(control_json_path, "w", encoding="utf-8") as f:
        json.dump(control_ops, f, ensure_ascii=False, indent=2)

    print(f"Actualizando {len(control_ops)} filas en Control_Total_Fotos...")
    cmd_ctrl = [GSHEETS_BIN, "mutate", "batch", SPREADSHEET_ID, "-f", control_json_path]
    res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=False)
    print("Respuesta Control_Total_Fotos:", res_ctrl.stdout)
    if res_ctrl.returncode != 0:
        print("Error:", res_ctrl.stderr)
        raise RuntimeError("Fallo al escribir Control_Total_Fotos")


if __name__ == "__main__":
    if collect_images_from_subagents():
        upload_images_to_drive()
        register_in_google_sheets()
        print("\n=== LOTE DIARIO 25 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento.")
