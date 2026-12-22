"""
Script de asentamiento y subida para el Lote Diario 14 de Marinera Power (29 de Noviembre 2026).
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

DAILY_BATCH_14 = [
    {
        "id_reg": 81,
        "row_reg": 82,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga 3/4 con cola bordada",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Tafeta Manga 3/4 con cola bordada_Pro",
        "orig_name": "1",
        "orig_id": "1OOYkFH3jr0ed9JwpXmqoz16PCAldX9Zx",
        "orig_link": "https://drive.google.com/file/d/1OOYkFH3jr0ed9JwpXmqoz16PCAldX9Zx/view",
        "pro_name": "628_Traje_Bordado_Tafeta_M34_Cola_Bordada_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\628_Traje_Bordado_Tafeta_M34_Cola_Bordada_PRO_v2.jpg",
        "drive_folder_id": "1rkQDuztZBD-NTuV5ykDQ4_yp1jIl5kix",
        "obs": "Sujeto intacto maniquí crema con remate plano y base circular de madera, vestido tafeta fucsia/magenta escote corazón y mangas 3/4 ondeadas con bordados florales rosados/lilas/verdes, pretina bordada, sobrefalda/peplum bordada y plisado inferior rosa pálido con filo fucsia en fondo #E5E1DE",
        "control_row": 629,
        "source_brain_file": "628_traje_bordado_tafeta_m34_cola_bordada_pro_v2_fix1_1795997497661.jpg",
    },
    {
        "id_reg": 82,
        "row_reg": 83,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga 3/4 Flores Celeste",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Tafeta Manga 3/4 Flores Celeste_Pro",
        "orig_name": "1",
        "orig_id": "1nbe_rW0qcYkA_5QFkyATjhn2sl6Fdaqe",
        "orig_link": "https://drive.google.com/file/d/1nbe_rW0qcYkA_5QFkyATjhn2sl6Fdaqe/view",
        "pro_name": "635_Traje_Bordado_Tafeta_M34_Flores_Celeste_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\635_Traje_Bordado_Tafeta_M34_Flores_Celeste_PRO_v2.jpg",
        "drive_folder_id": "15VvX6DL2KS2UN6eGxcq4zmbD2T114b6K",
        "obs": "Sujeto intacto maniquí crema con remate plano de madera y 3 alfileres dorados, blusa celeste satinada con vivo azul marino y mangas 3/4, bordados florales azul/blanco/dorado, pretina y falda azul petróleo con alforzas, espirales bordados y plisado inferior con filo dorado/beige en fondo #E5E1DE",
        "control_row": 636,
        "source_brain_file": "635_traje_bordado_tafeta_m34_flores_celeste_pro_v2_1795997430718.jpg",
    },
    {
        "id_reg": 83,
        "row_reg": 84,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga 3/4 Flores Rosadas",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Tafeta Manga 3/4 Flores Rosadas_Pro",
        "orig_name": "1",
        "orig_id": "1TnlUwsZfsGT_29BCroBzYsHJcxV7QM85",
        "orig_link": "https://drive.google.com/file/d/1TnlUwsZfsGT_29BCroBzYsHJcxV7QM85/view",
        "pro_name": "643_Traje_Bordado_Tafeta_M34_Flores_Rosadas_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\643_Traje_Bordado_Tafeta_M34_Flores_Rosadas_PRO_v2.jpg",
        "drive_folder_id": "1bnmjk6eaFav0RUiPAYPvdJ3nfMK4QvbL",
        "obs": "Sujeto intacto maniquí negro con base circular de madera limpia (sin bolsa azul ni prendas de fondo), vestido tafeta durazno/rosado pastel mangas 3/4 con bordados florales fucsia/rosado y tallos verdes, alforzas horizontales y plisado durazno con filo magenta en fondo #E5E1DE",
        "control_row": 644,
        "source_brain_file": "643_traje_bordado_tafeta_m34_flores_rosadas_pro_v2_1795997458844.jpg",
    },
    {
        "id_reg": 84,
        "row_reg": 85,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga Larga Escote Fucsia",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Tafeta Manga Larga Escote Fucsia_Pro",
        "orig_name": "1",
        "orig_id": "1VIv4x2jIUI2-Cv4Ay4NLMiHqPiKA_p1O",
        "orig_link": "https://drive.google.com/file/d/1VIv4x2jIUI2-Cv4Ay4NLMiHqPiKA_p1O/view",
        "pro_name": "649_Traje_Bordado_Tafeta_MLarga_Escote_Fucsia_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\649_Traje_Bordado_Tafeta_MLarga_Escote_Fucsia_PRO_v2.jpg",
        "drive_folder_id": "1xU74OJyd-LDWUs_O_x0vq55YLikN_1KJ",
        "obs": "Sujeto intacto maniquí crema con remate alto torneado de madera, vestido tafeta marfil/perla manga larga ligeramente abullonada con bordados florales fucsia/amarillo/verde en escote, pecho, puños, pretina y falda, alforzas, greca blanca recogida y plisado marfil en fondo #E5E1DE",
        "control_row": 650,
        "source_brain_file": "649_traje_bordado_tafeta_mlarga_escote_fucsia_pro_v2_1795997455964.jpg",
    },
    {
        "id_reg": 85,
        "row_reg": 86,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Elegante / Trajes Elegante con Bordados / Traje Bordado Tafeta Manga Larga Escote Monocromático",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Elegante_Pro / Trajes Elegante con Bordados_Pro / Traje Bordado Tafeta Manga Larga Escote Monocromático_Pro",
        "orig_name": "1",
        "orig_id": "1rBz1KxUCt-yFvugOg0zwks-mvFm7vzRC",
        "orig_link": "https://drive.google.com/file/d/1rBz1KxUCt-yFvugOg0zwks-mvFm7vzRC/view",
        "pro_name": "655_Traje_Bordado_Tafeta_MLarga_Escote_Monocromatico_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\655_Traje_Bordado_Tafeta_MLarga_Escote_Monocromatico_PRO_v2.jpg",
        "drive_folder_id": "1WV-k8e8KkEaPwDndewTiTZMyvQcu5cdb",
        "obs": "Sujeto intacto maniquí negro con aro y base circular de madera limpia (sin mano/prenda lateral ni objetos de fondo), vestido vino/guinda satinado manga larga escote cuadrado festoneado con bordado floral monocromático crema/blanco, alforzas, bobo blanco y doble plisado vino/blanco en fondo #E5E1DE",
        "control_row": 656,
        "source_brain_file": "655_traje_bordado_tafeta_mlarga_escote_monocromatico_pro_v2_1795997470411.jpg",
    },
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 14):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\20797c52-3895-45f3-9d68-14b2b21cc3bc")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_14:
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
    for item in DAILY_BATCH_14:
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
    for item in DAILY_BATCH_14:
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

    start_r = DAILY_BATCH_14[0]["row_reg"]
    end_r = DAILY_BATCH_14[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_14.json")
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
    for item in DAILY_BATCH_14:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_14.json")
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
        print("\n=== LOTE DIARIO 14 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
