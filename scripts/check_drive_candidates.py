import subprocess
import json

ids = {
    "2 rojo (row 197)": "1tUf6blYgy2HcaW2QOrwIVHbqSRa4_IFH",
    "7 fucsia primaveral (row 202)": "1XIbPC1ATtWF6kFzqtRy3rBno52ZNvvYG",
    "9 barnie primaveral (row 204)": "1XpNKU4T9RNHCmQPumQ4ragHVRu-HxlYG",
    "4.3 collar (row 44)": "1NmEIWiA8TyTKPcNGyRE8Iaao4gpytXpM",
    "4.4 collar (row 42)": "11XY2eIKEefK7HrUiTeaLIGAKjKvBnTAw",
    "5.2 tocado (row 209)": "1I_1ANCrx4zYn0R-0ssN1sXJxobTUdyuC"
}

for desc, fid in ids.items():
    cmd = ["gdrive", "readonly", "info", fid, "--json"]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    if res.returncode == 0:
        d = json.loads(res.stdout)
        print(f"{desc}: Name={d.get('name')} | Size={d.get('size')} | Mime={d.get('mimeType')}")
    else:
        print(f"Error {desc}: {res.stderr}")
