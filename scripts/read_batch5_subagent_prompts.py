import json
from pathlib import Path

p = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\6550c5ed-6006-4cb3-957c-5bdc5bb28494\.system_generated\logs\transcript.jsonl")
with open(p, "r", encoding="utf-8") as f:
    for idx, line in enumerate(f):
        d = json.loads(line)
        for tc in d.get("tool_calls", []):
            if tc.get("name") == "invoke_subagent":
                print(f"Step {d.get('step_index')}:")
                print("Role:", tc.get("args", {}).get("Role"))
                print("TypeName:", tc.get("args", {}).get("TypeName"))
                print("Prompt:\n", tc.get("args", {}).get("Prompt"))
                print("=" * 60)
