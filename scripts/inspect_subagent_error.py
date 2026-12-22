import json
from pathlib import Path

p = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\6fbbb47e-cf6b-4f66-9180-97460c5a802c\.system_generated\logs\transcript.jsonl")
with open(p, "r", encoding="utf-8") as f:
    for line in f:
        d = json.loads(line)
        if d.get("status") == "ERROR" or d.get("type") == "PLANNER_RESPONSE":
            print(f"Step {d.get('step_index')}: {d.get('type')}")
            for tc in d.get("tool_calls", []):
                print(f"   Tool call: {tc.get('name')} | args: {str(tc.get('args'))[:150]}")
            if d.get("content"):
                print(f"   Content: {d.get('content')[:200]}")
