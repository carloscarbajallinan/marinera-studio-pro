"""
Script de asentamiento y subida para el Lote Diario 15 de Marinera Power (30 de Noviembre 2026).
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

DAILY_BATCH_15 = [
    {
        "id_reg": 86,
        "row_reg": 87,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga Larga Escote Rosado",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Tafeta Manga Larga Escote Rosado_Pro",
        "orig_name": "1",
        "orig_id": "10UUcKAaLBY2w__om_PPQtU2_CajQyfMa",
        "orig_link": "https://drive.google.com/file/d/10UUcKAaLBY2w__om_PPQtU2_CajQyfMa/view",
        "pro_name": "670_Traje_Bordado_Tafeta_MLarga_Escote_Rosado_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\670_Traje_Bordado_Tafeta_MLarga_Escote_Rosado_PRO_v2.jpg",
        "drive_folder_id": "1DnYj5SYFpcPdD3-YAAH3POcMrFuCwaK-",
        "obs": "Sujeto intacto maniquí crema con remate plano de madera y alfiler dorado, vestido tafeta rojo/fucsia intenso manga larga con bordados florales rosados/crema/dorados en escote, puños, pretina y faldón, alforzas horizontales y doble plisado rojo con filo crema/beige en fondo #E5E1DE",
        "control_row": 671,
        "source_brain_file": "670_traje_bordado_tafeta_mlarga_escote_rosado_pro_v2_1796061870604.jpg",
    },
    {
        "id_reg": 87,
        "row_reg": 88,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga Larga Flores Laterales",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Tafeta Manga Larga Flores Laterales_Pro",
        "orig_name": "1",
        "orig_id": "1coPxw0Qsnqobq9kC548refwcZ4_ND2Km",
        "orig_link": "https://drive.google.com/file/d/1coPxw0Qsnqobq9kC548refwcZ4_ND2Km/view",
        "pro_name": "674_Traje_Bordado_Tafeta_MLarga_Flores_Laterales_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\674_Traje_Bordado_Tafeta_MLarga_Flores_Laterales_PRO_v2.jpg",
        "drive_folder_id": "1EnEKjtu1kZ-HKVH5FEerITXoa1WKhe_5",
        "obs": "Sujeto intacto maniquí crema con remate plano de madera y alfiler dorado, vestido tafeta rojo teja/terracota satinado manga larga con bordados florales laterales crema/dorado en torso, pretina, puños y falda, alforzas horizontales y doble plisado rojo con filo marfil en fondo #E5E1DE",
        "control_row": 675,
        "source_brain_file": "674_traje_bordado_tafeta_mlarga_flores_laterales_pro_v2_1796061878759.jpg",
    },
    {
        "id_reg": 88,
        "row_reg": 89,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga Larga Morado Fucsia",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Tafeta Manga Larga Morado Fucsia_Pro",
        "orig_name": "1",
        "orig_id": "1fX9NT7hLDqB21laKhnuwbInbV6yCgumw",
        "orig_link": "https://drive.google.com/file/d/1fX9NT7hLDqB21laKhnuwbInbV6yCgumw/view",
        "pro_name": "684_Traje_Bordado_Tafeta_MLarga_Morado_Fucsia_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\684_Traje_Bordado_Tafeta_MLarga_Morado_Fucsia_PRO_v2.jpg",
        "drive_folder_id": "1FrHhs2xnXsKpG6ZeCT1eDo612V5N-jNG",
        "obs": "Sujeto intacto maniquí crema con remate plano de madera y base circular, vestido tafeta morado intenso manga larga con bordados florales fucsia/rosado y hojas turquesa en torso, pretina, puños y faldón, y doble plisado inferior morado con filo fucsia vibrante en fondo #E5E1DE",
        "control_row": 685,
        "source_brain_file": "684_traje_bordado_tafeta_mlarga_morado_fucsia_pro_v2_1796061902581.jpg",
    },
    {
        "id_reg": 89,
        "row_reg": 90,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga 3/4 sin bobos",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Tradicional_Pro / Traje mochero_Pro / Traje Mochero Manga 3-4 sin bobos_Pro",
        "orig_name": "02190BA3-8247-4C3E-A84B-C5E6FD082D5A_1_102_o.jpeg",
        "orig_id": "1X8hw5xn9fa-9C7zvAujPOSM_XUhjXtUs",
        "orig_link": "https://drive.google.com/file/d/1X8hw5xn9fa-9C7zvAujPOSM_XUhjXtUs/view",
        "pro_name": "688_Traje_Mochero_M34_Sin_Bobos_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\688_Traje_Mochero_M34_Sin_Bobos_PRO_v2.jpg",
        "drive_folder_id": "1rwg90vs_GgFI67rkifU0yjyOj4i2oJIR",
        "obs": "Sujeto intacto maniquí crema con remate torneado y base circular de madera limpia (sin mano superior izquierda ni alfombra/zócalo), blusa amarillo pálido con bordados de olas terracota y falda mochera naranja/teja plisada extendida con espirales amarillo/blanco y blonda floral en fondo #E5E1DE",
        "control_row": 689,
        "source_brain_file": "688_traje_mochero_m34_sin_bobos_pro_v2_1796061884370.jpg",
    },
    {
        "id_reg": 90,
        "row_reg": 91,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga corta falda 1 bobos",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Tradicional_Pro / Traje mochero_Pro / Traje Mochero Manga corta falda 1 bobos_Pro",
        "orig_name": "IMG_6405.JPG",
        "orig_id": "1E5STV-XkHFSFAZlGD1bHD3uEum7IgtLk",
        "orig_link": "https://drive.google.com/file/d/1E5STV-XkHFSFAZlGD1bHD3uEum7IgtLk/view",
        "pro_name": "699_Traje_Mochero_MCorta_Falda_1_Bobo_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\699_Traje_Mochero_MCorta_Falda_1_Bobo_PRO_v2.jpg",
        "drive_folder_id": "19B6PJT1LpNplWlCCC6m3M2i1JNZN0YZF",
        "obs": "Sujeto intacto maniquí crema con remate plano y base circular de madera, blusa blanca bordada en verde esmeralda con bordes festoneados, pretina y falda mochera verde esmeralda satinada con alforzas, encaje amarillo y plisado inferior con espirales amarillas/verdes en fondo #E5E1DE",
        "control_row": 700,
        "source_brain_file": "699_traje_mochero_mcorta_falda_1_bobo_pro_v2_1796061969949.jpg",
    },
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 15):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\5e3d140a-e43f-4e3b-8a40-73a05028216e")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_15:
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
    for item in DAILY_BATCH_15:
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
    for item in DAILY_BATCH_15:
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

    start_r = DAILY_BATCH_15[0]["row_reg"]
    end_r = DAILY_BATCH_15[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_15.json")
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
    for item in DAILY_BATCH_15:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_15.json")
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
        print("\n=== LOTE DIARIO 15 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
