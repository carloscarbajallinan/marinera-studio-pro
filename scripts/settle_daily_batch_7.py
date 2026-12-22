"""
Script de asentamiento y subida para el Lote Diario 7 de Marinera Power (18 de Noviembre 2026).
Cumple con las Fases 1, 2, 3 y 4 del Definition of Done (DoD) del Brand Book y Marinera Power Orchestrator.
"""

import os
import shutil
import subprocess
import json
import re
from datetime import datetime
from pathlib import Path
from PIL import Image

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

DAILY_BATCH_7 = [
    {
        "id_reg": 46,
        "row_reg": 47,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Azul Marino con cinta blanca",
        "orig_name": "1",
        "orig_id": "1e2Z6kinley797GCFbaO1x9wpW2-v-aKF",
        "orig_link": "https://drive.google.com/file/d/1e2Z6kinley797GCFbaO1x9wpW2-v-aKF/view",
        "pro_name": "402_Falda_Razo_Azul_Marino_cinta_blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\402_Falda_Razo_Azul_Marino_cinta_blanca_PRO_v2.jpg",
        "drive_folder_id": "1asreKJBU0hWsZydYmwGVon8pP233zmXE",
        "obs": "Sujeto intacto maniquí con blusa bordada pavos azules, faja rayada y falda de raso azul marino con cinta blanca y bobo plisado sobre fondo #E5E1DE",
        "control_row": 403,
        "source_brain_file": "402_falda_razo_azul_marino_cinta_blanca_pro_v2_1795025226333.jpg"
    },
    {
        "id_reg": 47,
        "row_reg": 48,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Azul Marino Entero",
        "orig_name": "1",
        "orig_id": "1hEBQYPHCc0LUebKRq_06148v4Ac0fBYC",
        "orig_link": "https://drive.google.com/file/d/1hEBQYPHCc0LUebKRq_06148v4Ac0fBYC/view",
        "pro_name": "408_Falda_Razo_Azul_Marino_Entero_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\408_Falda_Razo_Azul_Marino_Entero_PRO_v2.jpg",
        "drive_folder_id": "1rnvazyk5I61AaB03AIoGm5XLsHS_Icr9",
        "obs": "Sujeto intacto maniquí con blusa blanca bordada, faja roja y falda de raso azul marino entero con bobo plisado sobre fondo #E5E1DE",
        "control_row": 409,
        "source_brain_file": "408_falda_razo_azul_marino_entero_pro_v2_attempt2_1795025269580.jpg"
    },
    {
        "id_reg": 48,
        "row_reg": 49,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Negro con cinta blanca",
        "orig_name": "1",
        "orig_id": "1akVx_Jv256cBOh8-Hmze3sYHKqCyG9dt",
        "orig_link": "https://drive.google.com/file/d/1akVx_Jv256cBOh8-Hmze3sYHKqCyG9dt/view",
        "pro_name": "427_Falda_Razo_Negro_cinta_blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\427_Falda_Razo_Negro_cinta_blanca_PRO_v2.jpg",
        "drive_folder_id": "1_P1XbiBpwt3RtPAe3KKAt_p9VoWj5ta6",
        "obs": "Sujeto intacto maniquí con blusa blanca bordada, faja roja y falda de raso negro con cinta blanca fruncida y bobo plisado sobre fondo #E5E1DE",
        "control_row": 428,
        "source_brain_file": "427_falda_razo_negro_cinta_blanca_pro_v2_refined_1795025284673.jpg"
    },
    {
        "id_reg": 49,
        "row_reg": 50,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Negro entero",
        "orig_name": "1",
        "orig_id": "1QhHspUh_a-mCMRce6UeB8HapgFbhQkmc",
        "orig_link": "https://drive.google.com/file/d/1QhHspUh_a-mCMRce6UeB8HapgFbhQkmc/view",
        "pro_name": "432_Falda_Razo_Negro_Entero_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\432_Falda_Razo_Negro_Entero_PRO_v2.jpg",
        "drive_folder_id": "1vficmsYRwqWMoyNFaspuzOrnK4OIEDjd",
        "obs": "Sujeto intacto maniquí con blusa blanca bordada, faja roja y falda de raso negro entero con bobo plisado sobre fondo #E5E1DE",
        "control_row": 433,
        "source_brain_file": "432_falda_razo_negro_entero_pro_v2_clean_1795025300945.jpg"
    },
    {
        "id_reg": 50,
        "row_reg": 51,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Verde jade con cinta blanca",
        "orig_name": "1",
        "orig_id": "1T8IuwHJ1cmnCVPcauIegc4AhlygId3wk",
        "orig_link": "https://drive.google.com/file/d/1T8IuwHJ1cmnCVPcauIegc4AhlygId3wk/view",
        "pro_name": "440_Falda_Razo_Verde_Jade_cinta_blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\440_Falda_Razo_Verde_Jade_cinta_blanca_PRO_v2.jpg",
        "drive_folder_id": "1dTYEJG5_K55D4tU_sjt63Kw8sRUil4e1",
        "obs": "Sujeto intacto maniquí con blusa bordada pavos verdes, faja rayada verde jade y falda de raso verde jade con cinta blanca y bobo plisado sobre fondo #E5E1DE",
        "control_row": 441,
        "source_brain_file": "440_falda_razo_verde_jade_cinta_blanca_pro_v2_fixed_1795025278681.jpg"
    }
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 7):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\9c344366-5494-48ae-a813-1822af06451d")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_7:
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
    for item in DAILY_BATCH_7:
        if "pro_id" in item and item.get("pro_id"):
            print(f"[SKIP] Ya subido: {item['pro_name']} -> ID: {item['pro_id']}")
            continue
        full_p = os.path.join(os.getcwd(), item["local_path"])
        print(f"\nSubiendo {item['pro_name']} a carpeta Drive {item['drive_folder_id']}...")
        cmd = ["gdrive", "mutate", "upload", full_p, "--parent", item["drive_folder_id"]]
        res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        m = re.search(r'ID:\s*([a-zA-Z0-9_-]+)', res.stdout)
        if m:
            file_id = m.group(1)
            item["pro_id"] = file_id
            item["pro_link"] = f"https://drive.google.com/file/d/{file_id}/view"
            print(f"  -> Subido con éxito! ID: {file_id}")
            print(f"  -> Link: {item['pro_link']}")
        else:
            print(f"  -> Error al subir {item['pro_name']}")
            print("  Stdout:", res.stdout)
            print("  Stderr:", res.stderr)
            raise RuntimeError(f"Fallo de subida: {item['pro_name']}")


