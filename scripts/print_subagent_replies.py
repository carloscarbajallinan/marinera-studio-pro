import json
from pathlib import Path

p = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\46947e94-0a8c-4404-b436-63d0c8865ed4\.system_generated\logs\transcript.jsonl")
with open(p, "r", encoding="utf-8") as f:
    for idx, line in enumerate(f):
        data = json.loads(line)
        if data.get("source") == "SUBAGENT":
            print(f"Step {data.get('step_index')}: SUBAGENT replied:")
            print(" ", data.get("content", "")[:300])
