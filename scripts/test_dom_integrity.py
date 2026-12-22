import re, json, sys
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path

root = Path(r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Profesionalización de catálogo\Cliente Marinera Power")

print("="*80)
print("TEST DE AUTODIAGNÓSTICO 1: INTEGRIDAD DE CÓDIGO Y ELEMENTOS DOM EN INDEX.HTML")
print("="*80)

html_path = root / "index.html"
html_text = html_path.read_text(encoding="utf-8")

# Find all document.getElementById calls in the script
dom_calls = re.findall(r"document\.getElementById\(['\"]([a-zA-Z0-9_-]+)['\"]\)", html_text)
unique_dom_calls = sorted(list(set(dom_calls)))

missing_ids = []
for dom_id in unique_dom_calls:
    # Check if id="dom_id" exists in HTML
    pattern = f'id=["\']{dom_id}["\']'
    if not re.search(pattern, html_text):
        missing_ids.append(dom_id)

print(f"Total llamadas getElementById: {len(dom_calls)} ({len(unique_dom_calls)} IDs únicos)")
if missing_ids:
    print(f"❌ ALERTA: IDs referenciados en JS pero no hallados en HTML: {missing_ids}")
else:
    print(f"✅ Todos los {len(unique_dom_calls)} elementos DOM existen en el HTML sin excepción.")
