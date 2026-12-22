import json

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

for k, v in pro_map.items():
    if "tocado" in k.lower() or "pedreria" in k.lower() or "pedrer" in k.lower():
        print(f"Key: {k} -> {v}")
