import json
from pathlib import Path

sub_id = "b36c941e-bf61-44a3-" # let's search across brains for transcripts containing generate_image
base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain")

for conv in base.iterdir():
    if not conv.is_dir():
        continue
    log_p = conv / ".system_generated" / "logs" / "transcript.jsonl"
    if not log_p.exists():
        continue
    with open(log_p, "r", encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            for tc in d.get("tool_calls", []):
                if tc.get("name") in ["generate_image", "edit_image"]:
                    print(f"Conv: {conv.name} | Tool: {tc.get('name')}")
                    print("Args:", tc.get("args"))
                    print("-" * 50)
                    break
