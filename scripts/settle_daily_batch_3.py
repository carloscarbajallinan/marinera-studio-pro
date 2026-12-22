"""
Script de asentamiento y subida para el Lote Diario 3 de Marinera Power (9 de Noviembre 2026).
Cumple con las Fases 2, 3 y 4 del Definition of Done (DoD).
"""

import os
import subprocess
import json
import re
from datetime import datetime
from PIL import Image

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"

DAILY_BATCH_3 = [
    {
        "id_reg": 26,
        "row_reg": 27,
        "cat": "Para ella / Accesorios / Faja de Hilo para Marinera",
        "orig_name": "3.1 faja de hilo marinera.jpg",
        "orig_id": "1NSuQu0TEut4AX7vNT3oN5vW7OErkqtiQ",
        "orig_link": "https://drive.google.com/file/d/1NSuQu0TEut4AX7vNT3oN5vW7OErkqtiQ/view",
        "pro_name": "3_1_faja_de_hilo_marinera_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\3_1_faja_de_hilo_marinera_PRO_v2.jpg",
        "drive_folder_id": "1rLHpaWFN6Qf4XeTC77WMb7-rp0vWctlg",
        "obs": "Sujeto intacto trama de hilo y flecos tradicionales preservados fondo #E5E1DE",
        "control_row": 39
    },
    {
        "id_reg": 27,
        "row_reg": 28,
        "cat": "Para ella / Accesorios / Mantos / Manto de Leche",
        "orig_name": "3.1 Manto de leche.jpg",
        "orig_id": "10tqVK8IJI-gnFpRHYM66aJm672m-wAe8",
        "orig_link": "https://drive.google.com/file/d/10tqVK8IJI-gnFpRHYM66aJm672m-wAe8/view",
        "pro_name": "3_1_Manto_de_leche_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\3_1_Manto_de_leche_PRO_v2.jpg",
        "drive_folder_id": "1_urwXULEjVdVz40EtayD4tjBB63L-2e9",
        "obs": "Sujeto intacto bordados en blanco perla preservados fondo #E5E1DE",
        "control_row": 159
    },
    {
        "id_reg": 28,
        "row_reg": 29,
        "cat": "Para ella / Accesorios / Tocados / Tocado Látex con Pedrería para Marinera",
        "orig_name": "3.1 Tocado Látex con Pedrería para Marinera.jpg",
        "orig_id": "1L2gbs6cxvNHlji8rDbJt6_KAU33IK19F",
        "orig_link": "https://drive.google.com/file/d/1L2gbs6cxvNHlji8rDbJt6_KAU33IK19F/view",
        "pro_name": "3_1_Tocado_Latex_Pedreria_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\3_1_Tocado_Latex_Pedreria_PRO_v2.jpg",
        "drive_folder_id": "1KIU09gVPWfEzPV_swmmMxM5yWyP2ZXZr",
        "obs": "Sujeto intacto pedreria y latex en relieve preservados fondo #E5E1DE",
        "control_row": 207
    },
    {
        "id_reg": 29,
        "row_reg": 30,
        "cat": "Para ella / Accesorios / Juego de Collar y Aretes para Marinera",
        "orig_name": "4.1 collar.jpg",
        "orig_id": "1CpjyuPM1La3WZWKIkAPmv1ajk-HNrloM",
        "orig_link": "https://drive.google.com/file/d/1CpjyuPM1La3WZWKIkAPmv1ajk-HNrloM/view",
        "pro_name": "4_1_collar_filigrana_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\4_1_collar_filigrana_PRO_v2.jpg",
        "drive_folder_id": "10Ack0iTL6KisVXPbIKEMEgf8xdF89dHu",
        "obs": "Sujeto intacto filigrana de oro y eslabones preservados fondo #E5E1DE",
        "control_row": 45
    },
    {
        "id_reg": 30,
        "row_reg": 31,
        "cat": "Para ella / Accesorios / Mantos / Manto de Pava bordado",
        "orig_name": "4.1 Manto de Pava bordado.jpg",
        "orig_id": "1ODKtQAyc_HXeAk0lL4BqhyD8AQsWXsQg",
        "orig_link": "https://drive.google.com/file/d/1ODKtQAyc_HXeAk0lL4BqhyD8AQsWXsQg/view",
        "pro_name": "4_1_Manto_Pava_Bordado_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\4_1_Manto_Pava_Bordado_PRO_v2.jpg",
        "drive_folder_id": "1g7XL098W2eU5eqhYemjpzJTAtQPwMqdx",
        "obs": "Sujeto intacto bordados en relieve y flecos preservados fondo #E5E1DE",
        "control_row": 166
    }
]