def register_in_google_sheets():
    print("\n" + "=" * 65)
    print("REGISTRANDO EN GOOGLE SHEETS:")
    print("=" * 65)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 1. Pestaña Registro_Imagenes_Creadas (filas 47 a 51)
    rows_to_append = []
    for item in DAILY_BATCH_7:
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
            formula_pro
        ]
        rows_to_append.append(row)

    start_r = DAILY_BATCH_7[0]["row_reg"]
    end_r = DAILY_BATCH_7[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_7.json")
    with open(batch_json_path, "w", encoding="utf-8") as f:
        json.dump(batch_ops, f, ensure_ascii=False, indent=2)

    print(f"Escribiendo filas {start_r}-{end_r} en Registro_Imagenes_Creadas...")
    cmd = ["gsheets", "mutate", "batch", SPREADSHEET_ID, "-f", batch_json_path]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    print("Respuesta Registro_Imagenes_Creadas:", res.stdout)
    if res.returncode != 0:
        print("Error:", res.stderr)
        raise RuntimeError("Fallo al escribir Registro_Imagenes_Creadas")

    # 2. Pestaña Control_Total_Fotos
    control_ops = []
    for item in DAILY_BATCH_7:
        c_row = item["control_row"]
        print(f"Vinculando fila {c_row} en Control_Total_Fotos para {item['pro_name']}...")
        control_ops.append({
            "op": "write",
            "range": f"Control_Total_Fotos!F{c_row}:I{c_row}",
            "data": [["COMPLETADO", item["pro_name"], item["pro_id"], item["pro_link"]]]
        })
        pro_formula = f'=IMAGE("https://lh3.googleusercontent.com/d/{item["pro_id"]}")'
        control_ops.append({
            "op": "write",
            "range": f"Control_Total_Fotos!L{c_row}",
            "data": [[pro_formula]]
        })

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_7.json")
    with open(control_json_path, "w", encoding="utf-8") as f:
        json.dump(control_ops, f, ensure_ascii=False, indent=2)

    print(f"Actualizando {len(control_ops)//2} filas en Control_Total_Fotos...")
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
        print("\n=== LOTE DIARIO 7 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
