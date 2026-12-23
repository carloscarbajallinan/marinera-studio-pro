"""
Script de asentamiento y subida para el Lote Diario 27 de Marinera Power (23 de Diciembre 2026).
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
GSHEETS_CMD = shutil.which("gsheets") or "gsheets"
GDRIVE_CMD = shutil.which("gdrive") or "gdrive"

with open(Path(__file__).with_name("pro_folder_map_complete.json"), encoding="utf-8") as f:
    PRO_MAP = json.load(f)

CAT_TAFETA_CE = (
    "Fotos catalogo / Para ella / Falda / Falda Profesional / "
    "Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Color Entero"
)
PRO_FOLDER_TAFETA_CE = "1Mqxev1vGQDfcaNDoy6yKDtX_mBRjGyQO"

DAILY_BATCH_27 = [
    {
        "id_reg": 146,
        "row_reg": 147,
        "cat": CAT_TAFETA_CE,
        "orig_name": "11",
        "orig_id": "1I4Le5W9PUeuNtmBRcDG5IP1msE3JBqVG",
        "orig_link": "https://drive.google.com/file/d/1I4Le5W9PUeuNtmBRcDG5IP1msE3JBqVG/view",
        "pro_name": "832_Falda_Tafeta_Licrada_Color_Entero_11_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\832_Falda_Tafeta_Licrada_Color_Entero_11_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_TAFETA_CE,
        "obs": "Prompt Auditado LOTE_27_832_20261223 (v1, 100/100): Maniquí clásico con blusa blanca bordada floral y falda de tafeta licrada lila lavanda con alforzas y doble bobo plisado intactos en fondo liso #E5E1DE",
        "control_row": 833,
        "source_brain_file": "832_falda_tafeta_licrada_color_entero_11_pro_v2_1798049154954.jpg",
    },
    {
        "id_reg": 147,
        "row_reg": 148,
        "cat": CAT_TAFETA_CE,
        "orig_name": "12",
        "orig_id": "1oJ9EIjVS3ekrNrBkBO0THM0M3OsjKn04",
        "orig_link": "https://drive.google.com/file/d/1oJ9EIjVS3ekrNrBkBO0THM0M3OsjKn04/view",
        "pro_name": "833_Falda_Tafeta_Licrada_Color_Entero_12_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\833_Falda_Tafeta_Licrada_Color_Entero_12_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_TAFETA_CE,
        "obs": "Prompt Auditado LOTE_27_833_20261223 (v1, 100/100): Maniquí clásico con blusa blanca bordada floral y falda de tafeta licrada fucsia magenta intenso con alforzas y doble bobo plisado intactos en fondo liso #E5E1DE",
        "control_row": 834,
        "source_brain_file": "833_falda_tafeta_licrada_color_entero_12_pro_v2_1798049156307.jpg",
    },
    {
        "id_reg": 148,
        "row_reg": 149,
        "cat": CAT_TAFETA_CE,
        "orig_name": "13",
        "orig_id": "14dmqRoro9-qbsgrfke5nGvUBnVUyggHH",
        "orig_link": "https://drive.google.com/file/d/14dmqRoro9-qbsgrfke5nGvUBnVUyggHH/view",
        "pro_name": "834_Falda_Tafeta_Licrada_Color_Entero_13_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\834_Falda_Tafeta_Licrada_Color_Entero_13_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_TAFETA_CE,
        "obs": "Prompt Auditado LOTE_27_834_20261223 (v1, 100/100): Maniquí clásico con blusa blanca bordada floral y falda de tafeta licrada verde pino oscuro con alforzas y doble bobo plisado intactos en fondo liso #E5E1DE",
        "control_row": 835,
        "source_brain_file": "834_falda_tafeta_licrada_color_entero_13_pro_v2_1798049154562.jpg",
    },
    {
        "id_reg": 149,
        "row_reg": 150,
        "cat": CAT_TAFETA_CE,
        "orig_name": "14",
        "orig_id": "16luaVAX8PGN6kiPnQJwJzfeL-EsqSign",
        "orig_link": "https://drive.google.com/file/d/16luaVAX8PGN6kiPnQJwJzfeL-EsqSign/view",
        "pro_name": "835_Falda_Tafeta_Licrada_Color_Entero_14_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\835_Falda_Tafeta_Licrada_Color_Entero_14_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_TAFETA_CE,
        "obs": "Prompt Auditado LOTE_27_835_20261223 (v1, 100/100): Maniquí clásico con blusa blanca bordada floral y falda de tafeta licrada azul acero metálico con alforzas y doble bobo plisado intactos en fondo liso #E5E1DE",
        "control_row": 836,
        "source_brain_file": "835_falda_tafeta_licrada_color_entero_14_pro_v2_1798049164981.jpg",
    },
    {
        "id_reg": 150,
        "row_reg": 151,
        "cat": CAT_TAFETA_CE,
        "orig_name": "15",
        "orig_id": "14XcC4zKHkhBQSOQRerxgpK9V6xpMFIta",
        "orig_link": "https://drive.google.com/file/d/14XcC4zKHkhBQSOQRerxgpK9V6xpMFIta/view",
        "pro_name": "836_Falda_Tafeta_Licrada_Color_Entero_15_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\836_Falda_Tafeta_Licrada_Color_Entero_15_PRO_v2.jpg",
        "drive_folder_id": PRO_FOLDER_TAFETA_CE,
        "obs": "Prompt Auditado LOTE_27_836_20261223 (v1, 100/100): Maniquí clásico con perilla de madera, blusa blanca satinada de tul con encaje y falda de tafeta licrada morado berenjena oscuro intactos en fondo liso #E5E1DE",
        "control_row": 837,
        "source_brain_file": "836_falda_tafeta_licrada_color_entero_15_pro_v2_exact_1798049394810.jpg",
    },
]

for item in DAILY_BATCH_27:
    info = PRO_MAP[item["cat"]]
    item["pro_path"] = info["proPath"]
    assert item["drive_folder_id"] == info["folderId"]


def collect_images_from_subagents() -> bool:
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 27):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\254560de-6316-4629-91d7-57fd6032bfb7")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_27:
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
    for item in DAILY_BATCH_27:
        if item.get("pro_id"):
            print(f"[SKIP] Ya subido: {item['pro_name']} -> ID: {item['pro_id']}")
            continue
        full_p = os.path.join(os.getcwd(), item["local_path"])
        print(f"\nSubiendo {item['pro_name']} a carpeta Drive {item['drive_folder_id']}...")
        cmd = [GDRIVE_CMD, "mutate", "upload", full_p, "--parent", item["drive_folder_id"]]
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
                    time.sleep(12)
                else:
                    raise RuntimeError(f"Fallo de subida: {item['pro_name']}")
        time.sleep(1.5)


def register_in_google_sheets() -> None:
    print("\n" + "=" * 65)
    print("REGISTRANDO EN GOOGLE SHEETS:")
    print("=" * 65)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    rows_to_append = []
    for item in DAILY_BATCH_27:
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

    start_r = DAILY_BATCH_27[0]["row_reg"]
    end_r = DAILY_BATCH_27[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_27.json")
    with open(batch_json_path, "w", encoding="utf-8") as f:
        json.dump(batch_ops, f, ensure_ascii=False, indent=2)

    print(f"Escribiendo filas {start_r}-{end_r} en Registro_Imagenes_Creadas...")
    cmd = [GSHEETS_CMD, "mutate", "batch", SPREADSHEET_ID, "-f", batch_json_path]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=False)
    print("Respuesta Registro_Imagenes_Creadas:", res.stdout)
    if res.returncode != 0:
        print("Error:", res.stderr)
        raise RuntimeError("Fallo al escribir Registro_Imagenes_Creadas")

    control_ops = []
    for item in DAILY_BATCH_27:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_27.json")
    with open(control_json_path, "w", encoding="utf-8") as f:
        json.dump(control_ops, f, ensure_ascii=False, indent=2)

    print(f"Actualizando {len(control_ops)} filas en Control_Total_Fotos...")
    cmd_ctrl = [GSHEETS_CMD, "mutate", "batch", SPREADSHEET_ID, "-f", control_json_path]
    res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=False)
    print("Respuesta Control_Total_Fotos:", res_ctrl.stdout)
    if res_ctrl.returncode != 0:
        print("Error:", res_ctrl.stderr)
        raise RuntimeError("Fallo al escribir Control_Total_Fotos")


if __name__ == "__main__":
    if collect_images_from_subagents():
        upload_images_to_drive()
        register_in_google_sheets()
        print("\n=== LOTE DIARIO 27 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento.")