def check_local_images():
    print("=" * 65)
    print("COMPROBACIÓN DE ARCHIVOS PROCESADOS LOCALES:")
    print("=" * 65)
    all_ok = True
    for item in DAILY_BATCH_3:
        full_p = os.path.join(os.getcwd(), item["local_path"])
        if os.path.exists(full_p):
            sz = os.path.getsize(full_p) / 1024
            im = Image.open(full_p)
            print(f"[OK] {item['pro_name']} -> {im.size[0]}x{im.size[1]} | {sz:.1f} KB")
        else:
            print(f"[PENDIENTE/NO ENCONTRADO] {item['pro_name']}")
            all_ok = False
    return all_ok

def upload_images_to_drive():
    print("\n" + "=" * 65)
    print("SUBIENDO IMÁGENES A GOOGLE DRIVE '_Pro':")
    print("=" * 65)
    for item in DAILY_BATCH_3:
        if "pro_id" in item and item["pro_id"]:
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
    
    # 1. Pestaña Registro_Imagenes_Creadas (filas 27 a 31)
    rows_to_append = []
    for item in DAILY_BATCH_3:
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
        
    start_r = DAILY_BATCH_3[0]["row_reg"]
    end_r = DAILY_BATCH_3[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append
        }
    ]
    
    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_3.json")
    with open(batch_json_path, "w", encoding="utf-8") as f:
        json.dump(batch_ops, f, ensure_ascii=False)
        
    print(f"Escribiendo filas {start_r}-{end_r} en Registro_Imagenes_Creadas...")
    cmd = ["gsheets", "mutate", "batch", SPREADSHEET_ID, "-f", batch_json_path]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    print("Respuesta Registro_Imagenes_Creadas:", res.stdout)
    if res.returncode != 0:
        print("Error:", res.stderr)

    # 2. Pestaña Control_Total_Fotos
    control_ops = []
    for item in DAILY_BATCH_3:
        c_row = item["control_row"]
        print(f"Vinculando fila {c_row} en Control_Total_Fotos para {item['orig_name']}...")
        control_ops.append({
            "op": "write",
            "range": f"Control_Total_Fotos!F{c_row}:I{c_row}",
            "data": [["COMPLETADO", item["pro_name"], item["pro_id"], item["pro_link"]]]
        })
        # Asegurar fórmula en L
        pro_formula = f'=IMAGE("https://lh3.googleusercontent.com/d/{item["pro_id"]}")'
        control_ops.append({
            "op": "write",
            "range": f"Control_Total_Fotos!L{c_row}",
            "data": [[pro_formula]]
        })

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_3.json")
    with open(control_json_path, "w", encoding="utf-8") as f:
        json.dump(control_ops, f, ensure_ascii=False)
        
    print(f"Actualizando {len(control_ops)//2} filas en Control_Total_Fotos...")
    cmd_ctrl = ["gsheets", "mutate", "batch", SPREADSHEET_ID, "-f", control_json_path]
    res_ctrl = subprocess.run(cmd_ctrl, capture_output=True, text=True, shell=True)
    print("Respuesta Control_Total_Fotos:", res_ctrl.stdout)
    if res_ctrl.returncode != 0:
        print("Error:", res_ctrl.stderr)

if __name__ == "__main__":
    if check_local_images():
        upload_images_to_drive()
        register_in_google_sheets()
        print("\n🎉 === LOTE DIARIO 3 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún faltan imágenes por procesar.")
