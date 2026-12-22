import json
from pathlib import Path

p = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\962e4442-d376-4718-bf2b-1847cdd964db\.system_generated\logs\transcript.jsonl")
if p.exists():
    with open(p, "r", encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            if d.get("type") == "USER_INPUT":
                print(f"\n[USER]: {d.get('content')[:300]}")
            elif d.get("type") == "PLANNER_RESPONSE" and d.get("content"):
                c = d.get('content')[:300].encode('ascii', errors='replace').decode('ascii')
                print(f"[AGENT]: {c.replace(chr(10), ' ')}")
else:
    print("Transcript does not exist")
