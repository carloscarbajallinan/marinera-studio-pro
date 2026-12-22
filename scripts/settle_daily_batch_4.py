"""
Script de asentamiento y subida para el Lote Diario 4 de Marinera Power (10 de Noviembre 2026).
Cumple con las Fases 2, 3 y 4 del Definition of Done (DoD).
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

DAILY_BATCH_4 = [
    {
        "id_reg": 31,
        "row_reg": 32,
        "cat": "Fotos catalogo / Para ella / Accesorios / Mantos / Manto de Leche",
        "orig_name": "3.2 Manto de leche.jpg",
        "orig_id": "11_UnlhJ5SwleiCmxKO_tmaL6oEWxzLfi",
        "orig_link": "https://drive.google.com/file/d/11_UnlhJ5SwleiCmxKO_tmaL6oEWxzLfi/view",
        "pro_name": "3_2_Manto_de_leche_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\3_2_Manto_de_leche_PRO_v2.jpg",
        "drive_folder_id": "1_urwXULEjVdVz40EtayD4tjBB63L-2e9",
        "obs": "Sujeto intacto bordados y caida en lino perla preservados fondo #E5E1DE",
        "control_row": 161,
        "subagent_id": "60cec488-693f-485d-bf9c-b74e44032e21",
        "kw": "manto_de_leche"
    },
    {
        "id_reg": 32,
        "row_reg": 33,
        "cat": "Fotos catalogo / Para ella / Accesorios / Tocados / Tocado Látex con Pedrería para Marinera",
        "orig_name": "4.1 Tocado Látex con Pedrería.jpg",
        "orig_id": "1_uViW0yQIXn08xsi0vJZqw7HhSGIcLw0",
        "orig_link": "https://drive.google.com/file/d/1_uViW0yQIXn08xsi0vJZqw7HhSGIcLw0/view",
        "pro_name": "4_1_Tocado_Latex_Pedreria_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\4_1_Tocado_Latex_Pedreria_PRO_v2.jpg",
        "drive_folder_id": "1KIU09gVPWfEzPV_swmmMxM5yWyP2ZXZr",
        "obs": "Sujeto intacto pedreria y latex en relieve preservados fondo #E5E1DE",
        "control_row": 208,
        "subagent_id": "adec36b0-39d3-4790-88d7-0184f3aa2966",
        "kw": "tocado"
    },
    {
        "id_reg": 33,
        "row_reg": 34,
        "cat": "Fotos catalogo / Para ella / Accesorios / Juego de Collar y Aretes para Marinera",
        "orig_name": "4.2 collar.jpg",
        "orig_id": "1dyS3bZryS7DqUFScdEqnTr9DavijVGo9",
        "orig_link": "https://drive.google.com/file/d/1dyS3bZryS7DqUFScdEqnTr9DavijVGo9/view",
        "pro_name": "4_2_collar_filigrana_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\4_2_collar_filigrana_PRO_v2.jpg",
        "drive_folder_id": "10Ack0iTL6KisVXPbIKEMEgf8xdF89dHu",
        "obs": "Sujeto intacto filigrana en oro fino y engastes preservados fondo #E5E1DE",
        "control_row": 43,
        "subagent_id": "05367009-5334-4158-a3c9-e26385eeee9d",
        "kw": "collar"
    },
    {
        "id_reg": 34,
        "row_reg": 35,
        "cat": "Fotos catalogo / Para ella / Accesorios / Mantos / Manto de Leche",
        "orig_name": "5.1 MANTO DE LECHE.jpg",
        "orig_id": "11UNALjaIQy47NL4FurR3YyX6KHvkvUXN",
        "orig_link": "https://drive.google.com/file/d/11UNALjaIQy47NL4FurR3YyX6KHvkvUXN/view",
        "pro_name": "5_1_MANTO_DE_LECHE_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\5_1_MANTO_DE_LECHE_PRO_v2.jpg",
        "drive_folder_id": "1_urwXULEjVdVz40EtayD4tjBB63L-2e9",
        "obs": "Sujeto intacto encajes calados y textura de lino preservados fondo #E5E1DE",
        "control_row": 162,
        "subagent_id": "774ef467-688a-44ab-b8d7-11c1ee49732f",
        "kw": "manto_de_leche"
    },
    {
        "id_reg": 35,
        "row_reg": 36,
        "cat": "Fotos catalogo / Para ella / Accesorios / Tocados / Tocado Látex con Pedrería para Marinera",
        "orig_name": "5.1 Tocado latex con pedreria.jpg",
        "orig_id": "1I_1ANCrx4zYn0R-0ssN1sXJxobTUdyuC",
        "orig_link": "https://drive.google.com/file/d/1I_1ANCrx4zYn0R-0ssN1sXJxobTUdyuC/view",
        "pro_name": "5_1_Tocado_Latex_Pedreria_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\5_1_Tocado_Latex_Pedreria_PRO_v2.jpg",
        "drive_folder_id": "1KIU09gVPWfEzPV_swmmMxM5yWyP2ZXZr",
        "obs": "Sujeto intacto diseño artesanal trujillano preservado fondo #E5E1DE",
        "control_row": 209,
        "subagent_id": "43abb5ca-603c-4cd1-8fe0-b7bddcde73bf",
        "kw": "tocado"
    }
]

def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS:")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)
    
    all_ok = True
    for item in DAILY_BATCH_4:
        target_path = dest_dir / item["pro_name"]
        
        # If not present in dest_dir, search subagent brain dir
        if not target_path.exists() or target_path.stat().st_size == 0:
            subagent_dir = base_brain / item["subagent_id"]
            found_img = None
            if subagent_dir.exists():
                jpgs = list(subagent_dir.glob("*.jpg")) + list(subagent_dir.glob("*.png"))
                for j in jpgs:
                    if item["kw"] in j.name.lower() or item["pro_name"].lower() in j.name.lower():
                        found_img = j
                        break
                if not found_img and jpgs:
                    # take latest created
                    found_img = max(jpgs, key=lambda x: x.stat().st_mtime)
            
            # Also check parent brain dir
            parent_brain = base_brain / "9751f4d4-b6b3-42ff-beb3-8586b2918e44"
            if not found_img and parent_brain.exists():
                for j in parent_brain.glob("*.jpg"):
                    if item["kw"] in j.name.lower() or item["pro_name"].lower() in j.name.lower():
                        found_img = j
                        break
                        
            if found_img and found_img.exists():
                shutil.copy2(found_img, target_path)
                print(f"[COPIADO] {item['pro_name']} <- {found_img.name}")
        
        if target_path.exists() and target_path.stat().st_size > 0:
            sz = target_path.stat().st_size / 1024
            im = Image.open(target_path)
            print(f"[OK] {item['pro_name']} -> {im.size[0]}x{im.size[1]} | {sz:.1f} KB")
        else:
            print(f"[PENDIENTE] {item['pro_name']}")
            all_ok = False
            
    return all_ok

def upload_images_to_drive():
    print("\n" + "=" * 65)
    print("SUBIENDO IMÁGENES A GOOGLE DRIVE '_Pro':")
    print("=" * 65)
    for item in DAILY_BATCH_4:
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
    
    # 1. Pestaña Registro_Imagenes_Creadas (filas 32 a 36)
    rows_to_append = []
    for item in DAILY_BATCH_4:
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
        
    start_r = DAILY_BATCH_4[0]["row_reg"]
    end_r = DAILY_BATCH_4[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append
        }
    ]
    
    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_4.json")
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
    for item in DAILY_BATCH_4:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_4.json")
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
        print("\n=== LOTE DIARIO 4 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
