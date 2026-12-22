"""
Script de asentamiento y subida para el Lote Diario 19 de Marinera Power (04 de Diciembre 2026).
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

DAILY_BATCH_19 = [
    {
        "id_reg": 106,
        "row_reg": 107,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Color Entero",
        "orig_name": "2",
        "orig_id": "1AqGrP_f-c2TG4Zi7XyZzLj0eC0vtXzLJ",
        "orig_link": "https://drive.google.com/file/d/1AqGrP_f-c2TG4Zi7XyZzLj0eC0vtXzLJ/view",
        "pro_name": "813_Falda_Shantung_Color_Entero_2_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\813_Falda_Shantung_Color_Entero_2_PRO_v2.jpg",
        "drive_folder_id": "1XH-eLhdeMkBOgVNePvY1xdEZ6Vug_8lP",
        "obs": "Prompt Auditado LOTE_19_813 (100/100): Sujeto intacto maniquí clásico blanco con remate torneado de madera, ramillete floral vino/rosa, blusa blanca de encaje manga larga y falda shantung rojo oscuro satinado con alforzas, bobo recogido y vuelo plisado sobre base de madera en fondo #E5E1DE",
        "control_row": 814,
        "source_brain_file": "813_falda_shantung_color_entero_2_pro_v2_1796407662394.jpg",
    },
    {
        "id_reg": 107,
        "row_reg": 108,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda shantung / Falda Shantung de Dos Colores",
        "orig_name": "2",
        "orig_id": "1ZPu0c3ADH3HGTX5Is2z3nrc4JYHB2T_Z",
        "orig_link": "https://drive.google.com/file/d/1ZPu0c3ADH3HGTX5Is2z3nrc4JYHB2T_Z/view",
        "pro_name": "822_Falda_Shantung_Dos_Colores_2_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\822_Falda_Shantung_Dos_Colores_2_PRO_v2.jpg",
        "drive_folder_id": "103aB3T9cVVww3jJZiZmbGI4e0dV0x_Fk",
        "obs": "Prompt Auditado LOTE_19_822 (100/100): Toma de detalle en encuadre cortado original (sin letras amarillas ni losetas) de falda shantung azul petróleo con alforzas, bobo de ribete dorado trenzado y doble vuelo plisado azul petróleo/dorado sobre base circular de madera en fondo #E5E1DE",
        "control_row": 823,
        "source_brain_file": "822_falda_shantung_dos_colores_2_pro_v2_jpg_1796407657565.jpg",
    },
    {
        "id_reg": 108,
        "row_reg": 109,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Color Entero",
        "orig_name": "1",
        "orig_id": "1WB62mdwmyuwXoICEEZnOQWMcyqfW29f_",
        "orig_link": "https://drive.google.com/file/d/1WB62mdwmyuwXoICEEZnOQWMcyqfW29f_/view",
        "pro_name": "830_Falda_Tafeta_Licrada_Color_Entero_1_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\830_Falda_Tafeta_Licrada_Color_Entero_1_PRO_v2.jpg",
        "drive_folder_id": "1Mqxev1vGQDfcaNDoy6yKDtX_mBRjGyQO",
        "obs": "Prompt Auditado LOTE_19_830 (100/100): Sujeto intacto maniquí clásico blanco con remate plano de madera y 3 alfileres dorados, blusa blanca escote cuadrado festoneado con bordado floral rojo vivo y falda tafeta licrada rojo vivo satinado con alforzas, bobo recogido y vuelo plisado sobre base de madera en fondo #E5E1DE",
        "control_row": 831,
        "source_brain_file": "830_falda_tafeta_licrada_color_entero_1_pro_v2_jpg_1796407677123.jpg",
    },
    {
        "id_reg": 109,
        "row_reg": 110,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Color Entero",
        "orig_name": "2",
        "orig_id": "18LtGA6Wz56hXwIoA7ZnGbR2FaFotFfhk",
        "orig_link": "https://drive.google.com/file/d/18LtGA6Wz56hXwIoA7ZnGbR2FaFotFfhk/view",
        "pro_name": "839_Falda_Tafeta_Licrada_Color_Entero_2_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\839_Falda_Tafeta_Licrada_Color_Entero_2_PRO_v2.jpg",
        "drive_folder_id": "1Mqxev1vGQDfcaNDoy6yKDtX_mBRjGyQO",
        "obs": "Prompt Auditado LOTE_19_839 (100/100): Sujeto intacto maniquí clásico blanco con remate plano de madera, ramillete floral celeste/azul, blusa blanca satinada con encaje y mangas de tul bordado, y falda tafeta licrada azul eléctrico satinado con alforzas, bobo recogido y vuelo plisado en fondo #E5E1DE",
        "control_row": 840,
        "source_brain_file": "839_falda_tafeta_licrada_color_entero_2_pro_v2_1796407661926.jpg",
    },
    {
        "id_reg": 110,
        "row_reg": 111,
        "cat": "Fotos catalogo / Para ella / Falda / Falda Profesional / Falda Profesional Recogida / Falda Tafeta Licrada / Falda Tafeta Licrada de Dos Colores",
        "orig_name": "2",
        "orig_id": "1CvhtgH1Z5XV-HLA-QTB3PG7iiqGNFqRo",
        "orig_link": "https://drive.google.com/file/d/1CvhtgH1Z5XV-HLA-QTB3PG7iiqGNFqRo/view",
        "pro_name": "856_Falda_Tafeta_Licrada_Dos_Colores_2_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\856_Falda_Tafeta_Licrada_Dos_Colores_2_PRO_v2.jpg",
        "drive_folder_id": "1xQiCE7tOMCNNWotBv1p87O13Ao98wW_z",
        "obs": "Prompt Auditado LOTE_19_856 (100/100): Sujeto intacto maniquí clásico blanco en encuadre cortado original a mitad del cuello, blusa blanca bordada multicolor de pavos reales fucsia, faja acanalada fucsia/blanco perla y falda tafeta licrada fucsia con alforzas, bobo y doble vuelo plisado fucsia/blanco perla en fondo #E5E1DE",
        "control_row": 857,
        "source_brain_file": "856_falda_tafeta_licrada_dos_colores_2_pro_v2_jpg_1796407659493.jpg",
    },
]

for item in DAILY_BATCH_19:
    info = PRO_MAP[item["cat"]]
    item["pro_path"] = info["proPath"]
    assert item["drive_folder_id"] == info["folderId"]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 19):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\a0299fad-56ea-4cad-8f4a-f078bee893e7")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_19:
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
    for item in DAILY_BATCH_19:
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
    for item in DAILY_BATCH_19:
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

    start_r = DAILY_BATCH_19[0]["row_reg"]
    end_r = DAILY_BATCH_19[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_19.json")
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
    for item in DAILY_BATCH_19:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_19.json")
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
        print("\n=== LOTE DIARIO 19 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
