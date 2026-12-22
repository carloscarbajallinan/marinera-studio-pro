"""Verificación de cierre e integridad para Lote Diario 26 (Sheets, Drive y Disco)."""

import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
GSHEETS_BIN = r"C:\Users\LENOVO\.gemini\antigravity\plugin_bin\gsheets\gsheets.exe"
PRO_FOLDER_SHANTUNG = "103aB3T9cVVww3jJZiZmbGI4e0dV0x_Fk"
PRO_FOLDER_TAFETA = "1Mqxev1vGQDfcaNDoy6yKDtX_mBRjGyQO"


def run_gsheets(range_a1: str, render_formula: bool = False) -> list:
    cmd = [GSHEETS_BIN, "readonly", "read", SPREADSHEET_ID, range_a1]
    if render_formula:
        cmd += ["--value-render-option", "FORMULA"]
    cmd += ["--json"]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=False)
    if res.returncode != 0:
        raise RuntimeError(f"gsheets failed: {res.stderr}")
    return json.loads(res.stdout)


def main() -> None:
    print("=" * 65)
    print("1. VERIFICACIÓN EN REGISTRO_IMAGENES_CREADAS (Filas 142-146):")
    print("=" * 65)
    data_reg = run_gsheets("Registro_Imagenes_Creadas!A142:O146", render_formula=True)
    for idx, r in enumerate(data_reg, start=142):
        print(
            f"Fila {idx}: ID={r[0]} | ProName={r[5]} | ProID={r[6]} | Estado={r[11]} | "
            f"VistaOrig={r[13]} | VistaPro={r[14]}"
        )

    print("\n" + "=" * 65)
    print("2. VERIFICACIÓN EN CONTROL_TOTAL_FOTOS (Filas 827, 828, 829, 830, 832):")
    print("=" * 65)
    for r_idx in [827, 828, 829, 830, 832]:
        data_ctrl = run_gsheets(f"Control_Total_Fotos!A{r_idx}:M{r_idx}", render_formula=True)
        r = data_ctrl[0]
        print(
            f"Fila {r_idx}: ID={r[0]} | Estado={r[5]} | ProName={r[7]} | ProID={r[8]} | "
            f"Link={r[9]} | VistaOrig={r[11]} | VistaPro={r[12]}"
        )

    print("\n" + "=" * 65)
    print("3. VERIFICACIÓN EN GOOGLE DRIVE (_Pro FOLDERS):")
    print("=" * 65)
    for fid in (PRO_FOLDER_SHANTUNG, PRO_FOLDER_TAFETA):
        res = subprocess.run(["gdrive", "readonly", "ls", fid, "--json"], capture_output=True, text=True, shell=False)
        items = json.loads(res.stdout) if res.returncode == 0 else []
        pro_names = sorted(x.get("name") for x in items if "PRO_v2" in x.get("name", ""))
        print(f"Folder {fid}: total={len(items)} | PRO_v2={pro_names}")

    print("\n" + "=" * 65)
    print("4. AVANCE ACUMULADO DEL CATÁLOGO (Control_Total_Fotos):")
    print("=" * 65)
    all_data = run_gsheets("Control_Total_Fotos!A1:F1000")
    counts = Counter((r[5] if len(r) > 5 and r[5] else "EMPTY") for r in all_data[1:])
    total = len(all_data) - 1
    done = counts.get("COMPLETADO", 0) + counts.get("APROBADO_OFICIAL", 0)
    print(f"Total registros: {total}")
    print(f"Desglose: {dict(counts)}")
    print(f"Total procesadas aprobadas/completadas: {done}/{total} ({done / total * 100:.2f}%)")

    print("\n" + "=" * 65)
    print("5. VERIFICACIÓN DE ARCHIVOS Y SHA-256 EN DISCO LOCAL:")
    print("=" * 65)
    out_dir = Path("output/Lote_Prueba_Diario")
    expected = [
        "826_Falda_Shantung_Dos_Colores_6_PRO_v2.jpg",
        "827_Falda_Shantung_Dos_Colores_7_PRO_v2.jpg",
        "828_Falda_Shantung_Dos_Colores_8_PRO_v2.jpg",
        "829_Falda_Shantung_Dos_Colores_9_PRO_v2.jpg",
        "831_Falda_Tafeta_Licrada_Color_Entero_10_PRO_v2.jpg",
    ]
    for name in expected:
        p = out_dir / name
        exists = p.exists()
        sz = p.stat().st_size if exists else 0
        sha = hashlib.sha256(p.read_bytes()).hexdigest()[:16] if exists else "MISSING"
        print(f"Local {name}: exists={exists} | size={sz} bytes | sha256={sha}")


if __name__ == "__main__":
    main()
