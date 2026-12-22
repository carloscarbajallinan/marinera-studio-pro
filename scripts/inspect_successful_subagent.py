import json
from pathlib import Path

p = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\b36c941e-bf61-44a3-b803-94de0f96d209\.system_generated\logs\transcript.jsonl")
with open(p, "r", encoding="utf-8") as f:
    for line in f:
        d = json.loads(line)
        for tc in d.get("tool_calls", []):
            print(f"Tool call: {tc.get('name')}")
            print(f"Args: {json.dumps(tc.get('args'), indent=2)[:300]}")
