import json

with open("scripts/pro_folder_map_complete.json", "r", encoding="utf-8") as f:
    pro_map = json.load(f)

for k, v in pro_map.items():
    if any(x in k.lower() for x in ["manto de leche", "tocado", "collar", "faja"]):
        print(f"Key: {k}")
        print(f"  ProPath: {v['proPath']}")
        print(f"  FolderId: {v['folderId']}")
