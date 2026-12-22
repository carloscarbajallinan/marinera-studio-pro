"""
Script de asentamiento y subida para el Lote Diario 24 de Marinera Power (17 de Diciembre 2026).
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

DAILY_BATCH_24 = [
    {
        "id_reg": 131,
        "row_reg": 132,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rosada con cinta blanca / Para sacar el color",
        "orig_name": "f5fbdee5-7561-4cc3-a48e-05d48bd3046e.jpg",
        "orig_id": "1E56b8iD5nOyIGxHlvUlEzcu1XctKmnXK",
        "orig_link": "https://drive.google.com/file/d/1E56b8iD5nOyIGxHlvUlEzcu1XctKmnXK/view",
        "pro_name": "809_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\809_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "1X_438yydZPI4tEL10GcJGyrCnsT6zvP4",
        "obs": "Prompt Auditado LOTE_24_809_20261217 (v1, 100/100): Falda plisada de razo rosado con alforzas horizontales, cinta blanca recogida y bobo plisado intactos en encuadre exacto cintura abajo sin outpainting ni baldosas en fondo liso #E5E1DE",
        "control_row": 810,
        "source_brain_file": "809_falda_razo_rosada_cinta_blanca_pro_v2_1797530839416.jpg",
    },
    {
        "id_reg": 132,
        "row_reg": 133,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rosada con cinta blanca / Para sacar el color",
        "orig_name": "WhatsApp Image 2026-06-25 at 8.15.08 PM.jpeg",
        "orig_id": "1JFUHesJtXxlLPH2ybz05_uVnXT-3fbxf",
        "orig_link": "https://drive.google.com/file/d/1JFUHesJtXxlLPH2ybz05_uVnXT-3fbxf/view",
        "pro_name": "810_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\810_Falda_Razo_Rosada_Cinta_Blanca_PRO_v2.jpg",
        "drive_folder_id": "1X_438yydZPI4tEL10GcJGyrCnsT6zvP4",
        "obs": "Prompt Auditado LOTE_24_810_20261217 (v2, 100/100): Conjunto doblado intacto (prenda blanca, faja rayada rosada/blanco perlado, pañuelo bordado con pavos reales rosados y falda de razo rosado con cinta blanca) sin etiqueta '10' ni mesa en fondo liso #E5E1DE",
        "control_row": 811,
        "source_brain_file": "810_falda_razo_rosada_cinta_blanca_pro_v2_attempt2_1797530843531.jpg",
    },
    {
        "id_reg": 133,
        "row_reg": 134,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
        "orig_name": "4",
        "orig_id": "1uRQCyIpoZWb3tXyln1TAMFZOpvZtuL5i",
        "orig_link": "https://drive.google.com/file/d/1uRQCyIpoZWb3tXyln1TAMFZOpvZtuL5i/view",
        "pro_name": "815_Falda_Shantung_Color_Entero_4_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\815_Falda_Shantung_Color_Entero_4_PRO_v2.jpg",
        "drive_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "obs": "Prompt Auditado LOTE_24_815_20261217 (v1, 100/100): Maniquí clásico y vestido completo de shantung celeste con pechera plisada y encaje blanco intactos, sin mural pintado, baldosas ni tela suelta del piso en fondo liso #E5E1DE",
        "control_row": 816,
        "source_brain_file": "815_falda_shantung_color_entero_4_pro_v2_1797530819935.jpg",
    },
    {
        "id_reg": 134,
        "row_reg": 135,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
        "orig_name": "5",
        "orig_id": "1xT6y5zDaHsSno1XA_lsfCjSJPdABqv7l",
        "orig_link": "https://drive.google.com/file/d/1xT6y5zDaHsSno1XA_lsfCjSJPdABqv7l/view",
        "pro_name": "816_Falda_Shantung_Color_Entero_5_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\816_Falda_Shantung_Color_Entero_5_PRO_v2.jpg",
        "drive_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "obs": "Prompt Auditado LOTE_24_816_20261217 (v1, 100/100): Maniquí clásico con blusa blanca de encaje bordado y falda de shantung fucsia con alforzas y bobo plisado aislado limpiamente sin perchero metálico, chal turquesa ni alfombra en fondo liso #E5E1DE",
        "control_row": 817,
        "source_brain_file": "816_falda_shantung_color_entero_5_pro_v2_1797530818887.jpg",
    },
    {
        "id_reg": 135,
        "row_reg": 136,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
        "orig_name": "6",
        "orig_id": "1RjJ38pGnvG22HcJVBAZtAfSIsCn-TeLP",
        "orig_link": "https://drive.google.com/file/d/1RjJ38pGnvG22HcJVBAZtAfSIsCn-TeLP/view",
        "pro_name": "817_Falda_Shantung_Color_Entero_6_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\817_Falda_Shantung_Color_Entero_6_PRO_v2.jpg",
        "drive_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "obs": "Prompt Auditado LOTE_24_817_20261217 (v1, 100/100): Ambos maniquíes y conjuntos completos (blusa blanca con falda shantung amarillo oro y blusa roja de encaje con falda shantung roja) intactos sin alfombra, zócalo ni paredes en fondo liso #E5E1DE",
        "control_row": 818,
        "source_brain_file": "817_falda_shantung_color_entero_6_pro_v2_1797530822061.jpg",
    },
]

for item in DAILY_BATCH_24:
    info = PRO_MAP[item["cat"]]
    item["pro_path"] = info["proPath"]
    assert item["drive_folder_id"] == info["folderId"]


def collect_images_from_subagents() -> bool:
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 24):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\ce34acf8-c740-4426-9748-ecbee8b70448")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_24:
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
    for item in DAILY_BATCH_24:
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
    for item in DAILY_BATCH_24:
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

    start_r = DAILY_BATCH_24[0]["row_reg"]
    end_r = DAILY_BATCH_24[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_24.json")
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
    for item in DAILY_BATCH_24:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_24.json")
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
        print("\n=== LOTE DIARIO 24 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento.")
