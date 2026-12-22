"""
Script de asentamiento y subida para el Lote Diario 18 de Marinera Power (03 de Diciembre 2026).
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

DAILY_BATCH_18 = [
    {
        "id_reg": 101,
        "row_reg": 102,
        "cat": "Fotos catalogo / Para ella / Blusa / Tradicional / Blusa bordada / Blusa Piurana bordada con pasacintas / Blusa piurana bordada con pasacintas turquesa con fucsia",
        "orig_name": "1",
        "orig_id": "1vNOUuQ8nwY6OqmHuw2oov3XiTfyk5l8q",
        "orig_link": "https://drive.google.com/file/d/1vNOUuQ8nwY6OqmHuw2oov3XiTfyk5l8q/view",
        "pro_name": "787_Blusa_Piurana_Pasacintas_Turquesa_Fucsia_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\787_Blusa_Piurana_Pasacintas_Turquesa_Fucsia_PRO_v2.jpg",
        "drive_folder_id": "18wsEH75n9g1dGLx6x6uaZzyjsYvs38hM",
        "obs": "Prompt Auditado LOTE_18_787 (100/100): Sujeto intacto maniquí clásico blanco con perilla torneada en encuadre cortado original (sin mural MP ni losetas), blusa piurana turquesa con cuello festoneado fucsia, bordado floral fucsia/rosa/lila, pasacintas y volantes plisados fucsia, pretina y falda satinada turquesa en fondo #E5E1DE",
        "control_row": 788,
        "source_brain_file": "787_blusa_piurana_pasacintas_turquesa_fucsia_pro_v2_attempt2_1796321433178.jpg",
    },
    {
        "id_reg": 102,
        "row_reg": 103,
        "cat": "Fotos catalogo / Para ella / Blusa / Tradicional / Blusa bordada / Blusa Piurana bordada con pasacintas / Blusa piurana bordada con pasacintas uva con lila",
        "orig_name": "1",
        "orig_id": "1yMztALWYfMn4hN6mWniiLV7sqv6IL-tN",
        "orig_link": "https://drive.google.com/file/d/1yMztALWYfMn4hN6mWniiLV7sqv6IL-tN/view",
        "pro_name": "791_Blusa_Piurana_Pasacintas_Uva_Lila_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\791_Blusa_Piurana_Pasacintas_Uva_Lila_PRO_v2.jpg",
        "drive_folder_id": "1fj4r5-D9Mdm86U9VkFRapzMmzgmzp0Zy",
        "obs": "Prompt Auditado LOTE_18_791 (100/100): Sujeto intacto maniquí clásico blanco con remate plano de madera y alfiler dorado en encuadre cortado original (sin mural MP ni losetas), blusa piurana uva oscuro con bordado floral lila, pasacintas blanco, volantes plisados uva y falda blanca/lila bordada en fondo #E5E1DE",
        "control_row": 792,
        "source_brain_file": "791_blusa_piurana_pasacintas_uva_lila_pro_v2_1796321341301.jpg",
    },
    {
        "id_reg": 103,
        "row_reg": 104,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
        "orig_name": "1",
        "orig_id": "1qL6hPVAX49gLdhvByYL-ReJpdzZBU3x-",
        "orig_link": "https://drive.google.com/file/d/1qL6hPVAX49gLdhvByYL-ReJpdzZBU3x-/view",
        "pro_name": "812_Falda_Shantung_Color_Entero_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\812_Falda_Shantung_Color_Entero_PRO_v2.jpg",
        "drive_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "obs": "Prompt Auditado LOTE_18_812 (100/100): Sujeto intacto maniquí clásico blanco con 3 alfileres dorados y base de madera (sin pared de ladrillo ni alfombra), blusa blanca bordada azul marino y falda shantung azul marino entero con alforzas, bobo recogido y vuelo plisado vertical en fondo #E5E1DE",
        "control_row": 813,
        "source_brain_file": "812_falda_shantung_color_entero_pro_v2_1796321319892.jpg",
    },
    {
        "id_reg": 104,
        "row_reg": 105,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Dos Colores",
        "orig_name": "1",
        "orig_id": "1tHGoV7onrlcROpNxAQRT8_r6_r7I9dVf",
        "orig_link": "https://drive.google.com/file/d/1tHGoV7onrlcROpNxAQRT8_r6_r7I9dVf/view",
        "pro_name": "818_Falda_Shantung_Dos_Colores_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\818_Falda_Shantung_Dos_Colores_PRO_v2.jpg",
        "drive_folder_id": "103aB3T9cVVww3jJZiZmbGI4e0dV0x_Fk",
        "obs": "Prompt Auditado LOTE_18_818 (92.5/100): Sujeto intacto maniquí clásico blanco con alfiler dorado y base de madera, blusa azul petróleo con encaje floral y mangas de tul negro limpio, y falda shantung azul petróleo extendida en abanico con bobo de ribete dorado y doble vuelo plisado azul/dorado en fondo #E5E1DE",
        "control_row": 819,
        "source_brain_file": "818_falda_shantung_dos_colores_pro_v2_final_1796321487289.jpg",
    },
    {
        "id_reg": 105,
        "row_reg": 106,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Dos Colores",
        "orig_name": "1",
        "orig_id": "1Hwt4zMIb15NsI5Zpd9Rein_VCzz726Vi",
        "orig_link": "https://drive.google.com/file/d/1Hwt4zMIb15NsI5Zpd9Rein_VCzz726Vi/view",
        "pro_name": "847_Falda_Tafeta_Licrada_Dos_Colores_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\847_Falda_Tafeta_Licrada_Dos_Colores_PRO_v2.jpg",
        "drive_folder_id": "1xQiCE7tOMCNNWotBv1p87O13Ao98wW_z",
        "obs": "Prompt Auditado LOTE_18_847 (100/100): Sujeto intacto maniquí clásico blanco con 3 alfileres dorados (sin pared de ladrillo ni alfombra), blusa blanca de encaje broderie, faja acanalada guinda/blanco perla/dorado y falda tafeta licrada guinda con alforzas, bobo claro y vuelo plisado vertical en fondo #E5E1DE",
        "control_row": 848,
        "source_brain_file": "847_falda_tafeta_licrada_dos_colores_pro_v2_1796321319520.jpg",
    },
]

for item in DAILY_BATCH_18:
    info = PRO_MAP[item["cat"]]
    item["pro_path"] = info["proPath"]
    assert item["drive_folder_id"] == info["folderId"]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 18):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\e872b671-c633-4697-8959-84e513e051e7")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_18:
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
    for item in DAILY_BATCH_18:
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
    for item in DAILY_BATCH_18:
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

    start_r = DAILY_BATCH_18[0]["row_reg"]
    end_r = DAILY_BATCH_18[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_18.json")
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
    for item in DAILY_BATCH_18:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_18.json")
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
        print("\n=== LOTE DIARIO 18 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
