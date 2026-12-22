import json
from pathlib import Path

p = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain\46947e94-0a8c-4404-b436-63d0c8865ed4\.system_generated\logs\transcript.jsonl")
if not p.exists():
    print("Does not exist!")
    exit(0)

with open(p, "r", encoding="utf-8") as f:
    for idx, line in enumerate(f):
        data = json.loads(line)
        t = data.get("type")
        tc = data.get("tool_calls", [])
        tc_names = [x.get("name") for x in tc]
        if "invoke_subagent" in tc_names:
            print(f"Step {data.get('step_index')} (Line {idx}): invoke_subagent:")
            for x in tc:
                if x.get("name") == "invoke_subagent":
                    args = x.get("args", {})
                    print("  Role:", args.get("Role"))
                    print("  TypeName:", args.get("TypeName"))
                    print("  Prompt preview:", args.get("Prompt", "")[:200])
        elif t == "PLANNER_RESPONSE" and any("image" in name.lower() for name in tc_names):
            print(f"Step {data.get('step_index')}: other image tool calls: {tc_names}")
