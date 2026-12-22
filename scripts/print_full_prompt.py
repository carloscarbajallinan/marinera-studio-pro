import json
from pathlib import Path

p = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\46947e94-0a8c-4404-b436-63d0c8865ed4\.system_generated\logs\transcript.jsonl")
with open(p, "r", encoding="utf-8") as f:
    for idx, line in enumerate(f):
        data = json.loads(line)
        if data.get("step_index") == 212:
            for tc in data.get("tool_calls", []):
                print(tc.get("args", {}).get("Prompt"))
