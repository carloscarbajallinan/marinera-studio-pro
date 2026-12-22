import json
from pathlib import Path

brain_dir = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain")

for conv in brain_dir.iterdir():
    if not conv.is_dir():
        continue
    log_file = conv / ".system_generated" / "logs" / "transcript.jsonl"
    if not log_file.exists():
        continue
    try:
        with open(log_file, "r", encoding="utf-8") as f:
            for line in f:
                d = json.loads(line)
                for tc in d.get("tool_calls", []):
                    if tc.get("name") == "invoke_subagent" and tc.get("args", {}).get("TypeName") == "image-generator":
                        print(f"Conv: {conv.name}")
                        print("Role:", tc.get("args", {}).get("Role"))
                        print("Prompt:", tc.get("args", {}).get("Prompt")[:300])
                        print("=" * 50)
    except Exception as e:
        pass
