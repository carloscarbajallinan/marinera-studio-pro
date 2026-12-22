"""
Script de asentamiento y subida para el Lote Diario 16 de Marinera Power (01 de Diciembre 2026).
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

DAILY_BATCH_16 = [
    {
        "id_reg": 91,
        "row_reg": 92,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga corta falda 2 bobos",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Tradicional_Pro / Traje mochero_Pro / Traje Mochero Manga corta falda 2 bobos_Pro",
        "orig_name": "506022568_683584097998439_5290839247550060621_n.jpg",
        "orig_id": "1RFjUgs9FqX2OnkXTOU6nxCsipA8Vt_7K",
        "orig_link": "https://drive.google.com/file/d/1RFjUgs9FqX2OnkXTOU6nxCsipA8Vt_7K/view",
        "pro_name": "704_Traje_Mochero_MCorta_Falda_2_Bobos_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\704_Traje_Mochero_MCorta_Falda_2_Bobos_PRO_v2.jpg",
        "drive_folder_id": "1uaATEq3hTstbMA_3x4zCNhqwbjxywYIl",
        "obs": "Sujeto intacto bailarina descalza en giro sosteniendo pañuelo blanco de encaje (sin logos MP/Marinera con Tradición ni fondo exterior), blusa manga corta azul marino con bordado floral cobre/dorado, pretina y falda azul marino amplia con espirales cobre/dorado y 2 bobos plisados en fondo #E5E1DE",
        "control_row": 705,
        "source_brain_file": "704_traje_mochero_mcorta_falda_2_bobos_pro_v2_1796148320007.jpg",
    },
    {
        "id_reg": 92,
        "row_reg": 93,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga Larga bobo recogido",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Tradicional_Pro / Traje mochero_Pro / Traje Mochero Manga Larga bobo recogido_Pro",
        "orig_name": "1",
        "orig_id": "11HcezMCT0CzE3YWNGSbWlRkSp6vSmuZe",
        "orig_link": "https://drive.google.com/file/d/11HcezMCT0CzE3YWNGSbWlRkSp6vSmuZe/view",
        "pro_name": "721_Traje_Mochero_MLarga_Bobo_Recogido_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\721_Traje_Mochero_MLarga_Bobo_Recogido_PRO_v2.jpg",
        "drive_folder_id": "1AuaaZM6gprBX59IXoT7hWh-lTqM0yUmu",
        "obs": "Sujeto intacto maniquí crema con remate plano de madera y alfiler, blusa blanca manga larga con cuello cuadrado terracota bordado en blanco y encaje plisado blanco, puños bordados, pretina y falda satinada terracota/cobre con alforzas, bordados en espiral blanco, bobo recogido con ribete blanco y enagua crema asomando en fondo #E5E1DE",
        "control_row": 722,
        "source_brain_file": "721_traje_mochero_mlarga_bobo_recogido_pro_v2_1796148307850.jpg",
    },
    {
        "id_reg": 93,
        "row_reg": 94,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga larga con bobos",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Tradicional_Pro / Traje mochero_Pro / Traje Mochero Manga larga con bobos_Pro",
        "orig_name": "1",
        "orig_id": "1waO4KguMeexdWlv12zJSL85s6kf5xfnZ",
        "orig_link": "https://drive.google.com/file/d/1waO4KguMeexdWlv12zJSL85s6kf5xfnZ/view",
        "pro_name": "726_Traje_Mochero_MLarga_Con_Bobos_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\726_Traje_Mochero_MLarga_Con_Bobos_PRO_v2.jpg",
        "drive_folder_id": "1TdEuCCk0AJapuE0Dbt358-VabVzw8MHU",
        "obs": "Sujeto intacto maniquí negro con alfiler y base circular de madera limpia (sin entorno de tienda ni bolsa azul), vestido fucsia intenso manga larga con cuello cuadrado de encaje plisado blanco y bordado en espiral blanco, puños bordados, pretina, alforzas, bobo recogido blanco, faldón plisado vertical fucsia y vuelo plisado blanco inferior en fondo #E5E1DE",
        "control_row": 727,
        "source_brain_file": "726_traje_mochero_mlarga_con_bobos_pro_v2_1796148308591.jpg",
    },
    {
        "id_reg": 94,
        "row_reg": 95,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje mochero / Traje Mochero Manga larga sin bobos",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Tradicional_Pro / Traje mochero_Pro / Traje Mochero Manga larga sin bobos_Pro",
        "orig_name": "1",
        "orig_id": "11pjFJPFrFCYZvix4x7y4VYnxb00Y0o1e",
        "orig_link": "https://drive.google.com/file/d/11pjFJPFrFCYZvix4x7y4VYnxb00Y0o1e/view",
        "pro_name": "741_Traje_Mochero_MLarga_Sin_Bobos_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\741_Traje_Mochero_MLarga_Sin_Bobos_PRO_v2.jpg",
        "drive_folder_id": "1NbamZ01K-MrwyfMEEPYQ7zfkFZjDFPLk",
        "obs": "Sujeto intacto maniquí crema con remate plano de madera, alfiler y base de madera asomando abajo, vestido blanco satinado manga larga con bordados en espiral morado/índigo en cuello cuadrado, pechera, puños, pretina y falda, alforzas horizontales, lazos/rositas de cinta blanca y doble plisado blanco inferior en fondo #E5E1DE",
        "control_row": 742,
        "source_brain_file": "741_traje_mochero_mlarga_sin_bobos_pro_v2_1796148300266.jpg",
    },
    {
        "id_reg": 95,
        "row_reg": 96,
        "cat": "Fotos catalogo / Para ella / Trajes completos / Traje Tradicional / Traje Morrope / Traje Mórrope de Lambayeque Celeste",
        "pro_path": "Fotos catalogo PRO / Para ella_Pro / Trajes completos_Pro / Traje Tradicional_Pro / Traje Morrope_Pro / Traje Mórrope de Lambayeque Celeste_Pro",
        "orig_name": "1",
        "orig_id": "1eFlMz0-XNx8Yv6ibfQ6qZmQcF-dtOlAi",
        "orig_link": "https://drive.google.com/file/d/1eFlMz0-XNx8Yv6ibfQ6qZmQcF-dtOlAi/view",
        "pro_name": "747_Traje_Morrope_Lambayeque_Celeste_PRO_v2.jpg",
        "local_path": r"output\Lote_Prueba_Diario\747_Traje_Morrope_Lambayeque_Celeste_PRO_v2.jpg",
        "drive_folder_id": "1kCeYLgeLAkZDdWkgdzbzO5kUTCy7wY4G",
        "obs": "Sujeto intacto maniquí crema con remate torneado y base circular de madera, vestido tradicional Mórrope celeste manga larga con bordados florales y espirales en negro en cuello, centro del torso, mangas, pretina y falda, y doble vuelo plisado celeste con encaje blanco festoneado en fondo #E5E1DE",
        "control_row": 748,
        "source_brain_file": "747_traje_morrope_lambayeque_celeste_pro_v2_1796148283435.jpg",
    },
]


def collect_images_from_subagents():
    print("=" * 65)
    print("RECOLECCIÓN Y VALIDACIÓN DE IMÁGENES PROCESADAS (LOTE 16):")
    print("=" * 65)
    base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\3a43c409-3ee9-4283-8e5f-d7d7480c6904")
    dest_dir = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power\output\Lote_Prueba_Diario")
    dest_dir.mkdir(parents=True, exist_ok=True)

    all_ok = True
    for item in DAILY_BATCH_16:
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
    for item in DAILY_BATCH_16:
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
    for item in DAILY_BATCH_16:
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

    start_r = DAILY_BATCH_16[0]["row_reg"]
    end_r = DAILY_BATCH_16[-1]["row_reg"]
    batch_ops = [
        {
            "op": "write",
            "range": f"Registro_Imagenes_Creadas!A{start_r}:O{end_r}",
            "data": rows_to_append,
        }
    ]

    batch_json_path = os.path.join(os.getcwd(), "scripts", "batch_registro_diario_16.json")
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
    for item in DAILY_BATCH_16:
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

    control_json_path = os.path.join(os.getcwd(), "scripts", "batch_control_diario_16.json")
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
        print("\n=== LOTE DIARIO 16 COMPLETADO Y REGISTRADO AL 100% ===")
    else:
        print("\nAún hay imágenes pendientes de procesamiento por los subagentes.")
