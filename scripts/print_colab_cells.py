import json
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('notebooks/Colab_Correccion_Quirurgica_Marinera.ipynb', encoding='utf-8') as f:
    nb = json.load(f)

for idx, c in enumerate(nb['cells']):
    src = ''.join(c.get('source', []))
    first_line = src.strip().split('\n')[0] if src.strip() else 'EMPTY'
    print(f"Cell {idx} ({c['cell_type']}): {first_line}")
