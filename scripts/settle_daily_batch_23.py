"""
Script de asentamiento y subida para el Lote Diario 23 de Marinera Power (15 de Diciembre 2026).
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

DAILY_BATCH_23 = [
    {
        "id_reg": 126,
        "row_reg": 127,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Azul Eléctrico con cinta blanca / Para sacar el color",
        "orig_name": "8DA9D8B5-6335-4BDC-9353-B92B73C981AC_1_201_a.jpeg",
        "orig_id": "1rnlLkiYDhpM-XzmzjDRSQB7H2jRiG14F",
        "orig_link": "https://drive.google.com/file/d/1rnlLkiYDhpM-XzmzjDRSQB7H2jRiG14F/view",
        "pro_name": "796_Falda_Razo_Azul_Electrico_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\796_Falda_Razo_Azul_Electrico_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "1dSTjIUNxlhR_e8iJ521WIBKCmXZ4Fhl4",
        "obs": "Prompt Auditado LOTE_23_796_20261215 (v1, 100/100): Blusa blanca con bordado de pavos reales azules y falda plisada de razo azul eléctrico con cinta blanca recogida intactas, sin prenda morada lateral, tela celeste, reflejos de plástico ni etiqueta 5 en fondo liso #E5E1DE",
        "control_row": 797,
        "source_brain_file": "796_falda_razo_azul_electrico_cinta_blanca_pro_v2_1797360925411.jpg",
    },
    {
        "id_reg": 127,
        "row_reg": 128,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Coral con cinta blanca / Para sacar el color",
        "orig_name": "IMG_0978.jpg",
        "orig_id": "1m7g7l1k1GIz_FozlJQWKnhnfgm6MBCnk",
        "orig_link": "https://drive.google.com/file/d/1m7g7l1k1GIz_FozlJQWKnhnfgm6MBCnk/view",
        "pro_name": "798_Falda_Razo_Coral_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\798_Falda_Razo_Coral_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "11yYWt6FChmVGrjUFEQTLpu6aOWYGvIa5",
        "obs": "Prompt Auditado LOTE_23_798_20261215 (v1, 100/100): Blusa blanca bordada con pavos reales coral, falda de razo coral, tocado de orquídeas blancas y aretes de filigrana dorada intactos sin tarjeta negra inferior derecha en fondo liso #E5E1DE",
        "control_row": 799,
        "source_brain_file": "798_falda_razo_coral_cinta_blanca_pro_v2_attempt3_1797361025382.jpg",
    },
    {
        "id_reg": 128,
        "row_reg": 129,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rojo con cinta blanca / Para sacar el color",
        "orig_name": "f0150d9c-02b0-42b6-a0e6-8bfb7a0f3722.JPG",
        "orig_id": "1-1QteNIq8BDm7x-At3HMvyq6w6C27wkF",
        "orig_link": "https://drive.google.com/file/d/1-1QteNIq8BDm7x-At3HMvyq6w6C27wkF/view",
        "pro_name": "804_Falda_Razo_Rojo_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\804_Falda_Razo_Rojo_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "12L2nNGUqNkBuHdBPm928sWZ3oiHDKIC-",
        "obs": "Prompt Auditado LOTE_23_804_20261215 (v1, 100/100): Falda completa de razo rojo vivo con alforzas horizontales, cinta blanca recogida y bobo plisado con ribete blanco aislada limpiamente sin estantes, bolsas ni parante en fondo liso #E5E1DE",
        "control_row": 805,
        "source_brain_file": "804_falda_razo_rojo_cinta_blanca_pro_v2_1797360945199.jpg",
    },
    {
        "id_reg": 129,
        "row_reg": 130,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rojo con cinta blanca / Para sacar el color",
        "orig_name": "WhatsApp Image 2026-06-25 at 9.17.18 PM.jpeg",
        "orig_id": "1JSaNiHAOSTSMUP07GtHBstLhTZMV8O_7",
        "orig_link": "https://drive.google.com/file/d/1JSaNiHAOSTSMUP07GtHBstLhTZMV8O_7/view",
        "pro_name": "805_Falda_Razo_Rojo_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\805_Falda_Razo_Rojo_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "12L2nNGUqNkBuHdBPm928sWZ3oiHDKIC-",
        "obs": "Prompt Auditado LOTE_23_805_20261215 (v1, 100/100): Conjunto intacto de blusa blanca bordada con pavos reales rojos, faja rayada roja con blanco y falda plisada de razo rojo con cinta blanca sin prendas de tienda en esquina superior derecha en fondo liso #E5E1DE",
        "control_row": 806,
        "source_brain_file": "805_falda_razo_rojo_cinta_blanca_pro_v2_1797360918268.jpg",
    },
    {
        "id_reg": 130,
        "row_reg": 131,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rosada con cinta blanca / Para sacar el color",
        "orig_name": "EA506BDD-C261-4A55-9386-617D862086B8_1_201_a.jpeg",
        "orig_id": "1OsWg-qOHDSACzoW77sY7KmN3dqlA1eDf",
        "orig_link": "https://drive.google.com/file/d/1OsWg-qOHDSACzoW77sY7KmN3dqlA1eDf/view",
        "pro_name": "808_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\808_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "1X_438yydZPI4tEL10GcJGyrCnsT6zvP4",
        "obs": "Prompt Auditado LOTE_23_808_20261215 (v1, 100/100): Blusa blanca con bordado de pavos reales rosados y flores junto con faja rayada fucsia y blanco intactas, sin tarjetas en esquina inferior izquierda ni tela gris oscura en fondo liso #E5E1DE",
        "control_row": 809,
        "source_brain_file": "808_falda_razo_rosada_cinta_blanca_pro_v2_1797360922686.jpg",
    },
]

for item in DAILY_BATCH_23:
    info = PRO_MAP[item["cat"]]
    item["pro_path"] = info["proPath"]
    assert item["drive_folder_id"] == info["folderId"]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 23):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\3634d3bf-91f1-4f08-92ce-c1236ce6ff38")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_23:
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
    for item in DAILY_BATCH_23:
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
    for item in DAILY_BATCH_23:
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

    start_r = DAILY_BATCH_23[0]["row_reg"]
    end_r = DAILY_BATCH_23[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_23.json")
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
    for item in DAILY_BATCH_23:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_23.json")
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
        print("\n=== LOTE DIARIO 23 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
