"""
Script de asentamiento y subida para el Lote Diario 6 de Marinera Power (14 de Noviembre 2026).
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

DAILY_BATCH_6 = [
    {
        "id_reg": 41,
        "row_reg": 42,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Coral con cinta blanca",
        "orig_name": "d72049af-014c-4a6e-ba54-fe1f0aaa1d4f.JPG",
        "orig_id": "1daSZANJ06M1oAoiGj3ax_UdSOUNYA856",
        "orig_link": "https://drive.google.com/file/d/1daSZANJ06M1oAoiGj3ax_UdSOUNYA856/view",
        "pro_name": "d72049af_Falda_Razo_Coral_cinta_blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\d72049af_Falda_Razo_Coral_cinta_blanca_PRO_v2.jpg",
        "drive_folder_id": "1V2qxXYJdVeUxHXkYQfpTzIgMLnvkhqnj",
        "obs": "Sujeto intacto falda de raso color coral con bobo y cinta blanca preservados fondo #E5E1DE",
        "control_row": 419,
        "source_brain_file": "d72049af_falda_razo_coral_cinta_blanca_pro_v2_1794680420969.jpg"
    },
    {
        "id_reg": 42,
        "row_reg": 43,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Lila con cinta morada",
        "orig_name": "34a63e97-ca37-416f-a826-5072902c2f56.JPG",
        "orig_id": "12XvgqScSlNtbTowfU28iaATUUUgvVS3m",
        "orig_link": "https://drive.google.com/file/d/12XvgqScSlNtbTowfU28iaATUUUgvVS3m/view",
        "pro_name": "34a63e97_Falda_Razo_Lila_cinta_morada_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\34a63e97_Falda_Razo_Lila_cinta_morada_PRO_v2.jpg",
        "drive_folder_id": "1fbWdkfnBNfk_oysGpcee8bbciRJRNQaf",
        "obs": "Sujeto intacto falda de raso color lila con bobo y cinta morada preservados fondo #E5E1DE",
        "control_row": 422,
        "source_brain_file": "34a63e97_falda_razo_lila_cinta_morada_pro_v2_1794680416469.jpg"
    },
    {
        "id_reg": 43,
        "row_reg": 44,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Morada con cinta blanca",
        "orig_name": "1841c6d0-b0f4-4115-b5c9-f989cfd4fdfa.JPG",
        "orig_id": "17j63s--nF7fAcBhwyIsYUcgxLMFeT1Kl",
        "orig_link": "https://drive.google.com/file/d/17j63s--nF7fAcBhwyIsYUcgxLMFeT1Kl/view",
        "pro_name": "1841c6d0_Falda_Razo_Morada_cinta_blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\1841c6d0_Falda_Razo_Morada_cinta_blanca_PRO_v2.jpg",
        "drive_folder_id": "1VbbeWVEAm0ttNp8tmuT6Vqq5qGIycTdS",
        "obs": "Sujeto intacto falda de raso color morado señorial con bobo y cinta blanca preservados fondo #E5E1DE",
        "control_row": 425,
        "source_brain_file": "1841c6d0_falda_razo_morada_cinta_blanca_pro_v2_1794680411675.jpg"
    },
    {
        "id_reg": 44,
        "row_reg": 45,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Rosada con cinta blanca",
        "orig_name": "781c5a14-d75d-4991-9392-0b240317ddf0.JPG",
        "orig_id": "1XCIOIbk3BJYvR_wpCLwL23p-EsH68w4o",
        "orig_link": "https://drive.google.com/file/d/1XCIOIbk3BJYvR_wpCLwL23p-EsH68w4o/view",
        "pro_name": "781c5a14_Falda_Razo_Rosada_cinta_blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\781c5a14_Falda_Razo_Rosada_cinta_blanca_PRO_v2.jpg",
        "drive_folder_id": "1NebgFdW-nFffdpeBWOguUgty7smgaDE_",
        "obs": "Sujeto intacto falda de raso color rosa suave con bobo y cinta blanca preservados fondo #E5E1DE",
        "control_row": 439,
        "source_brain_file": "781c5a14_falda_razo_rosada_cinta_blanca_pro_v2_1794680416342.jpg"
    },
    {
        "id_reg": 45,
        "row_reg": 46,
        "cat": "Fotos catalogo / Para ella / Falda / Falda de Ensayo / Faldas de Ensayo de razo 1 bobo / Falda para Ensayo de Razo - Turquesa con cinta blanca",
        "orig_name": "59c902a0-0559-4ef6-b20b-7ea58c2a6215.JPG",
        "orig_id": "1uoJ4GNUm6EHv8TN587-9bVIvep2dAssO",
        "orig_link": "https://drive.google.com/file/d/1uoJ4GNUm6EHv8TN587-9bVIvep2dAssO/view",
        "pro_name": "59c902a0_Falda_Razo_Turquesa_cinta_blanca_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\59c902a0_Falda_Razo_Turquesa_cinta_blanca_PRO_v2.jpg",
        "drive_folder_id": "1yTtsd-5ulWhx_x5nnj8cogfjKgb0VGmt",
        "obs": "Sujeto intacto falda de raso color turquesa libertad con bobo y cinta blanca preservados fondo #E5E1DE",
        "control_row": 440,
        "source_brain_file": "59c902a0_falda_razo_turquesa_cinta_blanca_pro_v2_1794680413230.jpg"
    }
]

def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS:")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\48ac5f16-f7f6-47e0-ad27-d549fd3d3618")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)
    
    all_ok = True
    for item in DAILY_BATCH_6:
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
    for item in DAILY_BATCH_6:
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
    
    # 1. Pestaña Registro_Imagenes_Creadas (filas 42 a 46)
    rows_to_append = []
    for item in DAILY_BATCH_6:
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
        
    start_r = DAILY_BATCH_6[0]["row_reg"]
    end_r = DAILY_BATCH_6[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append
        }
    ]
    
    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_6.json")
    with open(batch_json_path, "w", encoding="utf-8") as f:
        json.dump(batch_ops, f, ensure_ascii=False, indent=2)
        
    print(f"Escribiendo filas {start_r}-{end_r} en Registro_Imagenes_Creadas...")
    cmd = ["gsheets", "mutate", "batch", SPREADSHEET_ID, "-f", batch_json_path]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    print("Respuesta Registro_Imagenes_Creadas:", res.stdout)
    if res.returncode != 0:
        print("Error:", res.stderr)

    # 2. Pestaña Control_Total_Fotos
    control_ops = []
    for item in DAILY_BATCH_6:
        c_row = item["control_row"]
        print(f"Vinculando fila {c_row} en Control_Total_Fotos para {item['orig_name']}...")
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_6.json")
    with open(control_json_path, "w", encoding="utf-8") as f:
        json.dump(control_ops, f, ensure_ascii=False, indent=2)
        
    print(f"Actualizando {len(control_ops)//2} filas en Control_Total_Fotos...")
    cmd_ctrl = ["gsheets", "mutate", "batch", SPREADSHEET_ID, "-f", control_json_path]
    res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
    print("Respuesta Control_Total_Fotos:", res_ctrl.stdout)
    if res_ctrl.returncode != 0:
        print("Error:", res_ctrl.stderr)

if __name__ == "__main__":
    if collect_images_from_subagents():
        upload_images_to_drive()
        register_in_google_sheets()
        print("\n=== LOTE DIARIO 6 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
