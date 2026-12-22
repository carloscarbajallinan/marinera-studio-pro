"""
Script de asentamiento y subida para el Lote Diario 26 de Marinera Power (22 de Diciembre 2026).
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
PRO_FOLDER_SHANTUNG_2C = "103aB3T9cVVww3jJZiZmbGI4e0dV0x_Fk"

CAT_TAFETA_CE = (
    "Fotos catalogo / Para ella / Falda / Falda Profesional / "
    "Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Color Entero"
)
PRO_FOLDER_TAFETA_CE = "1Mqxev1vGQDfcaNDoy6yKDtX_mBRjGyQO"

DAILY_BATCH_26 = [
    {
        "id_reg": 141,
        "row_reg": 142,
        "cat": CAT_SHANTUNG_2C,
        "orig_name": "6",
        "orig_id": "1DYpASPqUX_ZWwPT2JJeYF9qinj5P1P46",
        "orig_link": "https://drive.google.com/file/d/1DYpASPqUX_ZWwPT2JJeYF9qinj5P1P46/view",
        "pro_name": "826_Falda_Shantung_Dos_Colores_6_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\826_Falda_Shantung_Dos_Colores_6_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_SHANTUNG_2C,
        "obs": "Prompt Auditado LOTE_26_826_20261222 (v1, 100/100): Maniquí clásico con blusa azul rey de mangas tul bordado floral y falda de shantung azul rey con doble bobo plisado azul rey/dorado claro intactos en fondo liso #E5E1DE",
        "control_row": 827,
        "source_brain_file": "826_falda_shantung_dos_colores_6_estudio_1797962739291.jpg",
    },
    {
        "id_reg": 142,
        "row_reg": 143,
        "cat": CAT_SHANTUNG_2C,
        "orig_name": "7",
        "orig_id": "11USmUmb7WUx42IqhmGmG1DFIufO1O6Ac",
        "orig_link": "https://drive.google.com/file/d/11USmUmb7WUx42IqhmGmG1DFIufO1O6Ac/view",
        "pro_name": "827_Falda_Shantung_Dos_Colores_7_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\827_Falda_Shantung_Dos_Colores_7_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_SHANTUNG_2C,
        "obs": "Prompt Auditado LOTE_26_827_20261222 (v1, 100/100): Maniquí clásico con tocado de rosas rojas, blusa blanca bordada y falda de shantung rojo guinda con doble bobo plisado rojo guinda/dorado ocre intactos en fondo liso #E5E1DE",
        "control_row": 828,
        "source_brain_file": "827_falda_shantung_dos_colores_7_studio_1797962736126.jpg",
    },
    {
        "id_reg": 143,
        "row_reg": 144,
        "cat": CAT_SHANTUNG_2C,
        "orig_name": "8",
        "orig_id": "1McZPGeINqlIaBM9k1rsIub_TCu38c89F",
        "orig_link": "https://drive.google.com/file/d/1McZPGeINqlIaBM9k1rsIub_TCu38c89F/view",
        "pro_name": "828_Falda_Shantung_Dos_Colores_8_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\828_Falda_Shantung_Dos_Colores_8_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_SHANTUNG_2C,
        "obs": "Prompt Auditado LOTE_26_828_20261222 (v1, 100/100): Maniquí clásico con blusa verde esmeralda de mangas tul transparente y falda de shantung verde esmeralda con doble bobo plisado verde esmeralda/champán intactos en fondo liso #E5E1DE",
        "control_row": 829,
        "source_brain_file": "828_falda_shantung_dos_colores_8_estudio_1797962737609.jpg",
    },
    {
        "id_reg": 144,
        "row_reg": 145,
        "cat": CAT_SHANTUNG_2C,
        "orig_name": "9",
        "orig_id": "1A9ZScbyv57TqSGPxThOjnbSrc2cFSD24",
        "orig_link": "https://drive.google.com/file/d/1A9ZScbyv57TqSGPxThOjnbSrc2cFSD24/view",
        "pro_name": "829_Falda_Shantung_Dos_Colores_9_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\829_Falda_Shantung_Dos_Colores_9_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_SHANTUNG_2C,
        "obs": "Prompt Auditado LOTE_26_829_20261222 (v1, 100/100): Maniquí clásico con pedestal de madera, tocado floral celeste, blusa blanca bordada y falda de shantung azul marino con escarola y doble bobo dorado oliva intactos en fondo liso #E5E1DE",
        "control_row": 830,
        "source_brain_file": "829_falda_shantung_dos_colores_9_estudio_1797962754317.jpg",
    },
    {
        "id_reg": 145,
        "row_reg": 146,
        "cat": CAT_TAFETA_CE,
        "orig_name": "10",
        "orig_id": "17lFYzTTpjAAKadfn58SWq9RZs6fD1YSj",
        "orig_link": "https://drive.google.com/file/d/17lFYzTTpjAAKadfn58SWq9RZs6fD1YSj/view",
        "pro_name": "831_Falda_Tafeta_Licrada_Color_Entero_10_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\831_Falda_Tafeta_Licrada_Color_Entero_10_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_TAFETA_CE,
        "obs": "Prompt Auditado LOTE_26_831_20261222 (v1, 100/100): Maniquí con blusa blanca bordado floral multicolor y falda tafeta licrada verde menta extendida sin mural ni textos SALE manteniendo corte exacto sobre fondo liso #E5E1DE",
        "control_row": 832,
        "source_brain_file": "831_falda_tafeta_licrada_color_entero_10_studio_v2_1797962761992.jpg",
    },
]

for item in DAILY_BATCH_26:
    info = PRO_MAP[item["cat"]]
    item["pro_path"] = info["proPath"]
    assert item["drive_folder_id"] == info["folderId"]


def collect_images_from_subagents() -> bool:
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 26):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\1341e43a-8a3f-4d47-a4ff-8a452b742021")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_26:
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
    for item in DAILY_BATCH_26:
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
    for item in DAILY_BATCH_26:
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

    start_r = DAILY_BATCH_26[0]["row_reg"]
    end_r = DAILY_BATCH_26[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_26.json")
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
    for item in DAILY_BATCH_26:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_26.json")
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
        print("\n=== LOTE DIARIO 26 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento.")
