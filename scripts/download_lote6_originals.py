import subprocess
from pathlib import Path

staging_dir = Path("inputs/lote_6")
staging_dir.mkdir(parents=True, exist_ok=True)

targets = [
    {"orig_id": "1daSZANJ06M1oAoiGj3ax_UdSOUNYA856", "name": "d72049af-014c-4a6e-ba54-fe1f0aaa1d4f.JPG"},
    {"orig_id": "12XvgqScSlNtbTowfU28iaATUUUgvVS3m", "name": "34a63e97-ca37-416f-a826-5072902c2f56.JPG"},
    {"orig_id": "17j63s--nF7fAcBhwyIsYUcgxLMFeT1Kl", "name": "1841c6d0-b0f4-4115-b5c9-f989cfd4fdfa.JPG"},
    {"orig_id": "1XCIOIbk3BJYvR_wpCLwL23p-EsH68w4o", "name": "781c5a14-d75d-4991-9392-0b240317ddf0.JPG"},
    {"orig_id": "1uoJ4GNUm6EHv8TN587-9bVIvep2dAssO", "name": "59c902a0-0559-4ef6-b20b-7ea58c2a6215.JPG"}
]

print("DESCARGANDO ORIGINALES DE DRIVE PARA LOTE 6:")
for t in targets:
    dest_path = staging_dir / t["name"]
    if dest_path.exists() and dest_path.stat().st_size > 0:
        print(f"[YA EXISTE] {t['name']} ({dest_path.stat().st_size / 1024:.1f} KB)")
        continue
    cmd = ["gdrive", "readonly", "download", t["orig_id"], "--out", str(dest_path)]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    if dest_path.exists():
        print(f"[DESCARGADO] {t['name']} ({dest_path.stat().st_size / 1024:.1f} KB)")
    else:
        print(f"[ERROR] No se pudo descargar {t['name']}")
        print("  Stdout:", res.stdout)
        print("  Stderr:", res.stderr)
