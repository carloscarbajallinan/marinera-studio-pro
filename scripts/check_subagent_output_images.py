from pathlib import Path

base_brain = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain")
subagent_ids = [
    "1d5effaf-ed2d-4125-a3fb-802c6e22058c",
    "128df2ad-6d9c-47a4-a407-e677be7830de",
    "39c3944b-50d3-4094-84c8-531e2c0b0fca",
    "5212181d-d044-4aad-805b-9d64c20002ae",
    "a34170e3-c1e2-43f5-92e5-19440e1dc307",
    "48ac5f16-f7f6-47e0-ad27-d549fd3d3618"
]

print("REVISIÓN DE ARCHIVOS GENERADOS EN BRAIN:")
for sid in subagent_ids:
    d = base_brain / sid
    if d.exists():
        imgs = list(d.glob("*.jpg")) + list(d.glob("*.png"))
        print(f"\nDir {sid} ({len(imgs)} imágenes):")
        for img in imgs:
            print(f"  - {img.name} ({img.stat().st_size/1024:.1f} KB)")
    else:
        print(f"\nDir {sid}: NO EXISTE")
