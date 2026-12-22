import json
from pathlib import Path

p = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\6550c5ed-6006-4cb3-957c-5bdc5bb28494\.system_generated\logs\transcript.jsonl")
if p.exists():
    with open(p, "r", encoding="utf-8") as f:
        for idx, line in enumerate(f):
            d = json.loads(line)
            if d.get("type") == "USER_INPUT":
                print(f"User Input: {d.get('content')}")
            for tc in d.get("tool_calls", []):
                print(f"Tool call: {tc.get('name')} | Args preview: {str(tc.get('args'))[:150]}")
else:
    print("Transcript not found")
