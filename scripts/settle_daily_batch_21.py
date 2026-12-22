"""
Script de asentamiento y subida para el Lote Diario 21 de Marinera Power (11 de Diciembre 2026).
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

DAILY_BATCH_21 = [
    {
        "id_reg": 116,
        "row_reg": 117,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Lila con cinta morada / Para sacar el color",
        "orig_name": "IMG_2062.jpeg",
        "orig_id": "1TY6M2MQz7Hxt20oclPtwRJM3fs21rekG",
        "orig_link": "https://drive.google.com/file/d/1TY6M2MQz7Hxt20oclPtwRJM3fs21rekG/view",
        "pro_name": "800_Falda_Razo_Lila_Cinta_Morada_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\800_Falda_Razo_Lila_Cinta_Morada_PRO_v2.jpg",
        "drive_folder_id": "1Ms9UB_mJr1qmfDTe1cMLH370VYxVsbcR",
        "obs": "Prompt Auditado LOTE_21_800_20261211 (v2, 100/100): Sujeto intacto conjunto falda de razo lila plisada con cinta morada, blusa bordada de pavos reales morados, tocado de orquídeas, aretes dorados simétricos y faja morada con etiquetas sin pared ni esquina oscura en fondo #E5E1DE",
        "control_row": 801,
        "source_brain_file": "800_falda_razo_lila_cinta_morada_pro_v2_1797012357388.jpg",
    },
    {
        "id_reg": 117,
        "row_reg": 118,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Morada con cinta blanca / Para sacar el color",
        "orig_name": "7a6a5b16-527d-46b7-b456-e3bbb23f154e.JPG",
        "orig_id": "1AdcOpHGrWoK8IHKEMv9wY8_RNlXWVLOP",
        "orig_link": "https://drive.google.com/file/d/1AdcOpHGrWoK8IHKEMv9wY8_RNlXWVLOP/view",
        "pro_name": "801_Falda_Razo_Morada_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\801_Falda_Razo_Morada_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "1PXMYtjrOpxmEJT7REUAN5Wx6mgjIM0Jn",
        "obs": "Prompt Auditado LOTE_21_801_20261211 (v2, 100/100): Encuadre cerrado intacto de falda de razo morado intenso con alforzas, cinta blanca recogida y plisado con ribete blanco eliminando telas inferiores en fondo uniforme #E5E1DE",
        "control_row": 802,
        "source_brain_file": "801_falda_razo_morada_cinta_blanca_pro_v2_1797012317967.jpg",
    },
    {
        "id_reg": 118,
        "row_reg": 119,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rojo con cinta blanca / Para sacar el color",
        "orig_name": "9e0ebb61-122c-455e-ac7f-6d748ed9e52c.jpg",
        "orig_id": "1pZRCYDUp5KnnuvwpPV6SFqfP2JjsQUCn",
        "orig_link": "https://drive.google.com/file/d/1pZRCYDUp5KnnuvwpPV6SFqfP2JjsQUCn/view",
        "pro_name": "802_Falda_Razo_Rojo_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\802_Falda_Razo_Rojo_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "12L2nNGUqNkBuHdBPm928sWZ3oiHDKIC-",
        "obs": "Prompt Auditado LOTE_21_802_20261211 (v1, 100/100): Falda principal de razo rojo con alforzas, cinta blanca recogida y plisado con ribete blanco aislada limpiamente sin falda azul, colgador ni techo en fondo liso #E5E1DE",
        "control_row": 803,
        "source_brain_file": "802_falda_razo_rojo_cinta_blanca_pro_v2_1797012336155.jpg",
    },
    {
        "id_reg": 119,
        "row_reg": 120,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rosada con cinta blanca / Para sacar el color",
        "orig_name": "96A4FECF-1659-4761-8269-83127F836B05_1_201_a.jpeg",
        "orig_id": "1rOxm_w92gwOEVQQ8h3gRlgBW6fJ6UNMz",
        "orig_link": "https://drive.google.com/file/d/1rOxm_w92gwOEVQQ8h3gRlgBW6fJ6UNMz/view",
        "pro_name": "806_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\806_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "1X_438yydZPI4tEL10GcJGyrCnsT6zvP4",
        "obs": "Prompt Auditado LOTE_21_806_20261211 (v1, 100/100): Encuadre intacto de blusa blanca bordada con pavos reales rosados, faja rayada rosada con blanco y tela verde esmeralda con cinta fucsia recogida bajo luz difusa uniforme #E5E1DE",
        "control_row": 807,
        "source_brain_file": "806_falda_razo_rosada_cinta_blanca_pro_v2_1797012326235.jpg",
    },
    {
        "id_reg": 120,
        "row_reg": 121,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Turquesa con cinta blanca / Para sacar el color",
        "orig_name": "WhatsApp Image 2026-06-25 at 8.16.37 PM.jpeg",
        "orig_id": "1CbtmNxQcyorxv_Uzq03sPsF8lOcMfLbV",
        "orig_link": "https://drive.google.com/file/d/1CbtmNxQcyorxv_Uzq03sPsF8lOcMfLbV/view",
        "pro_name": "811_Falda_Razo_Turquesa_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\811_Falda_Razo_Turquesa_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "1DIzH2aAJMT4BZEa1chHQtwMFW6y4_q-n",
        "obs": "Prompt Auditado LOTE_21_811_20261211 (v2, 100/100): Conjunto intacto falda de razo turquesa con cinta blanca recogida, blusa y pañuelo bordado con pavo real y encaje festoneado completo, faja azul marino/blanco y tocado de orquídeas en fondo liso #E5E1DE",
        "control_row": 812,
        "source_brain_file": "811_falda_razo_turquesa_cinta_blanca_pro_v2_1797012317536.jpg",
    },
]

for item in DAILY_BATCH_21:
    info = PRO_MAP[item["cat"]]
    item["pro_path"] = info["proPath"]
    assert item["drive_folder_id"] == info["folderId"]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 21):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\68aa1c4b-7022-4781-a4f8-18aa3e09f9f8")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_21:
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
    for item in DAILY_BATCH_21:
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
    for item in DAILY_BATCH_21:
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

    start_r = DAILY_BATCH_21[0]["row_reg"]
    end_r = DAILY_BATCH_21[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_21.json")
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
    for item in DAILY_BATCH_21:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_21.json")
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
        print("\n=== LOTE DIARIO 21 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
