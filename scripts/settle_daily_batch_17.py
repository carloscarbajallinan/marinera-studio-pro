"""
Script de asentamiento y subida para el Lote Diario 17 de Marinera Power (02 de Diciembre 2026).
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

DAILY_BATCH_17 = [
    {
        "id_reg": 96,
        "row_reg": 97,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje Morrope / Traje Mórrope de Lambayeque Verde",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Tradicional_Pro / Traje Morrope_Pro / Traje Mórrope de Lambayeque Verde_Pro",
        "orig_name": "1",
        "orig_id": "1FKrL_lYWd7dBVF4ehkcVJeNe8Dxtfy1q",
        "orig_link": "https://drive.google.com/file/d/1FKrL_lYWd7dBVF4ehkcVJeNe8Dxtfy1q/view",
        "pro_name": "752_Traje_Morrope_Lambayeque_Verde_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\752_Traje_Morrope_Lambayeque_Verde_PRO_v2.jpg",
        "drive_folder_id": "19CuuYaaL61J73NGDYPxsUhXJqFyn1uS1",
        "obs": "Sujeto intacto maniquí crema con remate torneado y cinta rosa con alfileres (sin pared, zócalo ni alfombra peluda), vestido tradicional Mórrope crema/marfil con cuello plisado, bordado verde central en pecho, mangas largas con flores y espirales verdes y encaje, peplum y falda plisada con doble borde verde en el ruedo y sombra de contacto en fondo #E5E1DE",
        "control_row": 753,
        "source_brain_file": "752_traje_morrope_lambayeque_verde_pro_v2_1796234787368.jpg",
    },
    {
        "id_reg": 97,
        "row_reg": 98,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje piurano / Traje Piurano Tradicional de Terciopelo",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Tradicional_Pro / Traje piurano_Pro / Traje Piurano Tradicional de Terciopelo_Pro",
        "orig_name": "1",
        "orig_id": "1djULJhg7VWC5ELntAJ8Hpclh31ojWzNU",
        "orig_link": "https://drive.google.com/file/d/1djULJhg7VWC5ELntAJ8Hpclh31ojWzNU/view",
        "pro_name": "759_Traje_Piurano_Terciopelo_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\759_Traje_Piurano_Terciopelo_PRO_v2.jpg",
        "drive_folder_id": "1y7Y8q0bPwDy1xSSEnOxOM7fYe9MMOkDQ",
        "obs": "Sujeto intacto maniquí crema con línea rosa y dos botones brillantes en encuadre cortado original, blusa blanca piurana con ribetes y cintas de terciopelo rojo/guinda, pasacintas, encaje calado blanco en volantes y puños, lazos rojos, faja roja acanalada y falda negra satinada en fondo #E5E1DE",
        "control_row": 760,
        "source_brain_file": "759_traje_piurano_terciopelo_pro_v2_1796234806792.jpg",
    },
    {
        "id_reg": 98,
        "row_reg": 99,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje piurano / Traje Piurano Tradicional Doble Pasacintas",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Tradicional_Pro / Traje piurano_Pro / Traje Piurano Tradicional Doble Pasacintas_Pro",
        "orig_name": "1",
        "orig_id": "1jokzoNCk4oq0xp2dwgQSjd1XrsEGNlB4",
        "orig_link": "https://drive.google.com/file/d/1jokzoNCk4oq0xp2dwgQSjd1XrsEGNlB4/view",
        "pro_name": "770_Traje_Piurano_Doble_Pasacintas_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\770_Traje_Piurano_Doble_Pasacintas_PRO_v2.jpg",
        "drive_folder_id": "1-sRnUIh4MhH7JP1RfioMXe-ywC70YAk1",
        "obs": "Sujeto intacto maniquí crema con remate plano circular de madera y 3 botones dorados en encuadre cortado original (sin esquina de pared ni zócalo), blusa piurana a rayas rojas y blancas con doble pasacintas rojo/blanco, lacitos y cintas colgantes, encaje calado blanco, faja roja acanalada y falda negra satinada en fondo #E5E1DE",
        "control_row": 771,
        "source_brain_file": "770_traje_piurano_doble_pasacintas_pro_v2_1796234707668.jpg",
    },
    {
        "id_reg": 99,
        "row_reg": 100,
        "cat": "Fotos catalogo / Para ella / Blusa / Elegante / Blusa con cola / Blusa con cola encaje / Manga 3/4 con dos bobos",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Blusa_Pro / Elegante_Pro / Blusa con cola_Pro / Blusa con cola encaje_Pro / Manga 3-4 con dos bobos_Pro",
        "orig_name": "1",
        "orig_id": "1XHEdO_J84x5XlvHZF8ZwXDBponF8guy-",
        "orig_link": "https://drive.google.com/file/d/1XHEdO_J84x5XlvHZF8ZwXDBponF8guy-/view",
        "pro_name": "780_Blusa_Cola_Encaje_M34_Dos_Bobos_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\780_Blusa_Cola_Encaje_M34_Dos_Bobos_PRO_v2.jpg",
        "drive_folder_id": "1nQDLmltPqDqEVCrbrtrYQlBHRNphnZ9B",
        "obs": "Sujeto intacto maniquí crema con perilla de madera torneada en encuadre cortado original, blusa lila satinada con bordados florales plateados/lila en relieve, mangas 3/4 abullonadas con encaje morado oscuro y doble bobo plisado (lila y morado oscuro), faja satinada morado oscuro, cola/peplum abierta con encaje y falda lila con alforzas en fondo #E5E1DE",
        "control_row": 781,
        "source_brain_file": "780_blusa_cola_encaje_m34_dos_bobos_pro_v2_1796234846152.jpg",
    },
    {
        "id_reg": 100,
        "row_reg": 101,
        "cat": "Fotos catalogo / Para ella / Blusa / Elegante / Blusa con cola / Blusa con cola encaje / Manga larga con transparencia",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Blusa_Pro / Elegante_Pro / Blusa con cola_Pro / Blusa con cola encaje_Pro / Manga larga con transparencia_Pro",
        "orig_name": "1",
        "orig_id": "1XFIbANDgvXWXfwsA4v2PjMYYO7230Ah5",
        "orig_link": "https://drive.google.com/file/d/1XFIbANDgvXWXfwsA4v2PjMYYO7230Ah5/view",
        "pro_name": "783_Blusa_Cola_Encaje_MLarga_Transparencia_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\783_Blusa_Cola_Encaje_MLarga_Transparencia_PRO_v2.jpg",
        "drive_folder_id": "1eQXxXdGZ89vrjKTZtMuZmpnZq6bHASV6",
        "obs": "Sujeto intacto maniquí crema con remate plano de madera y alfiler dorado (mural MP y piso de losetas eliminados al 100%, incluso tras el tul), blusa blanca con escote en V/corazón, aplicaciones de encaje floral blanco, mangas largas de tul transparente bordado, pretina bordada, peplum/cola redondeada y falda satinada con alforzas en fondo #E5E1DE",
        "control_row": 784,
        "source_brain_file": "783_blusa_cola_encaje_mlarga_transparencia_pro_v2_1796234715177.jpg",
    },
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 17):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\3b7554d2-370e-49cc-b358-da52cb8ef82e")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_17:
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
    for item in DAILY_BATCH_17:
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
    for item in DAILY_BATCH_17:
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

    start_r = DAILY_BATCH_17[0]["row_reg"]
    end_r = DAILY_BATCH_17[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_17.json")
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
    for item in DAILY_BATCH_17:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_17.json")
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
        print("\n=== LOTE DIARIO 17 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
