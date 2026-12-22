import json
import subprocess

SPREADSHEET_ID = "1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8"
cmd = ['gsheets', 'readonly', 'read', SPREADSHEET_ID, 'Control_Total_Fotos!A1:L867', '--json']
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
data = json.loads(res.stdout)

queries = ["collar", "tocado", "primaveral", "fucsia", "barnie", "rojo", "1500", "pardo", "filigrana", "escapulario"]
print("Searching Control_Total_Fotos:")
for idx, r in enumerate(data[1:], start=2):
    cat = r[1] if len(r)>1 else ""
    name = r[2] if len(r)>2 else ""
    drive_id = r[3] if len(r)>3 else ""
    status = r[5] if len(r)>5 else ""
    for q in queries:
        if q in cat.lower() or q in name.lower():
            if status != "COMPLETADO":
                print(f"Row {idx:03d} | Match '{q}': Cat={cat} | Name={name} | DriveID={drive_id} | Status={status}")
            break
